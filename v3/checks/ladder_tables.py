"""The retrieval ladder (REVISION2_PLAN.md, E2): tables, the outcome of expectations AG9 to AG15, and the supplement section.

Reads results/ladder/ladder.csv (ladder_retrieval.py) and the scored labels of results/jwst_panel/label_sources.csv. The combined rungs L5 and L6 are
taken from their dynesty runs and nestle's runs of them are the comparison of Table S33 (ladder_rows.py); results/ladder/modes_check.jsonl
(checks/modes_check.py --all) and results/ladder/ladder_seed2.csv (the repeats with another seed) are read for the supplement's account of the sampler.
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
Q = 0.95


def mn(x, d=2):
    return "" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.{d}f}".replace("-", "−")


def table(head, rows, align=None):
    align = align or [":--"] * len(head)
    return "\n".join(["| " + " | ".join(head) + " |", "| " + " | ".join(align) + " |"] + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


def category(p_true, q=Q):
    return "confidently recoverable" if p_true > q else ("confidently misclassified" if p_true < 1 - q else "unresolved")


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
        say("AG13", None if min(len(p5), len(p0)) < 20 else ((p5 > 0.5).sum() >= 15 and (p5 > 0.95).sum() < 10 and (p0 < 0.5).sum() >= 15), f"relaxed model: {int((p5 > 0.5).sum())} of {len(p5)} above 0.5, {int((p5 > 0.95).sum())} above 0.95; baseline: {int((p0 < 0.5).sum())} of {len(p0)} below 0.5")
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
            f" The combined rungs L5 and L6 ({int(comb['ndim'].min())} to {int(comb['ndim'].max())} free parameters) used dynesty 3.2.0 (multi-ellipsoid bounds, each new point found by random-slice sampling with {ladder_rows.SLICES} slices) with 100 live points and the same prior,"
            " likelihood and stopping rule, on the measured and on the simulated spectra alike, because a uniform draw within ellipsoids is accepted ever more rarely as the number of parameters grows."
            f" nestle was also run on the combined rungs with 100 live points: it reached the stopping rule in {len(Pr)} of the {len(comb)} on the measured spectra, and Table S33 sets its results beside dynesty's for those"
            + (f" and for {len(Ps)} of the simulated spectra" if Ps else "") + ".")
    lefts = sim[sim.rung.isin(ladder_rows.COMBINED) & ~ladder_rows.is_dynesty(sim)] if len(sim) else sim
    if len(left) or len(lefts): how += f" [[TODO: {len(left)} of the combined rungs on the measured spectra and {len(lefts)} on the simulated spectra had no dynesty run when this was written and are given from nestle's.]]"
    how += (" On a 15-dimensional correlated Gaussian with a known evidence and 100 live points, dynesty at this setting returns the posterior widths to within 1 % and a ln Z that is 0.29 ± 0.14 too high, and nestle a ln Z that is 2.39 ± 0.09 too high"
            " (`checks/sampler_bias_check.py`). Differences of ln Z of a few units are therefore not interpreted, between a single-change rung and a combined one least of all; the differences the text relies on are of tens to hundreds.")
    mc = os.path.join(OUT, "modes_check.jsonl")
    if os.path.exists(mc):
        import json
        M = [json.loads(x) for x in open(mc) if x.strip()]; split = [m for m in M if m["two_groups"] > 0]; far = [m for m in split if m["group_dlnl"] > 20]; near = [m for m in split if m["group_dlnl"] <= 20]
        nm = lambda t: (lambda a: f"{NAME.get(a[0], a[0])}, {'JWST errors' if a[1] == 'jwst' else 'Tier-1 σ'}, {a[2]}" + (f", simulated spectrum {a[3][3:]}" if len(a) > 3 and a[3].startswith("sim") else "") + (", second seed" if a[-1] == "seed2" else ""))(t.split("_"))
        how += (f" Slice sampling keeps the shares of separate solutions less well than a uniform draw does (`checks/dynesty_check.py`), so each of the {len(M)} dynesty runs was checked for separate solutions (`checks/modes_check.py`)."
                f" In {len(M) - len(split)} the live points never divided in two groups of 15 or more." + (f" In {len(far)} ({'; '.join(nm(m['tag']) for m in far)}) they did for a time, and the smaller group lay more than 20 units of ln L below the final posterior, so it has no share in it." if far else "")
                + (" In " + str(len(near)) + " the smaller group reached within a few units of ln L of the final posterior: " + "; ".join(f"{nm(m['tag'])} (median log H₂O {mn(m['group_h2o'])} in the smaller group and {mn(m['main_h2o'])} in the other, {m['group_dlnl']:.1f} units apart)" for m in near) + "." if near else ""))
    s2 = os.path.join(OUT, "ladder_seed2.csv")
    if os.path.exists(s2):
        R2 = ladder_rows.load("ladder_seed2.csv"); bits = []
        for r2 in R2.itertuples():
            r1 = row(r2.planet, r2.precision, r2.rung)
            if r1 is not None: bits.append(f"{NAME[r2.planet]}, {'JWST errors' if r2.precision == 'jwst' else 'Tier-1 σ'}, {r2.rung}: ln Z {mn(r1.logz)} and {mn(r2.logz)}; probability that the abundance exceeds 10⁻⁴ " + ", ".join(f"{GAS[m]} {r1[m + '_p_present']:.2f} and {getattr(r2, m + '_p_present'):.2f}" for m in MOLS))
        if bits: how += " Where two solutions lay that close, the run was repeated with another seed, and the tables give the first run: " + "; ".join(bits) + "."
    if ncont: how += f" {ncont} of the nestle runs reached a limit of time before the stopping rule and were continued from their saved state (dead points, live points and iteration count) with the same loop and the same stopping rule (`nestle_resume.py`; on a likelihood with a known evidence and on one of these retrievals, a continued run agrees with an uninterrupted one within the sampler's own error, `checks/nestle_resume_check.py`)."
    if npool: how += f" {npool} of the dynesty runs evaluated four proposals at once on four processes."
    if nfast: how += f" {nfast} of the runs computed the molecular opacity sum with a replacement that performs TauREx's arithmetic in the same order without its repeated look-ups (`fast_absorption.py`); on 880 test models across the four planets and every rung its spectra equal TauREx's to the last bit (`checks/fast_absorption_check.py`)."
    out.append("This section gives every run of the retrieval ladder of the main text. The baseline (L0) is the reference retrieval as it was run on the real spectra: CH₄, H₂O, CO₂ and NH₃ free over 10⁻⁹ to 10⁻² in a hydrogen-helium atmosphere, an isothermal temperature between 0.7 and 1.05 of the catalogue's equilibrium temperature, a grey cloud top between 5 × 10² and 10⁶ Pa, the radius fixed and a depth offset free. Each rung changes what Table S28 lists. Every run used nested sampling on the measured bins, stopped when the remaining evidence would raise ln Z by less than 0.5, once with the spectrum's JWST errors and once with Ariel's Tier-1 σ in the likelihood." + how + " The numbers are those of `results/ladder/ladder.csv`, written by `ladder_retrieval.py`, and of `results/ladder/ladder_summary.txt`, written by `checks/ladder_tables.py`; where a run was made more than once, the tables use the last attempt with the rung's sampler that reached the stopping rule (`ladder_rows.py`)." + (f" [[TODO: {len(missing)} runs had not finished when this was written.]]" if missing else "") + (f" [[TODO: {ncap} of the runs listed stopped at a cap and had not reached the stopping rule when this was written.]]" if ncap else "") + "\n")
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
                rows.append([f"{NAME[pl]}, {pname}" if k == 0 else "", g, int(r['ndim']), mn(r.logz - base.logz, 1) if base is not None else "", mn(r.chi2_per_bin), f"{r.T_med:.0f}"] +
                            [f"{mn(r[m + '_med'])} ({mn(r[m + '_lo'])} to {mn(r[m + '_hi'])}); {mn(r[m + '_p_present'])}" for m in MOLS])
    out.append("**Table S29.** Every run of the ladder on the real spectra. Δ ln Z is the log-evidence minus the baseline's for the same spectrum and errors; χ² per bin is that of the best-fitting sample over the measured bins; T is the posterior median temperature. For each molecule the cell gives the posterior median of the logarithm of the abundance, its 16th to 84th percentiles and, after the semicolon, the posterior probability that the abundance exceeds 10⁻⁴.\n")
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
            for g, s in part.groupby("rung"):
                p = s.H2O_p_present.to_numpy(); rows.append([g, len(p), int((p > 0.5).sum()), int((p > 0.95).sum()), int((p < 0.05).sum()), mn(float(np.median(s.H2O_med))), f"{mn(float(s.H2O_med.min()))} to {mn(float(s.H2O_med.max()))}", int(((s.H2O_lo <= tr["H2O"]) & (s.H2O_hi >= tr["H2O"])).sum())])
            out.append(f"**Table {num}.** Spectra simulated from the best fit of the combined rung {src} to WASP-39 b at JWST errors (log H₂O = {mn(tr['H2O'])}, T = {tr['T']:.0f} K) with Tier-1 noise, retrieved with {src} and with the baseline: the number of noise draws in which the posterior probability that H₂O exceeds 10⁻⁴ is above 0.5, above 0.95 and below 0.05; the median and the range over draws of the posterior median; and the number of draws in which the simulated value lies between the 16th and 84th percentiles of the posterior."
                       + ("" if src == "L5" else " This set was added after the ladder's results on the real spectra were seen and is not one of the recorded expectations; its noise draws are those of Table S31.") + "\n")
            out.append(table(["Retrieved with", "Draws", "Above 0.5", "Above 0.95", "Below 0.05", "Median log H₂O", "Range of medians", "Truth inside 16th to 84th"], rows, [":--"] + ["--:"] * 7) + "\n")
    P = ladder_rows.pairs()
    if P:
        rows = []; dz = []; dp = []; dm = []
        for a_, b_ in sorted(P, key=lambda x: (x[0].sim >= 0, PLANETS.index(x[0].planet), x[0].precision != "jwst", x[0].rung, x[0].sim)):
            case = f"{NAME[a_.planet]}, {'JWST errors' if a_.precision == 'jwst' else 'Tier-1 σ'}, {a_.rung}" + (f", simulated spectrum {int(a_.sim)}" if a_.sim >= 0 else "")
            for k, (r, who) in enumerate(((a_, "nestle"), (b_, "dynesty"))):
                rows.append([case if k == 0 else "", who, f"{int(r.ncall):,}", f"{mn(r.logz)} ± {mn(r.logzerr)}", mn(r.chi2_per_bin), f"{r.T_med:.0f}"] + [f"{mn(r[m + '_med'])} ({mn(r[m + '_lo'])} to {mn(r[m + '_hi'])}); {mn(r[m + '_p_present'])}" for m in MOLS])
            dz.append(b_.logz - a_.logz); dp.append(max(abs(b_[m + "_p_present"] - a_[m + "_p_present"]) for m in MOLS)); dm.append(sum((a_[m + "_p_present"] > 0.5) != (b_[m + "_p_present"] > 0.5) for m in MOLS))
        out.append(f"**Table S33.** The two samplers on the {len(P)} combined-rung runs that both completed (columns as in Table S29, with the number of likelihood calls and ln Z in place of Δ ln Z). dynesty's ln Z minus nestle's has a median of {mn(float(np.median(dz)))} (range {mn(min(dz))} to {mn(max(dz))});"
                   f" the largest difference in the probability that an abundance exceeds 10⁻⁴ is {max(dp):.2f}, and {sum(dm)} of the {4 * len(P)} probabilities lie on different sides of 0.5.\n")
        out.append(table(["Run", "Sampler", "Likelihood calls", "ln Z", "χ² per bin", "T (K)"] + [GAS[m] for m in MOLS], rows, [":--", ":--", "--:", "--:", "--:", "--:"] + [":--"] * 4) + "\n")
    open(os.path.join(V3, "jhss", "r2_supplement_ladder.md"), "w").write("\n".join(out)); print("wrote jhss/r2_supplement_ladder.md")


if __name__ == "__main__":
    main()
