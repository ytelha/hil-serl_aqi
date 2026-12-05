"""Score finished policies with their most likely action AND with sampled actions, from the ruler's poses AND from
training's own starts (docs/sampled_ruler.md).

    python examples/sampled_ruler.py run --source <finished phase-3 root> [--root runs/sampled_ruler] [--parallel 4]
    python examples/sampled_ruler.py report [--root runs/sampled_ruler] [--results results/sampled_ruler]
    (--study phase4 --source <finished phase-4 root>: the same test on phase 4's end checkpoints, its own arms)

Why: the ruler and the mini-evaluation run the policy's most likely action (argmax) from lateral offsets at yaw 0.
During training the actor SAMPLES its actions, from starts that also vary sideways and in yaw. This test scores the
same weights in all four combinations, without an operator and without any training:

    start \\ action   deterministic (as the ruler)            sampled (as in training)
    ruler poses       repeats the recorded score (check)      effect of sampling alone
    training starts   effect of the starts alone              closest to training, without an operator

The source folder is only read. For every run the checkpoint at the end of its budget is scored (the budget's own
checkpoint if the run has one, else the final one). The training starts are drawn by the simulator's own reset from
fixed seeds, so every run and both kinds of action meet identical starts. Before the full set, a preflight repeats one
recorded score; if it does not come out the same, the settings differ and nothing else runs. Resumable: scored
combinations are kept. A failed one is tried once more at the end.
"""

import argparse
import collections
import concurrent.futures as cf
import hashlib
import json
import math
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
for _p in (HERE, REPO / "serl_launcher", REPO / "franka_sim"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import numpy as np                 # noqa: E402
import phase3_analysis as p3       # noqa: E402  (exact sign and Wilcoxon tests)
import run_campaign as rc          # noqa: E402  (the campaign's own settings, launcher and simulator variables)

# the study whose finished runs are scored (configure(): phase 3 by default; phase 4 since Dec 2026)
STUDIES = {
    "phase3": dict(configs=HERE / "campaigns" / "phase3", campaigns=("X1_careless", "X2_careful"),
                   imitation=("bc", "bc-discard", "aqi"), reference=("keepall", "hilserl")),
    "phase4": dict(configs=HERE / "campaigns" / "phase4", campaigns=("Y1_careless", "Y2_careful"),
                   imitation=("bc-cap", "bc-discard-cap", "aqi-ctrl-cap"), reference=("keepall",)),
}
CONFIGS = HERE / "campaigns" / "phase3"
CAMPAIGNS = ("X1_careless", "X2_careful")
IMITATION = ("bc", "bc-discard", "aqi")          # arms with an imitation loss
REFERENCE = ("keepall", "hilserl")               # arms without one
ARMS = REFERENCE + IMITATION


def configure(study="phase3"):
    """Point the module at one study's configs, campaigns and arms."""
    global CONFIGS, CAMPAIGNS, IMITATION, REFERENCE, ARMS
    d = STUDIES[study]
    CONFIGS, CAMPAIGNS = d["configs"], d["campaigns"]
    IMITATION, REFERENCE = d["imitation"], d["reference"]
    ARMS = REFERENCE + IMITATION
MODES = {"deterministic": "--argmax", "sampled": "--noargmax"}
N_STARTS, SEED0 = 12, 1000                       # training starts per run, and their first reset seed
MATCH_MIN = 8                                    # of the 9 ruler poses: the preflight must repeat the recorded result
DROP_PP, DROP_PAIRS = 20.0, 0.75                 # a "drop": mean of at least 20 points, in at least 3/4 of the pairs
FLOOR_PP = 40.0                                  # below this, the training starts leave sampling too little to lower
SEC_FIXED, SEC_PER_STEP = 59.0, 0.128            # measured ruler cost (start-up, simulated step)


# ---------------------------------------------------------------------------- files
def _json(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _jsonl(p):
    try:
        return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]
    except (OSError, ValueError):
        return []


def write_json(p, d):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(json.dumps(d, indent=1), encoding="utf-8")
    tmp.replace(p)


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def fingerprint(source, campaigns=None):
    """(files, bytes, newest change) below the source's checkpoints: shows that the source was only read."""
    n = size = 0
    newest = 0.0
    for c in campaigns or CAMPAIGNS:
        for f in (Path(source) / c / "checkpoints").rglob("*"):
            if f.is_file():
                st = f.stat()
                n, size, newest = n + 1, size + st.st_size, max(newest, st.st_mtime)
    return [n, size, round(newest, 3)]


# ---------------------------------------------------------------------------- settings of the source campaign
def campaign_args(name):
    """The campaign's settings exactly as the runner reads them from its config."""
    cfg = str(CONFIGS / f"{name}.yaml")
    parser = rc.build_arg_parser()
    argv = ["--campaign", "unused", "--config", cfg]
    args = parser.parse_args(argv)
    rc.apply_config(args, rc.load_config(cfg), rc._explicit_dests(parser, argv))
    return args


def check_source(source, name):
    """None, or why this campaign of the source cannot be scored with this repository's settings."""
    camp = Path(source) / name
    if not (camp / "checkpoints").is_dir():
        return f"{camp / 'checkpoints'} does not exist"
    if not (camp / "eval_grid.json").exists():
        return f"{camp / 'eval_grid.json'} does not exist"
    want = (_json(camp / "suite_setting.json") or {}).get("config_sha256")
    have = sha256(CONFIGS / f"{name}.yaml")
    if want != have:
        return f"the config the campaign ran with ({str(want)[:12]}) is not this repository's {name}.yaml ({have[:12]})"
    return None


def training_start(seed, xy, rz):
    """The start offsets SimPegEnv.reset(seed) draws: x and y (m) together, then yaw (rad)."""
    r = np.random.RandomState(int(seed))
    dx, dy = r.uniform(-xy, xy, size=2)
    return float(dx), float(dy), float(r.uniform(-rz, rz))


def make_grid(source_grid, xy, rz, n_starts=N_STARTS, seed0=SEED0):
    """The campaign's own ruler poses, then n_starts training starts (reset_seed). The offsets of a training start are
    recorded for the analysis; the simulator draws them itself from reset_seed."""
    trials = [dict(t) for t in source_grid["trials"]]
    for k in range(int(n_starts)):
        dx, dy, dyaw = training_start(seed0 + k, xy, rz)
        trials.append({"dx_mm": round(1000 * dx, 3), "dy_mm": round(1000 * dy, 3), "dyaw_rad": round(dyaw, 5),
                       "rep": 0, "reset_seed": seed0 + k})
    grid = {"trials": trials, "peg_shape": source_grid.get("peg_shape"), "n_ruler": len(source_grid["trials"]),
            "n_training_starts": int(n_starts), "random_xy_m": xy, "random_rz_rad": rz,
            "note": "the campaign's ruler poses, then starts drawn by the simulator's own reset (reset_seed)"}
    grid["sha256"] = hashlib.sha256(json.dumps({k: grid[k] for k in sorted(grid)}, sort_keys=True).encode()).hexdigest()
    return grid


def end_checkpoint(ckpt_dir, budget):
    """Learner step of the checkpoint at the end of the run's budget: the budget's own one if the run has it, else the
    final one. None if it is not listed or not on disk."""
    rows = _jsonl(Path(ckpt_dir) / "env_checkpoints.jsonl")
    at = [r for r in rows if not r.get("final") and int(r["env_steps"]) == int(budget)]
    pick = (at or [r for r in rows if r.get("final")])[:1]
    if not pick or not (Path(ckpt_dir) / f"checkpoint_{int(pick[0]['learner_step'])}").exists():
        return None
    return int(pick[0]["learner_step"])


def find_jobs(source, arms=None, campaigns=None):
    """(jobs, skipped): one job per finished run, ordered so that every stage holds complete comparisons (all arms and
    both campaigns of one operator and seed before the next one)."""
    jobs, skipped = [], []
    arms = tuple(arms or ARMS)
    for name in campaigns or CAMPAIGNS:
        camp = Path(source) / name
        args = campaign_args(name)
        for d in sorted((camp / "checkpoints").iterdir()):
            m = p3.CELL_RE.match(d.name) if d.is_dir() else None
            if not m or m["arm"] not in arms:
                continue
            step = end_checkpoint(d, args.steps) if (d / ".done").exists() else None
            if step is None:
                skipped.append(f"{name}/{d.name}: " + ("not finished" if not (d / ".done").exists() else
                                                       "its end checkpoint is not on disk"))
                continue
            jobs.append({"campaign": name, "cell": d.name, "arm": m["arm"], "operator": m["op"], "seed": int(m["seed"]),
                         "step": step, "checkpoint_path": str(d)})
    order = {a: k for k, a in enumerate(arms)}
    jobs.sort(key=lambda j: (j["seed"], j["operator"], j["campaign"], order[j["arm"]]))
    return jobs, skipped


def recorded_trials(source, job):
    """The ruler trials the campaign recorded for this checkpoint, in pose order."""
    rows = _jsonl(Path(source) / job["campaign"] / "eval_runs" / job["cell"] / "trials.jsonl")
    return [r for r in rows if r.get("checkpoint_step") == job["step"]]


# ---------------------------------------------------------------------------- scoring
def ruler_cmd(args, job, mode, grid_path, out):
    return ["eval_ruler.py", "--exp_name", args.exp_name, "--peg_shape", args.peg_shape,
            "--checkpoint_path", job["checkpoint_path"], "--grid_file", str(grid_path), "--out", str(out),
            "--cell_id", f"{job['cell']}-{mode}", MODES[mode], "--seed", "0",
            "--max_steps", str(args.eval_max_steps), "--select", "pooled", "--eval_last_k", "1",
            "--eval_checkpoint_step", str(job["step"]), "--noprefer_certified", "--no_realtime"]


def out_dir(root, job, mode):
    return Path(root) / "scores" / job["campaign"] / job["cell"] / mode


def scored(root, job, mode):
    """True when this combination is complete: the ruler's summary and every trial, for the right checkpoint."""
    out = out_dir(root, job, mode)
    cell = _json(out / "cell.json")
    grid = _json(Path(root) / f"grid_{job['campaign']}.json") or {}
    return bool(cell and cell.get("checkpoint_step") == job["step"]
                and bool(cell.get("argmax")) == (mode == "deterministic")
                and len(_jsonl(out / "trials.jsonl")) == len(grid.get("trials") or [None]))


def score(root, args, job, mode, mem, launch=rc._launch):
    """Score one run in one mode; returns True on success."""
    if scored(root, job, mode):
        return True
    out = out_dir(root, job, mode)
    log = Path(root) / "logs" / f"{job['campaign']}__{job['cell']}__{mode}.log"
    if log.exists():                                  # keep what the failed or interrupted attempt said
        log.replace(log.with_suffix(".previous.log"))
    rcode = launch(ruler_cmd(args, job, mode, (Path(root) / f"grid_{job['campaign']}.json").resolve(), out.resolve()), log,
                   extra_env={"JAX_PLATFORMS": args.jax_platform, "XLA_PYTHON_CLIENT_MEM_FRACTION": f"{mem:.2f}",
                              "SIM_DISABLE_SPACEMOUSE": "1", **rc._sim_env(args)})
    return rcode == 0 and scored(root, job, mode)


def compare(rec, new):
    """(equal outcomes, poses, step differences of the poses solved both times) of the repeated ruler part against the
    campaign's record. When most poses are solved, equal outcomes say little: the step counts are the sharper check."""
    pairs = list(zip(rec, [t for t in new if t.get("reset_seed") is None]))
    return (sum(bool(a["success"]) == bool(b["success"]) for a, b in pairs), len(pairs),
            [abs(a["steps"] - b["steps"]) for a, b in pairs if a["success"] and b["success"]])


def _steps_note(diffs):
    if not diffs:
        return "no pose was solved both times, so the step counts cannot be compared"
    return (f"of the {len(diffs)} solved both times, {sum(d <= 2 for d in diffs)} took the same number of steps "
            f"(within 2; mean difference {sum(diffs) / len(diffs):.1f})")


class Status:
    def __init__(self, root):
        self.root, self.lock = Path(root), threading.Lock()
        self.d = {"state": "running", "started": time.strftime("%Y-%m-%dT%H:%M:%S"), "done": 0, "total": 0,
                  "failed": [], "notes": []}

    def write(self, **kw):
        with self.lock:
            self.d.update(kw)
            self.d["updated"] = time.strftime("%Y-%m-%dT%H:%M:%S")
            write_json(self.root / "STATUS.json", self.d)
            L = [f"# Sampled-action ruler test: {self.d['state']}", "",
                 f"Started {self.d['started']}, updated {self.d['updated']}: {self.d['done']} of {self.d['total']} "
                 "scorings done (two per run: deterministic and sampled).", ""]
            if self.d.get("eta_h") is not None:
                L += [f"About {self.d['eta_h']:.1f} h left at the current pace.", ""]
            L += ["## Notes", ""] + ([f"- {n}" for n in self.d["notes"]] or ["- none"])
            L += ["", "## Failed", ""] + ([f"- {n}" for n in self.d["failed"]] or ["- none"])
            (self.root / "STATUS.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def cmd_run(a, launch=rc._launch):
    root, source = Path(a.root), Path(a.source).resolve()
    if root.resolve() == source or source in root.resolve().parents:
        print(f"[sampled] --root {root} must not be inside the source, which is only read")
        return 2
    root.mkdir(parents=True, exist_ok=True)
    st = Status(root)
    problems = [f"{n}: {why}" for n in CAMPAIGNS for why in [check_source(source, n)] if why]
    if problems:
        st.write(state="stopped: the source does not fit", notes=problems)
        print("[sampled] NOT STARTED\n  - " + "\n  - ".join(problems))
        return 2
    args = {n: campaign_args(n) for n in CAMPAIGNS}
    jobs, skipped = find_jobs(source, tuple(a.arms.split(",")))
    st.d["notes"] += [f"skipped {s}" for s in skipped]
    if not jobs:
        st.write(state="stopped: nothing to score")
        print("[sampled] no finished run with its end checkpoint on disk in", source)
        return 2
    for n in CAMPAIGNS:
        knobs = rc._sim_task(args[n])
        grid = make_grid(_json(source / n / "eval_grid.json"), knobs["random_xy"], knobs["random_rz"], a.starts)
        gp = root / f"grid_{n}.json"
        if (_json(gp) or grid)["sha256"] != grid["sha256"]:
            st.write(state="stopped: another grid in this folder", notes=[f"{gp} was made with other settings; use another --root"])
            return 2
        write_json(gp, grid)
    before = fingerprint(source)
    prev = _json(root / "source.json") or {}
    if prev and prev.get("source") != str(source):
        st.write(state="stopped: another source in this folder", notes=[f"first run used {prev.get('source')}"])
        return 2
    write_json(root / "source.json", {"source": str(source), "fingerprint": prev.get("fingerprint") or before,
                                      "starts": a.starts, "arms": a.arms})
    for j in jobs:                                    # what the campaign recorded, so the report needs no source
        write_json(root / "recorded" / j["campaign"] / f"{j['cell']}.json",
                   {"step": j["step"], "trials": [{k: t.get(k) for k in ("trial", "dx_mm", "dyaw_rad", "success", "steps")}
                                                  for t in recorded_trials(source, j)]})
    write_json(root / "jobs.json", jobs)
    mem = min(0.5, 0.6 / max(1, a.parallel))
    total = 2 * len(jobs)
    est = total * (SEC_FIXED + SEC_PER_STEP * (len(_json(root / f"grid_{CAMPAIGNS[0]}.json")["trials"]) * 90)) / 3600 / a.parallel
    print(f"[sampled] {len(jobs)} runs x 2 modes, {a.parallel} side by side; rough estimate {est:.1f} h "
          "(90 simulated steps per trial; unknown before the first results)")
    if a.dry:
        for j in jobs[:2]:
            for m in MODES:
                print("[sampled] DRY:", " ".join(ruler_cmd(args[j["campaign"]], j, m, root / f"grid_{j['campaign']}.json",
                                                         out_dir(root, j, m))))
        return 0

    # ---- preflight: repeat one recorded score exactly as the campaign made it, then one sampled run
    solved = [j for j in jobs if sum(bool(t["success"]) for t in recorded_trials(source, j)) >= 9]
    pre = (solved or jobs)[0]
    st.write(total=total, notes=st.d["notes"] + [f"preflight on {pre['campaign']}/{pre['cell']} (learner step {pre['step']})"])
    if not (score(root, args[pre["campaign"]], pre, "deterministic", mem, launch)
            and score(root, args[pre["campaign"]], pre, "sampled", mem, launch)):
        st.write(state="stopped: the preflight could not be scored", failed=[f"preflight {pre['campaign']}/{pre['cell']} (see logs/)"])
        return 3
    same, n, diffs = compare(recorded_trials(source, pre),
                             _jsonl(out_dir(root, pre, "deterministic") / "trials.jsonl"))
    note = f"preflight: the repeated ruler part equals the recorded one in {same} of {n} poses; " + _steps_note(diffs)
    if n == 0 or same < min(MATCH_MIN, n):
        st.write(state="stopped: the preflight does not repeat the recorded score",
                 notes=st.d["notes"] + [note + ": the settings differ, nothing else was scored"])
        print("[sampled]", note, "-> stopped")
        return 3
    st.write(notes=st.d["notes"] + [note])
    print("[sampled]", note)

    # ---- everything else
    t0, n0 = time.time(), sum(scored(root, j, m) for j in jobs for m in MODES)
    st.write(done=n0)

    def work(job_mode):
        job, mode = job_mode
        try:
            ok = score(root, args[job["campaign"]], job, mode, mem, launch)
        except Exception as exc:                      # one broken scoring must not end the test
            print(f"[sampled] {job['campaign']}/{job['cell']} ({mode}): {type(exc).__name__}: {exc}")
            ok = False
        with st.lock:
            st.d["done"] += 1 if ok else 0
            k = st.d["done"] - n0
        left = total - st.d["done"]
        st.write(eta_h=(time.time() - t0) / k * left / 3600 if k > 0 else None)
        return job_mode, ok

    todo = [(j, m) for j in jobs for m in MODES if not scored(root, j, m)]
    for attempt in (1, 2):
        failed = []
        with cf.ThreadPoolExecutor(max_workers=max(1, a.parallel)) as ex:
            for (job, mode), ok in ex.map(work, todo):
                if not ok:
                    failed.append((job, mode))
        names = [f"{j['campaign']}/{j['cell']} ({m})" for j, m in failed]
        st.write(failed=names, notes=st.d["notes"] + ([f"attempt {attempt}: {len(failed)} failed"
                                                       + (", tried once more" if attempt == 1 else "")] if failed else []))
        todo = failed
        if not todo:
            break
    after = fingerprint(source)
    same_source = after == (_json(root / "source.json") or {}).get("fingerprint")
    st.write(state="finished" + (" with failures" if todo else ""), eta_h=None,
             notes=st.d["notes"] + ["the source folder is unchanged" if same_source else
                                    "WARNING: the source folder changed while the test ran"])
    return 1 if todo else 0


# ---------------------------------------------------------------------------- report
def load(root):
    """One record per run: success and steps per start kind and mode, and the match with the record."""
    root, out = Path(root), []
    for j in _json(root / "jobs.json") or []:
        r = dict(j, cond={})
        for mode in MODES:
            tr = _jsonl(out_dir(root, j, mode) / "trials.jsonl") if scored(root, j, mode) else []
            for kind in ("ruler", "training"):
                t = [x for x in tr if (x.get("reset_seed") is not None) == (kind == "training")]
                if t:
                    ok = [x for x in t if x["success"]]
                    r["cond"][f"{kind}/{mode}"] = {
                        "n": len(t), "success": len(ok) / len(t),
                        "steps": (sum(x["steps"] for x in ok) / len(ok)) if ok else None}
        rec = (_json(root / "recorded" / j["campaign"] / f"{j['cell']}.json") or {}).get("trials") or []
        same, n, r["step_diffs"] = compare(rec, _jsonl(out_dir(root, j, "deterministic") / "trials.jsonl"))
        r["match"] = [same, n]
        out.append(r)
    return out


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def flip_p(d):
    """Exact sign-flip permutation test of the mean (six operators at most, so at most 64 sign patterns)."""
    n, obs = len(d), abs(sum(d))
    if not n:
        return None
    hits = 0
    for bits in range(2 ** n):
        s = sum(x if bits >> k & 1 else -x for k, x in enumerate(d))
        hits += abs(s) >= obs - 1e-9
    return hits / 2 ** n


def paired(runs, camp, arm, a, b, ref=None):
    """Per run: condition a - condition b of `arm` (in points); with `ref`, minus the same difference of `ref` for the
    same operator and seed. Returns the summary with exact tests, also over the operator means."""
    idx = {(r["arm"], r["operator"], r["seed"]): r for r in runs if r["campaign"] == camp}

    def diff(r):
        x, y = r["cond"].get(a), r["cond"].get(b)
        return None if x is None or y is None else 100 * (x["success"] - y["success"])
    d, by = [], collections.defaultdict(list)
    for (arm_, op, seed), r in sorted(idx.items()):
        if arm_ != arm:
            continue
        v = diff(r)
        if ref is not None:
            q = idx.get((ref, op, seed))
            w = diff(q) if q else None
            v = None if v is None or w is None else v - w
        if v is not None:
            v = round(v, 9)
            d.append(v)
            by[op].append(v)
    if not d:
        return None
    ops = [sum(v) / len(v) for _, v in sorted(by.items())]
    down, up = sum(x < 0 for x in d), sum(x > 0 for x in d)
    return {"n": len(d), "mean": sum(d) / len(d), "up": up, "down": down, "same": len(d) - up - down,
            "sign_p": p3.sign_test(d), "wilcoxon_p": p3.wilcoxon_exact(d), "operators_up": sum(x > 0 for x in ops),
            "operators_down": sum(x < 0 for x in ops), "operator_p": flip_p(ops)}


def is_drop(x):
    return bool(x and x["mean"] <= -DROP_PP and x["down"] >= math.ceil(DROP_PAIRS * x["n"]))


def reading(table):
    """The reading fixed in docs/sampled_ruler.md. table: {arm: {"sampling", "sampling_ruler", "starts": paired(...),
    "det_training": mean deterministic success on the training starts in %}} of one campaign. An arm that solves less
    than FLOOR_PP % of the training starts with its most likely action is judged on the ruler poses instead. Returns
    (verdict, explanation)."""
    have = [a for a in table if table[a]["sampling"] and table[a]["starts"]]
    if not any(a in have for a in IMITATION) or not any(a in have for a in REFERENCE):
        return "incomplete", "at least one arm with and one without imitation are needed"
    floor = [a for a in have if table[a]["det_training"] is not None and table[a]["det_training"] < FLOOR_PP]
    samp = {a: is_drop(table[a]["sampling_ruler" if a in floor else "sampling"]) for a in have}
    start = {a: is_drop(table[a]["starts"]) for a in have}
    im = [a for a in have if a in IMITATION]
    ref = [a for a in have if a in REFERENCE]
    parts = []
    if any(samp[a] for a in im) and not any(samp[a] for a in ref):
        verdict = "sampling"
        parts.append("sampled actions fail for " + ", ".join(a for a in im if samp[a])
                     + " but not for the arms without imitation: the randomness of these policies lowers their success, and the "
                     "ruler overstates how well they act in training")
    elif any(samp.values()):
        verdict = "sampling affects other arms too"
        parts.append("sampled actions also fail without imitation (" + ", ".join(a for a in ref if samp[a])
                     + "): sampling alone does not separate the groups")
    else:
        verdict = "not sampling"
        parts.append("no arm loses much with sampled actions: randomness would not explain a gap between the ruler and "
                     "training; a slow policy or an operator who steps in readily would remain possible")
    if any(start.values()):
        parts.append("with the most likely action, the training starts are much harder than the ruler's poses for "
                     + ", ".join(a for a in have if start[a]) + ": the ruler leaves hard starts out")
    if floor:
        parts.append(f"sampling was judged on the ruler poses for {', '.join(floor)} (below {FLOOR_PP:.0f} % on the "
                     "training starts with the most likely action)")
    return verdict, "; ".join(parts)


def _p(p):
    return "p < 0.001" if p < 0.001 else f"p {p:.3f}"


def _pp(x):
    return "–" if x is None else (f"{x['mean']:+.1f} ({x['up']}/{x['down']}/{x['same']}; {_p(x['wilcoxon_p'])}; "
                                  f"operators {x['operators_up']}/{x['operators_down']}, {_p(x['operator_p'])})")


def render(runs, info):
    L = ["# Sampled-action ruler test: results", "",
         "Generated by `examples/sampled_ruler.py report` from the raw trials. The same weights (the checkpoint at the end "
         "of each run's budget) were scored four ways, without an operator. *Deterministic* = the most likely action (as "
         "the ruler), *sampled* = an action drawn from the policy (as in training). *Ruler poses* = the campaign's own "
         "poses, *training starts* = starts drawn by the simulator's own reset, identical for every run. Success in %; "
         "differences in points as mean (up/down/same; exact Wilcoxon p; operators up/down, exact p over the operator "
         "means). The reading rules were fixed before the test (docs/sampled_ruler.md).", ""]
    if info.get("notes"):
        L += ["**Notes of the run:** " + "; ".join(info["notes"]) + ".", ""]
    out = {"campaigns": {}}
    for camp in CAMPAIGNS:
        cr = [r for r in runs if r["campaign"] == camp]
        if not cr:
            continue
        m = [r["match"] for r in cr if r["match"][1]]
        same, n = sum(x[0] for x in m), sum(x[1] for x in m)
        L += [f"## {camp}", ""]
        if n:
            L += [f"**Check:** the repeated deterministic ruler part equals the recorded one in {same} of {n} trials "
                  f"({100 * same / n:.1f} %); " + _steps_note([d for r in cr for d in r["step_diffs"]]) + ".", ""]
        L += ["| arm | runs | ruler, det. | ruler, sampled | training starts, det. | training starts, sampled | steps to "
              "success on training starts (det. / sampled) |",
              "|---|---|---|---|---|---|---|"]
        table = {}
        for arm in [a for a in ARMS if any(r["arm"] == a for r in cr)]:
            rs = [r for r in cr if r["arm"] == arm]

            def g(key, field="success", pct=True, rs=rs):
                v = _mean([r["cond"][key][field] for r in rs if key in r["cond"]])
                return "–" if v is None else (f"{100 * v:.1f}" if pct else f"{v:.0f}")
            L.append(f"| {arm}{' (imitation)' if arm in IMITATION else ''} | {len(rs)} | {g('ruler/deterministic')} | "
                     f"{g('ruler/sampled')} | {g('training/deterministic')} | {g('training/sampled')} | "
                     f"{g('training/deterministic', 'steps', False)} / {g('training/sampled', 'steps', False)} |")
            det = _mean([r["cond"]["training/deterministic"]["success"] for r in rs if "training/deterministic" in r["cond"]])
            table[arm] = {"det_training": None if det is None else 100 * det,
                          "sampling": paired(runs, camp, arm, "training/sampled", "training/deterministic"),
                          "sampling_ruler": paired(runs, camp, arm, "ruler/sampled", "ruler/deterministic"),
                          "starts": paired(runs, camp, arm, "training/deterministic", "ruler/deterministic"),
                          "sampling_vs_keepall": (paired(runs, camp, arm, "training/sampled", "training/deterministic",
                                                         ref="keepall") if arm != "keepall" else None)}
        L += ["", "| arm | effect of sampling, training starts | effect of sampling, ruler poses | effect of the training "
              "starts, deterministic | effect of sampling on the training starts minus keepall's |", "|---|---|---|---|---|"]
        for arm, t in table.items():
            L.append(f"| {arm} | {_pp(t['sampling'])} | {_pp(t['sampling_ruler'])} | {_pp(t['starts'])} | "
                     f"{_pp(t['sampling_vs_keepall'])} |")
        verdict, why = reading(table)
        L += ["", f"**Reading: {verdict}.** {why[0].upper() + why[1:]}.", ""]
        out["campaigns"][camp] = {"check": [same, n], "arms": table, "reading": verdict, "why": why}
    L += ["## Every run", "", "| campaign | run | checkpoint | ruler det. / sampled | training starts det. / sampled | "
          "steps to success on training starts (det. / sampled) | repeats the record |", "|---|---|---|---|---|---|---|"]
    for r in sorted(runs, key=lambda r: (r["campaign"], ARMS.index(r["arm"]) if r["arm"] in ARMS else 99, r["operator"], r["seed"])):
        def c(key, field="success"):
            x = r["cond"].get(key)
            v = None if x is None else x[field]
            return "–" if v is None else (f"{100 * v:.0f}" if field == "success" else f"{v:.0f}")
        L.append(f"| {r['campaign']} | {r['cell']} | {r['step']} | {c('ruler/deterministic')} / {c('ruler/sampled')} | "
                 f"{c('training/deterministic')} / {c('training/sampled')} | {c('training/deterministic', 'steps')} / "
                 f"{c('training/sampled', 'steps')} | {r['match'][0]} of {r['match'][1]} |")
    return "\n".join(L) + "\n", out


def cmd_report(a):
    runs = load(a.root)
    if not runs:
        print("[sampled] nothing to report in", a.root)
        return 2
    text, out = render(runs, _json(Path(a.root) / "STATUS.json") or {})
    res = Path(a.results)
    res.mkdir(parents=True, exist_ok=True)
    (res / "SAMPLED_RULER_REPORT.md").write_text(text, encoding="utf-8")
    write_json(res / "sampled_ruler.json", out)
    write_json(res / "sampled_ruler_runs.json", runs)
    print(f"[sampled] {len(runs)} runs -> {res / 'SAMPLED_RULER_REPORT.md'}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="score the finished runs (resumable; the source is only read)")
    r.add_argument("--study", choices=sorted(STUDIES), default="phase3", help="whose runs: phase3 (default) or phase4")
    r.add_argument("--source", required=True, help="finished root of the study, e.g. <clone>/runs/phase3")
    r.add_argument("--root", default=str(REPO / "runs" / "sampled_ruler"))
    r.add_argument("--parallel", type=int, default=1, help="ruler processes side by side")
    r.add_argument("--starts", type=int, default=N_STARTS, help="training starts per run and mode")
    r.add_argument("--arms", default=None, help="comma list (default: the study's arms)")
    r.add_argument("--dry", action="store_true", help="check the source and print the first commands only")
    p = sub.add_parser("report", help="tables, paired tests and the reading")
    p.add_argument("--study", choices=sorted(STUDIES), default="phase3")
    p.add_argument("--root", default=str(REPO / "runs" / "sampled_ruler"))
    p.add_argument("--results", default=str(REPO / "results" / "sampled_ruler"))
    a = ap.parse_args(argv)
    configure(a.study)
    if a.cmd == "run" and not a.arms:
        a.arms = ",".join(ARMS)
    return cmd_run(a) if a.cmd == "run" else cmd_report(a)


if __name__ == "__main__":
    raise SystemExit(main())
