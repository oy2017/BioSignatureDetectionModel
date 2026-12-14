"""E3 (REVISION2_PLAN.md, Section 2; REVISION_EXPECTATIONS.md, AG16 to AG19): the three label categories as a function of the
posterior threshold q. For every retrieved set, every gas and q from 0.50 to 0.999, the share of labels that are confidently
recoverable (p_true > q), unresolved (1 - q <= p_true <= q) and confidently misclassified (p_true < 1 - q), for all labels and
for truly present and truly absent labels separately; and the same split of a design's errors (the re-implemented classifier
on POP-I, as its four learners pooled and as its majority vote with a 2-2 split counted one half; the classifier's vote and
the matched ensemble on the Mission Candidate Sample, mean of ten noise draws). The manuscript's "undecidable" is
p_true <= 0.95, that is unresolved plus confidently misclassified at q = 0.95; the reproduction checks use that sum.

No retrieval and no training is run. The classifier's verdicts on POP-I are recomputed from the stored learners
(data/alfnoor_jwst/learners_all.joblib) on the clean case of alfnoor_diagnostic.test_cases, exactly as checks/classes.py and
checks/excess_error_popprior.py; the matched ensemble's per-planet verdicts on POP-I are not on disk (round3_ariel.py keeps
only aggregates), so its errors are split only on the Mission Candidate Sample (results/identifiability_mcs_ensemble_rows.csv.gz).

Inputs: results/identifiability_calibration{,_noisy,_popprior,_noisy_popprior,_mcs,_freeradius,_freehaze,_haze3e7,
_haze3e7_freehaze,_haze3e7_noisy,_haze3e7_freehaze_noisy,_haze3e7_powerlaw,_haze3e7_modelled}.csv (rows with an error
dropped), results/diagnostic_retrieval_classes.csv (check only), results/identifiability_mcs_ensemble_rows.csv.gz.
Skipped by instruction: _seed2, _np400 (sampler convergence), _200 (the earlier selected 200), _thresholds (not posteriors).
Writes results/threshold_curves.csv (long format: kind = labels | errors) and results/threshold_curves.txt.
"""
import os, sys, warnings
warnings.filterwarnings("ignore")
V3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(V3); sys.path.insert(0, V3)
import numpy as np, pandas as pd

MOLS = ["CH4", "H2O", "CO2", "NH3"]; LEARNERS = ["KNN", "MLP", "RFC", "SVC"]; GASES = MOLS + ["all"]; LABS = ["all", "present", "absent"]
QK = sorted(set(range(500, 991, 5)) | {840} | set(range(991, 1000))); KEY = [700, 800, 840, 900, 950, 990]   # q in thousandths, so 1 - q is exact
F = "results/identifiability_calibration{}.csv"
# key, file tag, restriction (None | "sub200" | "mcs197"), noise, description
SETS = [("pop1_nf", "", None, "noise-free", "POP-I, POP-III prior, noise-free spectrum (all 955 planets)"),
        ("pop1_nf_sub200", "", "sub200", "noise-free", "POP-I, POP-III prior, noise-free, restricted to the random 200-planet subsample (derived from the 955)"),
        ("pop1_noisy", "_noisy", None, "noisy", "POP-I, POP-III prior, the classifier's noisy realisation (200)"),
        ("pop1_popprior", "_popprior", None, "noise-free", "POP-I, POP-I's own prior 1e-7..1e-2, noise-free (200)"),
        ("pop1_noisy_popprior", "_noisy_popprior", None, "noisy", "POP-I, POP-I's own prior, noisy realisation (200)"),
        ("mcs", "_mcs", None, "noise-free", "Mission Candidate Sample, equilibrium chemistry, clear, POP-III prior, noise-free (200)"),
        ("pop1_nf_mcs197", "", "mcs197", "noise-free", "POP-I, POP-III prior, noise-free, restricted to the planets shared with the MCS set (derived from the 955)"),
        ("pop1_freeradius", "_freeradius", None, "noise-free", "POP-I, POP-III prior, noise-free, planetary radius free within +-10 % (200)"),
        ("haze_clear", "_haze3e7", None, "noise-free", "POP-I with the column-filling haze 3e7 m^-3, clear-model retrieval (misspecified), noise-free (completed runs of 954)"),
        ("haze_freehaze", "_haze3e7_freehaze", None, "noise-free", "POP-I with the haze, free-haze retrieval (density one free parameter), noise-free (954)"),
        ("haze_clear_noisy", "_haze3e7_noisy", None, "noisy", "POP-I with the haze, clear-model retrieval, noisy realisation (completed runs of 200)"),
        ("haze_freehaze_noisy", "_haze3e7_freehaze_noisy", None, "noisy", "POP-I with the haze, free-haze retrieval, noisy realisation (200)"),
        ("haze_powerlaw", "_haze3e7_powerlaw", None, "noise-free", "POP-I with the haze, power-law aerosol retrieval (wrong family), noise-free; INCOMPLETE run, 117 of a fixed random 200"),
        ("haze_modelled", "_haze3e7_modelled", None, "noise-free", "POP-I with the haze, haze in the model at its true density, noise-free; NOT a random sample (half CH4 present and decidable on clean, half random; 124)"),
        ("clean_freehaze", "_freehaze", None, "noise-free", "POP-I clean spectra, free-haze retrieval, noise-free; PARTIAL run of 27 planets, too few for a prevalence")]
CORE_NF, CORE_NOISY = ["pop1_nf", "pop1_popprior", "mcs"], ["pop1_noisy", "pop1_noisy_popprior"]   # the sets AG17's "population and prior" names


def load(tag):
    C = pd.read_csv(F.format(tag)); n0 = len(C); C = C[C["error"].isna()] if "error" in C else C; return C.drop_duplicates("name").reset_index(drop=True), n0


def arrays(C):
    return np.column_stack([C[f"{m}_p_true"].to_numpy(float) for m in MOLS]), np.column_stack([C[f"{m}_true"].to_numpy(float) > -4 for m in MOLS])


def split(pt, w, k):
    """Weighted counts (recoverable, unresolved, misclassified) of p_true at q = k / 1000; w is 1 per label or the errors on it."""
    rec = pt > k / 1000; mis = pt < (1000 - k) / 1000; return float(w[rec].sum()), float(w[~rec & ~mis].sum()), float(w[mis].sum())


def curves(kind, key, design, pt, y, w):
    """Long rows for one set: every gas (and the four pooled), label class and q. pt, y, w are (planets, 4)."""
    rows = []
    for gi, g in enumerate(GASES):
        p, yy, ww = (pt.ravel(), y.ravel(), w.ravel()) if g == "all" else (pt[:, gi], y[:, gi], w[:, gi])
        for lab in LABS:
            s = np.ones(len(p), bool) if lab == "all" else (yy if lab == "present" else ~yy)
            for k in QK:
                a, b, c = split(p[s], ww[s], k); n = a + b + c; d = max(n, 1e-12)
                rows.append(dict(kind=kind, set=key, design=design, gas=g, labels=lab, q=k / 1000, n=n, n_recoverable=a, n_unresolved=b, n_misclassified=c, recoverable=a / d, unresolved=b / d, misclassified=c / d))
    return rows


def classifier_errors():
    """Errors of the re-implemented classifier on POP-I's clean case at Tier-1 noise: {planet name: row}, (planets, 4) arrays of the
    number of learners wrong (0-4) and of the majority vote's error (wrong 1, 2-2 split one half), and per-learner error counts."""
    import alfnoor_diagnostic as D, alfnoor_jwst as AJ, alfnoor_trust as AT
    cases, Pte, e, sig = D.test_cases(); L = AJ.learners("all"); Z = AJ.znorm(cases["clean"], L["cols"]); y = np.column_stack([Pte[f"atm {m}"].to_numpy() > -4 for m in MOLS])
    call = np.stack([np.column_stack([AT.prob(L["models"][("1e-4", m, k)], Z) >= 0.5 for m in MOLS]) for k in LEARNERS])   # learners x planets x gases
    wrong = call != y[None]; v = call.sum(0); vote = np.where(v == 2, 0.5, ((v > 2) != y).astype(float)); return {n: i for i, n in enumerate(Pte.name)}, y, wrong, vote


def table(T, key, design="", kind="labels"):
    """Readable block for one set: rows q, columns gas, cells recoverable / unresolved / misclassified in % (and n for errors)."""
    q = T[(T.kind == kind) & (T.set == key) & (T.design == design) & T.q.isin([k / 1000 for k in KEY])]; L = []
    for lab in LABS:
        x = q[q.labels == lab]; n = x[x.q == 0.95].set_index("gas").n
        L.append(f"  {lab + ' labels' if kind == 'labels' else 'errors on ' + lab + ' labels':<26}" + "".join(f"{g + ' (n=' + format(n[g], '.5g') + ')':>24}" for g in GASES))
        for k in KEY:
            r = x[x.q == k / 1000].set_index("gas"); L.append(f"    q = {k / 1000:<19.2f}" + "".join(f"{100 * r.recoverable[g]:>12.1f} /{100 * r.unresolved[g]:5.1f} /{100 * r.misclassified[g]:4.1f}" for g in GASES))
    return L


def main():
    D0 = {}; info = []
    for key, tag, restr, noise, desc in SETS:
        C, n0 = load(tag)
        if restr == "sub200": C = C[C.name.isin(load("_noisy")[0].name)].reset_index(drop=True)
        if restr == "mcs197": C = C[C["index"].isin(load("_mcs")[0]["index"])].reset_index(drop=True)
        D0[key] = C; info.append(f"  {key:<20} {len(C):>4} planets{'' if restr or len(C) == n0 else f' ({n0 - len(C)} error rows dropped)':<24} {noise:<10} {desc}   [{os.path.basename(F.format(tag))}]")
    rows = []
    for key in D0: pt, y = arrays(D0[key]); rows += curves("labels", key, "", pt, y, np.ones(pt.shape))
    # the classifier's errors on POP-I, classed by each posterior of the same planets
    idx, ycl, wrong, vote = classifier_errors(); DES_L, DES_V = "classifier, four learners pooled", "classifier, majority vote (split one half)"; per_learner = {}
    for key in ("pop1_nf", "pop1_nf_sub200", "pop1_noisy", "pop1_popprior", "pop1_noisy_popprior", "pop1_freeradius"):
        C = D0[key]; i = np.array([idx[n] for n in C.name]); pt, y = arrays(C); assert (y == ycl[i]).all()
        rows += curves("errors", key, DES_L, pt, y, wrong[:, i].sum(0).astype(float)) + curves("errors", key, DES_V, pt, y, vote[i]); per_learner[key] = (pt, wrong[:, i])
    # the classifier's vote and the matched ensemble on the Mission Candidate Sample: errors as the mean of the ten stored noise draws
    E = pd.read_csv("results/identifiability_mcs_ensemble_rows.csv.gz"); E = E[E.ret]; C = D0["mcs"].set_index("index"); pt, y = arrays(C.reset_index()); DES_MC, DES_ME = "classifier, majority vote (split one half), mean of ten draws", "matched ensemble, mean of ten draws"; mcs_draws = {}
    for col, des in (("cc", DES_MC), ("ce", DES_ME)):
        W = np.stack([np.column_stack([1 - E[(E.draw == d) & (E.mol == m)].set_index("id")[col].reindex(C.index).to_numpy(float) for m in MOLS]) for d in range(10)]); assert np.isfinite(W).all()
        rows += curves("errors", "mcs", des, pt, y, W.mean(0)); mcs_draws[col] = W
    T = pd.DataFrame(rows); T.to_csv("results/threshold_curves.csv", index=False, float_format="%.6g")
    g = lambda key, gas, lab, q, col, kind="labels", design="": float(T[(T.kind == kind) & (T.set == key) & (T.design == design) & (T.gas == gas) & (T.labels == lab) & np.isclose(T.q, q)][col].iloc[0])
    und = lambda key, gas, lab="all", q=0.95, **kw: 1 - g(key, gas, lab, q, "recoverable", **kw)   # the manuscript's "undecidable": p_true <= q

    # ---- reproduction checks ----
    R = ["== Reproduction checks (the manuscript's 'undecidable' = p_true <= 0.95 = unresolved + confidently misclassified at q = 0.95)"]; bad = []
    def chk(name, got, ref, tol, fmt="{:.0f}"):
        ok = all(abs(a - b) <= tol for a, b in zip(got, ref)); R.append(f"  {name:<86} computed {' / '.join(fmt.format(a) for a in got)}   stated {' / '.join(fmt.format(b) for b in ref)}   {'reproduced' if ok else 'NOT REPRODUCED'}"); (None if ok else bad.append(name)); return ok
    pc = lambda key, lab="all", q=0.95: [100 * und(key, m, lab, q) for m in MOLS]
    chk("Table 4, undecidable, 955 planets, all labels (%)", pc("pop1_nf"), [32, 54, 44, 32], 0.5)
    chk("Table 4, undecidable, 955 planets, present labels (%)", pc("pop1_nf", "present"), [38, 57, 58, 46], 0.5)
    chk("Table 4, undecidable, 955 planets, absent labels (%)", pc("pop1_nf", "absent"), [29, 52, 35, 23], 0.5)
    chk("Table 4, undecidable at 0.84, 955 planets (%)", pc("pop1_nf", "all", 0.84), [17, 28, 27, 19], 0.5)
    for lab, a, b in (("all", [33.5, 62.5, 51.0, 36.5], [29.5, 56.0, 45.0, 33.5]), ("absent", [35.7, 66.7, 44.4, 32.8], [27.8, 55.0, 34.9, 26.1]), ("present", [29.7, 56.2, 62.2, 42.0], [32.4, 57.5, 62.2, 44.4])):
        chk(f"Table 4, undecidable, POP-I's own prior, {lab} labels, 200 planets (%)", pc("pop1_popprior", lab), a, 0.0501, "{:.1f}"); chk(f"   the training prior on the same 200 planets, {lab} labels (%)", pc("pop1_nf_sub200", lab), b, 0.0501, "{:.1f}")
    chk("Section 3.2, undecidable, MCS, all 200 retrieved planets (%; stated as integers, H2O 23.5 is a half)", pc("mcs"), [19, 24, 14, 7], 0.5001, "{:.1f}")
    J = D0["mcs"][D0["mcs"]["index"].isin(D0["pop1_nf"]["index"])]; chk("   MCS on the 197 planets shared with POP-I, as results/identifiability_mcs.txt (%)", [100 * (J[f"{m}_p_true"] <= 0.95).mean() for m in MOLS], [19.3, 23.9, 14.2, 7.1], 0.0501, "{:.1f}")
    chk("   POP-I on the same 197 planets (%)", pc("pop1_nf_mcs197"), [32, 57, 48, 30], 0.5)
    chk("Table 11, labels with p_true < 0.05, 955 noise-free (count of 3,820)", [g("pop1_nf", "all", "all", 0.95, "n_misclassified")], [1], 0); chk("Section 3.2, labels with p_true < 0.05, 200 noisy (count of 800)", [g("pop1_noisy", "all", "all", 0.95, "n_misclassified")], [8], 0)
    # classifier errors on the 955: per learner against results/diagnostic_retrieval_classes.csv; per gas the mean over learners (19-25 % on decided labels)
    DR = pd.read_csv("results/diagnostic_retrieval_classes.csv"); DR = DR[DR.case == "clean"].set_index(["molecule", "classifier"]); pt, w = per_learner["pop1_nf"]
    same = all(int(w[j][:, i].sum()) == int(DR.loc[(m, k)].n_wrong) and abs((pt[:, i][w[j][:, i]] > 0.95).mean() - DR.loc[(m, k)].recoverable) < 1e-9 for i, m in enumerate(MOLS) for j, k in enumerate(LEARNERS))
    R.append(f"  {'Classifier errors per learner and gas on the 955 against results/diagnostic_retrieval_classes.csv (16 cells: n_wrong and recoverable share)':<86} {'reproduced' if same else 'NOT REPRODUCED'}"); (None if same else bad.append("diagnostic_retrieval_classes"))
    ml = [100 * np.mean([(pt[:, i][w[j][:, i]] > 0.95).mean() for j in range(4)]) for i in range(4)]
    R.append(f"  Share of the classifier's clean errors on decided labels (p_true > 0.95), mean over the four learners: {' / '.join(f'{v:.1f}' for v in ml)} %; stated 19-25 %   {'reproduced' if round(min(ml)) == 19 and round(max(ml)) == 25 else 'NOT REPRODUCED'}"); (None if round(min(ml)) == 19 and round(max(ml)) == 25 else bad.append("19-25 %"))
    pu = [100 * und("pop1_nf", m, kind="errors", design=DES_L) for m in MOLS]; ok = 74.5 <= min(pu) and max(pu) <= 81.5
    R.append(f"  'Three quarters to four fifths of its clean errors fell on undecidable labels': {' / '.join(f'{100 - v:.1f}' for v in ml)} % as the mean over learners, {' / '.join(f'{v:.1f}' for v in pu)} % with the learners' errors pooled   {'reproduced' if ok else 'NOT REPRODUCED'}"); (None if ok else bad.append("four fifths"))
    kw = dict(kind="errors", design=DES_L); chk("Section 3.2, decided share of the clean errors at 0.84 and at 0.5, gases and learners pooled (%)", [100 * g("pop1_nf", "all", "all", 0.84, "recoverable", **kw), 100 * g("pop1_nf", "all", "all", 0.5, "recoverable", **kw)], [38, 74], 0.5)
    chk("Section 3.2, the four learners' errors on the 200 noisy realisations (count)", [g("pop1_noisy", "all", "all", 0.95, "n", **kw)], [590], 0)
    chk("   of these, recoverable by the noise-free posterior and decidable by the noisy one (%)", [100 * g("pop1_nf_sub200", "all", "all", 0.95, "recoverable", **kw), 100 * g("pop1_noisy", "all", "all", 0.95, "recoverable", **kw)], [18.5, 14.9], 0.0501, "{:.1f}")
    dec = {c: [(mcs_draws[c][d] * ((arrays(D0["mcs"])[0] > 0.95) | (arrays(D0["mcs"])[0] < 0.05))).sum() for d in range(10)] for c in ("cc", "ce")}; tot = {c: [mcs_draws[c][d].sum() for d in range(10)] for c in ("cc", "ce")}
    chk("Section 3.7, MCS, errors on decidable labels, ten draws: ensemble, classifier (count)", [np.mean(dec["ce"]), np.mean(dec["cc"])], [21.1, 43.3], 0.0501, "{:.1f}"); chk("   errors on undecidable labels: ensemble, classifier (count)", [np.mean(tot["ce"]) - np.mean(dec["ce"]), np.mean(tot["cc"]) - np.mean(dec["cc"])], [58.1, 56.0], 0.0501, "{:.1f}")
    R.append(f"  checks not reproduced: {len(bad)}" + (": " + "; ".join(bad) if bad else ""))

    # ---- AG16 to AG19 ----
    A = ["== Expectations AG16 to AG19 (REVISION_EXPECTATIONS.md, written before this ran)"]; U = lambda key, m, q, lab="all": 100 * g(key, m, lab, q, "unresolved"); MI = lambda key, m, q: 100 * g(key, m, "all", q, "misclassified")
    drop = [U("pop1_nf", m, 0.95) - U("pop1_nf", m, 0.80) for m in MOLS]; u70 = [U("pop1_nf", m, 0.70) for m in MOLS]; a16 = min(drop) >= 15 and max(u70) < 25
    A.append(f"  AG16 {'MET' if a16 else 'NOT MET'}: POP-I under POP-III's prior, noise-free (955). Unresolved at q = 0.95 / 0.80 / 0.70 (%), CH4, H2O, CO2, NH3: " + "; ".join(f"{m} {U('pop1_nf', m, .95):.1f} / {U('pop1_nf', m, .80):.1f} / {U('pop1_nf', m, .70):.1f}" for m in MOLS))
    A.append(f"       fall from 0.95 to 0.80: {', '.join(f'{d:.1f}' for d in drop)} points (expected >= 15 for every gas: {'yes' if min(drop) >= 15 else 'no'}); at q = 0.70: {', '.join(f'{v:.1f}' for v in u70)} % (expected < 25 for every gas: {'yes' if max(u70) < 25 else 'no'})")
    qs80 = [k / 1000 for k in QK if k >= 800]; worst = lambda keys: max(((MI(key, m, q), key, m, q) for key in keys for m in MOLS for q in qs80), key=lambda x: (x[0], -x[3]))
    wn, wz = worst(CORE_NF), worst(CORE_NOISY); a17 = wn[0] < 2 and wz[0] < 6
    A.append(f"  AG17 {'MET' if a17 else 'NOT MET'}: confidently misclassified share of labels, maximum over the four gases and q >= 0.80. Noise-free (POP-I 955 under POP-III's prior, POP-I 200 under its own prior, MCS 200): {wn[0]:.2f} % ({wn[1]}, {wn[2]}, q = {wn[3]:.2f}); expected < 2: {'yes' if wn[0] < 2 else 'no'}. Noisy realisations (both priors, 200): {wz[0]:.2f} % ({wz[1]}, {wz[2]}, q = {wz[3]:.2f}); expected < 6: {'yes' if wz[0] < 6 else 'no'}" + "; gas-set cells at or above 6 at q = 0.80: " + (", ".join(f"{key} {m}" for key in CORE_NOISY for m in MOLS if MI(key, m, .80) >= 6) or "none"))
    A.append("       per set at q = 0.80, CH4 / H2O / CO2 / NH3 (%): " + "; ".join(f"{key} " + " / ".join(f"{MI(key, m, .80):.2f}" for m in MOLS) for key in CORE_NF + CORE_NOISY))
    A.append("       outside the expectation's wording, same quantity at q = 0.80 (%): " + "; ".join(f"{key} " + " / ".join(f"{MI(key, m, .80):.1f}" for m in MOLS) for key in ("pop1_freeradius", "haze_freehaze", "haze_freehaze_noisy", "haze_powerlaw", "haze_clear", "haze_clear_noisy")))
    q18 = [k / 1000 for k in QK if 600 <= k <= 990]
    for ref, nm in (("pop1_nf", "POP-I, all 955 planets"), ("pop1_nf_mcs197", "POP-I on the 197 planets shared with the MCS set")):
        viol = [(m, q, U("mcs", m, q), U(ref, m, q)) for m in MOLS for q in q18 if not U("mcs", m, q) < U(ref, m, q)]; gap = {m: min((U(ref, m, q) - U("mcs", m, q), q) for q in q18) for m in MOLS}
        if ref == "pop1_nf": a18 = not viol
        A.append(f"  AG18 {'MET' if not viol else 'NOT MET'} against {nm}: MCS unresolved share below POP-I's at every q from 0.60 to 0.99 ({len(q18)} grid values) for every gas: {'yes' if not viol else 'no, ' + str(len(viol)) + ' of ' + str(4 * len(q18)) + ' gas-q cells fail'}; smallest gap (points) " + ", ".join(f"{m} {gap[m][0]:+.1f} at q = {gap[m][1]:.3f}" for m in MOLS)
                 + ("; fails: " + "; ".join(f"{m} q = {min(q for mm, q, *_ in viol if mm == m):.3f} to {max(q for mm, q, *_ in viol if mm == m):.3f} ({sum(mm == m for mm, *_ in viol)} values)" for m in MOLS if any(mm == m for mm, *_ in viol)) if viol else ""))
    A.append("       unresolved, MCS against POP-I 955 (%), at q = 0.60 / 0.70 / 0.80 / 0.90 / 0.95 / 0.99: " + "; ".join(f"{m} " + " ".join(f"{U('mcs', m, q):.1f}|{U('pop1_nf', m, q):.1f}" for q in (.6, .7, .8, .9, .95, .99)) for m in MOLS))
    EU = lambda q, des, m: 100 * g("pop1_nf", m, "all", q, "unresolved", kind="errors", design=des); e70 = [EU(0.70, DES_L, m) for m in MOLS]; a19 = max(e70) < 50
    A.append(f"  AG19 {'MET' if a19 else 'NOT MET'}: share of the re-implemented classifier's clean errors (955 planets, four learners pooled) on unresolved labels at q = 0.70: " + ", ".join(f"{m} {v:.1f}" for m, v in zip(MOLS, e70)) + f" % (expected < 50 for every gas: {'yes' if a19 else 'no'}); at q = 0.95: " + ", ".join(f"{m} {EU(0.95, DES_L, m):.1f}" for m in MOLS) + " %")
    A.append("       by the majority vote (split one half): q = 0.70 " + ", ".join(f"{m} {EU(0.70, DES_V, m):.1f}" for m in MOLS) + " %; q = 0.95 " + ", ".join(f"{m} {EU(0.95, DES_V, m):.1f}" for m in MOLS) + " %")
    A.append("       at q = 0.70 the other errors lie on confidently recoverable labels (" + ", ".join(f"{m} {100 * g('pop1_nf', m, 'all', 0.70, 'recoverable', kind='errors', design=DES_L):.1f}" for m in MOLS) + " %) and on confidently misclassified ones (" + ", ".join(f"{m} {100 * g('pop1_nf', m, 'all', 0.70, 'misclassified', kind='errors', design=DES_L):.1f}" for m in MOLS) + " %). Caveat: under POP-III's prior an uninformative spectrum gives p_true = 0.71 for an absent label and 0.29 for a present one (Section 2.4), so q = 0.70 lies at the prior's own values")
    A.append(f"  summary: AG16 {'met' if a16 else 'not met'}, AG17 {'met' if a17 else 'not met'}, AG18 {'met' if a18 else 'not met'}, AG19 {'met' if a19 else 'not met'}")

    # ---- readable tables ----
    S = ["== Label categories by set: recoverable / unresolved / misclassified, % of labels (columns: gas, n = labels)"]
    for key, *_ , desc in SETS: S += ["", f"-- {key}: {desc}"] + table(T, key)
    S += ["", "== Errors by label category: % of the design's errors on recoverable / unresolved / misclassified labels (n = errors; the category is that of the label under the named posterior)"]
    for key, des in [(k, d) for k in ("pop1_nf", "pop1_nf_sub200", "pop1_noisy", "pop1_popprior", "pop1_noisy_popprior", "pop1_freeradius") for d in (DES_L, DES_V)] + [("mcs", DES_MC), ("mcs", DES_ME)]:
        S += ["", f"-- {des}; labels classed by {key}"] + table(T, key, des, "errors")
    H = ["E3: threshold curves. Shares of labels confidently recoverable (p_true > q), unresolved (1 - q <= p_true <= q) and confidently misclassified (p_true < 1 - q),",
         f"for q on {len(QK)} values from {QK[0] / 1000} to {QK[-1] / 1000} (full curves in results/threshold_curves.csv); below at q = " + ", ".join(f"{k / 1000:.2f}" for k in KEY) + ".", "", "== Sets"] + info
    H += ["  not used: _seed2, _np400 (sampler convergence), _200 (the earlier selected 200), _thresholds (not posteriors). No file was left out for want of a meaning; the last three sets above are flagged (incomplete, non-random or 27 planets) and are not drawn in the figure.",
          "  the matched ensemble's errors on POP-I are not split: its per-planet verdicts there are not on disk and no model was retrained."]
    t = "\n".join(H + [""] + R + [""] + A + [""] + S); open("results/threshold_curves.txt", "w").write(t + "\n"); print("\n".join(H + [""] + R + [""] + A)); print(f"\nwrote results/threshold_curves.csv ({len(T)} rows) and results/threshold_curves.txt")


if __name__ == "__main__":
    main()
