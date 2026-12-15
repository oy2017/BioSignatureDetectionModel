#!/usr/bin/env python3
"""Build the Supplementary Material of the second revision from manuscript.md.

    ~/tfenv/bin/python r2_build_supplement.py

Reads   manuscript.md               (the first-revision manuscript; never modified)
Writes  supplement_r2.md            (the supplement; do not edit by hand)
        r2_supplement_map.md        (old location -> new location, edit counts, checks)

Every edit to the text is in this file, in the order in which it is applied:

  1. BLOCKS       blocks of manuscript.md, taken by the first characters of their first line, reordered under
                  the eleven headings of the supplement. Every line of manuscript.md is either placed once or
                  listed in EXCLUDED (main text only); the script stops if a line is neither or both.
  2. PASSAGES     per-passage rewrites keyed on exact text of manuscript.md, each asserted to match a stated
                  number of times (terminology of r2_style.md section 2, claims of section 3, known slips,
                  cross-references that need a decision).
  3. TERMS        listed regular-expression substitutions, each with an asserted count.
  4. FIRST USE    "the classifier" -> "the re-implemented classifier" at its first use in each section.
  5. CITATIONS    "(n)", "(n, m)", "(n-m)" -> "[@n]", "[@n; @m]" by a stated rule with listed exceptions.
  6. NUMBERING    sections, appendices, tables, figures and equations -> the S numbering.
  7. INSERTS      text written for the supplement (preamble, section heads, bridging notes), stored in final
                  form and placed last, so that no rule above touches it.
  8. CHECKS       tables and figures before and after, dangling references, old terms left.

Replacement text in PASSAGES is written with the OLD section, table and citation numbers unless it names a
"Supplementary Section S..." directly; steps 5 and 6 then renumber it with everything else.
"""
import os
import re
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "manuscript.md")
OUT = os.path.join(HERE, "supplement_r2.md")
MAP = os.path.join(HERE, "r2_supplement_map.md")

N_REFS = 124          # length of the reference list of manuscript.md


def die(msg):
    sys.exit("r2_build_supplement.py: " + msg)


# =====================================================================================================
# 1. BLOCKS
# =====================================================================================================
# A span is (start, end, drop_first): the lines from the one line that starts with `start` up to, not
# including, the one line that starts with `end`. drop_first drops the old heading line.
SPANS = OrderedDict([
    # key: (start prefix, end prefix, drop_first)
    ("2.1",   ("### 2.1 The published design", "### 2.2 Forward model", True)),
    ("2.2",   ("### 2.2 Forward model", "### 2.3 The departures", True)),
    ("2.3",   ("### 2.3 The departures", "### 2.4 Identifiability", True)),
    ("2.4",   ("### 2.4 Identifiability", "### 2.5 The two error classes", True)),
    ("2.5",   ("### 2.5 The two error classes", "### 2.6 Real JWST spectra", True)),
    ("2.6",   ("### 2.6 Real JWST spectra", "### 2.7 The routing method", True)),
    ("2.7",   ("### 2.7 The routing method", "### 2.8 Retrieval fallbacks", True)),
    ("2.8",   ("### 2.8 Retrieval fallbacks", "### 2.9 Expectations committed", True)),
    ("2.9",   ("### 2.9 Expectations committed", "### 2.10 The corrections", True)),
    ("2.10",  ("### 2.10 The corrections", "## 3. Results", True)),
    ("3.1",   ("### 3.1 Reproduction", "### 3.2 Identifiability", True)),
    ("3.2",   ("### 3.2 Identifiability", "### 3.3 The two error classes", True)),
    ("3.3",   ("### 3.3 The two error classes", "### 3.4 Real JWST spectra", True)),
    ("3.4",   ("### 3.4 Real JWST spectra", "### 3.5 A routing method", True)),
    ("3.5",   ("### 3.5 A routing method", "### 3.6 The retrieval as fallback", True)),
    ("3.6",   ("### 3.6 The retrieval as fallback", "### 3.7 A new design", True)),
    ("3.7",   ("### 3.7 A new design", "## 4. Discussion", True)),
    ("4.exp", ("**Expectations.** Of the 104", "**Limitations of the identifiability measure.**", False)),
    ("4.lim-id",   ("**Limitations of the identifiability measure.**",
                    "**Limitations of the departures and the simulations.**", False)),
    ("4.lim-dep",  ("**Limitations of the departures and the simulations.**",
                    "**Limitations of the real panel and the routing method.**", False)),
    ("4.lim-real", ("**Limitations of the real panel and the routing method.**", "**Scope.**", False)),
    ("4.scope",    ("**Scope.**", "## 5. Conclusion", False)),
    ("A",     ("## Appendix A.", "## Appendix B.", True)),
    ("B",     ("## Appendix B.", "## Appendix C.", True)),
    ("C.t1",  ("**Table C1.**", "**Table C2.**", False)),
    ("C.t2",  ("**Table C2.**", "**The clean-spectrum budget in detail.**", False)),
    ("C.budget", ("**The clean-spectrum budget in detail.**", "**Table C4.**", False)),
    ("C.t4",  ("**Table C4.**", "**A stratified margin rule.**", False)),
    ("C.strat", ("**A stratified margin rule.**", "## Appendix D.", False)),
    ("D",     ("## Appendix D.", "## Appendix E.", True)),
    ("E.intro", ("This appendix gives the detail summarised", "**The grid scores through the full conversion.**", False)),
    ("E.checks", ("**The grid scores through the full conversion.**", "**Panel construction in detail.**", False)),
    ("E.panel", ("**Panel construction in detail.**", "**The remedies.** The muting census placed", False)),
    ("E.routing", ("**The remedies.** The muting census placed",
                   "**The per-reduction design, and a test on a further 17 labels.**", False)),
    ("E.perred", ("**The per-reduction design, and a test on a further 17 labels.**",
                  "## Abbreviations and notation", False)),
    ("abbr",  ("## Abbreviations and notation", "## References", True)),
])

# Lines of manuscript.md that are not part of the supplement (main text only, or old headings).
EXCLUDED = OrderedDict([
    ("title, authors, Abstract, keywords, Section 1 and the heading of Section 2",
     ("# Separating recoverable from irrecoverable errors", "### 2.1 The published design")),
    ("heading of Section 3", ("## 3. Results", "### 3.1 Reproduction")),
    ("Section 4, heading and the six paragraphs before 'Expectations'",
     ("## 4. Discussion", "**Expectations.** Of the 104")),
    ("Section 5, Acknowledgements, Data and Code Availability", ("## 5. Conclusion", "## Appendix A.")),
    ("heading of Appendix C", ("## Appendix C.", "**Table C1.**")),
    ("heading of Appendix E", ("## Appendix E.", "This appendix gives the detail summarised")),
    ("References", ("## References", None)),
])

# The supplement: inserts (text written here, see INSERTS) and blocks, in order.
LAYOUT = [
    ("insert", "preamble"),
    ("insert", "H-S1"), ("insert", "H-S1.1"), ("block", "2.1"),
    ("insert", "H-S1.2"), ("block", "3.1"),
    ("insert", "H-S1.3"), ("block", "A"),
    ("insert", "H-S2"), ("insert", "H-S2.1"), ("block", "2.2"),
    ("insert", "H-S2.2"), ("block", "2.3"),
    ("insert", "H-S2.3"), ("block", "3.3"),
    ("insert", "H-S3"), ("insert", "H-S3.1"), ("block", "2.4"),
    ("insert", "H-S3.2"), ("block", "2.5"),
    ("insert", "H-S3.3"), ("block", "3.2"),
    ("insert", "H-S3.4"), ("block", "C.t2"),
    ("insert", "H-S3.5"), ("block", "4.lim-id"),
    ("insert", "H-S4"), ("insert", "H-S4.1"), ("block", "2.6"),
    ("insert", "H-S4.2"), ("block", "3.4"),
    ("insert", "H-S4.3"), ("block", "E.panel"),
    ("insert", "H-S5"), ("insert", "H-S5.1"), ("block", "2.7"),
    ("insert", "H-S5.2"), ("block", "3.5"),
    ("insert", "H-S5.3"), ("block", "E.intro"), ("block", "E.routing"),
    ("insert", "H-S6"), ("block", "D"),
    ("insert", "H-S7"), ("insert", "H-S7.1"), ("block", "2.8"),
    ("insert", "H-S7.2"), ("block", "3.6"),
    ("insert", "H-S7.3"), ("block", "C.budget"),
    ("insert", "H-S8"), ("insert", "H-S8.1"), ("block", "2.10"),
    ("insert", "H-S8.2"), ("block", "3.7"),
    ("insert", "H-S8.3"), ("block", "E.checks"),
    ("insert", "H-S8.4"), ("block", "E.perred"), ("block", "C.strat"),
    ("insert", "H-S9"), ("block", "B"),
    ("insert", "H-S10"), ("insert", "H-S10.1"), ("block", "2.9"),
    ("insert", "H-S10.2"), ("block", "C.t1"),
    ("insert", "H-S10.3"), ("block", "C.t4"),
    ("insert", "H-S10.4"), ("block", "4.exp"),
    ("insert", "H-S11"), ("insert", "H-S11.1"), ("block", "4.lim-dep"),
    ("insert", "H-S11.2"), ("block", "4.lim-real"),
    ("insert", "H-S11.3"), ("block", "4.scope"),
    ("insert", "H-abbr"), ("block", "abbr"),
]

# Old section number -> new subsection (used by step 6 and by the map).
SECTION_MAP = OrderedDict([
    ("2.1", "S1.1"), ("3.1", "S1.2"),
    ("2.2", "S2.1"), ("2.3", "S2.2"), ("3.3", "S2.3"),
    ("2.4", "S3.1"), ("2.5", "S3.2"), ("3.2", "S3.3"),
    ("2.6", "S4.1"), ("3.4", "S4.2"),
    ("2.7", "S5.1"), ("3.5", "S5.2"),
    ("2.8", "S7.1"), ("3.6", "S7.2"),
    ("2.10", "S8.1"), ("3.7", "S8.2"),
    ("2.9", "S10.1"),
])
# Appendices A, B and D move whole. Appendices C and E are split, so each reference to them is set in
# PASSAGES and none may reach step 6.
APPENDIX_MAP = {"A": "S1.3", "B": "S9", "D": "S6"}

# =====================================================================================================
# 7. INSERTS (final form; placed after every rule has run)
# =====================================================================================================
INSERTS = OrderedDict()
INSERTS["preamble"] = """# Supplementary Material

Supplement to the revised manuscript ([[Main: title of the revised manuscript]]).

**About this supplement.** This supplement holds the analyses, tables, figures and records of the first revision that the main text of the second revision does not carry, so that nothing is removed from the record. That material is in Sections S1 to S11. Sections S12 onwards are new in the second revision: the factorial in full, the baselines and per-molecule rates, the threshold curves and the retrieval ladder, with tables numbered on from Table S16. The abbreviations follow. Each section head of S1 to S11 gives, in parentheses, the section or appendix of the first revision from which its text comes. Tables, figures and equations keep the numbers they had in the first revision, with the prefix S: Table 13 is Table S13, Table C1 is Table SC1, Figure 6 is Figure S6 and (eq1) is (eqS1). Citations of the form [@n] refer to the reference list of the main text. A reference of the form [[Main: …]] points to material that is in the main text only.

**Terminology.** A label is confidently recoverable at level *q* if the reference retrieval gives its true class a posterior probability p_true > *q* under the stated model and prior. It is unresolved if 1 − *q* ≤ p_true ≤ *q*, and confidently misclassified if p_true < 1 − *q*. The level is *q* = 0.95 unless stated otherwise. These categories measure posterior assurance under a stated model and prior. The reference retrieval is a reference rule, not an information limit. Under a departure from the simulator (haze, deck, spots or noise), no error is classed by the clean-spectrum posterior alone: a count that uses that posterior is described as a count on labels resolved on the clean spectrum, and a count that uses the departure-aware test is described as a count on labels that test resolves. The result files and the file of recorded expectations in the repository keep the terms of the first revision. There, decidable, undecidable and misled name the three label categories, and recoverable and irrecoverable name errors on confidently recoverable and on unresolved labels.

**Names of designs and populations.** The main text uses shorter names for four things in this supplement. The four-learner vote on the broad population is its broad-population vote. The correlated and broad populations together are its combined population (23,111 spectra). The matched ensemble trained on all of the combined population is its frozen ensemble. The source models of the bootstrap are its grid models. A case is one held-out grid at one precision.

**Status of the results on real spectra.** The results on real spectra are descriptive wherever they appear in this supplement. The two scored labels of WASP-39 b were fixed after the predictions were known, and one of them rests on a judgement between published constraints. The matched ensemble was developed after the real labels were available. CO₂ was not scored on WASP-39 b, and SO₂ is outside the classifier's four labels. No subset of the real labels chosen after the scores were seen supports a headline claim.
"""

HEADS = OrderedDict([
    ("S1", "## S1. Reproduction of the published accuracies"),
    ("S1.1", "### S1.1 The published design and its re-implementation (old Section 2.1)"),
    ("S1.2", "### S1.2 Reproduction of the published accuracies (old Section 3.1)"),
    ("S1.3", "### S1.3 Published and re-implemented accuracies (old Appendix A)"),
    ("S2", "## S2. Forward model, noise, departures and the stress test in detail"),
    ("S2.1", "### S2.1 Forward model, noise and deviations (old Section 2.2)"),
    ("S2.2", "### S2.2 The departures and the stress test (old Section 2.3)"),
    ("S2.3", "### S2.3 The cost of each departure and the label categories under it (old Section 3.3)"),
    ("S3", "## S3. The reference retrieval and the label categories in detail"),
    ("S3.1", "### S3.1 The reference retrieval and when a label is resolved (old Section 2.4)"),
    ("S3.2", "### S3.2 The label categories and the classifier's errors (old Section 2.5)"),
    ("S3.3", "### S3.3 The label categories at Tier-1 precision (old Section 3.2)"),
    ("S3.4", "### S3.4 Class-conditional thresholds and sampler convergence (from old Appendix C)"),
    ("S3.5", "### S3.5 Limitations of the reference retrieval and the label categories (from old Section 4)"),
    ("S4", "## S4. Real JWST spectra: conversion, validation, labels and the label audit"),
    ("S4.1", "### S4.1 Real JWST spectra on the Ariel grid (old Section 2.6)"),
    ("S4.2", "### S4.2 What the re-implemented classifier finds on real JWST spectra and where it fails (old Section 3.4)"),
    ("S4.3", "### S4.3 Panel construction, the label audit and the missed present labels (from old Appendix E)"),
    ("S5", "## S5. The routing method and its independent test"),
    ("S5.1", "### S5.1 The routing method: flags, remedies and how they were scored (old Section 2.7)"),
    ("S5.2", "### S5.2 The routing method on its panel and on new planets (old Section 3.5)"),
    ("S5.3", "### S5.3 The routing method in detail (from old Appendix E)"),
    ("S6", "## S6. The flags and decline rules in detail (old Appendix D)"),
    ("S7", "## S7. Retrieval fallbacks and the selection simulation in detail"),
    ("S7.1", "### S7.1 Retrieval fallbacks and the selection simulation (old Section 2.8)"),
    ("S7.2", "### S7.2 The retrieval as fallback, against the existing methods (old Section 3.6)"),
    ("S7.3", "### S7.3 The clean-spectrum budget and the fallbacks on noisy realisations (from old Appendix C)"),
    ("S8", "## S8. The matched ensemble: development, held-out grids, checks, real labels, Ariel coverage"),
    ("S8.1", "### S8.1 The corrections, and the matched ensemble: design, development and tests (old Section 2.10)"),
    ("S8.2", "### S8.2 The matched ensemble on held-out grids, real labels and at Ariel coverage (old Section 3.7)"),
    ("S8.3", "### S8.3 Checks on the grid scores, the retrieval comparison and the label sets (from old Appendix E)"),
    ("S8.4", "### S8.4 The per-reduction design, the 17 further labels and a stratified margin rule (from old Appendices E and C)"),
    ("S9", "## S9. A second classifier (old Appendix B)"),
    ("S10", "## S10. Recorded expectations, audit records, and what was fixed before what"),
    ("S10.1", "### S10.1 Which runs had recorded expectations (old Section 2.9)"),
    ("S10.2", "### S10.2 The recorded expectations and their outcomes (from old Appendix C)"),
    ("S10.3", "### S10.3 What was fixed before what on the real panel (from old Appendix C)"),
    ("S10.4", "### S10.4 The outcome of the recorded expectations (from old Section 4)"),
    ("S11", "## S11. Remaining limitations and scope"),
    ("S11.1", "### S11.1 Limitations of the departures and the simulations (from old Section 4)"),
    ("S11.2", "### S11.2 Limitations of the real panel and the routing method (from old Section 4)"),
    ("S11.3", "### S11.3 Scope (from old Section 4)"),
    ("abbr", "## Abbreviations and notation"),
])
for _k, _v in HEADS.items():
    INSERTS["H-" + _k] = _v + "\n"

# Bridging notes under some heads (final form).
INSERTS["H-S3.5"] += """
The retrieval-related limitations of the first revision's Discussion follow. The other limitations are in Supplementary Section S11.
"""
INSERTS["H-S8.3"] += """
These checks were run after the held-out grids had been scored. Supplementary Section S8.2 summarises them.
"""
INSERTS["H-S11"] += """
The paragraphs on limitations and scope of the first revision's Discussion follow. Those on the reference retrieval and the label categories are in Supplementary Section S3.5. The results on real spectra are descriptive throughout (Supplementary Sections S4.2 and S8.2).
"""

# =====================================================================================================
# 2. PASSAGES: (id, group, old text, new text, expected count)
# group: T terminology (R1), D departures (R9), C claims (style sheet section 3), X cross-reference,
#        K known slip, E expectations wording (R11), F citation form, S structure
# =====================================================================================================
P = []


def p(group, old, new, n=1):
    P.append((group, old, new, n))


# ---------------------------------------------------------------- S1 (2.1, 3.1, Appendix A)
# (no per-passage rewrite; see PROTECT for the consortium study's own section and figure numbers)

# ---------------------------------------------------------------- S2 (2.2, 2.3, 3.3)
p("X", "The photometric and NIRSpec channels were not checked (Section 4).",
  "The photometric and NIRSpec channels were not checked (Supplementary Section S11.1).")
p("F", '("learner-spread"; 69)', '("learner-spread") (69)')
p("F", '("k-NN distance"; 71)', '("k-NN distance") (71)')
p("X", "A held-out check is reported in Section 4.",
  "A held-out check is reported in Supplementary Section S11.1.")
p("D", "This subsection asks which part of each departure's cost the spectra could have spared the classifier; the two error classes answer it.",
  "This subsection reports the cost of each departure to the re-implemented classifier and, with the departure included in the reference test at its true strength, how the errors divide between labels that test resolves and labels it does not.")
p("D", "With the departure in the counterfactual model, haze and spots left the labels about as decidable as on clean spectra, whereas a high deck did not (Figure 3a; Table 7). The column-filling haze made water a little less decidable, since its bands lie under the near-infrared slope the haze adds. It made CO₂ more decidable.",
  "With the departure in the counterfactual model at its true strength, the Δχ² test resolved about as many labels under haze and spots as on clean spectra, and fewer under a high deck (Figure 3a; Table 7). Under the column-filling haze slightly fewer water labels were resolved, since water's bands lie under the near-infrared slope the haze adds, and more CO₂ labels were resolved.")
p("D", "held at their true coverage and temperature, the decidable fractions moved by 0.5 to 2.5 points.",
  "held at their true coverage and temperature, the resolved fractions moved by 0.5 to 2.5 points.")
p("D", "With this deck held at its true pressure, the loss of decidability fell almost entirely on absent labels. Decidable H₂O absent labels fell from 226 to 93 of 591, and present ones from 194 to 173 of 364.",
  "With this deck held at its true pressure, the loss of resolved labels fell almost entirely on absent labels. Resolved H₂O absent labels fell from 226 to 93 of 591, and present ones from 194 to 173 of 364.")
p("D", "**Table 7.** Error classes of the classifier under each departure (threshold 10⁻⁴; mean over the four learners), from the departure-aware Δχ² test at the calibrated thresholds; the same five quantities for every departure. Binomial standard errors are below 1.7 points on the fractions of labels and below 4 points on the recoverable shares. \"Introduced\" errors are those the learner does not make on the clean spectrum. The clean row gives the recoverable share by the Δχ² test and, in parentheses, by the posterior (Section 3.2). The test with these pooled thresholds credits more errors as recoverable than the posterior does, so the departure rows are to be read against the test's own clean row; the shares under class-conditional thresholds are given in the text.",
  "**Table 7.** Label categories of the re-implemented classifier's errors under each departure (threshold 10⁻⁴; mean over the four learners), from the departure-aware Δχ² test at the calibrated thresholds, with the departure held at its true strength; the same five quantities for every departure. Under a departure a label counts as resolved when that test resolves it, not when the clean-spectrum posterior does. Binomial standard errors are below 1.7 points on the fractions of labels and below 4 points on the error shares. \"Introduced\" errors are those the learner does not make on the clean spectrum. The clean row gives the share of errors on confidently recoverable labels by the Δχ² test and, in parentheses, by the posterior (Section 3.2). The test with these pooled thresholds places more errors on resolved labels than the posterior does, so the departure rows are to be read against the test's own clean row; the shares under class-conditional thresholds are given in the text.")
p("D", "By the pooled thresholds, the errors the haze introduced were four fifths recoverable for CH₄, CO₂ and NH₃ and two thirds recoverable for H₂O (Table 7). The haze did not take the methane out of the spectrum. Instead, it took the classifier's recall of decidable present CH₄ labels from 83 % to 14 %. The spots acted in the same way at lower amplitude. They cost half to two thirds of that recall while leaving the labels as decidable as before. The deck sat between haze and noise. Its introduced errors were four fifths recoverable on CH₄ and NH₃, whose bands sit high, and only half on H₂O and CO₂. Of the labels that the clean spectrum could decide, the deck made a third of the H₂O labels and a tenth of the CO₂ labels undecidable. The classifier's errors on those labels are irrecoverable. Under threefold noise the undecidable fraction roughly doubled. The introduced errors were then mostly irrecoverable, except on CH₄, where 56 % were recoverable. The pooled thresholds credit present-label errors too readily: on clean spectra they class 50 % of CH₄ errors as recoverable where the posterior classes 25 %. With thresholds calibrated separately for each class, the test agreed with the posterior on 83-89 % of the classifier's errors, against 71-85 % pooled, and the recoverable shares fell (Table C2). The ordering was unchanged and sharper: every aerosol cell exceeded the noise cell of the same gas by at least 20 points, the noise errors were mostly irrecoverable on every gas, and the majority of aerosol errors was recoverable for CH₄ and NH₃ and about half for H₂O and CO₂. Both caveats apply here. The departure's strength is held at its true value (Section 2.4), and the recoverable shares are upper bounds (Section 2.5; Section 4).",
  "By the pooled thresholds, four fifths of the errors the haze introduced for CH₄, CO₂ and NH₃, and two thirds of those for H₂O, lay on labels the departure-aware test resolves (Table 7). With the haze's strength known, the test still resolved the methane labels. The classifier's recall on the present CH₄ labels the test resolves nevertheless fell from 83 % to 14 %. The spots acted in the same way at lower amplitude. They cost half to two thirds of that recall while the test resolved as many labels as before. The deck sat between haze and noise. Four fifths of its introduced errors on CH₄ and NH₃, whose bands sit high, lay on labels the test resolves, and only half of those on H₂O and CO₂. Of the labels resolved on the clean spectrum, a third of the H₂O labels and a tenth of the CO₂ labels were unresolved under the deck. The classifier's errors on those labels are errors on unresolved labels. Under threefold noise the unresolved fraction roughly doubled. Most of the introduced errors then lay on unresolved labels, except on CH₄, where 56 % lay on labels the test resolves. The pooled thresholds place present-label errors on resolved labels too readily: on clean spectra they place 50 % of CH₄ errors on confidently recoverable labels where the posterior places 25 %. With thresholds calibrated separately for each class, the test agreed with the posterior on 83-89 % of the classifier's errors, against 71-85 % pooled, and the shares on resolved labels fell (Table C2). The ordering was unchanged and sharper: every aerosol cell exceeded the noise cell of the same gas by at least 20 points, most noise errors lay on unresolved labels for every gas, and the majority of aerosol errors lay on labels the test resolves for CH₄ and NH₃ and about half for H₂O and CO₂. Three caveats apply here. The departure's strength is held at its true value (Section 2.4), which a mission would not know. The shares on resolved labels are upper bounds (Section 2.5; Supplementary Section S3.5). None of these shares classes an error by the clean-spectrum posterior.")
p("D", "**Figure 3.** The two error classes. (a) Fraction of labels decidable at Tier-1 precision by the calibrated Δχ² test,",
  "**Figure 3.** The label categories under each departure. (a) Fraction of labels resolved at Tier-1 precision by the calibrated Δχ² test,")
p("D", "(b) Share of errors recoverable by the same test: all errors on clean spectra,",
  "(b) Share of errors on labels the same test resolves: all errors on clean spectra,")

# ---------------------------------------------------------------- S3 (2.4, 2.5, 3.2, C2, limitations)
p("T", "This section defines when a spectrum decides a label and describes the two tests used to measure it: a cheap fitting test and a full retrieval. Consider planet *i* with true parameters θ and molecule *X*. The label \"X > 10⁻⁴\" is called decidable at precision σ when the spectrum gives the true class a posterior probability above 0.95 under a stated population and forward model. This is a measure of posterior assurance: it says how confidently the spectrum, read under that prior, settles the label, not that every opposite-label atmosphere has been excluded. A cheap fitting test approximates it:",
  "This section defines when a label is resolved at level *q* under a stated model and prior, and describes the two tests used to measure it: a cheap fitting test and a full retrieval, the reference retrieval. Consider planet *i* with true parameters θ and molecule *X*. The label \"X > 10⁻⁴\" is called confidently recoverable at precision σ and level *q* when the spectrum gives the true class a posterior probability p_true above *q* under a stated population and forward model. It is unresolved when 1 − *q* ≤ p_true ≤ *q* and confidently misclassified when p_true < 1 − *q*. The level is *q* = 0.95 unless stated otherwise. This is a measure of posterior assurance under that model and prior. It is not an information limit, and it does not say that every opposite-label atmosphere has been excluded. The prevalence of the three categories as a continuous function of *q* is given in [[Main: threshold curves for each population and prior]]. A cheap fitting test approximates the posterior criterion:")
p("T", "If the search misses the minimum, Δχ² is inflated and decidability overstated.",
  "If the search misses the minimum, Δχ² is inflated and the resolved share overstated.")
p("T", "They are also reported with decidability defined by a Bayes factor above 19 relative to the prior odds,",
  "They are also reported with a label counted as resolved when its Bayes factor exceeds 19 relative to the prior odds,")
p("T", "\"Undecidable\" therefore means not decided at the 0.95 level under this prior and this forward model. A chemically informed model or a narrower prior could decide some of these labels, and a free radius could make others undecidable.",
  "\"Unresolved\" therefore means not resolved at the 0.95 level under this prior and this forward model. A chemically informed model or a narrower prior could resolve some of these labels, and a free radius could leave others unresolved.")
p("T", "Each classifier error was assigned a class according to the decidability of its label on the same spectrum. On clean spectra a label is decidable if p_true > 0.95, undecidable if 0.05 ≤ p_true ≤ 0.95 and misled if p_true < 0.05. A misled label is thus one on which the retrieval strongly favours the wrong class. An error is called recoverable if its label is decidable and irrecoverable if its label is undecidable or misled. An irrecoverable error is one on which the spectrum, read under this prior, gives no confident answer; a better classifier can still lean the right way on such a label, as Section 3.2 shows, but cannot settle it. Misled labels are one in 3,820 on clean spectra (Section 3.2). In practice, therefore, irrecoverable errors are errors on undecidable labels. Under a departure, the class follows from the departure-aware Δχ² at the threshold calibrated on clean spectra. The departure changes the parameter degeneracies, so the calibration need not carry over; the departure rows are therefore likelihood-based diagnostics, read against the test's own clean row, rather than extensions of the posterior-defined classes.",
  "Each error of the classifier was assigned the category of its label on the same spectrum. On clean spectra a label is confidently recoverable if p_true > 0.95, unresolved if 0.05 ≤ p_true ≤ 0.95 and confidently misclassified if p_true < 0.05. A confidently misclassified label is thus one on which the retrieval strongly favours the wrong class. An error is counted as an error on a confidently recoverable label, on an unresolved label or on a confidently misclassified label accordingly. On an unresolved label the spectrum, read under this prior, gives no confident answer; a better classifier can still lean the right way on such a label, as Section 3.2 shows, but the label stays unresolved at that level. The categories do not divide the errors into those a better design can and cannot remove: a posterior of 0.94 for the true class and one of 0.50 both count as unresolved. Confidently misclassified labels are one in 3,820 on clean spectra (Section 3.2). In practice, therefore, the errors that are not on confidently recoverable labels are errors on unresolved labels. Under a departure, the category follows from the departure-aware Δχ² at the threshold calibrated on clean spectra. The departure changes the parameter degeneracies, so the calibration need not carry over; the departure rows are therefore likelihood-based diagnostics, read against the test's own clean row, rather than extensions of the posterior-defined categories. An error under a departure is never classed by the clean-spectrum posterior alone, because the departure may remove information the clean spectrum carried. Where a count uses that posterior, it is described as a count on labels resolved on the clean spectrum.")
p("T", "Some errors arise from an unlucky noise draw on a decidable label. Such an error is counted as recoverable, although a retrieval of that noisy realisation may not recover it. The recoverable shares are therefore upper bounds, and Section 3.2 measures the gap.",
  "Some errors arise from an unlucky noise draw on a confidently recoverable label. Such an error is counted on a confidently recoverable label, although a retrieval of that noisy realisation may not resolve it. The shares of errors on confidently recoverable labels are therefore upper bounds, and Section 3.2 measures the gap.")
p("T", "The prevalence of each class is the fraction of the classifier's errors in it. The expectation recorded before the runs was that haze errors would be mostly recoverable and noise errors mostly irrecoverable (Appendix C).",
  "The prevalence of each category is the fraction of the classifier's errors in it. The expectation recorded before the runs was that haze errors would lie mostly on labels the departure-aware test resolves and noise errors mostly on unresolved labels (Table C1, row B4).")
p("T", "Section 3.4 also reports a weaker, operational sense of recoverable: another learner reading the same spectrum finds the label.",
  "Section 3.4 also reports a weaker, operational category: an error is called repairable in the operational sense if another learner reading the same spectrum finds the label.")
p("C", "**Table 4.** Prevalence of undecidable labels on the 955 POP-I planets at Tier-1 precision, from the posterior of the retrieval of every noise-free spectrum (Section 2.4), with the retrieval's accuracy (the ceiling the spectra allow under its prior) and the classifier's clean accuracy on the same 955 spectra. The classifier's accuracy comes from the evaluation of Appendix E,",
  "**Table 4.** Prevalence of unresolved labels on the 955 POP-I planets at Tier-1 precision, from the posterior of the retrieval of every noise-free spectrum (Section 2.4), with the retrieval's accuracy (a reference under its model and prior, not an information limit) and the classifier's clean accuracy on the same 955 spectra. The rows count the labels with p_true below the stated level; one of the 3,820 labels is confidently misclassified (p_true < 0.05), so the rows give the unresolved prevalence to within that label. The prevalence as a continuous function of the level is in [[Main: threshold curves for each population and prior]]. The classifier's accuracy comes from the evaluation of Table E8,")
p("T", "This subsection asks what share of labels the spectra can settle at Tier-1 precision, and where the classifier's errors fall relative to them.",
  "This subsection reports what share of labels is resolved at the 0.95 level under the stated model and prior at Tier-1 precision, and where the classifier's errors fall relative to them.")
p("T", "Decidability was set first by that distance and second by the planet's noise.",
  "Whether a label was resolved depended first on that distance and second on the planet's noise.")
p("T", "The priors agreed on decidability for 92-95 % of labels, and no label was misled under either.",
  "The priors agreed on whether a label was resolved for 92-95 % of labels, and no label was confidently misclassified under either.")
p("T", "On this population, more of the re-implemented classifier's errors were recoverable: 56 % fell on undecidable labels,",
  "On this population, more of the re-implemented classifier's errors lay on confidently recoverable labels: 56 % fell on unresolved labels,")
p("E", "This run had no committed expectation for the prevalence, but it had one for the split.",
  "This run had no recorded expectation for the prevalence, but it had one for the split.")
p("T", "Only 19-25 % fell on labels the spectrum decides, and effectively none on a label the spectrum decides the other way. This split depended on the 0.95 level. The decided share was 38 % at 0.84, and 74 % at 0.5, where the posterior merely leans to the right answer. An undecidable label is unsettled, not uninformative.",
  "Only 19-25 % fell on confidently recoverable labels, and effectively none on a confidently misclassified label. This split depended on the 0.95 level. The share on confidently recoverable labels was 38 % at 0.84, and 74 % at 0.5, where the posterior merely leans to the right answer. An unresolved label is not an uninformative one.")
p("T", "It shows that a sizeable share of the error on unsettled labels can be removed.",
  "It shows that a sizeable share of the error on unresolved labels can be removed.")
p("T", "The decidable fractions changed by at most 6 points, while 5-11 % of labels lost decidability and 5-12 % gained it.",
  "The confidently recoverable fractions changed by at most 6 points, while 5.5-11 % of labels ceased to be confidently recoverable and 4.5-12.5 % became so.")
p("T", "Of these, 18.5 % were recoverable by the noise-free posterior and 14.9 % were decidable by the noisy one.",
  "Of these, 18.5 % lay on labels confidently recoverable by the noise-free posterior and 14.9 % on labels confidently recoverable by the noisy one.")
p("T", "The recoverable share defined by the noise-free posterior is therefore an upper bound.",
  "The share of errors on confidently recoverable labels, as defined by the noise-free posterior, is therefore an upper bound.")
p("T", "This is about the 1 % rate at which a calibrated posterior is confidently wrong on data.",
  "This is about the 1 % rate at which a calibrated posterior confidently misclassifies a label on data.")
p("D", "beside the pooled thresholds of Table 7: thresholds, the recoverable share of the classifier's clean errors by each calibration and by the posterior, the test's agreement with the posterior on the error subset, and the introduced errors recoverable under each departure",
  "beside the pooled thresholds of Table 7: thresholds, the share of the classifier's clean errors on confidently recoverable labels by each calibration and by the posterior, the test's agreement with the posterior on the error subset, and the share of introduced errors on labels the departure-aware test resolves under each departure")
p("T", "| Clean errors recoverable: pooled / class-conditional / posterior |",
  "| Clean errors on confidently recoverable labels: pooled / class-conditional / posterior |")
p("D", "| Haze: introduced errors recoverable, pooled / class-conditional |",
  "| Haze: introduced errors on labels the test resolves, pooled / class-conditional |")
p("T", "Ten labels (5 %) changed decidability at 0.95 under the seed, five each way, and seven under the live points, three to decidable and four from it; the undecidable fraction was 38.5 % in both seed runs, and 71 labels were undecided at 400 live points against 70 at 100.",
  "Ten labels (5 %) moved between confidently recoverable and unresolved at 0.95 under the seed, five each way, and seven under the live points, three becoming confidently recoverable and four ceasing to be; the unresolved fraction was 38.5 % in both seed runs, and 71 labels were unresolved at 400 live points against 70 at 100.")
p("C", "**Limitations of the identifiability measure.** Every retrieval-based number in Sections 3.2, 3.3 and 3.6, and the error classes of Section 3.7, comes from the noise-free spectrum with the Tier-1 σ in the likelihood. Decidability is therefore that of a spectrum without noise, and the recoverable shares are upper bounds.",
  "**Limitations of the reference retrieval and the label categories.** The reference retrieval is a reference rule under a stated model and prior, not an information limit. Every retrieval-based number in Sections 3.2, 3.3 and 3.6, and the label categories of Section 3.7, comes from the noise-free spectrum with the Tier-1 σ in the likelihood. The categories are therefore those of a spectrum without noise, and the shares of errors on confidently recoverable labels are upper bounds.")
p("T", "under departures the test's classes are diagnostics (Section 2.5).",
  "under departures the test's categories are diagnostics (Section 2.5).")
p("T", "They also rest on the Δχ² test, which on clean spectra credits more errors as recoverable than the posterior does.",
  "They also rest on the Δχ² test, which on clean spectra places more errors on confidently recoverable labels than the posterior does.")
p("T", "They moved no label across 0.5 and changed decidability for at most 5 % of labels.",
  "They moved no label across 0.5 and changed the category of at most 5 % of labels.")

# ---------------------------------------------------------------- S4 (2.6, 3.4, E panel)
p("X", "they share one offset and were fitted as a single mode (Appendix E). A mode that overlapped",
  "they share one offset and were fitted as a single mode (Supplementary Section S4.3). A mode that overlapped")
p("X", "No stellar-contamination correction was applied beyond each source paper's own (Section 4).",
  "No stellar-contamination correction was applied beyond each source paper's own (Supplementary Section S11.2).")
p("X", "with a sensitivity matrix of 24 configurations (Appendix E).",
  "with a sensitivity matrix of 24 configurations (Supplementary Section S4.3).")
p("K", "No free retrieval prints a CH₄ limit. The CH₄ label therefore rests on the 3σ limit of 5 × 10⁻⁶ from the equilibrium models of Rustamkulov et al. (29).",
  "No free retrieval prints a CH₄ limit, with one exception: Niraula et al. [@NEW: Niraula 2023] print a CH₄ abundance of 10⁻⁵·⁵⁵, below the threshold. The CH₄ label rests on the 3σ limit of 5 × 10⁻⁶ from the equilibrium models of Rustamkulov et al. (29).")
p("K", "They are GJ 1214 b's CH₄ and CO₂ (2.0 and 2.4σ alone, 3.3σ jointly) and TOI-732 c's CH₄",
  "They are GJ 1214 b's CH₄ and CO₂ (2.0 and 2.4σ alone; for the two gases jointly against a flat line, the source (86) gives 3.3 and 3.6σ for its two reductions in its abstract and 3.3 and 3.8σ in its text) and TOI-732 c's CH₄")
p("X", "These two labels were withdrawn after the verdicts were known (Appendix E).",
  "These two labels were withdrawn after the verdicts were known (Supplementary Section S4.3).")
p("X", "(`results/jwst_panel/label_sources.csv`; counts in Appendix E).",
  "(`results/jwst_panel/label_sources.csv`; counts in Supplementary Section S4.3).")
p("X", "(59 labels; `label_sensitivity.py`, Appendix E).",
  "(59 labels; `label_sensitivity.py`, Supplementary Section S5.3).")
p("C", "This section answers the second question of Section 1. It reads real JWST spectra, converted to the classifier's input as described in Section 2.6, first for WASP-39 b and then for the panel.",
  "This section reports how the re-implemented classifier behaves on real JWST spectra ([[Main: real spectra and the reference retrieval]]). The spectra were converted to the classifier's input as described in Section 2.6. WASP-39 b is read first and then the panel. The results are descriptive. WASP-39 b's two scored labels were fixed after the predictions were known, and its H₂O label rests on a judgement between published constraints. CO₂ was not scored on WASP-39 b, and SO₂ is outside the classifier's four labels.")
p("T", "the classifier agreed with the published composition (24, 25, 29, 30, 78) on every label the literature decides.",
  "the classifier agreed with the published composition (24, 25, 29, 30, 78) on every label the literature fixes.")
p("C", "Under the training prior at the Tier-1 σ, the retrieval decided CH₄ absent. It gave H₂O a p_true of 0.0006, although three of the four learners called H₂O present.",
  "Under the training prior at the Tier-1 σ, the reference retrieval placed CH₄ confidently in the absent class. It gave H₂O a p_true of 0.0006, a confident misclassification under its model and prior, although three of the four learners called H₂O present. The origin of that misclassification is examined in [[Main: relaxing the reference retrieval's assumptions on WASP-39 b]].")
p("T", "After the two withdrawals of Section 2.6, the literature decides 64 labels over the 26 reductions: 38 absent and 26 present.",
  "After the two withdrawals of Section 2.6, the literature fixes 64 labels over the 26 reductions: 38 absent and 26 present.")
p("T", "Bins with no data are filled flat, and that alone misled the re-implemented classifier.",
  "Bins with no data are filled flat, and that alone made the re-implemented classifier miss present labels.")
p("T", "In the operational sense of Section 2.5, these errors are recoverable.",
  "In the operational sense of Section 2.5, these errors are repairable.")
p("F", "the largest water feature of the set, 88)", "the largest water feature of the set [@91])")
p("X", "Aerosol training recovered five of the shape losses (Appendix E).",
  "Aerosol training recovered five of the shape losses (Supplementary Section S5.3).")
p("C", "HIP 67522 b's false CO₂, on which no flag fires, is not explained by these tests (Appendix E).",
  "HIP 67522 b's false CO₂, on which no flag fires, is not explained by these tests (Supplementary Section S4.3).\n\n**How far the causes are established.** The statements of this subsection differ in strength. Two are demonstrated mechanisms. In simulation the haze failure enters through the three optical points, as the transplant experiments show (Supplementary Section S2.3). On the real panel the coverage mask alone accounts for eleven missed present labels, which are missed on the clear twin read through the same mask. One statement is an association: ten of the twelve giants are muted beyond the most muted atmosphere the training prior allows at their published composition, and the re-implemented classifier misses most present labels on the panel. That muting causes those misses is a plausible explanation and not an established cause. Incomplete wavelength coverage, published abundances above the training range (fifteen of the 24 present labels with a twin; Supplementary Section S11.2) and misspecification of the forward model also contribute. The controls used here do not separate these causes: the twins share the training physics (Supplementary Section S4.1), and the scaled-twin test shows that the real spectra differ from their twins in shape as well as in size.")
p("T", "No present label was decided right, and the highest p_true of any present label was 0.37.",
  "No present label was confidently recoverable, and the highest p_true of any present label was 0.37.")
p("C", "By the posterior definition of Section 2.5 under this prior, one of the classifier's 16 wrong labels is recoverable (HIP 67522 b's CO₂), 6 are undecidable and 9 are misled. The retrieval does not contradict the labels. Those come from richer models at JWST precision, with free radii, patchy clouds and abundances the training grid does not reach (Section 4). The retrieval bears on why the classifier missed these labels, but does not settle the cause.",
  "By the posterior definition of Section 2.5 under this prior, one of the classifier's 16 wrong labels is confidently recoverable (HIP 67522 b's CO₂), 6 are unresolved and 9 are confidently misclassified. The retrieval does not contradict the labels. Those come from richer models at JWST precision, with free radii, patchy clouds and abundances the training grid does not reach (Supplementary Section S11.2). A confident misclassification is a statement about the retrieval's model and prior, which are those of the training grid. The retrieval bears on why the classifier missed these labels, but does not establish the cause; whether the misclassifications come from the model, the prior or the data is examined in [[Main: relaxing the reference retrieval's assumptions]].")
p("T", "**Table 9.** The real panel retrieved under the training prior: labels decided right (p_true > 0.95), undecided, and decided wrong (p_true < 0.05),",
  "**Table 9.** The real panel retrieved under the training prior: labels confidently recoverable (p_true > 0.95), unresolved, and confidently misclassified (p_true < 0.05),")
p("T", "| Present: right / undecided / wrong | Absent: right / undecided / wrong |",
  "| Present: confidently recoverable / unresolved / confidently misclassified | Absent: confidently recoverable / unresolved / confidently misclassified |")

# ---------------------------------------------------------------- S5 (2.7, 3.5, E routing)
p("C", "The routing method was the first answer to the third question of Section 1.",
  "The routing method was the first attempt at a diagnostic that recognises when the re-implemented classifier is unreliable ([[Main: the diagnostic objective and how far it was met]]).")
p("T", "On the real panel, the score covers all 64 labels the literature decides.",
  "On the real panel, the score covers all 64 labels the literature fixes.")
p("X", "The rule, its code and six expectations (Appendix C, rows H1-H6) were committed before",
  "The rule, its code and six expectations (Table C1, rows H1-H6) were committed to the repository before")
p("C", "It addresses only those misses of Section 3.4 that another input or training population can find, which are recoverable in the operational sense of Section 2.5. It neither recognises nor withholds labels the spectrum does not decide; these stay undecided (Section 3.6). Its rule is in Section 2.7.",
  "It addresses only those misses of Section 3.4 that another input or training population can find, which are repairable in the operational sense of Section 2.5. It neither recognises nor withholds unresolved labels; these stay unresolved (Section 3.6). Its rule is in Section 2.7. The routing method failed its independent test, and the diagnostic objective of the study was only partly achieved: declining on the matched ensemble's confidence adds little (Section 3.7), and the optical-excess flag does not beat the Mahalanobis rule in the retrieval-budget experiment (Section 3.6).")
p("C", "the routing method scored 52.0 of 64 at JWST precision, with none withheld. That is 8.5 labels above the re-implemented classifier.",
  "the routing method scored 52.0 of 64 at JWST precision, with none withheld. That is 8.5 labels above the re-implemented classifier; calling every label absent scores 38 (Table E7).")
p("D", "removed mostly recoverable errors, as classed by the clean-spectrum posterior. Under the column-filling haze, it removed 315 of the re-implemented classifier's 675 recoverable errors and 71 of its 719 undecidable ones. The remedies, the two flags, every design's scores and the selection results are in Appendix E.",
  "removed mostly errors on labels resolved on the clean spectrum. Under the column-filling haze, it removed 315 of the re-implemented classifier's 675 errors on labels resolved on the clean spectrum and 71 of its 719 errors on labels unresolved there. These counts use the clean-spectrum posterior and ignore information the haze removes. The remedies, the two flags, every design's scores and the selection results are in Supplementary Section S5.3.")
p("X", "among them the positive gain (Appendix C, rows H1-H6).",
  "among them the positive gain (Table C1, rows H1-H6).")
p("S", "This appendix gives the detail summarised in Section 3.5: the present labels the re-implemented classifier missed on the panel, the remedies, the two flags, every design's scores on the panel and in simulation, and the selection.",
  "This subsection gives the detail summarised in Section 3.5: the remedies, the two flags, every design's scores on the panel and in simulation, and the selection. The present labels the re-implemented classifier missed on the panel are in Supplementary Section S4.3. The checks on the matched ensemble's grid scores are in Supplementary Section S8.3.")
p("D", "Classed by the clean-spectrum posterior, retraining's gain was mostly the removal of recoverable errors: under the column-filling haze the haze+deck-retrained design removed 315 of the re-implemented classifier's 675 recoverable errors (mean over the four learners, summed over molecules) and 71 of its 719 undecidable ones. On clean spectra it added 31 recoverable errors, under twofold noise it moved nothing, and the undecidable count stayed at 560-730 in every case for both designs.",
  "Classed by the clean-spectrum posterior, which ignores information a departure removes, retraining's gain was mostly the removal of errors on labels resolved on the clean spectrum: under the column-filling haze the haze+deck-retrained design removed 315 of the re-implemented classifier's 675 such errors (mean over the four learners, summed over molecules) and 71 of its 719 errors on labels unresolved on the clean spectrum. On clean spectra it added 31 errors on confidently recoverable labels, under twofold noise it moved nothing, and the count on labels unresolved on the clean spectrum stayed at 560-730 in every case for both designs.")

# ---------------------------------------------------------------- S6 (Appendix D)
p("X", "both are used because they fire on different real reductions (Appendix E).",
  "both are used because they fire on different real reductions (Supplementary Section S5.3).")
p("X", "were committed before they were computed (Appendix C, rows F1-F3)",
  "were committed before they were computed (Table C1, rows F1-F3)")

# ---------------------------------------------------------------- S7 (2.8, 3.6, C budget)
p("T", "The third is the retrieval's own undecidability, the unattainable best ordering.",
  "The third is the ordering by the retrieval's own unresolved labels, the unattainable best ordering.")
p("X", "Section 3.6 and Appendix C measure this difference on the 200-planet subsample.",
  "Supplementary Sections S7.2 and S7.3 measure this difference on the 200-planet subsample.")
p("E", "Expectations for this test were committed after a pilot and before any population result (Appendix C).",
  "Expectations for this test were recorded after a pilot and before any population result (Table C1, rows M1-M5).")
p("C", "This section tests the existing methods of the third question (Section 1) in simulation.",
  "This section tests the existing methods in simulation ([[Main: consequences for target selection]]).")
p("D", "Figure 3c compares the two retrievals. The haze removed nothing the labels needed; the clear-model retrieval's near-zero recall came from its model.",
  "Figure 3c compares the two retrievals. On the same hazed spectra the free-haze retrieval found 222 of those 224 labels, so the clear-model retrieval's near-zero recall came from its model. A quarter of the labels were no longer confidently recoverable once the haze density had to be fitted.")
p("X", "and left the clear-model retrieval's where its model had put them (Appendix C).",
  "and left the clear-model retrieval's where its model had put them (Supplementary Section S7.3).")
p("T", "They sent the retrieval to the undecidable labels, where it reads the right way on 81-86 % of them but where, at 60 % slots, the decided-present and undecidable planets largely fit the queue already, so a better ranking there moves few targets across the cut.",
  "They sent the retrieval to the unresolved labels, where it reads the right way on 81-86 % of them but where, at 60 % slots, the planets with a confidently recoverable present label and those with an unresolved label largely fit the queue already, so a better ranking there moves few targets across the cut.")
p("C", "An ordering by the measured Δχ², the ceiling of any such recogniser, saved only about four of 359 CH₄ targets at a 20 % budget.",
  "An ordering by the measured Δχ², the best ordering such a recogniser could reach, saved only about four of 359 CH₄ targets at a 20 % budget.")
p("X", "The full comparison is in Appendix C.", "The full comparison is in Supplementary Section S7.3.")
p("S", "The calibrated thresholds are used everywhere below.",
  "The calibrated thresholds are used throughout this supplement.")
p("C", "by the Mahalanobis rule, it held 73 and 7 %.",
  "by the Mahalanobis rule, it held 73 and 7 %. In targets lost, however, the optical-excess flag did not beat the Mahalanobis rule: each lost 13 CH₄ targets at a 20 % budget (Table 12).")
p("C", "The limit on the routed pipeline was therefore the budget, not the fallback.",
  "The routed pipeline was therefore constrained by its budget, not by its fallback.")
p("E", "Of the expectations committed after the pilot, three were met in full and two in part (Table C1).",
  "Of the expectations recorded after the pilot, three were met in full and two in part (Table C1).")
p("X", "Its top 20 % held 60 % of hazed and 10 % of clean planets (other rules in Appendix E).",
  "Its top 20 % held 60 % of hazed and 10 % of clean planets (other rules in Supplementary Section S5.3).")
p("T", "but at 60 % slots the decided-present and undecidable planets largely fit the queue already (below),",
  "but at 60 % slots the planets with a confidently recoverable present label and those with an unresolved label largely fit the queue already (below),")
p("T", "The retrieval paid off on the planets the classifier was confidently wrong about, which no rule found.",
  "The retrieval paid off on the planets on which the classifier was wrong with high confidence, which no rule found.")
p("T", "Predicted from bulk features, decidability reached an AUROC of only 0.61-0.66 for undecidable labels (0.47-0.63 for separating the error classes).",
  "The predicted posterior assurance, a regressor on bulk features, reached an AUROC of only 0.61-0.66 for unresolved labels (0.47-0.63 for separating errors on confidently recoverable labels from errors on unresolved labels).")
p("C", "The ceiling of any such recogniser is the measured Δχ² ordering (Table C3),",
  "The best ordering such a recogniser could reach is the measured Δχ² ordering (Table C3),")
p("T", "for CH₄ the 224 planets decided present and the 310 with undecidable labels fit the 573 Tier-2 slots,",
  "for CH₄ the 224 planets with a confidently recoverable present label and the 310 with unresolved labels fit the 573 Tier-2 slots,")
p("T", "the retrieval's own undecidability and the measured Δχ², which starts from the true parameters, are not attainable).",
  "the ordering by the retrieval's own unresolved labels and the measured Δχ², which starts from the true parameters, are not attainable).")
p("T", "| Retrieval's own undecidability (unattainable) |", "| Retrieval's own unresolved labels (unattainable) |")
p("T", "decidable fractions changed by 0-4 points, 7-10 % of labels lost decidability and 8-11 % gained it, accuracy fell by 3.5-6.5 points, and confidently wrong labels rose from 2 to 12 of 800;",
  "confidently recoverable fractions changed by 0-4 points, 7-10 % of labels ceased to be confidently recoverable and 8-11 % became so, accuracy fell by 3.5-6.5 points, and confidently misclassified labels rose from 2 to 12 of 800;")
p("T", "no label changed decidability, and the posterior of the true class agreed",
  "no label changed category, and the posterior of the true class agreed")

# ---------------------------------------------------------------- S8 (2.10, 3.7, E checks, per-reduction, stratified)
p("C", "then describes the new design, the matched ensemble, and how it was chosen and tested.",
  "then describes the matched ensemble and how it was chosen and tested.")
p("C", "**Why a new design.** The routing method keeps",
  "**Why the training population and the recipe were changed.** The routing method keeps")
p("T", "Third, the flat fill itself misleads the learners (Section 3.4).",
  "Third, the flat fill itself makes the learners miss labels (Section 3.4).")
p("E", "Four checks followed, each with its expectation committed first.",
  "Four checks followed, each with its expectation recorded first.")
p("C", "This section answers the fourth question of Section 1: what the matched ensemble of Section 2.10 repairs, what it leaves, and whether that holds on grids from other codes and on real labels.",
  "This section reports what the matched ensemble of Section 2.10 repairs, what it leaves, and whether that holds on grids from other codes and on real labels. Its principal comparators are the haze+deck-retrained design and the four-learner vote on the broad population, which are compared with it in [[Main: factorial decomposition and comparison with the simple retraining baselines]]. The comparisons with the routing method below are kept as the record of the first revision. The scores of the haze+deck-retrained design are in Table 13, and those of the four-learner vote are in the paragraph \"Where the gain comes from\".")
p("E", "a result the committed expectation had rated less likely than not.",
  "a result the recorded expectation had rated less likely than not.")
p("E", "exceeded both the 15 % limit committed beforehand and the 10 % the thresholds were set for.",
  "exceeded both the 15 % limit recorded beforehand and the 10 % the thresholds were set for.")
p("C", "**Against a full retrieval.** A full retrieval scored below the matched ensemble at both precisions, against the committed expectation.",
  "**Against this study's four-gas retrieval.** This study's four-gas retrieval scored below the matched ensemble at both precisions, against the recorded expectation. The result illustrates how model misspecification compromises a more expensive method. It does not show that classification outperforms retrieval, because the retrieval's four-gas model is inadequately specified for the photochemical grid.")
p("K", "| Local condensation, Tier-1 | 0.524 (0.07, 0.01) | 0.528 (0.17, 0.08) | 0.535 (0.15, 0.06) | 0.531 (0.14, 0.05) | 0.547 (0.20, 0.08) | 0.636 (0.45, 0.17) |",
  "| Local condensation, Tier-1 | 0.524 (0.07, 0.01) | 0.528 (0.17, 0.08) | 0.535 (0.15, 0.06) | 0.531 (0.14, 0.05) | 0.547 (0.20, 0.08) | 0.636 (0.44, 0.17) |")
p("K", "| Photochemical, JWST | 0.607 (0.24, 0.01) |", "| Photochemical, JWST | 0.607 (0.23, 0.01) |")
p("E", "The committed expectation was that about 35 % would still be called present without the opacity,",
  "The recorded expectation was that about 35 % would still be called present without the opacity,")
p("E", "A committed expectation also called for the false-present rate",
  "A recorded expectation also called for the false-present rate")
p("C", "**On the real spectra.** These results are descriptive (Section 2.10; Table 15). At Tier-1 noise through JWST coverage, that is, with the mission's noise but not its coverage, the matched ensemble scored 63.4 of 88 on the panel and the new planets.",
  "**On the real spectra.** These results are descriptive (Section 2.10; Table 15). The matched ensemble was developed after the real labels were available, and no subset of those labels chosen after the scores were seen supports a headline claim. At Tier-1 noise through JWST coverage, that is, with the mission's noise but not its coverage, the matched ensemble scored 63.4 of 88 on the panel and the new planets, where calling every label absent scores 54.")
p("C", "This split was drawn after these scores were seen.",
  "This split was drawn after these scores were seen and is reported as description only.")
p("C", "**Table 15.** Real labels, scored 1 if right, one half if split or withheld and 0 if wrong (the last rows are totals before rounding).",
  "**Table 15.** Real labels, scored 1 if right, one half if split or withheld and 0 if wrong (the last rows are totals before rounding). The column for calling every label absent is the number of absent labels in each set (38 on the panel, Section 3.4; 16 in the fourth batch, Table 10; 10 among the 17 further labels, Table C1, row K3).")
p("C", "| Labels | Precision | Number | Re-implemented classifier | AIRS-only input | Haze+deck-retrained design | Routing method | Matched ensemble |\n| :-- | :-- | --: | --: | --: | --: | --: | --: |",
  "| Labels | Precision | Number | Every label absent | Re-implemented classifier | AIRS-only input | Haze+deck-retrained design | Routing method | Matched ensemble |\n| :-- | :-- | --: | --: | --: | --: | --: | --: | --: |")
p("C", "| Panel, 23 planets | JWST | 64 | 43.5 |", "| Panel, 23 planets | JWST | 64 | 38.0 | 43.5 |")
p("C", "| Fourth batch, 12 planets | JWST | 24 | 16.0 |", "| Fourth batch, 12 planets | JWST | 24 | 16.0 | 16.0 |")
p("C", "| 17 further labels, 12 planets | JWST | 17 | 15.5 |", "| 17 further labels, 12 planets | JWST | 17 | 10.0 | 15.5 |")
p("C", "| All | JWST | 105 | 75.0 |", "| All | JWST | 105 | 64.0 | 75.0 |")
p("C", "| Panel, 23 planets | Tier-1 | 64 | 39.6 |", "| Panel, 23 planets | Tier-1 | 64 | 38.0 | 39.6 |")
p("C", "| Fourth batch, 12 planets | Tier-1 | 24 | 16.2 |", "| Fourth batch, 12 planets | Tier-1 | 24 | 16.0 | 16.2 |")
p("C", "| Panel and fourth batch | Tier-1 | 88 | 55.8 |", "| Panel and fourth batch | Tier-1 | 88 | 54.0 | 55.8 |")
p("C", "because POP-I draws gases independently with a ceiling of 10⁻², unlike the correlated population.",
  "because POP-I draws gases independently with an upper bound of 10⁻², unlike the correlated population.")
p("D", "| Errors recoverable / on undecidable labels, matched ensemble |",
  "| Errors on labels resolved / unresolved on the clean spectrum, matched ensemble |")
p("D", "**The two error classes again.** Under every departure, most of the errors the matched ensemble removed were recoverable (59-73 %), classed by the clean-spectrum posterior of Section 2.5. On clean spectra, by contrast, most lay on undecidable labels (72 of 112). For comparison, the re-implemented classifier made 154 recoverable errors and 562 on undecidable labels on clean spectra. Under the column-filling haze, the re-implemented classifier made 675 recoverable errors and 719 on undecidable labels (mean over the four learners, summed over molecules). The haze+deck-retrained design made 360 and 648, and the matched ensemble 202 and 544. The ensemble's errors on undecidable labels stayed at 490 or above in every case. This was below the re-implemented classifier's count but about twice the roughly 250 the retrieval makes on those labels. A better learner leans the right way more often on an unsettled label, as the retrieval does on 81-86 % of them (Section 3.2), but it does not settle them. These counts ignore information a departure removes. The 372 errors counted as recoverable under threefold noise (`results/round3/round3_ariel.txt`; not in Table 16) therefore lie on labels decided at the nominal noise. Many of those labels are not decided at threefold noise.",
  "**The label categories again.** Under every departure, most of the errors the matched ensemble removed lay on labels resolved on the clean spectrum (59-73 %), by the clean-spectrum posterior of Section 2.5. On clean spectra, by contrast, most lay on unresolved labels (72 of 112). For comparison, the re-implemented classifier made 154 errors on confidently recoverable labels and 562 on unresolved labels on clean spectra. Under the column-filling haze, the re-implemented classifier made 675 errors on labels resolved on the clean spectrum and 719 on labels unresolved there (mean over the four learners, summed over molecules). The haze+deck-retrained design made 360 and 648, and the matched ensemble 202 and 544. The ensemble's errors on labels unresolved on the clean spectrum stayed at 490 or above in every case. This was below the re-implemented classifier's count but about twice the roughly 250 the retrieval makes on those labels. A better learner leans the right way more often on an unresolved label, as the retrieval does on 81-86 % of them (Section 3.2), but the label stays unresolved. These counts ignore information a departure removes, so they do not show that an error made under a departure could have been avoided. The 372 errors counted under threefold noise on labels resolved on the clean spectrum (`results/round3/round3_ariel.txt`; not in Table 16) lie on labels resolved at the nominal noise. Many of those labels are not resolved at threefold noise.")
p("E", "The candidate committed beforehand, the distance from the molecule's threshold, did worse.",
  "The candidate recorded beforehand, the distance from the molecule's threshold, did worse.")
p("X", "It was chosen after the grids had been seen, so this result is post hoc (Appendix C).",
  "It was chosen after the grids had been seen, so this result is post hoc (Supplementary Section S8.4).")
p("C", "**On real Ariel targets under equilibrium chemistry.** The second population of Section 3.2 tested whether the design repairs the errors the spectrum can settle.",
  "**On simulated Mission Candidate Sample targets under equilibrium chemistry.** The second population of Section 3.2 tested whether the design removes errors on confidently recoverable labels.")
p("T", "On undecidable labels it made 58.1 ± 2.1 errors against 56.0 ± 2.4, as the two classes predict.",
  "On unresolved labels it made 58.1 ± 2.1 errors against 56.0 ± 2.4, about as many as the classifier.")
p("E", "These expectations were committed beforehand. Its training population shares FastChem",
  "These expectations were recorded beforehand. Its training population shares FastChem")
p("X", "Those labels therefore did not separate the better designs (Appendix E).",
  "Those labels therefore did not separate the better designs (Supplementary Section S8.4).")
p("X", "where the real conversion correlates neighbouring bins (Appendix E, Table E1).",
  "where the real conversion correlates neighbouring bins (Supplementary Section S8.3, Table E1).")
p("K", "Table E6 gives the scores. The ensemble lost 0.003-0.009 of balanced credit,",
  "Table E1 gives the scores. The ensemble lost 0.003-0.009 of balanced credit,")
p("X", "and 59-label judgement-free set (Appendix E, panel construction), each with the fourth batch;",
  "and 59-label judgement-free set (Supplementary Sections S4.3 and S5.3), each with the fourth batch;")

# ---------------------------------------------------------------- S10 (2.9, C1, C4, Discussion "Expectations")
p("E", "This subsection records which tests had their expected outcomes committed to the repository before they were run. Expectations were committed before their runs for the following:",
  "This subsection records which tests had their expected outcomes recorded before they were run. The expectations were recorded by the author before each run, in timestamped public commits to the project repository. This is not a registration with an independent registry. Expectations were recorded before their runs for the following:")
p("C", "and each step of the new design of Section 2.10 (rows I1-Z4, AB1-AB6 and AD1-AD8).",
  "and each step of the matched ensemble of Section 2.10 (rows I1-Z4, AB1-AB6 and AD1-AD8).")
p("X", "Appendix C lists the expectations with their outcomes, including those not met or never run. It also records what was fixed before what on the real panel (Table C4).",
  "Table C1 lists the expectations with their outcomes, including those not met or never run. Table C4 records what was fixed before what on the real panel.")
p("E", "**Table C1.** Expectations written to the repository before their runs, with outcomes.",
  "**Table C1.** Expectations recorded in the repository before their runs, with outcomes. The expectations are worded here in the terms of this revision (see the note on terminology at the head of this supplement); their wording as recorded is in `REVISION_EXPECTATIONS.md`.")
p("C", "| B3 | The ceiling is ≥ 8 points above the classifier, so most of its clean errors are recoverable | In part: 9-16 points; most clean errors recoverable not met (19-25 %) |",
  "| B3 | The reference retrieval's accuracy is ≥ 8 points above the classifier's, so most of its clean errors lie on confidently recoverable labels | In part: 9-16 points; most clean errors on confidently recoverable labels not met (19-25 %) |")
p("D", "| B4 | Under haze ≥ 70 % of the classifier's errors recoverable; under noise × 3 ≤ 30 %; spots between |",
  "| B4 | Under haze ≥ 70 % of the classifier's errors on labels the departure-aware test resolves; under noise × 3 ≤ 30 %; spots between |")
p("T", "| B6 | WASP-39 b at Tier-1 precision: H₂O and CH₄ labels decidable, CO₂ not | In part, read on the real spectrum (Section 3.4): CH₄ decided; H₂O not, p_true 0.0006; CO₂ decided absent, not undecided |",
  "| B6 | WASP-39 b at Tier-1 precision: H₂O and CH₄ labels confidently recoverable, CO₂ not | In part, read on the real spectrum (Section 3.4): CH₄ confidently recoverable; H₂O confidently misclassified, p_true 0.0006; CO₂ placed confidently in the absent class, not unresolved |")
p("T", "| C2 | Predicted decidability separates the error classes with AUROC ≥ 0.75 | Not met (0.47-0.63 from bulk features; margin and learner-spread rules reach 0.71-0.77 for undecidability on three molecules,",
  "| C2 | Predicted posterior assurance separates errors on confidently recoverable labels from errors on unresolved labels with AUROC ≥ 0.75 | Not met (0.47-0.63 from bulk features; margin and learner-spread rules reach 0.71-0.77 for recognising unresolved labels on three molecules,")
p("D", "| W1 | Its gain over the re-implemented classifier is mostly recoverable errors, with recoverable errors under haze less than half of 675 | In part: met under haze (202 and 544, against 675 and 719); on clean spectra 40 of the 112 errors removed are recoverable |",
  "| W1 | Its gain over the re-implemented classifier is mostly errors on labels resolved on the clean spectrum, with such errors under haze less than half of 675 | In part: met under haze (202 and 544, against 675 and 719); on clean spectra 40 of the 112 errors removed lie on confidently recoverable labels |")
p("T", "| AB3 | Its decidable errors do not outnumber undecidable ones for CO₂ or NH₃ |",
  "| AB3 | Its errors on confidently recoverable labels do not outnumber those on unresolved labels for CO₂ or NH₃ |")
p("D", "| AF3 | Class-conditional Δχ² thresholds bring the clean recoverable share within 10 points of the posterior for every gas; aerosol errors stay mostly recoverable, noise errors mostly not |",
  "| AF3 | Class-conditional Δχ² thresholds bring the clean share of errors on confidently recoverable labels within 10 points of the posterior's for every gas; aerosol errors stay mostly on labels the test resolves, noise errors mostly not |")
p("E", "**Expectations.** Of the 104 expectations committed before their runs (Appendix C), 51 were met as written,",
  "**The outcome of the recorded expectations.** Of the 104 expectations recorded before their runs (Table C1), 51 were met as written,")

# ---------------------------------------------------------------- S11 (limitations, scope)
p("X", "and the gains were re-measured on a subset through the full conversion (Section 3.7; Appendix E): they moved by at most 0.008.",
  "and the gains were re-measured on a subset through the full conversion (Section 3.7; Supplementary Section S8.3): they moved by at most 0.008.")
p("X", "rather than the two thirds of Table E9 (Appendix E).",
  "rather than the two thirds of Table E9 (Supplementary Section S5.3).")
p("X", "Thirteen of the 104 cells carry a departure from the rule or a judgement call (Section 2.6; Appendix E).",
  "Thirteen of the 104 cells carry a departure from the rule or a judgement call (Section 2.6; Supplementary Section S4.3).")
p("T", "The flat fill itself misleads the re-implemented classifier (Section 3.4).",
  "The flat fill itself makes the re-implemented classifier miss present labels (Section 3.4).")
p("C", "have published abundances above the training ceiling of 10⁻² (Table 2).",
  "have published abundances above the training upper bound of 10⁻² (Table 2).")
p("C", "The prevalences are limits under each population, not physical limits. The two populations give undecidable fractions of 32-54 % and 7-24 %,",
  "The prevalences hold under each stated population, forward model and prior; they are not information limits. The two populations give unresolved fractions of 32-54 % and 7-24 %,")

# ---------------------------------------------------------------- Abbreviations
p("T", "q, a decidability level;", "q, the level of the posterior decision threshold;")

# =====================================================================================================
# 3. TERMS: (label, regex, replacement, expected count), applied in this order after PASSAGES
# =====================================================================================================
TERMS = [
    # Table 7 rows (departure-aware test; see the caption rewritten above)
    ("Table 7 row, clean, recall", r"^\| Clean: recall on decidable present labels \|",
     "| Clean: recall on confidently recoverable present labels |", 1),
    ("Table 7 rows, departures, recall", r"^(\| (?:Haze|Spots|Deck|Noise × [23])): recall on decidable present labels \|",
     r"\1: recall on present labels the test resolves |", 5),
    ("Table 7 row, clean, all errors", r"^\| Clean: all errors recoverable, Δχ² \(posterior\) \|",
     "| Clean: all errors on confidently recoverable labels, Δχ² (posterior) |", 1),
    ("Table 7 rows, departures, introduced errors", r"^(\| (?:Haze|Spots|Deck|Noise × [23])): introduced errors recoverable \|",
     r"\1: introduced errors on labels the test resolves |", 5),
    ("Table 7 rows, departures, all errors", r"^(\| (?:Haze|Spots|Deck|Noise × [23])): all errors recoverable \|",
     r"\1: all errors on labels the test resolves |", 5),
    # named diagnostic
    ("predicted decidability (name of a candidate diagnostic)", r"\bpredicted decidability\b",
     "predicted posterior assurance", 5),
    ("Predicted decidability (table row)", r"\bPredicted decidability\b", "Predicted posterior assurance", 1),
    # error classes
    ("for separating the two error classes", r"for separating the two error classes",
     "for separating errors on confidently recoverable labels from errors on unresolved labels", 2),
    ("error classes (remaining)", r"\berror classes\b", "label categories of the errors", 4),
    # undecidable / decidable
    ("undecidable", r"\bundecidable\b", "unresolved", 33),
    ("Undecidable", r"\bUndecidable\b", "Unresolved", 10),
    ("decidable", r"\bdecidable\b", "confidently recoverable", 17),
]

# =====================================================================================================
# 4. FIRST USE of "the classifier" in each section
# =====================================================================================================
FIRST_USE = re.compile(r"\b([Tt])he classifier\b")
FIRST_USE_SKIP = {"S1": "S1.1 defines the classifier and the re-implemented classifier; its first \"the classifier\" "
                        "is the consortium's (\"whether the classifier input included the three optical points\")"}

# =====================================================================================================
# 5. CITATIONS
# =====================================================================================================
# Rule. A parenthesis that holds only integers between 1 and N_REFS, separated by ", " or joined in an
# ascending range by a hyphen or an en dash, is a citation and becomes [@n], [@n; @m], with ranges written
# out. Exceptions: (a) in a pipe-table row, a parenthesis that follows a digit or "%" is a value (recall
# in Table 6, posterior share in Table 7), not a citation; (b) the passages in CITE_NOT. The "Source"
# columns of Tables 2 and 3 hold bare reference numbers and are converted cell by cell.
CITE = re.compile(r"\((\d{1,3}(?:(?:, |[-–])\d{1,3})*)\)")
CITE_NOT = ["to 26.5 (2, 3, 26)"]          # right, wrong and split counts in "The remedies" (S5.3)
SOURCE_TABLES = ["**Table 2.**", "**Table 3.**"]     # third column is "Source"

# =====================================================================================================
# 6. NUMBERING
# =====================================================================================================
# Numbers that belong to the consortium study, not to this manuscript: left as they are.
PROTECT = [
    "Sections 2.2 and 2.5 of the consortium study",
    "The consortium study's Figure 1",
    "(p. 5, Table 2)",
]
# References to the manuscript's Sections 1, 4 and 5 and to Appendices C and E must have been resolved in
# PASSAGES; the script stops if one reaches this step.

# Old terms searched in the output (step 8), with the occurrences allowed to stay and why.
OLD_TERMS = OrderedDict([
    ("decidab", r"decidab"),
    ("undecid", r"undecid"),
    ("misled", r"misled"),
    ("irrecoverab", r"irrecoverab"),
    ('"recoverable" not preceded by "confidently"', r"(?<!confidently )(?<!ir)recoverable"),
    ("the limit", r"\bthe limit\b"),
    ("ceiling", r"ceiling"),
    ("settle", r"settle"),
    ("preregist", r"preregist"),
])
ALLOWED = [
    # (regex on the paragraph, reason)
    (r"^\*\*Terminology\.\*\*",
     "preamble, note on terminology: the old terms are named once so that a reader can match the repository's "
     "result files and REVISION_EXPECTATIONS.md, which keep them"),
]


# =====================================================================================================
# the build
# =====================================================================================================
def find_line(lines, prefix):
    hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    if len(hits) != 1:
        die("anchor %r starts %d lines of manuscript.md (need exactly 1)" % (prefix, len(hits)))
    return hits[0]


def table_blocks(text):
    """Number of pipe-table blocks: maximal runs of lines that start with '|'."""
    n, inside = 0, False
    for l in text.split("\n"):
        t = l.startswith("|")
        if t and not inside:
            n += 1
        inside = t
    return n


def main():
    src = open(SRC, encoding="utf-8").read()
    lines = src.split("\n")
    log = OrderedDict()

    # ---------------------------------------------------------------- 1. blocks and coverage
    used = {}
    blocks, block_lines = {}, {}
    for key, (a, b, drop) in SPANS.items():
        i, j = find_line(lines, a), find_line(lines, b)
        if not i < j:
            die("block %s: start is not before end" % key)
        for k in range(i, j):
            if k in used:
                die("line %d is in blocks %s and %s" % (k + 1, used[k], key))
            used[k] = key
        body = lines[i + 1:j] if drop else lines[i:j]
        blocks[key] = "\n".join(body).strip("\n")
        block_lines[key] = (i + 1, j)
    excl_lines = {}
    for why, (a, b) in EXCLUDED.items():
        i = find_line(lines, a)
        j = find_line(lines, b) if b else len(lines)
        for k in range(i, j):
            if k in used:
                die("line %d is both placed (%s) and excluded (%s)" % (k + 1, used[k], why))
            used[k] = "EXCLUDED: " + why
        excl_lines[why] = (i + 1, j)
    missing = [k + 1 for k in range(len(lines)) if k not in used and lines[k].strip()]
    if missing:
        die("lines of manuscript.md neither placed nor excluded: %s" % missing[:20])
    placed = [k for kind, k in LAYOUT if kind == "block"]
    if sorted(placed) != sorted(SPANS):
        die("LAYOUT does not place every block exactly once")

    # assemble with placeholders for the inserts
    parts, where = [], {}
    sec = None
    for kind, key in LAYOUT:
        if kind == "insert":
            parts.append("\x00INSERT:%s\x00" % key)
            if key.startswith("H-"):
                sec = key[2:]
        else:
            parts.append(blocks[key])
            where[key] = sec
    text = "\n\n".join(parts) + "\n"

    # ---------------------------------------------------------------- 2. passages
    plog = []
    for group, old, new, n in P:
        c = text.count(old)
        if c != n:
            die("PASSAGES: expected %d, found %d: %r" % (n, c, old[:90]))
        text = text.replace(old, new)
        plog.append((group, old, new, n))
    log["passages"] = plog

    # ---------------------------------------------------------------- 3. terms
    tlog = []
    for label, rx, rep, n in TERMS:
        text, c = re.subn(rx, rep, text, flags=re.M)
        if c != n:
            die("TERMS: %s: expected %d, replaced %d" % (label, n, c))
        tlog.append((label, rx, rep, c))
    log["terms"] = tlog

    # ---------------------------------------------------------------- 4. first use of "the classifier"
    chunks = re.split(r"(\x00INSERT:H-S\d+\x00)", text)       # split at the eleven "## Sn." heads
    flog = []
    for i in range(1, len(chunks), 2):
        name = chunks[i][len("\x00INSERT:H-"):-1]
        body = chunks[i + 1]
        m = FIRST_USE.search(body)
        r = re.search(r"\b[Tt]he re-implemented classifier\b", body)
        if name in FIRST_USE_SKIP:
            flog.append((name, "left: " + FIRST_USE_SKIP[name], ""))
        elif m and (r is None or m.start() < r.start()):
            body = body[:m.start()] + m.group(1) + "he re-implemented classifier" + body[m.end():]
            ctx = body[max(0, m.start() - 60):m.start() + 80].replace("\n", " ")
            flog.append((name, "replaced", ctx))
        else:
            flog.append((name, "none needed" if r else "no occurrence", ""))
        chunks[i + 1] = body
    text = "".join(chunks)
    log["first_use"] = flog

    # ---------------------------------------------------------------- 5. citations
    clog, cskip = [], []

    def cite_tag(nums):
        return "[" + "; ".join("@%d" % k for k in nums) + "]"

    def parse_nums(s):
        out = []
        for item in s.split(", "):
            mm = re.fullmatch(r"(\d+)[-–](\d+)", item)
            if mm:
                a, b = int(mm.group(1)), int(mm.group(2))
                if not a < b:
                    return None
                out.extend(range(a, b + 1))
            elif item.isdigit():
                out.append(int(item))
            else:
                return None
        if not out or any(k < 1 or k > N_REFS for k in out):
            return None
        return out

    out_lines = []
    in_source_table = False
    for line in text.split("\n"):
        if any(line.startswith(t) for t in SOURCE_TABLES):
            in_source_table = True
        elif in_source_table and line.startswith("**"):
            in_source_table = False
        is_row = line.startswith("|")
        if in_source_table and is_row:
            cells = line.split("|")
            # cells[0] is empty; the "Source" column is cells[3]
            c3 = cells[3].strip() if len(cells) > 4 else ""
            if re.fullmatch(r"\d{1,3}(, \d{1,3})*", c3):
                nums = parse_nums(c3)
                if nums is None:
                    die("Source column: %r" % c3)
                cells[3] = " " + cite_tag(nums) + " "
                clog.append(("source column", c3, line[:60]))
                line = "|".join(cells)

        def repl(m, line=line, is_row=is_row):
            nums = parse_nums(m.group(1))
            ctx = line[max(0, m.start() - 45):m.end() + 15]
            if nums is None:
                cskip.append(("not a list of reference numbers 1-%d" % N_REFS, m.group(0), ctx))
                return m.group(0)
            before = line[max(0, m.start() - 2):m.start()]
            if is_row and re.search(r"[\d%] $", before):
                cskip.append(("value in a table cell", m.group(0), ctx))
                return m.group(0)
            for ex in CITE_NOT:
                k = line.find(ex)
                if k >= 0 and k <= m.start() < k + len(ex):
                    cskip.append(("listed exception", m.group(0), ctx))
                    return m.group(0)
            clog.append(("parenthesis", m.group(0), ctx))
            return cite_tag(nums)
        out_lines.append(CITE.sub(repl, line))
    text = "\n".join(out_lines)
    log["cite"], log["cite_skip"] = clog, cskip

    # ---------------------------------------------------------------- 6. numbering
    for i, s in enumerate(PROTECT):
        if text.count(s) != 1:
            die("PROTECT: %r found %d times" % (s, text.count(s)))
        text = text.replace(s, "\x00PROTECT:%d\x00" % i)
    nlog = OrderedDict()

    # equations
    text, c = re.subn(r"\(eq(\d)\)", r"(eqS\1)", text)
    nlog["equation tags (eqN) -> (eqSN)"] = c

    # tables: captions and references, single and listed
    def tab(m):
        items = re.split(r"(, | and )", m.group(2))
        return m.group(1) + " " + "".join(x if x in (", ", " and ") else "S" + x for x in items)
    text, c = re.subn(r"\b(Tables?) ((?:[A-E]?\d{1,2})(?:(?:, | and )[A-E]?\d{1,2}(?!\d)(?!\.\d)(?! %))*)\b", tab, text)
    nlog["Table N / Table XN -> Table SN / Table SXN (captions and references)"] = c

    # figures
    text, c = re.subn(r"\b(Figures?) (\d)([a-c]?)\b", r"\1 S\2\3", text)
    nlog["Figure N -> Figure SN (image lines, captions and references)"] = c

    # sections
    def sec_ref(m):
        items = re.split(r"(, | and )", m.group(2))
        new = []
        for x in items:
            if x in (", ", " and "):
                new.append(x)
            elif x in SECTION_MAP:
                new.append(SECTION_MAP[x])
            else:
                die("unresolved reference to Section %s: %r" % (x, text[max(0, m.start() - 80):m.end() + 40]))
        return "Supplementary " + m.group(1) + " " + "".join(new)
    text, c = re.subn(r"\b(Sections?) (\d(?:\.\d{1,2})?(?:(?:, | and )\d\.\d{1,2})*)(?!\d)(?!\.\d)", sec_ref, text)
    nlog["Section N.M -> Supplementary Section Sx.y"] = c

    # appendices A, B, D
    def app(m):
        if m.group(1) not in APPENDIX_MAP:
            die("unresolved reference to Appendix %s: %r" % (m.group(1), text[max(0, m.start() - 80):m.end() + 40]))
        return "Supplementary Section " + APPENDIX_MAP[m.group(1)]
    text, c = re.subn(r"\bAppendix ([A-E])\b", app, text)
    nlog["Appendix A / B / D -> Supplementary Section S1.3 / S9 / S6"] = c
    log["numbering"] = nlog

    for i, s in enumerate(PROTECT):
        text = text.replace("\x00PROTECT:%d\x00" % i, s)

    # ---------------------------------------------------------------- 7. inserts
    for key, val in INSERTS.items():
        tok = "\x00INSERT:%s\x00" % key
        if text.count(tok) != 1:
            die("insert %s placed %d times" % (key, text.count(tok)))
        text = text.replace(tok, val.strip("\n"))
    if "\x00" in text:
        die("placeholder left in the output")
    text = re.sub(r"\n{3,}", "\n\n", text).strip("\n") + "\n"
    # a heading must be followed by a blank line (manuscript.md has two that are not)
    text = re.sub(r"(?m)^(#{1,3} .*)\n(?!\n)", r"\1\n\n", text)

    # ---------------------------------------------------------------- 8. checks
    checks = OrderedDict()
    checks["tables"] = (table_blocks(src), table_blocks(text))
    cap_src = re.findall(r"(?m)^\*\*Table ([A-E]?\d+)\.\*\*", src)
    cap_out = re.findall(r"(?m)^\*\*Table (S[A-E]?\d+)\.\*\*", text)
    if ["S" + x for x in cap_src] != sorted(cap_out, key=lambda x: ["S" + y for y in cap_src].index(x)):
        die("table captions differ: %s / %s" % (cap_src, cap_out))
    if len(set(cap_out)) != len(cap_out):
        die("a table caption is repeated")
    checks["captions"] = (len(cap_src), len(cap_out))
    img_src = re.findall(r"(?m)^!\[Figure (\d)\]\(([^)]+)\)", src)
    img_out = re.findall(r"(?m)^!\[Figure S(\d)\]\(([^)]+)\)", text)
    if sorted(img_src) != sorted(img_out):
        die("figure image lines differ")
    fcap_src = re.findall(r"(?m)^\*\*Figure (\d)\.\*\*", src)
    fcap_out = re.findall(r"(?m)^\*\*Figure S(\d)\.\*\*", text)
    if sorted(fcap_src) != sorted(fcap_out):
        die("figure captions differ")
    checks["figures"] = (len(img_src), len(img_out), len(fcap_src), len(fcap_out))

    # dangling references
    dangling = []
    body = text
    for s in PROTECT:
        body = body.replace(s, "")
    for rx, what in [(r"\bSections? \d", "old section number"), (r"\bAppendi(?:x|ces) [A-E]\b(?! and C\))", "old appendix"),
                     (r"\bTables? [A-E]?\d", "old table number"), (r"\bFigures? \d", "old figure number"),
                     (r"\(eq\d\)", "old equation tag"), (r"\((?:\d{1,3})(?:, \d{1,3})*\)(?<=\))", "parenthesised integers")]:
        for m in re.finditer(rx, body):
            ctx = body[max(0, m.start() - 60):m.end() + 40].replace("\n", " ")
            line = body[body.rfind("\n", 0, m.start()) + 1:body.find("\n", m.end())]
            if what == "old appendix" and line.startswith("#"):
                continue                                   # "(old Appendix A)" in a section head
            if what == "old section number" and line.startswith("#"):
                continue                                   # "(old Section 2.1)" in a section head
            if what == "old appendix" and "Appendix C is Table" in line:
                continue
            if what in ("old table number", "old figure number", "old equation tag") and line.startswith("**About this supplement.**"):
                continue                                   # the preamble's examples of the renumbering
            if what == "parenthesised integers":
                if any(m.group(0) == sk[1] for sk in cskip):
                    continue
            dangling.append((what, ctx))
    heads = set(re.findall(r"(?m)^#{2,3} (S\d+(?:\.\d+)?)[. ]", text))
    for m in re.finditer(r"Supplementary Sections? ((?:S\d+(?:\.\d+)?)(?:(?:, | and )S\d+(?:\.\d+)?)*)", text):
        for s in re.split(r", | and ", m.group(1)):
            if s not in heads:
                dangling.append(("section without a head", s))
    for m in re.finditer(r"\bTables? ((?:S[A-E]?\d+)(?:(?:, | and )S[A-E]?\d+)*)", text):
        for s in re.split(r", | and ", m.group(1)):
            if s not in cap_out:
                dangling.append(("table without a caption", s))
    for m in re.finditer(r"\bFigures? S(\d)", text):
        if m.group(1) not in fcap_out:
            dangling.append(("figure without a caption", m.group(0)))
    eq_defs = re.findall(r"(?m)^(?!\|).*\(eqS(\d)\)$", text)
    for k in set(re.findall(r"\(eqS(\d)\)", text)):
        if k not in eq_defs:
            dangling.append(("equation without a definition", "(eqS%s)" % k))
    for m in re.finditer(r"\[@(\d+)", text):
        if not 1 <= int(m.group(1)) <= N_REFS:
            dangling.append(("citation outside the reference list", m.group(0)))
    checks["dangling"] = dangling
    if dangling:
        for d in dangling:
            print("DANGLING:", d)
        die("%d dangling references" % len(dangling))

    # old terms
    paras = text.split("\n")
    left = OrderedDict()
    for name, rx in OLD_TERMS.items():
        hits = []
        for para in paras:
            for m in re.finditer(rx, para, flags=re.I):
                reason = next((why for prx, why in ALLOWED if re.search(prx, para)), None)
                hits.append((para[max(0, m.start() - 70):m.end() + 50], reason))
        left[name] = hits
    unexplained = [(n, h) for n, hs in left.items() for h, why in hs if why is None]
    if unexplained:
        for u in unexplained:
            print("OLD TERM LEFT:", u)
        die("%d occurrences of old terms without a stated reason" % len(unexplained))
    checks["old_terms"] = left

    words = len(re.findall(r"\S+", text))
    checks["words"] = words

    final = text; new = os.path.join(HERE, "r2_supplement_new.md")     # Sections S12 onwards (r2_supplement_new.py), placed after every check on S1 to S11
    if os.path.exists(new):
        head = "\n## Abbreviations and notation"
        if final.count(head) != 1: die("cannot place the new sections: the abbreviations head is not unique")
        final = final.replace(head, "\n" + open(new, encoding="utf-8").read().rstrip() + "\n" + head)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(final)
    write_map(log, checks, block_lines, excl_lines, where, src, text)
    print("wrote %s: %d words, %d lines" % (os.path.basename(OUT), words, text.count("\n")))
    print("pipe-table blocks: %d in manuscript.md, %d in the supplement" % checks["tables"])
    print("table captions: %d / %d; figure image lines %d / %d; figure captions %d / %d"
          % (checks["captions"] + checks["figures"]))
    print("passages %d, term substitutions %d, citations converted %d (skipped %d)"
          % (len(plog), sum(t[3] for t in tlog), len(clog), len(cskip)))
    print("wrote %s" % os.path.basename(MAP))


# =====================================================================================================
# the map file
# =====================================================================================================
GROUPS = OrderedDict([
    ("T", "Terminology (style sheet section 2, R1): decidable, undecidable, misled, recoverable, irrecoverable, settle, decide"),
    ("D", "Departures (R9): no error under a departure classed by the clean-spectrum posterior"),
    ("C", "Claims (style sheet section 3): no information limit, descriptive real-spectrum results, graded causes, comparators, diagnostic objective, all-absent score"),
    ("E", "Expectations (R11): committed expectations -> recorded expectations; the registry statement"),
    ("X", "Cross-references that needed a decision (old Sections 1 and 4, Appendices C and E, which are split)"),
    ("K", "Known slips fixed in the supplement"),
    ("F", "Citations whose form the general rule does not cover"),
    ("S", "Structure"),
])

# Old heading or item -> new location, written by hand so that the map can be read without the script.
SECTION_ROWS = [
    ("Title, authors, Abstract, keywords", "Main text only"),
    ("1. Introduction", "Main text only"),
    ("2. Materials and Methods (heading)", "Dropped (heading only)"),
    ("2.1 The published design and its re-implementation", "S1.1 (not named in the brief; placed here so that the definitions of learner, classifier, design and the planet counts stay on the record)"),
    ("2.2 Forward model, noise and deviations", "S2.1"),
    ("2.3 The departures and the stress test", "S2.2"),
    ("2.4 Identifiability: which labels a spectrum decides", "S3.1"),
    ("2.5 The two error classes", "S3.2"),
    ("2.6 Real JWST spectra on the Ariel grid", "S4.1"),
    ("2.7 The routing method: flags, remedies and how they were scored", "S5.1"),
    ("2.8 Retrieval fallbacks and the selection simulation", "S7.1"),
    ("2.9 Expectations committed before the runs", "S10.1"),
    ("2.10 The corrections, and a new design", "S8.1"),
    ("3. Results (heading)", "Dropped (heading only)"),
    ("3.1 Reproduction of the published accuracies", "S1.2"),
    ("3.2 Identifiability at Tier-1 precision", "S3.3"),
    ("3.3 The two error classes under each departure", "S2.3"),
    ("3.4 Real JWST spectra: what the classifier finds and where it fails", "S4.2"),
    ("3.5 A routing method, and its test on new planets", "S5.2"),
    ("3.6 The retrieval as fallback, against the existing methods", "S7.2"),
    ("3.7 A new design: the matched ensemble", "S8.2"),
    ("4. Discussion: What the two classes mean for Tier-2 selection", "Main text only"),
    ("4. Discussion: Real spectra against the training prior (two paragraphs)", "Main text only"),
    ("4. Discussion: Why confidence rules fail and when a shift flag helps (two paragraphs)", "Main text only"),
    ("4. Discussion: What the routing method and the matched ensemble claim (four paragraphs)", "Main text only"),
    ("4. Discussion: Beyond Ariel", "Main text only"),
    ("4. Discussion: What the mission can use", "Main text only"),
    ("4. Discussion: Expectations", "S10.4"),
    ("4. Discussion: Limitations of the identifiability measure (three paragraphs)", "S3.5"),
    ("4. Discussion: Limitations of the departures and the simulations (three paragraphs)", "S11.1"),
    ("4. Discussion: Limitations of the real panel and the routing method (three paragraphs)", "S11.2"),
    ("4. Discussion: Scope", "S11.3"),
    ("5. Conclusion", "Main text only"),
    ("Acknowledgements", "Main text only"),
    ("Data and Code Availability", "Main text only"),
    ("Appendix A. Published and re-implemented accuracies", "S1.3"),
    ("Appendix B. A second classifier", "S9"),
    ("Appendix C (heading)", "Dropped (heading only); the appendix is split as follows"),
    ("Appendix C: Table C1", "S10.2"),
    ("Appendix C: Table C2; Sampler convergence", "S3.4"),
    ("Appendix C: The clean-spectrum budget in detail; Recognising undecidable labels in detail; Table C3; The fallback retrievals on noisy realisations", "S7.3"),
    ("Appendix C: Table C4", "S10.3"),
    ("Appendix C: A stratified margin rule", "S8.4"),
    ("Appendix D. The flags in detail", "S6"),
    ("Appendix E (heading)", "Dropped (heading only); the appendix is split as follows"),
    ("Appendix E: opening sentence", "S5.3 (rewritten)"),
    ("Appendix E: The grid scores through the full conversion; Tables E1 to E4", "S8.3"),
    ("Appendix E: Panel construction in detail; Table E5; HIP 67522 b", "S4.3"),
    ("Appendix E: The remedies to What the later batches show; Tables E6 to E9", "S5.3"),
    ("Appendix E: The per-reduction design, and a test on a further 17 labels", "S8.4"),
    ("Abbreviations and notation", "Abbreviations and notation"),
    ("References", "Main text only (cited as [@n])"),
]

FIGURE_FILES = [
    ("1", "figures/note_fig1_reproduction.png", "../plots/note_fig1_reproduction.py", "no old term found in the script"),
    ("2", "figures/note_fig3_haze.png", "../plots/note_fig3_haze.py", "no old term found in the script"),
    ("3", "figures/fig4_identifiability.png", "../plots/fig4_identifiability.py",
     "OLD TERMS DRAWN: y-axis labels \"Labels Decidable (%)\" (panel a) and \"Errors Recoverable (%)\" (panel b); to be regenerated"),
    ("4", "figures/fig5_muting.png", "../plots/fig5_muting.py", "no old term found in the script"),
    ("5", "figures/fig6_budget.png", "../plots/fig6_budget.py", "no old term found in the script"),
    ("6", "figures/fig7_grids.png", "../plots/fig7_grids.py", "no old term found in the script"),
]


def short(s, n=110):
    s = s.replace("\n", " / ").replace("|", "\\|")
    return s if len(s) <= n else s[:n - 1] + "…"


def write_map(log, checks, block_lines, excl_lines, where, src, text):
    o = []
    w = o.append
    w("# Map of the supplement of the second revision")
    w("")
    w("Written by `r2_build_supplement.py` together with `supplement_r2.md`. Do not edit either file by hand; change the script and run it again (`~/tfenv/bin/python r2_build_supplement.py`).")
    w("")
    w("## 1. Counts")
    w("")
    w("| Quantity | manuscript.md | supplement_r2.md |")
    w("| :-- | --: | --: |")
    w("| Pipe-table blocks (Table E2 has two) | %d | %d |" % checks["tables"])
    w("| Table captions | %d | %d |" % checks["captions"])
    w("| Figure image lines | %d | %d |" % (checks["figures"][0], checks["figures"][1]))
    w("| Figure captions | %d | %d |" % (checks["figures"][2], checks["figures"][3]))
    w("| Words | %d | %d |" % (len(re.findall(r"\S+", src)), checks["words"]))
    w("")
    w("Dangling references found by the script: %d. The script stops if it finds an old section, appendix, table, figure or equation number, a reference to a supplementary section, table, figure or equation that has no head, caption or definition, or a citation outside 1 to %d." % (len(checks["dangling"]), N_REFS))
    w("")
    w("## 2. Sections: old location -> new location")
    w("")
    w("| Old location (manuscript.md) | New location |")
    w("| :-- | :-- |")
    for a, b in SECTION_ROWS:
        w("| %s | %s |" % (a, b))
    w("")
    w("Blocks as the script takes them (lines of manuscript.md, first to last):")
    w("")
    w("| Block | Lines | Placed under |")
    w("| :-- | :-- | :-- |")
    for key, (a, b) in block_lines.items():
        w("| %s | %d-%d | %s |" % (key, a, b, where[key]))
    for why, (a, b) in excl_lines.items():
        w("| not placed: %s | %d-%d | — |" % (why, a, b))
    w("")
    w("Blocks placed outside the section the brief names as their source: Section 2.1 (S1.1, not named in the brief); Table C2 and the sampler-convergence paragraph of Appendix C (S3.4, with the reference retrieval); the budget, recognition and noisy-fallback paragraphs and Table C3 of Appendix C (S7.3, with the selection simulation); the stratified margin rule of Appendix C (S8.4); the panel-construction paragraph, Table E5 and the HIP 67522 b paragraph of Appendix E (S4.3, with the label audit); the grid-score checks and Tables E1 to E4 of Appendix E, and its paragraph on the per-reduction design and the 17 further labels (S8.3 and S8.4, with the matched ensemble). Section 2.10's paragraph on the corrections stays in S8.1.")
    w("")
    w("## 3. Tables and figures: old -> new")
    w("")
    w("| Old | New | Supplementary section |")
    w("| :-- | :-- | :-- |")
    sec_of = {}
    cur = None
    for line in text.split("\n"):
        m = re.match(r"#{2,3} (S\d+(?:\.\d+)?)[. ]", line)
        if m:
            cur = m.group(1)
        m = re.match(r"\*\*(Table|Figure) (S[A-E]?\d+)\.\*\*", line)
        if m:
            sec_of[(m.group(1), m.group(2))] = cur
    for t in re.findall(r"(?m)^\*\*Table ([A-E]?\d+)\.\*\*", src):
        w("| Table %s | Table S%s | %s |" % (t, t, sec_of[("Table", "S" + t)]))
    for n, path, script, note in FIGURE_FILES:
        w("| Figure %s (`%s`) | Figure S%s (same file) | %s |" % (n, path, n, sec_of[("Figure", "S" + n)]))
    w("| Equations (eq1) to (eq5) | (eqS1) to (eqS5) | S3.1, S4.1, S6, S6, S6 |")
    w("")
    w("Figure files and old terms in their drawn labels, from the plotting scripts in `../plots/`:")
    w("")
    w("| Figure | File | Script | Drawn labels |")
    w("| :-- | :-- | :-- | :-- |")
    for n, path, script, note in FIGURE_FILES:
        w("| S%s | `%s` | `%s` | %s |" % (n, path, script, note))
    w("")
    w("## 4. Edits, with counts")
    w("")
    w("### 4.1 Listed substitutions (regular expressions)")
    w("")
    w("| Pattern | Replacement | Count |")
    w("| :-- | :-- | --: |")
    for label, rx, rep, c in log["terms"]:
        w("| %s: `%s` | %s | %d |" % (label, rx.replace("|", "\\|"), short(rep.replace("\\1", "…")), c))
    w("")
    w("### 4.2 Per-passage rewrites, by kind")
    w("")
    w("| Kind | Passages |")
    w("| :-- | --: |")
    for g, title in GROUPS.items():
        w("| %s | %d |" % (title, sum(1 for x in log["passages"] if x[0] == g)))
    w("| All | %d |" % len(log["passages"]))
    w("")
    w("Old terms removed by the per-passage rewrites (occurrences in the old text of the rewritten passages minus occurrences in their new text), beside those removed by the listed substitutions:")
    w("")
    w("| Old term | In rewritten passages | By listed substitution |")
    w("| :-- | --: | --: |")
    olds = "\n".join(x[1] for x in log["passages"])
    news = "\n".join(x[2] for x in log["passages"])
    tl = {t[0]: t[3] for t in log["terms"]}
    rows = [
        ("undecidable / Undecidable", r"[Uu]ndecidable", tl["undecidable"] + tl["Undecidable"]),
        ("decidable / Decidable (not undecidable)", r"(?<![Uu]n)[Dd]ecidable", tl["decidable"] + tl["Table 7 row, clean, recall"] + tl["Table 7 rows, departures, recall"]),
        ("decidability / undecidability", r"[Dd]ecidability", tl["predicted decidability (name of a candidate diagnostic)"] + tl["Predicted decidability (table row)"]),
        ("undecided", r"undecided", 0),
        ("decided / decides / decide (of a spectrum, the retrieval or the literature)", r"\b[Dd]ecide[sd]?\b", 0),
        ("misled / Misled / misleads", r"[Mm]isle(?:d|ads)", 0),
        ("irrecoverable", r"irrecoverable", 0),
        ("recoverable (not irrecoverable, not confidently recoverable)", r"(?<!confidently )(?<!ir)recoverable", tl["Table 7 row, clean, all errors"] + tl["Table 7 rows, departures, introduced errors"] + tl["Table 7 rows, departures, all errors"]),
        ("error class(es) / the two classes / each class (of errors)", r"error classes|two classes|Error classes", tl["for separating the two error classes"] + tl["error classes (remaining)"]),
        ("ceiling", r"ceiling", 0),
        ("the limit / limits (as an information limit or a pipeline constraint)", r"[Tt]he limit on|are limits under|physical limits", 0),
        ("settle / unsettled", r"settle", 0),
        ("committed (of expectations)", r"committed", 0),
        ("new design", r"new design", 0),
        ("first, second, third, fourth question of Section 1", r"(?:second|third|fourth) question", 0),
    ]
    for name, rx, n_sub in rows:
        w("| %s | %d | %d |" % (name, len(re.findall(rx, olds)) - len(re.findall(rx, news)), n_sub))
    w("")
    w("\"committed\" is kept where it describes a commit of labels, rules or code to the repository (S4.1, S5.1, S6, S8.1, S8.2, S8.4, Tables SC4 and SE4); it is replaced by \"recorded\" where it describes an expectation.")
    w("")
    w("Every per-passage rewrite (old text -> new text, each asserted by the script to match the stated number of times):")
    w("")
    w("| # | Kind | Old text (start) | New text (start) | Count |")
    w("| --: | :-- | :-- | :-- | --: |")
    for i, (g, old, new, n) in enumerate(log["passages"], 1):
        w("| %d | %s | %s | %s | %d |" % (i, g, short(old), short(new), n))
    w("")
    w("### 4.3 \"the classifier\" -> \"the re-implemented classifier\" at first use in each section")
    w("")
    w("| Section | Action | Context |")
    w("| :-- | :-- | :-- |")
    for name, act, ctx in log["first_use"]:
        w("| %s | %s | %s |" % (name, act, short(ctx, 150)))
    w("")
    w("### 4.4 Citations")
    w("")
    w("Rule: a parenthesis that holds only integers between 1 and %d, separated by \", \" or joined in an ascending range by a hyphen or an en dash, is a citation and becomes `[@n]` or `[@n; @m]`, with ranges written out. Exceptions: in a pipe-table row a parenthesis that follows a digit or \"%%\" is a value, not a citation (recall in Table S6, posterior share in Table S7); the listed passage `%s` (counts of right, wrong and split labels). The \"Source\" columns of Tables S2 and S3 hold bare reference numbers and are converted cell by cell. Three citations that sit inside a longer parenthesis are converted by per-passage rewrites (kind F)." % (N_REFS, CITE_NOT[0]))
    w("")
    w("| Kind | Count |")
    w("| :-- | --: |")
    w("| Parentheses converted | %d |" % sum(1 for x in log["cite"] if x[0] == "parenthesis"))
    w("| Source-column cells converted | %d |" % sum(1 for x in log["cite"] if x[0] == "source column"))
    w("| Parentheses matched by the pattern and left, as values in table cells | %d |" % sum(1 for x in log["cite_skip"] if x[0] == "value in a table cell"))
    w("| Parentheses left by the listed exception | %d |" % sum(1 for x in log["cite_skip"] if x[0] == "listed exception"))
    w("| Parentheses left because a number is outside 1 to %d | %d |" % (N_REFS, sum(1 for x in log["cite_skip"] if x[0].startswith("not a list"))))
    w("")
    w("All conversions, for checking by hand:")
    w("")
    w("| # | Old | Context |")
    w("| --: | :-- | :-- |")
    for i, (kind, old, ctx) in enumerate(log["cite"], 1):
        w("| %d | `%s` | %s |" % (i, old, short(ctx, 90)))
    w("")
    w("Left unconverted:")
    w("")
    w("| Why | Text | Context |")
    w("| :-- | :-- | :-- |")
    for why, old, ctx in log["cite_skip"]:
        w("| %s | `%s` | %s |" % (why, old, short(ctx, 90)))
    w("")
    w("### 4.5 Numbering")
    w("")
    w("| Rule | Count |")
    w("| :-- | --: |")
    for k, v in log["numbering"].items():
        w("| %s | %d |" % (k, v))
    w("")
    w("Left as they are, because they are numbers of the consortium study and not of this manuscript: " + "; ".join("\"%s\"" % s for s in PROTECT) + ".")
    w("")
    w("References to material that is now in the main text only (`[[Main: …]]`):")
    w("")
    for m in sorted(set(re.findall(r"\[\[Main: [^\]]+\]\]", text))):
        if m != "[[Main: …]]":                      # the preamble's explanation of the form
            w("- `%s` (%d)" % (m, text.count(m)))
    w("")
    w("New-source citation placeholders: " + ", ".join("`%s`" % m for m in sorted(set(re.findall(r"\[@NEW: [^\]]+\]", text)))) + ".")
    w("")
    w("## 5. Old terms left in supplement_r2.md")
    w("")
    w("Searched without regard to case. The script stops if an occurrence has no stated reason.")
    w("")
    w("| Term | Occurrences left | Context | Reason it may stay |")
    w("| :-- | --: | :-- | :-- |")
    for name, hits in checks["old_terms"].items():
        if not hits:
            w("| %s | 0 | | |" % name)
        for ctx, why in hits:
            w("| %s | %d | %s | %s |" % (name, len(hits), short(ctx, 120), why))
    w("")
    w("## 6. Known slips")
    w("")
    w("| Slip | Found | Fix in the supplement |")
    w("| :-- | :-- | :-- |")
    w("| Table 13, local condensation at Tier-1 noise, matched ensemble, present credit 0.45 | yes (manuscript.md, row \"Local condensation, Tier-1\") | 0.44 |")
    w("| Table 13, photochemical at JWST precision, re-implemented classifier, present credit 0.24 | yes (row \"Photochemical, JWST\") | 0.23 |")
    w("| Section 2.6, \"No free retrieval prints a CH₄ limit\" for WASP-39 b | yes | qualified: Niraula et al. `[@NEW: Niraula 2023]` print 10⁻⁵·⁵⁵ |")
    w("| Schlawin et al. significance | yes (Section 2.6, \"3.3σ jointly\" for GJ 1214 b; reference 86) | quoted as 3.3 and 3.6σ in the abstract and 3.3 and 3.8σ in the text of the source, from `r2_literature_notes.md` |")
    w("")
    w("Further slips of manuscript.md met while assembling, for the main text as well:")
    w("")
    w("- Appendix E, \"The grid scores through the full conversion\": \"Table E6 gives the scores\" names the wrong table; the scores are in Table E1. Fixed in the supplement (Table SE1).")
    w("- Section 3.4, \"Muting\": \"(1.5, 1.4-1.6; the largest water feature of the set, 88)\" for WASP-96 b. Reference 88 is Bell et al. (2023) on WASP-80 b; Table 2 gives reference 91 for WASP-96 b, and 88 is also WASP-96 b's number of measured bins in Table D1. Corrected to `[@91]`, the source of WASP-96 b's spectrum (Radica et al., 2023).")
    w("- Table E4, row \"Committed\": the routing method's present credit is 7.1 of 34, where Section 3.7 and Table C1 (row R4) give 7.2. Not changed.")
    w("- Table C2 gives the posterior share of clean errors as 25 / 22 / 20 / 20 %, where Table 7 gives 25 / 20 / 20 / 19 %. Not changed.")
    w("- Table 15 has no column for calling every label absent. One was added in Table S15 from counts already in the manuscript (38, 16, 10, 64, 54 absent labels).")
    w("")
    with open(MAP, "w", encoding="utf-8") as f:
        f.write("\n".join(o))


if __name__ == "__main__":
    main()
