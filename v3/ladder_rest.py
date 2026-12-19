"""Runs what was left of the retrieval ladder on 18 December 2026, after a restart of the machine ended the runs then in progress.

Lists of runs: the combined rungs of GJ 1214 b at JWST errors; the simulated set from the best fit of L5 on WASP-39 b (AG13; spectra 0 to 19); the
simulated set from the best fit of L6 (added on 17 December; spectra 100 to 119); and the sampler pairs (below). N single-run queues of
ladder_retrieval.py work through the lists; a queue takes the first run of its list that no other queue has claimed or finished, and when a list is used
up the queue's place goes to another list. Every run saves its state every 30 minutes and goes on from it if this script is started again. Started again
after a stop from outside, the script first removes the claims left by processes that no longer exist.

Sampler, from 18 December 17:30. Run with nestle from 01:40, three combined-rung runs on simulated spectra reached the stopping rule (spectra 0 and 102,
and spectrum 4 before the restart) and the others slowed as the WASP-39 b run at JWST errors had: by 16:50 nestle was accepting one proposal in 1,100 to
2,400 on six simulated spectra, one in 6,900 and one in 16,700 on GJ 1214 b. The rule applied, on the cost of the run alone: a nestle run is stopped when
the calls it would still need, 100 x (remaining-evidence bound - 0.5) iterations at its present calls per iteration, exceed those of a slice-sampling run
from the start (about 200,000 with 18 slices, 500,000 with 45). Stopped by it: GJ 1214 b L5 and L6, spectra 1, 3, 5 with L5 and 101 with L6; their last
states are kept in samples/backup_nestle_stalled/. Left to go on with nestle (KEEP): spectrum 2 with L5 and 100, 103, 104 with L6; each is stopped the
same way if it passes CAP calls. Every run not yet finished is made with dynesty's random-slice sampling (multi-ellipsoid bounds, the same live points,
prior, likelihood and stopping rule): 45 slices for GJ 1214 b, as for WASP-39 b at JWST errors, whose ln Z enters the ladder's tables; 18 slices (dynesty's
default for 15 parameters) for the simulated spectra, of which only the posterior is used (checks/sampler_bias_check.py: posterior spread 0.98 of the true
one with 18 slices, 1.00 with 45, 0.99 with nestle).
Sampler pairs: each simulated spectrum that nestle finished is also run with dynesty, 18 slices (files and rows with the suffix _d18, in ladder_d18.csv),
first of all, so that the two samplers are compared on the same spectra before the slice-sampling runs are used. Agreement, set before any of these runs:
the posterior medians of log H2O differ by less than 0.3 and the probabilities that H2O exceeds the threshold by less than 0.05. If the pairs disagree the
simulated spectra are run again with 45 slices.

Usage (from v3/): caffeinate -i ~/tfenv-numba/bin/python -u ladder_rest.py [N] >> results/ladder/ladder.log 2>&1
"""
import glob
import json
import os
import signal
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); SAMPLES = os.path.join(HERE, "results", "ladder", "samples"); PY = sys.executable
COMMON = ["--npoints-combined", "100", "--maxcall", "5000000", "--timeout", "864000", "--jobs", "1"]; W = ["--planets", "WASP-39b", "--sim", "20"]
D45 = dict(LADDER_SAMPLER="dynesty", LADDER_SLICES="45"); D18 = dict(LADDER_SAMPLER="dynesty", LADDER_SLICES="18"); PAIR = ["--suffix", "_d18", "--csv", "ladder_d18.csv"]
PAIRS5 = ["0", "4"]; PAIRS6 = ["102"]          # spectra that nestle finished; those of KEEP are added by hand when they finish
SETS = {"GJ 1214 b, combined rungs": (["--planets", "GJ1214b", "--prec", "jwst", "--rungs", "L5", "L6"], D45),
        "sampler pairs, from L5": (W + ["--rungs", "L5", "--sim-from", "L5", "--sims"] + PAIRS5 + PAIR, D18),
        "sampler pairs, from L6": (W + ["--rungs", "L6", "--sim-from", "L6", "--sims"] + PAIRS6 + PAIR, D18),
        "simulated from L5": (W + ["--rungs", "L0", "L5", "--sim-from", "L5"], D18),
        "simulated from L6": (W + ["--rungs", "L0", "L6", "--sim-from", "L6"], D18)}
ENV = dict(os.environ, OMP_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1", LADDER_FAST="1", LADDER_SAFE="1")
KEEP = ["WASP-39b_tier1_L5_sim2", "WASP-39b_tier1_L6_sim100", "WASP-39b_tier1_L6_sim103", "WASP-39b_tier1_L6_sim104"]; CAP = 550000


def left(args, env):
    """Runs of a list that have no finished row and that no live process has claimed."""
    out = subprocess.run([PY, "-u", "ladder_retrieval.py"] + args + COMMON + ["--dry-run"], cwd=HERE, env=dict(ENV, **env), capture_output=True, text=True).stdout
    for line in out.splitlines():
        if " runs," in line: return int(line.split()[0])
    raise RuntimeError("no count in the dry run: " + out[-300:])


def alive(pid):
    try: os.kill(pid, 0); return True
    except OSError: return False


def queues(): return len(subprocess.run(["pgrep", "-f", "ladder_retrieval.py"], capture_output=True, text=True).stdout.split())


def has_row(tag):
    pl, prec, rung, sim = tag.split("_"); f = os.path.join(HERE, "results", "ladder", "ladder_rows.jsonl")
    for line in open(f):
        try: r = json.loads(line)
        except ValueError: continue
        if (r.get("planet"), r.get("precision"), r.get("rung"), r.get("sim")) == (pl, prec, rung, int(sim[3:])) and r.get("logz") is not None and not r.get("capped"): return True
    return False


def retire(tag, pid, stalled):
    """Stops the queue that ran a kept nestle run: at the run's end, so that the queue does not start another run with nestle, or at CAP calls."""
    os.kill(pid, signal.SIGTERM); time.sleep(2)
    for f in glob.glob(os.path.join(SAMPLES, "*.running")):          # a run the queue took up after the kept one: its claim and its first state are removed
        try: mine = int(open(f).read().split()[0]) == pid
        except Exception: mine = False
        if mine:
            os.remove(f); ck = f[:-8] + ".ckpt.npz"
            if os.path.exists(ck) and not (stalled and os.path.basename(f)[:-8] == tag): os.remove(ck)
    if stalled:
        os.makedirs(os.path.join(SAMPLES, "backup_nestle_stalled"), exist_ok=True); ck = os.path.join(SAMPLES, tag + ".ckpt.npz")
        if os.path.exists(ck): os.replace(ck, os.path.join(SAMPLES, "backup_nestle_stalled", tag + ".ckpt.npz"))
    print(f"  nestle queue of {tag} stopped ({time.strftime('%a %H:%M')}): " + (f"past {CAP} calls, the run is made again with slice sampling" if stalled else "its run is finished"), flush=True)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10; own = []          # (process, name of its list)
    if not queues():
        for f in glob.glob(os.path.join(SAMPLES, "*.running")): os.remove(f)
    keep = {}
    for tag in KEEP:
        try: pid = int(open(os.path.join(SAMPLES, tag + ".running")).read().split()[0])
        except Exception: continue
        if alive(pid): keep[tag] = pid
    print(f"=== ladder_rest, {time.strftime('%a %d %b %H:%M')}: {n} single-run queues; new runs with dynesty's slice sampling; nestle runs left to finish: {', '.join(keep) or 'none'}", flush=True)
    while True:
        for tag, pid in list(keep.items()):
            ck = os.path.join(SAMPLES, tag + ".ckpt.npz")
            if not alive(pid): del keep[tag]
            elif has_row(tag): retire(tag, pid, False); del keep[tag]
            elif os.path.exists(ck) and int(np.load(ck)["ncall"]) > CAP: retire(tag, pid, True); del keep[tag]
        own = [(p, s) for p, s in own if p.poll() is None]
        if queues() < n:
            todo = {s: left(*a) for s, a in SETS.items()}; started = {s: 0 for s in SETS}
            while queues() < n:
                open_ = [s for s in SETS if todo[s] - started[s] > 0]
                if not open_: break
                s = min(open_, key=lambda s: (sum(1 for _, t in own if t == s), list(SETS).index(s)))          # the list with the fewest queues at work on it
                own.append((subprocess.Popen([PY, "-u", "ladder_retrieval.py"] + SETS[s][0] + COMMON, cwd=HERE, env=dict(ENV, **SETS[s][1])), s)); started[s] += 1
                print(f"  queue started on: {s} ({time.strftime('%a %H:%M')}; {todo[s] - started[s]} more of its runs unclaimed)", flush=True); time.sleep(25)          # time for the queue to claim its run
            if not queues() and not any(todo.values()): break
        time.sleep(45)
    print(f"=== ladder_rest finished, {time.strftime('%a %d %b %H:%M')}", flush=True)


if __name__ == "__main__":
    main()
