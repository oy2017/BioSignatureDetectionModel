"""One row per run of the retrieval ladder, for the tables and the figure.

results/ladder/ladder.csv keeps every attempt: a run that stopped at a cap of time or of calls stays in the file when it is redone or continued, and the
combined rungs of GJ 1214 b at Tier-1 sigma were run at 200 live points before the combined rungs were set to 100. results/ladder/ladder_rows.jsonl is
the append-only copy of every result written since 15 December 2026, kept because two queues that rewrite the csv at the same moment could drop a row.

load() reads both, drops the rows that ended in an error, removes rows that appear in both files, and keeps for each case (planet, precision, rung,
simulated spectrum) the last row that did not stop at a cap; if every attempt stopped at a cap, the last attempt is kept and its `capped` column says so.
"Last" is the order of writing: the csv first, in file order, then the rows found only in the jsonl.
"""
import json
import os

import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "ladder"); KEY = ["planet", "precision", "rung", "sim"]


def every_row(csv="ladder.csv"):
    f = os.path.join(OUT, csv); R = pd.read_csv(f); j = f[:-4] + "_rows.jsonl"
    if os.path.exists(j):
        J = pd.DataFrame([json.loads(s) for s in open(j) if s.strip()]); R = pd.concat([R, J], ignore_index=True)
    R["sim"] = R["sim"].fillna(-1).astype(int); R = R[R.logz.notna()].copy(); R["capped"] = R["capped"].fillna(0)
    return R.loc[~R.assign(_c=R.ncall.round(), _z=R.logz.round(6)).duplicated(subset=KEY + ["npoints", "_c", "_z"], keep="first")].reset_index(drop=True)


def load(csv="ladder.csv"):
    R = every_row(csv); keep = []
    for _, x in R.groupby(KEY, sort=False):
        ok = x[x.capped == 0]; keep.append((ok if len(ok) else x).index[-1])
    return R.loc[sorted(keep)].reset_index(drop=True)


if __name__ == "__main__":
    A = every_row(); S = load(); print(f"{len(A)} rows with a result, {len(S)} cases; chosen rows that stopped at a cap: {int((S.capped > 0).sum())}")
    for k, x in A.groupby(KEY, sort=False):
        if len(x) > 1: print(" ", *k, "attempts:", "; ".join(f"{int(r.npoints)} live points, {int(r.ncall)} calls, capped {int(r.capped)}" for r in x.itertuples()), "-> kept", int(S[(S[KEY] == list(k)).all(axis=1)].ncall.iloc[0]), "calls")
