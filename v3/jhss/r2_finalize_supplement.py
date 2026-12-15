"""Last pass over the supplement before it is rendered: supplement_r2.md (r2_build_supplement.py and r2_supplement_new.py) -> supplement_r2_final.md.

1. Pointers of the form [[Main: ...]] become section numbers of the main text (MAIN below) or its title (r2_numbers.json).
2. Citations [@n] (reference numbers of manuscript.md) and [@NEW: key] are renumbered in order of first appearance, and the supplement gets its
   own reference list, so that it can be read without the main text's list, whose numbers differ.
Stops if a pointer or a reference has no target, or if a TODO marker is left (unless --draft).

Usage: python r2_finalize_supplement.py [--draft]
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
MAIN = {"threshold curves for each population and prior": "Section 3.2 of the main text", "the diagnostic objective and how far it was met": "Sections 3.7 and 4 of the main text",
        "relaxing the reference retrieval's assumptions": "Section 3.4 of the main text", "relaxing the reference retrieval's assumptions on WASP-39 b": "Section 3.4 of the main text",
        "real spectra and the reference retrieval": "Section 3.4 of the main text", "factorial decomposition and comparison with the simple retraining baselines": "Sections 3.5 and 3.6 of the main text",
        "consequences for target selection": "Section 3.7 of the main text"}
NEW_REFS = {"Niraula 2023": "Niraula, P., de Wit, J., Gordon, I. E., Hargreaves, R. J., & Sousa-Silva, C. (2023). Origin and extent of the opacity challenge for atmospheric retrievals of WASP-39 b. *The Astrophysical Journal Letters*, *950*(2), L17. https://doi.org/10.3847/2041-8213/acd6f8",
            "Constantinou 2023": "Constantinou, S., Madhusudhan, N., & Gandhi, S. (2023). Early insights for atmospheric retrievals of exoplanets using JWST transit spectroscopy. *The Astrophysical Journal Letters*, *943*(2), L10. https://doi.org/10.3847/2041-8213/acaead"}
SENT = [("Bayes factor of 47 and an absent label with 8", "Bayes factor of 48 and an absent label with 8"), ("whereas a present label needs 47", "whereas a present label needs 48"),      # 19/0.4 = 47.5
        ("muted by a factor of 2.3 to 5.3 against their clear twins", "muted by a factor of 2.4 to 5.3 against their clear twins"),      # 2.35 to 5.34 (results/jwst_panel/muting_census.csv)
        ("At Tier-1 noise the routing method scored 15.9 against 16.2. The interval on the difference, −3.5 to 4.3, is wide enough",      # the interval is that of the JWST-precision difference (results/jwst_panel_fourth/fourth_batch.txt)
         "At Tier-1 noise the routing method scored 15.9 against 16.2, a difference of −0.2 (−2.3 to 2.0). The interval on the difference at JWST precision, −3.5 to 4.3, is wide enough"),
        ("The irreducible loss is the clean accuracy minus", "The loss after retraining is the clean accuracy minus"), ("the irreducible loss is that of the design retrained", "the loss after retraining is that of the design retrained"),
        ("| Departure | Accuracy (%) | Loss | Irreducible loss | Loss after randomised training |", "| Departure | Accuracy (%) | Loss | Loss after retraining with the departure | Loss after randomised training |"),
        ("Citations of the form [@n] refer to the reference list of the main text. A reference of the form [[Main: …]] points to material that is in the main text only.",
         "Citations refer to the reference list at the end of this supplement. References to the main text give its section numbers.")]


def main():
    draft = "--draft" in sys.argv; s = open("supplement_r2.md", encoding="utf-8").read(); N = json.load(open("r2_numbers.json")); old = open("manuscript.md", encoding="utf-8").read()
    refs_old = dict(re.findall(r"^(\d+)\. (.+)$", old.split("## References")[1], re.M)); problems = []
    for a, b in SENT:
        if s.count(a) != 1: problems.append(f"sentence not found once: {a[:60]}")
        s = s.replace(a, b)
    s = s.replace("[[Main: title of the revised manuscript]]", "“" + N["title"] + "”")
    def main_ref(m):
        if m.group(1) not in MAIN: problems.append(f"no target for [[Main: {m.group(1)}]]"); return m.group(0)
        return MAIN[m.group(1)]
    s = re.sub(r"\[\[Main: ([^\]]+)\]\]", main_ref, s)
    head = "\n## Abbreviations and notation"; body, tail = s.split(head) if s.count(head) == 1 else (s, ""); order = []
    def cite(m):
        out = []
        for c in [c.strip().lstrip("@") for c in m.group(1).split(";")]:
            key = "NEW:" + c[4:].strip() if c.startswith("NEW:") else c
            if key not in order: order.append(key)
            out.append(order.index(key) + 1)
        out = sorted(set(out)); runs, i = [], 0
        while i < len(out):
            j = i
            while j + 1 < len(out) and out[j + 1] == out[j] + 1: j += 1
            runs.append(str(out[i]) if j == i else (f"{out[i]}, {out[j]}" if j == i + 1 else f"{out[i]}-{out[j]}")); i = j + 1
        return "(" + ", ".join(runs) + ")"
    body = re.sub(r"\[@([^\]]+)\]", cite, body); tail = re.sub(r"\[@([^\]]+)\]", cite, tail); R = []
    for k, key in enumerate(order):
        r = NEW_REFS.get(key[4:]) if key.startswith("NEW:") else refs_old.get(key)
        if r is None: problems.append(f"no reference for {key}"); r = f"[[TODO: reference for {key}]]"
        R.append(f"{k + 1}. {r}")
    doc = body + (head + tail if tail else "") + "\n## Supplementary references\n\n" + "\n".join(R) + "\n"
    todos = re.findall(r"\[\[TODO:[^\]]*\]\]", doc); left = re.findall(r"\[\[[^\]]*\]\]", doc)
    open("supplement_r2_final.md", "w", encoding="utf-8").write(doc)
    print(f"supplement_r2_final.md: {len(doc.split())} words, {len(order)} references, {len(todos)} TODOs, {len(left)} unresolved tags")
    for p in problems: print("PROBLEM:", p)
    for t in sorted(set(left))[:20]: print("LEFT:", t[:120])
    if (problems or left) and not draft: sys.exit(1)


if __name__ == "__main__":
    main()
