# Second revision plan (JHSS decision of 13 December 2026)

Written 2026-12-13, the day of the decision. The decision text is in `jhss/decision_2026-12-13.md`, verbatim, with the reviewer's paragraphs labelled R0 to R13; this plan uses those labels. It follows the repository's practice: an expectation is written and committed before each new run, misses are reported as misses, and every number in the manuscript traces to a script and a result file.

## 0. What the decision asks

The editor requires every reviewer comment to be addressed, and a separate Word file that quotes each comment verbatim and says how and where the revision addresses it. He warns that an incomplete or careless response may lead to rejection. No deadline is given on the decision page.

The reviewer asks for two new experiments, a set of re-analyses of results that already exist, a change of terminology and claims, and a cut from 101 pages to about 25 pages of main text. R13 says what the paper should become: a study that separates and sizes three sources of error in simulator-trained molecular classification, and their interactions.

| Source of error (R13) | What measures it in this study |
| :-- | :-- |
| Observational uncertainty | The share of labels a reference retrieval leaves unresolved, as a function of the posterior threshold, under each population and prior (R1) |
| Computational inference inefficiency | The classifier's excess error over the reference rule on the same noisy spectra (38-48 % today); the architecture and threshold factors of the factorial (R4) |
| Atmospheric population misspecification | The population factor of the factorial (R4); the classifier and the retrieval on real spectra, and the retrieval's failure on WASP-39 b traced by relaxing its assumptions (R2); a flag routed to a fallback that shares the misspecification (R10) |

This table is the spine of the revised paper. Everything that does not serve it moves to the supplementary material (R12).

## 1. Comment by comment

Each row lists every request in the comment, so none is dropped. "New run" means a computation whose outcome is not yet known; "re-analysis" reads result files that exist.

| # | Requests in the comment | Action | Kind | Where in the revised paper |
| :-- | :-- | :-- | :-- | :-- |
| R0 | Summary; no request | Thank the reviewer; no change | - | Response file |
| R1 | (a) Replace recoverable/irrecoverable with confidently recoverable, unresolved and confidently misclassified labels, in the title, Abstract, Introduction and Conclusion and throughout. (b) Show the prevalence of the three categories as a continuous function of the posterior threshold, for each population and prior. (c) Withdraw the claim of a fundamental information limit. (d) Recognise that 0.94 and 0.50 are different | (a) Rename everywhere (Section 3 below). (b) Threshold curves, experiment E3. (c) Remove "set the limit", "the limit set by the spectra" and similar; state that the measure is posterior assurance under a stated model and prior. (d) Show the distribution of the posterior probability of the true class, not one cut | Re-analysis and rewriting | Title; Abstract; Sections 1, 2.3, 3.2, 3.3, 4, 5; new Figure |
| R2 | (a) Relax the reference retrieval step by step: fixed radius, abundance priors, cloud and haze model, missing absorbers. (b) WASP-39 b and a representative subset of the methane planets. (c) JWST and Tier-1 precision where feasible. (d) Compare posteriors with published constraints, including Radica et al. (e) Decide between model misspecification, restrictive priors and insufficient information | Experiment E2 | New run | Sections 2.7 and 3.4; new Figure and Table; Discussion |
| R3, R4 | (a) Full 2⁴ factorial: population, input and noise matching, thresholds, architecture. (b) Identical held-out spectra, consistent procedures, comparable compute. (c) Main effects and interactions. (d) Per molecule, with the mean of per-molecule balanced scores as the primary aggregate. (e) Which factor dominates for which molecule; whether population and matching interact | Experiment E1 | New run | Sections 2.6 and 3.5; new Figure and Table; full tables in the supplement |
| R5 | (a) Principal baselines are haze-and-deck retraining and the four-learner classifier on the broader population, not the routing method. (b) Say whether the ensemble is statistically distinguishable from them, on simulated and real spectra. (c) All-absent baseline beside every observational score. (d) Per-molecule false-positive rate, sensitivity, specificity, and expected positive predictive value at plausible prevalences. (e) Check the per-molecule column headings of the repository's ablation results against the manuscript | Experiment E4; (e) checked today, see Section 6 | Re-analysis; one cell from E1 | Sections 3.5 and 3.6; Tables |
| R6 | Acknowledge that the diagnostic objective was only partly achieved. Optional framing: improving the classifier beats identifying and correcting its errors | State it in the Abstract, the Results and the Discussion, with the three pieces of evidence the reviewer lists; support the framing with E1 | Rewriting | Abstract; Sections 3.7 and 4 |
| R7 | Either use a more appropriate retrieval on the photochemical grid, or remove the comparison as a headline claim from the Abstract and Conclusion; it may stay as an illustration of misspecification | Remove from the Abstract and Conclusion; keep one paragraph as an illustration. If E2's richer model proves cheap enough, rerun it on a subset of the grid as a supplementary check (optional) | Rewriting | Abstract; Sections 3.5, 4, 5 |
| R8 | (a) WASP-39 b's labels were fixed after the predictions were known, and one is a judgement between published constraints. (b) The ensemble was developed after the labels were available, so its real-spectrum scores are descriptive. (c) Compare with the strongest simple retraining baseline whichever way it falls. (d) No post-hoc subset in an Abstract headline. (e) CO₂ was not scored on WASP-39 b; SO₂ is outside the classifier's labels. (f) Prospective test optional | (a), (b), (e) stated wherever the real-spectrum results appear, not only in the Limitations. (c) from E4. (d) remove "outside that method's development panel" from the Abstract. (f) optional, Section 7 | Rewriting; re-analysis | Abstract; Sections 2.5, 3.4, 3.6, 4 |
| R9 | (a) Muting is a plausible contributor, not the established cause; coverage, abundances outside the training range and model misspecification also contribute. (b) Separate demonstrated mechanisms, associations and plausible explanations. (c) Do not class errors under a perturbation as recoverable from clean-spectrum posteriors | (a) Reword the Abstract and Section 3.4. (b) One table that sorts each causal statement into the three grades with its evidence. (c) Rename the rows of the departure tables to "resolved on the clean spectrum" and remove the word recoverable from them; keep the departure-aware numbers that exist for haze | Rewriting | Abstract; Sections 3.3, 3.4, 3.6; Discussion |
| R10 | Give the flag-and-fallback finding more prominence in the Discussion | Make it its own subsection of the Results (target selection) and the second point of the Discussion: finding unreliable predictions and correcting them are separate problems | Rewriting | Sections 3.7 and 4 |
| R11 | (a) Disclose, cite and distinguish the workshop paper by question, data, method and contribution. (b) Separate author-recorded, publicly timestamped expectations from independently registered protocols | (a) Section 5 below. (b) Use "expectations recorded by the author before each run, in timestamped public commits; not a registration with an independent registry" in the manuscript, and add the same note to the repository files that use the word preregistered | Rewriting; repository note | Section 1, last paragraph; Section 2.9; Data and Code Availability; cover letter |
| R12 | (a) About 25 pages of main text. (b) Move to the supplement: detailed sensitivity analyses, the routing method, the second classifier, audit records, the full list of expectations. (c) Narrative: identifiability, origins of error, factorial, observational performance, consequences for selection. (d) Shorter Abstract on principal findings | Section 4 below | Rewriting | Whole manuscript |
| R13 | No new generic sensitivity analyses; build the three-source framework and its interactions | Section 0 above; no experiment beyond E1 to E4 is added | Framing | Introduction; Discussion |

## 2. The work, experiment by experiment

### E1. The 2⁴ factorial (R3, R4, R6)

**Factors.** Each has the original level (−) and the matched ensemble's level (+).

| Factor | − | + |
| :-- | :-- | :-- |
| P, training population | POP-III as re-implemented: independent abundances, grey cloud | Correlated plus broad population of Section 2.10: FastChem chemistry with scatter, wider ranges, clear, haze and deck thirds |
| I, input and noise | Fixed: one model on all 104 bins with the published normalisation and noise; a test spectrum passes through its reduction's mask with the flat fill | Matched: learners trained per reduction on its measured bins at its real errors, scaled to the planet, with the muting augmentation and the amplitude feature |
| T, thresholds | Original: 0.5 on each learner, majority of four with a split scored one half; 0.5 on the network ensemble's mean probability | Calibrated per molecule on 15 % held-out simulations, the best balanced accuracy at a false-present rate of at most 10 % |
| A, architecture | Four scikit-learn learners per molecule (k-NN, MLP, random forest, SVC) | Five networks of 256 and 128 units predicting the four labels together, probabilities averaged |

Two things are bundled inside a level and will be said so in the paper: P+ changes chemistry, ranges and aerosols together, and I+ changes the bins, the noise, the scaling, the muting augmentation and the amplitude feature together. These are the reviewer's own four factors; splitting them further would be the generic sensitivity analysis R13 asks to avoid.

**What exists and what must run.** Thresholds are applied after training, so 8 trained configurations give the 16 cells. Two cells exist in some form (the re-implemented classifier and the matched ensemble), and three earlier designs sit near cells without being cells (the per-reduction design trained with haze-and-deck rows, the vote on the broad population alone with balanced classes, the haze-and-deck-retrained design). All 16 cells will be produced by one new script, `factorial.py`, built on `round3_learner.py`, so that training and scoring are the same code path; the earlier designs stay in the tables as reference rows. Training sets are subsampled to one size across P, and the four-learner architecture gets a probability (mean of the four learners) so that T+ means the same thing for both architectures.

**Test spectra.** Primary: the two held-out grids (local condensation, photochemical) through the 38 reductions' masks, at JWST precision and at Tier-1 noise, with the noise seeds already used for Table 13, so every cell reads identical spectra. Secondary: the same grids at Ariel's full coverage and Tier-1 noise, and the 105 real labels as description. The rainout grid is reported as the development grid.

**Analysis.** Balanced credit per molecule; the primary aggregate is the mean over the four molecules (R4). Main effects, and all two-, three- and four-factor interactions, by the usual contrasts of a 2⁴ design, per molecule and for the aggregate, on each grid and precision. Intervals from the bootstrap crossed over planets and source models (`checks/grid_crossed_bootstrap.py`), and three training seeds for the training variance.

**Standing of the result.** The held-out grids were scored once for selection in the last round. The factorial is an explanation of where the gain comes from and selects nothing: the frozen ensemble stays the frozen ensemble, and if a simpler cell equals it the paper says so.

**Cost.** About 40-80 core-hours, dominated by the SVC on the larger population; one night on this machine (10 cores).

### E2. Why the reference retrieval fails on WASP-39 b (R2)

**Starting point.** On WASP-39 b's real spectrum the present retrieval gives water a posterior probability of 0.0006 at the Tier-1 σ. At JWST precision its log-evidence is −1,015 and it gives every gas probability 0 (`results/jwst_panel/panel_retrieval_jwst_clear.csv`): the model does not fit the spectrum. At both precisions the water posterior is bounded and narrow, at 10⁻⁵·⁰ (68 % interval 10⁻⁵·² to 10⁻⁴·⁸ at the Tier-1 σ), and CO₂ sits at 10⁻⁷. The retrieval therefore detects water and misplaces its abundance by two orders of magnitude or more below the published values, which puts it on the wrong side of the 10⁻⁴ line. A clear model with a fixed radius and a cloud top no higher than 5 × 10² Pa can match muted features only by lowering abundances; this is the known degeneracy between absolute abundance, cloud top and reference radius. Neither fact is in the manuscript, and both open the new section. They also bear on the contrast with Radica et al., who call a molecule constrained when its posterior is bounded: by that criterion this retrieval constrains water on WASP-39 b, and by the abundance-class criterion it is confidently wrong.

**Ladder.** Each rung relaxes one assumption; rungs are run alone from the baseline and cumulatively.

| Rung | Relaxation | Status of the code |
| :-- | :-- | :-- |
| L0 | Baseline: four gases in H₂/He at 10⁻⁹-10⁻², grey cloud top, temperature 0.7-1.05 T_eq, radius fixed, offset ±2 % | Exists |
| L1 | Radius free (0.8-1.2 of the catalogue value) | Exists (`--free-radius`), range to widen |
| L2 | Abundances over 10⁻¹²-10⁻⁰·³, mean molecular weight following composition | Small change |
| L3 | Aerosols: cloud top free up to 1 Pa (the highest is 5 × 10² Pa now), with a free Lee-Mie haze or a power-law slope | Exists; the cloud range to widen |
| L4 | Absorbers: CO (table on disk), then SO₂, H₂S, Na and K | CO exists; the other four need Exo-Transmit tables that are not on disk |
| L5 | All together | - |

**Planets.** WASP-39 b, and three of the five methane planets chosen to span the cases: TOI-270 d (clear methane bands), K2-18 b (weak features, two independent reductions) and GJ 1214 b (aerosol-dominated, the case every design missed). TOI-1231 b and LTT 3780 c are added if time allows.

**Precisions.** JWST per-bin errors, and the Tier-1 σ in the likelihood, as now; at the last rung also twenty Tier-1 noise draws.

**Read-out.** For each run: log-evidence, best-fit χ² per bin, the posterior of each gas with its interval, and the probability of each label. Three tests then separate the causes the reviewer names. Misspecification: the fit and the evidence improve when a model term is added, and the posterior moves to the published class. Prior: with an adequate model, the label moves when only the prior is widened. Information: a spectrum simulated from the best L5 model at Tier-1 noise is retrieved with L5 and with L0; if L5 resolves the label on simulated spectra and L0 does not, the Tier-1 failure is the model's, not the data's.

**Published constraints.** A table of the published abundances for each planet beside each rung's posterior. Radica et al. (2026, AJ 172, 265) is to be read first, since the reviewer sees a contrast between its findings and this result; the contrast will be stated precisely and the ladder adjusted if that paper's model differs in a way not listed above.

**Cost.** The baseline took 18-136 minutes per run. With up to 14 free parameters and 400 live points, about 200-300 core-hours for some 60 retrievals: one to two days on this machine.

### E3. Threshold curves (R1)

For every posterior file that exists (955 planets noise-free, 200 noisy, 200 under the population's own prior, noise-free and noisy, 200 Mission Candidate Sample planets under equilibrium chemistry, 200 with a free radius, and the hazed sets), the share of labels that are confidently recoverable (p_true > q), unresolved, and confidently misclassified (p_true < 1 − q) for q from 0.5 to 0.999, per gas and for present and absent labels separately. The same split of the classifier's and the ensemble's errors. One main-text figure, the histogram of p_true beside it, and a supplementary table. No new retrieval.

### E4. Baselines, significance and per-molecule rates (R5, R8c)

From the votes on disk and the E1 cells: the matched ensemble against the haze-and-deck-retrained design and against the four-learner classifier on the broader population, as paired bootstrap differences in the primary metric, on the held-out grids and on the real labels; the all-absent score beside every real-label score; and per-molecule false-positive rate, sensitivity, specificity, and positive predictive value at prevalences of 2, 10, 30 and 50 % (2 % is CO₂ under equilibrium chemistry on the Mission Candidate Sample, 30 % is the training population).

A first pass today, on files that exist, already changes one sentence of the paper. Under the reviewer's primary metric the ensemble leads the vote on the broad population by 0.031 to 0.054 on the four held-out cases, every interval above zero, where the pooled metric gave −0.020 to +0.028; it leads the haze-and-deck-retrained design by 0.089 to 0.130. On the 105 real labels at JWST precision it is not separated from the haze-and-deck-retrained design (84.0 against 83.0). These numbers are post hoc and will be recomputed by a committed script.

## 3. Terminology and claims (R1, R6, R7, R8, R9)

| Now | Revised |
| :-- | :-- |
| Decidable label | Confidently recoverable label: p_true > q under the stated model and prior |
| Undecidable label | Unresolved label: 1 − q ≤ p_true ≤ q |
| Misled label | Confidently misclassified label: p_true < 1 − q |
| Recoverable / irrecoverable error | Error on a confidently recoverable label / on an unresolved label; "irrecoverable" is dropped |
| "The retrieval set the limit", "the limit set by the spectra" | Removed. The retrieval is a reference rule; the classifier's excess error over it is the measured inference inefficiency |
| "Because real giant planets are more muted" | "Consistent with" muting, listed beside coverage, abundances above the training ceiling and model misspecification |
| Ensemble "scored above this study's four-gas retrieval" as a headline | Out of the Abstract and Conclusion; kept as an illustration of misspecification |
| Ensemble leads on labels "outside that method's development panel" | Out of the Abstract; real-label results called descriptive wherever they appear |

**Title.** The present title names the distinction R1 asks to withdraw. Proposed: "Population misspecification, observational uncertainty and inference inefficiency in simulator-trained molecular classification of Ariel Tier-1 spectra: a factorial analysis tested on model grids and James Webb Space Telescope spectra". The author decides.

## 4. Restructuring to about 25 pages (R12)

The manuscript is 52,000 words with appendices and references. Twenty-five pages in the journal's format, with about six figures and six tables, is about 9,000 words of text, and the Abstract should fall from 460 words to about 250.

| Section | Pages | Content |
| :-- | --: | :-- |
| 1 Introduction | 1.5 | The three sources of error; what is new; the related workshop paper |
| 2 Methods | 5 | Classifier and re-implementation; simulator, populations and noise; reference retrieval and the three label categories; JWST spectra on the Ariel grid; the factorial; the relaxation ladder; the selection simulation; recorded expectations |
| 3.1 Reproduction | 0.5 | 48 published accuracies |
| 3.2 Atmospheric identifiability | 2 | Threshold curves under two populations and two priors |
| 3.3 Origins of classifier error | 2 | Errors by label category; excess error over the reference rule; departures, without the word recoverable |
| 3.4 Real spectra and the reference retrieval | 2.5 | The classifier on JWST spectra; the retrieval's failure and the ladder |
| 3.5 Factorial decomposition | 2.5 | Main effects, interactions, per molecule |
| 3.6 Observational performance | 1.5 | Descriptive scores with the all-absent and simple baselines |
| 3.7 Consequences for target selection | 1.5 | Targets lost; the flag routed to a fallback that shares the misspecification |
| 4 Discussion | 4 | The framework; finding errors against correcting them; the diagnostic objective partly met; limitations; beyond Ariel |
| 5 Conclusion | 0.5 | |

Supplementary material, in this order: reproduction tables (Appendix A); the JWST conversion and label audit (most of Section 2.6); sensitivity analyses (from Sections 3.2, 3.3, 3.6, 3.7); the routing method (Sections 2.7 and 3.5, Appendix E); the flags (Appendix D); the second classifier (Appendix B); audit records and the full list of expectations (Appendix C); full factorial and ladder tables. `jhss/build_manuscript.py` needs a second target for the supplement. Whether Scholastica accepts a supplementary file is to be checked at resubmission; if not, the supplement is deposited with the repository and cited.

## 5. The workshop paper (R11)

"Did your model learn the physics or the simulator?" was accepted at the ML4PS 2026 workshop, which is non-archival. The manuscript will disclose it in the Introduction and in Data and Code Availability, cite it, and distinguish it in one short table:

| | Workshop paper | This manuscript |
| :-- | :-- | :-- |
| Question | How much of a simulator-trained model's accuracy depends on each modelling choice, measured by intervening on the simulator | Where a mission classifier's errors come from, and which a better design, more data or a better model can remove |
| Task and data | One label (CH₄ and O₃ together), 9,072 simulated planets, seven pipelines, 48 interventions; no real spectra | The Ariel consortium's four-molecule classifiers; retrievals of 955 and 200 simulated targets; 105 labels from real JWST and HST spectra; three external model grids |
| Method | Paired re-rendering; augmentation as repair; rank transfer across pipelines | Reference retrieval and posterior categories; factorial ablation; retrieval relaxation; selection simulation |
| Code | `v2/`, branch `ml4ps-benchmark` | `v3/` |

Before this text is written, the two papers are to be compared figure by figure and number by number, and any shared result listed. The cover letter will say the same.

## 6. Done on 13 December

- Decision saved verbatim (`jhss/decision_2026-12-13.md`).
- R5(e) checked. The reviewer is right about the repository and the manuscript is right about the numbers: `results/round3/ablation_vote.txt` printed its per-gas triples under the heading "routing / B+bal-vote / ensemble" while the values were in the order routing, ensemble, B+bal-vote. The manuscript's per-gas figures (for example H₂O 0.703 against 0.512) are the ensemble's. The heading is corrected in `checks/ablation_vote.py` and the file regenerated.
- First pass of E4 (Section 2).
- Found while regenerating that file: Table 13's present credit for the matched ensemble on the local-condensation grid at Tier-1 noise reads 0.45, and the unrounded value is 0.4448, so it should read 0.44. To correct in the revised table.

## 7. Order of work, and what needs the author

1. Expectations for E1, E2 and E3 written as a new section of `REVISION_EXPECTATIONS.md` and committed before any of them runs. **Needs the author:** the go-ahead to commit and push, since the public timestamp is the point.
2. E3 and E4 scripts (hours). E1 script, a smoke test on the development grid, then the full run (one night).
3. Read Radica et al.; fetch the four opacity tables; E2 script; E2 runs (one to two days). **Needs the author:** permission to download the SO₂, H₂S, Na and K tables from the Exo-Transmit repository, the source of the nine tables already used.
4. Figures and tables for E1 to E4; decide the narrative from the results.
5. Rewrite to 25 pages; assemble the supplement. **Needs the author:** the title.
6. Response file with every comment verbatim, built to Word; cover letter; an audit of every number against its result file and of the references; resubmit. **Needs the author:** the submission itself.

Optional, R8(f): a prospective test. The frozen ensemble can be applied to JWST spectra made public after the design was frozen on 30 October 2026, with its verdict recorded before the published retrieval is read. It would turn the descriptive real-label result into a small confirmatory one. It needs a literature survey and downloads, and is not required.

## 8. Risks

- The factorial may show that a simpler cell matches the ensemble. The paper then reports that; R6 says this would still be a finding.
- The ladder may not bring the retrieval to the published water class on WASP-39 b even at L5. The result is then reported as an unresolved misspecification, with the fit quality at each rung as the evidence.
- Nine thousand words is a cut of more than four fifths of the main text. Results that leave the main text keep their numbers in the supplement; none is deleted.

## 9. Notes added while the work runs

**13 December, after reading Radica et al. (notes in `jhss/r2_literature_notes.md`).**
- Radica et al. retrieve three simulated benchmarks, WASP-39 b among them, with a model identical to the one that made the spectra: nine gases, abundances over 10⁻¹² to 10⁻¹, the radius free, a haze slope and patchy clouds, temperature free over 100 to 2,000 K. Their criterion is a posterior bounded away from the lower prior edge. Our rung L5 is close to their set-up, so the ladder ends where their study starts; the contrast the reviewer sees is between a bounded posterior under a correct model and an abundance class under a misspecified one.
- The baseline's temperature floor, 0.7 of the catalogue temperature, is 819 K for WASP-39 b, above most published terminator temperatures (666 to 812 K). Two rungs were therefore added before any rung ran: L2t (temperature prior 0.3 to 1.5 of the catalogue value, alone) and L6 (L5 with that prior). They are outside the committed expectations AG9 to AG15 and are reported as additions.
- Our baseline result on WASP-39 b (H₂O at 10⁻⁵·⁰, CO₂ at 10⁻⁷) has two published analogues, both from spectra without a short-wavelength baseline: Lueber et al. with G395H and a grey cloud (H₂O 10⁻⁵·³) and Constantinou et al. with PRISM at 3 to 5 µm (10⁻⁴·⁹). To cite in the new section.
- Radica's Tier 1 for WASP-39 b is about 0.3 of a transit; this manuscript's is one transit. To state when the two are compared.
- Corrections to make in the manuscript and repository: the note in `results/jwst_panel/label_sources.csv` that calls the Constantinou data G395H (it is PRISM, 3 to 5 µm); the sentence in Section 2.6 that no free retrieval prints a CH₄ limit for WASP-39 b (Niraula et al. print 10⁻⁵·⁵⁵; the absent label is unaffected); the significance quoted for Schlawin et al. (3.6σ in their abstract, 3.8σ in their text).
- Not modelled in the ladder: patchy clouds, which this forward model does not have. If L5 and L6 do not reach the published water class, a patchy-cloud rung (a weighted sum of a cloudy and a clear spectrum) is the next step.

**13 December, after the overlap audit of the workshop paper (`jhss/r2_workshop_overlap.md`, which holds the draft disclosure paragraph, comparison table, reference entry and availability sentence).** This replaces the provisional table of Section 5.
- The main text shares no dataset, label, trained model, figure, table, number or passage with the workshop paper.
- Three overlaps must be stated, not only the paper's existence. (1) The second classifier of Appendix B is built on the workshop paper's planet draws and test splits and on its pipeline code (XGBoost on normalised bins), with a different label. (2) The stress test of Section 3.3 is the same kind of experiment on a different classifier and population, run with departure modules that descend from the workshop paper's code; no value is shared. (3) Both papers find that retraining recovers most of the loss from deterministic departures and little of the loss from noise (79-89 % and 29-35 % there; 87 %, 65-80 % and 13-21 % here). The manuscript states this without reference to the workshop paper and must cite it at Section 3.3 and at the second classifier.
- Wording to use: 9,072 simulated test planets (18,156 for training); 48 shifted cases on seven axes; this manuscript studies a re-implementation of the consortium's classifiers; `v3/` reuses modules of `v2/`. Paired re-rendering and augmentation are methods of both papers and cannot be offered as the difference.
- To check before the reviewer next reads the repository: `v2/results/ariel_transfer.txt` on this branch holds a six-pipeline analysis, and the camera-ready reports seven; the default branch should match the camera-ready or say which branch does.
- Not confirmed from the PDF: the host conference, date, a public URL, and the words accepted and non-archival, which rest on the repository's own notes.

**14 December, 08:15: the ladder was stopped and restarted.**
- What happened: the combined rung L5 on WASP-39 b at the Tier-1 σ reached the six-hour limit, which was a hard timeout, so nothing of that run was saved. The other combined rungs in flight, and the slower single rungs at JWST errors, would have ended the same way.
- Change to `ladder_retrieval.py`: the time limit now ends the sampler as its call cap does (class `Deadline`), so a run that reaches it returns its posterior and is marked `capped = 2` (time cap, not converged; 1 is the call cap). The limit is ten hours and the call cap 200,000. The combined rungs L5 and L6 use 100 live points, the single rungs 200. A run that ended in an error is run again. Runs go in a set order: WASP-39 b first.
- Kept from the first run: all 28 finished single-rung runs at the Tier-1 σ, the two combined rungs of GJ 1214 b at the Tier-1 σ (200 live points; they are rerun at 100 for consistency) and the four baselines at JWST errors. Lost: about two hours each of four single rungs of WASP-39 b at JWST errors, and the combined rungs in flight.
- Consequence for AG13: twenty simulated spectra retrieved with the combined model are out of reach at several hours a run. The test will be run in a reduced form and reported as such.
- The machine has four performance and six efficiency cores (Apple M5), so nine parallel runs proceed at about a third of the single-run speed each.

