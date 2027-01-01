"""The retrieval ladder (REVISION2_PLAN.md, E2): tables, the outcome of expectations AG9 to AG15, and the supplement section.

Reads results/ladder/ladder.csv (ladder_retrieval.py) and the scored labels of results/jwst_panel/label_sources.csv. The combined rungs L5 and L6 are
taken from their dynesty runs and nestle's runs of them are the comparison of Table S33 (ladder_rows.py); results/ladder/modes_check.jsonl
(checks/modes_check.py --all), results/ladder/ladder_seed2.csv (the repeats with another seed) and results/ladder/ladder_n400.csv (the runs with 400 live
points that the rule of 21 December 2026 calls for, ladder_rows.repeats) are read for the supplement's account of the sampler.
Writes results/ladder/ladder_summary.txt (every run, the category of each scored label at each rung, the expectations),
results/ladder/ladder_summary.csv (one row per planet, precision, rung and molecule) and jhss/r2_supplement_ladder.md (Supplementary
Section S15, placed by jhss/r2_supplement_new.py). Runs that have not finished are reported as missing and nothing is filled in for them.

Usage: python checks/ladder_tables.py
"""
import os
import sys

import numpy as np
import pandas as pd

V3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, V3)
import ladder_rows  # noqa: E402
OUT = os.path.join(V3, "results", "ladder"); MOLS = ["CH4", "H2O", "CO2", "NH3"]; GAS = {"CH4": "CH₄", "H2O": "H₂O", "CO2": "CO₂", "NH3": "NH₃", "CO": "CO", "SO2": "SO₂", "H2S": "H₂S", "Na": "Na", "K": "K"}
PLANETS = ["WASP-39b", "TOI-270d", "K2-18b", "GJ1214b"]; NAME = {"WASP-39b": "WASP-39 b", "TOI-270d": "TOI-270 d", "K2-18b": "K2-18 b", "GJ1214b": "GJ 1214 b"}
PREC = [("jwst", "JWST errors"), ("tier1", "Tier-1 σ")]
RUNGS = ["L0", "L1", "L2", "L2t", "L3", "L3a", "L3m", "L4", "L5", "L6"]
WHAT = {"L0": "Baseline", "L1": "Radius free", "L2": "Wide abundance prior", "L2t": "Wide temperature prior", "L3": "Cloud to 1 Pa and power-law haze", "L3a": "Cloud to 1 Pa only",
        "L3m": "Cloud to 1 Pa and Mie haze", "L4": "Added absorbers", "L5": "L1 to L4 together", "L6": "L5 with the wide temperature prior"}
Q = 0.95; PP = "_p_present"


def mn(x, d=2):
    return "" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.{d}f}".replace("-", "−")


def table(head, rows, align=None):
    align = align or [":--"] * len(head)
    return "\n".join(["| " + " | ".join(head) + " |", "| " + " | ".join(align) + " |"] + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


def category(p_true, q=Q):
    return "confidently recoverable" if p_true > q else ("confidently misclassified" if p_true < 1 - q else "unresolved")


def case_name(k):
    return f"{NAME[k[0]]}, {'JWST errors' if k[1] == 'jwst' else 'Tier-1 σ'}, {k[2]}"


def share_above(tag, thr):
    """The share of a run's posterior weight at ln L above thr, from its saved samples."""
    z = np.load(os.path.join(OUT, "samples", tag + ".npz"), allow_pickle=True); w = z["weights"] / z["weights"].sum(); return float(w[z["logl"] > thr].sum()), float(z["logl"].max())


def sim_runs(src):
    """The combined-rung runs of a simulated set, indexed by spectrum: those with 100 live points and those with 400 (empty while there is none)."""
    S0 = ladder_rows.load(rule=False); ids = list(ladder_rows.SETS[src]); return S0[(S0.rung == src) & S0.sim.isin(ids)].set_index("sim").sort_index(), ladder_rows.sim_big(src).set_index("sim").sort_index()


def sim_stats(src):
    """What the runs with 100 and with 400 live points of a simulated set share and where they differ, over the spectra that have both (H2O)."""
    a, b = sim_runs(src); k = [i for i in b.index if i in a.index]; pa = a.loc[k, "H2O" + PP].to_numpy(float); pb = b.loc[k, "H2O" + PP].to_numpy(float); d = np.abs(pa - pb)
    return dict(n=len(k), done=len(b) == len(ladder_rows.SETS[src]), ids=k, pa=pa, pb=pb, far=[i for i, x in zip(k, d) if x > ladder_rows.DP], dmax_rest=float(max([x for x in d if x <= ladder_rows.DP], default=np.nan)),
                half=[i for i, x, y in zip(k, pa, pb) if (x > 0.5) != (y > 0.5)], q=[i for i, x, y in zip(k, pa, pb) if (x > Q) != (y > Q)], na=int((pa > Q).sum()), nb=int((pb > Q).sum()),
                dmed=float(np.max(np.abs(a.loc[k, "H2O_med"].to_numpy(float) - b.loc[k, "H2O_med"].to_numpy(float)))) if k else np.nan, dz=float(np.median(b.loc[k, "logz"].to_numpy(float) - a.loc[k, "logz"].to_numpy(float))) if k else np.nan)


def near_truth(tag, value, half=0.5):
    """The share of a run's posterior within `half` decades of a simulated log H2O, and the highest ln L it kept."""
    z = np.load(os.path.join(OUT, "samples", tag + ".npz"), allow_pickle=True); w = z["weights"] / z["weights"].sum(); x = z["samples"][:, [str(n) for n in z["names"]].index("H2O")]; return float(w[np.abs(x - value) <= half].sum()), float(z["logl"].max())


def load():
    R = ladder_rows.load()      # one row per case: the last attempt that did not stop at a cap (ladder_rows.py); a run that ended in an error has no result and is listed as missing
    L = pd.read_csv(os.path.join(V3, "results", "jwst_panel", "label_sources.csv")); L = L[L.reduction.isin(PLANETS)]
    lab = {(r.reduction, r.molecule): r.label_in_code for r in L.itertuples()}
    return R, lab


def truth(src="WASP-39b_jwst_L5"):
    """The parameters of the model from which the simulated spectra were drawn: the best fit of the source run, as frozen with the spectra (simulated_from_<rung>.npz)."""
    z = np.load(os.path.join(OUT, "simulated_from_" + src.split("_")[-1] + ".npz"), allow_pickle=True); assert str(z["source"]) == src, (str(z["source"]), src); return dict(zip([str(n) for n in z["names"]], z["best"].astype(float)))


def main():
    R, lab = load(); real = R[R.sim < 0]; sim = R[R.sim >= 0]
    def row(pl, prec, rung):
        r = real[(real.planet == pl) & (real.precision == prec) & (real.rung == rung)]
        return None if r.empty else r.iloc[-1]
    T = []; rows_long = []
    T.append(f"Retrieval ladder: {len(real)} runs on the real spectra and {len(sim)} on simulated spectra in results/ladder/ladder.csv. A label's category at q = {Q}: p_true > q confidently recoverable, p_true < 1 - q confidently misclassified, otherwise unresolved; p_true is P(log abundance > -4) for a label scored present and 1 minus it for one scored absent.")
    missing = [(pl, p, g) for pl in PLANETS for p, _ in PREC for g in ["L0", "L1", "L2", "L2t", "L3", "L4", "L5", "L6"] if row(pl, p, g) is None] + [("WASP-39b", p, g) for p, _ in PREC for g in ("L3a", "L3m") if row("WASP-39b", p, g) is None]
    nd = R[R.rung.isin(ladder_rows.COMBINED) & ~ladder_rows.is_dynesty(R)]; T.append(f"Combined-rung cases still given from a nestle run, their dynesty run not done ({len(nd)}): " + (", ".join(f"{r.planet} {r.precision} {r.rung}" + (f" sim {r.sim}" if r.sim >= 0 else "") for r in nd.itertuples()) or "none"))
    T.append(f"Missing runs ({len(missing)}): " + (", ".join(f"{a} {b} {c}" for a, b, c in missing) if missing else "none")); capped = real[real.capped > 0]
    T.append(f"Runs that stopped at the call cap (1) or the time cap (2), not converged ({len(capped)}): " + (", ".join(f"{r.planet} {r.precision} {r.rung} ({int(r.capped)})" for r in capped.itertuples()) if len(capped) else "none")); T.append("")
    for pl in PLANETS:
        scored = [(m, lab[(pl, m)]) for m in MOLS if lab.get((pl, m)) in ("present", "absent")]
        for prec, pname in PREC:
            T.append(f"== {NAME[pl]}, {pname}; scored labels: " + ", ".join(f"{m} {c}" for m, c in scored)); base = row(pl, prec, "L0")
            T.append(f"{'rung':5s}{'ndim':>5s}{'dlnZ':>9s}{'chi2/bin':>9s}{'T':>7s}" + "".join(f"{m + ' med':>10s}{'p>1e-4':>8s}" for m in MOLS) + "  categories of the scored labels")
            for g in RUNGS:
                r = row(pl, prec, g)
                if r is None: continue
                cats = []
                for m, c in scored:
                    pt = r[f"{m}_p_present"] if c == "present" else 1 - r[f"{m}_p_present"]; cats.append(f"{m}: {category(pt)}")
                T.append(f"{g:5s}{int(r['ndim']):5d}{(r.logz - base.logz) if base is not None else np.nan:9.2f}{r.chi2_per_bin:9.2f}{r.T_med:7.0f}" + "".join(f"{r[m + '_med']:10.2f}{r[m + '_p_present']:8.2f}" for m in MOLS) + "  " + "; ".join(cats))
                for m in MOLS:
                    c = lab.get((pl, m)); pp = r[f"{m}_p_present"]; pt = pp if c == "present" else (1 - pp if c == "absent" else np.nan)
                    rows_long.append(dict(planet=pl, precision=prec, rung=g, molecule=m, label=c, ndim=int(r['ndim']), dlnz=(r.logz - base.logz) if base is not None else np.nan, chi2_per_bin=r.chi2_per_bin, T_med=r.T_med,
                                          med=r[f"{m}_med"], lo=r[f"{m}_lo"], hi=r[f"{m}_hi"], p_present=pp, p_true=pt, category=category(pt) if c in ("present", "absent") else ""))
            T.append("")
    S = pd.DataFrame(rows_long); S.to_csv(os.path.join(OUT, "ladder_summary.csv"), index=False)
    T.append(f"== Combined rungs on the measured spectra: two independent runs with 100 live points, and the rule of 21 December 2026 (a scored label in two categories at q = {Q}, or a probability that differs by more than {ladder_rows.DP}: run again with 400 live points, which the tables then give)")
    for c in ladder_rows.repeats():
        k = c["key"]; pr = lambda r: "missing" if r is None else f"ln Z {r.logz:.2f} +- {r.logzerr:.2f}, " + ", ".join(f"{m} {r[m + '_p_present']:.3f}" for m in MOLS)
        T.append(f"  {k[0]} {k[1]} {k[2]}: dynesty: {pr(c['first'])} | {'nestle' if c['kind'] == 'nestle' else 'dynesty, second seed'}: {pr(c['second'])} | " + ("not yet comparable" if c["dp"] is None else f"largest difference {c['dp']:.3f}; labels in two categories: {', '.join(c['cats']) or 'none'}; rule applies: {'yes' if c['apply'] else 'no'}")
                 + (f" | 400 live points: {pr(c['big'])}" if c["big"] is not None else (" | 400 live points: NOT DONE" if c["apply"] else "")))
    T.append("")
    # the simulated-spectrum test (AG13)
    if len(sim):
        for src, part in (("L5", sim[sim.sim < 100]), ("L6", sim[sim.sim >= 100])):
            if part.empty: continue
            tr = truth(f"WASP-39b_jwst_{src}"); T.append(f"== Simulated spectra (Tier-1 noise drawn on the best fit of {src} to WASP-39 b at JWST errors; truth log H2O = {tr['H2O']:.2f}, T = {tr['T']:.0f} K), H2O" + ("" if src == "L5" else "; set added on 17 December 2026, not one of the recorded expectations"))
            for g, s in part.groupby("rung"):
                p = s.H2O_p_present.to_numpy(); cov = int(((s.H2O_lo <= tr["H2O"]) & (s.H2O_hi >= tr["H2O"])).sum())
                T.append(f"  retrieved with {g}: {len(p)} draws ({int((s.capped > 0).sum())} stopped at a cap); p_present > 0.5 in {int((p > 0.5).sum())}, > 0.95 in {int((p > 0.95).sum())}, < 0.05 in {int((p < 0.05).sum())}; posterior medians: median {np.median(s.H2O_med):.2f}, range {s.H2O_med.min():.2f} to {s.H2O_med.max():.2f}; truth inside the 16th to 84th percentiles in {cov}; median above the truth in {int((s.H2O_med > tr['H2O']).sum())}, by more than a decade in {int((s.H2O_med > tr['H2O'] + 1).sum())}; median T {np.median(s.T_med):.0f} K")
            if src == "L6":
                s0 = part[part.rung == "L0"]; s6 = part[part.rung == "L6"]
                if min(len(s0), len(s6)) >= 20: T.append(f"  expected of the added set: baseline p_present < 0.05 in at least 15 ({int((s0.H2O_p_present < 0.05).sum())}) and median of medians within half a decade of -5.0 ({np.median(s0.H2O_med):.2f}); L6 p_present > 0.5 in at least 15 ({int((s6.H2O_p_present > 0.5).sum())}) and median more than a decade above the truth in at least 10 ({int((s6.H2O_med > tr['H2O'] + 1).sum())})")
        for src in ladder_rows.SETS:
            a_, b_ = sim_runs(src); st = sim_stats(src)
            if not st["n"]: continue
            T.append(f"== Simulated set from {src}, retrieved with {src}: runs with 400 live points ({len(b_)} of {len(a_)} done) beside the runs with 100; the tables give the set from the runs with " + ("400" if st["done"] else "100 until all are done") + " (REVISION_EXPECTATIONS.md, notes of 24 and 29 December 2026)")
            T.append(f"  {'spectrum':>8s}{'p, 400':>9s}{'median':>8s}{'ln Z':>9s}{'p, 100':>9s}{'median':>8s}{'ln Z':>9s}")
            for i in st["ids"]: T.append(f"  {i:8d}{b_.loc[i, 'H2O' + PP]:9.3f}{b_.loc[i, 'H2O_med']:8.2f}{b_.loc[i, 'logz']:9.2f}{a_.loc[i, 'H2O' + PP]:9.3f}{a_.loc[i, 'H2O_med']:8.2f}{a_.loc[i, 'logz']:9.2f}")
            T.append(f"  p_present differs by more than {ladder_rows.DP} in {len(st['far'])} ({', '.join(map(str, st['far'])) or 'none'}), by at most {st['dmax_rest']:.3f} in the others; on different sides of 0.5: {len(st['half'])}; of {Q}: {len(st['q'])} ({', '.join(map(str, st['q'])) or 'none'}); above {Q}: {st['nb']} with 400 live points, {st['na']} with 100 (same spectra); largest difference of the medians {st['dmed']:.2f}; median of ln Z(400) - ln Z(100) {st['dz']:+.2f}")
        T.append("")
    # expectations
    T.append("== Expectations AG9 to AG15 (REVISION_EXPECTATIONS.md, written before the ladder ran)")
    def g(pl, prec, rung, col):
        r = row(pl, prec, rung); return None if r is None else round(float(r[col]), 3)
    def say(tag, cond, text): T.append(f"  {tag}: " + ("not yet testable; " if cond is None else ("MET; " if cond else "NOT MET; ")) + text)
    a, b = g("WASP-39b", "jwst", "L0", "chi2_per_bin"), g("WASP-39b", "jwst", "L5", "chi2_per_bin")
    say("AG9", None if None in (a, b) else (b < a / 2 and b > 2), f"chi2 per bin at JWST errors: L0 {a}, L5 {b} (expected: falls by more than half and stays above 2)")
    for prec, _ in PREC:
        d = {r_: (None if g("WASP-39b", prec, r_, "H2O_med") is None or g("WASP-39b", prec, "L0", "H2O_med") is None else g("WASP-39b", prec, r_, "H2O_med") - g("WASP-39b", prec, "L0", "H2O_med")) for r_ in ("L1", "L2", "L2t", "L3", "L4")}
        ok = None if any(d[k] is None for k in ("L1", "L2", "L3", "L4")) else (d["L3"] == max(d[k] for k in ("L1", "L2", "L3", "L4")) and d["L3"] >= 1 and abs(d["L1"]) < 0.5)
        say(f"AG10 ({prec})", ok, "shift of the H2O median from L0 in decades: " + ", ".join(f"{k} {v:+.2f}" for k, v in d.items() if v is not None) + " (expected: L3 the largest of L1 to L4, at least +1; L1 below 0.5; L2t was added after the expectation)")
    a, b = g("WASP-39b", "jwst", "L5", "H2O_p_present"), g("WASP-39b", "tier1", "L5", "H2O_p_present")
    say("AG11", None if None in (a, b) else (a > 0.5 and 0.05 <= b <= 0.95), f"H2O p_present at L5: JWST {a}, Tier-1 {b} (expected: above 0.5; between 0.05 and 0.95)")
    a, lo, hi = g("WASP-39b", "jwst", "L5", "CO2_med"), g("WASP-39b", "jwst", "L5", "CO2_lo"), g("WASP-39b", "jwst", "L5", "CO2_hi")
    say("AG12", None if a is None else (abs(a + 4.5) <= 1 and (hi - lo) < 2), f"CO2 at L5, JWST: median {a}, 16th to 84th percentile {lo} to {hi} (expected: bounded, within one decade of -4.5)")
    if len(sim):
        s5 = sim[sim.sim < 100]; p5 = s5[s5.rung == "L5"].H2O_p_present.to_numpy(); p0 = s5[s5.rung == "L0"].H2O_p_present.to_numpy()
        say("AG13", None if min(len(p5), len(p0)) < 20 else ((p5 > 0.5).sum() >= 15 and (p5 > 0.95).sum() < 10 and (p0 < 0.5).sum() >= 15), f"relaxed model ({'runs with 400 live points' if sim_stats('L5')['done'] else 'runs with 100 live points, those with 400 not all done'}): {int((p5 > 0.5).sum())} of {len(p5)} above 0.5, {int((p5 > 0.95).sum())} above 0.95; baseline: {int((p0 < 0.5).sum())} of {len(p0)} below 0.5")
    else: say("AG13", None, "no simulated spectra retrieved yet")
    v = {pl: (g(pl, "jwst", "L0", "CH4_p_present"), g(pl, "jwst", "L5", "CH4_p_present")) for pl in ("TOI-270d", "K2-18b", "GJ1214b")}
    gj = [g("GJ1214b", "jwst", r_, "CH4_p_present") for r_ in ("L0", "L1", "L2", "L3", "L4", "L5")]
    ok = None if any(x is None for t in v.values() for x in t) or any(x is None for x in gj) else (all(v[pl][1] > v[pl][0] and v[pl][1] > 0.5 for pl in ("TOI-270d", "K2-18b")) and max(gj) < 0.5)
    say("AG14", ok, "CH4 p_present at JWST errors, L0 then L5: " + "; ".join(f"{pl} {a} -> {b}" for pl, (a, b) in v.items()) + " (expected: rises and exceeds 0.5 on TOI-270 d and K2-18 b; below 0.5 at every rung on GJ 1214 b)")
    cross = {}
    for r_ in ("L1", "L2", "L2t", "L3", "L4"):
        n = 0; tot = 0
        for pl in PLANETS:
            for prec, _ in PREC:
                for m in MOLS:
                    if lab.get((pl, m)) not in ("present", "absent"): continue
                    a, b = g(pl, prec, "L0", f"{m}_p_present"), g(pl, prec, r_, f"{m}_p_present")
                    if None in (a, b): continue
                    tot += 1; n += int((a > 0.5) != (b > 0.5))
        cross[r_] = (n, tot)
    full = all(t == max(t for _, t in cross.values()) and t > 0 for _, t in cross.values()) and not missing
    say("AG15", (cross["L2"][0] <= cross["L3"][0]) if full else None, "scored labels that cross p = 0.5 from the baseline, by single relaxation: " + ", ".join(f"{k} {n} of {t}" for k, (n, t) in cross.items()) + " (expected: the wide abundance prior, L2, moves no more labels than the aerosol rung, L3)")
    open(os.path.join(OUT, "ladder_summary.txt"), "w").write("\n".join(T) + "\n"); print("\n".join(T))
    supplement(real, sim, lab, row, missing)
    # the table of the main text: WASP-39 b, every rung, both precisions
    what = {"L0": "Nothing (baseline)", "L1": "Radius", "L2": "Abundance prior", "L2t": "Temperature prior", "L3": "Aerosols", "L4": "Absorbers", "L5": "L1 to L4 together", "L6": "L5 with L2t"}; rows = []
    bj = row("WASP-39b", "jwst", "L0")
    for g in what:
        j = row("WASP-39b", "jwst", g); t = row("WASP-39b", "tier1", g)
        if j is None or t is None: continue
        rows.append([g, what[g], "0" if g == "L0" else f"{j.logz - bj.logz:+.0f}".replace("-", "−"), f"{j.chi2_per_bin:.1f}", f"{j.T_med:.0f}", f"{mn(j.H2O_med)} ({mn(j.H2O_lo)} to {mn(j.H2O_hi)})", f"{j.H2O_p_present:.2f}", f"{t.chi2_per_bin:.2f}", f"{mn(t.H2O_med)} ({mn(t.H2O_lo)} to {mn(t.H2O_hi)})", f"{t.H2O_p_present:.2f}"])
    open(os.path.join(os.path.dirname(OUT.rstrip("/")), "..", "jhss", "r2_table_ladder.md"), "w").write(table(["Rung", "Relaxed", "Δ ln Z", "χ² per bin", "T (K)", "log H₂O", "p", "χ² per bin, Tier-1", "log H₂O, Tier-1", "p, Tier-1"], rows) + "\n")


def supplement(real, sim, lab, row, missing):
    out = ["## S15. The reference retrieval relaxed one assumption at a time\n"]
    col = lambda c: real[c].fillna(0) if c in real else pd.Series(0, index=real.index)
    dyn = ladder_rows.is_dynesty(real); single = real[~real.rung.isin(ladder_rows.COMBINED)]; comb = real[real.rung.isin(ladder_rows.COMBINED)]; ncap = int((real.capped > 0).sum()); how = ""
    ncont = int((col("segments")[~dyn] > 1).sum()); nfast = int((col("fast") > 0).sum()); npool = int((col("pool")[dyn] > 1).sum()); P = ladder_rows.pairs(); Pr = [x for x in P if x[0].sim < 0]; Ps = [x for x in P if x[0].sim >= 0]
    left = comb[~dyn[comb.index]]          # combined rungs whose dynesty run does not exist yet
    how += (f" The sampler was set by the kind of rung. The baseline and the single-change rungs ({int(single['ndim'].min())} to {int(single['ndim'].max())} free parameters) used nestle (multi-ellipsoid bounds, each new point drawn uniformly within them) with 200 live points."
            f" The combined rungs L5 and L6 ({int(comb['ndim'].min())} to {int(comb['ndim'].max())} free parameters) used dynesty 3.2.0 (multi-ellipsoid bounds, each new point found by random-slice sampling with {ladder_rows.SLICES} slices) with 100 live points (400 in the cases named below) and the same prior,"
            " likelihood and stopping rule, on the measured and on the simulated spectra alike, because a uniform draw within ellipsoids is accepted ever more rarely as the number of parameters grows."
            f" nestle was also run on the combined rungs with 100 live points: it reached the stopping rule in {len(Pr)} of the {len(comb)} on the measured spectra, and Table S33 sets its results beside those of dynesty with 100 live points for those"
            + (f" and for {len(Ps)} of the simulated spectra" if Ps else "") + ".")
    lefts = sim[sim.rung.isin(ladder_rows.COMBINED) & ~ladder_rows.is_dynesty(sim)] if len(sim) else sim
    if len(left) or len(lefts): how += f" [[TODO: {len(left)} of the combined rungs on the measured spectra and {len(lefts)} on the simulated spectra had no dynesty run when this was written and are given from nestle's.]]"
    how += (" On a 15-dimensional correlated Gaussian with a known evidence and 100 live points, dynesty at this setting returns the posterior widths to within 1 % and a ln Z that is 0.29 ± 0.14 too high, and nestle a ln Z that is 2.39 ± 0.09 too high"
            " (`checks/sampler_bias_check.py`). Differences of ln Z of a few units are therefore not interpreted, between a single-change rung and a combined one least of all; the differences the text relies on are of tens to hundreds.")
    mc = os.path.join(OUT, "modes_check.jsonl")
    if os.path.exists(mc):
        import json
        M = [json.loads(x) for x in open(mc) if x.strip()]; split = [m for m in M if m["two_groups"] > 0]; far = [m for m in split if m["group_dlnl"] > 10]; near = [m for m in split if m["group_dlnl"] <= 10]
        ruled = {"_".join(c["key"][:3]) for c in ladder_rows.repeats() if c["apply"]}; nr = [m for m in near if "_".join(m["tag"].split("_")[:3]) in ruled and "sim" not in m["tag"]]; near = [m for m in near if m not in nr]
        mixed = [m for m in near if (m["group_h2o"] > -4) != (m["main_h2o"] > -4)]; same = [m for m in near if m not in mixed]; assert all(m["group_h2o"] > -4 and m["main_h2o"] > -4 for m in same)
        nm = lambda t: (lambda a: f"{NAME.get(a[0], a[0])}, {'JWST errors' if a[1] == 'jwst' else 'Tier-1 σ'}, {a[2]}" + (f", simulated spectrum {a[3][3:]}" if len(a) > 3 and a[3].startswith("sim") else "") + (", second seed" if a[-1] == "seed2" else "") + (", 400 live points" if a[-1] == "n400" else ""))(t.split("_"))
        how += (f" Slice sampling keeps the shares of separate solutions less well than a uniform draw does (`checks/dynesty_check.py`), so each of the {len(M)} dynesty runs was checked for separate solutions (`checks/modes_check.py`)."
                f" In {len(M) - len(split)} the live points never divided in two groups of 15 or more." + (f" In {len(far)} ({'; '.join(nm(m['tag']) for m in far)}) they did for a time, and the smaller group lay more than 10 units of ln L below the final posterior, so it has no share in it." if far else "")
                + (" In " + str(len(same)) + " runs of simulated spectra the smaller group reached within a few units of ln L of the final posterior with H₂O above 10⁻⁴ in both groups: " + "; ".join(f"{nm(m['tag'])} (median log H₂O {mn(m['group_h2o'])} in the smaller group and {mn(m['main_h2o'])} in the other, {m['group_dlnl']:.1f} units apart)" for m in same) + "; the counts of Tables S31 and S32 do not depend on the shares of these groups." if same else "")
                + (" In " + str(len(mixed)) + " more the two groups lie on the two sides of 10⁻⁴: " + "; ".join(f"{nm(m['tag'])} (median log H₂O {mn(m['group_h2o'])} in the smaller group and {mn(m['main_h2o'])} in the other, {m['group_dlnl']:.1f} units apart)" for m in mixed) + "; there the probability that H₂O exceeds 10⁻⁴ rests on the shares of the two groups, and Table S34 gives it as the run returned it." if mixed else "")
                + (f" The other {len(nr)} are runs of {' and '.join(sorted({NAME[m['tag'].split('_')[0]] + ' at ' + ('JWST errors' if m['tag'].split('_')[1] == 'jwst' else 'the Tier-1 σ') for m in nr}))}, the case of the next paragraph." if nr else ""))
    C = [c for c in ladder_rows.repeats() if c["dp"] is not None]; allc = ladder_rows.repeats(); rep2 = ""
    if C:
        ok = [c for c in C if not c["apply"]]; bad = [c for c in C if c["apply"]]; seeds = [c for c in C if c["kind"] == "seed"]
        rep2 += (f"Every combined rung on a measured spectrum was run twice independently with 100 live points: by nestle and by dynesty where nestle reached the stopping rule ({sum(c['kind'] == 'nestle' for c in C)} cases), and by dynesty under two seeds where it did not"
                 f" ({'; '.join(case_name(c['key']) for c in seeds)})." + (f" [[TODO: {len(allc) - len(C)} of the {len(allc)} cases had only one finished run when this was written.]]" if len(allc) > len(C) else "")
                 + f" A rule recorded on 21 December 2026, before 11 of the 13 pairs of samplers existed and before any run with more live points (`REVISION_EXPECTATIONS.md`), says what follows from a pair that does not agree: where the two runs put a scored label in different categories at q = {Q}, or differ by more than {ladder_rows.DP} in the posterior probability that any of the four abundances exceeds 10⁻⁴, the case is run again with 400 live points, and Tables S29 and S30, the figure and the main text give that run."
                 f" In {len(ok)} cases the two runs agree: no label changes category, and the largest difference in a probability is {max(c['dp'] for c in ok):.2f}." if ok else "")
        why = []
        for c in bad:
            a_, b_ = c["first"], c["second"]; other = "nestle" if c["kind"] == "nestle" else "the second seed"
            if c["dp"] > ladder_rows.DP: why.append(f"{case_name(c['key'])}, where the probabilities differ by up to {c['dp']:.2f} between the two {'seeds' if c['kind'] == 'seed' else 'samplers'}")
            else: why.append(f"{case_name(c['key'])}, where the probability for {' and '.join(GAS[m] for m in c['cats'])} is {' and '.join(f'{b_[m + PP]:.3f}' for m in c['cats'])} from {other} and {' and '.join(f'{a_[m + PP]:.3f}' for m in c['cats'])} from dynesty, on the two sides of the threshold")
        if bad: rep2 += f" The rule applies in {len(bad)}: " + "; ".join(why) + ". Table S33 lists every one of these runs."
        nobig = [c for c in bad if c["big"] is None]
        if nobig: rep2 += f" [[TODO: the run with 400 live points had not finished for {'; '.join(case_name(c['key']) for c in nobig)}.]]"
        for c in bad:
            if c["kind"] != "seed" or c["big"] is None or c["dp"] <= ladder_rows.DP: continue
            tag = "_".join(c["key"][:3]); m1 = share_above(tag, 0)[1]; m2 = share_above(tag + "_seed2", 0)[1]; thr = min(m1, m2); lo_tag, hi_tag = (tag + "_seed2", tag) if m2 < m1 else (tag, tag + "_seed2")
            sh, mh = share_above(hi_tag, thr); sb, mb = share_above(tag + "_n400", thr); big = c["big"]; cats = {m: category(big[m + "_p_present"] if lab[(c["key"][0], m)] == "present" else 1 - big[m + "_p_present"]) for m in MOLS if lab.get((c["key"][0], m)) in ("present", "absent")}
            rep2 += (f" On {case_name(c['key'])}, the {'second' if lo_tag.endswith('seed2') else 'first'} seed found no fit better than ln L = {mn(thr, 1)}; {sh:.2f} of the other seed's posterior lies above that value (best fit {mn(mh, 1)}), and {sb:.2f} of the posterior of the run with 400 live points (best fit {mn(mb, 1)})."
                     f" With 400 live points ln Z is {mn(big.logz)} ± {mn(big.logzerr)}, {'between' if min(c['first'].logz, c['second'].logz) <= big.logz <= max(c['first'].logz, c['second'].logz) else 'against'} the {mn(max(c['first'].logz, c['second'].logz))} and {mn(min(c['first'].logz, c['second'].logz))} of the two seeds, and the probabilities are " + ", ".join(f"{GAS[m]} {big[m + '_p_present']:.2f}" for m in MOLS)
                     + ("; every scored label is unresolved." if set(cats.values()) == {"unresolved"} else "; the scored labels are " + ", ".join(f"{GAS[m]} {v}" for m, v in cats.items()) + "."))
        if any(c["kind"] == "seed" and c["dp"] > ladder_rows.DP for c in bad): rep2 += " In these cases 100 live points do not settle how much weight the best-fitting region carries, and the text relies only on what the three runs share."
        for c in bad:                                                                  # the pairs of samplers under the rule: what the run with 400 live points gave
            if c["kind"] != "nestle" or c["big"] is None: continue
            big = c["big"]; tag = "_".join(c["key"][:3]); cats = {m: category(big[m + "_p_present"] if lab[(c["key"][0], m)] == "present" else 1 - big[m + "_p_present"]) for m in MOLS if lab.get((c["key"][0], m)) in ("present", "absent")}
            rep2 += f" On {case_name(c['key'])}, the run with 400 live points gives ln Z = {mn(big.logz)} ± {mn(big.logzerr)} (nestle {mn(c['second'].logz)} ± {mn(c['second'].logzerr)}, dynesty with 100 live points {mn(c['first'].logz)} ± {mn(c['first'].logzerr)}) and the probabilities " + ", ".join(f"{GAS[m]} {big[m + '_p_present']:.2f}" for m in MOLS) + "; the scored labels are " + ", ".join(f"{GAS[m]} {v}" for m, v in cats.items()) + "."
            if c["dp"] > ladder_rows.DP:                                               # two parts of the posterior on the two sides of the threshold of the molecule that differs most
                m = max(MOLS, key=lambda g: abs(c["first"][g + PP] - c["second"][g + PP])); z = np.load(os.path.join(OUT, "samples", tag + "_n400.npz"), allow_pickle=True)
                j = [str(x) for x in z["names"]].index(m); s = z["samples"][:, j]; w = z["weights"] / z["weights"].sum(); hi = s > -4
                med = lambda k: (lambda o: s[k][o][np.searchsorted(np.cumsum(w[k][o]) / w[k].sum(), 0.5)])(np.argsort(s[k]))
                rep2 += (f" Its posterior has two parts that fit equally well: {GAS[m]} above 10⁻⁴ (median log abundance {mn(med(hi))}, best fit ln L = {mn(z['logl'][hi].max(), 1)}) and below it (median {mn(med(~hi))}, best fit {mn(z['logl'][~hi].max(), 1)})."
                         f" The first part holds {c['second'][m + PP]:.2f} of nestle's posterior, {c['first'][m + PP]:.2f} of dynesty's with 100 live points and {big[m + PP]:.2f} with 400. The three runs agree on the two parts and on their equal fit and not on their weights, so the text states the weight as that of the largest run and draws no conclusion that needs it.")
    if ncont: how += f" {ncont} of the nestle runs reached a limit of time before the stopping rule and were continued from their saved state (dead points, live points and iteration count) with the same loop and the same stopping rule (`nestle_resume.py`; on a likelihood with a known evidence and on one of these retrievals, a continued run agrees with an uninterrupted one within the sampler's own error, `checks/nestle_resume_check.py`)."
    if npool: how += f" {npool} of the dynesty runs evaluated four proposals at once on four processes."
    if nfast: how += f" {nfast} of the runs computed the molecular opacity sum with a replacement that performs TauREx's arithmetic in the same order without its repeated look-ups (`fast_absorption.py`); on 880 test models across the four planets and every rung its spectra equal TauREx's to the last bit (`checks/fast_absorption_check.py`)."
    out.append("This section gives every run of the retrieval ladder of the main text. The baseline (L0) is the reference retrieval as it was run on the real spectra: CH₄, H₂O, CO₂ and NH₃ free over 10⁻⁹ to 10⁻² in a hydrogen-helium atmosphere, an isothermal temperature between 0.7 and 1.05 of the catalogue's equilibrium temperature, a grey cloud top between 5 × 10² and 10⁶ Pa, the radius fixed and a depth offset free. Each rung changes what Table S28 lists. Every run used nested sampling on the measured bins, stopped when the remaining evidence would raise ln Z by less than 0.5, once with the spectrum's JWST errors and once with Ariel's Tier-1 σ in the likelihood." + how + " The numbers are those of `results/ladder/ladder.csv`, written by `ladder_retrieval.py`, and of `results/ladder/ladder_summary.txt`, written by `checks/ladder_tables.py`; where a run was made more than once, the tables use the last attempt with the rung's sampler that reached the stopping rule, or the run with 400 live points where the rule below calls for one (`ladder_rows.py`)." + (f" [[TODO: {len(missing)} runs had not finished when this was written.]]" if missing else "") + (f" [[TODO: {ncap} of the runs listed stopped at a cap and had not reached the stopping rule when this was written.]]" if ncap else "") + "\n")
    if rep2: out.append(rep2 + "\n")
    simtxt = ""; done = {src: False for src in ladder_rows.SETS}
    if len(sim):
        st = {src: sim_stats(src) for src in ladder_rows.SETS}; done = {src: st[src]["done"] for src in st}; a5, b5 = sim_runs("L5"); a6, b6 = sim_runs("L6"); t5 = truth("WASP-39b_jwst_L5")["H2O"]; lst = lambda v: ("spectrum " if len(v) == 1 else "spectra ") + ", ".join(map(str, v[:-1])) + (" and " if len(v) > 1 else "") + str(v[-1])
        def both(x):          # what the two settings share and where they differ, for a set whose runs with 400 live points are all done
            return (f"Over the 20 spectra the probability differs between the two runs by more than {ladder_rows.DP} in {len(x['far'])}" + (f" ({lst(x['far'])})" if x["far"] else "") + f" and by at most {x['dmax_rest']:.2f} in the others, and the posterior medians differ by at most {x['dmed']:.1f} decades."
                    + (" No probability lies on different sides of 0.5" if not x["half"] else f" {len(x['half'])} lie on different sides of 0.5 ({lst(x['half'])})") + (f", and {len(x['q'])} lie on different sides of {Q} ({lst(x['q'])}), so that {x['nb']} of the 20 are above {Q} with 400 live points and {x['na']} with 100." if x["q"] else f", and none on different sides of {Q}: {x['nb']} of the 20 are above it in both."))
        if 13 in b5.index and 106 in b6.index:
            n13a, l13a = near_truth("WASP-39b_tier1_L5_sim13", t5); n13b, l13b = near_truth("WASP-39b_tier1_L5_sim13_n400", t5)
            # the first three sentences restate the second note of 23 December 2026 in REVISION_EXPECTATIONS.md (the count of 5 and the range of the excess are that note's)
            simtxt = ("The combined-rung runs of the simulated spectra (Tables S31 and S32) were first made once each with 100 live points, so the rule above did not cover them. In 5 of the 20 runs of the set simulated from L5, the simulated model itself had a higher likelihood than any point the sampler had kept (by 1.0 to 3.8 in ln L)."
                      " A check recorded on 23 December 2026, before it was run, took the spectrum with the largest such excess (spectrum 13) and one spectrum of the set simulated from L6 (spectrum 106) and ran each again with 400 live points. Its criterion: a set stands as run if the probability that H₂O exceeds 10⁻⁴ is within 0.2 of the run with 100 live points and the posterior median of log H₂O is within one decade of it; otherwise every combined-rung run of that set is made again with 400 live points and the set is reported from those."
                      f" Spectrum 106 met it: the probability is {b6.loc[106, 'H2O' + PP]:.3f} with 400 live points and {a6.loc[106, 'H2O' + PP]:.3f} with 100, and the median {mn(b6.loc[106, 'H2O_med'])} and {mn(a6.loc[106, 'H2O_med'])}."
                      f" Spectrum 13 did not: the probability is {b5.loc[13, 'H2O' + PP]:.3f} with 400 live points and {a5.loc[13, 'H2O' + PP]:.3f} with 100 (medians {mn(b5.loc[13, 'H2O_med'])} and {mn(a5.loc[13, 'H2O_med'])}). The larger run found a best fit {l13b - l13a:.1f} higher in ln L and has {n13b:.2f} of its posterior within half a decade of the simulated log H₂O, where the smaller run has {n13a:.3f}: the smaller run had missed the region of the simulated model.")
            if done["L5"]: simtxt += " The other 19 combined-rung runs of the set simulated from L5 were therefore made again with 400 live points, and Table S31, the main text and expectation AG13 use the 20 runs with 400 live points. " + both(st["L5"])
            else: simtxt += f" [[TODO: {len(b5)} of the 20 runs of the set simulated from L5 with 400 live points had finished when this was written; Table S31 gives the runs with 100 live points until all have.]]"
            simtxt += " Because single runs with 100 live points moved across the 0.95 line in this way, the set simulated from L6 was also run again with 400 live points, although its check had passed and the criterion did not require it (recorded on 29 December 2026, before any of those runs)."
            if done["L6"]: simtxt += " Table S32 and the main text use its 20 runs with 400 live points. " + both(st["L6"])
            else: simtxt += f" [[TODO: {len(b6)} of the 20 runs of the set simulated from L6 with 400 live points had finished when this was written; Table S32 gives the runs with 100 live points until all have.]]"
            simtxt += " Table S34 lists both runs of every simulated spectrum. The baseline runs of the simulated spectra (nestle, 200 live points, 7 free parameters) were not part of the check and stand."
    if simtxt: out.append(simtxt + "\n")
    out.append("**Table S28.** The rungs of the ladder. Rungs L2t and L6 were added after the expectations were recorded and before any rung ran.\n")
    out.append(table(["Rung", "Change from the baseline"], [
        ["L0", "None"], ["L1", "Planetary radius free between 0.8 and 1.2 of the catalogue value"], ["L2", "Abundance prior of every free gas widened to 10⁻¹² to 10⁻⁰·³"],
        ["L2t", "Temperature prior widened to 0.3 to 1.5 of the equilibrium temperature"], ["L3", "Cloud top free between 1 and 10⁶ Pa, and a power-law haze with free amplitude and slope"],
        ["L3a", "Cloud top free between 1 and 10⁶ Pa, no haze (WASP-39 b only)"], ["L3m", "Cloud top free between 1 and 10⁶ Pa, and a Mie haze with free density (WASP-39 b only)"],
        ["L4", "CO, SO₂ and H₂S added as free gases over 10⁻⁹ to 10⁻²; Na and K as well for WASP-39 b"], ["L5", "L1, L2, L3 and L4 together"], ["L6", "L5 with the temperature prior of L2t"]]) + "\n")
    rows = []
    for pl in PLANETS:
        for prec, pname in PREC:
            base = row(pl, prec, "L0")
            for k, g in enumerate(r_ for r_ in RUNGS if row(pl, prec, r_) is not None):
                r = row(pl, prec, g)
                rows.append([f"{NAME[pl]}, {pname}" if k == 0 else "", g + ("†" if r.npoints == 400 else ""), int(r['ndim']), mn(r.logz - base.logz, 1) if base is not None else "", mn(r.chi2_per_bin), f"{r.T_med:.0f}"] +
                            [f"{mn(r[m + '_med'])} ({mn(r[m + '_lo'])} to {mn(r[m + '_hi'])}); {mn(r[m + '_p_present'])}" for m in MOLS])
    out.append("**Table S29.** Every run of the ladder on the real spectra. Δ ln Z is the log-evidence minus the baseline's for the same spectrum and errors; χ² per bin is that of the best-fitting sample over the measured bins; T is the posterior median temperature. For each molecule the cell gives the posterior median of the logarithm of the abundance, its 16th to 84th percentiles and, after the semicolon, the posterior probability that the abundance exceeds 10⁻⁴." + (" A dagger marks a run with 400 live points (see the text above and Table S33)." if (real.npoints == 400).any() else "") + "\n")
    out.append(table(["Planet, errors", "Rung", "Free parameters", "Δ ln Z", "χ² per bin", "T (K)"] + [GAS[m] for m in MOLS], rows, [":--", ":--", "--:", "--:", "--:", "--:"] + [":--"] * 4) + "\n")
    extra = [m for m in ("CO", "SO2", "H2S", "Na", "K") if f"{m}_med" in real.columns]
    rows = []
    for pl in PLANETS:
        for prec, pname in PREC:
            for g in ("L4", "L5", "L6"):
                r = row(pl, prec, g)
                if r is None: continue
                rows.append([f"{NAME[pl]}, {pname}", g] + [("" if np.isnan(r[m + "_med"]) else f"{mn(r[m + '_med'])} ({mn(r[m + '_lo'])} to {mn(r[m + '_hi'])})") for m in extra])
    if rows:
        out.append("**Table S30.** The added absorbers on the rungs that include them: posterior median of the logarithm of the abundance with its 16th to 84th percentiles. An interval that spans most of the prior means that the gas is not constrained.\n")
        out.append(table(["Planet, errors", "Rung"] + [GAS[m] for m in extra], rows) + "\n")
    if len(sim):
        for num, src, part in (("S31", "L5", sim[sim.sim < 100]), ("S32", "L6", sim[sim.sim >= 100])):
            if part.empty: continue
            rows = []; tr = truth(f"WASP-39b_jwst_{src}")
            groups = list(part.groupby("rung")) + ([(src + ", 100 live points", sim_runs(src)[0])] if done[src] else [])
            for g, s in groups:
                p = s.H2O_p_present.to_numpy(); rows.append([g + (", 400 live points" if g == src and done[src] else ""), len(p), int((p > 0.5).sum()), int((p > 0.95).sum()), int((p < 0.05).sum()), mn(float(np.median(s.H2O_med))), f"{mn(float(s.H2O_med.min()))} to {mn(float(s.H2O_med.max()))}", int(((s.H2O_lo <= tr["H2O"]) & (s.H2O_hi >= tr["H2O"])).sum())])
            out.append(f"**Table {num}.** Spectra simulated from the best fit of the combined rung {src} to WASP-39 b at JWST errors (log H₂O = {mn(tr['H2O'])}, T = {tr['T']:.0f} K) with Tier-1 noise, retrieved with {src} and with the baseline: the number of noise draws in which the posterior probability that H₂O exceeds 10⁻⁴ is above 0.5, above 0.95 and below 0.05; the median and the range over draws of the posterior median; and the number of draws in which the simulated value lies between the 16th and 84th percentiles of the posterior."
                       + (f" The text uses the runs of {src} with 400 live points; the runs with 100 live points were made first (see the text above and Table S34)." if done[src] else "")
                       + ("" if src == "L5" else " This set was added after the ladder's results on the real spectra were seen and is not one of the recorded expectations; its noise draws are those of Table S31.") + "\n")
            out.append(table(["Retrieved with", "Draws", "Above 0.5", "Above 0.95", "Below 0.05", "Median log H₂O", "Range of medians", "Truth inside 16th to 84th"], rows, [":--"] + ["--:"] * 7) + "\n")
    P = ladder_rows.pairs()
    if P:
        rows = []; dz = []; dp = []; dm = []; cell = lambda r: [f"{int(r.ncall):,}", f"{mn(r.logz)} ± {mn(r.logzerr)}", mn(r.chi2_per_bin), f"{r.T_med:.0f}"] + [f"{mn(r[m + '_med'])} ({mn(r[m + '_lo'])} to {mn(r[m + '_hi'])}); {mn(r[m + '_p_present'])}" for m in MOLS]
        for c in sorted(allc, key=lambda c: (PLANETS.index(c["key"][0]), c["key"][1] != "jwst", c["key"][2])):
            runs = ([(c["second"], "nestle")] if c["kind"] == "nestle" and c["second"] is not None else []) + ([(c["first"], "dynesty")] if c["first"] is not None else []) + ([(c["second"], "dynesty, second seed")] if c["kind"] == "seed" and c["second"] is not None else []) + ([(c["big"], "dynesty, 400 live points")] if c["big"] is not None else [])
            for k, (r, who) in enumerate(runs): rows.append([case_name(c["key"]) if k == 0 else "", who] + cell(r))
        for a_, b_ in sorted(Ps, key=lambda x: x[0].sim):
            for k, (r, who) in enumerate(((a_, "nestle"), (b_, "dynesty"))): rows.append([f"{case_name(tuple(a_[['planet', 'precision', 'rung']]))}, simulated spectrum {int(a_.sim)}" if k == 0 else "", who] + cell(r))
        for a_, b_ in P:
            dz.append(b_.logz - a_.logz); dp.append(max(abs(b_[m + "_p_present"] - a_[m + "_p_present"]) for m in MOLS)); dm.append(sum((a_[m + "_p_present"] > 0.5) != (b_[m + "_p_present"] > 0.5) for m in MOLS))
        out.append(f"**Table S33.** Independent runs of the combined rungs: every run on the measured spectra, and the {len(Ps)} simulated spectra that both samplers completed (columns as in Table S29, with the number of likelihood calls and ln Z in place of Δ ln Z; 100 live points unless stated). Over the {len(P)} pairs of nestle and dynesty, dynesty's ln Z minus nestle's has a median of {mn(float(np.median(dz)))} (range {mn(min(dz))} to {mn(max(dz))});"
                   f" the largest difference in the probability that an abundance exceeds 10⁻⁴ is {max(dp):.2f}, and {sum(dm)} of the {4 * len(P)} probabilities lie on different sides of 0.5.\n")
        out.append(table(["Run", "Sampler", "Likelihood calls", "ln Z", "χ² per bin", "T (K)"] + [GAS[m] for m in MOLS], rows, [":--", ":--", "--:", "--:", "--:", "--:"] + [":--"] * 4) + "\n")
    if len(sim) and any(len(sim_runs(src)[1]) for src in ladder_rows.SETS):
        rows = []; cell = lambda r: [f"{r['H2O' + PP]:.3f}", f"{mn(r.H2O_med)} ({mn(r.H2O_lo)} to {mn(r.H2O_hi)})", f"{mn(r.logz)} ± {mn(r.logzerr)}"]; nleft = 0
        for src in ladder_rows.SETS:
            a_, b_ = sim_runs(src); nleft += len(a_) - len(b_)
            for i in a_.index: rows.append([int(i), src] + (cell(b_.loc[i]) if i in b_.index else ["", "", ""]) + cell(a_.loc[i]))
        t5, t6 = truth("WASP-39b_jwst_L5")["H2O"], truth("WASP-39b_jwst_L6")["H2O"]
        out.append(f"**Table S34.** The combined-rung runs of the simulated spectra with 400 and with 100 live points (dynesty, random-slice sampling with {ladder_rows.SLICES} slices): the posterior probability that H₂O exceeds 10⁻⁴ (p), the posterior median of log H₂O with its 16th to 84th percentiles, and ln Z. Spectra 0 to 19 were simulated from the best fit of L5 (log H₂O = {mn(t5)}) and retrieved with L5; spectra 100 to 119 from the best fit of L6 (log H₂O = {mn(t6)}) and retrieved with L6."
                   + (f" [[TODO: {nleft} of the runs with 400 live points had not finished when this was written.]]" if nleft else "") + "\n")
        out.append(table(["Spectrum", "Rung", "p, 400", "log H₂O, 400", "ln Z, 400", "p, 100", "log H₂O, 100", "ln Z, 100"], rows, ["--:", ":--", "--:", ":--", "--:", "--:", ":--", "--:"]) + "\n")
    open(os.path.join(V3, "jhss", "r2_supplement_ladder.md"), "w").write("\n".join(out)); print("wrote jhss/r2_supplement_ladder.md")


if __name__ == "__main__":
    main()
