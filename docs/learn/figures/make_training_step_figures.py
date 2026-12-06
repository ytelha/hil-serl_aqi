"""Figures of docs/learn/08_one_training_step.md (plain SVG, no plotting library):

    python docs/learn/figures/make_training_step_figures.py

fig08_1_timeline.svg     steps over wall-clock time: asynchronous vs fixed update ratio, slow vs fast GPU
fig08_2_updates.svg      critic and actor gradient updates per environment step, per regime
fig08_3_batch.svg        one batch of 256 transitions and which loss uses which part
fig08_4_weights.svg      imitation weight and replay priority as functions of the score

The timeline is a model, not a measurement: it uses the measured learner speeds (0.45 learner steps per env step on
the first machine and 2.6 on the H100, both at 10 Hz; serl_launcher/utils/update_ratio.py) and the actor/learner rules
of the code (ship at episode end; with the fixed ratio the actor waits for all but the newest episode and the learner
never runs ahead of the data). The unpaced simulator speed (40 steps/s) and the episode length (120 steps) are
assumptions for the picture.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK, INK2, GRID, BG = "#1d2730", "#55626d", "#dfe5ea", "#ffffff"
ENV, LRN, ACC3, ACC4 = "#0072B2", "#D55E00", "#009E73", "#E69F00"   # Okabe-Ito (colour-blind safe)
FONT = "font-family='Inter, Segoe UI, Helvetica, Arial, sans-serif'"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&#39;")


def text(x, y, s, size=12, fill=INK, anchor="start", weight="normal", extra=""):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' "
            f"font-weight='{weight}' {FONT} {extra}>{esc(s)}</text>")


def svg(w, h, body, title):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' role='img' "
            f"aria-label='{esc(title)}'><title>{esc(title)}</title><rect width='{w}' height='{h}' fill='{BG}'/>"
            + "".join(body) + "</svg>\n")


# ---------------------------------------------------------------------------- the actor/learner model
def simulate(mode, learner_rate, sim_rate=40.0, seconds=60.0, dt=0.005, ep_len=120, ratio=1.0, starts=100):
    """Cumulative env steps and learner steps over wall-clock time, following the code's rules."""
    env = ep = upd = 0
    shipped, received = [], 0
    a_acc = l_acc = 0.0
    rows, ships, pubs = [], [], []
    t, next_rec = 0.0, 0.0
    while t <= seconds + 1e-9:
        rate = 10.0 if mode == "async" else sim_rate
        target = ratio * shipped[-2] if (mode == "fixed" and len(shipped) >= 2) else 0.0
        if mode == "async" or upd >= target:
            a_acc += rate * dt
        while a_acc >= 1.0:
            a_acc -= 1.0
            env += 1
            ep += 1
            if ep == ep_len:
                ep = 0
                shipped.append(env)
                received = env
                ships.append((t, env))
        can = received >= starts and (mode == "async" or upd < ratio * received)
        if can:
            l_acc += learner_rate * dt
            while l_acc >= 1.0 and (mode == "async" or upd < ratio * received):
                l_acc -= 1.0
                upd += 1
                if upd % 50 == 0:
                    pubs.append((t, upd))
        else:
            l_acc = 0.0
        if t >= next_rec:
            rows.append((t, env, upd))
            next_rec += 0.25
        t += dt
    return rows, ships, pubs


def panel(x0, y0, w, h, title, sub, rows, ships, pubs, note):
    b = [text(x0, y0 - 26, title, 13, weight="600"), text(x0, y0 - 10, sub, 11, INK2)]
    ymax = max(max(r[1], r[2]) for r in rows)
    step = 10 ** max(0, int(math.log10(max(ymax, 1))))
    for m in (1, 2, 2.5, 5, 10):
        if ymax / (step * m) <= 5:
            step *= m
            break
    ytop = math.ceil(ymax / step) * step
    X = lambda t: x0 + 44 + (w - 54) * t / 60.0
    Y = lambda v: y0 + h - 24 - (h - 34) * v / ytop
    k = 0
    while k * step <= ytop + 1e-9:
        v = k * step
        b.append(f"<line x1='{X(0):.1f}' x2='{X(60):.1f}' y1='{Y(v):.1f}' y2='{Y(v):.1f}' stroke='{GRID}'/>")
        b.append(text(X(0) - 6, Y(v) + 4, f"{int(v):,}".replace(",", " "), 10, INK2, "end"))
        k += 1
    for s in range(0, 61, 10):
        b.append(text(X(s), y0 + h - 8, f"{s} s", 10, INK2, "middle"))
    for idx, color in ((1, ENV), (2, LRN)):
        pts = " ".join(f"{X(r[0]):.1f},{Y(r[idx]):.1f}" for r in rows)
        b.append(f"<polyline points='{pts}' fill='none' stroke='{color}' stroke-width='2'/>")
    for t, v in ships:
        b.append(f"<path d='M{X(t):.1f},{Y(v) - 9:.1f} l-4,-7 h8 z' fill='{ENV}'/>")
    for t, v in pubs:
        b.append(f"<circle cx='{X(t):.1f}' cy='{Y(v):.1f}' r='2.6' fill='{BG}' stroke='{LRN}' stroke-width='1.4'/>")
    b.append(text(x0 + 52, y0 + 6, note, 11, INK, extra="font-style='italic'"))
    return b


def fig_timeline():
    body = []
    cfg = [
        ("Asynchronous loop, first machine (Sep–Oct)", "actor paced at 10 Hz; laptop GPU learner ≈ 4.5 steps/s",
         simulate("async", 4.5), "≈ 0.45 learner steps per env step"),
        ("Asynchronous loop, cluster H100 (test)", "actor paced at 10 Hz; learner ≈ 26 steps/s",
         simulate("async", 26.0), "≈ 2.6 learner steps per env step"),
        ("Fixed ratio U = 1, first machine (since 24 Oct)", "no pacing; the slower side sets the pace",
         simulate("fixed", 4.5), "exactly 1 learner step per env step"),
        ("Fixed ratio U = 1, a learner 3× faster", "same steps, same learning per step, less wall-clock",
         simulate("fixed", 13.5), "exactly 1; the run just ends sooner"),
    ]
    W, H, PW, PH = 960, 700, 440, 250
    for i, (ti, su, (rows, ships, pubs), note) in enumerate(cfg):
        x0 = 30 + (i % 2) * (PW + 40)
        y0 = 104 + (i // 2) * (PH + 66)
        body += panel(x0, y0, PW, PH, ti, su, rows, ships, pubs, note)
    lx = 30
    body.append(text(lx, 24, "Steps over wall-clock time: who sets the pace", 15, weight="700"))
    items = [("line", ENV, "environment steps (actor)"), ("line", LRN, "learner steps"),
             ("tri", ENV, "episode shipped to the learner"), ("dot", LRN, "weights sent to the actor (every 50 learner steps)")]
    x = lx
    for kind, c, lab in items:
        if kind == "line":
            body.append(f"<line x1='{x}' x2='{x + 18}' y1='44' y2='44' stroke='{c}' stroke-width='2.4'/>")
        elif kind == "tri":
            body.append(f"<path d='M{x + 9},{48} l-4,-7 h8 z' fill='{c}'/>")
        else:
            body.append(f"<circle cx='{x + 9}' cy='44' r='3' fill='{BG}' stroke='{c}' stroke-width='1.5'/>")
        body.append(text(x + 24, 48, lab, 11))
        x += 30 + 6.3 * len(lab)
    body.append(text(30, H - 8, "Model from the code's rules and the measured learner speeds; the unpaced simulator "
                     "speed (40 steps/s) and the 120-step episodes are assumptions.", 10, INK2))
    (OUT / "fig08_1_timeline.svg").write_text(svg(W, H, body, "Steps over wall-clock time"), encoding="utf-8")


def fig_updates():
    rows = [("First machine, asynchronous (Sep–Oct)", 0.45 * 2, 0.45),
            ("E2HiL on the H100, asynchronous", 1.3 * 2, 1.3),
            ("Every campaign since 24 Oct (fixed ratio, cta 2)", 2.0, 1.0),
            ("Cluster H100, asynchronous (test)", 2.6 * 2, 2.6),
            ("Update-ratio pilot g20 arms = REDQ", 20.0, 1.0)]
    W, H = 900, 330
    x0, x1, y0, bh, gap = 330, 790, 70, 22, 18
    X = lambda v: x0 + (x1 - x0) * v / 20.0
    b = [text(30, 26, "Gradient updates per environment step", 15, weight="700"),
         text(30, 46, "critic updates = learner steps per env step × cta_ratio; actor updates = learner steps per env step",
              11, INK2)]
    for v in (0, 5, 10, 15, 20):
        b.append(f"<line x1='{X(v):.1f}' x2='{X(v):.1f}' y1='{y0 - 8}' y2='{y0 + len(rows) * (bh + gap)}' stroke='{GRID}'/>")
        b.append(text(X(v), y0 + len(rows) * (bh + gap) + 14, str(v), 10, INK2, "middle"))
    for i, (lab, crit, act) in enumerate(rows):
        y = y0 + i * (bh + gap)
        b.append(text(x0 - 10, y + 15, lab, 12, INK, "end"))
        b.append(f"<rect x='{X(0):.1f}' y='{y}' width='{X(crit) - X(0):.1f}' height='{bh / 2 + 2}' rx='2' fill='{ENV}'/>")
        b.append(f"<rect x='{X(0):.1f}' y='{y + bh / 2 + 4}' width='{max(X(act) - X(0), 1.5):.1f}' height='{bh / 2 - 2}' "
                 f"rx='2' fill='{LRN}'/>")
        b.append(text(X(crit) + 6, y + 11, f"{crit:g} critic", 11, INK))
        b.append(text(X(act) + 6, y + bh + 1, f"{act:g} actor", 11, INK2))
    b.append(text(30, H - 10, "Learner speeds measured with the asynchronous loop (finding F3); the fixed ratio "
                  "holds them by construction. The second machine (RTX 5090) only ever ran the fixed ratio.", 10, INK2))
    (OUT / "fig08_2_updates.svg").write_text(svg(W, H, b, "Gradient updates per environment step"), encoding="utf-8")


def fig_batch():
    W, H = 900, 360
    x0, x1 = 230, 870
    mid = (x0 + x1) / 2
    b = [text(30, 26, "One batch of 256 transitions, and which loss uses which part", 15, weight="700")]
    y = 52
    b.append(f"<rect x='{x0}' y='{y}' width='{mid - x0 - 2}' height='34' fill='{ENV}' opacity='0.85'/>")
    b.append(f"<rect x='{mid + 2}' y='{y}' width='{x1 - mid - 2}' height='34' fill='{ACC3}' opacity='0.85'/>")
    b.append(text((x0 + mid) / 2, y + 22, "128 from the online buffer", 12, BG, "middle", "600"))
    b.append(text((mid + x1) / 2, y + 22, "128 from the demo + intervention buffer", 12, BG, "middle", "600"))
    b.append(text(x0 - 10, y + 22, "the batch", 12, INK, "end", "600"))
    b.append(text((x0 + mid) / 2, y + 52, "every executed step: robot steps and takeover steps; uniform draw", 11, INK2,
                  "middle"))
    b.append(text((mid + x1) / 2, y + 52, "demonstrations + takeovers (the kept ones in grading arms)", 11, INK2,
                  "middle"))
    rows = [("critic loss", [(x0, x1, ENV, "all 256; each critic only on its bootstrap share (p = 0.8) in the ensemble")]),
            ("actor RL term", [(x0, x1, LRN, "all 256 states; the action is re-sampled from π, so only s is used")]),
            ("imitation term", [(mid + 2, x1, ACC4, "bc arms only: takeover transitions, weighted by w")]),
            ("importance weights", [(mid + 2, x1, INK2, "re-weight arm only: the prioritised half")])]
    for i, (lab, segs) in enumerate(rows):
        yy = 150 + i * 46
        b.append(text(x0 - 10, yy + 15, lab, 12, INK, "end"))
        b.append(f"<rect x='{x0}' y='{yy}' width='{x1 - x0}' height='22' fill='none' stroke='{GRID}'/>")
        for a, c, color, note in segs:
            b.append(f"<rect x='{a}' y='{yy}' width='{c - a}' height='22' fill='{color}' opacity='0.75'/>")
            b.append(text(a + 8, yy + 15, note, 11, BG if color != ACC4 else INK, weight="600"))
    b.append(text(30, H - 10, "Images get a random crop (4 px padding) before every update. Demos never enter the "
                  "imitation term (their weight is 0); autonomous steps have intervention_mask 0.", 10, INK2))
    (OUT / "fig08_3_batch.svg").write_text(svg(W, H, b, "One batch of 256 transitions"), encoding="utf-8")


def fig_weights():
    W, H = 900, 340
    b = [text(30, 26, "What a takeover's score changes", 15, weight="700")]

    def axes(x0, y0, w, h, xlab, ylab, ymax, yticks, title):
        out = [text(x0, y0 - 12, title, 13, weight="600")]
        X = lambda v: x0 + 40 + (w - 50) * (v + 3) / 6.0
        Y = lambda v: y0 + h - 30 - (h - 40) * v / ymax
        for v in yticks:
            out.append(f"<line x1='{X(-3):.1f}' x2='{X(3):.1f}' y1='{Y(v):.1f}' y2='{Y(v):.1f}' stroke='{GRID}'/>")
            out.append(text(X(-3) - 6, Y(v) + 4, f"{v:g}", 10, INK2, "end"))
        for v in (-3, -2, -1, 0, 1, 2, 3):
            out.append(text(X(v), y0 + h - 14, f"{v:g}", 10, INK2, "middle"))
        out.append(text(X(0), y0 + h + 2, xlab, 11, INK2, "middle"))
        return out, X, Y

    o, X, Y = axes(30, 70, 410, 240, "score B (standardised)", "imitation weight w", 1.0, (0, 0.25, 0.5, 0.75, 1.0),
                   "Imitation weight  w = clip(σ(γ·B), 0.05, 1)")
    b += o
    for gam, color, lab in ((0.0, ACC3, "γ = 0 (the bc arms): w = 0.5 for all"), (2.0, LRN, "γ = 2 (default)")):
        pts = []
        for i in range(121):
            q = -3 + 6 * i / 120
            w = min(max(1 / (1 + math.exp(-gam * q)), 0.05), 1.0)
            pts.append(f"{X(q):.1f},{Y(w):.1f}")
        b.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{color}' stroke-width='2.2'/>")
    b.append(text(X(0.35), Y(0.40), "γ = 0 (bc arms): 0.5 for every kept takeover", 11, ACC3))
    b.append(text(X(-2.9), Y(0.12), "γ = 2 (default)", 11, LRN))

    o, X, Y = axes(480, 70, 410, 240, "score q = B / running mean of positive B", "relative replay probability",
                   8.0, (0, 2, 4, 6, 8), "Replay priority vs a demonstration (re-weight arm)")
    b += o
    pts = []
    for i in range(121):
        q = -3 + 6 * i / 120
        p = ((0.05 + 0.1 + max(q, 0)) / 0.15) ** 0.6
        pts.append(f"{X(q):.1f},{Y(p):.1f}")
    b.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{ENV}' stroke-width='2.2'/>")
    b.append(text(X(-2.9), Y(1.6), "score ≤ 0: same chance as a demo", 11, ENV))
    b.append(text(X(-2.9), Y(7.0), "p = (ε + |δ| + η·max(q, 0))^α", 11, ENV))
    b.append(text(X(-2.9), Y(6.3), "ε 0.05, |δ| 0.1, η 1, α 0.6", 11, INK2))
    (OUT / "fig08_4_weights.svg").write_text(svg(W, H, b, "What a takeover's score changes"), encoding="utf-8")


if __name__ == "__main__":
    fig_timeline()
    fig_updates()
    fig_batch()
    fig_weights()
    print("wrote", ", ".join(sorted(p.name for p in OUT.glob("fig08_*.svg"))))
