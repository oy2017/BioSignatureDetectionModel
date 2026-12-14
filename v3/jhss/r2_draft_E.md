## Abstract

[[TODO: abstract of about 250 words, after the ladder: aim; the three sources; unresolved share at two thresholds under two populations; excess error; real spectra and the retrieval's failure traced by the ladder; factorial main effects; real-label performance described with the all-absent and simple baselines; the flag-to-fallback result; the diagnostic objective partly met.]]

**Keywords:** exoplanet atmospheres; transmission spectroscopy; Ariel; JWST; machine learning classification; identifiability; atmospheric retrieval; target selection; distribution shift; model misspecification; factorial ablation; aerosols; WASP-39 b

## 4. Discussion

**Three sources of error, and what each one answers to.** [[TODO: write after the ladder: one paragraph per source with its measured size. Observational uncertainty: unresolved share at q = 0.95 and 0.80 under the two populations. Inference inefficiency: 38-48 % excess error; architecture and threshold effects of +0.011 and +0.007. Population misspecification: population effect +0.076, the largest; the retrieval on WASP-39 b by rung; the fallback result.]]

**How the sources interact.** [[TODO: (1) the unresolved share depends on the population (32-54 % against 7-24 % at 0.95), so observational uncertainty cannot be stated without a population; (2) population and input matching were redundant for CH₄ and complementary for H₂O and CO₂; (3) a retrieval is a reference for the first two sources only where its model is adequate, and on real spectra it was not: ladder result.]]

**Beyond Ariel.** The decomposition does not depend on transmission spectroscopy. Any inference system that is trained on a simulator and used to make decisions can be audited by running the expensive method on the population the cheap one is tested on. Where the expensive method's model is adequate, this gives the share of answers the data resolve at a stated level under a stated population and prior, and the share of the cheap method's error that a reference rule removes. The two differed here: a reference rule removed 38-48 % of the classifier's error, although about four fifths of that error fell on labels unresolved at 0.95. A factorial then attributes a new design's gain to its parts, and a fallback can be tested for whether it shares the failure it is meant to repair. The audit was run on one classifier and its successor, so the procedure may transfer and these numbers do not.

## 5. Conclusion

[[TODO: after the ladder.]]

## Acknowledgements

Computations used open-source software (TauREx 3, MultiREx, Exo-Transmit, FastChem, ExoSim 2, scikit-learn, XGBoost, nestle) and public data (the ExoMolOP tables, the PHOENIX stellar atlas, the Ariel Mission Candidate Sample, and the JWST spectra in the Zenodo, OSF and VizieR records cited). No financial support was received. The author declares no conflict of interest.

The author thanks Rachael Kaci, instructor of the Advanced Authentic Research (AAR) program at Henry M. Gunn High School, and research mentor Victoria Lloyd, for their guidance and feedback throughout this project.

In the interest of transparency, the author discloses the following assistance: Anthropic's Claude Code was used to help implement the Python analysis code and to manage the project's GitHub repository, and Google Gemini was used for polishing and proofreading the manuscript. These tools were used under the author's direction; the author designed the study, directed the analysis, interpreted the results, and is responsible for all content, having reviewed and validated all AI-assisted code and text.

[[TODO: the author to update the disclosure of AI assistance so that it covers the second revision, in which Claude Code also drafted and condensed text under the author's direction.]]

## Data and Code Availability

All code and results are publicly available under the MIT License at https://github.com/oy2017/BioSignatureDetectionModel. The scripts are in the directory `v3`: the classifiers as re-implemented, the stress test, the identifiability test and the retrieval of every planet, the JWST conversion with its round-trip validation, the panel, the muting census, the mask control, the diagnostics and selection simulation, the retraining test, the routing method, the confined hazes, the matched ensemble (`round3_learner.py`, `correlated_population.py`, `broad_population.py`) and its tests on the model grids (`goyal_test.py`, `crossfield_test.py`, `crossfield_counterfactual.py`, `band_control.py`, `round3_ariel.py`). The result tables and figures are in `v3/results`, the expectations in `v3/REVISION_EXPECTATIONS.md`, the record of each result as it came in in `v3/REVISION_FINDINGS.md`, and the source of every panel label in `v3/results/jwst_panel/label_sources.csv`. The directory `ariel_tier1_trust` holds the reproduction, stress-test and second-classifier results of the reproduction study and the second classifier (Appendix B). Every reported number can be checked against these files. Regenerating the spectra requires TauREx 3.3.2 and the third-party inputs cited in Section 2, which a script in the repository downloads and verifies by checksum; the JWST spectra are fetched from their public records by `fetch_jwst_data.sh`, which names the three that must be taken from journal pages by hand; the model grids are downloaded from their public records as `REPRODUCE.md` states; the HITRAN collision-induced absorption tables are downloaded separately, as `cia_effect.py` states; the noise curves of the payload model are committed, and the Python environment is pinned. Every random draw is seeded.

The code and results of the related workshop paper [@NEW: Yang 2026 ML4PS] are in the directory `v2` and on the branch `ml4ps-benchmark` of the same repository. This study shares with it the forward-model and departure modules and, for the second classifier of the supplement only, the pipeline code and the bulk-parameter draws of its planets. It shares no spectra, labels, trained models or results.
