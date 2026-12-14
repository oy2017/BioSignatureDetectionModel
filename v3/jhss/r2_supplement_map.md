# Map of the supplement of the second revision

Written by `r2_build_supplement.py` together with `supplement_r2.md`. Do not edit either file by hand; change the script and run it again (`~/tfenv/bin/python r2_build_supplement.py`).

## 1. Counts

| Quantity | manuscript.md | supplement_r2.md |
| :-- | --: | --: |
| Pipe-table blocks (Table E2 has two) | 35 | 35 |
| Table captions | 34 | 34 |
| Figure image lines | 6 | 6 |
| Figure captions | 6 | 6 |
| Words | 51992 | 44300 |

Dangling references found by the script: 0. The script stops if it finds an old section, appendix, table, figure or equation number, a reference to a supplementary section, table, figure or equation that has no head, caption or definition, or a citation outside 1 to 124.

## 2. Sections: old location -> new location

| Old location (manuscript.md) | New location |
| :-- | :-- |
| Title, authors, Abstract, keywords | Main text only |
| 1. Introduction | Main text only |
| 2. Materials and Methods (heading) | Dropped (heading only) |
| 2.1 The published design and its re-implementation | S1.1 (not named in the brief; placed here so that the definitions of learner, classifier, design and the planet counts stay on the record) |
| 2.2 Forward model, noise and deviations | S2.1 |
| 2.3 The departures and the stress test | S2.2 |
| 2.4 Identifiability: which labels a spectrum decides | S3.1 |
| 2.5 The two error classes | S3.2 |
| 2.6 Real JWST spectra on the Ariel grid | S4.1 |
| 2.7 The routing method: flags, remedies and how they were scored | S5.1 |
| 2.8 Retrieval fallbacks and the selection simulation | S7.1 |
| 2.9 Expectations committed before the runs | S10.1 |
| 2.10 The corrections, and a new design | S8.1 |
| 3. Results (heading) | Dropped (heading only) |
| 3.1 Reproduction of the published accuracies | S1.2 |
| 3.2 Identifiability at Tier-1 precision | S3.3 |
| 3.3 The two error classes under each departure | S2.3 |
| 3.4 Real JWST spectra: what the classifier finds and where it fails | S4.2 |
| 3.5 A routing method, and its test on new planets | S5.2 |
| 3.6 The retrieval as fallback, against the existing methods | S7.2 |
| 3.7 A new design: the matched ensemble | S8.2 |
| 4. Discussion: What the two classes mean for Tier-2 selection | Main text only |
| 4. Discussion: Real spectra against the training prior (two paragraphs) | Main text only |
| 4. Discussion: Why confidence rules fail and when a shift flag helps (two paragraphs) | Main text only |
| 4. Discussion: What the routing method and the matched ensemble claim (four paragraphs) | Main text only |
| 4. Discussion: Beyond Ariel | Main text only |
| 4. Discussion: What the mission can use | Main text only |
| 4. Discussion: Expectations | S10.4 |
| 4. Discussion: Limitations of the identifiability measure (three paragraphs) | S3.5 |
| 4. Discussion: Limitations of the departures and the simulations (three paragraphs) | S11.1 |
| 4. Discussion: Limitations of the real panel and the routing method (three paragraphs) | S11.2 |
| 4. Discussion: Scope | S11.3 |
| 5. Conclusion | Main text only |
| Acknowledgements | Main text only |
| Data and Code Availability | Main text only |
| Appendix A. Published and re-implemented accuracies | S1.3 |
| Appendix B. A second classifier | S9 |
| Appendix C (heading) | Dropped (heading only); the appendix is split as follows |
| Appendix C: Table C1 | S10.2 |
| Appendix C: Table C2; Sampler convergence | S3.4 |
| Appendix C: The clean-spectrum budget in detail; Recognising undecidable labels in detail; Table C3; The fallback retrievals on noisy realisations | S7.3 |
| Appendix C: Table C4 | S10.3 |
| Appendix C: A stratified margin rule | S8.4 |
| Appendix D. The flags in detail | S6 |
| Appendix E (heading) | Dropped (heading only); the appendix is split as follows |
| Appendix E: opening sentence | S5.3 (rewritten) |
| Appendix E: The grid scores through the full conversion; Tables E1 to E4 | S8.3 |
| Appendix E: Panel construction in detail; Table E5; HIP 67522 b | S4.3 |
| Appendix E: The remedies to What the later batches show; Tables E6 to E9 | S5.3 |
| Appendix E: The per-reduction design, and a test on a further 17 labels | S8.4 |
| Abbreviations and notation | Abbreviations and notation |
| References | Main text only (cited as [@n]) |

Blocks as the script takes them (lines of manuscript.md, first to last):

| Block | Lines | Placed under |
| :-- | :-- | :-- |
| 2.1 | 37-44 | S1.1 |
| 2.2 | 45-52 | S2.1 |
| 2.3 | 53-81 | S2.2 |
| 2.4 | 82-99 | S3.1 |
| 2.5 | 100-108 | S3.2 |
| 2.6 | 109-183 | S4.1 |
| 2.7 | 184-230 | S5.1 |
| 2.8 | 231-248 | S7.1 |
| 2.9 | 249-254 | S10.1 |
| 2.10 | 255-285 | S8.1 |
| 3.1 | 288-295 | S1.2 |
| 3.2 | 296-333 | S3.3 |
| 3.3 | 334-421 | S2.3 |
| 3.4 | 422-473 | S4.2 |
| 3.5 | 474-506 | S5.2 |
| 3.6 | 507-568 | S7.2 |
| 3.7 | 569-668 | S8.2 |
| 4.exp | 693-694 | S10.4 |
| 4.lim-id | 695-700 | S3.5 |
| 4.lim-dep | 701-706 | S11.1 |
| 4.lim-real | 707-712 | S11.2 |
| 4.scope | 713-714 | S11.3 |
| A | 732-773 | S1.3 |
| B | 774-777 | S9 |
| C.t1 | 780-888 | S10.2 |
| C.t2 | 889-905 | S3.4 |
| C.budget | 906-928 | S7.3 |
| C.t4 | 929-941 | S10.3 |
| C.strat | 942-943 | S8.4 |
| D | 944-1032 | S6 |
| E.intro | 1035-1036 | S5.3 |
| E.checks | 1037-1089 | S8.3 |
| E.panel | 1090-1121 | S4.3 |
| E.routing | 1122-1223 | S5.3 |
| E.perred | 1224-1225 | S8.4 |
| abbr | 1226-1229 | abbr |
| not placed: title, authors, Abstract, keywords, Section 1 and the heading of Section 2 | 1-36 | — |
| not placed: heading of Section 3 | 286-287 | — |
| not placed: Section 4, heading and the six paragraphs before 'Expectations' | 669-692 | — |
| not placed: Section 5, Acknowledgements, Data and Code Availability | 715-731 | — |
| not placed: heading of Appendix C | 778-779 | — |
| not placed: heading of Appendix E | 1033-1034 | — |
| not placed: References | 1230-1356 | — |

Blocks placed outside the section the brief names as their source: Section 2.1 (S1.1, not named in the brief); Table C2 and the sampler-convergence paragraph of Appendix C (S3.4, with the reference retrieval); the budget, recognition and noisy-fallback paragraphs and Table C3 of Appendix C (S7.3, with the selection simulation); the stratified margin rule of Appendix C (S8.4); the panel-construction paragraph, Table E5 and the HIP 67522 b paragraph of Appendix E (S4.3, with the label audit); the grid-score checks and Tables E1 to E4 of Appendix E, and its paragraph on the per-reduction design and the 17 further labels (S8.3 and S8.4, with the matched ensemble). Section 2.10's paragraph on the corrections stays in S8.1.

## 3. Tables and figures: old -> new

| Old | New | Supplementary section |
| :-- | :-- | :-- |
| Table 1 | Table S1 | S2.2 |
| Table 2 | Table S2 | S4.1 |
| Table 3 | Table S3 | S5.1 |
| Table 4 | Table S4 | S3.3 |
| Table 5 | Table S5 | S2.3 |
| Table 6 | Table S6 | S2.3 |
| Table 7 | Table S7 | S2.3 |
| Table 8 | Table S8 | S4.2 |
| Table 9 | Table S9 | S4.2 |
| Table 10 | Table S10 | S5.2 |
| Table 11 | Table S11 | S7.2 |
| Table 12 | Table S12 | S7.2 |
| Table 13 | Table S13 | S8.2 |
| Table 14 | Table S14 | S8.2 |
| Table 15 | Table S15 | S8.2 |
| Table 16 | Table S16 | S8.2 |
| Table A1 | Table SA1 | S1.3 |
| Table A2 | Table SA2 | S1.3 |
| Table C1 | Table SC1 | S10.2 |
| Table C2 | Table SC2 | S3.4 |
| Table C3 | Table SC3 | S7.3 |
| Table C4 | Table SC4 | S10.3 |
| Table D1 | Table SD1 | S6 |
| Table D2 | Table SD2 | S6 |
| Table D3 | Table SD3 | S6 |
| Table E1 | Table SE1 | S8.3 |
| Table E2 | Table SE2 | S8.3 |
| Table E3 | Table SE3 | S8.3 |
| Table E4 | Table SE4 | S8.3 |
| Table E5 | Table SE5 | S4.3 |
| Table E6 | Table SE6 | S5.3 |
| Table E7 | Table SE7 | S5.3 |
| Table E8 | Table SE8 | S5.3 |
| Table E9 | Table SE9 | S5.3 |
| Figure 1 (`figures/note_fig1_reproduction.png`) | Figure S1 (same file) | S1.2 |
| Figure 2 (`figures/note_fig3_haze.png`) | Figure S2 (same file) | S2.3 |
| Figure 3 (`figures/fig4_identifiability.png`) | Figure S3 (same file) | S2.3 |
| Figure 4 (`figures/fig5_muting.png`) | Figure S4 (same file) | S4.2 |
| Figure 5 (`figures/fig6_budget.png`) | Figure S5 (same file) | S7.2 |
| Figure 6 (`figures/fig7_grids.png`) | Figure S6 (same file) | S8.2 |
| Equations (eq1) to (eq5) | (eqS1) to (eqS5) | S3.1, S4.1, S6, S6, S6 |

Figure files and old terms in their drawn labels, from the plotting scripts in `../plots/`:

| Figure | File | Script | Drawn labels |
| :-- | :-- | :-- | :-- |
| S1 | `figures/note_fig1_reproduction.png` | `../plots/note_fig1_reproduction.py` | no old term found in the script |
| S2 | `figures/note_fig3_haze.png` | `../plots/note_fig3_haze.py` | no old term found in the script |
| S3 | `figures/fig4_identifiability.png` | `../plots/fig4_identifiability.py` | OLD TERMS DRAWN: y-axis labels "Labels Decidable (%)" (panel a) and "Errors Recoverable (%)" (panel b); to be regenerated |
| S4 | `figures/fig5_muting.png` | `../plots/fig5_muting.py` | no old term found in the script |
| S5 | `figures/fig6_budget.png` | `../plots/fig6_budget.py` | no old term found in the script |
| S6 | `figures/fig7_grids.png` | `../plots/fig7_grids.py` | no old term found in the script |

## 4. Edits, with counts

### 4.1 Listed substitutions (regular expressions)

| Pattern | Replacement | Count |
| :-- | :-- | --: |
| Table 7 row, clean, recall: `^\\| Clean: recall on decidable present labels \\|` | \| Clean: recall on confidently recoverable present labels \| | 1 |
| Table 7 rows, departures, recall: `^(\\| (?:Haze\|Spots\|Deck\|Noise × [23])): recall on decidable present labels \\|` | …: recall on present labels the test resolves \| | 5 |
| Table 7 row, clean, all errors: `^\\| Clean: all errors recoverable, Δχ² \(posterior\) \\|` | \| Clean: all errors on confidently recoverable labels, Δχ² (posterior) \| | 1 |
| Table 7 rows, departures, introduced errors: `^(\\| (?:Haze\|Spots\|Deck\|Noise × [23])): introduced errors recoverable \\|` | …: introduced errors on labels the test resolves \| | 5 |
| Table 7 rows, departures, all errors: `^(\\| (?:Haze\|Spots\|Deck\|Noise × [23])): all errors recoverable \\|` | …: all errors on labels the test resolves \| | 5 |
| predicted decidability (name of a candidate diagnostic): `\bpredicted decidability\b` | predicted posterior assurance | 5 |
| Predicted decidability (table row): `\bPredicted decidability\b` | Predicted posterior assurance | 1 |
| for separating the two error classes: `for separating the two error classes` | for separating errors on confidently recoverable labels from errors on unresolved labels | 2 |
| error classes (remaining): `\berror classes\b` | label categories of the errors | 4 |
| undecidable: `\bundecidable\b` | unresolved | 33 |
| Undecidable: `\bUndecidable\b` | Unresolved | 10 |
| decidable: `\bdecidable\b` | confidently recoverable | 17 |

### 4.2 Per-passage rewrites, by kind

| Kind | Passages |
| :-- | --: |
| Terminology (style sheet section 2, R1): decidable, undecidable, misled, recoverable, irrecoverable, settle, decide | 48 |
| Departures (R9): no error under a departure classed by the clean-spectrum posterior | 18 |
| Claims (style sheet section 3): no information limit, descriptive real-spectrum results, graded causes, comparators, diagnostic objective, all-absent score | 35 |
| Expectations (R11): committed expectations -> recorded expectations; the registry statement | 13 |
| Cross-references that needed a decision (old Sections 1 and 4, Appendices C and E, which are split) | 25 |
| Known slips fixed in the supplement | 5 |
| Citations whose form the general rule does not cover | 3 |
| Structure | 2 |
| All | 149 |

Old terms removed by the per-passage rewrites (occurrences in the old text of the rewritten passages minus occurrences in their new text), beside those removed by the listed substitutions:

| Old term | In rewritten passages | By listed substitution |
| :-- | --: | --: |
| undecidable / Undecidable | 28 | 43 |
| decidable / Decidable (not undecidable) | 18 | 23 |
| decidability / undecidability | 19 | 6 |
| undecided | 6 | 0 |
| decided / decides / decide (of a spectrum, the retrieval or the literature) | 22 | 0 |
| misled / Misled / misleads | 9 | 0 |
| irrecoverable | 7 | 0 |
| recoverable (not irrecoverable, not confidently recoverable) | 47 | 11 |
| error class(es) / the two classes / each class (of errors) | 8 | 6 |
| ceiling | 6 | 0 |
| the limit / limits (as an information limit or a pipeline constraint) | 3 | 0 |
| settle / unsettled | 9 | 0 |
| committed (of expectations) | 14 | 0 |
| new design | 3 | 0 |
| first, second, third, fourth question of Section 1 | 4 | 0 |

"committed" is kept where it describes a commit of labels, rules or code to the repository (S4.1, S5.1, S6, S8.1, S8.2, S8.4, Tables SC4 and SE4); it is replaced by "recorded" where it describes an expectation.

Every per-passage rewrite (old text -> new text, each asserted by the script to match the stated number of times):

| # | Kind | Old text (start) | New text (start) | Count |
| --: | :-- | :-- | :-- | --: |
| 1 | X | The photometric and NIRSpec channels were not checked (Section 4). | The photometric and NIRSpec channels were not checked (Supplementary Section S11.1). | 1 |
| 2 | F | ("learner-spread"; 69) | ("learner-spread") (69) | 1 |
| 3 | F | ("k-NN distance"; 71) | ("k-NN distance") (71) | 1 |
| 4 | X | A held-out check is reported in Section 4. | A held-out check is reported in Supplementary Section S11.1. | 1 |
| 5 | D | This subsection asks which part of each departure's cost the spectra could have spared the classifier; the tw… | This subsection reports the cost of each departure to the re-implemented classifier and, with the departure i… | 1 |
| 6 | D | With the departure in the counterfactual model, haze and spots left the labels about as decidable as on clean… | With the departure in the counterfactual model at its true strength, the Δχ² test resolved about as many labe… | 1 |
| 7 | D | held at their true coverage and temperature, the decidable fractions moved by 0.5 to 2.5 points. | held at their true coverage and temperature, the resolved fractions moved by 0.5 to 2.5 points. | 1 |
| 8 | D | With this deck held at its true pressure, the loss of decidability fell almost entirely on absent labels. Dec… | With this deck held at its true pressure, the loss of resolved labels fell almost entirely on absent labels. … | 1 |
| 9 | D | **Table 7.** Error classes of the classifier under each departure (threshold 10⁻⁴; mean over the four learner… | **Table 7.** Label categories of the re-implemented classifier's errors under each departure (threshold 10⁻⁴;… | 1 |
| 10 | D | By the pooled thresholds, the errors the haze introduced were four fifths recoverable for CH₄, CO₂ and NH₃ an… | By the pooled thresholds, four fifths of the errors the haze introduced for CH₄, CO₂ and NH₃, and two thirds … | 1 |
| 11 | D | **Figure 3.** The two error classes. (a) Fraction of labels decidable at Tier-1 precision by the calibrated Δ… | **Figure 3.** The label categories under each departure. (a) Fraction of labels resolved at Tier-1 precision … | 1 |
| 12 | D | (b) Share of errors recoverable by the same test: all errors on clean spectra, | (b) Share of errors on labels the same test resolves: all errors on clean spectra, | 1 |
| 13 | T | This section defines when a spectrum decides a label and describes the two tests used to measure it: a cheap … | This section defines when a label is resolved at level *q* under a stated model and prior, and describes the … | 1 |
| 14 | T | If the search misses the minimum, Δχ² is inflated and decidability overstated. | If the search misses the minimum, Δχ² is inflated and the resolved share overstated. | 1 |
| 15 | T | They are also reported with decidability defined by a Bayes factor above 19 relative to the prior odds, | They are also reported with a label counted as resolved when its Bayes factor exceeds 19 relative to the prio… | 1 |
| 16 | T | "Undecidable" therefore means not decided at the 0.95 level under this prior and this forward model. A chemic… | "Unresolved" therefore means not resolved at the 0.95 level under this prior and this forward model. A chemic… | 1 |
| 17 | T | Each classifier error was assigned a class according to the decidability of its label on the same spectrum. O… | Each error of the classifier was assigned the category of its label on the same spectrum. On clean spectra a … | 1 |
| 18 | T | Some errors arise from an unlucky noise draw on a decidable label. Such an error is counted as recoverable, a… | Some errors arise from an unlucky noise draw on a confidently recoverable label. Such an error is counted on … | 1 |
| 19 | T | The prevalence of each class is the fraction of the classifier's errors in it. The expectation recorded befor… | The prevalence of each category is the fraction of the classifier's errors in it. The expectation recorded be… | 1 |
| 20 | T | Section 3.4 also reports a weaker, operational sense of recoverable: another learner reading the same spectru… | Section 3.4 also reports a weaker, operational category: an error is called repairable in the operational sen… | 1 |
| 21 | C | **Table 4.** Prevalence of undecidable labels on the 955 POP-I planets at Tier-1 precision, from the posterio… | **Table 4.** Prevalence of unresolved labels on the 955 POP-I planets at Tier-1 precision, from the posterior… | 1 |
| 22 | T | This subsection asks what share of labels the spectra can settle at Tier-1 precision, and where the classifie… | This subsection reports what share of labels is resolved at the 0.95 level under the stated model and prior a… | 1 |
| 23 | T | Decidability was set first by that distance and second by the planet's noise. | Whether a label was resolved depended first on that distance and second on the planet's noise. | 1 |
| 24 | T | The priors agreed on decidability for 92-95 % of labels, and no label was misled under either. | The priors agreed on whether a label was resolved for 92-95 % of labels, and no label was confidently misclas… | 1 |
| 25 | T | On this population, more of the re-implemented classifier's errors were recoverable: 56 % fell on undecidable… | On this population, more of the re-implemented classifier's errors lay on confidently recoverable labels: 56 … | 1 |
| 26 | E | This run had no committed expectation for the prevalence, but it had one for the split. | This run had no recorded expectation for the prevalence, but it had one for the split. | 1 |
| 27 | T | Only 19-25 % fell on labels the spectrum decides, and effectively none on a label the spectrum decides the ot… | Only 19-25 % fell on confidently recoverable labels, and effectively none on a confidently misclassified labe… | 1 |
| 28 | T | It shows that a sizeable share of the error on unsettled labels can be removed. | It shows that a sizeable share of the error on unresolved labels can be removed. | 1 |
| 29 | T | The decidable fractions changed by at most 6 points, while 5-11 % of labels lost decidability and 5-12 % gain… | The confidently recoverable fractions changed by at most 6 points, while 5-11 % of labels ceased to be confid… | 1 |
| 30 | T | Of these, 18.5 % were recoverable by the noise-free posterior and 14.9 % were decidable by the noisy one. | Of these, 18.5 % lay on labels confidently recoverable by the noise-free posterior and 14.9 % on labels confi… | 1 |
| 31 | T | The recoverable share defined by the noise-free posterior is therefore an upper bound. | The share of errors on confidently recoverable labels, as defined by the noise-free posterior, is therefore a… | 1 |
| 32 | T | This is about the 1 % rate at which a calibrated posterior is confidently wrong on data. | This is about the 1 % rate at which a calibrated posterior confidently misclassifies a label on data. | 1 |
| 33 | D | beside the pooled thresholds of Table 7: thresholds, the recoverable share of the classifier's clean errors b… | beside the pooled thresholds of Table 7: thresholds, the share of the classifier's clean errors on confidentl… | 1 |
| 34 | T | \| Clean errors recoverable: pooled / class-conditional / posterior \| | \| Clean errors on confidently recoverable labels: pooled / class-conditional / posterior \| | 1 |
| 35 | D | \| Haze: introduced errors recoverable, pooled / class-conditional \| | \| Haze: introduced errors on labels the test resolves, pooled / class-conditional \| | 1 |
| 36 | T | Ten labels (5 %) changed decidability at 0.95 under the seed, five each way, and seven under the live points,… | Ten labels (5 %) moved between confidently recoverable and unresolved at 0.95 under the seed, five each way, … | 1 |
| 37 | C | **Limitations of the identifiability measure.** Every retrieval-based number in Sections 3.2, 3.3 and 3.6, an… | **Limitations of the reference retrieval and the label categories.** The reference retrieval is a reference r… | 1 |
| 38 | T | under departures the test's classes are diagnostics (Section 2.5). | under departures the test's categories are diagnostics (Section 2.5). | 1 |
| 39 | T | They also rest on the Δχ² test, which on clean spectra credits more errors as recoverable than the posterior … | They also rest on the Δχ² test, which on clean spectra places more errors on confidently recoverable labels t… | 1 |
| 40 | T | They moved no label across 0.5 and changed decidability for at most 5 % of labels. | They moved no label across 0.5 and changed the category of at most 5 % of labels. | 1 |
| 41 | X | they share one offset and were fitted as a single mode (Appendix E). A mode that overlapped | they share one offset and were fitted as a single mode (Supplementary Section S4.3). A mode that overlapped | 1 |
| 42 | X | No stellar-contamination correction was applied beyond each source paper's own (Section 4). | No stellar-contamination correction was applied beyond each source paper's own (Supplementary Section S11.2). | 1 |
| 43 | X | with a sensitivity matrix of 24 configurations (Appendix E). | with a sensitivity matrix of 24 configurations (Supplementary Section S4.3). | 1 |
| 44 | K | No free retrieval prints a CH₄ limit. The CH₄ label therefore rests on the 3σ limit of 5 × 10⁻⁶ from the equi… | No free retrieval prints a CH₄ limit, with one exception: Niraula et al. [@NEW: Niraula 2023] print a CH₄ abu… | 1 |
| 45 | K | They are GJ 1214 b's CH₄ and CO₂ (2.0 and 2.4σ alone, 3.3σ jointly) and TOI-732 c's CH₄ | They are GJ 1214 b's CH₄ and CO₂ (2.0 and 2.4σ alone; for the two gases jointly against a flat line, the sour… | 1 |
| 46 | X | These two labels were withdrawn after the verdicts were known (Appendix E). | These two labels were withdrawn after the verdicts were known (Supplementary Section S4.3). | 1 |
| 47 | X | (`results/jwst_panel/label_sources.csv`; counts in Appendix E). | (`results/jwst_panel/label_sources.csv`; counts in Supplementary Section S4.3). | 1 |
| 48 | X | (59 labels; `label_sensitivity.py`, Appendix E). | (59 labels; `label_sensitivity.py`, Supplementary Section S5.3). | 1 |
| 49 | C | This section answers the second question of Section 1. It reads real JWST spectra, converted to the classifie… | This section reports how the re-implemented classifier behaves on real JWST spectra ([[Main: real spectra and… | 1 |
| 50 | T | the classifier agreed with the published composition (24, 25, 29, 30, 78) on every label the literature decid… | the classifier agreed with the published composition (24, 25, 29, 30, 78) on every label the literature fixes. | 1 |
| 51 | C | Under the training prior at the Tier-1 σ, the retrieval decided CH₄ absent. It gave H₂O a p_true of 0.0006, a… | Under the training prior at the Tier-1 σ, the reference retrieval placed CH₄ confidently in the absent class.… | 1 |
| 52 | T | After the two withdrawals of Section 2.6, the literature decides 64 labels over the 26 reductions: 38 absent … | After the two withdrawals of Section 2.6, the literature fixes 64 labels over the 26 reductions: 38 absent an… | 1 |
| 53 | T | Bins with no data are filled flat, and that alone misled the re-implemented classifier. | Bins with no data are filled flat, and that alone made the re-implemented classifier miss present labels. | 1 |
| 54 | T | In the operational sense of Section 2.5, these errors are recoverable. | In the operational sense of Section 2.5, these errors are repairable. | 1 |
| 55 | F | the largest water feature of the set, 88) | the largest water feature of the set [@91]) | 1 |
| 56 | X | Aerosol training recovered five of the shape losses (Appendix E). | Aerosol training recovered five of the shape losses (Supplementary Section S5.3). | 1 |
| 57 | C | HIP 67522 b's false CO₂, on which no flag fires, is not explained by these tests (Appendix E). | HIP 67522 b's false CO₂, on which no flag fires, is not explained by these tests (Supplementary Section S4.3)… | 1 |
| 58 | T | No present label was decided right, and the highest p_true of any present label was 0.37. | No present label was confidently recoverable, and the highest p_true of any present label was 0.37. | 1 |
| 59 | C | By the posterior definition of Section 2.5 under this prior, one of the classifier's 16 wrong labels is recov… | By the posterior definition of Section 2.5 under this prior, one of the classifier's 16 wrong labels is confi… | 1 |
| 60 | T | **Table 9.** The real panel retrieved under the training prior: labels decided right (p_true > 0.95), undecid… | **Table 9.** The real panel retrieved under the training prior: labels confidently recoverable (p_true > 0.95… | 1 |
| 61 | T | \| Present: right / undecided / wrong \| Absent: right / undecided / wrong \| | \| Present: confidently recoverable / unresolved / confidently misclassified \| Absent: confidently recoverab… | 1 |
| 62 | C | The routing method was the first answer to the third question of Section 1. | The routing method was the first attempt at a diagnostic that recognises when the re-implemented classifier i… | 1 |
| 63 | T | On the real panel, the score covers all 64 labels the literature decides. | On the real panel, the score covers all 64 labels the literature fixes. | 1 |
| 64 | X | The rule, its code and six expectations (Appendix C, rows H1-H6) were committed before | The rule, its code and six expectations (Table C1, rows H1-H6) were committed to the repository before | 1 |
| 65 | C | It addresses only those misses of Section 3.4 that another input or training population can find, which are r… | It addresses only those misses of Section 3.4 that another input or training population can find, which are r… | 1 |
| 66 | C | the routing method scored 52.0 of 64 at JWST precision, with none withheld. That is 8.5 labels above the re-i… | the routing method scored 52.0 of 64 at JWST precision, with none withheld. That is 8.5 labels above the re-i… | 1 |
| 67 | D | removed mostly recoverable errors, as classed by the clean-spectrum posterior. Under the column-filling haze,… | removed mostly errors on labels resolved on the clean spectrum. Under the column-filling haze, it removed 315… | 1 |
| 68 | X | among them the positive gain (Appendix C, rows H1-H6). | among them the positive gain (Table C1, rows H1-H6). | 1 |
| 69 | S | This appendix gives the detail summarised in Section 3.5: the present labels the re-implemented classifier mi… | This subsection gives the detail summarised in Section 3.5: the remedies, the two flags, every design's score… | 1 |
| 70 | D | Classed by the clean-spectrum posterior, retraining's gain was mostly the removal of recoverable errors: unde… | Classed by the clean-spectrum posterior, which ignores information a departure removes, retraining's gain was… | 1 |
| 71 | X | both are used because they fire on different real reductions (Appendix E). | both are used because they fire on different real reductions (Supplementary Section S5.3). | 1 |
| 72 | X | were committed before they were computed (Appendix C, rows F1-F3) | were committed before they were computed (Table C1, rows F1-F3) | 1 |
| 73 | T | The third is the retrieval's own undecidability, the unattainable best ordering. | The third is the ordering by the retrieval's own unresolved labels, the unattainable best ordering. | 1 |
| 74 | X | Section 3.6 and Appendix C measure this difference on the 200-planet subsample. | Supplementary Sections S7.2 and S7.3 measure this difference on the 200-planet subsample. | 1 |
| 75 | E | Expectations for this test were committed after a pilot and before any population result (Appendix C). | Expectations for this test were recorded after a pilot and before any population result (Table C1, rows M1-M5… | 1 |
| 76 | C | This section tests the existing methods of the third question (Section 1) in simulation. | This section tests the existing methods in simulation ([[Main: consequences for target selection]]). | 1 |
| 77 | D | Figure 3c compares the two retrievals. The haze removed nothing the labels needed; the clear-model retrieval'… | Figure 3c compares the two retrievals. On the same hazed spectra the free-haze retrieval found 222 of those 2… | 1 |
| 78 | X | and left the clear-model retrieval's where its model had put them (Appendix C). | and left the clear-model retrieval's where its model had put them (Supplementary Section S7.3). | 1 |
| 79 | T | They sent the retrieval to the undecidable labels, where it reads the right way on 81-86 % of them but where,… | They sent the retrieval to the unresolved labels, where it reads the right way on 81-86 % of them but where, … | 1 |
| 80 | C | An ordering by the measured Δχ², the ceiling of any such recogniser, saved only about four of 359 CH₄ targets… | An ordering by the measured Δχ², the best ordering such a recogniser could reach, saved only about four of 35… | 1 |
| 81 | X | The full comparison is in Appendix C. | The full comparison is in Supplementary Section S7.3. | 1 |
| 82 | S | The calibrated thresholds are used everywhere below. | The calibrated thresholds are used throughout this supplement. | 1 |
| 83 | C | by the Mahalanobis rule, it held 73 and 7 %. | by the Mahalanobis rule, it held 73 and 7 %. In targets lost, however, the optical-excess flag did not beat t… | 1 |
| 84 | C | The limit on the routed pipeline was therefore the budget, not the fallback. | The routed pipeline was therefore constrained by its budget, not by its fallback. | 1 |
| 85 | E | Of the expectations committed after the pilot, three were met in full and two in part (Table C1). | Of the expectations recorded after the pilot, three were met in full and two in part (Table C1). | 1 |
| 86 | X | Its top 20 % held 60 % of hazed and 10 % of clean planets (other rules in Appendix E). | Its top 20 % held 60 % of hazed and 10 % of clean planets (other rules in Supplementary Section S5.3). | 1 |
| 87 | T | but at 60 % slots the decided-present and undecidable planets largely fit the queue already (below), | but at 60 % slots the planets with a confidently recoverable present label and those with an unresolved label… | 1 |
| 88 | T | The retrieval paid off on the planets the classifier was confidently wrong about, which no rule found. | The retrieval paid off on the planets on which the classifier was wrong with high confidence, which no rule f… | 1 |
| 89 | T | Predicted from bulk features, decidability reached an AUROC of only 0.61-0.66 for undecidable labels (0.47-0.… | The predicted posterior assurance, a regressor on bulk features, reached an AUROC of only 0.61-0.66 for unres… | 1 |
| 90 | C | The ceiling of any such recogniser is the measured Δχ² ordering (Table C3), | The best ordering such a recogniser could reach is the measured Δχ² ordering (Table C3), | 1 |
| 91 | T | for CH₄ the 224 planets decided present and the 310 with undecidable labels fit the 573 Tier-2 slots, | for CH₄ the 224 planets with a confidently recoverable present label and the 310 with unresolved labels fit t… | 1 |
| 92 | T | the retrieval's own undecidability and the measured Δχ², which starts from the true parameters, are not attai… | the ordering by the retrieval's own unresolved labels and the measured Δχ², which starts from the true parame… | 1 |
| 93 | T | \| Retrieval's own undecidability (unattainable) \| | \| Retrieval's own unresolved labels (unattainable) \| | 1 |
| 94 | T | decidable fractions changed by 0-4 points, 7-10 % of labels lost decidability and 8-11 % gained it, accuracy … | confidently recoverable fractions changed by 0-4 points, 7-10 % of labels ceased to be confidently recoverabl… | 1 |
| 95 | T | no label changed decidability, and the posterior of the true class agreed | no label changed category, and the posterior of the true class agreed | 1 |
| 96 | C | then describes the new design, the matched ensemble, and how it was chosen and tested. | then describes the matched ensemble and how it was chosen and tested. | 1 |
| 97 | C | **Why a new design.** The routing method keeps | **Why the training population and the recipe were changed.** The routing method keeps | 1 |
| 98 | T | Third, the flat fill itself misleads the learners (Section 3.4). | Third, the flat fill itself makes the learners miss labels (Section 3.4). | 1 |
| 99 | E | Four checks followed, each with its expectation committed first. | Four checks followed, each with its expectation recorded first. | 1 |
| 100 | C | This section answers the fourth question of Section 1: what the matched ensemble of Section 2.10 repairs, wha… | This section reports what the matched ensemble of Section 2.10 repairs, what it leaves, and whether that hold… | 1 |
| 101 | E | a result the committed expectation had rated less likely than not. | a result the recorded expectation had rated less likely than not. | 1 |
| 102 | E | exceeded both the 15 % limit committed beforehand and the 10 % the thresholds were set for. | exceeded both the 15 % limit recorded beforehand and the 10 % the thresholds were set for. | 1 |
| 103 | C | **Against a full retrieval.** A full retrieval scored below the matched ensemble at both precisions, against … | **Against this study's four-gas retrieval.** This study's four-gas retrieval scored below the matched ensembl… | 1 |
| 104 | K | \| Local condensation, Tier-1 \| 0.524 (0.07, 0.01) \| 0.528 (0.17, 0.08) \| 0.535 (0.15, 0.06) \| 0.531 (0.1… | \| Local condensation, Tier-1 \| 0.524 (0.07, 0.01) \| 0.528 (0.17, 0.08) \| 0.535 (0.15, 0.06) \| 0.531 (0.1… | 1 |
| 105 | K | \| Photochemical, JWST \| 0.607 (0.24, 0.01) \| | \| Photochemical, JWST \| 0.607 (0.23, 0.01) \| | 1 |
| 106 | E | The committed expectation was that about 35 % would still be called present without the opacity, | The recorded expectation was that about 35 % would still be called present without the opacity, | 1 |
| 107 | E | A committed expectation also called for the false-present rate | A recorded expectation also called for the false-present rate | 1 |
| 108 | C | **On the real spectra.** These results are descriptive (Section 2.10; Table 15). At Tier-1 noise through JWST… | **On the real spectra.** These results are descriptive (Section 2.10; Table 15). The matched ensemble was dev… | 1 |
| 109 | C | This split was drawn after these scores were seen. | This split was drawn after these scores were seen and is reported as description only. | 1 |
| 110 | C | **Table 15.** Real labels, scored 1 if right, one half if split or withheld and 0 if wrong (the last rows are… | **Table 15.** Real labels, scored 1 if right, one half if split or withheld and 0 if wrong (the last rows are… | 1 |
| 111 | C | \| Labels \| Precision \| Number \| Re-implemented classifier \| AIRS-only input \| Haze+deck-retrained desig… | \| Labels \| Precision \| Number \| Every label absent \| Re-implemented classifier \| AIRS-only input \| Haz… | 1 |
| 112 | C | \| Panel, 23 planets \| JWST \| 64 \| 43.5 \| | \| Panel, 23 planets \| JWST \| 64 \| 38.0 \| 43.5 \| | 1 |
| 113 | C | \| Fourth batch, 12 planets \| JWST \| 24 \| 16.0 \| | \| Fourth batch, 12 planets \| JWST \| 24 \| 16.0 \| 16.0 \| | 1 |
| 114 | C | \| 17 further labels, 12 planets \| JWST \| 17 \| 15.5 \| | \| 17 further labels, 12 planets \| JWST \| 17 \| 10.0 \| 15.5 \| | 1 |
| 115 | C | \| All \| JWST \| 105 \| 75.0 \| | \| All \| JWST \| 105 \| 64.0 \| 75.0 \| | 1 |
| 116 | C | \| Panel, 23 planets \| Tier-1 \| 64 \| 39.6 \| | \| Panel, 23 planets \| Tier-1 \| 64 \| 38.0 \| 39.6 \| | 1 |
| 117 | C | \| Fourth batch, 12 planets \| Tier-1 \| 24 \| 16.2 \| | \| Fourth batch, 12 planets \| Tier-1 \| 24 \| 16.0 \| 16.2 \| | 1 |
| 118 | C | \| Panel and fourth batch \| Tier-1 \| 88 \| 55.8 \| | \| Panel and fourth batch \| Tier-1 \| 88 \| 54.0 \| 55.8 \| | 1 |
| 119 | C | because POP-I draws gases independently with a ceiling of 10⁻², unlike the correlated population. | because POP-I draws gases independently with an upper bound of 10⁻², unlike the correlated population. | 1 |
| 120 | D | \| Errors recoverable / on undecidable labels, matched ensemble \| | \| Errors on labels resolved / unresolved on the clean spectrum, matched ensemble \| | 1 |
| 121 | D | **The two error classes again.** Under every departure, most of the errors the matched ensemble removed were … | **The label categories again.** Under every departure, most of the errors the matched ensemble removed lay on… | 1 |
| 122 | E | The candidate committed beforehand, the distance from the molecule's threshold, did worse. | The candidate recorded beforehand, the distance from the molecule's threshold, did worse. | 1 |
| 123 | X | It was chosen after the grids had been seen, so this result is post hoc (Appendix C). | It was chosen after the grids had been seen, so this result is post hoc (Supplementary Section S8.4). | 1 |
| 124 | C | **On real Ariel targets under equilibrium chemistry.** The second population of Section 3.2 tested whether th… | **On simulated Mission Candidate Sample targets under equilibrium chemistry.** The second population of Secti… | 1 |
| 125 | T | On undecidable labels it made 58.1 ± 2.1 errors against 56.0 ± 2.4, as the two classes predict. | On unresolved labels it made 58.1 ± 2.1 errors against 56.0 ± 2.4, about as many as the classifier. | 1 |
| 126 | E | These expectations were committed beforehand. Its training population shares FastChem | These expectations were recorded beforehand. Its training population shares FastChem | 1 |
| 127 | X | Those labels therefore did not separate the better designs (Appendix E). | Those labels therefore did not separate the better designs (Supplementary Section S8.4). | 1 |
| 128 | X | where the real conversion correlates neighbouring bins (Appendix E, Table E1). | where the real conversion correlates neighbouring bins (Supplementary Section S8.3, Table E1). | 1 |
| 129 | K | Table E6 gives the scores. The ensemble lost 0.003-0.009 of balanced credit, | Table E1 gives the scores. The ensemble lost 0.003-0.009 of balanced credit, | 1 |
| 130 | X | and 59-label judgement-free set (Appendix E, panel construction), each with the fourth batch; | and 59-label judgement-free set (Supplementary Sections S4.3 and S5.3), each with the fourth batch; | 1 |
| 131 | E | This subsection records which tests had their expected outcomes committed to the repository before they were … | This subsection records which tests had their expected outcomes recorded before they were run. The expectatio… | 1 |
| 132 | C | and each step of the new design of Section 2.10 (rows I1-Z4, AB1-AB6 and AD1-AD8). | and each step of the matched ensemble of Section 2.10 (rows I1-Z4, AB1-AB6 and AD1-AD8). | 1 |
| 133 | X | Appendix C lists the expectations with their outcomes, including those not met or never run. It also records … | Table C1 lists the expectations with their outcomes, including those not met or never run. Table C4 records w… | 1 |
| 134 | E | **Table C1.** Expectations written to the repository before their runs, with outcomes. | **Table C1.** Expectations recorded in the repository before their runs, with outcomes. The expectations are … | 1 |
| 135 | C | \| B3 \| The ceiling is ≥ 8 points above the classifier, so most of its clean errors are recoverable \| In pa… | \| B3 \| The reference retrieval's accuracy is ≥ 8 points above the classifier's, so most of its clean errors… | 1 |
| 136 | D | \| B4 \| Under haze ≥ 70 % of the classifier's errors recoverable; under noise × 3 ≤ 30 %; spots between \| | \| B4 \| Under haze ≥ 70 % of the classifier's errors on labels the departure-aware test resolves; under nois… | 1 |
| 137 | T | \| B6 \| WASP-39 b at Tier-1 precision: H₂O and CH₄ labels decidable, CO₂ not \| In part, read on the real sp… | \| B6 \| WASP-39 b at Tier-1 precision: H₂O and CH₄ labels confidently recoverable, CO₂ not \| In part, read … | 1 |
| 138 | T | \| C2 \| Predicted decidability separates the error classes with AUROC ≥ 0.75 \| Not met (0.47-0.63 from bulk… | \| C2 \| Predicted posterior assurance separates errors on confidently recoverable labels from errors on unre… | 1 |
| 139 | D | \| W1 \| Its gain over the re-implemented classifier is mostly recoverable errors, with recoverable errors un… | \| W1 \| Its gain over the re-implemented classifier is mostly errors on labels resolved on the clean spectru… | 1 |
| 140 | T | \| AB3 \| Its decidable errors do not outnumber undecidable ones for CO₂ or NH₃ \| | \| AB3 \| Its errors on confidently recoverable labels do not outnumber those on unresolved labels for CO₂ or… | 1 |
| 141 | D | \| AF3 \| Class-conditional Δχ² thresholds bring the clean recoverable share within 10 points of the posterio… | \| AF3 \| Class-conditional Δχ² thresholds bring the clean share of errors on confidently recoverable labels … | 1 |
| 142 | E | **Expectations.** Of the 104 expectations committed before their runs (Appendix C), 51 were met as written, | **The outcome of the recorded expectations.** Of the 104 expectations recorded before their runs (Table C1), … | 1 |
| 143 | X | and the gains were re-measured on a subset through the full conversion (Section 3.7; Appendix E): they moved … | and the gains were re-measured on a subset through the full conversion (Section 3.7; Supplementary Section S8… | 1 |
| 144 | X | rather than the two thirds of Table E9 (Appendix E). | rather than the two thirds of Table E9 (Supplementary Section S5.3). | 1 |
| 145 | X | Thirteen of the 104 cells carry a departure from the rule or a judgement call (Section 2.6; Appendix E). | Thirteen of the 104 cells carry a departure from the rule or a judgement call (Section 2.6; Supplementary Sec… | 1 |
| 146 | T | The flat fill itself misleads the re-implemented classifier (Section 3.4). | The flat fill itself makes the re-implemented classifier miss present labels (Section 3.4). | 1 |
| 147 | C | have published abundances above the training ceiling of 10⁻² (Table 2). | have published abundances above the training upper bound of 10⁻² (Table 2). | 1 |
| 148 | C | The prevalences are limits under each population, not physical limits. The two populations give undecidable f… | The prevalences hold under each stated population, forward model and prior; they are not information limits. … | 1 |
| 149 | T | q, a decidability level; | q, the level of the posterior decision threshold; | 1 |

### 4.3 "the classifier" -> "the re-implemented classifier" at first use in each section

| Section | Action | Context |
| :-- | :-- | :-- |
| S1 | left: S1.1 defines the classifier and the re-implemented classifier; its first "the classifier" is the consortium's ("whether the classifier input included the three optical points") |  |
| S2 | replaced | s (18, 58-60). Substituting ExoMol cross sections (19) cost the re-implemented classifier 2.9 percentage points (Table 5), which bounds the  |
| S3 | replaced | POP-I, the prior POP-III's, and the main inputs noise-free. The re-implemented classifier's excess error over this reference on the 200 nois |
| S4 | replaced | ue at the measured mean and flagged as filled. A verdict is the re-implemented classifier's call on a label. The number of filled bins is re |
| S5 | none needed |  |
| S6 | none needed |  |
| S7 | replaced | that a pipeline could run on a spectrum instead of trusting the re-implemented classifier's verdict. The two fallbacks are defined on the ha |
| S8 | none needed |  |
| S9 | no occurrence |  |
| S10 | replaced | cies (58 against 86 %) \| \| A4 \| The band metric agrees with the re-implemented classifier on H₂O (present) and CH₄ (absent) \| Met \| \| A5 \| H |
| S11 | replaced | about 0.05 Pa. Its upper layers are therefore not physical. The re-implemented classifier's failure and the flags' firing were re-measured u |

### 4.4 Citations

Rule: a parenthesis that holds only integers between 1 and 124, separated by ", " or joined in an ascending range by a hyphen or an en dash, is a citation and becomes `[@n]` or `[@n; @m]`, with ranges written out. Exceptions: in a pipe-table row a parenthesis that follows a digit or "%" is a value, not a citation (recall in Table S6, posterior share in Table S7); the listed passage `to 26.5 (2, 3, 26)` (counts of right, wrong and split labels). The "Source" columns of Tables S2 and S3 hold bare reference numbers and are converted cell by cell. Three citations that sit inside a longer parenthesis are converted by per-passage rewrites (kind F).

| Kind | Count |
| :-- | --: |
| Parentheses converted | 79 |
| Source-column cells converted | 38 |
| Parentheses matched by the pattern and left, as values in table cells | 28 |
| Parentheses left by the listed exception | 1 |
| Parentheses left because a number is outside 1 to 124 | 1 |

All conversions, for checking by hand:

| # | Old | Context |
| --: | :-- | :-- |
| 1 | `(7)` | Sections 2.2 and 2.5 of the consortium study (7) element by ele |
| 2 | `(52)` | planet of the Ariel Mission Candidate Sample (52), isothermal at |
| 3 | `(53)` | scikit-learn classifiers at default settings (53) were trained f |
| 4 | `(7)` | the whole wavelength range sampled by Ariel" (7), and its figur |
| 5 | `(7)` | esign, the statement in the consortium study (7) (page of the a |
| 6 | `(52)` | planets of the 2026 Mission Candidate Sample (52) \| |
| 7 | `(18, 58)` | rption (p. 5, Table 2) \| Exo-Transmit tables (18, 58); no collision- |
| 8 | `(7)` | mplemented learners and the published values (7) for each learn |
| 9 | `(54)` | m study. Spectra were computed with TauREx 3 (54) at a resolving |
| 10 | `(55)` |  first rendered through the MultiREx wrapper (55). The released  |
| 11 | `(56)` | l request 174, which is not yet in a release (56). With the corr |
| 12 | `(57)` | ame from a payload model built with ExoSim 2 (57). The model tak |
| 13 | `(18, 58-60)` | i) Opacities came from Exo-Transmit's tables (18, 58-60). Substituting  |
| 14 | `(19)` | , 58-60). Substituting ExoMol cross sections (19) cost the re-im |
| 15 | `(61)` | st planets, adding it from the HITRAN tables (61) changes the mo |
| 16 | `(62)` | e from the payload model instead of ArielRad (62), which is not  |
| 17 | `(63)` | w. Haze followed the Lee et al. prescription (63). Its particles |
| 18 | `(64)` |  µm as a multiple of the H₂ Rayleigh opacity (64). Retrievals of |
| 19 | `(16)` | bserved hot Jupiters found log₁₀ a = 2.1-5.7 (16). At 100 Pa, th |
| 20 | `(65)` | ts used PHOENIX spectra from the STScI atlas (65), with a spot-t |
| 21 | `(17)` | ontrast, close to the 0.86 of Rackham et al. (17). The contrast  |
| 22 | `(66)` | al. (17). The contrast differs for FGK hosts (66). |
| 23 | `(67)` | est, in the manner of a corruption benchmark (67), measured thre |
| 24 | `(68)` | endently carried haze, spots and extra noise (68). |
| 25 | `(69)` | r learners' probabilities ("learner-spread") (69). Three are dis |
| 26 | `(70)` | ining set. They are the Mahalanobis distance (70), the mean dist |
| 27 | `(71)` | 0 nearest training spectra ("k-NN distance") (71) and the princi |
| 28 | `(72, 73)` | ithin the selective-classification framework (72, 73). It is the rul |
| 29 | `(74, 75)` | f planets accepted. Split-conformal coverage (74, 75) is reported al |
| 30 | `(76, 77)` | irically against a nested-sampling retrieval (76, 77) of all 955 tes |
| 31 | `(50)` | _true is the P-statistic of Bocchieri et al. (50), which that st |
| 32 | `(7)` | one planet retrieved in the consortium study (7) carried a typi |
| 33 | `(121)` | art has little effect on abundance estimates (121). In a test on  |
| 34 | `(24)` | e WASP-39 b benchmark of Carter & May et al. (24). It combines t |
| 35 | `(26-29)` | es the four JWST Early Release Science modes (26-29), using one pub |
| 36 | `(25)` | ured. The MIRI LRS spectrum of Powell et al. (25) extended the b |
| 37 | `(48)` | Retrieved abundances depend on the reduction (48). The verdict's |
| 38 | `(78)` | l rests on the free retrieval of Deka et al. (78): log₁₀ −2.08 ± |
| 39 | `(29)` | the equilibrium models of Rustamkulov et al. (29). |
| 40 | `(86)` | ases jointly against a flat line, the source (86) gives 3.3 and  |
| 41 | `(35)` | one twin, whose CO₂ and NH₃ follow Hu et al. (35). ‡ marks a lab |
| 42 | `24, 25` | \| WASP-39 b \| 5,432 \| 24, 25 \| 1 \| A / P / amb. / amb. \| −7. |
| 43 | `33, 79` | \| TOI-270 d (Felix) \| 3,506 \| 33, 79 \| 17 \| P / amb. / P / A |
| 44 | `32, 79` | \| TOI-270 d (Holmberg, AIRS only) \| 3,506 \| 32, 79 \| 63 \| P  |
| 45 | `31, 80, 81` | \| K2-18 b (Madhusudhan) \| 3,457 \| 31, 80, 81 \| 5 \| P / amb.  |
| 46 | `34` | \| K2-18 b (Schmidt) \| 3,457 \| 34 \| 16 \| P / amb. / amb. / A  |
| 47 | `35` | \| K2-18 b (Hu) \| 3,457 \| 35 \| 16 \| P / A / amb. / A \| −1.74  |
| 48 | `36` | \| TOI-1231 b \| 3,553 \| 36 \| 30 \| P / amb. / P / amb. \| −0.85 |
| 49 | `39` | \| TOI-421 b \| 5,466 \| 39 \| 15 \| A / amb. / A / amb. \| −7.0 / |
| 50 | `37, 82` | \| HAT-P-18 b \| 4,803 \| 37, 82 \| 56 \| A / amb. / A / A \| −7.0 |
| 51 | `44` | \| WASP-166 b \| 6,037 \| 44 \| 14 \| A / P / P / amb. \| −7.9 / − |
| 52 | `40, 41` | \| WASP-107 b (AIRS only) \| 4,411 \| 40, 41 \| 37 \| A / P / amb |
| 53 | `38` | \| HD 189733 b (AIRS only) \| 5,050 \| 38 \| 48 \| A / amb. / A / |
| 54 | `43` | \| HAT-P-26 b (AIRS only) \| 5,034 \| 43 \| 69 \| A / P / P / A \| |
| 55 | `42` | \| GJ 3470 b (AIRS only) \| 3,652 \| 42 \| 51 \| amb. / P / P / A |
| 56 | `83` | \| GJ 9827 d \| 4,269 \| 83 \| 54 \| amb. / P / amb. / amb. \| −7. |
| 57 | `84` | \| WASP-52 b (AIRS only) \| 4,921 \| 84 \| 67 \| A / amb. / amb.  |
| 58 | `85` | \| L 98-59 d (AIRS only) \| 3,415 \| 85 \| 67 \| A / A / amb. / A |
| 59 | `86` | \| GJ 1214 b (AIRS only) \| 3,101 \| 86 \| 66 \| P† / amb. / P† / |
| 60 | `87` | \| TOI-732 c \| 3,358 \| 87 \| 7 \| P† / amb. / amb. / A \| −2.34  |
| 61 | `88` | \| WASP-80 b (AIRS only) \| 4,143 \| 88 \| 55 \| amb. / P / amb.  |
| 62 | `89, 90` | \| HD 209458 b (AIRS only) \| 6,091 \| 89, 90 \| 46 \| A / amb. / |
| 63 | `91` | \| WASP-96 b \| 5,637 \| 91 \| 16 \| A / P / A / A \| −7.0 / −2.61 |
| 64 | `92, 93` | \| WASP-17 b \| 6,697 \| 92, 93 \| 41 \| A / P / A / amb. \| −7.0  |
| 65 | `94, 95` | \| WASP-94A b \| 6,170 \| 94, 95 \| 21 \| A / P / amb. / A \| −7.0 |
| 66 | `96, 97` | \| HIP 67522 b (AIRS only) \| 5,675 \| 96, 97 \| 63 \| amb. / amb |
| 67 | `98` | \| HAT-P-12 b \| 4,828 \| 98 \| 1 \| A / P / amb. / A \| −7.0 / −1 |
| 68 | `(24, 25, 29, 30, 78)` | sifier agreed with the published composition (24, 25, 29, 30, 78) on every label |
| 69 | `(31, 32, 34, 35, 79)` |  at the lowest across the cases of one study (31, 32, 34, 35, 79). TOI-1231 b's  |
| 70 | `(36)` |  TOI-1231 b's detection has ln B = 54.5-69.6 (36). The detection |
| 71 | `(86, 87)` | t 3.0-4.6σ depending on the retrieval set-up (86, 87). Counted per p |
| 72 | `(86, 87)` | d 3.0-4.6σ on TOI-732 c, depending on set-up (86, 87). Columns: the  |
| 73 | `(33)` | \| TOI-270 d (33) \| split \| abse |
| 74 | `(32)` | \| TOI-270 d (32) \| absent \| abs |
| 75 | `(31)` | \| K2-18 b (31) \| absent \| abs |
| 76 | `(34)` | \| K2-18 b (34) \| absent \| spl |
| 77 | `(35)` | \| K2-18 b (35) \| absent \| abs |
| 78 | `(36)` | \| TOI-1231 b (36) \| split \| abse |
| 79 | `(86)` | \| GJ 1214 b (86) \| absent \| abs |
| 80 | `(87)` | \| TOI-732 c (87) \| absent \| abs |
| 81 | `(96)` | sses inferred from its transmission spectrum (96), the atmospher |
| 82 | `99` | \| TrES-4 b \| 6,279 \| 99 \| 64 \| A / P / A / amb. \| 5.77 / 8.3 |
| 83 | `100` | \| HATS-6 b \| 3,724 \| 100 \| 12 \| A / A / A / A \| 6.18 / 5.53  |
| 84 | `101` | \| TOI-5205 b \| 3,430 \| 101 \| 13 \| amb. / A / A / A \| 2.18 /  |
| 85 | `102` | \| TOI-6894 b \| 3,007 \| 102 \| 16 \| P / P / amb. / P \| 4.16 /  |
| 86 | `103` | \| TOI-199 b \| 5,255 \| 103 \| 64 \| P / amb. / amb. / amb. \| 10 |
| 87 | `104` | \| LP 791-18 c \| 2,960 \| 104 \| 20 \| P / amb. / amb. / amb. \|  |
| 88 | `105` | \| NGTS-2 b \| 6,562 \| 105 \| 64 \| A / amb. / amb. / A \| 7.30 / |
| 89 | `106` | \| HAT-P-30 b \| 6,223 \| 106 \| 63 \| A / amb. / amb. / A \| 6.37 |
| 90 | `107` | \| HAT-P-1 b \| 5,986 \| 107 \| 69 \| A / P / amb. / amb. \| 7.56  |
| 91 | `108` | \| TOI-1130 b \| 4,468 \| 108 \| 17 \| amb. / P / amb. / amb. \| 4 |
| 92 | `109` | \| Kepler-51 d \| 5,670 \| 109 \| 18 \| A / amb. / amb. / amb. \|  |
| 93 | `110` | \| WASP-121 b \| 6,509 \| 110 \| 62 \| amb. / amb. / A / amb. \| 6 |
| 94 | `(33)` | \| TOI-270 d (33) \| absent \| abs |
| 95 | `(32)` | \| TOI-270 d (32) \| absent \| abs |
| 96 | `(31)` | \| K2-18 b (31) \| absent \| spl |
| 97 | `(34)` | \| K2-18 b (34) \| split \| pres |
| 98 | `(35)` | \| K2-18 b (35) \| present \| sp |
| 99 | `(36)` | \| TOI-1231 b (36) \| present \| pr |
| 100 | `(86)` | \| GJ 1214 b (86) \| absent \| abs |
| 101 | `(87)` | \| TOI-732 c (87) \| absent \| spl |
| 102 | `(7)` | d the flag from the consortium's band metric (7), which compare |
| 103 | `(4)` | P-I planets, 60 % (573) receive Tier-2 slots (4). The planets a |
| 104 | `(4)` | d, target diversity and observing efficiency (4). "Targets lost |
| 105 | `(16, 116)` | n mode known from retrievals of real spectra (16, 116), in which the  |
| 106 | `(117)` | rametrisation changes the retrieval solution (117). An analyst in |
| 107 | `(96)` |  1.0 inferred from its transmission spectrum (96). The two K2-18 |
| 108 | `(111, 112)` | d to it. Its compositions come from FastChem (111, 112), at metallicit |
| 109 | `(113)` | ation grid are sets of the ATMO generic grid (113) with a scatter |
| 110 | `(114)` | ochemical grid is the Crossfield et al. grid (114) of 936 VULCAN  |
| 111 | `(115)` | rid (114) of 936 VULCAN photochemical models (115). It spans 250  |
| 112 | `(122)` | A gradient-boosted classifier (122) for the carbon |
| 113 | `(123, 124)` | 22) for the carbon-to-oxygen ratio (C/O > 1) (123, 124) was trained on |
| 114 | `(111, 112)` | res with equilibrium chemistry from FastChem (111, 112) at the Tier-3  |
| 115 | `(62)` | -3 layout of the mission's radiometric model (62), and reached 9 |
| 116 | `(6)` |  grid, as from the Ariel Data Challenge grid (6). They lowered  |
| 117 | `(96)` | from the planet's JWST transmission spectrum (96). The flag's lo |

Left unconverted:

| Why | Text | Context |
| :-- | :-- | :-- |
| value in a table cell | `(63)` |  104 bins (re-implemented classifier) \| 81.1 (63) \| 69.0 (23) \|  |
| value in a table cell | `(23)` | e-implemented classifier) \| 81.1 (63) \| 69.0 (23) \| 63.4 (6) \| 6 |
| value in a table cell | `(6)` | d classifier) \| 81.1 (63) \| 69.0 (23) \| 63.4 (6) \| 62.3 (3) \| 7 |
| value in a table cell | `(3)` | r) \| 81.1 (63) \| 69.0 (23) \| 63.4 (6) \| 62.3 (3) \| 70.3 (26) \|  |
| value in a table cell | `(26)` | 63) \| 69.0 (23) \| 63.4 (6) \| 62.3 (3) \| 70.3 (26) \| 62.2 (3) \| |
| value in a table cell | `(3)` | 23) \| 63.4 (6) \| 62.3 (3) \| 70.3 (26) \| 62.2 (3) \| |
| value in a table cell | `(61)` | normalised with the bins above 1.1 µm \| 80.9 (61) \| 68.6 (21) \|  |
| value in a table cell | `(21)` | ith the bins above 1.1 µm \| 80.9 (61) \| 68.6 (21) \| 63.3 (6) \| 6 |
| value in a table cell | `(6)` |  above 1.1 µm \| 80.9 (61) \| 68.6 (21) \| 63.3 (6) \| 62.3 (3) \| 6 |
| value in a table cell | `(3)` | µm \| 80.9 (61) \| 68.6 (21) \| 63.3 (6) \| 62.3 (3) \| 69.9 (25) \|  |
| value in a table cell | `(25)` | 61) \| 68.6 (21) \| 63.3 (6) \| 62.3 (3) \| 69.9 (25) \| 62.5 (3) \| |
| value in a table cell | `(3)` | 21) \| 63.3 (6) \| 62.3 (3) \| 69.9 (25) \| 62.5 (3) \| |
| value in a table cell | `(53)` | \| Optical points removed \| 77.3 (53) \| 76.8 (51) \|  |
| value in a table cell | `(51)` | \| Optical points removed \| 77.3 (53) \| 76.8 (51) \| 71.7 (33) \|  |
| value in a table cell | `(33)` | oints removed \| 77.3 (53) \| 76.8 (51) \| 71.7 (33) \| 65.1 (14) \|  |
| value in a table cell | `(14)` | d \| 77.3 (53) \| 76.8 (51) \| 71.7 (33) \| 65.1 (14) \| 74.1 (44) \|  |
| value in a table cell | `(44)` | ) \| 76.8 (51) \| 71.7 (33) \| 65.1 (14) \| 74.1 (44) \| 69.5 (27) \| |
| value in a table cell | `(27)` | ) \| 71.7 (33) \| 65.1 (14) \| 74.1 (44) \| 69.5 (27) \| |
| value in a table cell | `(44)` | \| AIRS bins only (above 1.95 µm) \| 73.7 (44) \| 73.6 (44) \|  |
| value in a table cell | `(44)` | bins only (above 1.95 µm) \| 73.7 (44) \| 73.6 (44) \| 73.2 (44) \|  |
| value in a table cell | `(44)` | bove 1.95 µm) \| 73.7 (44) \| 73.6 (44) \| 73.2 (44) \| 70.8 (41) \|  |
| value in a table cell | `(41)` | ) \| 73.7 (44) \| 73.6 (44) \| 73.2 (44) \| 70.8 (41) \| 73.9 (45) \|  |
| value in a table cell | `(45)` | ) \| 73.6 (44) \| 73.2 (44) \| 70.8 (41) \| 73.9 (45) \| 73.4 (45) \| |
| value in a table cell | `(45)` | ) \| 73.2 (44) \| 70.8 (41) \| 73.9 (45) \| 73.4 (45) \| |
| value in a table cell | `(25)` | tly recoverable labels, Δχ² (posterior) \| 50 (25) % \| 34 (20) %  |
| value in a table cell | `(20)` | ble labels, Δχ² (posterior) \| 50 (25) % \| 34 (20) % \| 31 (20) %  |
| value in a table cell | `(20)` | Δχ² (posterior) \| 50 (25) % \| 34 (20) % \| 31 (20) % \| 36 (19) %  |
| value in a table cell | `(19)` | or) \| 50 (25) % \| 34 (20) % \| 31 (20) % \| 36 (19) % \| |
| listed exception | `(2, 3, 26)` | om 23.0 (21 right, 5 wrong, 4 split) to 26.5 (2, 3, 26), and no other  |
| not a list of reference numbers 1-124 | `(573)` | n simulation. Of the 955 POP-I planets, 60 % (573) receive Tier-2 |

### 4.5 Numbering

| Rule | Count |
| :-- | --: |
| equation tags (eqN) -> (eqSN) | 21 |
| Table N / Table XN -> Table SN / Table SXN (captions and references) | 134 |
| Figure N -> Figure SN (image lines, captions and references) | 21 |
| Section N.M -> Supplementary Section Sx.y | 126 |
| Appendix A / B / D -> Supplementary Section S1.3 / S9 / S6 | 4 |

Left as they are, because they are numbers of the consortium study and not of this manuscript: "Sections 2.2 and 2.5 of the consortium study"; "The consortium study's Figure 1"; "(p. 5, Table 2)".

References to material that is now in the main text only (`[[Main: …]]`):

- `[[Main: consequences for target selection]]` (1)
- `[[Main: factorial decomposition and comparison with the simple retraining baselines]]` (1)
- `[[Main: real spectra and the reference retrieval]]` (1)
- `[[Main: relaxing the reference retrieval's assumptions on WASP-39 b]]` (1)
- `[[Main: relaxing the reference retrieval's assumptions]]` (1)
- `[[Main: the diagnostic objective and how far it was met]]` (1)
- `[[Main: threshold curves for each population and prior]]` (2)
- `[[Main: title of the revised manuscript]]` (1)

New-source citation placeholders: `[@NEW: Niraula 2023]`.

## 5. Old terms left in supplement_r2.md

Searched without regard to case. The script stops if an occurrence has no stated reason.

| Term | Occurrences left | Context | Reason it may stay |
| :-- | --: | :-- | :-- |
| decidab | 2 | ations in the repository keep the terms of the first revision. There, decidable, undecidable and misled name the three … | preamble, note on terminology: the old terms are named once so that a reader can match the repository's result files and REVISION_EXPECTATIONS.md, which keep them |
| decidab | 2 |  repository keep the terms of the first revision. There, decidable, undecidable and misled name the three label categor… | preamble, note on terminology: the old terms are named once so that a reader can match the repository's result files and REVISION_EXPECTATIONS.md, which keep them |
| undecid | 1 | he repository keep the terms of the first revision. There, decidable, undecidable and misled name the three label categ… | preamble, note on terminology: the old terms are named once so that a reader can match the repository's result files and REVISION_EXPECTATIONS.md, which keep them |
| misled | 1 | ep the terms of the first revision. There, decidable, undecidable and misled name the three label categories, and recov… | preamble, note on terminology: the old terms are named once so that a reader can match the repository's result files and REVISION_EXPECTATIONS.md, which keep them |
| irrecoverab | 1 | dable and misled name the three label categories, and recoverable and irrecoverable name errors on confidently recovera… | preamble, note on terminology: the old terms are named once so that a reader can match the repository's result files and REVISION_EXPECTATIONS.md, which keep them |
| "recoverable" not preceded by "confidently" | 1 | ecidable, undecidable and misled name the three label categories, and recoverable and irrecoverable name errors on conf… | preamble, note on terminology: the old terms are named once so that a reader can match the repository's result files and REVISION_EXPECTATIONS.md, which keep them |
| the limit | 0 | | |
| ceiling | 0 | | |
| settle | 0 | | |
| preregist | 0 | | |

## 6. Known slips

| Slip | Found | Fix in the supplement |
| :-- | :-- | :-- |
| Table 13, local condensation at Tier-1 noise, matched ensemble, present credit 0.45 | yes (manuscript.md, row "Local condensation, Tier-1") | 0.44 |
| Table 13, photochemical at JWST precision, re-implemented classifier, present credit 0.24 | yes (row "Photochemical, JWST") | 0.23 |
| Section 2.6, "No free retrieval prints a CH₄ limit" for WASP-39 b | yes | qualified: Niraula et al. `[@NEW: Niraula 2023]` print 10⁻⁵·⁵⁵ |
| Schlawin et al. significance | yes (Section 2.6, "3.3σ jointly" for GJ 1214 b; reference 86) | quoted as 3.3 and 3.6σ in the abstract and 3.3 and 3.8σ in the text of the source, from `r2_literature_notes.md` |

Further slips of manuscript.md met while assembling, for the main text as well:

- Appendix E, "The grid scores through the full conversion": "Table E6 gives the scores" names the wrong table; the scores are in Table E1. Fixed in the supplement (Table SE1).
- Section 3.4, "Muting": "(1.5, 1.4-1.6; the largest water feature of the set, 88)" for WASP-96 b. Reference 88 is Bell et al. (2023) on WASP-80 b; Table 2 gives reference 91 for WASP-96 b, and 88 is also WASP-96 b's number of measured bins in Table D1. Corrected to `[@91]`, the source of WASP-96 b's spectrum (Radica et al., 2023).
- Table E4, row "Committed": the routing method's present credit is 7.1 of 34, where Section 3.7 and Table C1 (row R4) give 7.2. Not changed.
- Table C2 gives the posterior share of clean errors as 25 / 22 / 20 / 20 %, where Table 7 gives 25 / 20 / 20 / 19 %. Not changed.
- Table 15 has no column for calling every label absent. One was added in Table S15 from counts already in the manuscript (38, 16, 10, 64, 54 absent labels).
