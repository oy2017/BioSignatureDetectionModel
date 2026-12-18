"""Runs what was left of the retrieval ladder on 18 December 2026, after a restart of the machine ended the runs then in progress.

Three lists of runs: the combined rungs of GJ 1214 b at JWST errors; the simulated set from the best fit of L5 on WASP-39 b (AG13; spectra 0 to 19);
the simulated set from the best fit of L6 (added on 17 December; spectra 100 to 119). N single-run queues of ladder_retrieval.py work through the lists;
a queue takes the first run of its list that no other queue has claimed or finished, and when a list is used up the queue's place goes to another list.
Every run is made with LADDER_SAFE=1: it saves its state every 30 minutes and goes on from it if this script is started again. Started again after a
stop from outside, the script first removes the claims left by processes that no longer exist.

Usage (from v3/): caffeinate -i ~/tfenv-numba/bin/python -u ladder_rest.py [N] >> results/ladder/ladder.log 2>&1
"""
import glob
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__)); PY = sys.executable; COMMON = ["--npoints-combined", "100", "--maxcall", "5000000", "--timeout", "864000", "--jobs", "1"]
SETS = {"GJ 1214 b, combined rungs": ["--planets", "GJ1214b", "--prec", "jwst", "--rungs", "L5", "L6"],
        "simulated from L5": ["--planets", "WASP-39b", "--rungs", "L0", "L5", "--sim", "20", "--sim-from", "L5"],
        "simulated from L6": ["--planets", "WASP-39b", "--rungs", "L0", "L6", "--sim", "20", "--sim-from", "L6"]}
ENV = dict(os.environ, OMP_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1", LADDER_FAST="1", LADDER_SAFE="1")


def left(args):
    """Runs of a list that have no finished row and that no live process has claimed."""
    out = subprocess.run([PY, "-u", "ladder_retrieval.py"] + args + COMMON + ["--dry-run"], cwd=HERE, env=ENV, capture_output=True, text=True).stdout
    for line in out.splitlines():
        if " runs," in line: return int(line.split()[0])
    raise RuntimeError("no count in the dry run: " + out[-300:])


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10; live = []          # (process, name of its list)
    if not subprocess.run(["pgrep", "-f", "ladder_retrieval.py"], capture_output=True).stdout.strip():
        for f in glob.glob(os.path.join(HERE, "results", "ladder", "samples", "*.running")): os.remove(f)
    print(f"=== ladder_rest, {time.strftime('%a %d %b %H:%M')}: {n} single-run queues, every run saved as it goes (LADDER_SAFE)", flush=True)
    while True:
        live = [(p, s) for p, s in live if p.poll() is None]
        if len(live) < n:
            todo = {s: left(a) for s, a in SETS.items()}; started = {s: 0 for s in SETS}
            while len(live) < n:
                open_ = [s for s in SETS if todo[s] - started[s] > 0]
                if not open_: break
                s = min(open_, key=lambda s: (sum(1 for _, t in live if t == s), list(SETS).index(s)))          # the list with the fewest queues at work on it
                live.append((subprocess.Popen([PY, "-u", "ladder_retrieval.py"] + SETS[s] + COMMON, cwd=HERE, env=ENV), s)); started[s] += 1
                print(f"  queue started on: {s} ({time.strftime('%a %H:%M')}; {todo[s] - started[s]} more of its runs unclaimed)", flush=True); time.sleep(20)          # time for the queue to claim its run
            if not live and not any(todo.values()): break
        time.sleep(120)
    print(f"=== ladder_rest finished, {time.strftime('%a %d %b %H:%M')}", flush=True)


if __name__ == "__main__":
    main()
