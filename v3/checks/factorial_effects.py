"""Main effects and interactions of the 2^4 factorial (REVISION2_PLAN.md, E1; REVISION_EXPECTATIONS.md, AG1 to AG8).

Reads results/factorial/equal[_seed<k>]/votes_<grid>.csv.gz and real.csv (factorial.py), the truth tables of results/goyal_test, and, as reference
rows, the frozen designs (results/goyal_test/votes_frozen_<grid>), the frozen matched ensemble and the vote on the broad population
(results/round3/votes_{C+B-mlp,B+bal-vote}_<grid>) and the full-size P+ cells (results/factorial/full) where present.

Credit as everywhere: 1 right, 0.5 split, 0 wrong. Balanced credit of a gas = mean of the credit on its truly present and truly absent labels.
Primary metric: the mean over the four gases of the per-gas balanced credit. Credits are averaged over the training seeds before scoring.
Effects are the usual contrasts of a 2^4 design: effect = (1/8) * sum over the 16 cells of sign * score, where sign is the product of the
levels (-1, +1) of the factors in the effect; a main effect is thus the mean score at + minus the mean score at -.
Intervals: 95 %, 2,000 replicates of the bootstrap crossed over planets and source models (as checks/grid_crossed_bootstrap.py, (c)).
Seed spread: the range of the effect over the single training seeds.

Writes results/factorial/factorial_effects.{txt,csv}.
"""
import itertools
import os

import numpy as np
import pandas as pd

V3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(V3)
np.seterr(all="ignore")     # macOS Accelerate raises spurious overflow warnings in matmul (as noted in checks/grid_crossed_bootstrap.py)
MOLS = ["CH4", "H2O", "CO2", "NH3"]; BASE = lambda s: s.replace("-alt", "").replace("-hu", "").replace("-hm", "").replace("-JWST", "").replace("-HST", ""); NB = 2000; FACT = "PITA"
CELLS = [f"P{p}I{i}T{t}A{a}" for p in "-+" for i in "-+" for t in "-+" for a in "-+"]
SIGN = np.array([[1 if c[2 * k + 1] == "+" else -1 for k in range(4)] for c in CELLS])                      # 16 x 4
EFFECTS = [e for n in (1, 2, 3, 4) for e in itertools.combinations(range(4), n)]; ENAME = ["x".join(FACT[k] for k in e) for e in EFFECTS]
CON = np.array([np.prod(SIGN[:, list(e)], axis=1) for e in EFFECTS]) / 8.0                                 # 15 x 16
GRIDS = [("local", "local condensation"), ("crossfield", "photochemical"), ("rainout", "rainout (development)")]
REF = {"published": "re-implemented classifier", "haze+deck-retrained": "haze+deck-retrained", "the method": "routing method", "B+bal-vote": "vote, broad population (frozen)", "C+B-mlp": "matched ensemble (frozen)"}
FULL = {c + "@full": c + ", full-size P+" for c in CELLS if c[1] == "+"}
OUT = "results/factorial"


def seeds():
    return sorted(d for d in os.listdir(OUT) if (d == "equal" or (d.startswith("equal_seed") and d[10:].isdigit())) and os.path.exists(f"{OUT}/{d}/real.csv"))


def load(tag, dirs):
    """Per label row (precision, planet, row, molecule): the credit and the present call of every design; cells are seed means, and per seed."""
    Y = pd.read_csv(f"results/goyal_test/truth_{tag}.csv"); Yl = Y.melt(id_vars=["planet", "row", "file"], value_vars=[f"v_{m}" for m in MOLS], var_name="molecule", value_name="v"); Yl["molecule"] = Yl.molecule.str[2:]
    parts = [(d, pd.read_csv(f"{OUT}/{d}/votes_{tag}.csv.gz", usecols=["planet", "precision", "molecule", "design", "row", "present", "absent"])) for d in dirs]
    ref = [pd.read_csv(f"results/goyal_test/votes_frozen_{tag}.csv.gz").query("design in @REF")] + [pd.read_csv(f"results/round3/votes_{d}_{tag}.csv.gz").drop(columns="prob") for d in ("C+B-mlp", "B+bal-vote")]
    if os.path.exists(f"{OUT}/full/votes_{tag}.csv.gz"):
        q = pd.read_csv(f"{OUT}/full/votes_{tag}.csv.gz", usecols=["planet", "precision", "molecule", "design", "row", "present", "absent"]); q["design"] = q.design + "@full"; ref.append(q)
    key = ["precision", "planet", "row", "molecule"]; frames = {}
    for name, V in [("ref", pd.concat(ref))] + parts:
        A = V.merge(Yl, on=["planet", "row", "molecule"]); A["y"] = A.v > -4; A["c"] = np.where(A.y, A.present, A.absent) + 0.5 * (1 - A.present - A.absent)
        frames[name] = (A.pivot_table(index=key, columns="design", values="c"), A.pivot_table(index=key, columns="design", values="present"))
    C = sum(frames[d][0][CELLS] for d in dirs) / len(dirs); Pr = sum(frames[d][1][CELLS] for d in dirs) / len(dirs)
    C = C.join(frames["ref"][0], how="left"); Pr = Pr.join(frames["ref"][1], how="left", rsuffix="_r")
    meta = Yl.assign(y=Yl.v > -4, u=Yl.planet.map(BASE)).set_index(["planet", "row", "molecule"])[["y", "u", "file"]]
    ix = C.index.to_frame(index=False); M = meta.loc[list(zip(ix.planet, ix.row, ix.molecule))].reset_index(drop=True); ix = pd.concat([ix, M], axis=1)
    return ix, C.reset_index(drop=True), Pr.reset_index(drop=True), {d: frames[d][0][CELLS].reindex(C.index).reset_index(drop=True) for d in dirs}


class Boot:
    def __init__(self, ix, seed):
        self.us = sorted(ix.u.unique()); self.fs = sorted(ix.file.unique()); r = np.random.default_rng(seed)
        self.Wu = self._counts(r, len(self.us)); self.Wf = self._counts(r, len(self.fs)); self.ui = {u: i for i, u in enumerate(self.us)}; self.fi = {f: i for i, f in enumerate(self.fs)}

    @staticmethod
    def _counts(r, n):
        j = r.integers(0, n, (NB, n)); out = np.zeros((NB, n), np.float32); np.add.at(out, (np.repeat(np.arange(NB), n), j.ravel()), 1); return out

    def scores(self, ix, C):
        """Balanced credit per gas and design: point (4 x D) and replicates (NB x 4 x D). C: label rows x D."""
        cell = pd.MultiIndex.from_arrays([ix.u, ix.file]); code, uniq = pd.factorize(cell); K = len(uniq); u = np.array([self.ui[a] for a, _ in uniq]); f = np.array([self.fi[b] for _, b in uniq])
        W = (self.Wu[:, u] * self.Wf[:, f]).astype(np.float64); X = np.nan_to_num(C.to_numpy(float)); D = X.shape[1]; pt = np.zeros((4, D)); bs = np.zeros((NB, 4, D))
        for k, m in enumerate(MOLS):
            for y in (True, False):
                s = ((ix.molecule == m) & (ix.y == y)).to_numpy(); S = np.zeros((K, D)); np.add.at(S, code[s], X[s]); n = np.bincount(code[s], minlength=K).astype(float)
                with np.errstate(all="ignore"):
                    pt[k] += 0.5 * S.sum(0) / n.sum(); bs[:, k, :] += 0.5 * (W @ S) / (W @ n)[:, None]
        return pt, bs


def ci(x):
    x = x[np.isfinite(x)]; return np.percentile(x, 2.5), np.percentile(x, 97.5)


def main():
    dirs = seeds(); L = [f"2^4 factorial: seeds {dirs}; primary metric = mean over gases of per-gas balanced credit; 95 % crossed bootstrap (planets x source models); [seed range] over single seeds", ""]; rows = []; summ = {}
    for tag, gname in GRIDS:
        ix, C, Pr, per_seed = load(tag, dirs); cols = list(C.columns); B = Boot(ix, 405)
        for prec in ("JWST", "Tier-1"):
            s = (ix.precision == prec).to_numpy(); q = ix[s].reset_index(drop=True); pt, bs = B.scores(q, C[s].reset_index(drop=True)); mac, macb = pt.mean(0), bs.mean(1); j = [cols.index(c) for c in CELLS]
            fp = {c: float(Pr[s][~q.y.to_numpy()][c].mean()) for c in cols}; rec = {c: float(Pr[s][q.y.to_numpy()][c].mean()) for c in cols}
            seedpt = {d: B.scores(q, per_seed[d][s].reset_index(drop=True))[0] for d in dirs} if len(dirs) > 1 else {}
            L.append(f"== {gname}, {prec}: {len(q)} labels, {q.u.nunique()} planets, {q.file.nunique()} source models")
            L.append(f"  {'design':<34}{'mean':>7}  {'95 % interval':<16}" + "".join(f"{m:>7}" for m in MOLS) + f"{'present':>9}{'false-pr':>9}")
            for c in CELLS + [r for r in list(REF) + list(FULL) if r in cols]:
                k = cols.index(c); lo, hi = ci(macb[:, k]); lab = c if c in CELLS else (REF.get(c) or FULL[c])
                L.append(f"  {lab:<34}{mac[k]:>7.3f}  ({lo:.3f} to {hi:.3f})" + "".join(f"{pt[g, k]:>7.3f}" for g in range(4)) + f"{rec[c]:>9.3f}{fp[c]:>9.3f}")
                rows.append(dict(kind="cell", grid=tag, precision=prec, name=c, mean=mac[k], lo=lo, hi=hi, present=rec[c], false_present=fp[c], **{m: pt[g, k] for g, m in enumerate(MOLS)}))
            L.append("  effects on the mean over gases, then per gas (point; 95 % interval; [seed range])")
            E = CON @ mac[j]; Eb = macb[:, j] @ CON.T; Eg = pt[:, j] @ CON.T; Egb = bs[:, :, j] @ CON.T; Es = {d: CON @ seedpt[d].mean(0) for d in seedpt}
            for e, name in enumerate(ENAME):
                lo, hi = ci(Eb[:, e]); sr = f"  [{min(v[e] for v in Es.values()):+.3f}, {max(v[e] for v in Es.values()):+.3f}]" if Es else ""
                L.append(f"    {name:<8}{E[e]:+.3f}  ({lo:+.3f} to {hi:+.3f}){sr}   " + "  ".join(f"{m} {Eg[g, e]:+.3f} ({ci(Egb[:, g, e])[0]:+.3f} to {ci(Egb[:, g, e])[1]:+.3f})" for g, m in enumerate(MOLS)))
                rows.append(dict(kind="effect", grid=tag, precision=prec, name=name, mean=E[e], lo=lo, hi=hi, **{m: Eg[g, e] for g, m in enumerate(MOLS)}, **{m + "_lo": ci(Egb[:, g, e])[0] for g, m in enumerate(MOLS)}, **{m + "_hi": ci(Egb[:, g, e])[1] for g, m in enumerate(MOLS)}))
            ap = CELLS.index("P+I+T+A+"); pairs = [("P+I+T+A+", "P+I+T+A-"), ("P+I+T+A+", "P-I-T-A-")] + [("P+I+T+A+", r) for r in ("haze+deck-retrained", "published", "C+B-mlp") if r in cols] + [("C+B-mlp", r) for r in ("P+I+T+A-@full", "P+I+T-A-@full", "haze+deck-retrained", "B+bal-vote") if r in cols and "C+B-mlp" in cols]
            L.append("  paired differences in the mean over gases")
            for a_, b_ in pairs:
                ka, kb = cols.index(a_), cols.index(b_); lo, hi = ci(macb[:, ka] - macb[:, kb]); L.append(f"    {a_} minus {b_}: {mac[ka] - mac[kb]:+.3f} ({lo:+.3f} to {hi:+.3f})"); rows.append(dict(kind="difference", grid=tag, precision=prec, name=f"{a_} minus {b_}", mean=mac[ka] - mac[kb], lo=lo, hi=hi))
            L.append(""); summ[(tag, prec)] = dict(E=E, Eb=Eb, Eg=Eg, mac=mac[j], pt=pt[:, j], fp=np.array([fp[c] for c in CELLS]))
    held = [(g, p) for g in ("local", "crossfield") for p in ("JWST", "Tier-1")]; main4 = {k: [summ[h]["E"][k] for h in held] for k in range(4)}; holds = lambda e, h: ci(summ[h]["Eb"][:, e])[0] > 0 or ci(summ[h]["Eb"][:, e])[1] < 0
    L.append("Summary over the four held-out cases (local condensation and photochemical, JWST precision and Tier-1 noise)")
    for k in range(4): L.append(f"  main effect {FACT[k]}: " + ", ".join(f"{v:+.3f}" for v in main4[k]) + f"   mean {np.mean(main4[k]):+.3f}; interval excludes zero in {sum(holds(k, h) for h in held)} of 4")
    pi = ENAME.index("PxI"); L.append(f"  interaction PxI: " + ", ".join(f"{summ[h]['E'][pi]:+.3f}" for h in held) + f"; interval excludes zero in {sum(holds(pi, h) for h in held)} of 4")
    hi3 = max(abs(summ[h]["E"][e]) for h in held for e, n in enumerate(ENAME) if n.count("x") >= 2); L.append(f"  largest three- or four-factor interaction in absolute value: {hi3:.3f}")
    L.append("  largest main effect per gas, per case: " + "; ".join(f"{m}: " + ",".join(FACT[int(np.argmax(np.abs(summ[h]['Eg'][g, :4])))] for h in held) for g, m in enumerate(MOLS)))
    L.append("  T raises the false-present rate in " + ", ".join(f"{sum(summ[h]['fp'][CELLS.index(c[:4] + 'T+' + c[6:])] > summ[h]['fp'][CELLS.index(c)] for c in CELLS if 'T-' in c)} of 8" for h in held) + " trained configurations (per case)")
    L.append(f"  NH3, best cell on the photochemical grid: JWST {summ[('crossfield', 'JWST')]['pt'][3].max():.3f}, Tier-1 {summ[('crossfield', 'Tier-1')]['pt'][3].max():.3f}")
    avg = np.mean([summ[h]["mac"] for h in held], axis=0); o = np.argsort(-avg); ap = CELLS.index("P+I+T+A+"); L.append("  cells by the mean over the four cases: " + ", ".join(f"{CELLS[k]} {avg[k]:.3f}" for k in o))
    L.append(f"  all-plus cell {avg[ap]:.3f}; best other cell {CELLS[o[0] if o[0] != ap else o[1]]} {avg[o[0] if o[0] != ap else o[1]]:.3f}; P+I+T+A- is {avg[ap] - avg[CELLS.index('P+I+T+A-')]:+.3f} below it"); L.append("")
    R = pd.concat([pd.read_csv(f"{OUT}/{d}/real.csv").assign(seed=d) for d in dirs]); R = R.groupby(["batch", "planet", "precision", "molecule", "design", "label"], as_index=False).credit.mean()
    L.append("Real labels (description): credit summed over labels, seed mean; all-absent = the number of absent labels")
    for prec in ("JWST", "Tier-1"):
        q = R[R.precision == prec]; n = q[q.design == CELLS[0]]; L.append(f"  {prec}: {len(n)} labels, all-absent {int((n.label == 'absent').sum())}: " + ", ".join(f"{c} {q[q.design == c].credit.sum():.1f}" for c in CELLS))
        for c in CELLS: rows.append(dict(kind="real", grid="real", precision=prec, name=c, mean=q[q.design == c].credit.sum(), present=q[(q.design == c) & (q.label == "present")].credit.sum(), false_present=np.nan))
    Cc = ["batch", "planet", "precision", "molecule", "design", "label", "credit"]; H = pd.concat([pd.read_csv("results/jwst_panel/panel_tier1.csv").assign(batch="panel"), pd.read_csv("results/jwst_panel_fourth/fourth_batch.csv").assign(batch="fourth"), pd.read_csv("results/independent_test/independent_test.csv").assign(batch="independent", precision="JWST")])
    H = H[H.label.notna() & (H.design == "haze+deck-retrained")][Cc]; A = pd.concat([R[Cc], H, pd.read_csv("results/round3/real_C+B-mlp.csv")[Cc]]); A["u"] = A.planet.map(BASE)
    L.append(""); L.append("Real labels: paired difference in credit against the haze+deck-retrained design (hd) and against calling every label absent (aa); 95 % bootstrap over planets, 20,000 resamples; * excludes zero")
    for prec in ("JWST", "Tier-1"):
        W = A[A.precision == prec].pivot_table(index=["u", "batch", "planet", "molecule"], columns="design", values="credit").dropna(); lab = A[(A.precision == prec) & (A.design == CELLS[0])].set_index(["u", "batch", "planet", "molecule"]).label.reindex(W.index); aa = (lab == "absent").to_numpy(float)
        us = sorted(W.index.get_level_values("u").unique()); ui = W.index.get_level_values("u").map({u: i for i, u in enumerate(us)}).to_numpy(); ixb = np.random.default_rng(4200).integers(0, len(us), (20000, len(us))); L.append(f"  {prec}: {len(W)} labels, {len(us)} planets; haze+deck-retrained {W['haze+deck-retrained'].sum():.1f}, frozen matched ensemble {W['C+B-mlp'].sum():.1f}, all-absent {aa.sum():.0f}")
        for c in CELLS + ["C+B-mlp"]:
            o = []
            for nm, ref in (("hd", W["haze+deck-retrained"].to_numpy()), ("aa", aa)):
                x = W[c].to_numpy() - ref; xu = np.bincount(ui, weights=x, minlength=len(us)); bb = xu[ixb].sum(1); lo, hi = np.percentile(bb, [2.5, 97.5]); o.append(f"minus {nm} {xu.sum():+5.1f} ({lo:+.1f}, {hi:+.1f}){'*' if lo > 0 or hi < 0 else ' '}"); rows.append(dict(kind="real_diff", grid="real", precision=prec, name=f"{c} minus {nm}", mean=xu.sum(), lo=lo, hi=hi))
            L.append(f"    {c:<10} {W[c].sum():5.1f}   " + "   ".join(o))
    t = "\n".join(L); open(f"{OUT}/factorial_effects.txt", "w").write(t + "\n"); pd.DataFrame(rows).to_csv(f"{OUT}/factorial_effects.csv", index=False); print(t)


if __name__ == "__main__":
    main()
