"""The reference retrieval on real spectra with its assumptions relaxed one at a time (REVISION2_PLAN.md, E2; REVISION_EXPECTATIONS.md, AG9 to AG15).

The baseline (L0) is the retrieval of panel_retrieval.py: CH4, H2O, CO2 and NH3 free over 10^-9 to 10^-2 in H2/He, an isothermal temperature over
0.7 to 1.05 of the catalogue's, a grey cloud top between 5e2 and 1e6 Pa, the radius fixed at the catalogue's and an additive depth offset free.
Each rung relaxes one assumption, alone, and L5 relaxes all of them:
  L1   the radius free, 0.8 to 1.2 of the catalogue's
  L2   the four abundances over 10^-12 to 10^-0.3 (the mean molecular weight follows the composition, as it always does in this model)
  L3   aerosols: the cloud top free up to 1 Pa, and a power-law haze (cross-section at 1 um and slope free)
  L3a  the cloud top free up to 1 Pa only                         (not in the committed expectations; run to split L3)
  L3m  as L3 with the study's Lee-Mie haze, density free, in place of the power law   (not in the committed expectations)
  L4   added absorbers, each free over the same range as the four gases: CO, SO2 and H2S, and for a giant planet Na and K
  L5   L1 to L4 together
  L2t  the temperature prior widened to 0.3 to 1.5 of the catalogue's        (added 2026-12-13 after the expectations were committed and before
  L6   L5 with the temperature prior widened as in L2t                        any rung ran: 0.7 of WASP-39 b's catalogue temperature is 819 K,
                                                                               above most published terminator temperatures, 666 to 812 K)
The spectrum is the reduction's converted 104-bin spectrum with the filled bins given no weight, read at two precisions: its JWST per-bin errors
('jwst'), and Ariel's Tier-1 sigma in the likelihood with the measured depths unchanged ('tier1'), as in panel_retrieval.py.
With --sim <tag> the observed depths are replaced by spectra simulated from the best-fitting model of a finished run (--sim-from, default L5 at
JWST precision) with Tier-1 noise added to the measured bins (AG13).

Sampler: nestle, multi-ellipsoid, 200 live points (the baseline's 100 is too few for up to 15 free parameters; L0 is rerun at 200 so that the
rungs are comparable). Opacities: Exo-Transmit tables; SO2, H2S, Na and K were added to data/opacities on 2026-12-13 from the same source.

Usage: OMP_NUM_THREADS=1 python ladder_retrieval.py --planets WASP-39b --rungs L0 L1 --prec jwst tier1 --jobs 9
Writes results/ladder/ladder.csv (one row per run) and results/ladder/samples/<planet>_<precision>_<rung>[_sim<k>].npz.
"""
import argparse
import json
import os
import sys
import time
import warnings
import zlib

import numpy as np
import pandas as pd
from joblib import Parallel, delayed

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
from bin_spectra import bin_native  # noqa: E402
from common import DATA, RESULTS, SEED  # noqa: E402
import alfnoor_faithful as AF  # noqa: E402
import forward_model as FM  # noqa: E402
import jwst_to_ariel as J  # noqa: E402
import router_real as RR  # noqa: E402

OUT = os.path.join(RESULTS, "ladder"); os.makedirs(os.path.join(OUT, "samples"), exist_ok=True); MOLS = ["CH4", "H2O", "CO2", "NH3"]; BASE = lambda s: s.replace("-alt", "").replace("-hu", "").replace("-hm", "")
THRESH = -4.0; T_RANGE = (0.7, 1.05); T_WIDE = (0.3, 1.5); LOGP = (np.log10(5e2), 6.0); AB = (-9.0, -2.0); OFFSET = 0.02      # the baseline's values (identifiability.py; panel_retrieval.REAL_OFFSET)
AB_WIDE = (-12.0, -0.3); LOGP_WIDE = (0.0, 6.0); RFAC = (0.8, 1.2); PL_SIGMA0 = (-34.0, -24.0); PL_ALPHA = (0.0, 10.0); LEE = {"radius": 0.1, "q": 40, "mix_ratio": 1e3}; LEE_LOG = (3.0, 10.0)
EXTRA = {"giant": ["CO", "SO2", "H2S", "Na", "K"], "small": ["CO", "SO2", "H2S"]}; GIANTS = {"WASP-39b"}; BASE_GASES = ["H2O", "CO", "CO2", "NH3", "CH4", "O3"]
RUNGS = {"L0": {}, "L1": {"radius": True}, "L2": {"ab": True}, "L3": {"cloud": True, "haze": "powerlaw"}, "L3a": {"cloud": True}, "L3m": {"cloud": True, "haze": "leemie"}, "L4": {"extra": True},
         "L5": {"radius": True, "ab": True, "cloud": True, "haze": "powerlaw", "extra": True},
         "L2t": {"temp": True}, "L6": {"radius": True, "ab": True, "cloud": True, "haze": "powerlaw", "extra": True, "temp": True}}


def target(pl, prec):
    """The catalogue row, the observed 104-bin depths and the per-bin sigma (1.0 on filled bins, which then carry no weight), and the measured mask."""
    d = RR.PANEL[pl]; M = pd.read_parquet(os.path.join(DATA, "mcs", "mcs_params.parquet")).drop_duplicates("name").set_index("name"); edges, _ = J.tier3_layout()
    cov = pd.read_csv(d["coverage"]); x = cov.depth.to_numpy().copy(); filled = cov.filled.to_numpy(bool); x[filled] = np.nanmean(x[~filled]); err = cov.err.to_numpy()
    sig = np.where(filled, 1.0, np.nan_to_num(err, nan=1.0)) if prec == "jwst" else np.where(filled, 1.0, J.ariel_sigma(BASE(pl), edges))
    r = M.loc[BASE(pl)].to_dict(); r["name"] = pl; r["T_p"] = float(r["atm temperature"]); r["atm top_pressure"] = 1e-4
    for g in BASE_GASES + EXTRA["giant"]: r[f"atm {g}"] = -15.0
    return r, x, sig, ~filled, edges


def setup(r, rung):
    """The built model, and the free parameters of this rung: names, lower and upper bounds, and a setter."""
    o = RUNGS[rung]; extra = EXTRA["giant" if BASE(r["name"]) in GIANTS else "small"] if o.get("extra") else []; gases = BASE_GASES + [g for g in extra if g not in BASE_GASES]
    tm = FM.build_model(r, gases, AF.FILL, cloud_pressure=1e6, haze=LEE if o.get("haze") == "leemie" else None)
    if o.get("haze") == "powerlaw": tm.add_contribution(FM.PowerLawHazeContribution()); tm.build()
    ab = AB_WIDE if o.get("ab") else AB; free = MOLS + extra; names = ["T", "logP"] + free + ["offset"]
    tr = T_WIDE if o.get("temp") else T_RANGE; lo = [tr[0] * r["T_p"], (LOGP_WIDE if o.get("cloud") else LOGP)[0]] + [ab[0]] * len(free) + [-OFFSET]; hi = [tr[1] * r["T_p"], LOGP[1]] + [ab[1]] * len(free) + [OFFSET]
    if o.get("haze") == "powerlaw": names += ["pl_logsigma0", "pl_alpha"]; lo += [PL_SIGMA0[0], PL_ALPHA[0]]; hi += [PL_SIGMA0[1], PL_ALPHA[1]]
    if o.get("haze") == "leemie": names += ["haze"]; lo += [LEE_LOG[0]]; hi += [LEE_LOG[1]]
    if o.get("radius"): names += ["rfac"]; lo += [RFAC[0]]; hi += [RFAC[1]]
    ix = {n: k for k, n in enumerate(names)}; r0 = float(tm["planet_radius"])

    def put(x):
        if sum(10.0 ** x[ix[g]] for g in free) > 0.999: return False
        tm["T"] = x[0]; tm["clouds_pressure"] = 10.0 ** x[1]
        for g in free: tm[g] = 10.0 ** x[ix[g]]
        if "pl_alpha" in ix: tm["haze_log_sigma0"] = x[ix["pl_logsigma0"]]; tm["haze_alpha"] = x[ix["pl_alpha"]]
        if "haze" in ix: tm["lee_mie_mix_ratio"] = 10.0 ** x[ix["haze"]]
        if "rfac" in ix: tm["planet_radius"] = r0 * x[ix["rfac"]]
        return True
    return tm, names, np.array(lo), np.array(hi), put, free


def spectrum(tm, put, x, k_off, edges):
    if not put(x): return None
    wn, d = tm.model()[:2]; w = 1e4 / np.asarray(wn, float); o = np.argsort(w); d = np.asarray(d, float)[o]; w = w[o]; m = (w >= FM.WL_MIN) & (w <= FM.WL_MAX)
    y = bin_native(d[m][None, :], w[m], edges)[0] + x[k_off]; return y if np.all(np.isfinite(y)) else None


class Deadline:
    """Passed to nestle as maxiter. Its loop condition, `it < maxiter`, then holds until the deadline, and nestle ends as it does at maxcall:
    it adds the live points and returns a valid, if unconverged, result (the first ladder run lost a six-hour retrieval to a hard timeout)."""
    def __init__(self, t): self.t = t
    def __gt__(self, it): return time.time() < self.t


def _marker(tag): return os.path.join(OUT, "samples", tag + ".running")


def _running(tag):
    """True if another process is at work on this run: it left a marker with its process number, and that process is alive."""
    try: os.kill(int(open(_marker(tag)).read().split()[0]), 0); return True
    except Exception: return False


def _finished(key, suffix=""):
    """True if the append-only copy of the results holds a row of this case, with this number of live points, that reached the stopping rule."""
    f = os.path.join(OUT, "ladder_rows.jsonl")
    if suffix or not os.path.exists(f): return False
    for line in open(f):
        try: r = json.loads(line)
        except ValueError: continue
        if all(r.get(k) == v for k, v in key.items()) and r.get("logz") == r.get("logz") and r.get("logz") is not None and not r.get("capped") and _same_sampler(r.get("sampler"), r.get("slices")): return True
    return False


def _same_sampler(sampler, slices):
    """With LADDER_SAMPLER=dynesty a finished run counts only if it was made with dynesty and LADDER_SLICES slices: the combined rungs that nestle finished
    are made again with slice sampling (18 December 2026), and their earlier rows stay in the files. With nestle, any finished run counts."""
    if os.environ.get("LADDER_SAMPLER", "nestle") != "dynesty": return True
    try: return str(sampler).startswith("dynesty") and int(slices) == int(os.environ.get("LADDER_SLICES", "0"))
    except (TypeError, ValueError): return False


def retrieve(pl, prec, rung, npoints, maxcall, seed, timeout, sim=None, suffix="", prior_run=None):
    """One retrieval. prior_run = (calls, minutes, segments) of a run of the same case that ended at a cap: the run is then continued from its saved
    state by nestle_resume.resume (same loop and stopping rule as nestle, new random stream) instead of started again; maxcall counts all segments."""
    import signal
    import nestle
    def _alarm(signum, frame): raise TimeoutError(f"timeout after {timeout + 3600} s")
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(int(timeout) + 3600); t0 = time.time(); tag = f"{pl}_{prec}_{rung}" + (f"_sim{sim[0]}" if sim else "") + suffix; out = dict(planet=pl, precision=prec, rung=rung, sim=sim[0] if sim else -1, npoints=npoints)
    pool_n = int(os.environ.get("LADDER_POOL", "0")); ex = None          # processes that evaluate proposals at once in a continued run (0 or 1: none)
    sampler = os.environ.get("LADDER_SAMPLER", "nestle")
    safe = os.environ.get("LADDER_SAFE") == "1"          # a new run saves its state as it goes and is continued from it if started again (see below)
    fast = os.environ.get("LADDER_FAST") == "1"          # fast_absorption: the same opacity arithmetic with the repeated work taken out; bit-identical spectra (checks/fast_absorption_check.py)
    # two queues may share one list of runs (the second started with --reverse): a run that another live process has claimed, or that has a finished row, is skipped
    try: fd = os.open(_marker(tag), os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, str(os.getpid()).encode()); os.close(fd)
    except FileExistsError:
        if _running(tag): signal.alarm(0); return dict(out, skipped="claimed by another process")
        open(_marker(tag), "w").write(str(os.getpid()))          # a marker left by a process that no longer exists
    if prior_run is None and _finished(out, suffix):
        signal.alarm(0); os.remove(_marker(tag)); return dict(out, skipped="finished by another process")
    try:
        if fast:
            import fast_absorption; fast_absorption.enable()
        r, obs, sig, meas, edges = target(pl, prec)
        if sim: obs = sim[1]
        tm, names, lo, hi, put, free = setup(r, rung); k_off = names.index("offset"); best = [-np.inf, None]

        def loglike(x):
            try: y = spectrum(tm, put, x, k_off, edges)
            except TimeoutError: raise
            except Exception: return -1e10
            if y is None: return -1e10
            ll = -0.5 * np.sum(((obs - y) / sig) ** 2)
            if not np.isfinite(ll): return -1e10
            if ll > best[0]: best[0], best[1] = ll, np.array(x)
            return ll
        prior = lambda u: lo + u * (hi - lo); npz = os.path.join(OUT, "samples", tag + ".npz"); res = None
        if safe and prior_run is None and sampler == "nestle":
            # A new run that can survive a stop from outside (LADDER_SAFE=1, added on 18 December 2026 after a restart of the machine ended nine runs that had
            # saved nothing): nestle runs the first SAFE_FIRST calls, its state is saved as a checkpoint, and the run goes on by nestle_resume.resume, which
            # saves the state every LADDER_CKPT_S seconds. Started again, the run goes on from the last checkpoint. This is the path of a run stopped at a
            # cap and continued (checks/nestle_resume_check.py: stopped at 2,000 calls and continued, on the two-peak likelihood and on a real case).
            ck0 = npz[:-4] + ".ckpt.npz"; c0 = np.load(ck0) if os.path.exists(ck0) else None
            if c0 is not None and int(c0["base_ncall"]) == 0: prior_run = (0, 0.0, 0)
            else:
                res = nestle.sample(loglike, prior, len(lo), method="multi", npoints=npoints, maxcall=SAFE_FIRST, rstate=np.random.RandomState(seed))
                if res.ncall > SAFE_FIRST:          # stopped at the cap, as expected: save and go on (a run that reached the stopping rule within the first calls is finished)
                    np.savez_compressed(ck0[:-4] + ".tmp.npz", samples=res.samples, logl=res.logl, logvol=res.logvol, best=best[1], ncall=res.ncall, minutes=(time.time() - t0) / 60, segments=1, base_ncall=0); os.replace(ck0[:-4] + ".tmp.npz", ck0)
                    prior_run = (0, 0.0, 0); res = None; t0 = time.time()
        if prior_run:
            import nestle_resume
            ck = npz[:-4] + ".ckpt.npz"; base = int(prior_run[0]); src = npz
            if os.path.exists(ck):          # a checkpoint of an earlier continuation of this same capped run, stopped from outside: go on from it
                c = np.load(ck)
                if int(c["base_ncall"]) == base and int(c["ncall"]) > base: src = ck; prior_run = (int(c["ncall"]), float(c["minutes"]), int(c["segments"]))
            z = np.load(src); loglike(np.asarray(z["best"], float)); st = nestle_resume.state_from_result(z["samples"], z["logl"], z["logvol"], npoints, lo, hi, prior_run[0])

            def checkpoint(samples, logl, logvol, ncall):
                i = int(np.argmax(logl))
                if logl[i] > best[0]: best[0], best[1] = float(logl[i]), np.array(samples[i])
                np.savez_compressed(ck[:-4] + ".tmp.npz", samples=samples, logl=logl, logvol=logvol, best=best[1], ncall=ncall, minutes=(time.time() - t0) / 60 + prior_run[1], segments=int(prior_run[2]) + 1, base_ncall=base); os.replace(ck[:-4] + ".tmp.npz", ck)
            if pool_n > 1:          # nestle's parallel evaluation: pool_n proposals under evaluation at once, each in a process that holds its own copy of the model (ladder_pool.py)
                import concurrent.futures as cf
                import multiprocessing as mp
                import ladder_pool
                ex = cf.ProcessPoolExecutor(pool_n, mp_context=mp.get_context("spawn"), initializer=ladder_pool.init, initargs=(pl, prec, rung, sim[1] if sim else None, fast))
            res = nestle_resume.resume(loglike, prior, st, npoints, maxcall, Deadline(t0 + timeout), np.random.RandomState(seed + 1000 * int(prior_run[2])), pool=ex, queue_size=max(pool_n, 1), pool_loglikelihood=ladder_pool.loglike if ex else None, checkpoint=checkpoint, every=float(os.environ.get("LADDER_CKPT_S", "1800")))
            i = int(np.argmax(res.logl))          # with a pool the likelihood is not computed in this process: the best point is the accepted point of highest likelihood
            if res.logl[i] > best[0]: best[0], best[1] = float(res.logl[i]), np.array(res.samples[i])
            if ex: ex.shutdown(wait=False, cancel_futures=True); ex = None
        elif sampler == "dynesty":
            # dynesty (Speagle 2020) with multi-ellipsoid bounds and random-slice sampling, for a run in which nestle's rejection step stops accepting
            # (checks/dynesty_check.py). Same prior, likelihood, live points and stopping rule. The new points are made in the pool's processes, each with
            # its own copy of the model (ladder_pool.py); dynesty saves its state every LADDER_CKPT_S seconds and a stopped run goes on from it.
            import concurrent.futures as cf
            import multiprocessing as mp
            import dynesty
            import ladder_pool
            ladder_pool._P.update(L=sys.modules[__name__], tm=tm, put=put, k=k_off, edges=edges, obs=obs, sig=sig, lo=lo, hi=hi); save = npz[:-4] + ".dynesty.save"; kw = {}
            if pool_n > 1: ex = cf.ProcessPoolExecutor(pool_n, mp_context=mp.get_context("spawn"), initializer=ladder_pool.init, initargs=(pl, prec, rung, sim[1] if sim else None, fast)); kw = dict(pool=ex, queue_size=pool_n)
            every = float(os.environ.get("LADDER_CKPT_S", "1800")); slices = int(os.environ.get("LADDER_SLICES", "0")) or None
            if os.path.exists(save):
                t0 = float(open(save + ".t0").read()); sm = dynesty.NestedSampler.restore(save, pool=ex); sm.run_nested(resume=True, dlogz=0.5, maxcall=maxcall, checkpoint_file=save, checkpoint_every=every, print_progress=False)          # dynesty does not keep the stopping rule of the first call
            else:
                open(save + ".t0", "w").write(str(t0)); sm = dynesty.NestedSampler(ladder_pool.loglike, ladder_pool.prior, len(lo), nlive=npoints, bound="multi", sample="rslice", slices=slices, rstate=np.random.default_rng(seed), **kw)
                sm.run_nested(dlogz=0.5, maxcall=maxcall, print_progress=False, checkpoint_file=save, checkpoint_every=every)
            r_ = sm.results; lz = float(r_.logz[-1])
            res = nestle.Result([("niter", len(r_.logl) - npoints), ("ncall", int(np.sum(r_.ncall))), ("logz", lz), ("logzerr", float(r_.logzerr[-1])), ("h", float(r_.information[-1])), ("samples", np.array(r_.samples)), ("weights", np.exp(np.array(r_.logwt) - lz)), ("logvol", np.array(r_.logvol)), ("logl", np.array(r_.logl))])
            i = int(np.argmax(res.logl)); best[0], best[1] = float(res.logl[i]), np.array(res.samples[i]); out.update(sampler=f"dynesty {dynesty.__version__} rslice", slices=int(slices or 3 + len(lo)))
            if ex: ex.shutdown(wait=False, cancel_futures=True); ex = None
        elif res is None: res = nestle.sample(loglike, prior, len(lo), method="multi", npoints=npoints, maxcall=maxcall, maxiter=Deadline(t0 + timeout), rstate=np.random.RandomState(seed))
        signal.alarm(0)
        w = res.weights / res.weights.sum(); yb = spectrum(tm, put, best[1], k_off, edges); chi2 = float(np.sum(((obs - yb)[meas] / sig[meas]) ** 2))
        # How far the run was from nestle's own stopping rule when it ended. nestle stops when the evidence still to come, bounded by the best live point
        # times the remaining prior volume, would raise log Z by less than 0.5; it then adds the live points. dlogz_end is that bound at the end of the run
        # (below 0.5 for a run that stopped by the rule), and live_share is the share of the posterior weight carried by the final live points.
        zd = float(res.weights[:-npoints].sum()); dlogz_end = float(np.log1p(np.exp(res.logl[-npoints:].max() - res.niter / npoints - res.logz) / max(zd, 1e-300))); live_share = float(w[-npoints:].sum())
        out.update(dlogz_end=dlogz_end, live_share=live_share, niter=int(res.niter), segments=(int(prior_run[2]) + 1) if prior_run else 1, fast=int(fast), numba=int("numba" in sys.modules), pool=pool_n if (prior_run or sampler == "dynesty") else 0)
        out.update(ncall=int(res.ncall), minutes=(time.time() - t0) / 60 + (prior_run[1] if prior_run else 0), logz=float(res.logz), logzerr=float(res.logzerr), chi2=chi2, nbins=int(meas.sum()), ndim=len(lo), chi2_per_bin=chi2 / int(meas.sum()), capped=1 if res.ncall >= maxcall else (2 if time.time() - t0 >= timeout else 0))      # 1: call cap; 2: time cap (not converged)
        for k, n in enumerate(names):
            s = res.samples[:, k]; q = lambda f: float(np.interp(f, np.cumsum(w[np.argsort(s)]), np.sort(s))); out.update({f"{n}_med": q(0.5), f"{n}_lo": q(0.16), f"{n}_hi": q(0.84), f"{n}_best": float(best[1][k])})
            if n in free: out[f"{n}_p_present"] = float(w[s > THRESH].sum())
        np.savez_compressed(npz, samples=res.samples.astype(np.float32), weights=w, logl=res.logl, logvol=res.logvol, names=np.array(names), best=best[1], y_best=yb, obs=obs, sig=sig, meas=meas, lo=lo, hi=hi)
        if prior_run and os.path.exists(npz[:-4] + ".ckpt.npz"): os.remove(npz[:-4] + ".ckpt.npz")
        for f in (npz[:-4] + ".dynesty.save", npz[:-4] + ".dynesty.save.t0"):
            if sampler == "dynesty" and os.path.exists(f) and not out["capped"]: os.replace(f, f + ".done")          # kept: the run's whole history, for the check of separate modes
    except Exception as e:
        signal.alarm(0); out.update(minutes=(time.time() - t0) / 60, error=str(e)[:160])
        if ex: ex.shutdown(wait=False, cancel_futures=True)
    try: os.remove(_marker(tag))
    except OSError: pass
    return out


SAFE_FIRST = 2000          # calls of the first segment of a run made with LADDER_SAFE=1
SIM_FIRST = {"L5": 0, "L6": 100, "L6w": 200}          # number of the first simulated spectrum of each source: the rows and files of the sets are told apart by it
SIM_CHANGED = {"L6w": ("L6", {"H2O": -2.49})}          # a set whose simulated planet is that of another set with some values replaced: L6w is the planet of the set from L6 with the water of the WASP-39 b benchmark of Radica et al. (2026), log H2O = -2.49 (control added on 31 December 2026)


def _sim_file(src_rung): return os.path.join(OUT, f"simulated_from_{src_rung}.npz")


def freeze_simulated(pl, src_rung, src_prec, n):
    """Writes the n simulated Tier-1 spectra of a source run to results/ladder/simulated_from_<rung>.npz, once: the best-fitting model of the finished run
    (its binned spectrum on the measured bins) plus Tier-1 noise, filled bins at the measured mean. The spectra from L5 are numbered from 0 (AG13) and those
    from L6 from 100 (added on 17 December 2026, after the ladder's results were seen), and those of the control L6w from 200 (SIM_CHANGED). The noise
    draws are the same for every source: spectra 100 + k and 200 + k carry the noise of spectrum k. The file also keeps the source's best-fitting parameters, which are the simulated values."""
    if os.path.exists(_sim_file(src_rung)): raise SystemExit(_sim_file(src_rung) + " exists")
    r, _, sig, meas, edges = target(pl, "tier1"); rng = np.random.default_rng(SEED + 9100); ys = []
    if src_rung in SIM_CHANGED:
        # the simulated planet of the base set (read from its frozen file) with the listed values replaced; its spectrum is computed by the base rung's
        # model, after a check that this model returns the base set's own spectrum from the base set's values
        base, changed = SIM_CHANGED[src_rung]; z0 = np.load(_sim_file(base)); names = [str(x) for x in z0["names"]]; best = z0["best"].astype(float).copy()
        tm, nm, _, _, put, _ = setup(r, base); assert nm == names and str(z0["planet"]) == pl
        y0 = spectrum(tm, put, best, nm.index("offset"), edges); assert np.max(np.abs(y0 - z0["y_best"])) < 1e-9, np.max(np.abs(y0 - z0["y_best"]))
        for g, v in changed.items(): best[names.index(g)] = v
        z = dict(names=z0["names"], best=best, y_best=spectrum(tm, put, best, nm.index("offset"), edges))
    else: z = np.load(os.path.join(OUT, "samples", f"{pl}_{src_prec}_{src_rung}.npz"))
    for k in range(n):
        y = z["y_best"].copy(); y[meas] += rng.normal(0, 1, meas.sum()) * sig[meas]; y[~meas] = y[meas].mean(); ys.append(y)
    np.savez_compressed(_sim_file(src_rung), ids=SIM_FIRST[src_rung] + np.arange(n), spectra=np.array(ys), planet=pl, source=f"{pl}_{src_prec}_{src_rung}", names=z["names"], best=z["best"], y_best=z["y_best"])


def simulated(pl, src_rung, src_prec, n):
    """The first n simulated spectra of a source run, read from the file freeze_simulated wrote, so that every run of a set sees the same spectra
    whatever is later done to the source run's file."""
    z = np.load(_sim_file(src_rung)); assert str(z["source"]) == f"{pl}_{src_prec}_{src_rung}" and len(z["ids"]) >= n
    return [(int(i), np.array(y)) for i, y in zip(z["ids"][:n], z["spectra"][:n])]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--planets", nargs="*", default=["WASP-39b", "TOI-270d", "K2-18b", "GJ1214b"]); ap.add_argument("--rungs", nargs="*", default=["L0", "L1", "L2", "L3", "L4", "L5"]); ap.add_argument("--prec", nargs="*", default=["tier1", "jwst"])
    ap.add_argument("--jobs", type=int, default=9); ap.add_argument("--npoints", type=int, default=200); ap.add_argument("--maxcall", type=int, default=60000); ap.add_argument("--timeout", type=int, default=6 * 3600)
    ap.add_argument("--npoints-combined", type=int, default=0, help="live points for L5 and L6 (0: as --npoints)"); ap.add_argument("--suffix", default="", help="added to the sample file names (tests, and the repeats with another seed: LADDER_SEED_ADD is added to the seed, and --csv names their own table)"); ap.add_argument("--order", default="quick", choices=["quick", "given", "priority"])
    ap.add_argument("--redo-capped", action="store_true", help="run again the runs that ended at a cap of calls or of time"); ap.add_argument("--resume-capped", action="store_true", help="continue the runs that ended at a cap from their saved state (those saved without likelihoods are run again)"); ap.add_argument("--reverse", action="store_true", help="take the runs from the end of the list: for a second queue that shares the list with a first one"); ap.add_argument("--dry-run", action="store_true", help="list the runs that would be made, and stop"); ap.add_argument("--sim", type=int, default=0); ap.add_argument("--sim-from", default="L5"); ap.add_argument("--sims", nargs="*", type=int, help="only these simulated spectra, by number"); ap.add_argument("--csv", default="ladder.csv"); ap.add_argument("--freeze-sim", action="store_true", help="write the simulated spectra of --sim-from to their file, and stop"); a = ap.parse_args()
    if a.freeze_sim: freeze_simulated(a.planets[0], a.sim_from, "jwst", a.sim or 20); print("written:", _sim_file(a.sim_from)); return
    out = os.path.join(OUT, a.csv); old = pd.read_csv(out) if os.path.exists(out) else pd.DataFrame(columns=["planet", "precision", "rung", "sim", "npoints"]); old = old[old.logz.notna()] if "logz" in old else old; capped = old[old.capped > 0] if "capped" in old else old.iloc[:0]; old = old[~(old.capped > 0)] if ((a.redo_capped or a.resume_capped) and "capped" in old) else old; old = old[[_same_sampler(r.get("sampler"), r.get("slices")) for _, r in old.iterrows()]] if len(old) else old; done = set(zip(old.planet, old.precision, old.rung, old.sim.astype(int), old.npoints.astype(int)))      # a run that ended in an error is run again
    last = {}          # the last capped run of each case that can be continued: saved with its likelihoods, and no later run of the case finished
    for r in (capped.itertuples() if a.resume_capped else []):
        key = (r.planet, r.precision, r.rung, int(r.sim), int(r.npoints)); f = os.path.join(OUT, "samples", f"{r.planet}_{r.precision}_{r.rung}" + (f"_sim{int(r.sim)}" if r.sim >= 0 else "") + a.suffix + ".npz")
        if key in done or not os.path.exists(f) or "logl" not in np.load(f).files: continue
        nit = getattr(r, "niter", np.nan); seg = getattr(r, "segments", np.nan); ndead = len(np.load(f)["logl"]) - int(r.npoints)
        if nit == nit and ndead in (int(nit), int(nit) - 1): last[key] = (int(r.ncall), float(r.minutes), int(seg) if seg == seg else 1)          # the saved file is the one this row describes (nestle counts one iteration more when it stops at the time cap)
    jobs = []; NP = lambda rung: a.npoints_combined if (a.npoints_combined and rung in ("L5", "L6")) else a.npoints
    for pl in a.planets:
        sims = simulated(pl, a.sim_from, "jwst", a.sim) if a.sim else [None]
        if a.sim and a.sims is not None: sims = [s for s in sims if s[0] in a.sims]
        for prec in (["tier1"] if a.sim else a.prec):
            for rung in a.rungs:
                for s in sims:
                    if (pl, prec, rung, s[0] if s else -1, NP(rung)) in done: continue
                    if _running(f"{pl}_{prec}_{rung}" + (f"_sim{s[0]}" if s else "") + a.suffix): print("  left out, another process is running it:", pl, prec, rung, s[0] if s else -1, flush=True); continue
                    jobs.append((pl, prec, rung, s))
    def prio(j):          # WASP-39 b first, its combined rungs (the longest) before its single ones; then the other planets' single rungs, their combined rungs at Tier-1, and those at JWST errors
        comb = j[2] in ("L5", "L6"); return (0, 0 if comb else 1) if j[0] == "WASP-39b" else (1, 0 if not comb else (1 if j[1] == "tier1" else 2))
    if a.order == "priority": jobs.sort(key=prio)
    if a.order == "quick": jobs.sort(key=lambda j: (j[1] != "tier1", len(RUNGS[j[2]])))            # the quick runs first; "given": planets, then precisions, then rungs as listed
    if a.reverse: jobs.reverse()
    print(len(jobs), "runs,", sum((pl, prec, rung, s[0] if s else -1, NP(rung)) in last for pl, prec, rung, s in jobs), "of them continued from a capped run", flush=True)
    if a.dry_run:
        for pl, prec, rung, s in jobs: print(" ", pl, prec, rung, s[0] if s else -1, NP(rung), "continued from" if (pl, prec, rung, s[0] if s else -1, NP(rung)) in last else "new", last.get((pl, prec, rung, s[0] if s else -1, NP(rung)), ""))
        return
    for res in Parallel(n_jobs=a.jobs, return_as="generator_unordered")(delayed(retrieve)(pl, prec, rung, NP(rung), a.maxcall, SEED + int(os.environ.get("LADDER_SEED_ADD", "0")) + zlib.crc32(f"{pl}|{prec}|{rung}|{s[0] if s else -1}".encode()) % 100000, a.timeout, s, a.suffix, last.get((pl, prec, rung, s[0] if s else -1, NP(rung)))) for pl, prec, rung, s in jobs):
        if res.get("skipped"): print("  skipped,", res["skipped"] + ":", res["planet"], res["precision"], res["rung"], res.get("sim"), flush=True); continue
        with open(out[:-4] + "_rows.jsonl", "a") as fh: fh.write(json.dumps(res, default=float) + "\n")          # append-only copy of every result: the csv is rewritten whole, and two queues writing it at once could drop a row
        old = pd.read_csv(out) if os.path.exists(out) else pd.DataFrame(); pd.concat([old, pd.DataFrame([res])], ignore_index=True).to_csv(out, index=False)
        print(res["planet"], res["precision"], res["rung"], res.get("sim"), round(res.get("minutes", 0), 1), res.get("logz"), res.get("chi2_per_bin"), res.get("H2O_med"), res.get("error", ""), flush=True)


if __name__ == "__main__":
    main()
