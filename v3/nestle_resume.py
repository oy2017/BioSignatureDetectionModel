"""Continue a nestle run (method "multi") that ended at a cap of time or of calls, instead of starting it again.

nestle.sample cannot be restarted, but a nested-sampling run is fully described at any iteration by its discarded ("dead") points with their
likelihoods and prior volumes, its live points, and the iteration count. nestle returns exactly these when it stops at a cap: the samples are
the dead points in order, followed by the live points. resume() rebuilds the state from them and runs the same loop as nestle.sample (version
0.2.1, copied line for line below) from the iteration at which the first segment stopped:
  - the evidence log Z and the information h are replayed over the dead points, which gives the values the first segment had before it added
    its live points;
  - the prior volume continues from log(1 - exp(-1/n)) - N/n for N dead points and n live points, as in an uninterrupted run;
  - the bounding ellipsoids are rebuilt from the live points with the point volume exp(-N/n)/n that nestle would use at that iteration;
  - the stopping rule (remaining evidence would raise log Z by less than dlogz) is unchanged.
The one difference from an uninterrupted run is the random-number stream, which is not saved by nestle and is started afresh; the result is a
valid nested-sampling run, not the bit-identical one. checks/nestle_resume_check.py compares resumed and uninterrupted runs on a likelihood
with a known evidence.
"""
import math
import time

import numpy as np
import nestle


def state_from_result(samples, logl, logvol, npoints, lo, hi, ncall):
    """State of a capped run from what nestle returned: samples, logl, logvol (dead points, then the n live points), the prior box and the calls used."""
    samples = np.asarray(samples, float); N = len(logl) - npoints; span = np.where(hi > lo, hi - lo, 1.0)
    return dict(dead_v=samples[:N], dead_logl=np.asarray(logl[:N], float), dead_logvol=np.asarray(logvol[:N], float),
                live_u=np.clip((samples[N:] - lo) / span, 1e-12, 1 - 1e-12), live_logl=np.asarray(logl[N:], float), ncall=int(ncall))


def resume(loglikelihood, prior_transform, state, npoints, maxcall, maxiter, rstate, dlogz=0.5, reevaluate=True, pool=None, queue_size=1, pool_loglikelihood=None, checkpoint=None, every=1800.0):
    """Run nestle's loop on from `state`. With reevaluate, the live points' likelihoods are computed again at their stored positions (needed when
    the positions were stored at lower precision than the likelihoods; costs n calls). Returns a nestle.Result; niter is the number of dead points.

    pool, queue_size: nestle's own parallel evaluation (the `pool` and `queue_size` arguments of nestle.sample). The sampler keeps queue_size proposals
    under evaluation in `pool` (an object with submit(), such as a concurrent.futures executor) and takes them in the order proposed; a proposal made
    under an earlier likelihood bound is uniform within the same ellipsoids and is accepted only if it exceeds the present bound, and the queue is
    emptied whenever the ellipsoids are rebuilt. pool_loglikelihood is the function handed to the pool (it must be importable by the pool's processes).
    checkpoint: called as checkpoint(samples, logl, logvol, ncall) about every `every` seconds with the run's state in the form nestle returns at a cap
    (dead points, then the live points), so that a run that is stopped from outside can be continued by state_from_result and resume."""
    saved_v = [np.array(v) for v in state["dead_v"]]; saved_logl = list(state["dead_logl"]); saved_logvol = list(state["dead_logvol"]); saved_logwt = [a + b for a, b in zip(saved_logvol, saved_logl)]
    N = len(saved_logl); ncall = state["ncall"]
    h = 0.0; logz = -1e300
    for logwt, ll in zip(saved_logwt, saved_logl):          # replay of nestle's update of Z and h
        logz_new = np.logaddexp(logz, logwt); h = math.exp(logwt - logz_new) * ll + math.exp(logz - logz_new) * (h + logz) - logz_new; logz = logz_new
    active_u = np.array(state["live_u"], float); active_v = np.array([prior_transform(u) for u in active_u]); active_logl = np.array(state["live_logl"], float)
    if reevaluate: active_logl = np.array([loglikelihood(v) for v in active_v], float); ncall += npoints
    sampler = nestle.MultiEllipsoidSampler(pool_loglikelihood or loglikelihood, prior_transform, active_u, rstate, {}, queue_size if pool is not None else 1, pool if pool is not None else nestle.FakePool())
    logvol = math.log(1.0 - math.exp(-1.0 / npoints)) - N / npoints
    sampler.update(math.exp(-N / npoints) / npoints)
    it = N; since_update = 0; update_interval = max(1, round(0.6 * npoints)); tlast = time.time()
    while it < maxiter:
        if checkpoint is not None and time.time() - tlast >= every:          # here len(saved_v) == it: the state of a run stopped after `it` iterations
            checkpoint(np.array(saved_v + list(active_v)), np.array(saved_logl + list(active_logl)), np.array(saved_logvol + [saved_logvol[-1]] * npoints), ncall); tlast = time.time()
        worst = np.argmin(active_logl); logwt = logvol + active_logl[worst]
        logz_new = np.logaddexp(logz, logwt); h = math.exp(logwt - logz_new) * active_logl[worst] + math.exp(logz - logz_new) * (h + logz) - logz_new; logz = logz_new
        saved_v.append(np.array(active_v[worst])); saved_logwt.append(logwt); saved_logvol.append(logvol); saved_logl.append(active_logl[worst])
        loglstar = active_logl[worst]; pointvol = math.exp(-it / npoints) / npoints
        if since_update >= update_interval: sampler.update(pointvol); since_update = 0
        u, v, logl, nc = sampler.new_point(loglstar)
        active_u[worst] = u; active_v[worst] = v; active_logl[worst] = logl; ncall += nc; since_update += nc
        logvol -= 1.0 / npoints
        if np.logaddexp(logz, np.max(active_logl) - it / npoints) - logz < dlogz: break
        if ncall > maxcall: break
        it += 1
    sampler.empty_queue(); ndead = len(saved_v); logvol = -ndead / npoints - math.log(npoints)
    for i in range(npoints):
        logwt = logvol + active_logl[i]; logz_new = np.logaddexp(logz, logwt); h = math.exp(logwt - logz_new) * active_logl[i] + math.exp(logz - logz_new) * (h + logz) - logz_new; logz = logz_new
        saved_v.append(np.array(active_v[i])); saved_logwt.append(logwt); saved_logl.append(active_logl[i]); saved_logvol.append(logvol)
    h = max(h, 0.0)
    return nestle.Result([("niter", ndead), ("ncall", ncall), ("logz", logz), ("logzerr", math.sqrt(h / npoints)), ("h", h), ("samples", np.array(saved_v)),
                          ("weights", np.exp(np.array(saved_logwt) - logz)), ("logvol", np.array(saved_logvol)), ("logl", np.array(saved_logl))])
