"""Check of dynesty's random-slice nested sampling, as the ladder uses it, on the likelihood with a known evidence of checks/nestle_resume_check.py.

One run of the ladder (WASP-39 b, JWST errors, rung L5: 15 parameters) could not be finished with nestle: after 2,100 iterations its rejection step,
which draws from ellipsoids around the live points, accepted about one proposal in 2,200, and the rate was falling. That run is made with dynesty
(Speagle 2020) instead: multi-ellipsoid bounds, random-slice sampling (sample="rslice", dynesty's default of 3 + ndim slices per new point), the same
number of live points, prior, likelihood and stopping rule (remaining evidence below 0.5 in ln Z).

For each of K seeds this script runs, on two equal Gaussian peaks of width 0.02 in a 6-dimensional unit box (ln Z = 3 ln(2 pi 0.0004)): nestle as in the
ladder (method "multi", 100 live points) and dynesty as above, and reports the mean and scatter of ln Z - truth, the calls, and the posterior mean, spread
and tail probability of the first coordinate.

Result of 16 December 2026 (50 seeds; dynesty 3.2.0, 9 slices per new point): ln Z - truth +0.57 (scatter 0.31) for nestle and +0.13 (scatter 0.38)
for dynesty; P(x1 > 0.72) 0.074 and 0.081 (truth 0.079). The mean of x1, which measures the split of the posterior between the two peaks, scatters by
0.011 between nestle's runs and by 0.096 between dynesty's: with slice sampling a new point stays in the peak of the live point it starts from, so the
number of live points in each of two separated peaks drifts, and the share of each peak in one run is uncertain (it is right on average). A posterior
from this sampler is therefore examined for separated modes before its numbers are used; for a single connected mode the drift does not arise.
checks/sampler_bias_check.py compares the samplers in 15 dimensions and sets the number of slices.
On a real case (K2-18 b, Tier-1 sigma, baseline rung, 7 parameters; dynesty with 100 live points and four processes, killed after a checkpoint and
restored, which then ran to dynesty's default rule, dlogz 0.11, because the restore did not pass the rule on; since corrected): ln Z -83.55 +- 0.23
against nestle's -82.72 +- 0.22 with 200 live points; medians of T 238.9 and 241.7 K, log H2O -7.96 and -7.82, log CH4 -5.18 and -5.09; probability
that CH4 exceeds 1e-4, 0.12 and 0.17; chi-squared per bin of the best sample 1.403 and 1.409; 137,744 calls against 7,025.

Usage: python checks/dynesty_check.py [K]
"""
import math
import sys
import warnings

import numpy as np
import nestle
import dynesty

warnings.filterwarnings("ignore")
D = 6; S = 0.02; C1 = np.full(D, 0.3); C2 = np.full(D, 0.7); TRUE = 0.5 * D * math.log(2 * math.pi * S * S); NPTS = 100; PT = 0.5 * 0.5 * math.erfc(1 / math.sqrt(2))


def loglike(x): return float(np.logaddexp(-0.5 * np.sum((x - C1) ** 2) / S ** 2, -0.5 * np.sum((x - C2) ** 2) / S ** 2) - math.log(2))


def prior(u): return u


def summary(samples, w, logz, logzerr, ncall):
    w = w / w.sum(); x = samples[:, 0]; m = float(np.sum(w * x)); return logz - TRUE, logzerr, ncall, m, float(np.sqrt(np.sum(w * (x - m) ** 2))), float(w[x > 0.72].sum())


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 20; rows = {"nestle, multi-ellipsoid rejection": [], "dynesty, random slices": []}
    for s in range(K):
        r = nestle.sample(loglike, prior, D, method="multi", npoints=NPTS, rstate=np.random.RandomState(s)); rows["nestle, multi-ellipsoid rejection"].append(summary(r.samples, r.weights, r.logz, r.logzerr, r.ncall))
        sm = dynesty.NestedSampler(loglike, prior, D, nlive=NPTS, bound="multi", sample="rslice", rstate=np.random.default_rng(s)); sm.run_nested(dlogz=0.5, print_progress=False); r = sm.results
        rows["dynesty, random slices"].append(summary(r.samples, np.exp(r.logwt - r.logz[-1]), float(r.logz[-1]), float(r.logzerr[-1]), int(np.sum(r.ncall))))
    print(f"dynesty {dynesty.__version__}; true ln Z = {TRUE:.3f}; {K} seeds; {NPTS} live points; first coordinate: true mean 0.5, true spread {math.sqrt(0.04 + S * S):.4f}")
    for name, r in rows.items():
        r = np.array(r); print(f"{name:34s} ln Z - truth: mean {r[:, 0].mean():+.3f}, scatter {r[:, 0].std(ddof=1):.3f} (reported error {r[:, 1].mean():.3f}); calls {r[:, 2].mean():.0f}; "
                               f"mean of x1 {r[:, 3].mean():.3f} (scatter {r[:, 3].std(ddof=1):.3f}); spread of x1 {r[:, 4].mean():.4f}; P(x1 > 0.72) {r[:, 5].mean():.4f} (scatter {r[:, 5].std(ddof=1):.4f}; truth {PT:.4f})")


if __name__ == "__main__":
    main()
