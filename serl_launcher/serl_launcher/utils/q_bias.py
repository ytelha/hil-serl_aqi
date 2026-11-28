"""Bias of the critics' value estimate against the true return, measured on the ruler (eval_ruler.py --q_bias).

REDQ (Chen et al. 2021) judges a critic by its normalised estimation bias: the critic's estimate of the action the
policy took, Q(s_t, a_t), minus the discounted return that actually followed, G_t, divided by the mean |G_t|. A
positive bias is over-estimation, which grows with the number of critic updates per environment step and makes
learning unstable; REDQ's ensemble keeps it near zero at G = 20 updates per step, plain SAC does not.

The peg task has a sparse reward: r = 1 on the step that inserts the peg (the episode then ends), 0 otherwise. A ruler
trial runs the frozen deterministic policy from a fixed start pose without help, so for a trial that succeeds after T
steps the return is exact,

    G_t = sum_k gamma^k r_{t+k} = gamma^(T - 1 - t),     t = 0 ... T - 1,

and Q(s_t, a_t) of a perfect critic of that policy equals it. A failed trial has G_t = 0 within its horizon; that is
also what the learner was trained to predict at a time-out (the time-out ends the episode), but the policy might still
have succeeded later, so the bias of failed trials is reported apart. Only numpy here: the critic forward pass is in
eval_ruler.py; this module turns the per-step estimates of one trial into a record and pools records per checkpoint.

Each trial record holds sums, so records pool exactly:
    n, sum_g, sum_g_abs, and per estimate e in (mean over critics, min over critics):
    sum_q[e], sum_err[e] = sum (Q_e - G), sum_err2[e] = sum (Q_e - G)^2, over_one[e] = #(Q_e > 1)
plus sum_sigma (spread of the critics, sigma_Q).
Normalised bias = (sum_err / n) / (sum_g_abs / n); its spread = std of (Q_e - G) / (sum_g_abs / n).
"""

import math

import numpy as np

ESTIMATES = ("mean", "min")      # the actor follows the mean of the critics; the target takes a minimum


def mc_returns(n_steps, success, discount):
    """Discounted return G_t of every step of a ruler trial with the sparse task reward (see the module docstring)."""
    n = int(n_steps)
    if n <= 0:
        return np.zeros(0, dtype=np.float64)
    if not success:
        return np.zeros(n, dtype=np.float64)
    to_end = np.arange(n - 1, -1, -1, dtype=np.float64)          # T - 1 - t
    return float(discount) ** to_end


def trial_record(q, success, discount):
    """Sums of one trial from the critics' estimates q, shape (K, T) (K critics, T steps), or None if empty."""
    q = np.asarray(q, dtype=np.float64)
    if q.ndim == 1:
        q = q[None, :]
    if q.size == 0 or q.shape[1] == 0:
        return None
    t = q.shape[1]
    g = mc_returns(t, success, discount)
    est = {"mean": q.mean(axis=0), "min": q.min(axis=0)}
    rec = {"n": int(t), "success": bool(success), "k": int(q.shape[0]),
           "sum_g": float(g.sum()), "sum_g_abs": float(np.abs(g).sum()),
           "sum_sigma": float(q.std(axis=0).sum()),
           "finite": bool(np.all(np.isfinite(q)))}
    for e, v in est.items():
        err = v - g
        rec[f"sum_q_{e}"] = float(v.sum())
        rec[f"sum_err_{e}"] = float(err.sum())
        rec[f"sum_err2_{e}"] = float((err ** 2).sum())
        rec[f"over_one_{e}"] = int((v > 1.0).sum())
        rec[f"q0_{e}"] = float(v[0])                  # the estimate at the start pose
    rec["g0"] = float(g[0])
    return rec


def _pool(records):
    keys = [k for k in (records[0] if records else {}) if k.startswith(("sum_", "over_one_")) or k == "n"]
    out = {k: 0.0 for k in keys}
    for r in records:
        for k in keys:
            out[k] += float(r.get(k, 0.0))
    return out


def summary(records):
    """Pooled bias of a set of trial records (one checkpoint, or one checkpoint's successful trials)."""
    recs = [r for r in records if r and r.get("n")]
    if not recs:
        return None
    p = _pool(recs)
    n = p["n"]
    scale = p["sum_g_abs"] / n if n else 0.0
    out = {"trials": len(recs), "steps": int(n), "mean_return": p["sum_g"] / n if n else None,
           "mean_sigma": p["sum_sigma"] / n if n else None,
           "all_finite": all(r.get("finite", True) for r in recs)}
    for e in ESTIMATES:
        err = p[f"sum_err_{e}"] / n
        var = max(p[f"sum_err2_{e}"] / n - err ** 2, 0.0)
        out[f"mean_q_{e}"] = p[f"sum_q_{e}"] / n
        out[f"bias_{e}"] = err                                        # in return units
        out[f"normalised_bias_{e}"] = err / scale if scale > 0 else None
        out[f"normalised_bias_std_{e}"] = math.sqrt(var) / scale if scale > 0 else None
        out[f"share_over_one_{e}"] = p[f"over_one_{e}"] / n
    return out


def checkpoint_summary(records):
    """{'success': pooled over the successful trials (exact returns), 'all': over every trial} of one checkpoint."""
    recs = [r for r in records if r]
    return {"success": summary([r for r in recs if r.get("success")]), "all": summary(recs)}
