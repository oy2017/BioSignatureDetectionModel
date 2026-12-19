"""Runs the combined rungs (L5, L6) of the retrieval ladder with dynesty's slice sampling, and the simulated-spectrum test. From 18 December 2026.

Why. nestle (rejection from ellipsoids around the live points) finished every baseline and single-change run. On the combined rungs (13 to 15
parameters) its acceptance falls as a run goes on: it finished 13 of the 16 combined runs on the measured spectra and 4 of the 11 it began on simulated
spectra, and on the others it was accepting one proposal in 1,100 to 16,700 when they were stopped (their last states: samples/backup_nestle_stalled/).
So that one kind of run is made one way, every combined-rung run, on measured and on simulated spectra, is made with dynesty: multi-ellipsoid bounds,
random-slice sampling with 45 slices, 100 live points, and the prior, likelihood and stopping rule of the nestle runs (checks/sampler_bias_check.py,
checks/dynesty_check.py). The baseline and single-change runs stay as nestle made them. The combined runs nestle finished keep their rows in ladder.csv,
as earlier attempts, and their samples in samples/nestle_combined/; they are compared with the dynesty runs of the same cases when those are done.

Order. A free place goes to the first list below that has a run nobody has claimed:
  1. GJ 1214 b at JWST errors, L5 and L6 (nestle did not finish them).
  2. WASP-39 b at JWST errors, L6, with four processes: the second simulated set is simulated from its best fit.
  3. The simulated set from L5 (AG13; spectra 0 to 19), combined rung, the spectra nestle did not finish.
  4. The simulated set from L6 (added on 17 December; spectra 100 to 119): baseline rung with nestle, then the combined rung. It opens when list 2 is
     done; the spectra are then written to simulated_from_L6.npz. (A first version of this set, simulated from nestle's L6 run, is in superseded/.)
  5. The combined runs that nestle finished: spectra 0 and 4 of the set from L5, and the 12 others on the measured spectra.
Lists 1 to 4 are runs that nestle did not finish, so slice sampling is seen to finish on them before list 5 begins.

Every dynesty run saves its state every 30 minutes and goes on from it if this script is started again. Started again after a stop from outside, the
script first removes the claims left by processes that no longer exist.

Usage (from v3/): caffeinate -i ~/tfenv-numba/bin/python -u ladder_rest.py [N] >> results/ladder/ladder.log 2>&1
"""
import glob
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "results", "ladder"); SAMPLES = os.path.join(OUT, "samples"); PY = sys.executable
COMMON = ["--npoints-combined", "100", "--maxcall", "5000000", "--timeout", "864000", "--jobs", "1"]; W = ["--planets", "WASP-39b", "--sim", "20"]
D45 = dict(LADDER_SAMPLER="dynesty", LADDER_SLICES="45"); NESTLE = dict(LADDER_SAMPLER="nestle"); SOURCE6 = "WASP-39b_jwst_L6"; POOL = 4
BEFORE5 = [0, 4]; REST5 = [str(k) for k in range(20) if k not in BEFORE5]          # spectra of the set from L5 that nestle finished, and the others
gate6 = lambda: os.path.exists(os.path.join(OUT, "simulated_from_L6.npz"))
LISTS = [("GJ 1214 b at JWST errors, combined rungs", ["--planets", "GJ1214b", "--prec", "jwst", "--rungs", "L5", "L6"], D45, None),
         ("WASP-39 b at JWST errors, L6", ["--planets", "WASP-39b", "--prec", "jwst", "--rungs", "L6"], dict(D45, LADDER_POOL=str(POOL)), None),
         ("simulated from L5, combined rung", W + ["--rungs", "L5", "--sim-from", "L5", "--sims"] + REST5, D45, None),
         ("simulated from L6, baseline", W + ["--rungs", "L0", "--sim-from", "L6"], NESTLE, gate6),
         ("simulated from L6, combined rung", W + ["--rungs", "L6", "--sim-from", "L6"], D45, gate6),
         ("simulated from L5, combined rung, spectra nestle finished", W + ["--rungs", "L5", "--sim-from", "L5", "--sims"] + [str(k) for k in BEFORE5], D45, None),
         ("measured spectra, combined rungs nestle finished", ["--rungs", "L5", "L6"], D45, None)]
ENV = dict(os.environ, OMP_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1", LADDER_FAST="1")


def left(args, env):
    """Runs of a list that have no finished row and that no live process has claimed."""
    out = subprocess.run([PY, "-u", "ladder_retrieval.py"] + args + COMMON + ["--dry-run"], cwd=HERE, env=dict(ENV, **env), capture_output=True, text=True).stdout
    for line in out.splitlines():
        if " runs," in line: return int(line.split()[0])
    raise RuntimeError("no count in the dry run: " + out[-300:])


def claims():
    """Process number and name of every run a live process has claimed."""
    out = {}
    for f in glob.glob(os.path.join(SAMPLES, "*.running")):
        try: pid = int(open(f).read().split()[0]); os.kill(pid, 0); out[pid] = os.path.basename(f)[:-8]
        except Exception: pass
    return out


def source6_done():
    """True when the dynesty run of WASP-39 b, JWST errors, L6 has its row."""
    f = os.path.join(OUT, "ladder_rows.jsonl")
    for line in (open(f) if os.path.exists(f) else []):
        try: r = json.loads(line)
        except ValueError: continue
        if (r.get("planet"), r.get("precision"), r.get("rung"), r.get("sim")) == ("WASP-39b", "jwst", "L6", -1) and str(r.get("sampler", "")).startswith("dynesty") and r.get("slices") == 45 and not r.get("capped") and r.get("logz") is not None: return True
    return False


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10; own = []          # (process, name of its list, places it takes)
    if not claims():
        for f in glob.glob(os.path.join(SAMPLES, "*.running")): os.remove(f)
    print(f"=== ladder_rest, {time.strftime('%a %d %b %H:%M')}: {n} places; combined rungs with dynesty, 45 slices", flush=True)
    while True:
        if not gate6() and source6_done() and SOURCE6 not in claims().values():
            subprocess.run([PY, "-u", "ladder_retrieval.py", "--planets", "WASP-39b", "--sim", "20", "--sim-from", "L6", "--freeze-sim"], cwd=HERE, env=ENV, capture_output=True)
            print(f"  simulated_from_L6.npz written ({time.strftime('%a %H:%M')}): {gate6()}", flush=True)
        own = [(p, s, k) for p, s, k in own if p.poll() is None]
        busy = lambda: sum(POOL if t == SOURCE6 else 1 for t in claims().values()) + sum(k for p, s, k in own if p.poll() is None and p.pid not in claims())
        if busy() < n:
            todo = {s: left(a, e) for s, a, e, g in LISTS if g is None or g()}; started = {s: 0 for s in todo}
            for s, a, e, g in LISTS:
                k = POOL if "LADDER_POOL" in e else 1
                while s in todo and todo[s] - started[s] > 0 and busy() + k <= n:
                    own.append((subprocess.Popen([PY, "-u", "ladder_retrieval.py"] + a + COMMON, cwd=HERE, env=dict(ENV, **e)), s, k)); started[s] += 1
                    print(f"  queue started on: {s} ({time.strftime('%a %H:%M')}; {todo[s] - started[s]} more of its runs unclaimed)", flush=True); time.sleep(30)          # time for the queue to claim its run
            if not claims() and not own and not any(todo.values()) and gate6(): break
        time.sleep(60)
    print(f"=== ladder_rest finished, {time.strftime('%a %d %b %H:%M')}", flush=True)


if __name__ == "__main__":
    main()
