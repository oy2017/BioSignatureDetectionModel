"""E4 (REVISION2_PLAN.md, Section 2; reviewer comments R5 and R8c): the matched ensemble against its principal baselines.

(a) Grids (rainout = development, local condensation, photochemical; JWST precision and Tier-1 noise), six designs: balanced
    credit per gas (right 1, split or withheld 1/2, wrong 0; mean of the credit on truly present and on truly absent labels)
    and the MEAN OVER THE FOUR GASES of the per-gas balanced credit (the primary metric), beside the pooled balanced credit of
    Table 13; and the paired differences ensemble minus each other design, per gas, for the mean and pooled. Intervals: 95 %
    crossed bootstrap over planets x source models (product of independent multinomial counts, 2,000 replicates) with the
    weights of checks/grid_crossed_bootstrap.py (same seeds and draw order on the held-out grids, so its pooled
    ensemble-minus-routing intervals are reproduced), and the planets-only interval beside it.
(b) Per gas, same designs, grids and precisions: sensitivity (credit on truly present labels), specificity (credit on truly
    absent labels), the false-present rate as Table 13 has it (share of truly absent labels called present outright; with a
    split counted one half the rate is 1 - specificity), and the positive predictive value expected at prevalences of 2, 10,
    30 and 50 %, PPV = pi * sens / (pi * sens + (1 - pi) * (1 - spec)).
(c) Real labels (Table 15): the score of every design on each label set and precision, with B+bal-vote and the all-absent
    baseline (every label called absent) added, split into present and absent labels; and paired bootstraps over planets
    (20,000 resamples, as checks/round3_real.py, one set of resamples per label set shared by every comparison) of ensemble
    minus haze+deck-retrained, minus B+bal-vote and minus all-absent, and haze+deck-retrained minus all-absent.

No model is trained or run; everything is read from stored votes and credits.
Inputs: results/goyal_test/{votes_frozen_<g>.csv.gz,truth_<g>.csv}, results/round3/votes_{C+B-mlp,B+bal-vote}_<g>.csv.gz,
results/jwst_panel/panel_tier1.csv, results/jwst_panel_fourth/fourth_batch.csv, results/independent_test/independent_test.csv,
results/round3/real_{C+B-mlp,B+bal-vote}.csv.
Writes results/round3/r2_baselines.txt and results/round3/r2_baselines.csv (long format; block = grid_score | grid_diff |
grid_rates | real_score | real_diff).
"""
import os

import numpy as np
import pandas as pd

V3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(V3)
MOLS = ["CH4", "H2O", "CO2", "NH3"]; BASE = lambda s: s.replace("-alt", "").replace("-hu", "").replace("-hm", "").replace("-JWST", "").replace("-HST", "")   # one planet, whatever the reduction or telescope
DES = {"published": "re-implemented classifier", "AIRS-only": "AIRS-only input", "haze+deck-retrained": "haze+deck-retrained", "the method": "routing method", "B+bal-vote": "B+bal-vote (vote, broad population)", "C+B-mlp": "matched ensemble"}
DL = list(DES); ENS = "C+B-mlp"; OTH = [d for d in DL if d != ENS]; PREC = ("JWST", "Tier-1"); PREV = (0.02, 0.10, 0.30, 0.50); NB = 2000
GRIDS = [("rainout", "rainout (development)", 4052), ("local", "local condensation", 4050), ("crossfield", "photochemical", 4051)]   # seeds of grid_crossed_bootstrap.py for the two held-out grids
T13 = {("rainout", "JWST"): [(0.583, 0.18, 0.01), (0.644, 0.42, 0.10), (0.660, 0.41, 0.07), (0.643, 0.39, 0.07), (0.765, 0.64, 0.11)], ("rainout", "Tier-1"): [(0.533, 0.08, 0.00), (0.572, 0.22, 0.05), (0.572, 0.19, 0.03), (0.566, 0.18, 0.03), (0.698, 0.51, 0.11)],
       ("local", "JWST"): [(0.559, 0.16, 0.03), (0.572, 0.34, 0.17), (0.585, 0.33, 0.14), (0.574, 0.31, 0.13), (0.711, 0.60, 0.17)], ("local", "Tier-1"): [(0.524, 0.07, 0.01), (0.528, 0.17, 0.08), (0.535, 0.15, 0.06), (0.531, 0.14, 0.05), (0.636, 0.45, 0.17)],
       ("crossfield", "JWST"): [(0.607, 0.24, 0.01), (0.658, 0.42, 0.07), (0.682, 0.44, 0.06), (0.658, 0.40, 0.06), (0.773, 0.63, 0.08)], ("crossfield", "Tier-1"): [(0.544, 0.10, 0.01), (0.566, 0.21, 0.05), (0.578, 0.21, 0.04), (0.567, 0.18, 0.03), (0.700, 0.52, 0.12)]}
T13_DES = ["published", "AIRS-only", "haze+deck-retrained", "the method", "C+B-mlp"]   # Table 13's columns, without the per-reduction design (not a design of this script)
VOTE_TXT = {("local", "JWST"): 0.691, ("local", "Tier-1"): 0.608, ("crossfield", "JWST"): 0.793, ("crossfield", "Tier-1"): 0.682, ("rainout", "JWST"): 0.763, ("rainout", "Tier-1"): 0.676}   # Section 3.7 and results/round3/ablation_vote.txt
CROSSED_TXT = {("local", "JWST"): (0.108, 0.157), ("local", "Tier-1"): (0.088, 0.121), ("crossfield", "JWST"): (0.085, 0.138), ("crossfield", "Tier-1"): (0.117, 0.148)}   # results/round3/grid_crossed_bootstrap.txt, pooled, (c)
QUICK = {"B+bal-vote": {("local", "JWST"): 0.054, ("local", "Tier-1"): 0.052, ("crossfield", "JWST"): 0.031, ("crossfield", "Tier-1"): 0.043}, "haze+deck-retrained": {("local", "JWST"): 0.130, ("local", "Tier-1"): 0.110, ("crossfield", "JWST"): 0.089, ("crossfield", "Tier-1"): 0.109}}   # first pass of 13 December, uncrossed
T15 = {("JWST", "panel"): (64, [43.5, 50.0, 50.5, 52.0, 49.0]), ("JWST", "fourth"): (24, [16.0, 15.5, 16.5, 16.0, 19.0]), ("JWST", "independent"): (17, [15.5, 11.0, 16.0, 13.5, 16.0]), ("JWST", "all"): (105, [75.0, 76.5, 83.0, 81.5, 84.0]),
       ("Tier-1", "panel"): (64, [39.6, 41.4, 41.6, 41.9, 46.6]), ("Tier-1", "fourth"): (24, [16.2, 15.7, 16.4, 15.9, 16.9]), ("Tier-1", "all"): (88, [55.8, 57.1, 58.0, 57.9, 63.4])}
SETN = {"panel": "panel", "fourth": "fourth batch", "independent": "17 further labels", "all": "all"}; REAL_TXT = {("JWST", "panel"): (-1.5, -9.5, 7.5), ("JWST", "fourth"): (2.5, -2.5, 6.5), ("JWST", "independent"): (0.0, -2.5, 2.0), ("JWST", "all"): (1.0, -9.0, 11.5), ("Tier-1", "panel"): (4.9, 1.3, 8.5), ("Tier-1", "fourth"): (0.5, -2.9, 4.0), ("Tier-1", "all"): (5.4, 0.3, 10.5)}   # results/round3/round3_real.txt, ensemble minus haze+deck-retrained
pct = lambda x: tuple(np.percentile(x[np.isfinite(x)], [2.5, 97.5]))

CMP = [(ENS, "haze+deck-retrained"), (ENS, "B+bal-vote"), (ENS, "all-absent"), ("haze+deck-retrained", "all-absent"), ("B+bal-vote", "all-absent"), ("published", "all-absent")]   # real-label paired differences


def load(tag):
    """Label rows of one grid for the six designs: credit c, outright present call, truth y, base planet u and source model file."""
    V = pd.concat([pd.read_csv(f"results/goyal_test/votes_frozen_{tag}.csv.gz")] + [pd.read_csv(f"results/round3/votes_{d}_{tag}.csv.gz").drop(columns="prob") for d in (ENS, "B+bal-vote")]); V = V[V.design.isin(DL)]
    Y = pd.read_csv(f"results/goyal_test/truth_{tag}.csv").melt(id_vars=["planet", "row", "file"], value_vars=[f"v_{m}" for m in MOLS], var_name="molecule", value_name="v"); Y["molecule"] = Y.molecule.str[2:]
    A = V.merge(Y, on=["planet", "row", "molecule"]); assert len(A) == len(V) and (A.groupby(["precision", "design"]).size() == len(Y)).all()
    A["y"] = A.v > -4; A["c"] = np.where(A.y, A.present, A.absent) + 0.5 * (1 - A.present - A.absent); A["u"] = A.planet.map(BASE); return A


def counts(r, n):
    ix = r.integers(0, n, (NB, n)); out = np.zeros((NB, n), np.float32); np.add.at(out, (np.repeat(np.arange(NB), n), ix.ravel()), 1); return out


class Boot:
    """Bootstrap weights of one grid, drawn in the order of grid_crossed_bootstrap.Boot: planets only (a), source models only (b,
    drawn and unused), then the crossed pair (c)."""
    def __init__(self, A, seed):
        self.us = sorted(A.u.unique()); self.fs = sorted(A.file.unique()); r = np.random.default_rng(seed)
        self.Wu_a = counts(r, len(self.us)); _ = counts(r, len(self.fs)); self.Wu_c = counts(r, len(self.us)); self.Wf_c = counts(r, len(self.fs))
        self.ui = {u: i for i, u in enumerate(self.us)}; self.fi = {f: i for i, f in enumerate(self.fs)}

    def sums(self, q):
        """Point, crossed and planets-only sums: arrays (replicates, design, gas, stat) with stat = credit on present labels, number
        of present labels, credit on absent labels, number of absent labels, absent labels called present outright."""
        cells, ci = np.unique(q.u.map(self.ui).to_numpy() * len(self.fs) + q.file.map(self.fi).to_numpy(), return_inverse=True); ui, fi = cells // len(self.fs), cells % len(self.fs)   # one cell per (planet, source model)
        d = q.design.map({k: i for i, k in enumerate(DL)}).to_numpy(); g = q.molecule.map({m: i for i, m in enumerate(MOLS)}).to_numpy(); y = q.y.to_numpy(); c = q.c.to_numpy(float); pr = q.present.to_numpy(float)
        S = np.zeros((len(cells), len(DL), 4, 5)); flat = lambda k: (ci, d, g, np.full(len(q), k))
        for k, w in ((0, c * y), (1, y.astype(float)), (2, c * ~y), (3, (~y).astype(float)), (4, pr * ~y)): np.add.at(S, flat(k), w)
        S2 = S.reshape(len(cells), -1); sh = (-1, len(DL), 4, 5)
        with np.errstate(all="ignore"):   # macOS Accelerate raises spurious overflow warnings on float matmul (see grid_crossed_bootstrap.py)
            return S2.sum(0).reshape(sh), ((self.Wu_c[:, ui] * self.Wf_c[:, fi]).astype(float) @ S2).reshape(sh), (self.Wu_a[:, ui].astype(float) @ S2).reshape(sh)


def metrics(t):
    """From sums (R, design, gas, 5): per-gas sensitivity, specificity, outright false-present rate and balanced credit
    (R, design, gas); the mean over gases of the balanced credit and the pooled balanced credit, present credit and false-present (R, design)."""
    with np.errstate(invalid="ignore", divide="ignore"):
        sens = t[..., 0] / t[..., 1]; spec = t[..., 2] / t[..., 3]; fp = t[..., 4] / t[..., 3]; bal = 0.5 * (sens + spec); p = t.sum(2); pc = p[..., 0] / p[..., 1]; pf = p[..., 4] / p[..., 3]
        return dict(sens=sens, spec=spec, fp=fp, bal=bal, mean=bal.mean(-1), pooled=0.5 * (pc + p[..., 2] / p[..., 3]), pooled_pc=pc, pooled_fp=pf)


def ppv(sens, spec, pi):
    with np.errstate(invalid="ignore", divide="ignore"): return pi * sens / (pi * sens + (1 - pi) * (1 - spec))


def grids(rows, L, chk):
    head = []; nrep = [0, 0]; quick = []; cross = []
    for tag, gname, seed in GRIDS:
        A = load(tag); B = Boot(A, seed)
        for prec in PREC:
            q = A[A.precision == prec]; t0, tc, ta = B.sums(q); M0, Mc, Ma = metrics(t0), metrics(tc), metrics(ta); nan = int((~np.isfinite(Mc["mean"])).any(1).sum()); e = DL.index(ENS)
            L.append(f"== {gname}, {prec}: {int(t0[0, 0, :, 1].sum() + t0[0, 0, :, 3].sum())} labels, {len(B.us)} planets, {len(B.fs)} source models; present labels per gas " + ", ".join(f"{m} {int(t0[0, 0, i, 1])} of {int(t0[0, 0, i, 1] + t0[0, 0, i, 3])}" for i, m in enumerate(MOLS)) + (f"; {nan} crossed replicates dropped (a gas without a present or an absent label)" if nan else ""))
            L.append(f"  (a) balanced credit (95 % crossed interval)" + " " * 4 + f"{'mean of four gases':<26}" + "".join(f"{m:<26}" for m in MOLS) + "pooled (Table 13)")
            for i, d in enumerate(DL):
                cell = lambda k, j=None: (lambda p, c, a: (p, *pct(c), *pct(a)))(*[(M[k][:, i] if j is None else M[k][:, i, j]) for M in (M0, Mc, Ma)]); f = lambda v: f"{v[0][0]:.3f} ({v[1]:.3f}, {v[2]:.3f})"
                vals = [cell("mean")] + [cell("bal", j) for j in range(4)] + [cell("pooled")]; L.append(f"      {DES[d]:<42}" + "".join(f"{f(v):<26}" for v in vals))
                for nm, v in zip(["mean of four gases"] + MOLS + ["pooled"], vals): rows.append(dict(block="grid_score", set=tag, precision=prec, design=d, versus="", gas=nm, metric="balanced credit", value=v[0][0], lo=v[1], hi=v[2], lo_planets=v[3], hi_planets=v[4]))
                if d in T13_DES:
                    ref = T13[(tag, prec)][T13_DES.index(d)]; ok = abs(M0["pooled"][0, i] - ref[0]) < 0.00051 and abs(M0["pooled_pc"][0, i] - ref[1]) < 0.00501 and abs(M0["pooled_fp"][0, i] - ref[2]) < 0.00501; nrep[0] += ok; nrep[1] += 1
                    if not ok: chk.append(f"  NOT REPRODUCED Table 13, {gname}, {prec}, {DES[d]}: computed {M0['pooled'][0, i]:.3f} ({M0['pooled_pc'][0, i]:.4f}, {M0['pooled_fp'][0, i]:.4f}), stated {ref[0]:.3f} ({ref[1]:.2f}, {ref[2]:.2f}); the balanced credit {'agrees' if abs(M0['pooled'][0, i] - ref[0]) < 0.00051 else 'DISAGREES'}, a parenthesised value differs in its second decimal")
                if d == "B+bal-vote": ok = abs(M0["pooled"][0, i] - VOTE_TXT[(tag, prec)]) < 0.00051; head.append(f"{gname} {prec} {M0['pooled'][0, i]:.3f} against {VOTE_TXT[(tag, prec)]:.3f}{'' if ok else ' NOT REPRODUCED'}")
            L.append("      differences, ensemble minus (* crossed interval excludes zero):")
            for i, d in enumerate(DL):
                if d == ENS: continue
                dif = lambda k, j=None: (lambda p, c, a: (p, *pct(c), *pct(a)))(*[((M[k][:, e] - M[k][:, i]) if j is None else (M[k][:, e, j] - M[k][:, i, j])) for M in (M0, Mc, Ma)]); f = lambda v: f"{v[0][0]:+.3f} ({v[1]:+.3f}, {v[2]:+.3f})" + ("*" if v[1] > 0 or v[2] < 0 else " ")
                vals = [dif("mean")] + [dif("bal", j) for j in range(4)] + [dif("pooled")]; L.append(f"      {DES[d]:<42}" + "".join(f"{f(v):<26}" for v in vals))
                for nm, v in zip(["mean of four gases"] + MOLS + ["pooled"], vals): rows.append(dict(block="grid_diff", set=tag, precision=prec, design=ENS, versus=d, gas=nm, metric="balanced credit, difference", value=v[0][0], lo=v[1], hi=v[2], lo_planets=v[3], hi_planets=v[4]))
                if d in QUICK and (tag, prec) in QUICK[d]: quick.append((d, gname, prec, vals[0][0][0], QUICK[d][(tag, prec)]))
                if d == "the method" and (tag, prec) in CROSSED_TXT: cross.append((gname, prec, vals[-1][1], vals[-1][2], *CROSSED_TXT[(tag, prec)]))
            L.append(f"  (b) per gas: sensitivity / specificity / false-present rate (outright calls, Table 13's definition); PPV at prevalence 2, 10, 30, 50 %")
            for i, d in enumerate(DL):
                s = f"      {DES[d]:<42}"
                for j, m in enumerate(MOLS):
                    se, sp, fp = M0["sens"][0, i, j], M0["spec"][0, i, j], M0["fp"][0, i, j]; pv = [ppv(se, sp, x) for x in PREV]; s += f"{m} {se:.3f} / {sp:.3f} / {fp:.3f}; PPV " + " ".join("  nan" if not np.isfinite(v) else f"{v:.3f}" for v in pv) + "   "
                    for k, v, vc, va in [("sensitivity", se, Mc["sens"][:, i, j], Ma["sens"][:, i, j]), ("specificity", sp, Mc["spec"][:, i, j], Ma["spec"][:, i, j]), ("false-present rate, outright", fp, Mc["fp"][:, i, j], Ma["fp"][:, i, j]), ("false-present rate, split one half", 1 - sp, 1 - Mc["spec"][:, i, j], 1 - Ma["spec"][:, i, j])] + [(f"PPV at prevalence {x:.2f}", ppv(se, sp, x), ppv(Mc["sens"][:, i, j], Mc["spec"][:, i, j], x), ppv(Ma["sens"][:, i, j], Ma["spec"][:, i, j], x)) for x in PREV]:
                        ok = np.isfinite(vc).sum() > 0; rows.append(dict(block="grid_rates", set=tag, precision=prec, design=d, versus="", gas=m, metric=k, value=v, lo=pct(vc)[0] if ok else np.nan, hi=pct(vc)[1] if ok else np.nan, lo_planets=pct(va)[0] if ok else np.nan, hi_planets=pct(va)[1] if ok else np.nan))
                L.append(s)
            L.append("")
    chk.append(f"  Table 13 (balanced credit, present credit, false-present rate; re-implemented classifier, AIRS-only, haze+deck-retrained, routing method, matched ensemble; three grids, two precisions): {nrep[0]} of {nrep[1]} cells reproduced. The per-reduction column is not recomputed (not a design of this script; votes on disk for rainout only).")
    chk.append("  B+bal-vote, pooled balanced credit against Section 3.7 and results/round3/ablation_vote.txt: " + "; ".join(head))
    chk.append("  Pooled ensemble-minus-routing crossed interval against results/round3/grid_crossed_bootstrap.txt (same seeds): " + "; ".join(f"{g} {p} ({lo:+.3f}, {hi:+.3f}) against ({a:+.3f}, {b:+.3f}){'' if abs(lo - a) < 0.00051 and abs(hi - b) < 0.00051 else ' NOT REPRODUCED'}" for g, p, lo, hi, a, b in cross))
    for d in QUICK: chk.append(f"  First-pass (uncrossed) point estimates of 13 December, mean of four gases, ensemble minus {DES[d]}: " + "; ".join(f"{g} {p} {v:+.3f} against {r:+.3f}{'' if abs(v - r) < 0.00051 else ' DIFFERS'}" for dd, g, p, v, r in quick if dd == d))


def real(rows, L, chk):
    C = ["batch", "planet", "precision", "molecule", "design", "label", "credit"]; P = pd.read_csv("results/jwst_panel/panel_tier1.csv").assign(batch="panel"); F = pd.read_csv("results/jwst_panel_fourth/fourth_batch.csv").assign(batch="fourth"); I = pd.read_csv("results/independent_test/independent_test.csv").assign(batch="independent", precision="JWST")
    A = pd.concat([x[x.label.notna() & x.design.isin(DL)][C] for x in (P, F, I)] + [pd.read_csv(f"results/round3/real_{d}.csv")[C] for d in (ENS, "B+bal-vote")]); Z = A[A.design == ENS].assign(design="all-absent"); Z["credit"] = (Z.label == "absent").astype(float); A = pd.concat([A, Z]); A["u"] = A.planet.map(BASE)
    RD = DL + ["all-absent"]; RN = dict(DES, **{"all-absent": "ALL-ABSENT baseline"}); nrep = [0, 0]; info = []
    for si, ((prec, b), (n15, ref)) in enumerate(T15.items()):
        q = A[(A.precision == prec) & ((A.batch == b) | (b == "all"))]; W = q.pivot_table(index=["u", "batch", "planet", "molecule"], columns="design", values="credit"); assert W.notna().all().all() and len(W) == n15, (prec, b, len(W)); lab = q[q.design == ENS].set_index(["u", "batch", "planet", "molecule"]).label.reindex(W.index); assert lab.notna().all() and (q.groupby(["u", "batch", "planet", "molecule"]).label.nunique() == 1).all() and (q.groupby(["u", "batch", "planet", "molecule"]).size() == len(RD)).all()
        pres = (lab == "present").to_numpy(); us = sorted(W.index.get_level_values("u").unique()); ui = W.index.get_level_values("u").map({u: i for i, u in enumerate(us)}).to_numpy(); ix = np.random.default_rng(4100 + si).integers(0, len(us), (20000, len(us)))
        L.append(f"== {SETN[b]}, {prec}: {len(W)} labels ({int(pres.sum())} present, {int((~pres).sum())} absent), {len(us)} planets, {W.index.droplevel('molecule').nunique()} spectra")
        L.append(f"      {'design':<42}{'score':>7}{'present':>9}{'absent':>8}{'balanced':>10}{'Table 15':>10}")
        for d in RD:
            c = W[d].to_numpy(); s, sp, sa = c.sum(), c[pres].sum(), c[~pres].sum(); bal = 0.5 * (sp / pres.sum() + sa / (~pres).sum()); r15 = ref[T13_DES.index(d)] if d in T13_DES else None; ok = r15 is None or abs(round(s + 1e-9, 1) - r15) < 0.051
            if r15 is not None: nrep[0] += ok; nrep[1] += 1
            if not ok: chk.append(f"  NOT REPRODUCED Table 15, {SETN[b]}, {prec}, {RN[d]}: computed {s:.2f}, stated {r15}")
            L.append(f"      {RN[d]:<42}{s:>7.1f}{sp:>9.1f}{sa:>8.1f}{bal:>10.3f}{'' if r15 is None else format(r15, '>10.1f')}{'' if ok else '  NOT REPRODUCED'}")
            for nm, v in (("all", s), ("present", sp), ("absent", sa)): rows.append(dict(block="real_score", set=b, precision=prec, design=d, versus="", gas=nm, metric="credit", value=v, n=dict(all=len(W), present=int(pres.sum()), absent=int((~pres).sum()))[nm]))
            rows.append(dict(block="real_score", set=b, precision=prec, design=d, versus="", gas="all", metric="balanced credit", value=bal, n=len(W)))
        L.append("      paired differences in credit, 95 % bootstrap over planets (* excludes zero):        all labels              present labels          absent labels")
        for d1, d2 in CMP:
            x = (W[d1] - W[d2]).to_numpy(); out = []
            for nm, s in (("all", np.ones(len(x), bool)), ("present", pres), ("absent", ~pres)):
                xu = np.bincount(ui[s], weights=x[s], minlength=len(us)); bb = xu[ix].sum(1); lo, hi = np.percentile(bb, [2.5, 97.5]); out.append(f"{xu.sum():+5.1f} ({lo:+.1f}, {hi:+.1f})" + ("*" if lo > 0 or hi < 0 else " "))
                rows.append(dict(block="real_diff", set=b, precision=prec, design=d1, versus=d2, gas=nm, metric="credit, difference", value=xu.sum(), lo=lo, hi=hi, n=int(s.sum())))
                if (d1, d2, nm) == (ENS, "haze+deck-retrained", "all"): r = REAL_TXT[(prec, b)]; info.append(f"{SETN[b]} {prec} {xu.sum():+.1f} ({lo:+.1f}, {hi:+.1f}) against {r[0]:+.1f} ({r[1]:+.1f}, {r[2]:+.1f}){'' if abs(round(xu.sum() + 1e-9, 1) - r[0]) < 0.051 else ' POINT DIFFERS'}")
            L.append(f"      {RN[d1] + ' minus ' + RN[d2]:<84}" + "".join(f"{o:<24}" for o in out))
        L.append("")
    chk.append(f"  Table 15 (re-implemented classifier, AIRS-only, haze+deck-retrained, routing method, matched ensemble; seven rows): {nrep[0]} of {nrep[1]} cells reproduced to the printed decimal.")
    chk.append("  Ensemble minus haze+deck-retrained on the real labels against results/round3/round3_real.txt (point values must agree; intervals are a fresh set of 20,000 resamples): " + "; ".join(info))


def main():
    rows, La, Lc, chk = [], [], [], []; grids(rows, La, chk); real(rows, Lc, chk)
    H = ["E4: the matched ensemble against its baselines (haze+deck-retrained; B+bal-vote, the four-learner vote on the broad population; all-absent), on the model grids and on the real labels.", "",
         "== Reproduction (first block: what of Tables 13 and 15 was recomputed here, and whether it agrees)"] + chk + [f"  cells or checks not reproduced: {sum('NOT REPRODUCED' in c or 'DIFFERS' in c for c in chk)}", ""]
    G = ["== Grids. Intervals are 95 % crossed bootstrap (planets x source models, 2,000 replicates); * marks a difference whose crossed interval excludes zero; planets-only intervals are in the csv.", ""]
    T = pd.DataFrame(rows)
    # headline: ensemble minus the two principal baselines on the primary metric
    S = ["== Headline: ensemble minus baseline, mean over the four gases of the per-gas balanced credit (95 % crossed interval)"]; g = T[(T.block == "grid_diff") & (T.gas == "mean of four gases")]
    for d in ("haze+deck-retrained", "B+bal-vote"):
        for tag, gname, _ in GRIDS:
            S.append(f"  minus {DES[d]:<38}{gname:<24}" + "   ".join(f"{p} {r.value:+.3f} ({r.lo:+.3f}, {r.hi:+.3f})" for p in PREC for r in [g[(g.set == tag) & (g.precision == p) & (g.versus == d)].iloc[0]]))
    x = g[g.set != "rainout"]; S.append("  held-out grids (four cases), crossed interval above zero: " + "; ".join(f"against {DES[d]} in {int((x[x.versus == d].lo > 0).sum())} of 4, range {x[x.versus == d].value.min():+.3f} to {x[x.versus == d].value.max():+.3f}" for d in OTH))
    gg = T[(T.block == "grid_diff") & T.gas.isin(MOLS) & (T.set != "rainout")]
    for d in ("haze+deck-retrained", "B+bal-vote"):
        z = gg[gg.versus == d]; neg = z[z.hi < 0]; inc = z[(z.lo <= 0) & (z.hi >= 0)]
        S.append(f"  per gas on the held-out grids against {DES[d]}: ensemble ahead with the interval above zero in {int((z.lo > 0).sum())} of {len(z)} gas-grid-precision cells; interval includes zero in {len(inc)}" + (" (" + ", ".join(f"{r.set} {r.precision} {r.gas} {r.value:+.3f}" for r in inc.itertuples()) + ")" if len(inc) else "") + f"; behind with the interval below zero in {len(neg)}" + (" (" + ", ".join(f"{r.set} {r.precision} {r.gas} {r.value:+.3f}" for r in neg.itertuples()) + ")" if len(neg) else ""))
    R = T[T.block == "real_diff"]; S.append("== Headline, real labels: paired difference in credit over all labels (95 % bootstrap over planets)")
    for d1, d2 in CMP:
        z = R[(R.design == d1) & (R.versus == d2) & (R.gas == "all")]; S.append(f"  {dict(DES, **{'all-absent': 'all-absent'})[d1]} minus {dict(DES, **{'all-absent': 'all-absent'})[d2]}: " + "; ".join(f"{SETN[r.set]} {r.precision} (n={int(r.n)}) {r.value:+.1f} ({r.lo:+.1f}, {r.hi:+.1f}){'*' if r.lo > 0 or r.hi < 0 else ''}" for r in z.itertuples()))
    t = "\n".join(H + S + [""] + G + La + ["== Real labels (Table 15 with B+bal-vote and the all-absent baseline). Score: right 1, split or withheld 1/2, wrong 0; balanced = mean of the present and absent shares (0.5 for any fixed answer).", ""] + Lc)
    open("results/round3/r2_baselines.txt", "w").write(t + "\n"); T.to_csv("results/round3/r2_baselines.csv", index=False, float_format="%.6g"); print("\n".join(H + S)); print(f"\nwrote results/round3/r2_baselines.txt and results/round3/r2_baselines.csv ({len(T)} rows)")


if __name__ == "__main__":
    main()
