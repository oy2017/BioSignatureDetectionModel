"""Bias of the two nested samplers of the ladder on a 15-dimensional likelihood with a known evidence, at the ladder's 100 live points.

Likelihood: a Gaussian in the 15-dimensional unit box with correlated axes whose widths run from 0.002 to 0.06 (a fixed random rotation), not
normalised, so that Z = sqrt(det(2 pi C)); the box contains it. Samplers: nestle 0.2.1, method "multi" (rejection from ellipsoids around the live
points), as in every run of the ladder but one; dynesty with multi-ellipsoid bounds and random-slice sampling, with 18 slices per new point (dynesty's
default, 3 + ndim) and with 45, as used for WASP-39 b at JWST errors on rung L5. All with 100 live points and the stopping rule dlogz < 0.5.

Result of 16 December 2026 (20 seeds each; dynesty 3.2.0), ln Z - truth as mean (standard error), scatter between seeds, the sampler's own error:
    nestle, multi          +2.39 (0.09)   0.40   0.66      10 calls per iteration
    dynesty, 18 slices     +1.55 (0.18)   0.79   0.67      89
    dynesty, 45 slices     +0.29 (0.14)   0.60   0.68     221
The posterior spread along the widest axis is 0.99, 0.98 and 1.00 of the true one. So with 100 live points in 15 dimensions nestle's ln Z is too high by
about 2.4, more than its reported error: its ellipsoids, built from 100 points, leave out part of the region the likelihood bound allows, and the prior
volume then shrinks faster than the sampler assumes. The posterior is not narrowed. In the ladder the combined rungs (13 to 15 parameters, 100 live
points) are compared with the baseline (7 parameters, 200 live points) by a difference of ln Z, and a difference of a few units between them is within
this bias and is not interpreted; the differences at JWST errors on WASP-39 b and TOI-270 d are of tens to hundreds. (On the 6-dimensional two-peak
likelihood of checks/nestle_resume_check.py nestle's bias at 100 live points is +0.6.)

Usage: python checks/sampler_bias_check.py [K]
"""
import math
import sys
import warnings

import numpy as np
import nestle
import dynesty

warnings.filterwarnings("ignore")
D = 15; rs = np.random.RandomState(3); Q, _ = np.linalg.qr(rs.randn(D, D)); SD = np.exp(np.linspace(math.log(0.002), math.log(0.06), D)); C = Q @ np.diag(SD ** 2) @ Q.T; CI = np.linalg.inv(C); MU = np.full(D, 0.5)
TRUE = 0.5 * np.linalg.slogdet(2 * math.pi * C)[1]


def loglike(x): d = x - MU; return float(-0.5 * d @ CI @ d)


def prior(u): return u


def summary(samples, w, logz, logzerr, ncall):
    w = w / w.sum(); x = samples @ Q[:, -1]; m = np.sum(w * x); return logz - TRUE, logzerr, ncall, len(w) - 100, math.sqrt(np.sum(w * (x - m) ** 2)) / SD[-1]


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 20; rows = {"nestle, multi": [], "dynesty, 18 slices": [], "dynesty, 45 slices": []}
    for s in range(K):
        r = nestle.sample(loglike, prior, D, method="multi", npoints=100, rstate=np.random.RandomState(100 + s)); rows["nestle, multi"].append(summary(r.samples, r.weights, r.logz, r.logzerr, r.ncall))
        for sl in (18, 45):
            sm = dynesty.NestedSampler(loglike, prior, D, nlive=100, bound="multi", sample="rslice", slices=sl, rstate=np.random.default_rng(100 + s)); sm.run_nested(dlogz=0.5, print_progress=False); r = sm.results
            rows[f"dynesty, {sl} slices"].append(summary(r.samples, np.exp(r.logwt - r.logz[-1]), float(r.logz[-1]), float(r.logzerr[-1]), int(np.sum(r.ncall))))
    print(f"true ln Z = {TRUE:.3f}; {K} seeds; 100 live points; nestle {nestle.__version__}, dynesty {dynesty.__version__}")
    for name, o in rows.items():
        o = np.array(o); print(f"{name:20s} ln Z - truth: mean {o[:, 0].mean():+.3f} (s.e. {o[:, 0].std(ddof=1) / math.sqrt(K):.3f}), scatter {o[:, 0].std(ddof=1):.3f}, reported error {o[:, 1].mean():.3f}; calls {o[:, 2].mean():.0f}; "
                               f"calls per iteration {o[:, 2].mean() / o[:, 3].mean():.0f}; posterior spread along the widest axis over the truth {o[:, 4].mean():.3f} (scatter {o[:, 4].std(ddof=1):.3f})")


if __name__ == "__main__":
    main()
