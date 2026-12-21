"""The supplement sections that are new in the second revision (S12 onwards), written from the result files so that every number in them
is read from a file and none is typed: the 2^4 factorial in full (results/factorial/factorial_effects.csv, checks/factorial_effects.py), the
baselines and the per-molecule rates (results/round3/r2_baselines.csv, checks/r2_baselines.py), the threshold curves
(results/threshold_curves.csv, checks/threshold_curves.py) and, when it has run, the retrieval ladder (r2_supplement_ladder.md, written by
checks/ladder_tables.py). Tables continue the supplement's numbering (Table S17 onwards).

Usage: python r2_supplement_new.py   (writes r2_supplement_new.md; r2_build_supplement.py places it before the abbreviations)
"""
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__)); V3 = os.path.dirname(HERE)
CASES = [("local", "JWST", "Local condensation, JWST"), ("local", "Tier-1", "Local condensation, Tier-1"), ("crossfield", "JWST", "Photochemical, JWST"), ("crossfield", "Tier-1", "Photochemical, Tier-1")]
MOLS = ["CH4", "H2O", "CO2", "NH3"]; GAS = {"CH4": "CH₄", "H2O": "H₂O", "CO2": "CO₂", "NH3": "NH₃"}
DESIGN = {"published": "Re-implemented classifier", "AIRS-only": "AIRS-only input", "haze+deck-retrained": "Haze+deck-retrained design", "the method": "Routing method",
          "B+bal-vote": "Four-learner vote, broad population", "C+B-mlp": "Matched ensemble (frozen)", "all-absent": "Every label called absent"}
EFFECTS = ["P", "I", "T", "A", "PxI", "PxT", "PxA", "IxT", "IxA", "TxA", "PxIxT", "PxIxA", "PxTxA", "IxTxA", "PxIxTxA"]
CELLS = [f"P{p}I{i}T{t}A{a}" for p in "-+" for i in "-+" for t in "-+" for a in "-+"]
QS = [0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99, 0.999]


def sg(x, d=3):
    """Signed number with a true minus sign."""
    s = f"{x:+.{d}f}"; return s.replace("-", "−")


def ci(v, lo, hi, d=3, signed=True):
    f = (lambda x: sg(x, d)) if signed else (lambda x: f"{x:.{d}f}".replace("-", "−"))
    return f"{f(v)} ({f(lo).lstrip('+')} to {f(hi).lstrip('+')})"


def cell_name(n):
    return " ".join(n[i:i + 2].replace("-", "−") for i in range(0, 8, 2))


def table(head, rows, align=None):
    align = align or [":--"] + ["--:"] * (len(head) - 1)
    return "\n".join(["| " + " | ".join(head) + " |", "| " + " | ".join(align) + " |"] + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


def factorial(out):
    D = pd.read_csv(os.path.join(V3, "results", "factorial", "factorial_effects.csv"))
    def get(kind, grid, prec, name):
        r = D[(D.kind == kind) & (D.grid == grid) & (D.precision == prec) & (D.name == name)]
        assert len(r) == 1, (kind, grid, prec, name, len(r)); return r.iloc[0]
    out.append("## S12. The factorial decomposition in full\n")
    out.append("This section gives the full results of the 2⁴ factorial of the main text: every cell, every effect and the cells on the real labels. Each factor has the level of the re-implemented classifier (−) and that of the matched ensemble (+): the training population (P), the input and noise matching (I), the decision thresholds (T) and the architecture (A). The cells were trained on 3,809 spectra with three seeds each, and the scores are means over the seeds. The score is the mean over the four molecules of the per-molecule balanced credit. Intervals are 95 % intervals from a bootstrap crossed over planets and source models. The numbers are those of `results/factorial/factorial_effects.csv`, written by `checks/factorial_effects.py`.\n")
    # Table S17: the cells
    rows = []
    def cellrow(name, label):
        v = [get("cell", g, p, name) for g, p, _ in CASES]
        return [label] + [f"{r['mean']:.3f}" for r in v] + [f"{np.mean([r['mean'] for r in v]):.3f}", f"{100 * np.mean([r['present'] for r in v]):.0f}", f"{100 * np.mean([r['false_present'] for r in v]):.0f}"]
    order = sorted(CELLS, key=lambda n: -np.mean([get("cell", g, p, n)["mean"] for g, p, _ in CASES]))
    rows += [cellrow(n, cell_name(n)) for n in order]
    rows += [cellrow(n + "@full", cell_name(n) + ", all 23,111 spectra") for n in CELLS if n.startswith("P+")]
    rows += [cellrow(k, DESIGN[k]) for k in ["published", "haze+deck-retrained", "the method", "B+bal-vote", "C+B-mlp"]]
    out.append("**Table S17.** The sixteen cells of the factorial on the two held-out grids, ordered by their mean over the four cases, with the eight cells of the combined population trained on all 23,111 spectra (one seed) and the frozen designs scored by the same script on the same spectra. Columns five to eight are means over the four cases; the last two are the share of truly present labels called present and the false-present rate, pooled over the molecules.\n")
    out.append(table(["Cell (P I T A) or design"] + [c[2] for c in CASES] + ["Mean", "Present called present (%)", "False-present rate (%)"], rows) + "\n")
    # Table S18: all effects
    rows = []
    for e in EFFECTS:
        v = [get("effect", g, p, e) for g, p, _ in CASES]
        rows.append([e.replace("x", " × ")] + [ci(r["mean"], r["lo"], r["hi"]) for r in v] + [sg(np.mean([r["mean"] for r in v]))])
    for nm, lab in [("P+I+T+A+ minus P-I-T-A-", "All plus minus all minus"), ("P+I+T+A+ minus P+I+T+A-", "All plus minus the same cell with four learners"), ("P+I+T+A+ minus C+B-mlp", "All plus minus the frozen matched ensemble"),
                    ("C+B-mlp minus P+I+T+A-@full", "Frozen ensemble minus the four-learner cell at full size"), ("C+B-mlp minus P+I+T-A-@full", "Frozen ensemble minus the four-learner cell at full size, threshold 0.5"),
                    ("C+B-mlp minus haze+deck-retrained", "Frozen ensemble minus the haze+deck-retrained design"), ("C+B-mlp minus B+bal-vote", "Frozen ensemble minus the four-learner vote, broad population")]:
        v = [get("difference", g, p, nm) for g, p, _ in CASES]
        rows.append([lab] + [ci(r["mean"], r["lo"], r["hi"]) for r in v] + [sg(np.mean([r["mean"] for r in v]))])
    out.append("**Table S18.** All fifteen effects of the factorial on the mean of per-molecule balanced credit, and the paired differences between cells and designs, with 95 % crossed-bootstrap intervals. A main effect is the mean of the eight cells at the + level minus the mean of the eight at the − level; interactions are the corresponding contrasts.\n")
    out.append(table(["Effect or difference"] + [c[2] for c in CASES] + ["Mean"], rows, [":--"] + [":--"] * 4 + ["--:"]) + "\n")
    # Table S19: per-molecule effects
    rows = []
    for e in EFFECTS:
        r = [e.replace("x", " × ")]
        for m in MOLS:
            v = [get("effect", g, p, e)[m] for g, p, _ in CASES]; r.append(f"{sg(np.mean(v))} ({sg(min(v)).lstrip('+')} to {sg(max(v)).lstrip('+')})")
        rows.append(r)
    out.append("**Table S19.** The effects of Table S18 on each molecule's balanced credit: the mean over the four cases, with the smallest and largest of the four in parentheses.\n")
    out.append(table(["Effect"] + [GAS[m] for m in MOLS], rows, [":--"] * 5) + "\n")
    # Table S20: cells on real labels
    rows = []
    def realrow(name, label):
        r = [label]
        for p in ("JWST", "Tier-1"):
            if name == "C+B-mlp": r += ["", ""]
            else:
                c = get("real", "real", p, name); r += [f"{c['mean']:.1f}", f"{c['present']:.1f}"]
            for b in ("hd", "aa"):
                d = get("real_diff", "real", p, f"{name} minus {b}"); r.append(ci(d["mean"], d["lo"], d["hi"], 1))
        return r
    rows = [realrow(n, cell_name(n)) for n in CELLS] + [realrow("C+B-mlp", DESIGN["C+B-mlp"])]
    out.append("**Table S20.** The sixteen cells on the real labels, scored 1 if right, one half if split and 0 if wrong: 105 labels at JWST precision (41 present) and 88 with Tier-1 noise added (34 present; mean of the noise draws). Scores are means over three seeds. The paired differences from the haze+deck-retrained design and from calling every label absent have 95 % intervals from a bootstrap over planets. The frozen matched ensemble's scores are in Table S23. These results are descriptive: every label had been seen before the factorial was run.\n")
    out.append(table(["Cell (P I T A)", "JWST: score of 105", "on present labels", "minus haze+deck-retrained", "minus all absent", "Tier-1: score of 88", "on present labels", "minus haze+deck-retrained", "minus all absent"], rows,
                     [":--", "--:", "--:", ":--", ":--", "--:", "--:", ":--", ":--"]) + "\n")


def baselines(out):
    B = pd.read_csv(os.path.join(V3, "results", "round3", "r2_baselines.csv"))
    def get(**k):
        r = B
        for a, b in k.items(): r = r[r[a].isna()] if b is None else r[r[a] == b]
        assert len(r) == 1, (k, len(r)); return r.iloc[0]
    out.append("## S13. Baselines, per-molecule rates and the real labels with an all-absent baseline\n")
    out.append("This section sets the matched ensemble against the simpler designs with paired intervals, and gives the per-molecule rates behind each balanced credit. The numbers are those of `results/round3/r2_baselines.csv`, written by `checks/r2_baselines.py`, which first recomputes the scores of Tables S13 and S15.\n")
    sets = [("rainout", "JWST", "Rainout (development), JWST"), ("rainout", "Tier-1", "Rainout (development), Tier-1")] + CASES
    rows = []
    for d in ["published", "AIRS-only", "haze+deck-retrained", "the method", "B+bal-vote"]:
        r = [DESIGN[d]]
        for g, p, _ in sets:
            s = get(block="grid_score", set=g, precision=p, design=d, gas="mean of four gases"); x = get(block="grid_diff", set=g, precision=p, design="C+B-mlp", versus=d, gas="mean of four gases")
            r.append(f"{s['value']:.3f}; {ci(x['value'], x['lo'], x['hi'])}")
        rows.append(r)
    r = [DESIGN["C+B-mlp"]]
    for g, p, _ in sets:
        s = get(block="grid_score", set=g, precision=p, design="C+B-mlp", gas="mean of four gases"); r.append(ci(s["value"], s["lo"], s["hi"], signed=False))
    rows.append(r)
    out.append("**Table S21.** The designs on the three model grids, scored by the mean over the four molecules of the per-molecule balanced credit. Each cell gives the design's score and, after the semicolon, the matched ensemble's score minus it, with a 95 % interval from a bootstrap crossed over planets and source models. The last row is the matched ensemble's own score with its interval. The pooled balanced credit of Table S13 weights the molecules by their label counts and so differs slightly.\n")
    out.append(table(["Design"] + [s[2] for s in sets], rows, [":--"] * 7) + "\n")
    rows = []
    for g, p, lab in CASES:
        for m in MOLS:
            for d in ["C+B-mlp", "B+bal-vote", "haze+deck-retrained", "published"]:
                def v(metric, with_ci=True):
                    x = get(block="grid_rates", set=g, precision=p, design=d, gas=m, metric=metric)
                    return f"{100 * x['value']:.0f} ({100 * x['lo']:.0f} to {100 * x['hi']:.0f})" if with_ci else f"{100 * x['value']:.0f}"
                rows.append([lab, GAS[m], DESIGN[d], v("sensitivity"), v("specificity"), v("false-present rate, outright", False), v("PPV at prevalence 0.02", False), v("PPV at prevalence 0.10", False), v("PPV at prevalence 0.30", False), v("PPV at prevalence 0.50", False)])
    out.append("**Table S22.** Per-molecule rates on the two held-out grids (%): sensitivity (truly present labels called present), specificity (truly absent labels called absent), the false-present rate, and the positive predictive value that these rates imply at a prevalence of 2, 10, 30 and 50 % of present labels. Intervals are 95 % crossed-bootstrap intervals. The grids' own prevalences are not those of any observed population, so the predictive values are given at stated prevalences.\n")
    out.append(table(["Grid, precision", "Molecule", "Design", "Sensitivity", "Specificity", "False-present rate", "PPV at 2 %", "PPV at 10 %", "PPV at 30 %", "PPV at 50 %"], rows, [":--", ":--", ":--", ":--", ":--", "--:", "--:", "--:", "--:", "--:"]) + "\n")
    rows = []
    for d in ["published", "AIRS-only", "haze+deck-retrained", "the method", "B+bal-vote", "C+B-mlp", "all-absent"]:
        r = [DESIGN[d]]
        for p in ("JWST", "Tier-1"):
            for gz in ("all", "present", "absent"): r.append(f"{get(block='real_score', set='all', precision=p, design=d, gas=gz, metric='credit')['value']:.1f}")
            r.append(f"{get(block='real_score', set='all', precision=p, design=d, gas='all', metric='balanced credit')['value']:.3f}")
        rows.append(r)
    out.append("**Table S23.** Every design on the real labels, with the all-absent baseline: 105 labels at JWST precision (41 present, 64 absent) and 88 with Tier-1 noise added (34 present, 54 absent). A label scores 1 if right, one half if split or withheld and 0 if wrong; balanced credit is the mean of the fractions of present and absent labels credited. These results are descriptive.\n")
    out.append(table(["Design", "JWST: all (105)", "present (41)", "absent (64)", "balanced", "Tier-1: all (88)", "present (34)", "absent (54)", "balanced"], rows) + "\n")
    rows = []
    for d, vs in [("C+B-mlp", "haze+deck-retrained"), ("C+B-mlp", "B+bal-vote"), ("C+B-mlp", "all-absent"), ("haze+deck-retrained", "all-absent"), ("B+bal-vote", "all-absent"), ("published", "all-absent")]:
        r = [f"{DESIGN[d]} minus {DESIGN[vs][0].lower() + DESIGN[vs][1:]}"]
        for p in ("JWST", "Tier-1"):
            for gz in ("all", "present", "absent"):
                x = get(block="real_diff", set="all", precision=p, design=d, versus=vs, gas=gz); r.append(ci(x["value"], x["lo"], x["hi"], 1))
        rows.append(r)
    out.append("**Table S24.** Paired differences in score on the real labels of Table S23, with 95 % intervals from a bootstrap over planets.\n")
    out.append(table(["Difference", "JWST: all", "present", "absent", "Tier-1: all", "present", "absent"], rows, [":--"] * 7) + "\n")


def thresholds(out):
    T = pd.read_csv(os.path.join(V3, "results", "threshold_curves.csv"))
    def get(kind, st, gas, labels, q, design=None):
        r = T[(T.kind == kind) & (T.set == st) & (T.gas == gas) & (T["labels"] == labels) & (abs(T.q - q) < 1e-9)]
        r = r[r.design == design] if design else r
        assert len(r) == 1, (kind, st, gas, labels, q, design, len(r)); return r.iloc[0]
    def trio(r): return f"{100 * r['recoverable']:.1f} / {100 * r['unresolved']:.1f} / {100 * r['misclassified']:.1f}"
    out.append("## S14. The label categories as a function of the probability threshold\n")
    out.append("This section tabulates the threshold curves of the main text. A label is confidently recoverable at level *q* if the reference retrieval gives its true class a posterior probability above *q*, confidently misclassified if below 1 − *q*, and unresolved otherwise. The numbers are those of `results/threshold_curves.csv`, written by `checks/threshold_curves.py`, which holds the curves on a grid of 108 values of *q* for every set and for present and absent labels separately.\n")
    SETS = [("pop1_nf", "POP-I, POP-III prior, noise-free (955 planets)"), ("mcs", "Mission Candidate Sample, POP-III prior, noise-free (200)"), ("pop1_nf_sub200", "POP-I, POP-III prior, noise-free (200-planet subsample)"),
            ("pop1_popprior", "POP-I, its own prior, noise-free (200)"), ("pop1_noisy", "POP-I, POP-III prior, noisy realisation (200)"), ("pop1_noisy_popprior", "POP-I, its own prior, noisy realisation (200)"),
            ("pop1_freeradius", "POP-I, POP-III prior, noise-free, radius free (200)"),
            ("haze_freehaze", "Hazed POP-I (3 × 10⁷ m⁻³), haze density free, noise-free (954)"), ("haze_clear", "Hazed POP-I (3 × 10⁷ m⁻³), clear-model retrieval, noise-free (936 completed of 954)")]
    rows = [[lab if k == 0 else "", f"{q:g}"] + [trio(get("labels", st, m, "all", q)) for m in MOLS] for st, lab in SETS for k, q in enumerate(QS)]
    out.append("**Table S25.** Shares of labels that are confidently recoverable / unresolved / confidently misclassified (%) at eight values of *q*, for each population, prior and spectrum. At *q* = 0.5 no label is unresolved and the first share is the accuracy of the reference rule.\n")
    out.append(table(["Population, prior and spectrum (planets)", "*q*"] + [GAS[m] for m in MOLS], rows, [":--", "--:"] + [":--"] * 4) + "\n")
    rows = [[lab if (k == 0 and j == 0) else "", f"{q:g}" if j == 0 else "", w] + [trio(get("labels", st, m, w, q)) for m in MOLS] for st, lab in SETS[:2] for k, q in enumerate([0.8, 0.95]) for j, w in enumerate(["present", "absent"])]
    out.append("**Table S26.** The shares of Table S25 for truly present and truly absent labels separately, at *q* = 0.80 and 0.95.\n")
    out.append(table(["Population, prior and spectrum (planets)", "*q*", "Labels"] + [GAS[m] for m in MOLS], rows, [":--", "--:", ":--"] + [":--"] * 4) + "\n")
    rows = []
    for dsg, st, lab in [("classifier, four learners pooled", "pop1_nf", "Re-implemented classifier, four learners pooled; labels classed on the noise-free spectrum (955 planets)"),
                         ("classifier, four learners pooled", "pop1_noisy", "Re-implemented classifier, four learners pooled; labels classed on the noisy realisation (200)"),
                         ("classifier, majority vote (split one half), mean of ten draws", "mcs", "Re-implemented classifier, majority vote, ten noise draws; Mission Candidate Sample (200)"),
                         ("matched ensemble, mean of ten draws", "mcs", "Matched ensemble, ten noise draws; Mission Candidate Sample (200)")]:
        for k, q in enumerate([0.7, 0.8, 0.9, 0.95, 0.99]):
            rows.append([lab if k == 0 else "", f"{q:g}"] + [f"{trio(get('errors', st, m, 'all', q, dsg))} ({get('errors', st, m, 'all', q, dsg)['n']:.0f})" for m in MOLS])
    out.append("**Table S27.** The classifier's errors by the category of the label they fall on: the percentage of a design's errors on confidently recoverable / unresolved / confidently misclassified labels, with the number of errors in parentheses, at five values of *q*.\n")
    out.append(table(["Design and label set", "*q*"] + [GAS[m] for m in MOLS], rows, [":--", "--:"] + [":--"] * 4) + "\n")


def expectations(out):
    """Section S16: the 19 expectations recorded for the second revision (REVISION_EXPECTATIONS.md, AG1 to AG19), quoted as recorded, with their outcomes.
    Outcomes are read from the same file: list items "- AGn met. ..." (or "in part", "not met") and running text "AGn met: ...". An expectation with no
    recorded outcome is marked with a TODO, which stops the final build."""
    import re
    t = open(os.path.join(V3, "REVISION_EXPECTATIONS.md"), encoding="utf-8").read(); t = t[t.index("Written for the decision of 13 December 2026"):]
    exp = {int(n): x.strip() for n, x in re.findall(r"^- AG(\d+)\. (.+)$", t, re.M)}; res = {}
    for n, verdict, qual, x in re.findall(r"AG(\d+) (not met|in part|met)\b([^:.\n]*)[:.]\s*([^\n]*?)(?=\s+AG\d+ (?:not met|in part|met)\b|\n|$)", t):
        x = x.strip(); res.setdefault(int(n), (verdict + qual.rstrip(), x[:1].upper() + x[1:]))
    assert sorted(exp) == list(range(1, 20)), sorted(exp)
    group = lambda n: "Factorial" if n <= 8 else "Retrieval ladder" if n <= 15 else "Threshold curves"; rows = []; tally = {}
    for n in range(1, 20):
        if n in res: v, x = res[n]; k = next(w for w in ("not met", "in part", "met") if v.startswith(w)); tally[k] = tally.get(k, 0) + 1; o = f"{v.capitalize()}. {x}"
        else: tally["pending"] = tally.get("pending", 0) + 1; o = "[[TODO: outcome not yet recorded]]"
        rows.append([f"AG{n}", group(n), exp[n], o])
    out.append("## S16. The expectations recorded for the second revision and their outcomes\n")
    out.append("Nineteen expectations were recorded for the new runs of the second revision, in `REVISION_EXPECTATIONS.md` of the repository. They were committed on 13 December 2026, before the runs, and pushed to the public repository on 14 December, after most of the runs had finished. They are the author's own record and not a registration with an independent registry. Table S33 quotes each as it was recorded, with its outcome. The quotations keep the wording of the record: a gas is a molecule, the broader population is the combined population of the main text, and the vote on the broad population is its broad-population vote. "
               + f"Of the 19, {tally.get('met', 0)} were met, {tally.get('in part', 0)} in part and {tally.get('not met', 0)} not met" + (f"; {tally['pending']} had no outcome when this was written.\n" if tally.get("pending") else ".\n"))
    out.append("**Table S34.** The expectations AG1 to AG19 and their outcomes.\n"); out.append(table(["No.", "Experiment", "Expectation as recorded", "Outcome"], rows, [":--", ":--", ":--", ":--"]))
    print("expectations AG1 to AG19:", tally)


def main():
    out = []
    factorial(out); baselines(out); thresholds(out)
    lad = os.path.join(HERE, "r2_supplement_ladder.md")
    if os.path.exists(lad): out.append(open(lad).read().strip() + "\n")
    else: print("r2_supplement_ladder.md is not written yet: Section S15 is absent")
    expectations(out)
    open(os.path.join(HERE, "r2_supplement_new.md"), "w").write("\n".join(out)); print("wrote r2_supplement_new.md:", sum(len(x.split()) for x in out), "words,", sum(x.startswith("**Table") for x in out), "tables")


if __name__ == "__main__":
    main()
