## Abstract

[[TODO: abstract of about 250 words, after the ladder: aim; the three sources; unresolved share at two thresholds under two populations; excess error; real spectra and the retrieval's failure traced by the ladder; factorial main effects; real-label performance described with the all-absent and simple baselines; the flag-to-fallback result; the diagnostic objective partly met.]]

**Keywords:** exoplanet atmospheres; transmission spectroscopy; Ariel; JWST; machine learning classification; identifiability; atmospheric retrieval; target selection; distribution shift; model misspecification; factorial ablation; aerosols; WASP-39 b

## 4. Discussion

**Three sources of error, and what each one answers to.** The three sources were measured by different experiments on different scales. Their sizes can be compared within a source and cannot be ranked against each other.

Observational uncertainty was measured as the share of labels that the reference retrieval left unresolved. At Tier-1 precision this was 32 to 54 % of POP-I's labels at q = 0.95 and 15 to 23 % at q = 0.80, and 7 to 24 % and 3 to 14 % for the Mission Candidate Sample under equilibrium chemistry. It is a share of labels under a stated population, model and prior, and it is not a share of errors: the reference rule was right on 81-86 % of the labels it left unresolved at 0.95. No change to a learner reduces this source.

Inference inefficiency was measured as the classifier's excess error over the reference rule on the same noisy spectra. The excess was 6.4 to 9.6 points, or 38-48 % of the re-implemented classifier's error, with intervals spanning 16 to 69 %. In the factorial, the architecture (+0.011) and the calibrated thresholds (+0.007) are the two factors that change only how a spectrum is read, and both were small. These are not two measures of one gap. The first was taken inside the classifier's own population against a retrieval, and the second on held-out grids against one alternative learner.

Population misspecification was measured in three ways. In the factorial the training population had the largest main effect, +0.076 of the 0.123 between the extreme cells. On real spectra the re-implemented classifier found 3 of the 26 present labels at JWST precision, and the reference retrieval under the training prior confidently recovered none. [[TODO: ladder: one or two sentences on which relaxation moved WASP-39 b's H2O and what remained of the misfit.]] In the selection simulation, a correct flag sent to a fallback with the same misspecification lost 71 methane targets where no flag lost 29.

Input matching (+0.031) does not belong to one source. It removes a mismatch between the bins, errors and scaling used in training and those of the spectrum being read, which is a misspecification of the observation and not of the atmosphere. It also gives the learner each spectrum's coverage and errors, which is a matter of efficiency. The factorial did not split the two.

**How the sources interact.** Three interactions were measured. First, observational uncertainty cannot be stated without a population. Under the same prior and noise, the unresolved share at 0.95 was 32 to 54 % for POP-I and 7 to 24 % for the Mission Candidate Sample, and the partition of the classifier's errors moved with it: 88 % of the vote's errors fell on unresolved labels for POP-I and 56 % for the Mission Candidate Sample on the same planets.

Second, the remedies for misspecification interacted by molecule. Population and input matching were partly redundant for CH₄ (an interaction of −0.036 to −0.076) and complementary for H₂O and CO₂ at JWST precision. Calibration interacted negatively with the population (−0.011 to −0.014), because it moved the operating point in opposite directions on the two populations.

Third, misspecification limits the reference itself. A retrieval measures the first two sources only where its model is adequate. Given hazed spectra and a clear model, it confidently misclassified 37.5-40.7 % of labels. [[TODO: ladder: the same on real spectra, with the verdict among misspecification, prior and information.]] The unresolved shares and the excess error in this paper therefore hold inside the simulator, and their values for real atmospheres are not established.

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
