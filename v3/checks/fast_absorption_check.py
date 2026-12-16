"""Bit-for-bit check of fast_absorption against TauREx's own opacity sum, on the models of the retrieval ladder.

For each planet and rung given, builds the model of the rung as ladder_retrieval.py does and draws N parameter points: half uniformly from the prior box,
half from the saved posterior samples of the run where they exist. Each point is computed twice in the same process, with TauREx's own prepare_each and
with the replacement, and the two results are compared with np.array_equal on the native-grid transit depth, on the optical depth of every layer, and on
the binned spectrum the likelihood uses. Two further points per model put the temperature below and above the opacity tables' range, which the
replacement must pass to TauREx's own branches. Also reports the time per model of each.

Result of 16 December 2026 (20 points per model; four planets; rungs L0, L1, L2, L2t, L3, L4, L5, L6, L3a, L3m): 880 of 880 points identical to the last
bit, both without numba and with numba 0.68.1. Time per model of the combined rung L5 on WASP-39 b, with five other processes at work: 256 ms with
TauREx's sum and numba, 129 ms with the replacement and numba (about 390 ms with TauREx's sum without numba, as the ladder ran until this date).

Usage: python checks/fast_absorption_check.py [N] [--planets ...] [--rungs ...]
"""
import argparse
import os
import sys
import time
import warnings

import numpy as np

warnings.filterwarnings("ignore")
V3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, V3); os.chdir(V3)
import fast_absorption as FA  # noqa: E402
import ladder_retrieval as L  # noqa: E402


def run(tm, put, x, k, edges, T=None):
    if not put(x): return None
    if T is not None: tm["T"] = T
    wn, d, tau = tm.model()[:3]; w = 1e4 / np.asarray(wn, float); o = np.argsort(w); dd = np.asarray(d, float)[o]; w = w[o]; m = (w >= L.FM.WL_MIN) & (w <= L.FM.WL_MAX)
    return np.array(d), np.array(tau), L.bin_native(dd[m][None, :], w[m], edges)[0] + x[k]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("n", nargs="?", type=int, default=30); ap.add_argument("--planets", nargs="*", default=["WASP-39b", "TOI-270d", "K2-18b", "GJ1214b"]); ap.add_argument("--rungs", nargs="*", default=["L0", "L5", "L6"]); a = ap.parse_args()
    try:
        import numba; nb = "numba " + numba.__version__
    except ImportError: nb = "no numba"
    print(f"{nb}; {a.n} points per model, plus two beyond the tables' temperature range"); bad = 0; tot = 0
    for pl in a.planets:
        for rung in a.rungs:
            r, obs, sig, meas, edges = L.target(pl, "tier1"); tm, names, lo, hi, put, free = L.setup(r, rung); k = names.index("offset"); rs = np.random.RandomState(7); X = list(lo + rs.rand(a.n - a.n // 2, len(lo)) * (hi - lo))
            f = os.path.join(L.OUT, "samples", f"{pl}_tier1_{rung}.npz")
            if os.path.exists(f) and np.load(f)["samples"].shape[1] == len(lo): z = np.load(f)["samples"].astype(float); X += list(z[rs.choice(len(z), a.n // 2)])
            else: X += list(lo + rs.rand(a.n // 2, len(lo)) * (hi - lo))
            pts = [(x, None) for x in X] + [(X[0], 60.0), (X[0], 3200.0)]; same = 0; n = 0; t = [0.0, 0.0]
            for x, T in pts:
                FA.disable(); t0 = time.time(); A = run(tm, put, x, k, edges, T); t[0] += time.time() - t0; FA.enable(); t0 = time.time(); B = run(tm, put, x, k, edges, T); t[1] += time.time() - t0; FA.disable()
                if A is None and B is None: continue
                n += 1; same += int(A is not None and B is not None and all(np.array_equal(u, v, equal_nan=True) for u, v in zip(A, B)))
            tot += n; bad += n - same; print(f"{pl:9s} {rung:3s} {len(lo):2d} parameters: {same} of {n} computed points identical to the last bit; {1000 * t[0] / len(pts):.0f} ms per model with TauREx's sum, {1000 * t[1] / len(pts):.0f} ms with the replacement", flush=True)
    print(f"total: {tot - bad} of {tot} identical"); sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
