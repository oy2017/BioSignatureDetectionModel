"""One row per run of the retrieval ladder, for the tables and the figure.

results/ladder/ladder.csv keeps every attempt: a run that stopped at a cap of time or of calls stays in the file when it is redone or continued, and the
combined rungs of GJ 1214 b at Tier-1 sigma were run at 200 live points before the combined rungs were set to 100. results/ladder/ladder_rows.jsonl is
the append-only copy of every result written since 15 December 2026, kept because two queues that rewrite the csv at the same moment could drop a row.

load() reads both, drops the rows that ended in an error, removes rows that appear in both files, and keeps for each case (planet, precision, rung,
simulated spectrum) the last row that did not stop at a cap; if every attempt stopped at a cap, the last attempt is kept and its `capped` column says so.
"Last" is the order of writing: the csv first, in file order, then the rows found only in the jsonl.

The sampler is set by the kind of rung (ladder_rest.py, REVISION_EXPECTATIONS.md, note of 18 December 2026): the baseline and the single-change rungs
use nestle, the combined rungs L5 and L6 use dynesty's random-slice sampling with 45 slices. For a combined rung load() therefore keeps the last
dynesty row with 45 slices that did not stop at a cap, and falls back on the rule above (with the column `sampler` showing it) only while that run does
not exist. pairs() returns, for every combined case that nestle also finished, nestle's row beside the dynesty row: the comparison of the two samplers.
"""
import json
import os

import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "ladder"); KEY = ["planet", "precision", "rung", "sim"]; COMBINED = ("L5", "L6"); SLICES = 45


def is_dynesty(R):
    """True for the rows made with the sampler of the combined rungs: dynesty, random slices, SLICES slices."""
    s = R["sampler"].fillna("").astype(str).str.startswith("dynesty") if "sampler" in R else pd.Series(False, index=R.index)
    return s & (pd.to_numeric(R["slices"], errors="coerce") == SLICES if "slices" in R else False)


def every_row(csv="ladder.csv"):
    f = os.path.join(OUT, csv); R = pd.read_csv(f); j = f[:-4] + "_rows.jsonl"
    if os.path.exists(j):
        J = pd.DataFrame([json.loads(s) for s in open(j) if s.strip()]); R = pd.concat([R, J], ignore_index=True)
    R["sim"] = R["sim"].fillna(-1).astype(int); R = R[R.logz.notna()].copy(); R["capped"] = R["capped"].fillna(0)
    return R.loc[~R.assign(_c=R.ncall.round(), _z=R.logz.round(6)).duplicated(subset=KEY + ["npoints", "_c", "_z"], keep="first")].reset_index(drop=True)


def load(csv="ladder.csv"):
    R = every_row(csv); keep = []; d = is_dynesty(R)
    for k, x in R.groupby(KEY, sort=False):
        if k[2] in COMBINED and (d[x.index] & (x.capped == 0)).any(): x = x[d[x.index]]
        ok = x[x.capped == 0]; keep.append((ok if len(ok) else x).index[-1])
    return R.loc[sorted(keep)].reset_index(drop=True)


def pairs(csv="ladder.csv"):
    """(nestle row, dynesty row) for every combined case that both samplers finished: nestle's last run at 100 live points that did not stop at a cap."""
    R = every_row(csv); d = is_dynesty(R); out = []
    for k, x in R.groupby(KEY, sort=False):
        if k[2] not in COMBINED: continue
        a = x[~d[x.index] & (x.capped == 0) & (x.npoints == 100) & ~x["sampler"].fillna("").astype(str).str.startswith("dynesty")] if "sampler" in x else x.iloc[:0]; b = x[d[x.index] & (x.capped == 0)]
        if len(a) and len(b): out.append((a.iloc[-1], b.iloc[-1]))
    return out


if __name__ == "__main__":
    A = every_row(); S = load(); print(f"{len(A)} rows with a result, {len(S)} cases; chosen rows that stopped at a cap: {int((S.capped > 0).sum())}")
    for k, x in A.groupby(KEY, sort=False):
        if len(x) > 1: print(" ", *k, "attempts:", "; ".join(f"{int(r.npoints)} live points, {int(r.ncall)} calls, capped {int(r.capped)}" for r in x.itertuples()), "-> kept", int(S[(S[KEY] == list(k)).all(axis=1)].ncall.iloc[0]), "calls")
