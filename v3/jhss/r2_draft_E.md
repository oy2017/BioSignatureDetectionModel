## Abstract

[[TODO: abstract of about 250 words, after the ladder: aim; the three sources; unresolved share at two thresholds under two populations; excess error; real spectra and the retrieval's failure traced by the ladder; factorial main effects; real-label performance described with the all-absent and simple baselines; the flag-to-fallback result; the diagnostic objective partly met.]]

**Keywords:** exoplanet atmospheres; transmission spectroscopy; Ariel; JWST; machine learning classification; identifiability; atmospheric retrieval; target selection; distribution shift; model misspecification; factorial ablation; aerosols; WASP-39 b

## 4. Discussion

**Three sources of error, and what each one answers to.** [[Table:sources]] sets the three sources side by side. They were measured by different experiments on different scales, so their sizes can be compared within a source and cannot be ranked against each other.

Three points qualify the table. Observational uncertainty is a share of labels under a stated population, model and prior, and it is not a share of errors: the reference rule was right on 81-86 % of the labels it left unresolved at 0.95. The two measures of inference inefficiency are not measures of one gap. The first was taken inside the classifier's own population against a retrieval, and the second on held-out grids against one alternative learner. [[TODO: ladder: one or two sentences on which relaxation moved WASP-39 b's H2O and what remained of the misfit.]]

Input matching (+0.031) does not belong to one source. It removes a mismatch between the bins, errors and scaling used in training and those of the spectrum being read, which is a misspecification of the observation and not of the atmosphere. It also gives the learner each spectrum's coverage and errors, which is a matter of efficiency. The factorial did not split the two.

**Table [[Table:sources]].** The three sources of error as measured in this study. Sizes in different rows are on different scales.

| Source | How it was measured | Size | What reduces it |
| :-- | :-- | :-- | :-- |
| Observational uncertainty | Share of labels that the reference retrieval leaves unresolved at Tier-1 precision (Section 3.2) | 32-54 % of POP-I's labels at q = 0.95 and 15-23 % at q = 0.80; 7-24 % and 3-14 % for the Mission Candidate Sample | More precise data; no change to a learner |
| Inference inefficiency | Excess error of the re-implemented classifier over the reference rule on the same noisy spectra (Section 3.3) | 6.4-9.6 points, or 38-48 % of the classifier's error, with intervals spanning 16-69 % | A better rule for reading the same spectrum |
| | Architecture and threshold factors of the factorial (Section 3.5) | +0.011 and +0.007 of mean balanced credit | |
| Population misspecification | Departures added to the simulator, and the loss that retraining recovers (Section 3.3) | 9.3-18.8 points of accuracy lost; 65-87 % recovered for aerosols and spots, 13-21 % for noise | A training population, and a retrieval model, that contain the atmospheres observed |
| | The classifier and the reference retrieval on real spectra (Section 3.4) | 3 of 26 present labels found by the classifier at JWST precision; none confidently recovered by the retrieval at the Tier-1 σ | |
| | Population factor of the factorial (Section 3.5) | +0.076 of the 0.123 between the all-minus and all-plus cells | |
| | A correct flag routed to a fallback that shares the model (Section 3.7) | 71 CH₄ targets lost, against 29 with no flag | |

**How the sources interact.** Three interactions were measured. First, observational uncertainty cannot be stated without a population. Under the same prior and noise, the unresolved share at 0.95 was 32 to 54 % for POP-I and 7 to 24 % for the Mission Candidate Sample. The partition of the classifier's errors moved with it: 88 % of the errors of the re-implemented classifier's majority vote fell on unresolved labels for POP-I and 56 % for the Mission Candidate Sample on the same planets.

Second, the remedies for misspecification interacted by molecule. Population and input matching were partly redundant for CH₄ (an interaction of −0.036 to −0.076) and complementary for H₂O and CO₂ at JWST precision. Calibration interacted negatively with the population (−0.011 to −0.014), because it moved the operating point in opposite directions on the two populations.

Third, misspecification limits the reference itself. A retrieval measures the first two sources only where its model is adequate. Given hazed spectra and a clear model, it confidently misclassified 37.5-40.7 % of labels. [[TODO: ladder: the same on real spectra, with the verdict among misspecification, prior and information.]] The unresolved shares and the excess error in this paper were measured inside the simulator, and their values for real atmospheres are not established.

## 5. Conclusion

[[TODO: after the ladder.]]

## Acknowledgements

Computations used open-source software (TauREx 3, MultiREx, Exo-Transmit, FastChem, ExoSim 2, scikit-learn, XGBoost, nestle) and public data (the ExoMolOP tables, the PHOENIX stellar atlas, the Ariel Mission Candidate Sample, and the JWST spectra in the Zenodo, OSF and VizieR records cited). No financial support was received. The author declares no conflict of interest.

The author thanks Rachael Kaci, instructor of the Advanced Authentic Research (AAR) program at Henry M. Gunn High School, and research mentor Victoria Lloyd, for their guidance and feedback throughout this project.

In the interest of transparency, the author discloses the following assistance: Anthropic's Claude Code was used to help implement the Python analysis code and to manage the project's GitHub repository, and Google Gemini was used for polishing and proofreading the manuscript. These tools were used under the author's direction; the author designed the study, directed the analysis, interpreted the results, and is responsible for all content, having reviewed and validated all AI-assisted code and text.

[[TODO: the author to update the disclosure of AI assistance so that it covers the second revision, in which Claude Code also drafted and condensed text under the author's direction.]]

## Data and Code Availability

All code and results are publicly available under the MIT License at https://github.com/oy2017/BioSignatureDetectionModel, in the directory `v3`. The result tables are in `v3/results`, the expectations recorded before each run in `v3/REVISION_EXPECTATIONS.md`, and the source of every real label in `v3/results/jwst_panel/label_sources.csv`. The new analyses of this revision are `factorial.py` with `checks/factorial_effects.py` (the factorial), `ladder_retrieval.py` with `checks/ladder_tables.py` (the relaxed retrievals), `checks/threshold_curves.py` (the label categories against the threshold) and `checks/r2_baselines.py` (the baselines and per-molecule rates). Every reported number can be checked against these files. `v3/REPRODUCE.md` gives the commands, the software versions and the public sources of the third-party inputs, the JWST spectra and the model grids. Every random draw is seeded.

The code and results of the related workshop paper [@NEW: Yang 2026 ML4PS] are in the directory `v2` and on the branch `ml4ps-benchmark` of the same repository. This study shares with it the forward-model and departure modules and, for the second classifier of the supplement only, the pipeline code and the bulk-parameter draws of its planets. It shares no spectra, labels, trained models or results.
