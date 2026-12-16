"""Check of nestle_resume.resume on a likelihood with a known evidence.

Likelihood: two equal Gaussian peaks of width 0.02 in a 6-dimensional unit box (uniform prior), so that the "multi" method has more than one
ellipsoid to keep. Evidence: Z = (2 pi s^2)^(d/2), the peaks lying well inside the box; ln Z = 3 ln(2 pi 0.0004).
For each of K seeds: (a) an uninterrupted nestle run; (b) the same run stopped at a cap of calls, then continued by resume(), with the live
points stored as float32 as the ladder stores them; (c) the same stopped twice. Reports the mean and scatter of ln Z - truth, the calls and the
posterior mean and spread of the first coordinate and a tail probability (first coordinate more than one width above the upper peak) for each.
Result of 15 December 2026 (100 seeds): ln Z - truth +0.59, +0.61, +0.53 (scatter 0.26 to 0.28) for the three; P(x1 > 0.72) 0.076, 0.075, 0.079 (scatter 0.012; truth 0.079).
On a real case (K2-18 b, Tier-1 sigma, baseline rung; stopped at 2,000 calls, then at a time cap, then continued to the stopping rule): ln Z -82.92 +- 0.22
against -82.72 +- 0.22 uninterrupted; medians of T 241.7 and 241.7 K, log H2O -7.76 and -7.82, log CH4 -5.08 and -5.09.

Usage: python checks/nestle_resume_check.py [K]
"""
import math
import os
import sys

import numpy as np
import nestle

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import nestle_resume as NR

PT = 0.5 * 0.5 * math.erfc(1 / math.sqrt(2)); D = 6; S = 0.02; C1 = np.full(D, 0.3); C2 = np.full(D, 0.7); TRUE = 0.5 * D * math.log(2 * math.pi * S * S); NPTS = 100


def loglike(x): return float(np.logaddexp(-0.5 * np.sum((x - C1) ** 2) / S ** 2, -0.5 * np.sum((x - C2) ** 2) / S ** 2) - math.log(2))


def prior(u): return u


def summary(res):
    w = res.weights / res.weights.sum(); x = res.samples[:, 0]; m = float(np.sum(w * x)); return res.logz - TRUE, res.logzerr, res.ncall, m, float(np.sqrt(np.sum(w * (x - m) ** 2))), float(w[x > 0.72].sum())


def capped_then_resumed(seed, caps):
    res = nestle.sample(loglike, prior, D, method="multi", npoints=NPTS, maxcall=caps[0], rstate=np.random.RandomState(seed))
    for k, cap in enumerate(list(caps[1:]) + [10 ** 9]):
        st = NR.state_from_result(res.samples.astype(np.float32), res.logl, res.logvol, NPTS, np.zeros(D), np.ones(D), res.ncall)
        res = NR.resume(loglike, prior, st, NPTS, cap, 10 ** 9, np.random.RandomState(seed + 1000 * (k + 1)))
    return res


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 20; rows = {"uninterrupted": [], "stopped once, resumed": [], "stopped twice, resumed": []}
    for s in range(K):
        rows["uninterrupted"].append(summary(nestle.sample(loglike, prior, D, method="multi", npoints=NPTS, rstate=np.random.RandomState(s))))
        rows["stopped once, resumed"].append(summary(capped_then_resumed(s, [1500])))
        rows["stopped twice, resumed"].append(summary(capped_then_resumed(s, [800, 2500])))
    print(f"true ln Z = {TRUE:.3f}; {K} seeds; {NPTS} live points; first coordinate: true mean 0.5, true spread {math.sqrt(0.04 + S * S):.4f}")
    for name, r in rows.items():
        r = np.array(r); print(f"{name:24s} ln Z - truth: mean {r[:, 0].mean():+.3f}, scatter {r[:, 0].std(ddof=1):.3f} (reported error {r[:, 1].mean():.3f}); calls {r[:, 2].mean():.0f}; "
                               f"mean of x1 {r[:, 3].mean():.3f} (scatter {r[:, 3].std(ddof=1):.3f}); spread of x1 {r[:, 4].mean():.4f}; P(x1 > 0.72) {r[:, 5].mean():.4f} (scatter {r[:, 5].std(ddof=1):.4f}; truth {PT:.4f})")


if __name__ == "__main__":
    main()
