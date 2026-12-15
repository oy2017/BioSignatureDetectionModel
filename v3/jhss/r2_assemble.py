"""Assemble the revised main text, manuscript_r2.md, from the section drafts (r2_draft_A.md to r2_draft_E.md) and manuscript.md's front and back matter.

Sections are taken by heading from the drafts in the order of PLAN below. Then: `[[Table:tag]]` and `[[Figure:tag]]` are numbered in order of
first appearance; `[[Table:S-tag]]`, `[[Figure:S-tag]]` and `[[Section:S-tag]]` are replaced from S_MAP (the supplement's numbering, r2_supplement_map.md);
citations `[@n]` (reference numbers of manuscript.md) are renumbered by first appearance and the reference list is rebuilt from manuscript.md's, with the
new sources of NEW_REFS. Reports the word count of the text (tables, captions and references excluded) and everything unresolved.

Usage: python r2_assemble.py   (writes manuscript_r2.md and prints the report)
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
TITLE = "Separating population misspecification, observational uncertainty and inference inefficiency in molecular classification of Ariel Tier-1 spectra"
# (heading to write, source file, heading to take there or None for literal text)
PLAN = [("## Abstract", "r2_draft_E.md", "## Abstract"), ("## 1. Introduction", "r2_draft_D.md", "## 1. Introduction"),
        ("## 2. Materials and Methods", None, ""),
        ("### 2.1 The classifier and its re-implementation", "r2_draft_A.md", "### 2.1"), ("### 2.2 Simulator, populations and noise", "r2_draft_A.md", "### 2.2"),
        ("### 2.3 The reference retrieval and the three label categories", "r2_draft_A.md", "### 2.3"), ("### 2.4 Real JWST spectra on the Ariel grid", "r2_draft_A.md", "### 2.4"),
        ("### 2.5 The matched ensemble", "r2_draft_C.md", "### 2.5"), ("### 2.6 A factorial decomposition of the matched ensemble", "r2_draft_C.md", "### 2.6"),
        ("### 2.7 Relaxing the reference retrieval on real spectra", "r2_draft_C.md", "### 2.7"), ("### 2.8 Selection simulation and fallbacks", "r2_draft_A.md", "### 2.8"),
        ("### 2.9 Recorded expectations", "r2_draft_A.md", "### 2.9"),
        ("## 3. Results", None, ""),
        ("### 3.1 Reproduction of the published accuracies", "r2_draft_A.md", "### 3.1"), ("### 3.2 Atmospheric identifiability at Tier-1 precision", "r2_draft_A.md", "### 3.2"),
        ("### 3.3 Origins of classifier error", "r2_draft_A.md", "### 3.3"),
        ("### 3.4 Real spectra: the classifier and the reference retrieval", "r2_draft_B.md", "### 3.4a"), (None, "r2_draft_F.md", "### 3.4b"),
        ("### 3.5 Where the matched ensemble's gain comes from: the factorial", "r2_draft_C.md", "### 3.5"),
        ("### 3.6 Observational performance of the designs", "r2_draft_B.md", "### 3.6"), ("### 3.7 Consequences for target selection", "r2_draft_B.md", "### 3.7"),
        ("## 4. Discussion", "r2_draft_E.md", "## 4. Discussion"), (None, "r2_draft_B.md", "### 4.x"),
        ("## 5. Conclusion", "r2_draft_E.md", "## 5. Conclusion"),
        ("## Acknowledgements", "r2_draft_E.md", "## Acknowledgements"), ("## Data and Code Availability", "r2_draft_E.md", "## Data and Code Availability")]
# Supplementary targets (supplement_r2.md: S1 to S11 by r2_build_supplement.py, S12 onwards by r2_supplement_new.py). The drafts write "Supplementary" before the tag.
S_MAP = {"Table:S-design": "Table SA1", "Table:S-accuracies": "Table SA2", "Figure:S-reproduction": "Figure S1", "Section:S-forward-model": "Section S2.1", "Section:S-departures": "Section S2.2",
         "Table:S-departures-full": "Section S2.3", "Table:S-departure-categories": "Table S7", "Section:S-dchi2": "Section S3.1", "Section:S-noise": "Section S3.3", "Section:S-conversion": "Section S4.1",
         "Section:S-labels": "Sections S4.1 and S4.3", "Section:S-muting": "Section S4.2", "Table:S-panel": "Table S10", "Section:S-routing": "Section S5", "Section:S-decline": "Section S6",
         "Section:S-selection": "Section S7.1", "Section:S-fallback": "Section S7.2", "Section:S-ensemble": "Section S8", "Table:S-absent-errors": "Section S8.2", "Table:S-real-split": "Section S8.2",
         "Section:S-second": "Section S9", "Section:S-expectations": "Sections S10 and S16", "Section:S-limitations": "Section S11", "Section:S-factorial": "Section S12", "Table:S-factorial-cells": "Table S17",
         "Table:S-factorial-effects": "Table S18", "Table:S-factorial-gases": "Table S19", "Table:S-factorial-real": "Table S20", "Table:S-baselines": "Table S21", "Table:S-rates": "Table S22",
         "Table:S-real-baselines": "Tables S23 and S24", "Table:S-threshold-curves": "Tables S25 and S26", "Table:S-error-categories": "Table S27", "Table:S-targets": "Table S16", "Section:S-ladder": "Section S15"}
NEW_REFS = {"Niraula 2023": "Niraula, P., de Wit, J., Gordon, I. E., Hargreaves, R. J., & Sousa-Silva, C. (2023). Origin and extent of the opacity challenge for atmospheric retrievals of WASP-39 b. *The Astrophysical Journal Letters*, *950*(2), L17. https://doi.org/10.3847/2041-8213/acd6f8",
            "Constantinou 2023": "Constantinou, S., Madhusudhan, N., & Gandhi, S. (2023). Early insights for atmospheric retrievals of exoplanets using JWST transit spectroscopy. *The Astrophysical Journal Letters*, *943*(2), L10. https://doi.org/10.3847/2041-8213/acaead",
            "Yang 2026 ML4PS": "Yang, O. (2026). *Did your model learn the physics or the simulator? Intervening on a generative process, one ingredient at a time* [Workshop paper]. 9th Workshop on Machine Learning and the Physical Sciences (ML4PS 2026). https://github.com/oy2017/BioSignatureDetectionModel/blob/main/papers/ML4PS2026_Did_your_model_learn_the_physics_or_the_simulator.pdf"}


def section(path, head):
    """The body under the first heading of `path` that starts with `head`, up to the next heading of the same or a higher level."""
    if not os.path.exists(path): return f"[[TODO: {path} is not written yet ({head})]]"
    L = open(path).read().split("\n"); lvl = len(head) - len(head.lstrip("#")); start = next((i for i, l in enumerate(L) if l.startswith(head)), None)
    if start is None: return f"[[TODO: no section '{head}' in {path}]]"
    out = []
    for l in L[start + 1:]:
        m = re.match(r"^(#+) ", l)
        if m and len(m.group(1)) <= lvl: break
        out.append(l)
    return re.sub(r"<!-- words: \d+ -->\n?", "", "\n".join(out)).strip()


def main():
    old = open("manuscript.md").read(); front = old.split("## Abstract")[0].split("\n", 1)[1].strip(); refs_old = dict(re.findall(r"^(\d+)\. (.+)$", old.split("## References")[1], re.M)); abbr = old.split("## Abbreviations and notation")[1].split("## References")[0].strip()
    body = []
    for head, path, src in PLAN:
        if head: body.append(head)
        if path: body.append(section(path, src))
    text = "\n\n".join(b for b in body if b)
    num = {"Table": {}, "Figure": {}}; unresolved = set()
    def tag(m):
        kind, t = m.group(1), m.group(2)
        if t.startswith("S-"):
            key = f"{kind}:{t}"; unresolved.add(key) if key not in S_MAP else None; return S_MAP.get(key, f"Supplementary {kind} [{t}]")
        if kind == "Section": unresolved.add(f"{kind}:{t}"); return f"Section [{t}]"
        num[kind].setdefault(t, len(num[kind]) + 1); return f"{kind} {num[kind][t]}"
    text = re.sub(r"\[\[(Table|Figure|Section):([^\]]+)\]\]", tag, text)
    text = re.sub(r"\b(Table|Figure) (Table|Figure) (\d)", r"\2 \3", text)      # captions written as "**Table [[Table:x]].**"
    # a caption that names its file, "**Figure n.** Title (`figures/x.png`). ...", gets the image line that build_manuscript.py embeds, and loses the file name
    text = re.sub(r"^\*\*Figure (\d+)\.\*\*([^\n]*?) \(`(figures/[^`]+)`\)", lambda m: f"![Figure {m.group(1)}]({m.group(3)})\n\n**Figure {m.group(1)}.**{m.group(2)}", text, flags=re.M)
    order = []; new_used = []
    def cite(m):
        out = []
        for c in [c.strip().lstrip("@") for c in m.group(1).split(";")]:
            if c.startswith("NEW:"):
                k = c[4:].strip(); key = "NEW:" + k
            else: key = c
            if key not in order: order.append(key)
            out.append(order.index(key) + 1)
        out = sorted(set(out)); runs, i = [], 0
        while i < len(out):
            j = i
            while j + 1 < len(out) and out[j + 1] == out[j] + 1: j += 1
            runs.append(str(out[i]) if j == i else (f"{out[i]}, {out[j]}" if j == i + 1 else f"{out[i]}-{out[j]}")); i = j + 1
        return "(" + ", ".join(runs) + ")"
    text = re.sub(r"\[@([^\]]+)\]", cite, text); R = []; missing = []
    for k, key in enumerate(order):
        r = NEW_REFS.get(key[4:]) if key.startswith("NEW:") else refs_old.get(key)
        if r is None: missing.append(key); r = f"[[TODO: reference for {key}]]"
        R.append(f"{k + 1}. {r}")
    # Abbreviations: of manuscript.md's list, only the entries whose term the revised main text uses; notation tied to equations that moved to the supplement is dropped, and OVERRIDE rewords the rest
    OVERRIDE = {"balanced credit": "balanced credit, the mean of the fractions of truly present and of truly absent labels called correctly", "q": "q, the posterior threshold of the label categories", "Δχ²": "Δχ², the noise-weighted misfit of the best-fitting atmosphere with the molecule held at the 10⁻⁴ boundary"}
    keep = []
    for ent in [x.strip().rstrip(".") for x in abbr.replace("\n", " ").split(";") if x.strip()]:
        key = ent.split(",")[0].strip()
        if key in OVERRIDE: ent = OVERRIDE[key]
        elif "(eq" in ent or key in ("a", "c", "f", "h"): continue      # symbols of the supplement only; as letters they occur everywhere
        if re.search(r"(?<![A-Za-z])" + re.escape(key) + r"(?![A-Za-z])", text): keep.append(ent)
    # terms introduced by the second revision
    keep += [f"L0 to L6 and L2t, the rungs of the retrieval ladder (Table {num['Table']['rungs']})", "P, I, T and A, the four factors of the factorial: training population, input matching, thresholds and architecture",
             "cell, one of the sixteen combinations of the factorial's levels", "case, one held-out grid at one precision"]
    abbr = "; ".join(keep) + "."
    doc = f"# {TITLE}\n\n{front}\n\n{text}\n\n## Abbreviations and notation\n\n{abbr}\n\n## References\n\n" + "\n".join(R) + "\n"; open("manuscript_r2.md", "w").write(doc)
    import json; json.dump({"title": TITLE, "Table": num["Table"], "Figure": num["Figure"]}, open("r2_numbers.json", "w"), indent=1)
    prose = [l for l in text.split("\n") if l.strip() and not l.startswith("|") and not l.startswith("#") and not re.match(r"^\*\*(Table|Figure) \d+\.\*\*", l) and not l.startswith("![")]
    words = sum(len(l.split()) for l in prose); todos = re.findall(r"\[\[TODO:[^\]]*\]\]", doc)
    print(f"manuscript_r2.md: {words} words of text (tables, captions and references excluded); {len(num['Table'])} tables, {len(num['Figure'])} figures; {len(order)} references")
    print("tables:", num["Table"]); print("figures:", num["Figure"]); print(f"{len(todos)} TODOs:"); [print("  ", t[:140]) for t in todos]
    print(f"{len(unresolved)} supplementary tags without a target:", sorted(unresolved)); print("references not found:", missing)


if __name__ == "__main__":
    main()
