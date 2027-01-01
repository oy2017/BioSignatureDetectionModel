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

Every combined-rung case on a measured spectrum has two independent runs with 100 live points: nestle's and dynesty's where nestle finished, dynesty's
under two seeds where it did not (ladder_seed2.csv). repeats() sets them side by side and applies the rule recorded on 21 December 2026
(REVISION_EXPECTATIONS.md): where the two runs put a scored label in different categories at q = 0.95, or differ by more than 0.2 in the posterior
probability that any of CH4, H2O, CO2 or NH3 exceeds 1e-4, the case is run again with 400 live points (ladder_n400.csv) and load() gives that run.

The combined-rung runs of the two simulated sets were made once with 100 live points. After a check on one spectrum of each (REVISION_EXPECTATIONS.md,
second note of 23 December and notes of 24 and 29 December 2026) both sets are run again with 400 live points (ladder_n400.csv). load() gives a set from
its runs with 400 live points once all 20 exist, and from the runs with 100 live points until then; sim_big() returns the runs with 400 live points and
load(rule=False) the runs with 100, so that the two can be listed side by side.
"""
import json
import os

import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "ladder"); KEY = ["planet", "precision", "rung", "sim"]; COMBINED = ("L5", "L6"); SLICES = 45
MOLS = ["CH4", "H2O", "CO2", "NH3"]; Q = 0.95; DP = 0.2          # the rule for two runs of one case that do not agree
SETS = {"L5": range(0, 20), "L6": range(100, 120)}          # the simulated sets: the combined rung they were drawn from and are retrieved with, and their spectra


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


def load(csv="ladder.csv", rule=True):
    R = every_row(csv); keep = []; d = is_dynesty(R)
    for k, x in R.groupby(KEY, sort=False):
        if k[2] in COMBINED and (d[x.index] & (x.capped == 0)).any(): x = x[d[x.index]]
        ok = x[x.capped == 0]; keep.append((ok if len(ok) else x).index[-1])
    S = R.loc[sorted(keep)].reset_index(drop=True)
    if rule and csv == "ladder.csv":
        for c in repeats():
            if c["apply"] and c["big"] is not None:
                i = S.index[(S[KEY] == [c["first"][k] for k in KEY]).all(axis=1)][0]; S = pd.concat([S.drop(index=i), c["big"].to_frame().T], ignore_index=True)
        for src, ids in SETS.items():          # a simulated set is given from its runs with 400 live points once all of them exist
            B = sim_big(src)
            if len(B) == len(ids): S = pd.concat([S[~((S.rung == src) & S.sim.isin(list(ids)))], B], ignore_index=True)
        for col in S.columns:
            if col not in ("planet", "precision", "rung", "sampler"): S[col] = pd.to_numeric(S[col], errors="coerce")
        S["sim"] = S["sim"].astype(int)
    return S


def sim_big(src):
    """The runs with 400 live points of the combined rung of a simulated set (ladder_n400.csv), one row per spectrum; empty while there is none."""
    if not os.path.exists(os.path.join(OUT, "ladder_n400.csv")): return pd.DataFrame(columns=KEY)
    R = every_row("ladder_n400.csv"); x = R[(R.rung == src) & R.sim.isin(list(SETS[src])) & is_dynesty(R) & (R.capped == 0) & (R.npoints == 400)]
    return x.drop_duplicates(subset=KEY, keep="last").sort_values("sim").reset_index(drop=True)


def category(p_true, q=Q):
    return "confidently recoverable" if p_true > q else ("confidently misclassified" if p_true < 1 - q else "unresolved")


def labels():
    """(planet, molecule) -> present, absent or another entry of the label table; only present and absent are scored."""
    L = pd.read_csv(os.path.join(os.path.dirname(OUT), "jwst_panel", "label_sources.csv")); return {(r.reduction, r.molecule): r.label_in_code for r in L.itertuples()}


def differ(a, b, lab):
    """The largest difference between two runs in the probability that an abundance exceeds 1e-4, and the scored labels they put in different categories."""
    dp = max(abs(float(a[m + "_p_present"]) - float(b[m + "_p_present"])) for m in MOLS); cats = []
    for m in MOLS:
        c = lab.get((a["planet"], m))
        if c not in ("present", "absent"): continue
        pa, pb = [float(r[m + "_p_present"]) if c == "present" else 1 - float(r[m + "_p_present"]) for r in (a, b)]
        if category(pa) != category(pb): cats.append(m)
    return dp, cats


def _last(csv, k, npoints):
    if not os.path.exists(os.path.join(OUT, csv)): return None
    R = every_row(csv); x = R[(R[KEY] == list(k)).all(axis=1) & is_dynesty(R) & (R.capped == 0) & (R.npoints == npoints)]
    return None if x.empty else x.iloc[-1]


def repeats():
    """One entry per combined-rung case on a measured spectrum: `first` the dynesty run with 100 live points, `second` the other independent run with 100
    live points (`kind`: nestle, or seed for dynesty under a second seed), `dp` and `cats` what differ() finds, `apply` whether the rule calls for a run
    with 400 live points, `big` that run where it exists. Entries are None while a run is missing."""
    R = every_row(); lab = labels(); P = {tuple(a[KEY]): a for a, _ in pairs()}; out = []
    for k, _ in R[R.rung.isin(COMBINED) & (R.sim < 0)].groupby(KEY, sort=False):
        first = _last("ladder.csv", k, 100); kind = "nestle" if k in P else "seed"; second = P[k] if k in P else _last("ladder_seed2.csv", k, 100)
        dp, cats = differ(first, second, lab) if first is not None and second is not None else (None, None)
        out.append(dict(key=k, first=first, second=second, kind=kind, dp=dp, cats=cats, apply=None if dp is None else bool(dp > DP or cats), big=_last("ladder_n400.csv", k, 400)))
    return out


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
    for c in repeats():
        print(" ", *c["key"][:3], "second run:", c["kind"] if c["second"] is not None else "missing", "| first run:", "done" if c["first"] is not None else "missing", "| largest difference in p:", None if c["dp"] is None else round(c["dp"], 3),
              "| labels in different categories:", c["cats"], "| rule applies:", c["apply"], "| 400 live points:", "done" if c["big"] is not None else "none")
    for k, x in A.groupby(KEY, sort=False):
        if len(x) > 1: print(" ", *k, "attempts:", "; ".join(f"{int(r.npoints)} live points, {int(r.ncall)} calls, capped {int(r.capped)}" for r in x.itertuples()), "-> kept", int(S[(S[KEY] == list(k)).all(axis=1)].ncall.iloc[0]), "calls")
