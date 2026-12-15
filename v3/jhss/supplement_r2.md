# Supplementary Material

Supplement to the revised manuscript ([[Main: title of the revised manuscript]]).

**About this supplement.** This supplement holds the analyses, tables, figures and records of the first revision that the main text of the second revision does not carry, so that nothing is removed from the record. That material is in Sections S1 to S11. Sections S12 onwards are new in the second revision: the factorial in full, the baselines and per-molecule rates, the threshold curves and the retrieval ladder, with tables numbered on from Table S16. The abbreviations follow. Each section head of S1 to S11 gives, in parentheses, the section or appendix of the first revision from which its text comes. Tables, figures and equations keep the numbers they had in the first revision, with the prefix S: Table 13 is Table S13, Table C1 is Table SC1, Figure 6 is Figure S6 and (eq1) is (eqS1). Citations of the form [@n] refer to the reference list of the main text. A reference of the form [[Main: …]] points to material that is in the main text only.

**Terminology.** A label is confidently recoverable at level *q* if the reference retrieval gives its true class a posterior probability p_true > *q* under the stated model and prior. It is unresolved if 1 − *q* ≤ p_true ≤ *q*, and confidently misclassified if p_true < 1 − *q*. The level is *q* = 0.95 unless stated otherwise. These categories measure posterior assurance under a stated model and prior. The reference retrieval is a reference rule, not an information limit. Under a departure from the simulator (haze, deck, spots or noise), no error is classed by the clean-spectrum posterior alone: a count that uses that posterior is described as a count on labels resolved on the clean spectrum, and a count that uses the departure-aware test is described as a count on labels that test resolves. The result files and the file of recorded expectations in the repository keep the terms of the first revision. There, decidable, undecidable and misled name the three label categories, and recoverable and irrecoverable name errors on confidently recoverable and on unresolved labels.

**Names of designs and populations.** The main text uses shorter names for four things in this supplement. The four-learner vote on the broad population is its broad-population vote. The correlated and broad populations together are its combined population (23,111 spectra). The matched ensemble trained on all of the combined population is its frozen ensemble. The source models of the bootstrap are its grid models. A case is one held-out grid at one precision.

**Status of the results on real spectra.** The results on real spectra are descriptive wherever they appear in this supplement. The two scored labels of WASP-39 b were fixed after the predictions were known, and one of them rests on a judgement between published constraints. The matched ensemble was developed after the real labels were available. CO₂ was not scored on WASP-39 b, and SO₂ is outside the classifier's four labels. No subset of the real labels chosen after the scores were seen supports a headline claim.

## S1. Reproduction of the published accuracies

### S1.1 The published design and its re-implementation (old Section 2.1)

This section describes how the consortium's design was re-implemented and defines the terms used for its parts. The re-implementation followed Sections 2.2 and 2.5 of the consortium study [@7] element by element (Table SA1). For every planet of the Ariel Mission Candidate Sample [@52], isothermal atmospheres were generated with random temperatures, abundances of CH₄, H₂O, CO₂ and NH₃, and grey cloud decks. Each planet received four such atmospheres for training (POP-III) and one for testing (POP-I). Of the sample's 977 planets, 955 have a clean test spectrum, meaning one with no departure from the training simulator. These 955 planets form the test population. The reproduction of Supplementary Section S1.2 and the mixed-population test of Supplementary Section S7.1 use the 954 that also have a hazed spectrum. Counts differ slightly where a few spectra failed to render or bin. Spectra were binned at Tier-3 resolution, perturbed with a random draw of Tier-1 noise and normalised per spectrum. Three abundance thresholds were used: 10⁻⁵, 10⁻⁴ and 10⁻³. At each threshold, a molecule was labelled present if its abundance exceeded that threshold. Four scikit-learn classifiers at default settings [@53] were trained for each molecule and threshold.

The consortium study did not state whether the classifier input included the three optical points. They were included here for two reasons: the study describes the classifiers as learning "from their spectral shape over the whole wavelength range sampled by Ariel" [@7], and its figures of observed Tier-1 spectra show those points.

Four terms are used throughout. A *learner* is one of the four scikit-learn models: k-nearest neighbours (KNN), multilayer perceptron (MLP), random forest (RFC) and support-vector classifier (SVC). The *classifier* is the average of the four learners in simulation and their majority on a real spectrum. The *design* is the recipe, which can be retrained on another population or given another input. The *re-implemented classifier* is this recipe, with the deviations of Supplementary Section S2.1, trained on POP-III with all 104 bins as input. No claim here concerns the consortium's original trained models, which were not released.

### S1.2 Reproduction of the published accuracies (old Section 3.1)

![Figure S1](figures/note_fig1_reproduction.png)

**Figure S1.** The re-implementation against the published accuracies for the 48 combinations of learner, molecule and abundance threshold. (a) Re-implemented against published accuracy. (b) Difference between the two for each combination, grouped by molecule. Error bars are the standard deviation over six fits.

This subsection asks whether the re-implementation reproduces the published accuracies. It did: it reproduced the 48 published accuracies to within 3.7 points (Figure S1; Table SA2). The mean difference was +0.4 points, the mean absolute difference 1.4 and the correlation 0.96. It also reproduced the published patterns. Accuracy rose with the abundance threshold for 14 of 16 learner-molecule pairs, against 16 of 16 published, one with a tie. The two exceptions changed with the seed. Water was the hardest molecule at the two lower thresholds. At 10⁻⁴, each molecule's mean accuracy was within a point of the published value. The scatter was of the size that seed, test-set and rounding variation predict (1.5 points; Supplementary Section S1.3). The mean signed offset was below one point at every threshold and for every molecule, and could come from rounding and the original study's own population draw. The agreement is consistent with the re-implementation following the published recipe; it says nothing about the original trained models. When the reproduction was regenerated from scratch on a second machine, it agreed with the committed values to 0.05 points on average.

### S1.3 Published and re-implemented accuracies (old Appendix A)

**Table SA1.** Elements of the consortium's classifier design, the statement in the consortium study [@7] (page of the arXiv version), and the re-implementation.

| Element | Published statement | Re-implementation |
| :-- | :-- | :-- |
| Planet list | Ariel candidate list, 1,000 planets including predicted TESS discoveries (p. 4) | 977 planets of the 2026 Mission Candidate Sample [@52] |
| Training and test populations | POP-III: each planet repeated 4 times; POP-I: each planet once (pp. 5-6) | Same |
| Temperature | Between 0.7 and 1.05 of the equilibrium temperature, isothermal (p. 4) | Same |
| Atmosphere grid | 100 layers, 10⁻⁴ to 10⁶ Pa; H₂ and He with He/H₂ = 0.17 (p. 4) | Same |
| Abundances | CH₄, H₂O, CO₂, NH₃ log-uniform, 10⁻⁷-10⁻² (POP-I) and 10⁻⁹-10⁻² (POP-III) (pp. 4, 6) | Same |
| Clouds | Grey opaque deck, 5 × 10² to 10⁶ Pa (p. 4) | Same |
| Opacities | ExoMol line lists for H₂O, CH₄ and NH₃ and HITEMP for CO₂; H₂-H₂ and H₂-He collision-induced absorption (p. 5, Table 2) | Exo-Transmit tables [@18; @58]; no collision-induced absorption (Supplementary Section S2.1) |
| Binning | Tier 3, resolving power 20, 100, 30 (pp. 2, 5) | Same, with the three optical points |
| Noise | "The noise estimated with ArielRad at each spectral bin … a re-scaled version of the Tier 3 noise, obtained by combining the number of transit observations needed to match the Tier 1 required SNR" (p. 5) | Payload noise model at each target's Tier-1 transit count (Supplementary Section S2.1) |
| Normalisation | "Each example spectrum is normalised to zero mean and unit dispersion" (p. 11) | Same |
| Classifiers | scikit-learn defaults: KNN with k = 5, MLP with 100 hidden units, RFC, SVC one-vs-one (p. 12) | Same (scikit-learn 1.7) |
| Evaluation | Trained on POP-III, tested on POP-I, accuracy at three thresholds (p. 18) | Same |

**Table SA2.** Accuracy (%) of the re-implemented learners and the published values [@7] for each learner, molecule and abundance threshold (POP-III training, POP-I test). The seed scatter of each cell over six fits, and the published value's position in it, are in the repository (`results/reproduction_seeds.txt`): the published value lies inside the seed range in 32 cells, and within twice the combined seed, test-set and rounding scatter in 43.

| Learner | Molecule | > 10⁻⁵: this work | > 10⁻⁵: published | > 10⁻⁴: this work | > 10⁻⁴: published | > 10⁻³: this work | > 10⁻³: published |
| :-- | :-- | --: | --: | --: | --: | --: | --: |
| KNN | CH₄ | 80.0 | 79 | 84.6 | 83 | 85.0 | 85 |
| KNN | H₂O | 60.9 | 64 | 68.8 | 71 | 83.9 | 82 |
| KNN | CO₂ | 77.8 | 77 | 78.7 | 79 | 82.2 | 82 |
| KNN | NH₃ | 73.2 | 75 | 80.7 | 82 | 86.2 | 84 |
| MLP | CH₄ | 80.8 | 78 | 86.4 | 85 | 87.4 | 87 |
| MLP | H₂O | 70.8 | 70 | 77.6 | 76 | 87.3 | 84 |
| MLP | CO₂ | 80.7 | 77 | 80.8 | 81 | 82.5 | 83 |
| MLP | NH₃ | 80.4 | 80 | 86.0 | 86 | 88.6 | 87 |
| RFC | CH₄ | 77.3 | 77 | 82.6 | 82 | 84.0 | 87 |
| RFC | H₂O | 67.4 | 69 | 75.5 | 74 | 85.3 | 82 |
| RFC | CO₂ | 79.6 | 76 | 77.7 | 79 | 83.1 | 83 |
| RFC | NH₃ | 79.0 | 78 | 84.9 | 85 | 87.8 | 87 |
| SVC | CH₄ | 81.0 | 79 | 86.0 | 86 | 87.2 | 89 |
| SVC | H₂O | 68.7 | 69 | 77.7 | 78 | 86.1 | 84 |
| SVC | CO₂ | 81.3 | 79 | 80.9 | 83 | 86.1 | 84 |
| SVC | NH₃ | 78.2 | 81 | 86.0 | 87 | 88.9 | 87 |

The scatter was of the size that seed, test-set and rounding variation predict: five refits with other noise draws and learner initialisations gave 0.7 points per cell, and adding the binomial scatter of a 954-planet test set and the rounding of the published values gave 1.5 points. Five of the 48 deviations exceeded twice that (2.3 expected by chance) and none three times.

## S2. Forward model, noise, departures and the stress test in detail

### S2.1 Forward model, noise and deviations (old Section 2.2)

This section describes how spectra and their noise were simulated, and where the simulation deviates from the consortium study. Spectra were computed with TauREx 3 [@54] at a resolving power of about 1,000 and then binned by integration. The model atmospheres had constant abundances and included molecular absorption, Rayleigh scattering, a grey cloud deck and, where stated, a Mie haze. They were first rendered through the MultiREx wrapper [@55]. The released code calls TauREx directly and reproduces them bit for bit. TauREx 3.3.2 reads the pressure grid of Exo-Transmit opacity tables as bar, whereas Exo-Transmit means Pa. The grid was therefore divided by 10⁵ on loading. The inconsistency was reported and has since been corrected on the TauREx main branch in pull request 174, which is not yet in a release [@56]. With the correction, TauREx spectra of 1,804 test atmospheres matched Exo-Transmit's own code better (median shape correlation 0.9986, against 0.986 without it).

Per-bin noise came from a payload model built with ExoSim 2 [@57]. The model takes the one-hour noise-to-signal ratio for the host star's effective temperature. It scales this ratio to the host's distance and radius and to the transit duration, and divides it by the square root of the number of transits. The model's one free parameter was calibrated so that a signal-to-noise ratio of 7 on the transit-depth change across five atmospheric scale heights reproduced the Mission Candidate Sample's Tier-3 transit counts. A scale height is the height over which atmospheric pressure falls by a factor of e. After calibration, the model predicted these counts with a standard deviation of 0.07 dex over 929 targets, where a dex is a factor of ten. The consortium study's Figure 1 shows three example planets: HD 209458 b, GJ 1214 b and WASP-79 b. For these planets, the model's median AIRS noise of 73, 421 and 227 ppm per bin matches the noise bands read from that figure. The photometric and NIRSpec channels were not checked (Supplementary Section S11.1).

Three deviations from the consortium study remain. (i) Opacities came from Exo-Transmit's tables [@18; @58; @59; @60]. Substituting ExoMol cross sections [@19] cost the re-implemented classifier 2.9 percentage points (Table S5), which bounds the effect of this choice. (ii) Collision-induced absorption, the absorption by pairs of colliding molecules, was omitted. On 200 random test planets, adding it from the HITRAN tables [@61] changes the most affected bin of a spectrum by a median of 1 ppm (90th percentile 49 ppm, worst 500 ppm; `cia_effect.py`). Added to the test spectra alone, it cost the classifier 0.1 points. When both populations were re-rendered with it and the design refitted, the 48 accuracies moved by a mean absolute 0.4 points (at most 1.9). They came no closer to the published values (mean absolute difference 1.6 against 1.4). (iii) Noise came from the payload model instead of ArielRad [@62], which is not public. A re-implementation that instead bins the spectra to the seven Tier-1 points, truncates the atmosphere at 1 Pa and sets the noise exactly at the Tier-1 requirement misses the published accuracies by 10 points on average and by up to 38.

### S2.2 The departures and the stress test (old Section 2.3)

This section describes the departures from the simulator, the stress test that measured their cost and the decline rules scored alongside. For each departure (Table S1), the same test planets were re-rendered or modified. Every loss was therefore a within-planet difference under the same noise draw. Haze followed the Lee et al. prescription [@63]. Its particles had a radius of 0.1 µm and one number density in every layer, from the model's base to its top at 10⁻⁴ Pa. The haze's mixing ratio, its abundance relative to the gas, therefore rises with height. Its optical excess is the depth it adds at the optical points, and it depends on where the model's top sits. On three test planets, moving the top by two decades changes the excess by up to a factor of two (`haze_top_test.py`).

Haze strength can be expressed by *a*, the haze opacity at 0.35 µm as a multiple of the H₂ Rayleigh opacity [@64]. Retrievals of ten observed hot Jupiters found log₁₀ a = 2.1-5.7 [@16]. At 100 Pa, the densities used here, 3 × 10⁷, 2.4 × 10⁸ and 10¹⁰ m⁻³, correspond to log₁₀ a ≈ 2.4-2.7, 3.3-3.6 and 4.9-5.2. A constant density makes *a* rise by two decades for every two decades of pressure, so the correspondence holds at that level only. The same planets and decks were therefore also rendered under the three confined hazes of Table S1. The power-law hazes were given a constant mixing ratio, so that *a* is the same at every height. The three confined hazes gave a median optical excess of 409, 373 and 546 ppm (`haze_confined.py`).

Spots used PHOENIX spectra from the STScI atlas [@65], with a spot-to-photosphere temperature ratio of 0.85 for every host type. This is an M-dwarf contrast, close to the 0.86 of Rackham et al. [@17]. The contrast differs for FGK hosts [@66].

**Table S1.** Departures from the simulator.

| Departure | Levels | What it represents |
| :-- | :-- | :-- |
| Grey cloud deck at a fixed pressure | 10⁴, 10³ (inside the published cloud prior), 10², 10 Pa | High, opaque clouds |
| Haze (Lee et al. Mie, 0.1 µm) | 2 × 10⁵ to 10¹⁰ m⁻³; also 0.03 and 0.5 µm particles | Photochemical hazes, absent from the training grid; filling the column |
| Confined hazes | Lee-Mie 3 × 10⁷ m⁻³ below 1 Pa; power law, slope 4, log₁₀ a ≈ 3.1 and 4.1 | The same hazes with a physically bounded vertical extent |
| Unocculted star spots, faculae | 2-20 % spot coverage; 10 % faculae | Stellar contamination |
| Spots and haze together | 20 % and 3 × 10⁷ m⁻³ | Compound departure |
| Extra white or correlated noise | 1.5, 2 and 3 × the per-bin σ | Underestimated or correlated noise |
| Gain ramp | 1 and 2 noise levels across the spectrum | Instrumental systematic |
| ExoMol opacity database | H₂O, CH₄, CO₂, CO | Opacity data |
| Exo-Transmit's own code | Same atmospheres, deck and He fill | Radiative-transfer code |
| HCN and C₂H₂ added | 10⁻⁷-10⁻⁴ | Absorbers omitted from the training grid |

Unless stated otherwise, results are for the 10⁻⁴ threshold, averaged over the four learners and four molecules. Three input variants of the design were trained on the same spectra. The first read all 104 bins, the input of the re-implemented classifier. The "no-optical variant" read the 101 bins without the three optical points. The "AIRS-only variant" read the AIRS bins above 1.95 µm alone. Recall is the share of present labels a design reports as present. Two transplant experiments located the haze failure. In the first, hazed optical points were copied into clean spectra. In the second, clean optical points were restored in hazed spectra. Supplementary Section S2.3 reports the levels that matter for what follows, which were chosen after the runs. The other levels, and per-learner values, are in the repository.

The stress test, in the manner of a corruption benchmark [@67], measured three quantities. The loss is the clean accuracy minus the accuracy under the departure. The irreducible loss is the clean accuracy minus the accuracy of the design retrained with the departure present. The third quantity was the loss of the design trained on a randomised grid, in which each planet independently carried haze, spots and extra noise [@68].

Five failure-detection decline rules were scored alongside. A decline rule withholds the classifier's answer on spectra it flags as unreliable. Two are confidence rules: the probability margin ("margin") and the spread of the four learners' probabilities ("learner-spread") [@69]. Three are distance rules, which read a spectrum's distance from the training set. They are the Mahalanobis distance [@70], the mean distance to the 10 nearest training spectra ("k-NN distance") [@71] and the principal-component reconstruction error ("PCA"). Each rule's threshold is the 90th percentile of its score on the clean test spectra. Each rule therefore declines about 10 % of the clean spectra by construction; the margin rule declines 7.4 % (Supplementary Section S7.2). A held-out check is reported in Supplementary Section S11.1. A rule's selective credit is defined here within the selective-classification framework [@72; @73]. It is the rule's accuracy on the planets it accepts under a departure, minus its accuracy on clean spectra at the same coverage, that is, the same fraction of planets accepted. Split-conformal coverage [@74; @75] is reported alongside. It is the fraction of planets whose conformal prediction set contains the true label, calibrated to 90 % on clean spectra. These five rules are the "existing rules" below.

### S2.3 The cost of each departure and the label categories under it (old Section 3.3)

This subsection reports the cost of each departure to the re-implemented classifier and, with the departure included in the reference test at its true strength, how the errors divide between labels that test resolves and labels it does not.

**Table S5.** The classifier under each departure (threshold 10⁻⁴; mean over four learners and four molecules). Losses are in points below clean accuracy; the irreducible loss is that of the design retrained with the departure present (Supplementary Section S2.2). An accuracy's standard deviation across fits is about 0.7 points per learner and molecule (Supplementary Section S1.2). The existing rules on the same cases are in Table SD3. From the stress-test run, whose clean baseline (81.1 %, recall 63 %) differs by 0.1 point from the evaluation run of Tables S4, S7, S16 and SE8.

| Departure | Accuracy (%) | Loss | Irreducible loss | Loss after randomised training |
| :-- | --: | --: | --: | --: |
| None (clean) | 81.1 | — | — | 1.8 |
| Grey cloud deck, 10³ Pa | 78.2 | 2.9 | — | 2.7 |
| Grey cloud deck, 10² Pa | 71.3 | 9.8 | 2.6 | 6.1 |
| Haze, 2 × 10⁶ m⁻³ | 69.0 | 12.1 | — | 3.9 |
| Haze, 3 × 10⁷ m⁻³ | 63.4 | 17.7 | 2.3 | 6.8 |
| Haze, 2.4 × 10⁸ m⁻³ | 62.3 | 18.7 | — | 10.5 |
| Unocculted spots, 10 % | 74.3 | 6.8 | 2.3 | 3.5 |
| Unocculted spots, 20 % | 70.3 | 10.8 | 3.7 | 5.0 |
| Spots 20 % + haze 3 × 10⁷ m⁻³ | 62.2 | 18.8 | 3.7 | 7.9 |
| White noise, 2 × σ | 71.8 | 9.3 | 7.3 | 8.3 |
| White noise, 3 × σ | 67.5 | 13.5 | 11.8 | 12.6 |
| Correlated noise, 2 × σ | 68.7 | 12.4 | 10.2 | 13.2 |
| Gain ramp, 2 noise levels | 71.2 | 9.8 | 1.6 | 11.7 |
| ExoMol opacity database | 78.2 | 2.9 | 1.0 | 4.1 |
| Exo-Transmit radiative transfer | 77.6 | 3.5 | 2.8 | 4.4 |
| HCN and C₂H₂ added | 81.0 | 0.1 | −0.4 | 2.0 |

The classifier lost little to a different opacity database, a different radiative-transfer code, the addition of HCN and C₂H₂, or a cloud deck inside its training prior. It lost far more to haze, spots, a high deck (above the prior's limit) and extra noise (Table S5). Retraining with the departure present recovered most of the aerosol losses but little of the noise losses. Retrained this way, the design recovered 87 % of the haze loss and 65-80 % of the spot, deck and compound losses, but only 13-21 % of the noise losses. By this measure, the aerosol losses were already of a different kind. Training on a randomised grid that mixed haze, spots and extra noise (Supplementary Section S2.2) left more of each aerosol loss than retraining on the departure itself. Under correlated noise and the gain ramp, it also lost more than the clean design.

![Figure S2](figures/note_fig3_haze.png)

**Figure S2.** (a) A clear-atmosphere test planet with CH₄ above 10⁻⁴ at Tier-3 binning, without and with haze (noise-free). (b) Recall, the share of planets containing a molecule for which it was reported, against haze density for three input sets. Error bars are standard errors over the 16 molecule-learner cells.

The largest loss had a mechanism that the optical-excess score of Supplementary Section S5.1 detects. Under the column-filling haze at 3 × 10⁷ m⁻³, the MLP, RFC and SVC learners reported CH₄ on 0-5 % of planets. On clean spectra they reported it on 26-33 %, and it was truly present on 38 %. Their H₂O recall fell to about 0 %, and the MLP's mean confidence rose from 0.95 to 1.00. Yet the molecular bands were intact. The haze added 1,094 ppm to the three optical points, 140 ppm across Ariel's NIRSpec channel and 5 ppm across AIRS (medians over planets and bins). The AIRS band amplitudes were unchanged (Figure S2a).

Four versions of the design that differed only in their input placed the cause in the optical points themselves (Table S6). Normalising with only the bins above 1.1 µm changed nothing. Removing the optical points cut the haze loss from 17.7 to 5.6 points. Using only the AIRS bins cut it to 0.5 and removed the spot loss. The two transplant experiments of Supplementary Section S2.2 confirmed the attribution. Copying only the three hazed optical points into clean spectra reproduced the failure: CH₄ recall was 8.8 %, against 11.6 % under haze and 72.3 % clean. Restoring clean optical points in hazed spectra removed it (73.5 %). The optical points do carry information. The no-optical variant cost 3.8 points on clean spectra and the AIRS-only variant 7.4. The AIRS-only variant is therefore a fallback with a price, not a replacement.

**Table S6.** The design with four inputs, each retrained on the same spectra (threshold 10⁻⁴; mean over four learners and four molecules; standard deviation across fits about 0.7 points per learner and molecule). Cells: accuracy (%), with the recall (%) in parentheses. Haze densities in m⁻³. From the stress-test run, whose clean baseline (81.1 %, recall 63 %) differs by 0.1 point from the evaluation run of Tables S4, S7, S16 and SE8.

| Classifier input | Clean | Haze 2 × 10⁶ | Haze 3 × 10⁷ | Haze 2.4 × 10⁸ | Spots 20 % | Spots + haze |
| :-- | --: | --: | --: | --: | --: | --: |
| All 104 bins (re-implemented classifier) | 81.1 (63) | 69.0 (23) | 63.4 (6) | 62.3 (3) | 70.3 (26) | 62.2 (3) |
| All bins, normalised with the bins above 1.1 µm | 80.9 (61) | 68.6 (21) | 63.3 (6) | 62.3 (3) | 69.9 (25) | 62.5 (3) |
| Optical points removed | 77.3 (53) | 76.8 (51) | 71.7 (33) | 65.1 (14) | 74.1 (44) | 69.5 (27) |
| AIRS bins only (above 1.95 µm) | 73.7 (44) | 73.6 (44) | 73.2 (44) | 70.8 (41) | 73.9 (45) | 73.4 (45) |

The failure was not an artefact of the column-filling haze. Three confined hazes were also used: one below 1 Pa, one with log₁₀ a ≈ 3.1 and one with log₁₀ a ≈ 4.1. Their optical excess was a third to a half of the column-filling haze's. Under them the re-implemented classifier still lost 14.7, 14.1 and 16.2 points, and its recall of present labels fell from 64 % to 16, 17 and 11 %. The no-optical variant lost 1.3, 2.5 and 6.7 points, and the AIRS-only variant 0.1, 0.2 and 0.9. The sizes changed but the ordering did not: the failure enters through the optical points, whatever the haze's vertical extent. Where the haze slope is confined to the optical points, the no-optical variant recovered more. It was the most accurate of the three input variants under the two weaker hazes (76.1 and 74.9 %).

With the departure in the counterfactual model at its true strength, the Δχ² test resolved about as many labels under haze and spots as on clean spectra, and fewer under a high deck (Figure S3a; Table S7). Under the column-filling haze slightly fewer water labels were resolved, since water's bands lie under the near-infrared slope the haze adds, and more CO₂ labels were resolved. With the density known, the slope pins the scale height and removes part of the temperature-abundance degeneracy. Under 20 % unocculted spots, held at their true coverage and temperature, the resolved fractions moved by 0.5 to 2.5 points. The contamination deepens the transit by a few per cent at every wavelength, and a test that includes it loses nothing. A grey deck at 10² Pa lies above the prior's limit of 5 × 10² Pa. With this deck held at its true pressure, the loss of resolved labels fell almost entirely on absent labels. Resolved H₂O absent labels fell from 226 to 93 of 591, and present ones from 194 to 173 of 364. The deck hides the deep atmosphere where a small abundance would have shown, which raises the lowest abundance that can be excluded.

**Table S7.** Label categories of the re-implemented classifier's errors under each departure (threshold 10⁻⁴; mean over the four learners), from the departure-aware Δχ² test at the calibrated thresholds, with the departure held at its true strength; the same five quantities for every departure. Under a departure a label counts as resolved when that test resolves it, not when the clean-spectrum posterior does. Binomial standard errors are below 1.7 points on the fractions of labels and below 4 points on the error shares. "Introduced" errors are those the learner does not make on the clean spectrum. The clean row gives the share of errors on confidently recoverable labels by the Δχ² test and, in parentheses, by the posterior (Supplementary Section S3.3). The test with these pooled thresholds places more errors on resolved labels than the posterior does, so the departure rows are to be read against the test's own clean row; the shares under class-conditional thresholds are given in the text.

| | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | --: | --: | --: | --: |
| Clean: unresolved labels | 29 % | 56 % | 41 % | 29 % |
| Clean: accuracy | 84.3 | 75.3 | 80.7 | 84.6 |
| Clean: recall on confidently recoverable present labels | 83 % | 65 % | 82 % | 84 % |
| Clean: all errors on confidently recoverable labels, Δχ² (posterior) | 50 (25) % | 34 (20) % | 31 (20) % | 36 (19) % |
| Haze 3 × 10⁷ m⁻³: unresolved labels | 26 % | 62 % | 24 % | 28 % |
| Haze: accuracy | 66.6 | 62.1 | 63.6 | 61.6 |
| Haze: recall on present labels the test resolves | 14 % | 1 % | 13 % | 2 % |
| Haze: introduced errors on labels the test resolves | 87 % | 64 % | 81 % | 79 % |
| Haze: all errors on labels the test resolves | 75 % | 45 % | 70 % | 67 % |
| Spots 20 %: unresolved labels | 28 % | 54 % | 39 % | 27 % |
| Spots: accuracy | 74.6 | 67.8 | 70.3 | 68.8 |
| Spots: recall on present labels the test resolves | 44 % | 30 % | 45 % | 28 % |
| Spots: introduced errors on labels the test resolves | 79 % | 65 % | 57 % | 80 % |
| Spots: all errors on labels the test resolves | 66 % | 47 % | 43 % | 62 % |
| Deck 10² Pa: unresolved labels | 30 % | 72 % | 47 % | 37 % |
| Deck: accuracy | 75.1 | 67.3 | 73.5 | 69.8 |
| Deck: recall on present labels the test resolves | 45 % | 36 % | 58 % | 34 % |
| Deck: introduced errors on labels the test resolves | 82 % | 51 % | 52 % | 76 % |
| Deck: all errors on labels the test resolves | 68 % | 36 % | 36 % | 61 % |
| Noise × 2: unresolved labels | 50 % | 78 % | 72 % | 51 % |
| Noise × 2: accuracy | 75.2 | 69.2 | 69.7 | 73.7 |
| Noise × 2: recall on present labels the test resolves | 57 % | 53 % | 61 % | 57 % |
| Noise × 2: introduced errors on labels the test resolves | 61 % | 32 % | 23 % | 53 % |
| Noise × 2: all errors on labels the test resolves | 45 % | 20 % | 17 % | 36 % |
| Noise × 3: unresolved labels | 65 % | 87 % | 86 % | 67 % |
| Noise × 3: accuracy | 70.2 | 65.5 | 66.2 | 68.5 |
| Noise × 3: recall on present labels the test resolves | 39 % | 45 % | 61 % | 45 % |
| Noise × 3: introduced errors on labels the test resolves | 56 % | 23 % | 10 % | 41 % |
| Noise × 3: all errors on labels the test resolves | 41 % | 13 % | 8 % | 28 % |

By the pooled thresholds, four fifths of the errors the haze introduced for CH₄, CO₂ and NH₃, and two thirds of those for H₂O, lay on labels the departure-aware test resolves (Table S7). With the haze's strength known, the test still resolved the methane labels. The classifier's recall on the present CH₄ labels the test resolves nevertheless fell from 83 % to 14 %. The spots acted in the same way at lower amplitude. They cost half to two thirds of that recall while the test resolved as many labels as before. The deck sat between haze and noise. Four fifths of its introduced errors on CH₄ and NH₃, whose bands sit high, lay on labels the test resolves, and only half of those on H₂O and CO₂. Of the labels resolved on the clean spectrum, a third of the H₂O labels and a tenth of the CO₂ labels were unresolved under the deck. The classifier's errors on those labels are errors on unresolved labels. Under threefold noise the unresolved fraction roughly doubled. Most of the introduced errors then lay on unresolved labels, except on CH₄, where 56 % lay on labels the test resolves. The pooled thresholds place present-label errors on resolved labels too readily: on clean spectra they place 50 % of CH₄ errors on confidently recoverable labels where the posterior places 25 %. With thresholds calibrated separately for each class, the test agreed with the posterior on 83-89 % of the classifier's errors, against 71-85 % pooled, and the shares on resolved labels fell (Table SC2). The ordering was unchanged and sharper: every aerosol cell exceeded the noise cell of the same gas by at least 20 points, most noise errors lay on unresolved labels for every gas, and the majority of aerosol errors lay on labels the test resolves for CH₄ and NH₃ and about half for H₂O and CO₂. Three caveats apply here. The departure's strength is held at its true value (Supplementary Section S3.1), which a mission would not know. The shares on resolved labels are upper bounds (Supplementary Section S3.2; Supplementary Section S3.5). None of these shares classes an error by the clean-spectrum posterior.

![Figure S3](figures/fig4_identifiability.png)

**Figure S3.** The label categories under each departure. (a) Fraction of labels resolved at Tier-1 precision by the calibrated Δχ² test, per molecule, on clean spectra and under each departure with the departure in the counterfactual model; the noise cases are the clean Δχ² divided by c². (b) Share of errors on labels the same test resolves: all errors on clean spectra, and the errors each departure introduces (Table S7). (c) Posterior probability of the true CH₄ class from the clear-model and the free-haze retrievals of the same hazed spectra (Supplementary Section S7.2), against the clean-spectrum posterior, on a logit scale clipped at 0.001 and 0.999; the grey lines mark 0.05 and 0.95. Error bars are binomial standard errors.

## S3. The reference retrieval and the label categories in detail

### S3.1 The reference retrieval and when a label is resolved (old Section 2.4)

This section defines when a label is resolved at level *q* under a stated model and prior, and describes the two tests used to measure it: a cheap fitting test and a full retrieval, the reference retrieval. Consider planet *i* with true parameters θ and molecule *X*. The label "X > 10⁻⁴" is called confidently recoverable at precision σ and level *q* when the spectrum gives the true class a posterior probability p_true above *q* under a stated population and forward model. It is unresolved when 1 − *q* ≤ p_true ≤ *q* and confidently misclassified when p_true < 1 − *q*. The level is *q* = 0.95 unless stated otherwise. This is a measure of posterior assurance under that model and prior. It is not an information limit, and it does not say that every opposite-label atmosphere has been excluded. The prevalence of the three categories as a continuous function of *q* is given in [[Main: threshold curves for each population and prior]]. A cheap fitting test approximates the posterior criterion:

Δχ²ᵢ(X) = min over θ′ with X = 10⁻⁴ and over δ of Σ_b [(S_b(θ) − S_b(θ′) − δ) / σ_b]² (eqS1)

where S_b(θ) is the model transit depth in bin *b* for parameters θ, σ_b is the planet's Tier-1 noise in that bin and δ is an additive depth offset. The sum runs over the 104 Tier-3 bins. Δχ² is thus the noise-weighted misfit of the best-fitting atmosphere with *X* at the boundary; a large value means that no such atmosphere fits the spectrum within the noise. The minimum runs over the population's nuisance parameters, the quantities that shape the spectrum but are not being tested, with *X* held at the 10⁻⁴ boundary. These are the temperature, over 0.7-1.05 times the equilibrium temperature T_eq; the grey cloud top, over 5 × 10² to 10⁶ Pa; and the other three abundances, over 10⁻⁹ to 10⁻². Band depth is monotone in abundance when the other parameters are held fixed, so the boundary is where the opposite class comes closest in that sense; once the nuisance parameters are re-optimised, a better opposite-class fit can lie away from the boundary, which would inflate Δχ². On 100 planets, minimising over the full opposite abundance range as well lowered Δχ² by more than 0.1 on 8.8 % of labels and changed the verdict on 0.8 %, with 99 % of the optima at the boundary; the restriction therefore does not inflate the statistic, although the optimiser's incomplete convergence does, in that direction, on about 9 % of labels (Table SC1, row AD8; `results/dchi2_full_class.txt`). The minimum was found by the Nelder-Mead method, started from the true parameters and from two random draws from the prior (median 569 forward calls per planet-molecule). If the search misses the minimum, Δχ² is inflated and the resolved share overstated. Under a departure, the counterfactual model also includes the departure's physics at its true strength. The test therefore assumes a correct model of the departure, which a mission would not have. Supplementary Section S7.2 measures the price of fitting the strength for haze. White noise at *c* times σ needs no run, since Δχ² scales as 1/*c*².

The test replaces each class's integrated likelihood by a single best fit: the true class by its perfect fit and the opposite class by its best-fitting point. Its discrepancy from the posterior therefore depends on the likelihood volumes of both classes and can have either sign, so its scale was calibrated empirically against a nested-sampling retrieval [@76; @77] of all 955 test planets. A retrieval of this kind combines a prior, the distribution of atmospheres assumed before the spectrum is seen, with the fit to the spectrum. The result is the posterior, the probability distribution of the atmosphere's parameters given the spectrum. The retrieval used the nestle implementation with its multi-ellipsoid sampler, 100 live points and at most 20,000 likelihood calls. It fitted the same free quantities as the test and the four abundances, under uniform priors on the population's ranges. It took a median of 3,961 calls and 19.9 min per planet. For every label it gave p_true, the posterior probability of the true class. For a present label, p_true is the P-statistic of Bocchieri et al. [@50], which that study used at a threshold of about 10⁻⁵. For an absent label, p_true is one minus the P-statistic. A label is confidently recoverable at level *q* if p_true > *q*, with *q* = 0.95 throughout. For each molecule, the threshold was set by a logistic regression of the indicator 1[p_true > 0.95] on Δχ² over the 955 planets, at the Δχ² where the fitted probability crosses one half; the test thus represents the posterior property "p_true > 0.95 is more likely than not at this misfit", and its rank agreement with the posterior is reported with it (Supplementary Section S3.3). Because the prior gives absent labels a head start, a present label reaches 0.95 only with a Bayes factor of 47 and an absent label with 8, so one pooled threshold blends two standards. Thresholds were therefore also calibrated separately for truly present and truly absent labels (Supplementary Section S2.3; `checks/class_conditional_calibration.py`), and the label categories of the errors under departures are reported under both calibrations. The looser level 0.84, which corresponds to one sigma on one side, is reported as a sensitivity check. This level was fixed in the calibration script before any retrieval ran, but no expectation for it was recorded. The retrieval's own accuracy, the fraction of labels with p_true > 0.5, is reported as reference-model performance under its prior and forward model. It is not an upper bound on another classifier's accuracy: posterior thresholding is Bayes-optimal only under the matching population and observation model, and here the test population is POP-I, the prior POP-III's, and the main inputs noise-free. The re-implemented classifier's excess error over this reference on the 200 noisy realisations is reported in Supplementary Section S3.3.

Unless stated otherwise, the retrieval was run on the noise-free spectrum, with the Tier-1 σ in the likelihood only. The classifier, by contrast, reads one noisy realisation. "Tier-1 precision" refers throughout to this retrieval of the noise-free spectrum, and "Tier-1 noise" to spectra with Tier-1 noise added. To measure the difference, a fixed random set of 200 planets was also retrieved on the classifier's own noisy realisation (Supplementary Section S3.3).

The retrieval's abundance prior is POP-III's, 10⁻⁹-10⁻², which is wider than POP-I's. Under it, an uninformative spectrum already gives p_true = 0.71 for an absent label and 0.29 for a present one. An absent label therefore reaches 0.95 with a Bayes factor of 8 against the opposite class, whereas a present label needs 47. Here a Bayes factor is the factor by which the spectrum changes the odds of one class against the other. Prevalences are therefore reported for present and absent labels separately. They are also reported with a label counted as resolved when its Bayes factor exceeds 19 relative to the prior odds, which removes the unequal class odds of the prior but not its within-class abundance and nuisance priors, on which the class evidences still depend. The 200-planet subsample was retrieved a third time under POP-I's own prior, 10⁻⁷-10⁻², to measure the prior's effect directly (Supplementary Section S3.3).

The retrieval's forward model is the training model itself, with the planetary radius fixed and a small depth offset free. "Unresolved" therefore means not resolved at the 0.95 level under this prior and this forward model. A chemically informed model or a narrower prior could resolve some of these labels, and a free radius could leave others unresolved.

The population is stated explicitly. It is the planets and abundances of POP-I at each planet's Tier-1 transit count, retrieved under POP-III's prior. The true joint distribution of atmospheric conditions among Ariel's targets is unknown. Every prevalence reported here is therefore a prevalence for POP-I under POP-III's prior. Supplementary Section S4.2 measures how the real spectra sit against it.

### S3.2 The label categories and the classifier's errors (old Section 2.5)

Each error of the classifier was assigned the category of its label on the same spectrum. On clean spectra a label is confidently recoverable if p_true > 0.95, unresolved if 0.05 ≤ p_true ≤ 0.95 and confidently misclassified if p_true < 0.05. A confidently misclassified label is thus one on which the retrieval strongly favours the wrong class. An error is counted as an error on a confidently recoverable label, on an unresolved label or on a confidently misclassified label accordingly. On an unresolved label the spectrum, read under this prior, gives no confident answer; a better classifier can still lean the right way on such a label, as Supplementary Section S3.3 shows, but the label stays unresolved at that level. The categories do not divide the errors into those a better design can and cannot remove: a posterior of 0.94 for the true class and one of 0.50 both count as unresolved. Confidently misclassified labels are one in 3,820 on clean spectra (Supplementary Section S3.3). In practice, therefore, the errors that are not on confidently recoverable labels are errors on unresolved labels. Under a departure, the category follows from the departure-aware Δχ² at the threshold calibrated on clean spectra. The departure changes the parameter degeneracies, so the calibration need not carry over; the departure rows are therefore likelihood-based diagnostics, read against the test's own clean row, rather than extensions of the posterior-defined categories. An error under a departure is never classed by the clean-spectrum posterior alone, because the departure may remove information the clean spectrum carried. Where a count uses that posterior, it is described as a count on labels resolved on the clean spectrum.

Some errors arise from an unlucky noise draw on a confidently recoverable label. Such an error is counted on a confidently recoverable label, although a retrieval of that noisy realisation may not resolve it. The shares of errors on confidently recoverable labels are therefore upper bounds, and Supplementary Section S3.3 measures the gap.

The prevalence of each category is the fraction of the classifier's errors in it. The expectation recorded before the runs was that haze errors would lie mostly on labels the departure-aware test resolves and noise errors mostly on unresolved labels (Table SC1, row B4). As a post-hoc refinement, the errors under a departure were further split into two groups. Shared errors are those the learner also makes on the clean spectrum; the others are those the departure introduces.

On real spectra, the posterior under the training prior is not a reliable reference. For these spectra, Supplementary Section S4.2 also reports a weaker, operational category: an error is called repairable in the operational sense if another learner reading the same spectrum finds the label. That learner can, however, be wrong.

### S3.3 The label categories at Tier-1 precision (old Section 3.2)

**Table S4.** Prevalence of unresolved labels on the 955 POP-I planets at Tier-1 precision, from the posterior of the retrieval of every noise-free spectrum (Supplementary Section S3.1), with the retrieval's accuracy (a reference under its model and prior, not an information limit) and the classifier's clean accuracy on the same 955 spectra. The rows count the labels with p_true below the stated level; one of the 3,820 labels is confidently misclassified (p_true < 0.05), so the rows give the unresolved prevalence to within that label. The prevalence as a continuous function of the level is in [[Main: threshold curves for each population and prior]]. The classifier's accuracy comes from the evaluation of Table SE8, which differs from the reproduction run of Supplementary Section S1.2 in its planet set and training draw. The Bayes-factor row removes the prior's 0.71/0.29 head start. No expectation was recorded for the 0.84 level. The three rows on POP-I's own prior use the 200-planet subsample, with the training prior on the same planets in parentheses. The binomial standard error of a percentage is below 1.7 points over 955 planets and below 3.6 points over 200.

| | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | --: | --: | --: | --: |
| Unresolved, p_true < 0.95, all labels | 32 % | 54 % | 44 % | 32 % |
| Unresolved, present labels | 38 % | 57 % | 58 % | 46 % |
| Unresolved, absent labels | 29 % | 52 % | 35 % | 23 % |
| Unresolved, labels more than half a decade from 10⁻⁴ | 18 % | 44 % | 33 % | 19 % |
| Retrieval right (p_true > 0.5) on unresolved labels | 81 % | 85 % | 86 % | 81 % |
| Unresolved, Bayes factor < 19 against the prior odds | 39 % | 62 % | 50 % | 35 % |
| Unresolved, p_true < 0.84 | 17 % | 28 % | 27 % | 19 % |
| Unresolved, POP-I's own prior, all labels | 33.5 (29.5) % | 62.5 (56.0) % | 51.0 (45.0) % | 36.5 (33.5) % |
| Unresolved, POP-I's own prior, absent labels | 35.7 (27.8) % | 66.7 (55.0) % | 44.4 (34.9) % | 32.8 (26.1) % |
| Unresolved, POP-I's own prior, present labels | 29.7 (32.4) % | 56.2 (57.5) % | 62.2 (62.2) % | 42.0 (44.4) % |
| Retrieval accuracy (reference), all labels | 93.7 | 91.6 | 93.8 | 93.9 |
| Retrieval accuracy, present labels | 88.3 | 81.6 | 88.3 | 88.4 |
| Retrieval accuracy, absent labels | 97.0 | 97.8 | 97.5 | 97.4 |
| Classifier, clean | 84.3 | 75.3 | 80.7 | 84.6 |
| Gap | 9 | 16 | 13 | 9 |

This subsection reports what share of labels is resolved at the 0.95 level under the stated model and prior at Tier-1 precision, and where the classifier's errors fall relative to them. A third to a half of the labels were unresolved at the 0.95 level (Table S4). Part of this came from the threshold itself. A fifth of the labels lay within half a decade of 10⁻⁴, and nine in ten of these were unresolved; they supplied 17-20 points of each prevalence. Whether a label was resolved depended first on that distance and second on the planet's noise. Labels one to two decades from the boundary were unresolved in 12-36 % of cases. Absent labels two to three decades below it were unresolved in 1-8 % of cases for CH₄, CO₂ and NH₃ but in 31 % for H₂O. These unresolved H₂O labels lay on the planets whose noise leaves water unconstrained at any abundance.

The prior moved the prevalence by a few points. Removing the prior's head start raised the fractions by 3-8 points. Under POP-I's own prior, the 200-planet subsample's unresolved fraction rose from 41 to 46 %. Between these two log-uniform priors, the rise fell on absent labels (up to 12 points for one molecule; Table S4). Present labels moved by less than three points. The priors agreed on whether a label was resolved for 92-95 % of labels, and no label was confidently misclassified under either.

A population of another form moved the prevalence much further. The comparison used 200 Mission Candidate Sample planets with FastChem equilibrium chemistry and clear atmospheres, under the same prior. Their unresolved fraction was 19 % for CH₄, 24 % for H₂O, 14 % for CO₂ and 7 % for NH₃ (95 % intervals 14-25, 18-29, 10-19 and 4-11). For POP-I on the same planets it was 32, 57, 48 and 30 % (`results/identifiability_mcs.txt`). Almost no planet had CO₂ or NH₃ above 10⁻⁴, so those labels were nearly all absent. On this population, more of the re-implemented classifier's errors lay on confidently recoverable labels: 56 % fell on unresolved labels, against 88 % for POP-I on the same planets by the same vote. Its errors on confidently recoverable labels rose from 17.5 of 788 labels for POP-I on the same planets to 42.5 of 800 (43.3 over ten draws; `results/identifiability_mcs_split.txt`, `identifiability_mcs_ensemble.txt`). This run had no recorded expectation for the prevalence, but it had one for the split.

Physically distinct compositions do produce indistinguishable spectra under this population. On TOI-2136 b, one atmosphere had H₂O at 10⁻²·²⁸ and another had it at the 10⁻⁴ threshold. Their spectra differed by at most 55 ppm, against a median σ of 269 ppm (Δχ² = 0.46 over 104 bins; full parameters in `results/worked_example.txt`). The retrieval gave the true class a posterior of 0.70. In POP-I, 51 planets had H₂O more than a decade above the threshold and an unresolved H₂O label. Only 17 % of the planets had all four labels confidently recoverable, 3 % had none, and a third had both CH₄ and H₂O confidently recoverable. The one planet retrieved in the consortium study [@7] carried a typical unresolved label: CH₄ at 10⁻³·¹, with a 48 % posterior at Tier 1.

Even inside its simulator the classifier was 9-16 points below this reference (Table S4). Three quarters to four fifths of its clean errors fell on unresolved labels. Only 19-25 % fell on confidently recoverable labels, and effectively none on a confidently misclassified label. This split depended on the 0.95 level. The share on confidently recoverable labels was 38 % at 0.84, and 74 % at 0.5, where the posterior merely leans to the right answer. An unresolved label is not an uninformative one. The retrieval was right on 81-86 % of unresolved labels, against a majority class of 53-60 %. Only 15-19 % of these labels lay within 0.1 of the prior's 0.29.

On the 200 noisy realisations, the noisy posterior read at p ≥ 0.5 was more accurate than the classifier on every gas, by 6.4-9.6 points: the classifier's error was 14.4, 25.6, 16.9 and 16.9 % for CH₄, H₂O, CO₂ and NH₃ against 7.5, 16.0, 10.5 and 9.0 % for that rule, so 38-48 % of its error was excess over a reference that reads the same noisy spectrum (`results/excess_error.txt`). The reference is not a bound: it was run under POP-III's prior, wider than the test population's, so it is not the Bayes rule for POP-I, and its remaining error is not an irreducible floor. Rerun under POP-I's own prior, 10⁻⁷-10⁻², on the same realisations, it removed 38-55 % of the classifier's error, 6.4-9.6 points on every gas (`results/excess_error_popprior.txt`). It shows that a sizeable share of the error on unresolved labels can be removed. The learners did well on confidently recoverable labels but only a few points better than the majority class on unresolved ones. On confidently recoverable labels they scored 91-98 % for CH₄, CO₂ and NH₃ and 76-93 % for H₂O. On unresolved labels they scored 58-70 %, a few points above the majority class. Recall of present labels was 35-49 % (H₂O 27 %) where the label is unresolved, against 82-84 % (H₂O 65 %) where it is confidently recoverable. On an uninformative spectrum the classifier defaulted to "absent", the prior's answer, as it did on real spectra (Supplementary Section S4.2).

**Noisy realisations.** The figures above come from noise-free spectra, but the classifier reads a noisy one. Retrieved on that noisy spectrum, 200 random planets kept the population figures, but individual labels moved. The confidently recoverable fractions changed by at most 6 points, while 5.5-11 % of labels ceased to be confidently recoverable and 4.5-12.5 % became so. Between the runs, p_true correlated at 0.67-0.79, and the retrieval's accuracy was 1.5-6 points lower. Labels with p_true below 0.05 (one in 3,820 in the noise-free population) appeared on 8 of 800. This is about the 1 % rate at which a calibrated posterior confidently misclassifies a label on data. The four learners made 590 errors on these realisations. Of these, 18.5 % lay on labels confidently recoverable by the noise-free posterior and 14.9 % on labels confidently recoverable by the noisy one. The noisy posterior got 60 % of the 590 errors right at p ≥ 0.5, against 73 % for the noise-free one. Of those right answers, 71 % were on present labels. The share of errors on confidently recoverable labels, as defined by the noise-free posterior, is therefore an upper bound. On clean spectra it overstates the share by about a fifth of its own value.

**The Δχ² test used under departures.** The Δχ² test of Supplementary Section S3.1 was calibrated against this posterior, for use with a departure in the counterfactual model (Supplementary Section S2.3). The test and the posterior agreed in rank but not in scale. Over the 955 planets, the Spearman correlations between Δχ² and logit p_true were 0.86 for CH₄, 0.80 for H₂O, 0.88 for CO₂ and 0.89 for NH₃. The scale, however, differed by an order of magnitude from the conventional one. The posterior crossed 0.95 at Δχ² = 0.45 (CH₄), 0.98 (H₂O), 0.90 (CO₂) and 0.56 (NH₃). The conventional thresholds would be 3.84, the χ² value for one parameter at 95 %, or 9, the 3σ value. The retrieval integrates over the opposite class's volume. As a result, a label is confidently recoverable when the best opposite-class fit sits only about one σ away in total χ². At the conventional 3σ, the test would call 78-88 % of labels unresolved. The calibrated thresholds are used throughout this supplement. The test took 207 core-hours on this population, against the retrieval's 365. It is therefore a check on the retrieval and not the cheap substitute it was meant to be.

### S3.4 Class-conditional thresholds and sampler convergence (from old Appendix C)

**Table SC2.** The Δχ² test with thresholds calibrated separately for truly present and truly absent labels (Supplementary Section S3.1), beside the pooled thresholds of Table S7: thresholds, the share of the classifier's clean errors on confidently recoverable labels by each calibration and by the posterior, the test's agreement with the posterior on the error subset, and the share of introduced errors on labels the departure-aware test resolves under each departure (`checks/class_conditional_calibration.py`).

| | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | --: | --: | --: | --: |
| Threshold, pooled | 0.45 | 0.98 | 0.90 | 0.56 |
| Threshold, present labels | 1.83 | 1.99 | 1.60 | 1.81 |
| Threshold, absent labels | 0.26 | 0.68 | 0.58 | 0.27 |
| Clean errors on confidently recoverable labels: pooled / class-conditional / posterior | 50 / 37 / 25 % | 34 / 27 / 22 % | 31 / 25 / 20 % | 36 / 27 / 20 % |
| Agreement with the posterior on the error subset: pooled / class-conditional | 71 / 83 % | 85 / 89 % | 83 / 87 % | 79 / 86 % |
| Haze: introduced errors on labels the test resolves, pooled / class-conditional | 87 / 75 % | 64 / 49 % | 81 / 76 % | 79 / 62 % |
| Spots: pooled / class-conditional | 79 / 68 % | 65 / 53 % | 57 / 42 % | 80 / 67 % |
| Deck: pooled / class-conditional | 82 / 71 % | 51 / 41 % | 52 / 35 % | 76 / 68 % |
| Noise × 2: pooled / class-conditional | 61 / 33 % | 32 / 22 % | 23 / 12 % | 53 / 31 % |
| Noise × 3: pooled / class-conditional | 56 / 18 % | 23 / 8 % | 10 / 5 % | 41 / 17 % |

**Sampler convergence.** Two repeats on 50 planets test the nested-sampling settings (Supplementary Section S3.1): another sampler seed (200 labels), and 400 live points with the call cap raised to 80,000 (45 planets finished within a three-hour limit per planet; 180 labels, a median of 14,191 calls). In both, p_true moved by a median of 0.005 (at most 0.075 and 0.064) and no label crossed 0.5. Ten labels (5 %) moved between confidently recoverable and unresolved at 0.95 under the seed, five each way, and seven under the live points, three becoming confidently recoverable and four ceasing to be; the unresolved fraction was 38.5 % in both seed runs, and 71 labels were unresolved at 400 live points against 70 at 100.

### S3.5 Limitations of the reference retrieval and the label categories (from old Section 4)

The retrieval-related limitations of the first revision's Discussion follow. The other limitations are in Supplementary Section S11.

**Limitations of the reference retrieval and the label categories.** The reference retrieval is a reference rule under a stated model and prior, not an information limit. Every retrieval-based number in Supplementary Sections S3.3, S2.3 and S7.2, and the label categories of Supplementary Section S8.2, comes from the noise-free spectrum with the Tier-1 σ in the likelihood. The categories are therefore those of a spectrum without noise, and the shares of errors on confidently recoverable labels are upper bounds. Retrievals of the classifier's realisation on a 200-planet subsample bound the difference on clean and hazed spectra (Supplementary Sections S3.3 and S7.2). The retrieval's abundance prior is wider than the test population's. This gives absent labels a head start of 0.71, which the reference accuracy of 92-94 % includes. The Bayes-factor row of Table S4 removes this head start. The retrieval under the population's own prior measures it at five points of prevalence in the mean (Supplementary Section S3.3). The decision scale itself is weak. The posterior crosses 0.95 at a Δχ² of only 0.45-0.98, because the prior's volume does much of the work, so a label can be confidently recoverable at 0.95 while an opposite-class atmosphere fits within the noise; the fitting test and the posterior are different measures, calibrated to agree on clean spectra, and under departures the test's categories are diagnostics (Supplementary Section S3.2).

The main retrieval holds the planetary radius fixed, with only a small depth offset free. The degeneracy among radius, reference pressure, clouds and abundances is a known nuisance of absolute-abundance retrieval. With broadband data and a full model, however, the radius-pressure part has little effect on abundance estimates [@121]. In a test on 200 planets the radius was free to vary from 0.9 to 1.1 times the catalogue value. The unresolved fraction moved by at most two points for any gas (CH₄ 29.5 to 28.5 %, H₂O 56.0 to 56.5 %, CO₂ 45.0 to 46.0 % and NH₃ 33.5 to 31.5 %; `results/identifiability_free_radius.txt`). The result is therefore robust to freeing the radius alone on these spectra. Clouds were not freed with it, and the forward model is the training model throughout. A consortium, by contrast, would run a retrieval with a free radius and a full aerosol model on a flagged planet.

The departure-aware label categories of the errors for spots and the high deck hold the departure's strength at its true value. They also rest on the Δχ² test, which on clean spectra places more errors on confidently recoverable labels than the posterior does. For haze both measures were run. There, fitting the strength cost a quarter of the confidently recoverable present CH₄ labels and 18 % of all confidently recoverable labels. The nested-sampling settings (Supplementary Section S3.1) are modest beside the 10⁵-10⁸ calls of richer retrievals. Two repeats on 50 planets, with another seed and with 400 live points, moved p_true by a median of 0.005. They moved no label across 0.5 and changed the category of at most 5 % of labels.

## S4. Real JWST spectra: conversion, validation, labels and the label audit

### S4.1 Real JWST spectra on the Ariel grid (old Section 2.6)

This subsection describes the real JWST spectra, how they were converted onto Ariel's bins, how their labels were set, and the controls used to interpret the verdicts. The primary external input was the WASP-39 b benchmark of Carter & May et al. [@24]. It combines the four JWST Early Release Science modes [@26; @27; @28; @29], using one published reduction of each. A reduction is one published processing of the raw observations. In the benchmark, the light curves were fitted uniformly over 0.52-5.3 µm and the remaining offsets between modes were measured. The MIRI LRS spectrum of Powell et al. [@25] extended the benchmark to 7.8 µm. Twenty-two further planets with public JWST transmission spectra, in 25 reductions, formed a panel (Table S2).

Each of the 104 Tier-3 bins took the inverse-variance-weighted mean of the JWST points inside it. A point only partly inside a bin was weighted by the fraction that overlapped. Modes were aligned onto a reference mode through the wavelengths where they overlap. For WASP-39 b the reference was NIRISS order 1; this alignment gave PRISM the −177 ppm offset that Carter & May fit against their atmospheric model. For the panel the reference was the mode with the most points. The two G395H detectors do not overlap; they share one offset and were fitted as a single mode (Supplementary Section S4.3). A mode that overlapped no aligned mode by at least five points kept its published level.

A reduction's mask is the set of Tier-3 bins it measures. Bins with no data were filled with a flat value at the measured mean and flagged as filled. A verdict is the re-implemented classifier's call on a label. The number of filled bins is reported with every verdict (Table S2). Each spectrum was then normalised over all 104 bins, filled ones included, which removed any global offset. The mask control below tests the effect of this normalisation.

Two noise regimes were run. JWST precision used the spectra as delivered. Ariel Tier-1 noise added the payload model's per-bin σ, at the planet's Tier-1 transit count, to the JWST noise as 500 Gaussian draws (300 for WASP-39 b). For WASP-39 b the Tier-3 transit count was also run for context. A reporting frequency is the share of draws, averaged over the four learners, in which a learner reports the molecule. No stellar-contamination correction was applied beyond each source paper's own (Supplementary Section S11.2).

The conversion was validated on the benchmark's best-fit model of WASP-39 b. The model was converted in two ways. In the first, it was binned directly onto the 104 bins. In the second, it was sampled on each mode's JWST wavelength grid with the per-point errors and then converted. The two versions differed by 22 ppm rms (104 ppm at worst, in a MIRI bin). No verdict changed on the noise-free spectra. This check validates the conversion at near-complete coverage. At the panel's partial coverage, the control is each planet's clear twin, a cloud-free model of the planet defined below, read through the same mask (Supplementary Section S4.2). Retrieved abundances depend on the reduction [@48]. The verdict's dependence on the reduction was therefore measured with a sensitivity matrix of 24 configurations (Supplementary Section S4.3).

The panel was assembled in three batches. Ten planets in thirteen reductions joined WASP-39 b in the first batch. Nine more followed once the first batch's verdicts were known and the shape flag of Supplementary Section S5.1 had been designed. Three more followed once the muting-census routing of Supplementary Section S5.1 had been designed and scored on the first two batches. The panel therefore tests each of those elements only on later batches (Table SC4).

A label is the published answer, present or absent, for one molecule on one planet, against which a verdict is scored. Labels came from published free-chemistry retrievals, which fit each gas's abundance freely rather than through a chemical model, at the 10⁻⁴ threshold. Under this label rule, a label is present where the 1σ lower bound lies above 10⁻⁴. It is absent where the upper bound or quoted upper limit lies below 10⁻⁴. It is ambiguous, and not scored, where a paper's abundance straddled 10⁻⁴ or the literature disagreed.

Labels were committed, that is, recorded with a date in the project repository, before the verdicts for the first batch (15 October 2026) and the third (29 October). The second batch's labels were committed together with its verdicts on 29 October, so the repository does not show their order. WASP-39 b's scored labels were set on 29 October, after its verdicts. Its H₂O and CH₄ labels match the expectations of 16 October. The H₂O label rests on the free retrieval of Deka et al. [@78]: log₁₀ −2.08 ± 0.09 with patchy clouds and −2.64 ± 0.08 with Mie aerosols. No free retrieval prints a CH₄ limit, with one exception: Niraula et al. [@NEW: Niraula 2023] print a CH₄ abundance of 10⁻⁵·⁵⁵, below the threshold. The CH₄ label rests on the 3σ limit of 5 × 10⁻⁶ from the equilibrium models of Rustamkulov et al. [@29].

Three labels rest on detections at or below about 3σ. They are kept but marked tentative. They are GJ 1214 b's CH₄ and CO₂ (2.0 and 2.4σ alone; for the two gases jointly against a flat line, the source [@86] gives 3.3 and 3.6σ for its two reductions in its abstract and 3.3 and 3.8σ in its text) and TOI-732 c's CH₄ (3.2σ in the set-up used, 3.0-4.6σ across set-ups).

The first batch's labels came from a literature survey made before this rule was written down. Two K2-18 b H₂O labels had been frozen as absent, although their published limits lie above the threshold. These two labels were withdrawn after the verdicts were known (Supplementary Section S4.3). A split verdict, with two of the four learners each way, earns half credit (Supplementary Section S5.1).

All 104 panel label cells were checked against their sources after the verdicts were known (`results/jwst_panel/label_sources.csv`; counts in Supplementary Section S4.3). Apart from the two withdrawals, labels were left as committed. The routing method's score is also reported on two other sets. One is the set that follows the rule throughout (65 labels). The other is the set that also drops every judgement call (59 labels; `label_sensitivity.py`, Supplementary Section S5.3).

The batches were not a systematic sample. They were the planets whose public reductions and free-chemistry constraints were found in three successive literature searches (`jwst_validation_brief.md`). The methane planets were sought because methane had been reported. Six rocky planets with flat spectra fix no label and were dropped: TOI-836 b, TOI-776 b and c, GJ 357 b, LTT 1445 A b and GJ 1132 b. HAT-P-1 b, LTT 9779 b and WASP-69 b had no public reduction when the panel was assembled. HAT-P-1 b's reduction appeared later, and the planet joined the fourth batch. GJ 3090 b had no limit that held across its retrievals. Throughout, "right" means agreement with these published retrievals, which are themselves model-dependent.

**Table S2.** The JWST panel. Host T_eff is from the Mission Candidate Sample. Filled bins are of the 104 Tier-3 bins. Labels are scored at 10⁻⁴ (P present, A absent, amb. ambiguous and not scored). The twin abundances, from the source retrievals, render each planet's clear twin. The twins of TOI-421 b and HAT-P-18 b take only the published water abundance. HD 189733 b's water and CO₂ follow its 3-5 × solar metallicity, with the other gases at the abundance floor. HD 209458 b's twin uses the free reanalysis in its second source, because the first is an equilibrium retrieval. Where a source gives only an upper limit, the twin takes a value at or below it (`jwst_panel.py`). The three K2-18 b rows share one twin, whose CO₂ and NH₃ follow Hu et al. [@35]. ‡ marks a label that departs from the rule of Supplementary Section S4.1. † marks a tentative label. "AIRS only" marks reductions with no data below 1.95 µm.

| Planet (reduction) | Host T_eff (K) | Source | Filled bins | Labels CH₄ / H₂O / CO₂ / NH₃ | Twin log₁₀ CH₄ / H₂O / CO₂ / NH₃ |
| :-- | --: | :-- | --: | :-- | :-- |
| WASP-39 b | 5,432 | [@24; @25] | 1 | A / P / amb. / amb. | −7.0 / −2.3 / −4.5 / −7.0 |
| TOI-270 d (Felix) | 3,506 | [@33; @79] | 17 | P / amb. / P / A‡ | −1.64 / −1.10 / −1.67 / −5.0 |
| TOI-270 d (Holmberg, AIRS only) | 3,506 | [@32; @79] | 63 | P / amb. / P / A | −1.64 / −1.10 / −1.67 / −5.0 |
| K2-18 b (Madhusudhan) | 3,457 | [@31; @80; @81] | 5 | P / amb. / amb. / A | −1.74 / −4.0 / −3.35 / −5.6 |
| K2-18 b (Schmidt) | 3,457 | [@34] | 16 | P / amb. / amb. / A | −1.74 / −4.0 / −3.35 / −5.6 |
| K2-18 b (Hu) | 3,457 | [@35] | 16 | P / A / amb. / A | −1.74 / −4.0 / −3.35 / −5.6 |
| TOI-1231 b | 3,553 | [@36] | 30 | P / amb. / P / amb. | −0.85 / −3.0 / −1.90 / −4.0 |
| TOI-421 b | 5,466 | [@39] | 15 | A / amb. / A / amb. | −7.0 / −3.0 / −7.0 / −7.0 |
| HAT-P-18 b | 4,803 | [@37; @82] | 56 | A / amb. / A / A | −7.0 / −3.03 / −7.0 / −7.0 |
| WASP-166 b | 6,037 | [@44] | 14 | A / P / P / amb. | −7.9 / −1.30 / −2.23 / −4.0 |
| WASP-107 b (AIRS only) | 4,411 | [@40; @41] | 37 | A / P / amb. / A | −5.8 / −2.1 / −3.9 / −5.0 |
| HD 189733 b (AIRS only) | 5,050 | [@38] | 48 | A / amb. / A / A | −7.0 / −2.9 / −5.3 / −7.0 |
| HAT-P-26 b (AIRS only) | 5,034 | [@43] | 69 | A / P / P / A | −5.5 / −2.07 / −2.91 / −4.2 |
| GJ 3470 b (AIRS only) | 3,652 | [@42] | 51 | amb. / P / P / A | −4.05 / −1.08 / −2.47 / −7.3 |
| *Second batch* | | | | | |
| GJ 9827 d | 4,269 | [@83] | 54 | amb. / P / amb. / amb. | −7.0 / −1.86 / −7.0 / −7.0 |
| WASP-52 b (AIRS only) | 4,921 | [@84] | 67 | A / amb. / amb. / amb. | −7.0 / −3.41 / −5.09 / −7.0 |
| L 98-59 d (AIRS only) | 3,415 | [@85] | 67 | A / A / amb. / A | no twin (H₂S/SO₂ spectrum) |
| GJ 1214 b (AIRS only) | 3,101 | [@86] | 66 | P† / amb. / P† / amb. | no twin (CO₂-dominated) |
| TOI-732 c | 3,358 | [@87] | 7 | P† / amb. / amb. / A | −2.34 / −3.0 / −4.0 / −5.0 |
| WASP-80 b (AIRS only) | 4,143 | [@88] | 55 | amb. / P / amb. / amb. | −4.2 / −1.8 / −4.0 / −4.0 |
| HD 209458 b (AIRS only) | 6,091 | [@89; @90] | 46 | A / amb. / amb. / A | −7.0 / −1.62 / −5.31 / −7.0 |
| WASP-96 b | 5,637 | [@91] | 16 | A / P / A / A | −7.0 / −2.61 / −4.65 / −7.0 |
| WASP-17 b | 6,697 | [@92; @93] | 41 | A / P / A / amb. | −7.0 / −2.96 / −5.80 / −7.0 |
| *Third batch* | | | | | |
| WASP-94A b | 6,170 | [@94; @95] | 21 | A / P / amb. / A | −7.0 / −1.60 / −4.25 / −7.0 |
| HIP 67522 b (AIRS only) | 5,675 | [@96; @97] | 63 | amb. / amb. / A / amb. | no twin (atmosphere not bound at 13.8 Earth masses) |
| HAT-P-12 b | 4,828 | [@98] | 1 | A / P / amb. / A | −7.0 / −1.82 / −3.65 / −7.0 |

The muting census is a population-level comparison of how flat each real spectrum is against a cloud-free model of the same planet. For it, each real planet's clear H₂/He twin (a model spectrum with no clouds or haze) was rendered at the published abundances and bulk parameters (Table S2). The muting is

M = s_twin / (s_real² − ε²)^½ (eqS2)

where s_twin and s_real are the dispersions of the twin and the real spectrum over the measured bins, and ε is the root mean square of the real per-bin errors. The denominator is thus the real dispersion with the noise removed. M is 1 for a spectrum with features as strong as its clear twin's, and larger for a more muted one. Its uncertainty comes from 2,000 resamples of the real depths. The most muted atmosphere the population can draw at those bulk parameters marks the edge of the simulator's prior. That atmosphere has the coldest allowed temperature with the highest allowed deck. Muting was also computed for every POP-I planet against its clear twin.

Three controls use the same twins (`panel_mechanism.py`, `panel_control.py`). In the mask control, the re-implemented classifier reads the twin through the reduction's own mask, scattered 200 times with the real per-bin errors. A label passes if it is called right in at least half of the draws. For a label that passes, the mask alone cannot be blamed for a miss.

The transplants replace one block of the real spectrum with the same block of the twin, shifted to the real mean over the measured AIRS bins. The block is the three optical points, Ariel's NIRSpec channel, both, only the filled or only the measured bins below 1.95 µm, or the AIRS bins.

In the scaled-twin test, the twin is scaled about its mean to the noise-corrected dispersion of the real spectrum over the measured bins. The scaled twin is then read with the real errors, with and without added Tier-1 noise.

These twins share the training physics. A label found in the twin but missed in the real spectrum therefore cannot separate aerosols from forward-model error, unmodelled absorbers or limb asymmetry (differences between the planet's morning and evening limbs).

Each converted spectrum was also retrieved with the sampler of Supplementary Section S3.1 (`panel_retrieval.py`). It was retrieved twice: clear, and with the haze density free. As for the simulated spectra, the filled bins were unweighted and the Tier-1 σ entered the likelihood. The radius stays at the catalogue value. The depth offset is free over ±2 %, because the real spectra sit up to 1.1 % from the depth at that radius.

### S4.2 What the re-implemented classifier finds on real JWST spectra and where it fails (old Section 3.4)

This section reports how the re-implemented classifier behaves on real JWST spectra ([[Main: real spectra and the reference retrieval]]). The spectra were converted to the classifier's input as described in Supplementary Section S4.1. WASP-39 b is read first and then the panel. The results are descriptive. WASP-39 b's two scored labels were fixed after the predictions were known, and its H₂O label rests on a judgement between published constraints. CO₂ was not scored on WASP-39 b, and SO₂ is outside the classifier's four labels.

**WASP-39 b.** At JWST precision with all 104 inputs, the classifier agreed with the published composition [@24; @25; @29; @30; @78] on every label the literature fixes. Three of the four learners called H₂O present, and all four called CH₄, CO₂ and NH₃ absent at 10⁻⁴. The published CO₂ abundance of about 10⁻⁴·⁵ exceeds a threshold of 10⁻⁵, and at that threshold two to three learners called CO₂ present. NH₃ was called absent in all 24 configurations of the sensitivity matrix and with each of three MIRI reductions. The consortium's own band metric agreed with the majority. The MLP called H₂O absent (score 0.00) in 23 of the 24 configurations. It also called H₂O absent on the benchmark's own best-fit model binned directly onto the 104 bins, so the conversion did not cause the miss. Neither the composition nor a grey deck caused it either. All four learners called H₂O present on the clear H₂/He twin at the published abundances (MLP score 1.00), and on twins with grey decks at pressures down to 10 Pa. Under Ariel Tier-1 noise at WASP-39 b's one transit, H₂O was reported in 58 % of draws with all inputs, 86 % without the three optical points and 100 % on the clear twin. Under the training prior at the Tier-1 σ, the reference retrieval placed CH₄ confidently in the absent class. It gave H₂O a p_true of 0.0006, a confident misclassification under its model and prior, although three of the four learners called H₂O present. The origin of that misclassification is examined in [[Main: relaxing the reference retrieval's assumptions on WASP-39 b]].

**The panel.** After the two withdrawals of Supplementary Section S4.1, the literature fixes 64 labels over the 26 reductions: 38 absent and 26 present. Calling every label absent would therefore score 38. At JWST precision the re-implemented classifier was right on 36 of the absent labels but on 3 of the present ones: the H₂O of WASP-39 b, WASP-17 b and WASP-94A b. Its score was 43.5, with a split counted as half. The AIRS-only variant reproduced 15 present labels. On the fifteen reductions with measured data both below 1.1 µm and above 1.95 µm, the all-input, no-optical and AIRS-only scores were 26.5, 29.5 and 32.0 of 38. Over all 64 labels, the three scores were 23.5, 25.5 and 29.0 of 38 on the first batch, 14.5, 16.0 and 16.0 of 19 on the second, and 5.5, 6.0 and 5.0 of 7 on the third. The first batch holds six of the eight methane reductions and most of the gain from dropping the optical points. At Tier-1 noise the re-implemented classifier found 3.1 of the 26 present labels on average over the draws. Its score was 1.6 labels above calling every label absent.

**What the coverage mask does.** Bins with no data are filled flat, and that alone made the re-implemented classifier miss present labels. The mask control tests this by reading each clear twin through the reduction's own mask at the real errors. Of the 24 present labels with a clear twin, the re-implemented classifier missed 11 on the twin itself, and the AIRS-only variant missed 3. These eleven labels fail the mask control. They are the ten rows of Table SE5 whose twin is missed, plus the H₂O of WASP-94A b. No absent label fails. A miss on these labels could not be attributed to the real atmosphere. With full coverage, all four learners found the same twins of the planets with AIRS-range data only. The eleven labels stay in the count, because a pipeline would not know the cause. Every design is also scored on the 47 labels that pass, 34 absent and 13 present (Table SE7).

Four single labels need separate comment. GJ 9827 d's H₂O was missed even though its twin, read through the same NIRISS mask, was found in every draw. The miss arose because the real spectrum showed no dispersion above its errors in 63 % of resamples. Every learner called HIP 67522 b's CO₂ present, with every input and under every training set. That false label stands. No NH₃ false positive reached a majority on any panel planet with all inputs, although TOI-270 d's NH₃ in the Felix reduction was split. The AIRS-only variant called WASP-52 b's NH₃ present. That cell is not scored, because its retrieval reports no evidence but sets no limit.

**The methane planets.** With all inputs, the classifier called CH₄ absent or split on all eight reductions (Table S8). Under Tier-1 noise, a majority of learners reported methane in at most 1 % of draws (reporting frequencies 4-23 %). The published methane detections on TOI-270 d and K2-18 b are at 4.2-10.8σ in each paper's preferred analysis, and at 3.8σ at the lowest across the cases of one study [@31; @32; @34; @35; @79]. TOI-1231 b's detection has ln B = 54.5-69.6 [@36]. The detection on GJ 1214 b is at 2.0-2.4σ per molecule, and that on TOI-732 c at 3.0-4.6σ depending on the retrieval set-up [@86; @87]. Counted per planet by majority over reductions, the classifier missed four of the five planets and split on TOI-1231 b. The AIRS-only variant found CH₄ on seven of the eight reductions and four of the five planets, with no false methane on the 14 absent CH₄ labels. It missed GJ 1214 b, the weakest detection of the set. Its retrieved atmosphere is CO₂-dominated, a case the H₂/He grid does not contain.

On six of the seven reductions with a twin, the clear twins show that the methane misses were not caused by the noise or by the classifier's skill inside its simulator. Read through the same mask at the real per-bin errors, these twins were found by a majority of learners in 63-100 % of draws. On the seventh, the Holmberg reduction of TOI-270 d with 63 filled bins, the twin was never found, so the coverage causes its miss. Replacing every real bin below 1.95 µm with the twin's brought methane to a majority on all seven reductions. It also brought 9 of 34 absent labels to a majority, however, and a methane-free twin's bins restored methane on three of the seven. These bins therefore move the re-implemented classifier's verdicts in general and do not locate a methane signal. In the operational sense of Supplementary Section S3.2, these errors are repairable.

**Table S8.** The five methane-bearing sub-Neptunes in eight reductions, at JWST precision. The last two rows are the second batch, whose labels rest on weaker detections: 2.0-2.4σ per molecule on GJ 1214 b and 3.0-4.6σ on TOI-732 c, depending on set-up [@86; @87]. Columns: the three input variants' verdicts (majority of the four learners at 10⁻⁴); the k-NN distance (the rule declines above 11.25); the muting of (eqS2) with its 68 % interval; the deck needed, which is the grey-cloud pressure at which the twin matches the real muting (the prior stops at 5 × 10² Pa); the share of draws in which a majority of learners finds methane on the clear twin through the same mask; and the number of the four learners calling methane present on the real spectrum, with the twin's bins below 1.95 µm, and with the twin's AIRS bins. GJ 1214 b's atmosphere is CO₂-dominated in its retrieval, so it has no H₂/He twin and no muting.

| Reduction | Re-implemented classifier | No-optical variant | AIRS-only variant | k-NN distance | Muting | Deck needed (Pa) | Twin through the mask found (%) | Learners: real / below 1.95 µm / AIRS bins |
| :-- | :-- | :-- | :-- | --: | --: | --: | --: | :-- |
| TOI-270 d [@33] | split | absent | present | 12.17 | 0.6 (0.6-0.7) | in prior | 63 | 2 / 4 / 1 |
| TOI-270 d [@32] | absent | absent | present | 11.01 | 1.0 (0.9-1.3) | in prior | 0 | 0 / 4 / 1 |
| K2-18 b [@31] | absent | absent | present | 11.25 | 0.7 (0.7-0.8) | in prior | 98 | 0 / 4 / 3 |
| K2-18 b [@34] | absent | split | present | 11.54 | 1.7 (1.2-2.6) | 238 | 100 | 1 / 4 / 3 |
| K2-18 b [@35] | absent | absent | present | 11.69 | 2.0 (1.8-2.4) | 117 | 100 | 1 / 4 / 2 |
| TOI-1231 b [@36] | split | absent | present | 11.21 | 1.6 (1.3-2.0) | 47 | 100 | 2 / 4 / 1 |
| GJ 1214 b [@86] | absent | absent | absent | 11.32 | no twin | no twin | no twin | no twin |
| TOI-732 c [@87] | absent | absent | present | 11.18 | 1.0 (0.8-1.5) | in prior | 80 | 1 / 4 / 4 |

**Muting.** Most of the giant planets on the panel had smaller spectral features than any H₂/He atmosphere the population allows for them. Twelve giants and Neptune-mass planets on the panel have a full published abundance set and a clear twin at their catalogue mass. They are called "the twelve giants" below: HAT-P-26 b, WASP-107 b, WASP-39 b, GJ 3470 b, WASP-166 b, WASP-17 b, WASP-80 b, HD 209458 b, WASP-96 b, WASP-52 b, WASP-94A b and HAT-P-12 b. HD 189733 b and HAT-P-18 b, which do not meet that test, also appear in Figure S4. Ten of the twelve are muted by a factor of 2.3 to 5.3 against their clear twins (Figure S4; 68 % intervals 0.1-1.2 wide). In every resample, these ten lie 1.7 to 2.7 times beyond the most muted H₂/He atmosphere the population allows at their mass, radius, irradiation and published composition. The same holds over the AIRS bins alone, so the muting is in the molecular bands and not only in a haze slope. The result depends on the published composition. With a deck at 5 × 10² Pa, H₂O at 10⁻⁴ and the other gases at 10⁻⁷, the population reached the real dispersion on nine of the ten; with H₂O at 10⁻⁵, it reached it on all ten. Within the prior, amplitude is degenerate with abundance. "Absent" is therefore what the prior would answer for a muted spectrum. The two giants inside the prior are the two least muted. They are WASP-96 b (1.5, 1.4-1.6; the largest water feature of the set [@91]) and WASP-52 b (2.3, 2.2-2.4, against a prior maximum of 2.4).

WASP-39 b shows that the distance rules miss this muting. Its real dispersion over the measured bins is 325 ppm, against 1,190 ppm for the clear twin. That is a muting of 3.7, where the population reaches 2.0 at its bulk parameters (Table SD1). Yet WASP-39 b is inside the training distribution by every distance rule (k-NN distance 6.2 against the decline threshold 11.25). Those rules work on normalised spectra, and normalisation removes amplitude.

The simulator can reach the giants' muting, but only rarely. The population's own clouds mute its median planet by 1 %, its 99th percentile by a factor of 2.5 and its most muted planet by 6.3, at the prior's 5 × 10² Pa limit (Figure S4b). The giants' muting therefore occurs in about one planet in a hundred or fewer (0.1-1.2 %), and only near that limit, whereas ten of the twelve giants are muted that far. Reaching it in numbers requires what the giants' JWST retrievals report and the population lacks: metallicities of tens to hundreds of times solar, hazes or patchy clouds. The four H₂-dominated methane planets are muted by only 0.6-2.0, inside the population's range (Table S8).

The scaled-twin test separates scale from shape. At JWST precision, a twin scaled to the real dispersion was found about as often as the unscaled twin. The counts were 11 against 12 of the 23 present labels whose twin can be scaled, and 20 against 20 AIRS-only. GJ 9827 d's twin was not scaled, because its spectrum shows no dispersion above its errors. Normalisation removes pure scaling, so the real spectra differed from their twins in shape as well as size. At Tier-1 noise, scale did cost labels: 4 against 8, and 6 against 15 AIRS-only. Uniform muting therefore lowers what Tier-1 can find on a real planet, whatever the input. Aerosol training recovered five of the shape losses (Supplementary Section S5.3).

HIP 67522 b's false CO₂, on which no flag fires, is not explained by these tests (Supplementary Section S4.3).

**How far the causes are established.** The statements of this subsection differ in strength. Two are demonstrated mechanisms. In simulation the haze failure enters through the three optical points, as the transplant experiments show (Supplementary Section S2.3). On the real panel the coverage mask alone accounts for eleven missed present labels, which are missed on the clear twin read through the same mask. One statement is an association: ten of the twelve giants are muted beyond the most muted atmosphere the training prior allows at their published composition, and the re-implemented classifier misses most present labels on the panel. That muting causes those misses is a plausible explanation and not an established cause. Incomplete wavelength coverage, published abundances above the training range (fifteen of the 24 present labels with a twin; Supplementary Section S11.2) and misspecification of the forward model also contribute. The controls used here do not separate these causes: the twins share the training physics (Supplementary Section S4.1), and the scaled-twin test shows that the real spectra differ from their twins in shape as well as in size.

![Figure S4](figures/fig5_muting.png)

**Figure S4.** Muting of the real spectra against the simulator population. (a) For each real planet, the dispersion of its clear H₂/He twin over the measured bins divided by the noise-corrected dispersion of the real spectrum, and the same for the most muted atmosphere the population prior allows at the planet's bulk parameters. GJ 9827 d has no dispersion above its errors, and L 98-59 d, GJ 1214 b and HIP 67522 b have no clear twin. (b) Cumulative distribution of that muting over the 955 POP-I planets, each rendered with its own cloud deck against its clear twin, with the twelve giants marked.

**The real panel retrieved.** Retrieved with the training prior and forward model at the Tier-1 σ, the real spectra read as absent (Table S9). No present label was confidently recoverable, and the highest p_true of any present label was 0.37. The score of 38 of 64 is level with calling every label absent and below the re-implemented classifier's 39.6 at Tier-1 noise. With the haze density free, the score stayed at 38. That score is out of 63 labels, because HIP 67522 b's free-density retrieval reached the three-hour limit. By the posterior definition of Supplementary Section S3.2 under this prior, one of the classifier's 16 wrong labels is confidently recoverable (HIP 67522 b's CO₂), 6 are unresolved and 9 are confidently misclassified. The retrieval does not contradict the labels. Those come from richer models at JWST precision, with free radii, patchy clouds and abundances the training grid does not reach (Supplementary Section S11.2). A confident misclassification is a statement about the retrieval's model and prior, which are those of the training grid. The retrieval bears on why the classifier missed these labels, but does not establish the cause; whether the misclassifications come from the model, the prior or the data is examined in [[Main: relaxing the reference retrieval's assumptions]].

**Table S9.** The real panel retrieved under the training prior: labels confidently recoverable (p_true > 0.95), unresolved, and confidently misclassified (p_true < 0.05), the score counting p_true > 0.5 as right, and the score of calling every label absent on the same labels.

| Retrieval | Labels | Present: confidently recoverable / unresolved / confidently misclassified | Absent: confidently recoverable / unresolved / confidently misclassified | Score at p_true > 0.5 | Every label absent |
| :-- | --: | :-- | :-- | --: | --: |
| Tier-1 σ, clear model | 64 | 0 / 9 / 17 | 37 / 1 / 0 | 38 | 38 |
| Tier-1 σ, haze density free | 63 | 0 / 12 / 14 | 35 / 2 / 0 | 38 | 37 |

### S4.3 Panel construction, the label audit and the missed present labels (from old Appendix E)

**Panel construction in detail.** The two G395H detectors do not overlap and share one offset, fitted as a single mode: −198 ppm on TOI-270 d (Felix), −59 ppm on TOI-732 c and −17 ppm on WASP-39 b. The sensitivity matrix of Supplementary Section S4.1 has 24 configurations of reduction, NIRISS pipeline, limb darkening, offsets, fill, MIRI, PRISM alone and the Na, K, SO₂ and CO bins masked singly and together. K2-18 b's H₂O was frozen as absent in all three reductions, but the Madhusudhan and Schmidt limits (log₁₀ −3.06 and −2.44) lie above the threshold; this was found after the verdicts were known, and those two labels were withdrawn. Every design had called both absent, so each design's score, and that of calling every label absent, loses two right labels. The Hu reduction keeps its absent label (1σ limit log₁₀ −5.25), which every design calls absent except the haze-retrained design (split), whose score alone changes, by half a label. Of the 64 scored labels, 56 follow the rule as written, one departs from it (TOI-270 d's NH₃ in the Felix reduction, whose own retrieval straddles the threshold), and seven are judgement calls between papers on the same data, among them WASP-17 b's and WASP-39 b's H₂O. Of the 40 unscored cells, two are the withdrawn K2-18 b labels, two meet the rule for an absent label (HD 209458 b's CO₂ and WASP-52 b's NH₃), and one is a judgement call.

**Table SE5.** The 23 present labels the re-implemented classifier does not find at JWST precision. The twin column is the mask control (Supplementary Section S4.1) read by a majority of the re-implemented classifier's learners. The last column describes what the controls show and does not assign a physical cause.

| Label | Verdict, all inputs | Twin through the mask found (%) | AIRS-only verdict | Routing method's verdict | Reading |
| :-- | :-- | --: | :-- | :-- | :-- |
| GJ 3470 b H₂O | absent | 0 | absent | absent | Twin missed too |
| HAT-P-26 b H₂O | absent | 0 | absent | absent | Twin missed too |
| TOI-1231 b CO₂ | absent | 9 | absent | absent | Twin missed too |
| TOI-270 d (Felix) CO₂ | absent | 6 | absent | absent | Twin missed too |
| TOI-270 d (Holmberg) CH₄ | absent | 0 | present | present | Twin missed too |
| TOI-270 d (Holmberg) CO₂ | absent | 1 | absent | absent | Twin missed too |
| WASP-107 b H₂O | absent | 0 | absent | absent | Twin missed too |
| WASP-166 b H₂O | absent | 0 | absent | present | Twin missed too |
| WASP-166 b CO₂ | absent | 0 | present | present | Twin missed too |
| WASP-80 b H₂O | split | 0 | present | present | Twin missed too |
| GJ 3470 b CO₂ | split | 92 | present | present | Twin found, AIRS-only finds it |
| HAT-P-26 b CO₂ | split | 100 | present | split | Twin found, AIRS-only finds it |
| K2-18 b (Madhusudhan) CH₄ | absent | 98 | present | present | Twin found, AIRS-only finds it |
| K2-18 b (Schmidt) CH₄ | absent | 100 | present | present | Twin found, AIRS-only finds it |
| K2-18 b (Hu) CH₄ | absent | 100 | present | split | Twin found, AIRS-only finds it |
| TOI-732 c CH₄ | absent | 80 | present | present | Twin found, AIRS-only finds it |
| TOI-1231 b CH₄ | split | 100 | present | present | Twin found, AIRS-only finds it |
| TOI-270 d (Felix) CH₄ | split | 63 | present | present | Twin found, AIRS-only finds it |
| WASP-96 b H₂O | split | 100 | present | present | Twin found, AIRS-only finds it |
| GJ 9827 d H₂O | absent | 100 | absent | absent | Twin found, AIRS-only does not |
| HAT-P-12 b H₂O | split | 100 | absent | present | Twin found, AIRS-only does not |
| GJ 1214 b CH₄ | absent |  | absent | absent | No twin |
| GJ 1214 b CO₂ | split |  | absent | absent | No twin |

**HIP 67522 b.** At the mass of 13.8 Earth masses inferred from its transmission spectrum [@96], the atmosphere of this 17 Myr Jupiter-radius planet is not bound in the forward model, so it has no clear twin and the census does not read it. Its amplitude ratio lies inside both cuts (Table SD1), so no flag fires. All four learners call CO₂ present although the published abundance is 10⁻⁵·⁶, and these tests do not explain why.

## S5. The routing method and its independent test

### S5.1 The routing method: flags, remedies and how they were scored (old Section 2.7)

This subsection defines the routing method and the scoring used to compare it with the other designs. The routing method was the first attempt at a diagnostic that recognises when the re-implemented classifier is unreliable ([[Main: the diagnostic objective and how far it was met]]). It sends a spectrum that a flag marks as unreliable to another input or design. A flag is a test, computed from the spectrum, that marks it as unreliable. The method needs only the spectrum and the Mission Candidate Sample's bulk parameters (the "catalogue" below). It needs no retrieval or published composition. It does assume an H₂/He scale height and a correct catalogue mass.

**The flags.** The routing method uses two flags, each sending a spectrum to a remedy (details in Supplementary Section S6). The shape flag reads the spectrum's shape. It acts on a cell, which is one molecule for one learner. It fires when either of two scores exceeds its clean threshold, the 90th percentile of that score on the clean test spectra. The first score is the input disagreement of (eqS3): the largest difference between the present-probabilities of the three input variants. The second is the optical-excess score of (eqS4): the standardised difference between the normalised depth of the three optical points and that of Ariel's NIRSpec channel. A flagged cell takes the AIRS-only variant (Supplementary Section S2.2).

The amplitude flag reads the spectrum's size. Its statistic is the ratio R of (eqS5). R divides the five-scale-height modulation expected from the catalogue's bulk parameters by the noise-corrected dispersion of the measured bins, so R is larger for a more muted spectrum. Above the upper threshold, a planet is more muted per scale height than any clear POP-I planet. Such a planet goes to the haze-retrained design, which was refitted on POP-III with a third of the planets hazed. Below the lower cut, a planet is more featured than 99 % of POP-I, and its verdict is withheld. The haze+deck-retrained and union-retrained designs extend that training set with high decks, and with spots and extra noise.

Four candidate diagnostics, among them band-metric consistency and predicted posterior assurance, were chosen before the runs. Each was scored in three ways: by selective credit; by the area under the receiver operating characteristic curve (AUROC; 0.5 is chance) for separating errors on confidently recoverable labels from errors on unresolved labels; and as a router.

The optical-excess score was designed from the haze mechanism of Supplementary Section S2.3. Its only tests on data it was not built from are therefore the real panel and the confined hazes. The amplitude flag's statistic was chosen after its panel values had been seen. Its rule was committed after all three batches were known. The panel is therefore not an independent test of the amplitude flag.

**The rule.** The amplitude flag is applied first. A planet above the upper threshold goes to the haze-retrained design, and a planet below the lower cut has its verdict withheld. On every other planet, a cell that the shape flag marks takes the AIRS-only variant, and every other cell takes the re-implemented classifier. The verdict is the majority of the four learners. Muting-census routing is the same rule with the muting census of Supplementary Section S4.1 in the amplitude flag's place.

**How the designs were scored.** Designs are scored on three tiers: in simulation, on the real panel and in the selection. A learner's vote counts as present at a probability of 0.5 or above; this convention decides one exact tie on the panel.

In simulation, the score is the mean accuracy over the four learners and four molecules on POP-I, clean and under each departure, with a withheld label counting one half. All designs were evaluated once, on the same test cases and noise draw (`pipeline_sim.py`).

On the real panel, the score covers all 64 labels the literature fixes. A right verdict earns one point, a wrong one none, and a split or withheld one a half, so that no design gains by leaving labels unscored. Each difference between designs has a 95 % bootstrap interval over the 23 planets. The bootstrap resamples planets with replacement, keeping one planet's reductions together (`pipeline_table.py`). The intervals are descriptive, since about twenty router variants were compared on this panel before the rule was fixed. The panel is scored at JWST precision and at Tier-1 noise. At Tier-1 noise, each of 500 draws is scored with every flag recomputed from the noisy spectrum. In each draw, both the JWST and the Tier-1 noise are removed from the dispersion in (eqS5) (`panel_tier1.py`).

In the selection, every design enters the simulation of Supplementary Section S7.1, at 20, 40, 60 and 80 % Tier-2 slots.

The five existing rules of Supplementary Section S2.2 are also scored on all three tiers, as routers to the AIRS-only variant. So is the amplitude flag with the AIRS-only variant on every other planet. A muted case carries the departure measured on real planets into simulation. In it, every feature is scaled about the spectrum's mean by a third, roughly the median muting of the muted giants, and the noise is left unscaled.

**The independent test.** The independent test applied the committed rule, unchanged, to a fourth batch of new planets. The rule, its code and six expectations (Table SC1, rows H1-H6) were committed to the repository before any new planet's label or spectrum entered the code. A systematic search on 30 October 2026 then listed the planets of the Mission Candidate Sample outside the panel that had a public JWST transmission spectrum and a published free-chemistry retrieval fixing at least one label. The file `jwst_fourth_batch_survey.md` gives the sources searched and every planet rejected and why.

The label rule was stricter than for the panel: any printed free-chemistry variant crossing 10⁻⁴ leaves the label unscored. A second read of all 52 cells against the sources, also blind to every verdict, agreed on 51. Its two changes were applied before any verdict. HAT-P-30 b's NH₃ became scored. V1298 Tau b left the batch, because a second retrieval's CH₄ disagrees with the first by two decades (two orders of magnitude) near the threshold. That left 12 planets and 24 labels, 8 present and 16 absent (Table S3).

Where a paper states the range its retrieval used, the spectrum was trimmed to that range. Nothing was retrained or re-thresholded. The amplitude thresholds were read through each reduction's own mask. The batch was scored once (`fourth_batch.py`).

**Table S3.** The fourth batch, the independent test. Filled bins are of 104. Labels are at 10⁻⁴ (P present, A absent, amb. not scored). The amplitude ratio of (eqS5) is given against its upper threshold, both through the reduction's own mask.

| Planet | Host T_eff (K) | Source | Filled bins | Labels CH₄ / H₂O / CO₂ / NH₃ | Amplitude ratio / upper threshold |
| :-- | --: | :-- | --: | :-- | --: |
| TrES-4 b | 6,279 | [@99] | 64 | A / P / A / amb. | 5.77 / 8.30 |
| HATS-6 b | 3,724 | [@100] | 12 | A / A / A / A | 6.18 / 5.53 |
| TOI-5205 b | 3,430 | [@101] | 13 | amb. / A / A / A | 2.18 / 5.50 |
| TOI-6894 b | 3,007 | [@102] | 16 | P / P / amb. / P | 4.16 / 5.75 |
| TOI-199 b | 5,255 | [@103] | 64 | P / amb. / amb. / amb. | 10.33 / 8.24 |
| LP 791-18 c | 2,960 | [@104] | 20 | P / amb. / amb. / amb. | 8.44 / 5.60 |
| NGTS-2 b | 6,562 | [@105] | 64 | A / amb. / amb. / A | 7.30 / 8.30 |
| HAT-P-30 b | 6,223 | [@106] | 63 | A / amb. / amb. / A | 6.37 / 8.27 |
| HAT-P-1 b | 5,986 | [@107] | 69 | A / P / amb. / amb. | 7.56 / 8.33 |
| TOI-1130 b | 4,468 | [@108] | 17 | amb. / P / amb. / amb. | 4.71 / 5.42 |
| Kepler-51 d | 5,670 | [@109] | 18 | A / amb. / amb. / amb. | 12.82 / 5.69 |
| WASP-121 b | 6,509 | [@110] | 62 | amb. / amb. / A / amb. | 6.10 / 8.44 |

### S5.2 The routing method on its panel and on new planets (old Section 3.5)

The routing method gained labels on the panel it was built on and nothing on 12 new planets. It addresses only those misses of Supplementary Section S4.2 that another input or training population can find, which are repairable in the operational sense of Supplementary Section S3.2. It neither recognises nor withholds unresolved labels; these stay unresolved (Supplementary Section S7.2). Its rule is in Supplementary Section S5.1. The routing method failed its independent test, and the diagnostic objective of the study was only partly achieved: declining on the matched ensemble's confidence adds little (Supplementary Section S8.2), and the optical-excess flag does not beat the Mahalanobis rule in the retrieval-budget experiment (Supplementary Section S7.2).

**On the panel and in simulation.** On the panel it was built on, the routing method scored 52.0 of 64 at JWST precision, with none withheld. That is 8.5 labels above the re-implemented classifier; calling every label absent scores 38 (Table SE7). About two fifths of that gain lay on labels the coverage mask hides, and at Tier-1 noise the gain was 2.3. Most of the panel gain lay in the first batch, on which the flags were built. The method led the two simpler fixes by only 2.0 (−1.0 to 5.6) and 1.5 (−2.9 to 5.3) labels. These fixes are the AIRS-only variant and the haze+deck-retrained design used everywhere. The five existing rules used as routers scored 45.0-47.0.

In simulation the routing method cost 4.8 points of clean accuracy and gained 8.7 under the column-filling haze. In the selection, it lost fewer CH₄ targets than the re-implemented classifier only under haze and spots. Retraining on hazes and decks, which is not part of the routing method, removed mostly errors on labels resolved on the clean spectrum. Under the column-filling haze, it removed 315 of the re-implemented classifier's 675 errors on labels resolved on the clean spectrum and 71 of its 719 errors on labels unresolved there. These counts use the clean-spectrum posterior and ignore information the haze removes. The remedies, the two flags, every design's scores and the selection results are in Supplementary Section S5.3.

**The independent test.** The gain on the panel did not carry over to new planets. Frozen and scored once on the 12 new planets, the routing method scored 16.0 of 24 at JWST precision (Table S10). That is the same as calling every label absent, and the same as the re-implemented classifier, which called all 24 labels absent. At Tier-1 noise the routing method scored 15.9 against 16.2. The interval on the difference, −3.5 to 4.3, is wide enough to include both no gain and the panel's rate, which is about three labels on this batch. The test therefore gives no support for a gain, but does not rule one out. Five of the 8 present labels fail the mask control. On the 19 labels that pass, the method scored 15.5 against 16.0.

The method found 2.5 of the 8 present labels and lost 2.5 of the 16 absent ones. It called CH₄ present on HATS-6 b, where the published abundance of 10⁻⁵·⁴ is a detection below the threshold. It called H₂O present on TOI-5205 b, whose spectrum the source paper finds heavily contaminated by its star. It also split WASP-121 b's CO₂. Under the label rule, which was fixed before the run, these verdicts are errors. The methane pattern of the panel did repeat. All three methane labels were called absent with all inputs. The AIRS-only variant found two and split the third, and the method found TOI-6894 b's and split the other two.

Of the six expectations, three were not met, among them the positive gain (Table SC1, rows H1-H6). One was met in part, and two were met, one of them only trivially. The evidence shows that the method's gain on the panel did not repeat on new planets, whereas the AIRS-only variant's methane recovery did.

**Table S10.** Every design on the 12 new planets, scored once with every rule frozen (24 labels; right 1, split or withheld one half, wrong 0).

| Design | Score of 24, JWST precision | Present labels of 8 | Absent labels of 16 | Score of 24, Tier-1 noise |
| :-- | --: | --: | --: | --: |
| Calling every label absent | 16.0 | 0.0 | 16.0 | 16.0 |
| Re-implemented classifier, all inputs | 16.0 | 0.0 | 16.0 | 16.2 |
| No-optical input everywhere | 14.5 | 1.5 | 13.0 | 15.9 |
| AIRS-only input everywhere | 15.5 | 3.0 | 12.5 | 15.7 |
| Margin rule → AIRS-only input | 17.0 | 1.0 | 16.0 | 16.4 |
| Learner-spread rule → AIRS-only input | 13.5 | 1.0 | 12.5 | 16.3 |
| k-NN distance rule → AIRS-only input | 16.5 | 1.5 | 15.0 | 15.0 |
| Mahalanobis rule → AIRS-only input | 17.5 | 2.5 | 15.0 | 15.8 |
| PCA rule → AIRS-only input | 16.0 | 2.5 | 13.5 | 16.1 |
| Shape flag → AIRS-only input | 16.0 | 3.0 | 13.0 | 15.9 |
| Haze-retrained design everywhere | 15.5 | 2.0 | 13.5 | 16.2 |
| Haze+deck-retrained design everywhere | 16.5 | 2.5 | 14.0 | 16.4 |
| The routing method | 16.0 | 2.5 | 13.5 | 15.9 |
| Amplitude flag, AIRS-only input elsewhere | 15.5 | 2.5 | 13.0 | 15.8 |

### S5.3 The routing method in detail (from old Appendix E)

This subsection gives the detail summarised in Supplementary Section S5.2: the remedies, the two flags, every design's scores on the panel and in simulation, and the selection. The present labels the re-implemented classifier missed on the panel are in Supplementary Section S4.3. The checks on the matched ensemble's grid scores are in Supplementary Section S8.3.

**The remedies.** The muting census placed eleven reductions beyond the prior, ten of them in more than 95 % of resamples. Sent only to these eleven, the haze+deck-retrained design changed five scored labels from split or absent to present: the CO₂ of HAT-P-26 b and GJ 3470 b, the H₂O and CO₂ of WASP-166 b and the H₂O of WASP-80 b. On those planets' 30 scored labels the score rose from 23.0 (21 right, 5 wrong, 4 split) to 26.5 (2, 3, 26), and no other scored label changed; the haze-retrained design also called HAT-P-12 b's water present (27.0; 27, 3, 0). On the methane reductions (Table SE6), retraining moved two verdicts to present and one to split under each training set on the three that would need a high deck at the twin's temperature (Table S8). Used on every planet, the haze-retrained and haze+deck-retrained designs raised the panel score from 43.5 of 64 to 48.0 and 50.5. The AIRS-only variant found methane on seven of the eight reductions with no new training population, so it remains the cheaper remedy for those planets.

In simulation, the haze-retrained design recovered two thirds of the CH₄ loss under the column-filling haze (66 → 79 % against 85 % clean), three quarters of the CO₂ loss, half of the NH₃ loss and two fifths of the H₂O loss, left accuracy under threefold noise unchanged and cost 1-2 points on clean spectra. Under the confined hazes, which it did not see, it recovered 54, 48 and 38 % of the re-implemented classifier's loss, and the haze+deck-retrained design 61, 59 and 46 %. Covering further departures added nothing: the union-retrained design was within 0.3 points of the haze+deck-retrained one on every simulated case and scored the same 50.5 on the panel. Classed by the clean-spectrum posterior, which ignores information a departure removes, retraining's gain was mostly the removal of errors on labels resolved on the clean spectrum: under the column-filling haze the haze+deck-retrained design removed 315 of the re-implemented classifier's 675 such errors (mean over the four learners, summed over molecules) and 71 of its 719 errors on labels unresolved on the clean spectrum. On clean spectra it added 31 errors on confidently recoverable labels, under twofold noise it moved nothing, and the count on labels unresolved on the clean spectrum stayed at 560-730 in every case for both designs.

**Table SE6.** The remedies on the eight methane reductions, at JWST precision: the all-input verdicts of the haze-retrained and haze+deck-retrained designs, the AIRS-only verdict under the retrained sets, which changes only for the Felix reduction of TOI-270 d, the verdict when each learner's cell is routed to the AIRS-only variant by the shape flag at its clean thresholds, the routing method's verdict, and the share of Tier-1 draws in which the routing method's majority finds methane.

| Reduction | Haze-retrained | Haze+deck-retrained | AIRS-only variant, retrained | Shape flag → AIRS-only variant | The routing method | Routing method, Tier-1 (%) |
| :-- | :-- | :-- | :-- | :-- | :-- | --: |
| TOI-270 d [@33] | absent | absent | split | present | present | 9 |
| TOI-270 d [@32] | absent | absent | present | present | present | 3 |
| K2-18 b [@31] | absent | split | present | present | present | 27 |
| K2-18 b [@34] | split | present | present | present | present | 11 |
| K2-18 b [@35] | present | split | present | split | split | 6 |
| TOI-1231 b [@36] | present | present | present | present | present | 14 |
| GJ 1214 b [@86] | absent | absent | absent | absent | absent | 1 |
| TOI-732 c [@87] | absent | split | present | present | present | 49 |

**The shape flag in simulation.** The shape flag's two scores fired on different departures (Table SD2). Split by level of the nested inputs, the input disagreement located the departure but did not improve accuracy (`nested_router.py`).

**The shape flag on the panel.** The two scores flagged different misses. The optical-excess score, which does not depend on the molecule, flagged HAT-P-18 b (the spotted host) and two of the three K2-18 b reductions; routed by it alone, the classifier recovered methane on those two and scored 45.5 of 64. The input disagreement fired on the CH₄ cell of six of the eight reductions; routed by it alone, the classifier recovered methane on five and scored 49.0. Using both, the shape flag recovered methane on six of the eight reductions and scored 50.0: five labels went from wrong to right, three of them outside the methane set, none from right to wrong, and two got worse (HD 189733 b's CO₂ and HAT-P-12 b's H₂O).

**The amplitude flag.** Read through each reduction's own coverage (Table SD1), the ratio exceeded its threshold on twelve of the 26 reductions: eight of the ten giants the muting census places beyond the prior; HAT-P-18 b, the census's marginal case (beyond the prior in 82 % of resamples); TOI-1231 b, just above its threshold; and L 98-59 d and GJ 1214 b, which have no clear twin and whose flat spectra reflect mean molecular weights far above the H₂/He the flag assumes. The flag therefore tracked the census without being the same measurement. The panel score depended little on its form, so the panel is a weak test of it: with the clear 99th percentile as the threshold (14 reductions flagged) it was 52.0, with the own-deck 99th percentile or the AIRS range alone (6 flagged, four of them giants) 51.0, and with the first full-bin form (17 flagged) 51.5. At Tier-1 noise the flag was itself noise-limited: it fired in more than half of the draws on only six of the twelve. In simulation it moved accuracy by 0.1 points, because every simulated departure stayed inside the amplitude range the training decks span; 7.9 % of clean planets showed no dispersion above their noise and took no flag. Its lower cut raised a false alarm under threefold noise beyond the nominal, where the excess dispersion read as amplitude and a quarter of the planets were withheld.

**The routing method on the panel.** At JWST precision the routing method scored 52.0 of 64, with none withheld, 8.5 labels above the re-implemented classifier (Table SE7). Six labels went from wrong to right, six from split to right and one from wrong to split; none went from right to wrong, and two got worse (HD 189733 b's CO₂ and GJ 1214 b's CO₂). HIP 67522 b's false CO₂ stayed wrong, because no flag fired on it. The muting census in the amplitude flag's place, with the same haze-retrained design, scored 53.0, so the flag gave up one label to a measurement that needs the published composition. The order of the two flags mattered on at least three planets: with the shape flag first, the water of WASP-166 b and HAT-P-12 b was called absent and that of WASP-80 b split; with the amplitude flag first, all three were called present. On HAT-P-12 b, the most muted planet of the panel, the input disagreement fired on the water and the AIRS-only variant, which does not read the 1.4 µm band, turned a split into an absent. Without any amplitude flag, the haze+deck-retrained design with the shape flag routing to its own AIRS-only variant scored 50.0 and was wrong on 13 labels.

**Table SE7.** Every design on the real panel (26 reductions, 23 planets, 64 labels; right 1, split or withheld one half, wrong 0). Gains are over the re-implemented classifier, with a 95 % bootstrap over planets, descriptive because the rule was chosen on this panel. The mask control is defined in Supplementary Section S4.1; Tier-1 scores are means over 500 noise draws; methane is the number of the eight methane reductions on which a majority of learners finds it (at Tier-1 the mean over draws). The census row needs a published composition.

| Design | Right / wrong / split or withheld | Score of 64, JWST precision | Gain over the re-implemented classifier (95 % interval) | Score of 47, labels passing the mask control | Score of 64, Tier-1 noise | Gain over the re-implemented classifier (95 % interval) | Methane found of 8, JWST / Tier-1 |
| :-- | :-- | --: | :-- | --: | --: | :-- | :-- |
| Calling every label absent | 38 / 26 / 0 | 38.0 | −5.5 | 34.0 | 38.0 | −1.6 | 0 / 0 |
| Re-implemented classifier, all inputs | 39 / 16 / 9 | 43.5 |  | 38.5 | 39.6 |  | 0 / 0.0 |
| No-optical input everywhere | 45 / 14 / 5 | 47.5 | +4.0 (−0.4 to 9.3) | 40.0 | 41.0 | +1.3 (0.3 to 2.6) | 0 / 0.1 |
| AIRS-only input everywhere | 50 / 14 / 0 | 50.0 | +6.5 (0.0 to 12.5) | 43.0 | 41.4 | +1.7 (−0.3 to 3.8) | 7 / 1.7 |
| Margin rule → AIRS-only input | 44 / 15 / 5 | 46.5 | +3.0 (0.0 to 6.2) | 40.0 | 39.7 | +0.1 (−0.4 to 0.5) | 1 / 0.2 |
| Learner-spread rule → AIRS-only input | 46 / 17 / 1 | 46.5 | +3.0 (0.4 to 6.2) | 40.0 | 40.3 | +0.7 (−0.1 to 1.5) | 2 / 0.8 |
| k-NN distance rule → AIRS-only input | 42 / 16 / 6 | 45.0 | +1.5 (−1.5 to 5.4) | 40.5 | 40.7 | +1.1 (−0.4 to 2.7) | 3 / 1.5 |
| Mahalanobis rule → AIRS-only input | 44 / 14 / 6 | 47.0 | +3.5 (0.0 to 7.7) | 42.0 | 40.8 | +1.2 (−0.3 to 3.0) | 5 / 1.6 |
| PCA rule → AIRS-only input | 44 / 15 / 5 | 46.5 | +3.0 (−0.6 to 7.4) | 41.5 | 40.5 | +0.8 (−0.0 to 1.9) | 5 / 1.1 |
| Shape flag → AIRS-only input | 47 / 11 / 6 | 50.0 | +6.5 (1.1 to 11.5) | 43.0 | 41.3 | +1.7 (0.3 to 3.2) | 6 / 1.3 |
| Haze-retrained design everywhere | 46 / 14 / 4 | 48.0 | +4.5 (−0.6 to 10.1) | 41.0 | 41.1 | +1.5 (0.1 to 2.8) | 2 / 0.3 |
| Haze+deck-retrained design everywhere | 48 / 11 / 5 | 50.5 | +7.0 (1.6 to 12.6) | 42.5 | 41.6 | +2.0 (0.3 to 3.5) | 2 / 0.6 |
| The routing method | 50 / 10 / 4 | 52.0 | +8.5 (2.5 to 14.1) | 44.0 | 41.9 | +2.3 (0.9 to 3.8) | 6 / 1.2 |
| Amplitude flag, AIRS-only input elsewhere | 52 / 12 / 0 | 52.0 | +8.5 (1.8 to 14.8) | 44.0 | 41.9 | +2.3 (0.4 to 4.2) | 7 / 1.6 |
| Muting census in place of the amplitude flag | 51 / 9 / 4 | 53.0 | +9.5 (3.9 to 14.8) | 44.5 | 42.3 | +2.6 (1.1 to 4.3) | 6 / 1.3 |

**What the gain consists of.** Of the 8.5 labels, 3.5 lay on labels failing the mask control and 5.5 on the 47 that pass (44.0 against 38.5; interval 1.1 to 9.7), and the labels with no twin lost 0.5. On the fifteen reductions with measured data both below 1.1 µm and above 1.95 µm, the gain was 7.5 of 38 (2.9 to 11.8). About two fifths of the gain therefore lay on labels the mask itself hides, which Ariel's full coverage would not; the rest survived the control. The gain did not depend on the doubtful labels: with the one remaining label that departs from the rule removed and the two missed ones added (65 labels), the routing method scored 52.5 against 45.0, a gain of 7.5 (0.6 to 13.9), and with every judgement call also removed (59 labels) 46.5 against 39.0, the same 7.5 (1.0 to 13.9). All of these scores are at JWST precision; at Tier-1 noise the gain was 2.3 (Table SE7), and a majority of learners found methane on 1.2 of the eight reductions on average over the draws, against none. The gain shrank by almost three quarters because every design missed most present labels at that noise: of the 26 present labels the designs found 3.1 to 6.6. Under the two corrected label sets the Tier-1 gains were 2.2 (0.7 to 3.7) and 1.8 (0.4 to 3.3).

**Against the existing rules.** Used as routers to the AIRS-only variant, the five existing rules scored 45.0-47.0 of 64 at JWST precision and 39.7-40.8 at Tier-1 noise, below the shape flag and the routing method (Table SE7). Their simulated accuracy was higher on clean spectra because they rarely fired there, and lower under most departures (Table SE8). Behind the amplitude flag, in the shape flag's place, the distance rules scored 49.0-50.0 and the confidence rules 48.0. The amplitude flag with the AIRS-only variant on every other planet matched the routing method on the panel, but on clean spectra it cost the AIRS-only variant's 7.4 points; the shape flag's part in the method is to keep the other inputs where nothing is flagged.

**The price, in simulation and in the selection.** The price was paid in simulation, on the population the classifier was built for (Table SE8). Counting a withheld label as half, the routing method cost 4.8 points of clean accuracy, nearly all from the shape flag, which fired on 17 % of clean cells, where the less accurate AIRS-only variant differed; the optical-excess score alone cost 1.5. The method gained 8.7, 5.8 and 2.8 points under the column-filling haze, the confined haze and spots and 0.2 under the high deck, and lost 2.1 under twofold noise. In the selection (Table SE9; one noise draw) it lost fewer CH₄ targets than the re-implemented classifier only under haze and spots, and more H₂O targets on clean spectra and no fewer under any haze. The haze-retrained design used everywhere lost fewer targets than the routing method in all but three of the fourteen CH₄ and H₂O entries of Table SE9, and the haze+deck-retrained design led it in accuracy in every column. The slot count changed the size of these differences more than their sign: under haze the order was the same at 40 and 80 % slots, the retrained designs first and the re-implemented classifier last (94 and 19 CH₄ targets lost, against 74 and 7 for the routing method), and on clean spectra the re-implemented classifier led at 40 % slots (56 against 65). At 20 % slots, 191 for 359 targets, every design lost about half (178-194, where 168 must be lost). What the simulation lacked was what the real spectra showed: the retrained designs found methane on two of the eight reductions, and the AIRS-only variant on seven.

**The optical-excess score alone, over ten noise draws.** Routed to the AIRS-only variant, the score raised CH₄ recall under the column-filling haze from 11.6 to 53.7 % and stayed within 0.5 points of the classifier on clean spectra. In the selection the classifier lost 16 ± 3 CH₄ targets on clean spectra and 36 ± 5 under haze, and the routed classifier 27 ± 5 under haze, about half of the targets haze adds. For H₂O no flag helped, because the water loss under haze was not routed through the optical points to the same degree.

**Detecting the weaker haze.** At 2 × 10⁶ m⁻³, with every planet hazed, the classifier's CH₄ recall at the 0.5 threshold fell from 75 to 27 %, where the haze costs 12 points of accuracy. With a fifth of the planets hazed, the optical-excess score's top 20 % held 60 % of the hazed and 10 % of the clean planets (PCA 56 and 11 %, the Mahalanobis rule 46 and 14 %, the k-NN distance rule 31 and 17 %), and the confidence rules held 6-9 % of the hazed planets, below the clean rate. So the haze the score detects fully moves CH₄ targets out of the selection, and the one it detects in part costs accuracy and H₂O targets but few CH₄ targets.

**Table SE8.** Simulated accuracy of every design (%, mean over the four learners and four molecules, POP-I at Tier-1 noise, the same test cases and noise draw for every design; the confined haze is the power law with log₁₀ a ≈ 3.1). The routing method's withheld labels count one half, as on the panel; over the planets it does not withhold, its accuracy is 76.7, 73.1, 73.1, 71.8, 74.2 and 70.0 % (coverage 99, 96, 99, 99, 96 and 99 %). An accuracy's standard deviation across fits is about 0.7 points per learner and molecule.

| Design | Clean | Haze 3 × 10⁷ | Confined haze | Deck 10² Pa | Spots 20 % | Noise × 2 | Muted × 3 |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Re-implemented classifier, all inputs | 81.2 | 63.5 | 67.1 | 71.4 | 70.4 | 71.9 | 67.7 |
| No-optical input everywhere | 77.4 | 71.8 | 74.9 | 72.3 | 74.2 | 69.6 | 66.4 |
| AIRS-only input everywhere | 73.8 | 73.3 | 73.6 | 72.1 | 74.0 | 68.3 | 65.4 |
| Margin rule → AIRS-only input | 79.9 | 63.8 | 68.5 | 71.9 | 70.9 | 71.1 | 67.5 |
| Learner-spread rule → AIRS-only input | 80.0 | 66.4 | 71.4 | 72.5 | 72.0 | 71.3 | 67.6 |
| k-NN distance rule → AIRS-only input | 80.9 | 70.3 | 66.9 | 71.1 | 72.4 | 71.1 | 66.4 |
| Mahalanobis rule → AIRS-only input | 80.7 | 70.8 | 67.3 | 71.2 | 72.6 | 71.3 | 66.5 |
| PCA rule → AIRS-only input | 80.6 | 70.9 | 67.8 | 71.3 | 73.6 | 71.4 | 67.2 |
| Shape flag → AIRS-only input | 76.6 | 73.3 | 72.7 | 71.8 | 73.9 | 70.2 | 66.7 |
| Haze-retrained design everywhere | 80.1 | 73.2 | 73.9 | 73.3 | 75.7 | 71.7 | 67.5 |
| Haze+deck-retrained design everywhere | 80.2 | 73.6 | 75.4 | 74.6 | 76.1 | 71.7 | 67.7 |
| The routing method | 76.4 | 72.2 | 72.9 | 71.6 | 73.2 | 69.8 | 66.9 |
| Amplitude flag, AIRS-only input elsewhere | 73.8 | 72.2 | 73.6 | 72.0 | 73.3 | 67.9 | 65.8 |

**Table SE9.** Targets lost at the 60 % selection with no retrieval, CH₄ (of 359) / H₂O (of 364), under each departure (one noise draw; ranking by the mean present-probability of KNN, MLP and RFC). The existing rules send declined planets to the back of the queue. A retrieval of every planet on noise-free clean spectra loses 0 / 2. Means and standard deviations over ten test-noise draws, 3-5 CH₄ targets for the first rows, are in the repository (`results/table11_spread.txt`).

| Design | Clean | Haze 3 × 10⁷ | Confined haze | Deck 10² Pa | Spots 20 % | Noise × 2 | Muted × 3 |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Re-implemented classifier, all inputs | 20 / 51 | 38 / 78 | 18 / 84 | 29 / 88 | 29 / 75 | 37 / 67 | 56 / 97 |
| No-optical input everywhere | 18 / 62 | 23 / 69 | 17 / 71 | 33 / 86 | 24 / 58 | 44 / 81 | 54 / 111 |
| AIRS-only input everywhere | 27 / 82 | 27 / 85 | 27 / 83 | 34 / 99 | 26 / 81 | 57 / 104 | 61 / 114 |
| Optical-excess score → AIRS-only input | 19 / 56 | 26 / 85 | 28 / 97 | 30 / 87 | 28 / 73 | 37 / 69 | 56 / 95 |
| Shape flag → AIRS-only input | 24 / 67 | 26 / 85 | 27 / 95 | 33 / 88 | 28 / 74 | 38 / 74 | 60 / 93 |
| Haze-retrained design everywhere | 17 / 56 | 21 / 78 | 19 / 78 | 26 / 78 | 23 / 67 | 45 / 74 | 56 / 101 |
| Haze+deck-retrained design everywhere | 21 / 53 | 24 / 79 | 20 / 76 | 28 / 84 | 24 / 67 | 41 / 82 | 58 / 99 |
| The routing method | 20 / 67 | 27 / 84 | 24 / 93 | 32 / 86 | 27 / 71 | 38 / 74 | 57 / 96 |
| Amplitude flag, AIRS-only input elsewhere | 22 / 80 | 28 / 84 | 24 / 82 | 30 / 96 | 26 / 77 | 57 / 104 | 61 / 107 |
| k-NN distance rule → AIRS-only input | 19 / 54 | 33 / 98 | 28 / 83 | 32 / 88 | 26 / 70 | 44 / 82 | 63 / 108 |
| Mahalanobis rule → AIRS-only input | 20 / 54 | 34 / 98 | 26 / 83 | 36 / 88 | 25 / 73 | 39 / 79 | 65 / 102 |
| k-NN distance rule, declined to the back | 21 / 71 | 42 / 95 | not run | 60 / 116 | 111 / 134 | 90 / 131 | not run |
| Mahalanobis rule, declined to the back | 26 / 69 | 53 / 94 | not run | 73 / 113 | 99 / 124 | 82 / 125 | not run |
| Margin rule, declined to the back | 65 / 93 | 105 / 79 | not run | 92 / 108 | 79 / 90 | 105 / 103 | not run |
| Learner-spread rule, declined to the back | 62 / 104 | 112 / 79 | not run | 122 / 106 | 79 / 90 | 106 / 105 | not run |
| Band metric alone | 102 / 130 | 103 / 138 | not run | 94 / 134 | 110 / 136 | 108 / 142 | not run |

**Against the simpler fixes.** The routing method scored higher on the panel than the two simpler fixes, the AIRS-only variant and the haze+deck-retrained design used everywhere, by 2.0 (−1.0 to 5.6) and 1.5 (−2.9 to 5.3) at JWST precision and by 0.6 (−0.5 to 1.7) and 0.3 (−0.7 to 1.5) at Tier-1 noise. At JWST precision the lead over the AIRS-only variant survived removing any one planet, but without TOI-270 d the method and the haze+deck-retrained design tied. The lead was small and partly reflected choices made after those planets were seen. The method and the AIRS-only variant differed on 6 labels, 4 in the method's favour and 2 against; the difference of 2.0 equalled the gains on the water of WASP-166 b and HAT-P-12 b, which came from the order of the flags, and the other four were half labels that cancelled. In simulation the method was 2.6 points above the AIRS-only variant on clean spectra and 1.5 under twofold noise, 0.5-1.1 below it under each haze, spots and the high deck, and below the haze+deck-retrained design in every column. Over dropping the optical points everywhere, it gains the use of those points wherever they are not flagged, and it names a failure for each planet, which the simpler fixes do not.

**A muted population.** Because the input is normalised, scaling every feature by 1/M with the noise unscaled is the same, for a fixed design, as noise at M times σ. A population muted by three cost the re-implemented classifier more targets than the column-filling haze, and no design in Table SE9 repaired it: all lost 54-65 CH₄ and 93-114 H₂O targets, and accuracy stayed at 65-68 % (Table SE8). At fixed precision much of the information had gone below the noise, although the matched ensemble of Supplementary Section S8.2 kept more of it. Since only the giants measured here are muted so far, this bounds the cost: the departure seen on real planets would cost more targets than the simulated haze, and retraining on the published recipe or routing would not recover them.

**Simulated robustness against real reliability.** Across the seven designs that use no existing rule, the ranking by simulated accuracy on clean spectra ran opposite to the ranking on the real panel at JWST precision (Spearman −0.50). The ranking under haze ran with it (+0.64), under twofold noise against it (−0.29), and the other simulated cases said little (at most 0.22); with seven designs these correlations are descriptive. On the 12 new planets the sign reversed (+0.34), and the matched ensemble led the clean benchmark, so these results do not show that the clean benchmark picks the wrong design.

**What the later batches show.** Most of the gain over the re-implemented classifier lay in the first batch, on which the flags were built (30.0 against 23.5 of 38); the second batch gave 16.0 against 14.5 of 19, and the third 6.0 against 5.5 of 7. Only the shape flag, the retrained designs and the census routing were fixed before a later batch (Table SC4). The routing method's gain of half a label on the third batch (HAT-P-12 b's water) came from choices made after those planets were seen.

## S6. The flags and decline rules in detail (old Appendix D)

**The remedies.** The first remedy is the design retrained on a population extended in aerosols, from one of three training sets built from POP-III: the haze set, in which a third of the training planets carry a column-filling Lee-Mie haze with density log-uniform over 10⁶-3 × 10⁸ m⁻³; the haze+deck set, which adds on a further sixth a grey deck at 5-500 Pa, up to two decades above the prior's 5 × 10² Pa limit; and the union set, which adds at fit time stellar spots at 10 or 20 % coverage on a sixth of the planets and doubled or tripled noise on another sixth, drawn independently. The haze-retrained, haze+deck-retrained and union-retrained designs were fitted exactly as the re-implemented classifier; the routing method uses the haze-retrained design. The second remedy is the AIRS-only variant (Supplementary Section S2.2), used only where a flag fires.

**The shape flag.** Four candidate diagnostics were chosen before the runs: (a) the input disagreement between the three variants of the design; (b) the optical-excess score; (c) band-metric consistency, the disagreement between a learner's probability and the flag from the consortium's band metric [@7], which compares the mean depth in a molecule's bands with that in a normalisation band in units of their dispersions; and (d) predicted posterior assurance, a regressor on bulk features trained on the Δχ² of Supplementary Section S3.1. For a molecule and a learner with present-probabilities p_all, p_no and p_AIRS from the three variants, the input disagreement is

D = max(|p_all − p_no|, |p_all − p_AIRS|) (eqS3)

and the optical-excess score, with z the normalised spectrum, is

E = |(mean z over the three optical points − mean z over Ariel's NIRSpec channel) − μ| / s (eqS4)

where μ and s are the mean and standard deviation of that difference on the clean training set. Each has a clean threshold, its 90th percentile on the clean test spectra. The shape flag fires on a cell (a molecule and a learner) when D or E exceeds its threshold; both are used because they fire on different real reductions (Supplementary Section S5.3). To locate the departure, D is also split by level of the nested inputs into D₁ = |p_all − p_no| and D₂ = |p_no − p_AIRS|, each at its own clean threshold (`nested_router.py`). Each candidate was scored by selective credit as in Supplementary Section S2.2, by its area under the receiver operating characteristic curve (AUROC; 0.5 is chance) for separating errors on confidently recoverable labels from errors on unresolved labels, and as a router (a rule that sends a flagged spectrum to another input or design), by the classifier's accuracy and recall when flagged planets are re-scored by the AIRS-only variant. The optical-excess score was designed from the haze mechanism of Supplementary Section S2.3 and is evaluated on the same planets under the same haze; its only tests on data it was not built from are the real panel and the confined hazes.

**The amplitude flag.** Reading the mismatch the real giants showed (Supplementary Section S4.2), the flag is the ratio

R = A₅ / (s² − ε²)^½ (eqS5)

where A₅ is the five-scale-height modulation from the catalogue's mass, radius and equilibrium temperature with an H₂/He mean molecular weight, as in the payload noise model (Supplementary Section S2.1), and the denominator is the noise-corrected dispersion of the measured bins. Its reference is the muting census (Supplementary Section S4.1), which reads the same dispersion against a clear twin at the published composition, which a pipeline does not have. Two cuts are read from POP-I through the same bins: the upper threshold, the largest ratio of any clear POP-I planet (a planet above it is more muted per scale height than any of them), and the lower cut, the first percentile of POP-I with its own decks (a planet below it is more featured than 99 % of the population). A spectrum with no dispersion above its errors has no ratio and takes no flag. With all 104 bins measured, as in simulation, the thresholds are 5.25 and 0.47. A first form of the flag used full-bin thresholds, and its statistic was chosen after its values on the panel had been seen. The per-reduction rule and its sensitivities were committed before they were computed (Table SC1, rows F1-F3) but after all three batches were known, so the panel is not an independent test of the flag.

**Table SD1.** The amplitude flag on the panel: for each reduction the measured bins, the ratio R of (eqS5), the upper threshold and lower cut through the same bins (Supplementary Section S6), the flag, and, for comparison, the muting census (Supplementary Section S4.1), which gives the muting against the clear twin with its 68 % interval, the most the prior allows at the planet's bulk parameters, and whether the muting lies beyond it in more than 95 % of resamples. GJ 9827 d shows no dispersion above its errors, and L 98-59 d, GJ 1214 b and HIP 67522 b have no clear twin.

| Reduction | Measured bins | Ratio | Upper threshold | Lower cut | Flag | Muting (census) | Most the prior allows | Beyond the prior |
| :-- | --: | --: | --: | --: | :-- | --: | --: | :-- |
| WASP-39 b | 103 | 6.91 | 5.23 | 0.47 | upper | 3.71 (3.65-3.78) | 2.04 | yes |
| TOI-270 d (Felix) | 87 | 2.84 | 5.74 | 0.49 | none | 0.61 (0.57-0.66) | 1.97 | no |
| TOI-270 d (Holmberg) | 41 | 5.48 | 8.36 | 0.48 | none | 1.04 (0.92-1.29) | 1.92 | no |
| K2-18 b (Madhusudhan) | 99 | 1.49 | 5.63 | 0.49 | none | 0.72 (0.66-0.83) | 2.62 | no |
| K2-18 b (Schmidt) | 88 | 3.34 | 5.44 | 0.49 | none | 1.71 (1.22-2.57) | 2.65 | no |
| K2-18 b (Hu) | 88 | 3.92 | 5.44 | 0.49 | none | 2.00 (1.79-2.36) | 2.65 | no |
| TOI-1231 b | 74 | 5.44 | 5.09 | 0.45 | upper | 1.55 (1.30-2.02) | 1.88 | no |
| TOI-421 b | 89 | 5.39 | 5.78 | 0.50 | none | 3.39 (2.33-5.40) | 3.67 | no |
| HAT-P-18 b | 48 | 7.99 | 6.13 | 0.59 | upper | 3.70 (3.22-4.57) | 3.27 | marginal |
| WASP-166 b | 90 | 6.20 | 5.80 | 0.50 | upper | 3.07 (2.65-3.81) | 1.78 | yes |
| WASP-107 b | 67 | 8.77 | 7.14 | 0.53 | upper | 4.00 (3.91-4.08) | 2.18 | yes |
| HD 189733 b | 56 | 5.09 | 8.88 | 0.54 | none | 1.73 (1.69-1.79) | 2.25 | no |
| HAT-P-26 b | 35 | 5.71 | 8.33 | 0.48 | none | 5.32 (5.12-5.56) | 2.37 | yes |
| GJ 3470 b | 53 | 11.70 | 8.66 | 0.53 | upper | 3.45 (3.14-3.96) | 1.95 | yes |
| GJ 9827 d | 50 | no dispersion | 6.18 | 0.60 | none | no dispersion | 3.42 | undefined |
| WASP-52 b | 37 | 5.39 | 8.46 | 0.48 | none | 2.26 (2.17-2.36) | 2.39 | no |
| L 98-59 d | 37 | 10.57 | 8.46 | 0.48 | upper | no twin |  | no twin |
| GJ 1214 b | 38 | 63.44 | 8.31 | 0.48 | upper | no twin |  | no twin |
| TOI-732 c | 97 | 2.13 | 5.58 | 0.48 | none | 0.99 (0.77-1.45) | 2.69 | no |
| WASP-80 b | 49 | 11.93 | 9.20 | 0.57 | upper | 2.89 (2.52-3.63) | 1.66 | yes |
| HD 209458 b | 58 | 8.12 | 8.91 | 0.54 | none | 2.35 (2.28-2.44) | 1.33 | yes |
| WASP-96 b | 88 | 3.36 | 5.44 | 0.49 | none | 1.49 (1.39-1.63) | 1.94 | no |
| WASP-17 b | 63 | 7.23 | 6.07 | 0.57 | upper | 3.99 (3.84-4.17) | 1.96 | yes |
| WASP-94A b | 83 | 8.87 | 5.85 | 0.48 | upper | 3.30 (3.09-3.59) | 1.47 | yes |
| HIP 67522 b | 41 | 4.28 | 8.36 | 0.48 | none | no twin |  | no twin |
| HAT-P-12 b | 103 | 11.37 | 5.39 | 0.48 | upper | 5.34 (4.92-5.90) | 1.98 | yes |

**Table SD2.** How often each flag fires in simulation (%; POP-I at Tier-1 noise, with the nominal noise removed from the amplitude flag's dispersion). The optical-excess score and the input disagreement use thresholds that fire on 10 % of clean spectra and of clean cells; the amplitude flag uses the full-bin thresholds given above (5.25 and 0.47).

| Spectra | Optical-excess score | Input disagreement | D₁ | D₂ | Shape flag | Amplitude flag, upper | Amplitude flag, lower |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Clean | 10 | 9 | 9 | 9 | 17 | 6.8 | 1.0 |
| Column-filling haze, 2 × 10⁶ m⁻³ | 56 | 20 | 25 | 9 | 60 | 8.6 | 2.1 |
| Column-filling haze, 3 × 10⁷ m⁻³ | 100 | 36 | 35 | 16 | 100 | 3.9 | 4.1 |
| Lee-Mie haze below 1 Pa | 88 | 25 | 30 | 8 | 90 | 10.4 | 0.8 |
| Power-law haze, log₁₀ a ≈ 3.1 | 76 | 20 | 22 | 10 | 79 | 12.9 | 0.8 |
| Power-law haze, log₁₀ a ≈ 4.1 | 97 | 23 | 20 | 15 | 97 | 12.0 | 1.0 |
| Spots 20 % | 66 | 21 | 21 | 12 | 68 | 4.4 | 4.1 |
| Spots 20 % + haze 3 × 10⁷ m⁻³ | 100 | 40 | 35 | 23 | 100 | 0.1 | 8.3 |
| Deck 10² Pa | 1 | 5 | 5 | 8 | 6 | 15.5 | 0.8 |
| Noise × 2 | 3 | 6 | 6 | 7 | 8 | 0.0 | 1.3 |
| Noise × 3 | 2 | 5 | 5 | 7 | 7 | 0.0 | 24.6 |
| Collision-induced absorption | 10 | 9 | 9 | 9 | 17 | 7.1 | 1.0 |

**Table SD3.** The existing rules under each departure (threshold 10⁻⁴; mean over four learners and four molecules). The margin rule is thresholded to decline 10 % of the clean test planets (Supplementary Section S2.2); margin AUROC (error) measures how well the margin ranks errors, and distance AUROC (shift) how well the Mahalanobis distance separates altered from clean spectra (0.5 is chance). Conformal sets were calibrated to 90 % on clean spectra.

| Departure | Margin rule keeps (%) | Margin AUROC (error) | Distance AUROC (shift) | Conformal coverage (%) |
| :-- | --: | --: | --: | --: |
| None (clean) | 93 | 0.76 | — | 93 |
| Grey cloud deck, 10³ Pa | 93 | 0.74 | 0.56 | 91 |
| Grey cloud deck, 10² Pa | 94 | 0.72 | 0.66 | 85 |
| Haze, 2 × 10⁶ m⁻³ | 95 | 0.73 | 0.77 | 82 |
| Haze, 3 × 10⁷ m⁻³ | 99 | 0.70 | 0.93 | 74 |
| Haze, 2.4 × 10⁸ m⁻³ | 99 | 0.65 | 0.88 | 76 |
| Unocculted spots, 10 % | 95 | 0.69 | 0.62 | 87 |
| Unocculted spots, 20 % | 96 | 0.67 | 0.71 | 82 |
| Spots 20 % + haze 3 × 10⁷ m⁻³ | 100 | 0.64 | 0.97 | 71 |
| White noise, 2 × σ | 93 | 0.70 | 0.74 | 87 |
| White noise, 3 × σ | 95 | 0.67 | 0.82 | 83 |
| Correlated noise, 2 × σ | 93 | 0.63 | 0.49 | 82 |
| Gain ramp, 2 noise levels | 92 | 0.71 | 0.45 | 86 |
| ExoMol opacity database | 91 | 0.74 | 0.58 | 93 |
| Exo-Transmit radiative transfer | 91 | 0.73 | 0.64 | 91 |
| HCN and C₂H₂ added | 93 | 0.76 | 0.50 | 93 |

## S7. Retrieval fallbacks and the selection simulation in detail

### S7.1 Retrieval fallbacks and the selection simulation (old Section 2.8)

This subsection defines two fallback retrievals and the simulation that measures what they, and the flags, change in target selection. A fallback retrieval is one that a pipeline could run on a spectrum instead of trusting the re-implemented classifier's verdict. The two fallbacks are defined on the hazed spectra. The retrieval of Supplementary Section S3.1, run unchanged, is called the "clear-model retrieval" on a hazed spectrum and the "clean retrieval" on a clean one. The "free-haze retrieval" adds the haze number density as an eighth free parameter, log-uniform over 10³ to 10¹⁰ m⁻³. At the lower bound the spectrum is haze-free to below a part per million. A pipeline could run the free-haze retrieval on any spectrum without knowing whether it is hazed. Both retrievals were run on all 954 hazed spectra.

The mission-level measure is a selection simulation. Of the 955 POP-I planets, 60 % (573) receive Tier-2 slots [@4]. The planets are ranked by the mean present-probability of the three learners that give one (KNN, MLP and RFC); the one-vs-one SVC does not give one. Ranking by a molecule's probability is a proxy. The mission will make its selection on scientific yield, target diversity and observing efficiency [@4]. "Targets lost" counts the planets carrying the molecule that are not selected. It is counted for CH₄, for H₂O and for either molecule ("either-molecule targets").

At the same budget, the strategies compared are as follows. The classifier is used alone, with each existing rule (declined planets sent to the back of the queue), or routed by each candidate to the AIRS-only variant. The band metric is used alone. Finally, a retrieval of every planet ranks the planets by its present-posterior.

A budget variant re-scores by retrieval only the fraction *f* (10 to 70 %) of planets that a rule ranks most suspect. Each rule is compared with three other orderings. The first is a random budget (200 draws). The second is the measured Δχ² of Supplementary Section S3.1, which is not attainable, since it starts from the true parameters. The third is the ordering by the retrieval's own unresolved labels, the unattainable best ordering. The single-departure simulations use one noise draw. The retrievals are of noise-free spectra, whereas the classifier reads noisy ones. Supplementary Sections S7.2 and S7.3 measure this difference on the 200-planet subsample.

The mixed-population test applies the same budget in a case where the retrieval shares the classifier's failure. Each of the 954 planets with a hazed spectrum is hazed with probability *h* (0.1, 0.2 or 0.5; 20 draws). The fraction *f* (10 to 50 %) that a rule ranks most suspect is re-scored by the free-haze retrieval, or, for comparison, by the clear-model retrieval. The rest keep the classifier's verdict, and the selection is the 60 % cut above.

The orderings are a random one, the five existing rules, the optical-excess score, the input disagreement, band-metric consistency, and a haze oracle that knows which planets are hazed and nothing else. The fixed strategies are the classifier alone, the optical-excess score routed to the AIRS-only variant, the clear-model retrieval of every planet, and that retrieval re-run as the free-haze retrieval wherever its evidence fails. The metrics are targets lost, with their spread over the draws, the pipeline's accuracy, and its recall on the hazed targets ("hazed recall") and on the clean targets.

A second haze density gives a second point on the dose-response curve, which describes how the loss grows with haze density. For it, the population was re-rendered at 2 × 10⁶ m⁻³. This is the lowest density at which the stress test measured a large loss (12.1 points, against 1.4 at 2 × 10⁵ m⁻³; Supplementary Section S2.3). At this density the no-retrieval strategies and each rule's detection of the hazed planets are reported.

Expectations for this test were recorded after a pilot and before any population result (Table SC1, rows M1-M5). The pilot used the 124 planets whose fixed-density hazed posteriors existed first. The clean planets that a budget reaches are scored by the clean retrieval, which is the correctly specified model for them. The free-haze retrieval of clean spectra was run for 27 planets.

### S7.2 The retrieval as fallback, against the existing methods (old Section 3.6)

This section tests the existing methods in simulation ([[Main: consequences for target selection]]). It asks whether the retrieval, the fallback for every design so far, shares the classifier's failure under haze, and what repairs it. It also asks whether the five existing rules recognise that failure, and what a flag buys at a fixed retrieval budget. Unless stated otherwise, the haze is the column-filling one.

**The clear-model retrieval under haze.** It shared the classifier's failure on hazed spectra and failed more confidently (Table S11). Where it completed, it called almost every present label absent and drove every abundance 3.5-4 dex toward the prior floor. The misfit showed in the Bayesian evidence Z. It is the aerosol misspecification mode known from retrievals of real spectra [@16; @116], in which the aerosol parametrisation changes the retrieval solution [@117]. An analyst inspecting the fit could see it, but a pipeline that reads only the posterior could not. Used as a gate, the evidence caught nearly every hazed planet: 99.6 % fell below the first percentile of the clean evidences. The departure was largest where the classifier failed. In population medians, with the offset removed, it was 18σ per bin in the three optical points, 4.2σ over Ariel's NIRSpec channel and 1.9σ over AIRS.

The free-haze retrieval fits the haze density as one free parameter. It completed on every spectrum and recovered the density on every planet. It stayed within 5 points of the clean retrieval's accuracy on every molecule, and its evidence stayed near the clean retrieval's. It recovered 222 of the 224 planets with CH₄ present and confidently recoverable on the clean spectrum and kept 75 % of them confidently recoverable. The repair is a best case. The truth, with its particle size, extinction law and vertical extent, lies inside the one-parameter family. Four planets, among them the super-puff Kepler-79 d, fit badly with the radius held fixed. Even so, all their labels but one were right. Figure S3c compares the two retrievals. On the same hazed spectra the free-haze retrieval found 222 of those 224 labels, so the clear-model retrieval's near-zero recall came from its model. A quarter of the labels were no longer confidently recoverable once the haze density had to be fitted.

**A repair from the wrong family.** An aerosol model from the wrong family recovered a little over half of the accuracy the clear-model retrieval lost. A power-law aerosol opacity was fitted to the hazed spectra; this family does not contain the Lee-Mie truth. Its log cross-section at 1 µm (−34 to −24) and its slope (0 to 10) were free (`powerlaw_summary.py`). The run covered 117 of a fixed random set of 200 planets. The accuracies had moved by at most 4 points since 90 had finished. Its accuracy was 84, 73, 84 and 78 % for CH₄, H₂O, CO₂ and NH₃. This lay between the accuracies of the clear-model retrieval (66, 54, 65 and 56 %) and the free-haze retrieval (98, 83, 96 and 93 %) on the same planets. Its recall of present labels was 84, 60, 68 and 86 %, against none for the clear-model retrieval. It found all 26 planets in this subset with CH₄ present and confidently recoverable on the clean spectrum. Labels with p_true below 0.05 fell to 3-8 %, against 32-44 % for the clear-model and at most 1 % for the free-haze retrieval. The fit revealed the wrong family. The slope sat above 9, near the prior's limit, on 97 % of planets. The median log Z was −31, against −16 for the free-haze and −264 for the clear-model retrieval. Most of the clear-model retrieval's failure therefore came from having no aerosol at all, not the wrong one, although the wrong one cost 10-15 points of accuracy.

On the classifier's noisy realisations of the 200-planet subsample, noise moved the free-haze retrieval's labels by a few points and left the clear-model retrieval's where its model had put them (Supplementary Section S7.3).

**Table S11.** The clean retrieval, the clear-model retrieval of the hazed spectra and the free-haze retrieval of the same hazed spectra (noise-free spectra, Tier-1 σ; 955, 954 and 954 planets).

| | Clean retrieval | Clear-model retrieval, hazed spectra | Free-haze retrieval, hazed spectra |
| :-- | --: | --: | --: |
| Completed | 955 of 955 | 936 of 954 | 954 of 954 |
| Core-hours | 365 | 500 | 635 |
| Accuracy, CH₄ / H₂O / CO₂ / NH₃ (%) | 93.7 / 91.6 / 93.8 / 93.9 | 59-63, the fraction of absent labels, since almost every label was called absent | 92.3 / 87.3 / 93.7 / 91.4 |
| Recall of present labels, CH₄ / H₂O (%) | 88 / 82 | < 1 / < 1 | 82 / 69 |
| Planets with CH₄ present and confidently recoverable on the clean spectrum recovered | — | 2 of 219 that completed | 222 of 224 |
| Labels with p_true < 0.05 | 1 of 3,820 | 99 % of present labels | 0.0-0.3 % |
| Median log evidence | −12 | −252 | −16 |
| Haze density recovered | — | — | median log₁₀ n 7.47 vs 7.48 true; 68 % interval 0.11 dex |

**A retrieval budget on clean spectra.** On clean spectra the retrieval was the selection method. At 60 % Tier-2 slots, ranking by its present-posterior lost 0 of 359 CH₄-bearing and 2 of 364 H₂O targets, against 20 and 51 for the classifier. It cost 365 core-hours. No cheap rule allocated a partial budget much better than chance. The confidence rules were no better than random. They sent the retrieval to the unresolved labels, where it reads the right way on 81-86 % of them but where, at 60 % slots, the planets with a confidently recoverable present label and those with an unresolved label largely fit the queue already, so a better ranking there moves few targets across the cut. Recognising those labels is worth a withheld verdict, not a retrieval. An ordering by the measured Δχ², the best ordering such a recogniser could reach, saved only about four of 359 CH₄ targets at a 20 % budget. By contrast, declining the 30 % of planets the margin ranked least confident raised CH₄ accuracy on the rest from 86.4 to 94.6 %. The full comparison is in Supplementary Section S7.3.

**The existing rules under the shift.** The five existing rules did not recognise the haze failure either (Table SD3). Every rule's selective credit was negative under haze (−17.5 to −25.7 points), spots and the high deck. At the threshold set for 10 %, the margin rule declined 7.4 % of clean planets but 0.9 % of hazed ones. Conformal coverage fell to 73.7 % under haze. The three distance rules separated hazed from clean spectra (AUROC 0.90-0.94) but did not rank errors within them (0.44-0.52). They were a population alarm, not a filter. No candidate had positive selective credit under haze or spots either (Table SC1). Selective credit cannot measure a shift flag, which is a score that detects a departure from the training population. The optical-excess score is such a flag, and it flagged every hazed planet.

**A budget routed by a shift flag.** Routed to a retrieval that models the departure, a shift flag allocated a 20 % budget within noise of a haze oracle. Routed to the clear-model retrieval, it lost more targets than no retrieval (CH₄ 71 against 29, H₂O 94 against 73, either molecule 141 against 124). This happened although that retrieval's evidence flagged 99.6 % of those spectra (Table S12; Figure S5). Table S12 is an oracle-assisted benchmark in one respect: routed planets that are truly clean are scored by the clean retrieval, which a pipeline could not know to choose. On the 27 clean planets with both retrievals, the clean-model and free-haze retrievals gave the same label on 106 of 108 cells, and substituting the free-haze retrieval wherever it exists changed no draw at f = 20 %; the optical-excess score and the oracle route only 5-6 clean planets per draw, so for them the bound from the unrun planets is ±0.6 targets, whereas the confidence rules route about 190 and their bound is ±20 (`checks/fallback_model_choice.py`). The free-haze retrieval of the optical-excess score's top 20 % matched the oracle within the draw-to-draw noise, for H₂O as well. It lost 40 H₂O targets, as the oracle did, against 73 for the classifier alone. With a fifth of the planets hazed, a clear-model retrieval of every planet, read by its posterior, lost more CH₄ targets than the classifier alone. It lost fewer H₂O (70 against 73) and either-molecule targets (115 against 124). With a tenth hazed, it beat the classifier on H₂O (35 against 65) and either molecule (65 against 114) but still lost more CH₄.

The confidence rules could not route the budget, but the rules that detect the shift could. The margin and learner-spread rules did no better than a random budget, because they held none of the hazed planets. The classifier was confident on those planets. The distance rules also detect the shift, and as routers they too were within noise of the oracle. They were less selective, however. By the optical-excess score, the top 20 % held 98 % of the hazed and 1 % of the clean planets; by the Mahalanobis rule, it held 73 and 7 %. In targets lost, however, the optical-excess flag did not beat the Mahalanobis rule: each lost 13 CH₄ targets at a 20 % budget (Table S12). The optical-excess ordering again matched the oracle with 10 % of the planets hazed. With 50 % hazed, more than a 20 % budget can cover, it stayed within noise of the oracle.

A clear-model retrieval of every planet, re-run as the free-haze retrieval wherever its evidence fails, lost no CH₄ target and two H₂O targets at every hazed fraction. It cost about 520 core-hours, against 127 for the budget. The routed pipeline was therefore constrained by its budget, not by its fallback. With a budget for every planet, the evidence gate took the place of the flag. Of the expectations recorded after the pilot, three were met in full and two in part (Table SC1).

**Table S12.** Mixed population: CH₄-bearing targets lost at the 60 % selection (of 359; mean of 20 draws, rounded) when the fraction *f* of planets a rule ranks most suspect is re-scored by the free-haze retrieval (the clean planets it reaches by the clean retrieval, an oracle-assisted choice bounded in the text; Supplementary Section S7.1). Columns 2-7 are for a fifth of the planets hazed, with the standard deviation across draws and the recall on the hazed targets at *f* = 20 % (standard deviation of recall 4-5 points where it exceeds 10 %, about 2 or less near zero, 6 for the AIRS-only row). The last two columns give the targets lost at *f* = 20 % with 10 and 50 % of the planets hazed. The last four rows use the clear-model retrieval, routed or on every planet, or no retrieval.

| Ordering of the budget | f = 10 % | 20 % | 30 % | 50 % | sd at 20 % | Hazed recall at 20 % | 10 % hazed, f = 20 % | 50 % hazed, f = 20 % |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| Classifier alone (no budget) | 29 | 29 | 29 | 29 | 4 | 3 % | 24 | 34 |
| Random | 25 | 20 | 16 | 9 | 4 | 17 % | 16 | 24 |
| Optical-excess score | 20 | 13 | 8 | 4 | 2 | 80 % | 12 | 22 |
| Haze oracle (knows the hazed) | 21 | 12 | 9 | 5 | 2 | 81 % | 12 | 23 |
| Mahalanobis | 21 | 13 | 8 | 3 | 2 | 64 % | 11 | 23 |
| PCA | 21 | 14 | 10 | 4 | 2 | 58 % | 13 | 21 |
| k-NN distance | 22 | 14 | 7 | 3 | 2 | 54 % | 10 | 21 |
| Input disagreement | 24 | 18 | 14 | 7 | 3 | 37 % | 15 | 23 |
| Band metric | 25 | 21 | 18 | 10 | 3 | 13 % | 19 | 24 |
| Margin | 25 | 20 | 16 | 12 | 4 | 3 % | 15 | 26 |
| Learner-spread | 27 | 22 | 18 | 13 | 4 | 3 % | 18 | 27 |
| Clear-model retrieval of every planet, re-run as the free-haze retrieval where the evidence fails | 0 | 0 | 0 | 0 | 0 | 82 % | 0 | 0 |
| Optical-excess score → clear-model retrieval | 47 | 71 | 70 | 70 | 8 | 0 % | 39 | 77 |
| Random → clear-model retrieval | 30 | 30 | 32 | 38 | 6 | 2 % | 21 | 53 |
| Clear-model retrieval of every planet | 69 | 69 | 69 | 69 | 8 | 0 % | 33 | 130 |
| Optical-excess score → AIRS-only variant, no retrieval | 20 | 20 | 20 | 20 | 2 | 58 % | 20 | 23 |

![Figure S5](figures/fig6_budget.png)

**Figure S5.** CH₄-bearing targets lost at the 60 % selection against the retrieval budget *f* on the mixed population with a fifth of the planets hazed (Table S12). Solid lines: orderings of the budget to the free-haze retrieval, mean over 20 draws, with ±1 standard deviation shaded for the random and the optical-excess orderings. Dashed: the optical-excess ordering routed to the clear-model retrieval. Horizontal lines: the classifier alone, the clear-model retrieval of every planet, and that retrieval re-run as the free-haze retrieval where its evidence fails.

**The weaker haze.** At the weaker density of 2 × 10⁶ m⁻³ (Table S5), the classifier's CH₄ recall fell from 75 to 27 %. Yet its ranking lost 19 CH₄ targets, against 20 on clean spectra, while the H₂O loss rose from 51 to 86. The optical-excess score detected this haze only in part. Its top 20 % held 60 % of hazed and 10 % of clean planets (other rules in Supplementary Section S5.3). Routing by it left the CH₄ loss at 19, lifted hazed CH₄ recall to 54 % and recovered 5 of the 35 H₂O targets.

### S7.3 The clean-spectrum budget and the fallbacks on noisy realisations (from old Appendix C)

**The clean-spectrum budget in detail.** On clean spectra the retrieval was the selection method, and no cheap rule allocated a partial budget much better than chance. At 60 % Tier-2 slots, ranking by the retrieval's present-posterior lost 0 of 359 CH₄-bearing targets, 2 of 364 H₂O targets and 39 either-molecule targets; a truth oracle, which ranks by the true labels, lost 0, 0 and 3, and the classifier 20, 51 and 95. This is expected of a correctly specified retrieval, the Bayes-optimal selector on noise-free spectra under its own forward model; it took 365 core-hours for this seven-parameter model matched to the generator, and takes more for richer physics. For H₂O the comparison does not rest on the noise-free spectrum: on the 200-planet subsample at 60 % slots, the retrieval of the classifier's noisy realisation lost 1 of 74 CH₄ and 2 of 80 H₂O targets, the noise-free retrieval 0 and 1, and the classifier 1 and 12. When only the fraction *f* of planets a rule ranks most suspect is re-scored by the retrieval (Table SC3), only the k-NN distance and Mahalanobis rules beat a random budget, by 2-4 CH₄ targets at *f* = 20-30 %. The confidence rules were no better than random at any *f*: they sent the retrieval to the planets the classifier is unsure about, which carry the unresolved labels. The retrieval does read those labels better than the classifier (Supplementary Section S3.3), but at 60 % slots the planets with a confidently recoverable present label and those with an unresolved label largely fit the queue already (below), so a better ranking there moves few targets across the cut. For H₂O only predicted posterior assurance beat random, by 4-5 targets at *f* = 20-30 %. The retrieval paid off on the planets on which the classifier was wrong with high confidence, which no rule found.

**Recognising unresolved labels in detail.** Recognising these labels is worth a withheld verdict, not a retrieval. The predicted posterior assurance, a regressor on bulk features, reached an AUROC of only 0.61-0.66 for unresolved labels (0.47-0.63 for separating errors on confidently recoverable labels from errors on unresolved labels). The classifier's margin and learner-spread rules reached 0.71-0.77 for CH₄, CO₂ and NH₃ and 0.59-0.61 for H₂O (the distance rules 0.68), and a random forest trained out of fold on the spectrum and bulk features, with the retrieval's labels as targets, reached 0.69-0.74, tying them on CH₄, CO₂ and NH₃ and beating them on H₂O. The best ordering such a recogniser could reach is the measured Δχ² ordering (Table SC3), which at a 20 % budget lost 8 CH₄ targets against 12 for a random ordering and 7 for the retrieval's own posterior: knowing which labels are unresolved was worth about four targets in 359, because at 60 % slots few targets were lost. Recognising them paid in accuracy instead: declining the 30 % of planets the margin ranked least confident raised the CH₄ accuracy of the mean KNN, MLP and RFC probability on the rest from 86.4 to 94.6 %. Nor did the planets with unresolved labels always fit the slots: for CH₄ the 224 planets with a confidently recoverable present label and the 310 with unresolved labels fit the 573 Tier-2 slots, so ranking by the posterior lost no target, but for H₂O the 156 and 518 exceeded the slots by 101, and for either molecule the 809 by 236.

**Table SC3.** CH₄-bearing targets lost at the 60 % selection on clean spectra when the fraction *f* of planets an ordering ranks most suspect is re-scored by the retrieval (359 targets; random is the mean ± standard deviation over 200 draws; the ordering by the retrieval's own unresolved labels and the measured Δχ², which starts from the true parameters, are not attainable).

| Ordering | f = 10 % | 20 % | 30 % | 50 % | 70 % |
| :-- | --: | --: | --: | --: | --: |
| Random | 16.2 ± 1.4 | 12.3 ± 1.6 | 9.5 ± 1.7 | 4.4 ± 1.6 | 1.7 ± 1.1 |
| Retrieval's own unresolved labels (unattainable) | 7 | 7 | 4 | 1 | 0 |
| Measured Δχ² (unattainable) | 13 | 8 | 4 | 2 | 0 |
| k-NN distance | 13 | 8 | 5 | 3 | 1 |
| Mahalanobis | 13 | 9 | 7 | 3 | 1 |
| PCA | 15 | 12 | 8 | 3 | 2 |
| Optical-excess score | 15 | 12 | 9 | 5 | 2 |
| Predicted posterior assurance | 16 | 13 | 9 | 2 | 1 |
| Margin | 17 | 13 | 9 | 6 | 2 |
| Learner-spread | 17 | 15 | 11 | 3 | 1 |
| Input disagreement | 17 | 14 | 12 | 6 | 1 |
| Band metric | 19 | 15 | 13 | 8 | 2 |

**The fallback retrievals on noisy realisations (Supplementary Section S7.2).** Both results held on the classifier's own noisy realisation of the 200-planet subsample (Supplementary Section S3.1). The free-haze retrieval moved as the clean retrieval had: confidently recoverable fractions changed by 0-4 points, 7-10 % of labels ceased to be confidently recoverable and 8-11 % became so, accuracy fell by 3.5-6.5 points, and confidently misclassified labels rose from 2 to 12 of 800; it got 72 % of the classifier's 1,177 errors on that realisation right, against 79 % in the noise-free run. The clear-model retrieval did not move: every present label stayed absent with p_true below 10⁻³ on all 196 planets that completed, no label changed category, and the posterior of the true class agreed between the runs to three decimals, while the evidence fell a further 47 in median log Z as the fit absorbed noise it could not explain.

## S8. The matched ensemble: development, held-out grids, checks, real labels, Ariel coverage

### S8.1 The corrections, and the matched ensemble: design, development and tests (old Section 2.10)

This subsection lists the errors corrected after the independent test, then describes the matched ensemble and how it was chosen and tested.

**Corrections.** An audit of the data path after the independent test found errors, and every result and design reported here uses the corrected path. Separate offsets for the two G395H detectors had put an artificial step between them. On TOI-270 d this step reversed the 3.3 µm methane contrast: +87 ppm in the published file, −110 ppm after alignment, and +83 ppm in the independent Holmberg reduction. Half-widths in the WASP-107 b NIRCam and MIRI files were read as full widths, which discarded 13 measured bins (67 of 104 are now measured). An instrument profile width in the fourth column of the Felix TOI-270 d files was read as a bin width. HIP 67522 b carried a catalogue mass of 186 Earth masses, against the 13.8 ± 1.0 inferred from its transmission spectrum [@96]. The two K2-18 b H₂O labels were withdrawn (Supplementary Section S4.1), leaving 64 panel labels. The corrections changed the conversions of the WASP-107 b and Felix TOI-270 d files and of the panel reductions combining G395H with another mode. They did not change the independent batch's spectra. Values obtained before the corrections are recorded in `REVISION_EXPECTATIONS.md`, section M.

**Why the training population and the recipe were changed.** The routing method keeps the published training population and only moves spectra between its inputs. The same failure prompted a measurement of the training population and recipe as re-implemented, which showed three faults. First, abundances are drawn independently. A present gas is therefore usually the most abundant of the four in training (CO₂ in 69 % of its present cases). Held-out recall falls sharply when it is not (H₂O 0.71 against 0.19, one learner on six reductions). Second, hard votes on a population about 29 % present set a threshold that follows from class balance. On the development grid (the rainout grid, described below), CO₂ was ranked well (AUROC 0.86) but found in 18 % of its present cases. Third, the flat fill itself makes the learners miss labels (Supplementary Section S4.2). The matched ensemble below addresses each fault.

**The training population.** Two populations were rendered with the forward model of Supplementary Section S2.1 on POP-III's planets. The first is the correlated population (16,000 spectra, 15,286 rendered). Its temperature is log-uniform over 250-2,500 K, with the modulation of Supplementary Section S2.1 rescaled to it. Its compositions come from FastChem [@111; @112], at metallicity log-uniform over 0.1-1,000 times solar and C/O uniform over 0.2-1.5. Half are at equilibrium and half have the carbon chemistry quenched (`generate_grid.py`). Quenching holds the abundances at the values of deeper, hotter layers.

Every gas is then scattered by a normal distribution whose width is drawn uniformly over 0-1.5 dex per planet. With probability 0.15 per gas, the gas is also replaced by a log-uniform draw over 10⁻⁹-10⁻¹, standing for photochemistry and other disequilibrium. Abundances are capped at 10⁻⁰·³, CO is kept, and the mean molecular weight follows from the composition.

The second is the broad population (8,000 spectra, 7,825 rendered). It has CH₄, H₂O, CO₂, NH₃ and CO independently log-uniform over 10⁻⁹-10⁻¹. In both populations, a third of the planets are clear, a third carry a Lee-Mie haze (density log-uniform over 10⁶-3 × 10⁸ m⁻³) and a third a grey deck at 5-500 Pa. A gas is labelled present, as before, above 10⁻⁴.

**The learners.** Each reduction gets its own learners, trained only on the bins it measures. Each training spectrum is scaled about its mean to the target planet's five-scale-height modulation. Half are then muted by a further factor log-uniform over 0.1-1. The reduction's own per-bin errors are added, with the Tier-1 σ in quadrature for a Tier-1 target. The input is the normalised measured bins plus the logarithm of the dispersion over the noise. Amplitude therefore reaches the learner instead of being normalised away.

Five multilayer perceptrons (a type of neural network; two hidden layers of 256 and 128 units, early stopping) predict the four labels together. Each is trained on three fresh noise and muting draws of every row, and their probabilities are averaged. Each molecule has its own threshold for each reduction. The threshold is chosen on 15 % of the rows, held out from training, at their own noise. Among the thresholds with a simulated false-present rate of at most 10 %, it is the one with the highest balanced accuracy (the mean of the accuracies on present and on absent labels). The verdict is present or absent, with no split. At Ariel coverage (Supplementary Section S8.2) one such ensemble is trained on all bins at each planet's Tier-1 noise. Rendering took about 5 core-hours and one reduction's fit about 2 core-minutes.

**How it was chosen and tested.** The design was developed on the rainout grid in three rounds. The first round was the per-reduction design, the published population with learners for each reduction. The second was the four-learner vote on the broad population. The third was the matched ensemble, which added the correlated population. The per-reduction design was motivated partly by the fourth batch, so that batch is not an independent test of this line of work.

The tests independent of the real labels use three model grids from codes other than the training code. One grid was used for development and two were held out. The grids are independent of the training code but not of each other. The local-condensation grid shares its code with the development grid, and both ATMO grids use equilibrium chemistry. For each of the 38 reductions, each grid supplied 200 models within 200 K of the planet's temperature (fewer where the grid has fewer). These models were rescaled to the planet's bulk parameters and read through the reduction's mask with its real errors, at JWST precision and at Tier-1 noise.

The rainout grid and the local-condensation grid are sets of the ATMO generic grid [@113] with a scattering haze and a grey cloud. They differ in how condensation removes elements. In the rainout grid, condensing species deplete their elements from the layers above. In the local-condensation grid, they deplete them only in the layer where they condense. The photochemical grid is the Crossfield et al. grid [@114] of 936 VULCAN photochemical models [@115]. It spans 250 to 2,050 K and up to 1,000 times solar, without clouds or hazes. It uses one planet's geometry, rescaled by scale height.

On the grids, a gas is present in truth where its mean mole fraction over 10-10⁴ Pa is above 10⁻⁴. A right verdict earns 1 and a wrong one 0. Balanced credit is the mean of the shares earned on present and on absent labels, so any fixed answer earns 0.5. It is given with a 95 % bootstrap interval over planets.

Candidates and their selection rule were committed before any third-round score, with the rainout grid as the only development data. There were three candidates: the ensemble on the correlated population, the ensemble on both populations, and the four-learner vote on the broad population with balanced classes. The last of these had come first in the second round on the same grid. The rule chose the candidate with the highest mean balanced credit over the two precisions. The votes on the correlated population, alone and with the broad one, were not run, at a cost of about 15 core-hours. The ensemble on both populations scored 0.732, against 0.724 and 0.720. Its settings were frozen. It was then scored once on the local-condensation grid and the photochemical grid, which no design had seen.

Four checks followed, each with its expectation recorded first. The first repeated the whole design with two further seeds. The second was a refit with each molecule's main bands removed from the input. The third was a counterfactual on the photochemical grid, whose files give each model's spectrum with one gas's opacity removed and its chemistry unchanged. The fourth was a nested-sampling retrieval of 90 spectra of the photochemical grid (`grid_retrieval.py`; Supplementary Section S8.2).

Besides the panel and the fourth batch, 17 further real labels come from HST and JWST spectra of 12 planets outside both (`results/independent_test/`; Table S15). The real labels were not used in any choice, but all had been seen by then. They are therefore reported as description.

### S8.2 The matched ensemble on held-out grids, real labels and at Ariel coverage (old Section 3.7)

This section reports what the matched ensemble of Supplementary Section S8.1 repairs, what it leaves, and whether that holds on grids from other codes and on real labels. Its principal comparators are the haze+deck-retrained design and the four-learner vote on the broad population, which are compared with it in [[Main: factorial decomposition and comparison with the simple retraining baselines]]. The comparisons with the routing method below are kept as the record of the first revision. The scores of the haze+deck-retrained design are in Table S13, and those of the four-learner vote are in the paragraph "Where the gain comes from".

**On model grids it had not seen.** Frozen and scored once, the matched ensemble scored above every other design on both held-out grids at both precisions (Table S13; Figure S6). On the local-condensation grid, it gained 0.137 of balanced credit over the routing method at JWST precision (95 % interval 0.110 to 0.156) and 0.105 at Tier-1 noise (0.089 to 0.119). On the photochemical grid, it gained 0.115 (0.089 to 0.136) and 0.133 (0.120 to 0.144), a result the recorded expectation had rated less likely than not. The gain held for each of the four gases at both precisions on both grids, and every interval excluded zero. It was largest for H₂O on the local-condensation grid at JWST precision (0.703 against 0.512) and for CH₄ on the photochemical grid at Tier-1 noise (0.828 against 0.630). Four checks run after the grids had been scored, none of which chose anything, left the gain in place (Table SE2). A bootstrap crossed over planets and the reused source models widened the intervals by 5-29 % and left every pooled and per-gas interval above zero; the gain was positive in every temperature, metallicity and C/O bin of the photochemical grid, with one bin, solar metallicity at JWST precision, whose interval reached zero. Redefining the grid truth over other pressure windows moved the gain by at most 0.017. Scoring the designs through the full conversion of Supplementary Section S4.1 instead of the mask-and-independent-noise shortcut, on 50 models per reduction, moved the gain by at most 0.008, the price of training with independent noise where the real conversion correlates neighbouring bins (Supplementary Section S8.3, Table SE1).

The price was false alarms, which the balanced credit already counts. On the photochemical grid, the false-present rate was 8.1 and 11.6 % at JWST precision and Tier-1 noise, against 5.5 and 3.0 % for the routing method. On the local-condensation grid, it was 17.3 % at both precisions, against 13.0 and 5.4 %. The local-condensation rate exceeded both the 15 % limit recorded beforehand and the 10 % the thresholds were set for. The simulated cap therefore did not transfer exactly to another code's chemistry. By gas, the rate reached 34 % for CH₄ on the local-condensation grid. The share of present calls that were right held up: 0.66 and 0.59 on the local-condensation grid (routing method 0.54 and 0.51) and 0.87 and 0.80 on the photochemical grid (0.85 and 0.80). At a prevalence of 10 %, these shares would be 0.28 and 0.22 on the local-condensation grid, and 0.46 and 0.33 on the photochemical grid. At low prevalence, a present call from any of these designs is therefore a reason to look again, not a detection (`results/round3/round3_real.txt`). NH₃ stayed weak, at 0.550 on the photochemical grid at JWST precision. At the routing method's own false-present rate, with the ensemble's threshold moved per gas to match it, the ensemble's recall of present labels was higher in all 16 gas-grid-precision cases, pooled 0.55 against 0.27 and 0.22 against 0.10 on the local-condensation grid and 0.55 against 0.35 and 0.29 against 0.14 on the photochemical grid (`results/round3/matched_fp_recall.txt`).

**Against this study's four-gas retrieval.** This study's four-gas retrieval scored below the matched ensemble at both precisions, against the recorded expectation. The result illustrates how model misspecification compromises a more expensive method. It does not show that classification outperforms retrieval, because the retrieval's four-gas model is inadequately specified for the photochemical grid. A nested-sampling retrieval with the model of Supplementary Section S3.1 (four free gases in H₂/He, the radius fixed and CO off; `grid_retrieval.py`) was run on 90 spectra drawn at random from the photochemical grid. The spectra passed through each reduction's mask and carried the noise draws the designs saw. The retrieval was expected to score above the matched ensemble at JWST precision and level with it at Tier-1 noise (Table SC1, row Y7). Instead it scored below it at both. It fell short by 0.197 (0.128 to 0.269) at JWST precision, on the 77 spectra that finished within three hours, and by 0.095 (0.039 to 0.150) at Tier-1 noise. The first run carried an error that worked against the retrieval: its temperature prior was centred on the grid model's own temperature, not on the catalogue temperature to which each spectrum had been rescaled. A rerun with the prior centred correctly did not help (row Y8). It scored 0.540 against 0.777 on 89 spectra at JWST precision and 0.523 against 0.649 at Tier-1 noise. These were differences of 0.236 (0.165 to 0.305) and 0.126 (0.065 to 0.186). They read the retrieval at a posterior of 0.5, whereas the ensemble's thresholds were set for balanced credit under a false-present cap. Under three other readings of the same posteriors, at the ensemble's false-present rate, with the prior's head start removed, and with each method at its best per-gas threshold on these spectra, the ensemble's lead at JWST precision held at 0.16-0.25; at Tier-1 noise it was 0.07-0.15 depending on the operating point (Table SE3).

The retrieval's verdicts on these spectra were poorly determined: between the runs, 4 to 15 of each gas's verdicts flipped. The likely cause is a misfit. The grid's atmospheres carry other absorbers and mean molecular weights up to 15. A four-gas H₂/He model can match these only by misplacing abundance. The retrieval's false-present rate was 22-29 %, against 8-13 % for the ensemble. The comparison is therefore with this study's retrieval, not with retrievals of richer chemistry. The routing method also scored above the retrieval at JWST precision, by 0.060 and 0.099 in the two runs (the first interval reaching −0.010). At Tier-1 noise it scored level with the retrieval. The retrieval took a median of 22 to 143 minutes per spectrum.

**Table S13.** Designs on the three model grids through the real masks: balanced credit, with the credit on present labels and the false-present rate in parentheses. Rainout was the development grid; the others were scored once, after the design was frozen. Per-reduction is the design of the first round, with the published population.

| Grid, precision | Re-implemented classifier | AIRS-only input | Haze+deck-retrained design | Routing method | Per-reduction | Matched ensemble |
| :-- | --: | --: | --: | --: | --: | --: |
| Rainout, JWST | 0.583 (0.18, 0.01) | 0.644 (0.42, 0.10) | 0.660 (0.41, 0.07) | 0.643 (0.39, 0.07) | 0.664 (0.40, 0.06) | 0.765 (0.64, 0.11) |
| Rainout, Tier-1 | 0.533 (0.08, 0.00) | 0.572 (0.22, 0.05) | 0.572 (0.19, 0.03) | 0.566 (0.18, 0.03) | 0.599 (0.25, 0.04) | 0.698 (0.51, 0.11) |
| Local condensation, JWST | 0.559 (0.16, 0.03) | 0.572 (0.34, 0.17) | 0.585 (0.33, 0.14) | 0.574 (0.31, 0.13) | 0.608 (0.35, 0.11) | 0.711 (0.60, 0.17) |
| Local condensation, Tier-1 | 0.524 (0.07, 0.01) | 0.528 (0.17, 0.08) | 0.535 (0.15, 0.06) | 0.531 (0.14, 0.05) | 0.547 (0.20, 0.08) | 0.636 (0.44, 0.17) |
| Photochemical, JWST | 0.607 (0.23, 0.01) | 0.658 (0.42, 0.07) | 0.682 (0.44, 0.06) | 0.658 (0.40, 0.06) | 0.696 (0.44, 0.04) | 0.773 (0.63, 0.08) |
| Photochemical, Tier-1 | 0.544 (0.10, 0.01) | 0.566 (0.21, 0.05) | 0.578 (0.21, 0.04) | 0.567 (0.18, 0.03) | 0.618 (0.29, 0.03) | 0.700 (0.52, 0.12) |

![Figure S6](figures/fig7_grids.png)

**Figure S6.** Balanced credit on the two held-out grids through the real masks, for the design families of Table S13, with 95 % bootstrap intervals over planets and the 0.5 of any fixed answer marked. (a) JWST precision. (b) Tier-1 noise.

**Stability.** Between seeds, the per-reduction design's vote moved by up to 2.5 of the 24 fourth-batch labels. Over three seeds of the whole matched ensemble, balanced credit moved by at most 0.011 on any grid. The scores of the fourth batch and of the 17 further real labels did not move. The real JWST score moved from 83 to 86 of 105 (`results/round3/round3_checks.txt`), narrowly more than the two labels the expectation allowed.

**What the verdict reads.** Training on correlated chemistry could make a verdict follow the other gases and not the molecule. Two checks tested this. The first was a band refit, with each gas's main bands removed from the input; it may relearn from other gases and bands. The second was a counterfactual, with the gas's opacity removed everywhere and its chemistry unchanged; it asks what the trained ensemble uses. Without the main bands, most of the score survived on the grids, so those bands were not all the matched ensemble used. At JWST precision the score was 0.736 of 0.765, 0.678 of 0.711 and 0.726 of 0.773.

Without the opacity, the verdict largely went (Table S14). Where a gas truly exceeded 10⁻⁴ on the photochemical grid, it was called present on 62.7 % of full spectra and on 11.4 % of spectra without its opacity. So 82 % of the present calls flipped to absent. The recorded expectation was that about 35 % would still be called present without the opacity, against the 11.4 % found. The labels could thus be largely predicted from other information on these grids. Yet on the photochemical grid the trained ensemble mostly read the molecule's own absorption, over more of the spectrum than its main bands. About a fifth of its present calls, and a quarter for H₂O and CO₂, rested on other gases. On the same spectra, the routing method fell from 0.354 to 0.020, and 95 % of its present calls flipped. Its own-absorption share was 0.334, against the ensemble's 0.513 (`results/round3/routing_counterfactual.txt`). This was measured on one grid without aerosols.

On truly absent labels, removing the gas's opacity lowered the false-present rate for every gas at both precisions (Table S14). At JWST precision, most of the ensemble's false-present calls on this grid therefore came from the gas's own absorption below the threshold, not from other gases. On the real labels, removing the main bands halved the credit on present labels (30.0 to 15.0 of 41; 15 verdicts lost, none gained) and left absent credit level (54.0 to 55.0 of 64). A recorded expectation also called for the false-present rate on labels outside a molecule's correlated range; this quantity was not computed.

**Table S14.** Share of truly present labels called present on the photochemical grid, with the full spectrum and with that gas's opacity removed, and the false-present rate on truly absent labels under the same two conditions (`results/round3/counterfactual.csv.gz`).

| Precision | Gas | Full spectrum | Opacity removed | Own absorption (95 % interval) | Present calls that flip | False-present, full spectrum | False-present, opacity removed |
| :-- | :-- | --: | --: | --: | --: | --: | --: |
| JWST | All four | 0.627 | 0.114 | 0.513 (0.473 to 0.553) | 82 % | – | – |
| JWST | CH₄ | 0.803 | 0.003 | 0.800 (0.710 to 0.861) | 100 % | 0.042 | 0.003 |
| JWST | H₂O | 0.582 | 0.159 | 0.423 (0.356 to 0.494) | 73 % | 0.215 | 0.077 |
| JWST | CO₂ | 0.682 | 0.152 | 0.529 (0.453 to 0.606) | 78 % | 0.127 | 0.007 |
| JWST | NH₃ | 0.161 | 0.020 | 0.141 (0.077 to 0.182) | 88 % | 0.061 | 0.030 |
| Tier-1 | All four | 0.516 | 0.096 | 0.420 (0.376 to 0.474) | 81 % | – | – |
| Tier-1 | CH₄ | 0.721 | 0.022 | 0.699 (0.651 to 0.743) | 97 % | 0.065 | 0.015 |
| Tier-1 | H₂O | 0.524 | 0.130 | 0.394 (0.309 to 0.487) | 75 % | 0.261 | 0.072 |
| Tier-1 | CO₂ | 0.391 | 0.107 | 0.284 (0.211 to 0.364) | 73 % | 0.155 | 0.021 |
| Tier-1 | NH₃ | 0.211 | 0.066 | 0.145 (0.119 to 0.166) | 69 % | 0.106 | 0.066 |

**On the real spectra.** These results are descriptive (Supplementary Section S8.1; Table S15). The matched ensemble was developed after the real labels were available, and no subset of those labels chosen after the scores were seen supports a headline claim. At Tier-1 noise through JWST coverage, that is, with the mission's noise but not its coverage, the matched ensemble scored 63.4 of 88 on the panel and the new planets, where calling every label absent scores 54. The routing method scored 57.9, so the gain was 5.6 (from unrounded scores; 0.7 to 10.7). The ensemble's interval also excluded zero against the re-implemented classifier (+7.6), the AIRS-only input (+6.3) and the haze+deck-retrained design (+5.4). The gain came from present labels, 17.3 of 34 against 7.2, at a cost in absent ones, 46.2 of 54 against 50.7. The lead did not depend on the committed label set: on the rule-consistent, judgement-free and uniform-rule sets it was 4.7-6.5, in present labels on every set (Table SE4). At JWST precision, it scored 35.0 of 41 against 29.5 on the labels outside the panel on which the routing method was built (+5.5; 0.5 to 10.5; `results/round3/round3_real_new.txt`). This split was drawn after these scores were seen and is reported as description only. It leaves out the panel because the panel is where that method was developed. Both lower bounds were close to zero, and a few further labels could move either below it. On the 23 panel planets the difference was −3.0 (−10.0 to 4.5), and over all 105 labels it was +2.5 (−6.5 to 11.5).

The gain in present credit cost more absent credit than the expectation allowed. Across all labels at JWST precision, the present credit rose from 22.5 to 30.0 of 41. The absent credit fell from 59.0 to 54.0 of 64, more than the three labels the expectation allowed. The same held at Tier-1 noise, where the absent credit fell by 4.5. Five further planets had published free-chemistry labels but no public spectrum (HATS-75 b, TOI-5293 A b, WASP-178 b, HD 106315 c and V1298 Tau e). Their spectra are not public; they were requested from their authors and were not available for this study.

The largest difference was on methane. At JWST precision, the matched ensemble called CH₄ present on six of the eight methane reductions. It missed GJ 1214 b, the CO₂-dominated case, and sat just below its threshold on TOI-732 c (0.68 against 0.69). At Tier-1 noise it found methane on 4.7 of the eight on average over the draws, where every other design found at most 1.7. WASP-39 b's two scored labels were right at JWST precision and in 96 and 100 % of the Tier-1 draws.

The ensemble got ten absent labels wrong at JWST precision. For CO₂, they were those of TOI-421 b, HAT-P-18 b, HD 189733 b, WASP-96 b and HIP 67522 b. For CH₄, they were those of HAT-P-18 b, whose host is spotted, and L 98-59 d, whose spectrum is H₂S and SO₂; these are two of the 22 absent CH₄ labels. For H₂O, they were those of K2-18 b (Hu) and TOI-5205 b. For NH₃, it was that of TOI-5205 b, whose spectrum its source paper finds heavily contaminated by its star. Some of those published abundances lie just below the threshold, such as WASP-96 b's CO₂ at 10⁻⁴·⁶⁵ and HAT-P-18 b's at 10⁻⁴·¹⁹. A feature can therefore be real on a label scored absent.

**Table S15.** Real labels, scored 1 if right, one half if split or withheld and 0 if wrong (the last rows are totals before rounding). The column for calling every label absent is the number of absent labels in each set (38 on the panel, Supplementary Section S4.2; 16 in the fourth batch, Table S10; 10 among the 17 further labels, Table SC1, row K3). The verdicts of the matched ensemble have no split. None of these scores was used to choose a design, and all the labels had been seen. The 17 further labels of 12 planets are HST and JWST spectra of planets outside the panel and the fourth batch (`results/independent_test/`).

| Labels | Precision | Number | Every label absent | Re-implemented classifier | AIRS-only input | Haze+deck-retrained design | Routing method | Matched ensemble |
| :-- | :-- | --: | --: | --: | --: | --: | --: | --: |
| Panel, 23 planets | JWST | 64 | 38.0 | 43.5 | 50.0 | 50.5 | 52.0 | 49.0 |
| Fourth batch, 12 planets | JWST | 24 | 16.0 | 16.0 | 15.5 | 16.5 | 16.0 | 19.0 |
| 17 further labels, 12 planets | JWST | 17 | 10.0 | 15.5 | 11.0 | 16.0 | 13.5 | 16.0 |
| All | JWST | 105 | 64.0 | 75.0 | 76.5 | 83.0 | 81.5 | 84.0 |
| Panel, 23 planets | Tier-1 | 64 | 38.0 | 39.6 | 41.4 | 41.6 | 41.9 | 46.6 |
| Fourth batch, 12 planets | Tier-1 | 24 | 16.0 | 16.2 | 15.7 | 16.4 | 15.9 | 16.9 |
| Panel and fourth batch | Tier-1 | 88 | 54.0 | 55.8 | 57.1 | 58.0 | 57.9 | 63.4 |

**At Ariel's coverage.** At full coverage and Tier-1 noise (Table S16) the same recipe scored above the re-implemented classifier on POP-I. POP-I was not used to select the design. It shares the training forward model, however, and the column-filling haze lies within the training population, so this is not a test under shift. The confined hazes are the nearest to one. Clean accuracy was expected to fall to 72-78 %, because POP-I draws gases independently with an upper bound of 10⁻², unlike the correlated population. It was 84.2 %, and recall rose from 64 to 81 %. Table S16 reports the re-implemented classifier as the mean over its four learners; its majority vote, the operational rule of Supplementary Section S1.1, is within 2 points of that mean in six of the seven cases and 2.0 points below it under the confined haze, so the mean is representative of the operational rule (`results/round3/ariel_majority.txt`). Over ten noise draws at 60 % slots (Table S16; Table SC1, row Y5), the ensemble had no methane gain on clean spectra, although a single draw had suggested one (13 against 20). It lost fewer H₂O targets than the re-implemented classifier in every column, and more CH₄ targets under the confined haze and the high deck. A population muted threefold remained costly: the methane loss was not repaired, and the water loss only in part.

The gain also held at Ariel's configuration on the grids of other codes. Read through all 104 bins at Tier-1 noise, the ensemble reached a balanced credit of 0.690 on local condensation and 0.781 on the photochemical grid. The re-implemented classifier reached 0.573 and 0.660, so the gains were 0.116 (0.101 to 0.129) and 0.122 (0.106 to 0.134). The haze+deck-retrained design reached 0.577 and 0.663. The ensemble's false-present rates were 0.166 and 0.080.

**Table S16.** The matched ensemble at Ariel coverage on POP-I at Tier-1 noise, beside the re-implemented classifier and the haze+deck-retrained design. Accuracy (%, one noise draw, as Table SE8); targets lost at the 60 % selection, CH₄ of 359 / H₂O of 364, as the mean over ten noise draws. The last row classes each label by the clean-spectrum posterior, so it ignores information a departure removes.

| | Clean | Haze 3 × 10⁷ | Confined haze | Deck 10² Pa | Spots 20 % | Noise × 2 | Muted × 3 |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Accuracy, re-implemented classifier | 81.2 | 63.5 | 67.1 | 71.4 | 70.4 | 71.9 | 67.7 |
| Accuracy, haze+deck-retrained design | 80.2 | 73.6 | 75.4 | 74.6 | 76.1 | 71.7 | 67.7 |
| Accuracy, matched ensemble | 84.2 | 80.5 | 79.3 | 79.1 | 80.1 | 79.1 | 74.6 |
| Recall, matched ensemble (%) | 81.3 | 59.2 | 60.6 | 59.3 | 67.8 | 70.5 | 55.3 |
| Targets lost, re-implemented classifier | 15.4 / 47.3 | 35.1 / 89.7 | 17.5 / 88.1 | 28.0 / 82.0 | 32.6 / 78.4 | 37.3 / 78.5 | 54.9 / 94.0 |
| Targets lost, matched ensemble | 16.2 / 30.9 | 15.8 / 47.3 | 25.9 / 66.0 | 33.5 / 68.5 | 25.1 / 51.4 | 32.8 / 56.1 | 49.9 / 74.4 |
| Errors on labels resolved / unresolved on the clean spectrum, matched ensemble | 114 / 490 | 202 / 544 | 222 / 570 | 236 / 561 | 193 / 567 | 239 / 561 | 355 / 614 |

**The label categories again.** Under every departure, most of the errors the matched ensemble removed lay on labels resolved on the clean spectrum (59-73 %), by the clean-spectrum posterior of Supplementary Section S3.2. On clean spectra, by contrast, most lay on unresolved labels (72 of 112). For comparison, the re-implemented classifier made 154 errors on confidently recoverable labels and 562 on unresolved labels on clean spectra. Under the column-filling haze, the re-implemented classifier made 675 errors on labels resolved on the clean spectrum and 719 on labels unresolved there (mean over the four learners, summed over molecules). The haze+deck-retrained design made 360 and 648, and the matched ensemble 202 and 544. The ensemble's errors on labels unresolved on the clean spectrum stayed at 490 or above in every case. This was below the re-implemented classifier's count but about twice the roughly 250 the retrieval makes on those labels. A better learner leans the right way more often on an unresolved label, as the retrieval does on 81-86 % of them (Supplementary Section S3.3), but the label stays unresolved. These counts ignore information a departure removes, so they do not show that an error made under a departure could have been avoided. The 372 errors counted under threefold noise on labels resolved on the clean spectrum (`results/round3/round3_ariel.txt`; not in Table S16) lie on labels resolved at the nominal noise. Many of those labels are not resolved at threefold noise.

**Recognising its own unreliable verdicts.** The ensemble's probability ranked labels well. Over all gases, its AUROC was 0.75-0.79 on local condensation and 0.87-0.91 on the photochemical grid. On the 105 real labels at JWST precision, it was 0.89. Whether a decline rule adds to that has to be measured within a gas. A cut pooled over gases keeps more of the gases the design reads best. That raises the score with no gain in recognition. Pooled, the margin rule, which is the distance of the probability from 0.5, appeared to add 0.075 to 0.117, mostly from this mix. The within-gas test kept 70 % of labels within each gas and averaged balanced credit over the gases. At JWST precision and Tier-1 noise, the margin rule then added 0.038 and 0.016 on rainout, 0.012 and 0.007 on local condensation and 0.045 and 0.035 on the photochemical grid. The spread of the five networks added 0.007 to 0.035, and the three distance rules −0.019 to +0.008. The candidate recorded beforehand, the distance from the molecule's threshold, did worse. The margin rule was therefore preferred after these grids had been seen (`results/round3/round3_rules.txt`, `round3_margin_within.txt`). A variant stratified by call within each gas added 0.044 to 0.078 on the three grids but did not help on the real labels. It was chosen after the grids had been seen, so this result is post hoc (Supplementary Section S8.4).

**Against the existing rules.** The gain from declining was not separated from that of the best existing rule. On the re-implemented classifier, the same two confidence rules lowered balanced credit by 0.012 to 0.037. The best rule there, the k-NN distance in every case, added 0.006 to 0.033. The ensemble's best-rule gain minus the classifier's was −0.002 to +0.026. Its interval excluded zero in two of six cases (rainout at JWST precision, 0.004 to 0.044; the photochemical grid at Tier-1 noise, 0.011 to 0.029).

What differs is the combination. Confidence rules that failed on the classifier worked on the ensemble, and its kept labels scored far higher. On the photochemical grid at JWST precision, the kept labels scored 0.768 averaged over gases, against 0.614 for the classifier with its best rule. This difference was almost entirely due to the better learner.

At Ariel's coverage, the margin rule ranked errors better under aerosols and spots than under extra noise and muting. Under aerosols and spots, it ranked errors at AUROC 0.70-0.78 (the classifier 0.64-0.78). The kept labels reached 89.4 % accuracy under the column-filling haze, against 72.8 %. Under extra noise and muting, its AUROC fell to 0.62-0.67, below the classifier's 0.67-0.70, with H₂O at 0.49-0.56. Declining did not help selection, here or with the classifier's rules. Sending the 10 % least confident labels to the back of the queue lost more targets than not (Table SC1). The ensemble's distance from the threshold recognised unresolved labels on clean spectra about as well as the classifier (0.59-0.79; Table SC1, row Y4).

**On simulated Mission Candidate Sample targets under equilibrium chemistry.** The second population of Supplementary Section S3.3 tested whether the design removes errors on confidently recoverable labels. The matched ensemble was run unchanged, at Ariel's coverage and Tier-1 noise, over ten noise draws on the 200 retrieved planets. It made about half as many errors on confidently recoverable labels as the re-implemented classifier: 21.1 ± 2.6 against 43.3 ± 3.3 (one draw, difference 20.0; 9.0 to 30.0). On unresolved labels it made 58.1 ± 2.1 errors against 56.0 ± 2.4, about as many as the classifier. Over all 965 Mission Candidate Sample planets rendered with this chemistry (200 of them retrieved), its balanced credit was 0.883, 0.853, 0.731 and 0.920 for CH₄, H₂O, CO₂ and NH₃, against 0.839, 0.752, 0.547 and 0.660. These expectations were recorded beforehand. Its training population shares FastChem with this test, which flatters it. The atmospheres are also clear. The false-present rate reached 23 % for CH₄ and 25 % for H₂O (the classifier 29 and 18 %), above the 15 % expected. CO₂ accuracy fell from 97.0 to 92.2 % on a label present on 2 % of planets (`results/identifiability_mcs_ensemble.txt`).

**Where the gain comes from.** The candidate that came second in the selection, a four-learner vote on the broad population with balanced classes (Supplementary Section S8.1), was scored on the held-out grids after they had been seen, so this comparison is post hoc (`checks/ablation_vote.py`). Frozen and unchanged, it scored 0.691 and 0.608 on the local-condensation grid and 0.793 and 0.682 on the photochemical grid, between the routing method and the ensemble in three of the four cases and above the ensemble at JWST precision on the photochemical grid (−0.020; −0.047 to +0.002); the ensemble led by 0.019 (−0.006 to 0.039), 0.028 and 0.018 elsewhere, at false-present rates of 8-17 % against the vote's 11-22 %. Most of the gain over the routing method therefore lies in what the two candidates share: training on each spectrum's measured bins at its real errors, a broad training population and calibrated thresholds. The network ensemble and the correlated chemistry add about 0.02 and a lower false-present rate. Of the intermediate steps, the per-reduction design gained 0.016 to 0.050 over the routing method on the three grids (Table S13). This was a real but small gain, and it led to changing the population. On the 17 further real labels, the matched ensemble scored the same as the haze+deck-retrained design (Table S15). Those labels therefore did not separate the better designs (Supplementary Section S8.4).

### S8.3 Checks on the grid scores, the retrieval comparison and the label sets (from old Appendix E)

These checks were run after the held-out grids had been scored. Supplementary Section S8.2 summarises them.

**The grid scores through the full conversion.** The model grids are scored through a simplified operator: each reduction's coverage mask, with independent Gaussian noise added per bin at the reduction's per-bin error (Supplementary Section S8.1). To test whether the designs' scores hold under the real conversion of Supplementary Section S4.1, 50 source models per reduction and grid, drawn with a fixed seed, were passed through it: the model spectrum, on its own wavelength grid, was averaged over each native JWST point's interval for every mode of the reduction; Gaussian noise was drawn per point at that point's published error; the modes were aligned by the fitted offsets and combined by overlap-weighted inverse-variance binning onto the 104 bins; and bins with coverage below one half were filled flat, as for the real spectra. For Tier-1 noise the Tier-1 σ was then added per bin. Twenty draws were made per model at each precision, and the same models were scored through the shortcut operator on the same draws. The matched ensemble was refitted for each reduction with the seeds of Supplementary Section S8.1, which reproduces its stored votes, and the routing method and the re-implemented classifier were scored as in Table S13. The full operator reproduces the stored mask in every draw and the stored per-bin errors. Under it, neighbouring measured bins carry correlated noise, with a median lag-1 correlation of 0.12 across the 38 reductions and values above 0.3 on 11 of them (0.56 on WASP-39 b); the two sources are JWST points that straddle bin edges and the fitted offsets, which act as common-mode noise and raise the noise above the propagated error on the multi-mode reductions. Table SE1 gives the scores. The ensemble lost 0.003-0.009 of balanced credit, the other designs moved by less than 0.005, and the ensemble's gain over the routing method changed by at most 0.008, with every interval still excluding zero (`checks/grid_full_operator.py`; `results/round3/grid_full_operator.txt`).

**Table SE1.** Balanced credit on 50 source models per reduction of the two held-out grids, through the shortcut operator (mask and independent per-bin noise) and the full conversion of Supplementary Section S4.1, with the ensemble's gain over the routing method under each and its change (95 % bootstrap over planets). The subset's point values differ from Table S13's only through the subset.

| Grid, precision | Operator | Matched ensemble | Routing method | Re-implemented classifier | Ensemble minus routing | Change of the gain |
| :-- | :-- | --: | --: | --: | --: | --: |
| Local condensation, JWST | shortcut | 0.706 | 0.573 | 0.558 | 0.133 (0.104 to 0.154) | |
| | full | 0.697 | 0.572 | 0.558 | 0.125 (0.103 to 0.140) | −0.008 (−0.018 to 0.002) |
| Local condensation, Tier-1 | shortcut | 0.631 | 0.527 | 0.521 | 0.104 (0.088 to 0.119) | |
| | full | 0.625 | 0.528 | 0.521 | 0.096 (0.080 to 0.112) | −0.008 (−0.012 to −0.004) |
| Photochemical, JWST | shortcut | 0.771 | 0.653 | 0.604 | 0.117 (0.092 to 0.135) | |
| | full | 0.767 | 0.651 | 0.599 | 0.116 (0.094 to 0.131) | −0.002 (−0.007 to 0.004) |
| Photochemical, Tier-1 | shortcut | 0.694 | 0.565 | 0.542 | 0.129 (0.117 to 0.140) | |
| | full | 0.691 | 0.565 | 0.542 | 0.125 (0.114 to 0.136) | −0.004 (−0.008 to 0.000) |

**Table SE2.** Checks on the held-out grid gains, run after the grids had been scored (`checks/grid_crossed_bootstrap.py`, `checks/grid_truth_windows.py`). The ensemble-minus-routing gain in balanced credit with 95 % intervals over planets and crossed over planets and source models; the gain within bins of the photochemical grid's source-model parameters at JWST precision; and the gain under other definitions of grid truth.

| Check | Local, JWST | Local, Tier-1 | Photochemical, JWST | Photochemical, Tier-1 |
| :-- | --: | --: | --: | --: |
| Gain, planet bootstrap | 0.137 (0.110 to 0.157) | 0.105 (0.089 to 0.118) | 0.115 (0.088 to 0.135) | 0.133 (0.120 to 0.144) |
| Gain, crossed bootstrap | 0.137 (0.108 to 0.157) | 0.105 (0.088 to 0.121) | 0.115 (0.085 to 0.138) | 0.133 (0.117 to 0.148) |
| Per-gas crossed intervals reaching zero | 0 of 4 | 0 of 4 | 0 of 4 (lowest CH₄ 0.005 to 0.120) | 0 of 4 |
| Truth over 1-10³ Pa | 0.149 | 0.109 | 0.118 | 0.135 |
| Truth over 10²-10⁵ Pa | 0.120 | 0.097 | 0.112 | 0.130 |
| Truth as log-mean over 10-10⁴ Pa | 0.140 | 0.113 | 0.117 | 0.134 |

| Photochemical grid, JWST precision, by source-model bin | Gain (crossed interval) |
| :-- | --: |
| Temperature 250-550 K / 700-1,000 K / 1,150-2,050 K | 0.116 (0.083 to 0.144) / 0.059 (0.013 to 0.104) / 0.103 (0.065 to 0.136) |
| Metallicity 1 / 10 / 100-1,000 × solar | 0.042 (−0.038 to 0.102) / 0.112 (0.064 to 0.155) / 0.137 (0.114 to 0.158) |
| C/O below 0.55 / 0.55 / above 0.55 | 0.113 (0.073 to 0.149) / 0.115 (0.083 to 0.141) / 0.115 (0.074 to 0.149) |

**Table SE3.** The matched ensemble against the four-gas retrieval on the photochemical-grid spectra of Supplementary Section S8.2 (rerun with the corrected prior; 89 spectra at JWST precision, 90 at Tier-1 noise) under four operating points (`checks/retrieval_operating_point.py`). Ensemble minus retrieval in balanced credit, with 95 % intervals over planets; the last row averages the credit over gases, since the thresholds are per gas.

| Operating point | JWST precision | Tier-1 noise |
| :-- | --: | --: |
| Retrieval at a posterior of 0.5, ensemble at its thresholds (Supplementary Section S8.2) | 0.236 (0.165 to 0.305) | 0.126 (0.065 to 0.186) |
| Retrieval's threshold moved per gas to the ensemble's false-present rate | 0.245 (0.168 to 0.301) | 0.154 (0.024 to 0.205) |
| Retrieval with the prior's head start removed (Bayes factor above one) | 0.214 (0.140 to 0.281) | 0.067 (0.006 to 0.134) |
| Each method at its best per-gas threshold on these spectra, averaged over gases | 0.159 (0.093 to 0.224) | 0.081 (0.023 to 0.150) |

Matching the false-present rate widened the gap because the retrieval put a posterior above 0.99 on 27-73 % of truly absent H₂O labels, so reaching the ensemble's rate cost it most of its recall.

**Table SE4.** The matched ensemble's lead over the routing method on the real labels at Tier-1 noise under four label sets (`checks/real_label_rules.py`): the committed set; the panel's 65-label rule-consistent set and 59-label judgement-free set (Supplementary Sections S4.3 and S5.3), each with the fourth batch; one rule applied across the panel, the fourth batch and the 17 further labels, under which any printed free-chemistry variant crossing 10⁻⁴ leaves the label unscored; and that rule with limits above 10⁻⁴ treated as uninformative. Lead with 95 % interval over planets, and the two designs' credit on present and on absent labels.

| Label set | Labels | Lead | Present credit, ensemble / routing | Absent credit, ensemble / routing |
| :-- | --: | --: | --: | --: |
| Committed | 88 | 5.6 (0.7 to 10.7) | 17.3 / 7.1 of 34 | 46.2 / 50.7 of 54 |
| Rule-consistent panel + fourth batch | 87 | 6.0 (0.9 to 11.1) | 17.3 / 7.1 of 34 | 45.8 / 50.0 of 53 |
| Judgement-free panel + fourth batch | 80 | 6.5 (1.6 to 11.5) | 15.3 / 5.3 of 32 | 41.6 / 45.1 of 48 |
| One rule across all three batches | 67 | 5.6 (0.7 to 10.7) | 13.3 / 4.9 of 26 | 35.5 / 38.3 of 41 |
| The same, limits above 10⁻⁴ uninformative | 76 | 4.7 (0.0 to 9.7) | 13.3 / 4.9 of 26 | 43.4 / 47.0 of 50 |

### S8.4 The per-reduction design, the 17 further labels and a stratified margin rule (from old Appendices E and C)

**The per-reduction design, and a test on a further 17 labels.** The per-reduction design with the published population gained 0.021 and 0.033 over the routing method on the rainout grid at the two precisions, 0.034 and 0.016 on local condensation and 0.038 and 0.050 on the photochemical grid, a real but small gain that led to changing the population. A survey of further public spectra (`independent_data_survey.md`) found 17 labels on 12 planets outside the panel and the fourth batch, 11 of them water labels from HST WFC3 G141 at eight usable bins, all committed before any verdict on them (`results/independent_test/`). There the matched ensemble missed only V1298 Tau c's water in the HST reduction at JWST precision, but the haze+deck-retrained design scored the same (Table S15), so these labels did not separate the better designs.

**A stratified margin rule.** Part of the small gain had a simple cause: the calls on a gas's rarer answer sat near a probability of 0.5, so one cut declined most of them (on local condensation at JWST precision, 7 % of the CO₂ calls kept were present against 61 % of those declined), and accuracy rose while balanced credit fell. Keeping the most confident 70 % of present calls and, separately, of absent calls within each gas added 0.044 to 0.078 on the three grids, more than the unstratified rule in all six cases. Treated the same way, the classifier's best rule added 0.003 to 0.033, and the difference, +0.034 to +0.055, had an interval above zero in five of six cases (the sixth, the photochemical grid at JWST precision, −0.007 to +0.055). This rule was chosen after the grids had been seen, so these figures are post hoc. On the real labels, which played no part in choosing it, it did not help: balanced credit went from 0.788 to 0.754 at JWST precision (−0.034; −0.078 to +0.025) and from 0.682 to 0.643 at Tier-1 noise (−0.038; −0.072 to +0.007), on 105 and 88 labels. Its gain is therefore supported on model grids only, and it needs a prospective test (`results/round3/round3_margin_stratified.txt`, `round3_margin_stratified_real.txt`).

## S9. A second classifier (old Appendix B)

A gradient-boosted classifier [@122] for the carbon-to-oxygen ratio (C/O > 1) [@123; @124] was trained on 18,040 atmospheres with equilibrium chemistry from FastChem [@111; @112] at the Tier-3 layout of the mission's radiometric model [@62], and reached 96.1 % on its own test sets. HCN and C₂H₂ are abundant in carbon-rich atmospheres above about 800 K but were absent from its training grid, as from the Ariel Data Challenge grid [@6]. They lowered its accuracy on carbon-rich planets from 97.6 to 48.9 % while it stayed confident. Retraining with the absorbers restored 96.1 %, and distance scores ranked these errors well (AUROC 0.90-0.91). Haze at 3 × 10⁷ m⁻³ cost it only 5.1 points. At the same Tier-3 binning, one classifier was robust to omitted absorbers and fragile to haze, and the other the reverse. The stress test of one Ariel classifier did not predict the other's.

## S10. Recorded expectations, audit records, and what was fixed before what

### S10.1 Which runs had recorded expectations (old Section 2.9)

This subsection records which tests had their expected outcomes recorded before they were run. The expectations were recorded by the author before each run, in timestamped public commits to the project repository. This is not a registration with an independent registry. Expectations were recorded before their runs for the following: the external test, the identifiability measurements, the label categories of the errors, the diagnostics, the mixed-population test, the per-reduction thresholds of the amplitude flag, the independent test, the confined hazes and each step of the matched ensemble of Supplementary Section S8.1 (rows I1-Z4, AB1-AB6 and AD1-AD8). Rows AA1-AA3 were written after a look at the grids.

Table SC1 lists the expectations with their outcomes, including those not met or never run. Table SC4 records what was fixed before what on the real panel. Earlier expectations for the stress test, and the panel's per-planet expected verdicts, remain in the repository. The muting census, the retrained designs, the routers and the retrieval's two convergence checks (a second seed and 400 live points) had no prior expectation.

### S10.2 The recorded expectations and their outcomes (from old Appendix C)

**Table SC1.** Expectations recorded in the repository before their runs, with outcomes. The expectations are worded here in the terms of this revision (see the note on terminology at the head of this supplement); their wording as recorded is in `REVISION_EXPECTATIONS.md`. Dates: 16 October 2026 for rows A, P, B and C; 24 October for M, after a pilot on 124 planets; 30 October for F and G, after all three batches, and for H, before any fourth-batch label; 30 and 31 October for I to Z, the designs of Supplementary Section S8.1, except Y8, written on 2 November after the first retrieval run; 31 October for AA, written after a look at the grids and so post hoc; 1 November for AB, on the second population; 4 November for AD, AE and AF, written before the runs, AD5 after the grids had been scored (`REVISION_EXPECTATIONS.md`). The panel's per-planet verdicts and two expectations for runs not reported are omitted. "In part" means met for some molecules, planets or clauses. Each outcome is given as read when tested; a value changed by the audit follows in parentheses, marked "after the corrections".

| | Expectation | Outcome |
| :-- | :-- | :-- |
| A1 | WASP-39 b at JWST precision: all four learners report H₂O present, CH₄ and NH₃ absent at 10⁻⁴; CO₂ split | In part: H₂O three of four; CH₄ and NH₃ met; CO₂ absent at 10⁻⁴, split at 10⁻⁵ |
| A2 | WASP-39 b under Tier-1 noise: H₂O detected in > 80 % of draws, CH₄ and NH₃ in < 20 %, CO₂ in 30-70 % | In part: H₂O 58 % (two learners of four reach 80 %); CH₄ and NH₃ met; CO₂ 7 % |
| A3 | The real optical points push at least one all-input learner to call H₂O absent, and the no-optical variant does not | In part: not met at 10⁻⁴ (the MLP's absent verdict appears with every input); met at 10⁻³ and in the Tier-1 frequencies (58 against 86 %) |
| A4 | The band metric agrees with the re-implemented classifier on H₂O (present) and CH₄ (absent) | Met |
| A5 | H₂O and CH₄ verdicts the same for every reduction; CO₂ not | Met |
| A6 | The round trip changes no verdict and moves the mean learner probability by < 0.05 | In part: verdicts met; the MLP's H₂O score moved by 0.21 |
| A7 | Masking the bins of SO₂, CO, Na and K changes no verdict at JWST precision | Met |
| P1 | Panel: ≥ 75 % of scored labels right | In part: not met with all inputs (65 % of scored labels on the first batch, 71 % on all 26 reductions; 69 % with a split counted as half); met with the AIRS channels alone (79 and 80 %) (after the corrections, 64 %, 71 % and 68 % with all inputs; 76 and 78 % with the AIRS channels alone) |
| P2 | CH₄ positives scored worse than CH₄ negatives, and every missed positive recovered by the no-optical or AIRS-only variant | In part: on the first batch five of six recovered by AIRS-only, the sixth split (six of eight on all 26 reductions); no-optical recovers none (after the corrections, AIRS-only recovers all six on the first batch and seven of eight on all 26 reductions) |
| P3 | The distance rules flag the three methane sub-Neptunes and not the hot giants | In part: five of eight reductions flagged, the other three at the 90th percentile; the giants not flagged (after the corrections, four of eight by k-NN distance, as TOI-732 c falls just below the threshold; still five by Mahalanobis and PCA) |
| P4 | HAT-P-18 b: removing the optical points changes at least one learner's verdict on at least one molecule | Met: the random forest's H₂O verdict moves from absent to present without the points |
| P5 | Under Tier-1 noise, present molecules detected in > 50 % of draws for the hot giants and < 50 % for at least one sub-Neptune | In part: met for the H₂O of WASP-39 b (58 %), WASP-17 b (69 %) and WASP-94A b (53 %) and for the sub-Neptunes' CH₄ (4-22 %; 4-23 % after the corrections); the other giants' present molecules 5-27 % |
| P6 | No NH₃ false positive on the panel | Met (after the corrections, still no NH₃ called present with all inputs, but the Felix reduction of TOI-270 d is split) |
| B1 | Δχ² and posterior agree, Spearman ≥ 0.7 | Met (0.80-0.89) |
| B2 | Unresolved fraction at the calibrated 0.95 level: 10-30 % (CH₄, CO₂), 20-40 % (H₂O, NH₃) | In part: not met for CH₄ (32 %), CO₂ (44 %) and H₂O (54 %); met for NH₃ (32 %). At the 0.84 level, for which no expectation was recorded, CH₄, CO₂ and H₂O fall inside the ranges and NH₃ (19 %) just below |
| B3 | The reference retrieval's accuracy is ≥ 8 points above the classifier's, so most of its clean errors lie on confidently recoverable labels | In part: 9-16 points; most clean errors on confidently recoverable labels not met (19-25 %) |
| B4 | Under haze ≥ 70 % of the classifier's errors on labels the departure-aware test resolves; under noise × 3 ≤ 30 %; spots between | In part: haze met for CH₄ (75 %) and CO₂ (70 %), not NH₃ (67 %) or H₂O (45 %); noise met for H₂O, CO₂ and NH₃, not CH₄ (41 %); spots between for all four. The introduced-error split (Table S7) is a post-hoc refinement (Supplementary Section S3.2) |
| B5 | The Δχ² contribution per channel and the input-variant test agree that the hazy planets' information sits in the AIRS bins | Not run |
| B6 | WASP-39 b at Tier-1 precision: H₂O and CH₄ labels confidently recoverable, CO₂ not | In part, read on the real spectrum (Supplementary Section S4.2): CH₄ confidently recoverable; H₂O confidently misclassified, p_true 0.0006; CO₂ placed confidently in the absent class, not unresolved |
| B7 | Tier-2 transit counts halve the unresolved fractions | Not run |
| C1 | Input disagreement or the optical-excess score has positive selective credit under haze and spots | Not met (−6.8 under haze, −4.0 under spots, at best); as a router the score recovers about half of the targets haze adds |
| C2 | Predicted posterior assurance separates errors on confidently recoverable labels from errors on unresolved labels with AUROC ≥ 0.75 | Not met (0.47-0.63 from bulk features; margin and learner-spread rules reach 0.71-0.77 for recognising unresolved labels on three molecules, a flag trained on spectrum and bulk features 0.69-0.74; Supplementary Section S7.2) |
| C3 | Classifier + diagnostic loses fewer than half the CH₄ targets the classifier loses under haze | Not met (26 against 38) |
| C4 | Neither candidate has positive credit under noise; predicted posterior assurance does, by abstaining | In part: no candidate had positive credit under noise, including predicted posterior assurance |
| C5 | The diagnostic fires on WASP-39 b if and only if A3 occurs, fires on HAT-P-18 b and K2-18 b, and not on WASP-166 b | In part: the optical-excess score fires on HAT-P-18 b and the Madhusudhan and Schmidt K2-18 b reductions, not on its Hu reduction, WASP-166 b or WASP-39 b |
| C6 | The ranking of strategies is stable across lost-target weights | Met trivially: at a fixed slot count, slots wasted equal targets lost plus a constant |
| M1 | Mixed population, fifth hazed, 20 % budget to the free-haze retrieval: the optical ordering raises CH₄ recall on hazed targets from < 15 % to > 70 % and halves the targets lost | Met (3 → 80 %; 29 → 13) |
| M2 | It beats the confidence rules by > 40 points of hazed recall and random by > 30 | Met (77 over the margin and learner-spread rules, 67 over the band metric; 63 over random) |
| M3 | The distance rules as routers come within 20 points of hazed recall; the optical-excess score is the most selective flag (≥ 99 % of hazed, ≤ 2 % of clean in its top 20 %) | In part: Mahalanobis within 16 points, PCA 22 and k-NN 26 (standard deviation of a difference about 6); selectivity 98 % of hazed (not ≥ 99 %) and 1 % of clean |
| M4 | Routing the clear-model retrieval is worse than no retrieval | Met (71 against 29 targets lost) |
| M5 | The free-haze retrieval of every planet loses at most the clean retrieval's targets + 5 | In part: met on the hazed planets (0 CH₄, 2 H₂O, as the clean retrieval); the clean planets are scored by the clean retrieval |
| F1 | Through each reduction's coverage at least seven of the ten giants beyond the prior stay flagged, and at least one of the four planets within 0.25 of the first threshold drops out | Met: eight of ten; TOI-421 b, WASP-52 b and the Holmberg reduction of TOI-270 d drop out |
| F2 | The panel score stays within 2 labels of the 53.5 of 66 of the first form | Met: 54.0 (after the corrections, 52.0 of 64, against 51.5 for the first form) |
| F3 | The 95 % interval against AIRS-only everywhere includes zero, and that against the re-implemented classifier excludes it | Met: −1.5 to 5.7, and 2.8 to 14.0 (after the corrections, −1.0 to 5.6, and 2.5 to 14.1) |
| G1 | Under each confined haze the all-input design loses more than the no-optical one, which loses more than the AIRS-only one | Met: 14.7, 1.3, 0.1; 14.1, 2.5, 0.2; 16.2, 6.7, 0.9 |
| G2 | The all-input loss is below the column-filling 17.7 points, and 5-15 at the weakest haze | Met: 14.7, 14.1 and 16.2 |
| G3 | The optical-excess score fires on fewer planets than under the column-filling haze, 40-95 % at the weakest | Met: 88, 76 and 97 % |
| G4 | The AIRS-only design stays within 2 points of its clean accuracy | Met: within 0.9 |
| G5 | The design retrained on the column-filling haze recovers at least half of the all-input loss under each | In part: 54, 48 and 38 % with the haze set; 61, 59 and 46 % with haze and decks |
| H1 | On the fourth batch, the frozen routing method scores above the re-implemented classifier at JWST precision | Not met: 16.0 against 16.0 of 24 |
| H2 | It is within two labels of the AIRS-only input and the haze+deck-retrained design | Met: +0.5 and −0.5 |
| H3 | The gain at Tier-1 noise is smaller than at JWST precision | Met trivially: −0.2 against 0.0 |
| H4 | At most one label goes from right to wrong | Not met: two (HATS-6 b's CH₄, TOI-5205 b's H₂O) |
| H5 | The amplitude flag fires on at least half of the new giants | Not met: two of nine |
| H6 | New methane-present labels on H₂-dominated planets are absent with all inputs and present with the AIRS-only input | In part: absent on all three; AIRS-only present on two, split on TOI-199 b |
| I1 | The per-reduction first form finds more present labels than the routing method on the 35 planets at JWST precision (read before the corrections) | Not met: 17.5 against 17.5 of 34 |
| I2 | It raises the fourth batch above 16.0 of 24, with no more false present calls | Met on the first seed (19.5); 17.0-19.5 over four seeds |
| I3 | Its AUROC at Tier-1 on the fourth batch exceeds the routing method's 0.60 | Met: 0.77 |
| I4 | At Ariel coverage, clean accuracy within 3 points of 81.2, and above it by 5 points under haze and above it when muted | Met: 79.8; 72.1 against 63.5; 67.8 against 67.7 |
| J1 | On the rainout grid, the per-reduction design above the routing method at JWST precision, interval excluding zero | Met: +0.020 (0.007 to 0.031) (after the corrections, +0.021, 0.008 to 0.032) |
| J2 | The same at Tier-1 | Met: +0.032 (0.024 to 0.041) (after the corrections, +0.033, 0.024 to 0.042) |
| J3 | Above the AIRS-only input and the haze+deck-retrained design at JWST precision | In part: above AIRS-only; +0.003 (−0.013 to 0.016) against the retrained design (after the corrections, +0.004, −0.013 to 0.016) |
| J4 | Its false-present rate no higher than the routing method's at JWST precision | Met: 0.054 against 0.067 (after the corrections, 0.056 against 0.069) |
| K1 | The per-reduction design above the routing method on the 17 further real labels | Met weakly: 14.0 against 13.5 |
| K2 | Balanced credit above 0.5 on the HST labels | Met: 0.75 |
| K3 | At least 4 of 7 present labels, at most 3 of 10 absent ones wrong | Met: 4, and none wrong |
| R1 | On rainout, the third-round design above 0.70 and 0.65, with false-present at most 0.15 | Met: 0.765 and 0.698; 0.107 and 0.109 |
| R2 | On local condensation it beats the routing method at both precisions, interval excluding zero | Met: +0.137 (0.110 to 0.156), +0.105 (0.089 to 0.119); false-present 0.173, above the 0.15 limit of R1 |
| R3 | On the photochemical grid it beats the routing method at Tier-1, interval excluding zero (rated less likely than not) | Met: +0.133 (0.120 to 0.144); +0.115 (0.089 to 0.136) at JWST precision |
| R4 | On real labels present credit rises without absent credit falling by more than three labels | Not met: present 22.5 to 30.0, absent 59.0 to 54.0 at JWST precision; 7.2 to 17.3, 50.7 to 46.2 at Tier-1 |
| S1 | Across seeds balanced credit moves by less than 0.01, and the real JWST score by at most 2 of 105 | Not met, narrowly: 0.011; 83 to 86 |
| S2 | With main bands removed a clear part of the score survives, more for H₂O and NH₃ than for CH₄ and CO₂, above 0.5 for most gases | In part: most of the score survives; the ordering holds for NH₃ and not generally |
| S3 | With a gas's opacity removed, about 0.35 of truly present labels are still called present, against 0.63; CH₄ and CO₂ lowest | Not met, in the design's favour: 0.114; NH₃ 0.020, CH₄ 0.003, CO₂ 0.152, H₂O 0.159 |
| U1 | At Ariel coverage clean accuracy of 72-78 %, with a smaller loss under haze than the published 63.5 % | In part: 84.2 %, above the range; 80.5 % under haze |
| V1 | The ensemble's probability: label AUROC above 0.85 on grids and 0.75 on real labels; error AUROC near 0.70; at least 5 points gained on the most confident 70 % | In part: 0.75-0.91 on held-out grids, 0.89 on real labels; 0.64-0.72; 5-8 points |
| W1 | Its gain over the re-implemented classifier is mostly errors on labels resolved on the clean spectrum, with such errors under haze less than half of 675 | In part: met under haze (202 and 544, against 675 and 719); on clean spectra 40 of the 112 errors removed lie on confidently recoverable labels |
| X1 | Its most confident 70 % score above the classifier with every existing rule at the same coverage, on both held-out grids at both precisions, with the interval against the best rule excluding zero | Met: +0.117 to +0.173, each interval excluding zero |
| X2 | Its gain from declining is smaller than its gain over the rules | Met: 0.010-0.039 against 0.117-0.173 |
| X3 | For H₂O declining adds under 0.02 | Not met, in its favour: 0.019-0.042 |
| X4 | The routing method's share of present calls lost with the opacity removed is at least the ensemble's 82 % | Met: 95 % at JWST precision; 90 % at Tier-1 |
| Y1 | The ensemble's own distance from the threshold is within 0.01 of the best rule applied to it, at 70 % coverage | Not met: the margin rule beats it by 0.065 to 0.078, pooled |
| Y2 | Declining to the back loses more targets than not, for both designs, and the ensemble loses fewer | Met: 50 and 65 against 13 and 34 on clean spectra; the classifier's margin rule 65 and 93 |
| Y3 | Error AUROC under each departure stays within 0.05 of its clean value | In part: 0.69-0.75 against 0.75; three cases just beyond |
| Y4 | AUROC for recognising unresolved labels within 0.05 of the classifier's | In part: 0.72, 0.66, 0.59, 0.79; CO₂ lower, H₂O higher |
| Y5 | Ten draws move selection by 3 to 5 targets, so the lead on clean spectra holds | In part: 2-8 targets; the H₂O lead holds, the CH₄ lead does not (16.2 against 15.4) |
| Y6 | Through all bins at Tier-1 noise, a gain of at least 0.05 over the classifier on both grids, smaller than through the masks | In part: +0.116 and +0.122, each interval excluding zero; not smaller on local condensation |
| Y7 | On the photochemical grid a retrieval's balanced credit exceeds the ensemble's at JWST precision and is about level at Tier-1 | Not met, the other way: the retrieval scores below the ensemble, 0.567 against 0.764 and 0.554 against 0.649 |
| Y8 | With the temperature prior centred on the catalogue temperature, the retrieval improves, stays below the ensemble at JWST precision with the interval excluding zero, and the gap shrinks at Tier-1 | In part: no improvement (0.540 and 0.523); at JWST precision +0.236 (0.165 to 0.305); at Tier-1 the gap grows to +0.126 |
| Z1 | The margin rule adds at least 0.05 on rainout at both precisions, more than the best rule adds to the classifier, the interval excluding zero | In part: met pooled (0.103 and 0.111); within each gas 0.038 and 0.016, the interval excluding zero at JWST precision only |
| Z2 | The same difference excludes zero on the held-out grids | In part: all four pooled; within each gas only the photochemical grid at Tier-1 noise |
| Z3 | Under each departure the margin's error AUROC stays within 0.05 of clean and above the classifier's | In part: aerosols and spots mostly; below the classifier under extra noise and muting |
| Z4 | Over ten draws the ensemble loses fewer H₂O targets on clean spectra, by more than the spread | Met: 30.9 against 47.3, standard deviation 4-5 |
| AA1 | A margin rule kept within each gas and each call adds more than the unstratified rule in at least four of six grid cases (post hoc) | Met: six of six, 0.044-0.078 against 0.007-0.045 |
| AA2 | Its difference from the classifier's best stratified rule has an interval above zero in at least four of six cases (post hoc) | Met: five of six, +0.034 to +0.055 |
| AA3 | It holds on spectra not used to choose it | Not met: on the real labels −0.034 and −0.038, intervals including zero |
| AB1 | On the second population the classifier's credit is at or above its POP-I range only for CO₂ and NH₃ | Met: accuracy 0.97 for both, 0.81 and 0.76 for CH₄ and H₂O |
| AB2 | The share of its errors on unresolved labels is below POP-I's, between 40 and 70 % | Met: 56 %, against 88 % on the same planets |
| AB3 | Its errors on confidently recoverable labels do not outnumber those on unresolved labels for CO₂ or NH₃ | Met: 2.0 against 3.5 and 3.5 against 3.5 |
| AB4 | The matched ensemble's errors on confidently recoverable labels are at least 30 % below the classifier's | Met: 21.1 against 43.3 over ten draws |
| AB5 | Its errors on unresolved labels are within 20 % of the classifier's | Met: 58.1 against 56.0 |
| AB6 | Balanced credit for CH₄ and H₂O at least 0.02 higher, false-present at or under 15 % for each gas | In part: +0.044 and +0.101; false-present 23 and 25 % |
| AD1 | A reference rule on the noisy realisations beats the classifier by 5-15 points on every gas; its excess error is under half of its error on CH₄, CO₂ and NH₃ | Met: 6.4-9.6 points; excess 38-48 % of the error |
| AD2 | A bootstrap crossed over planets and source models widens the gain intervals by 1.2-2; the four pooled gains still exclude zero; at most 3 of 16 per-gas intervals reach zero | In part: widened by 1.05-1.29; all four pooled and 16 of 16 per-gas intervals exclude zero |
| AD3 | On the photochemical grid the gain is positive in every temperature, metallicity and C/O bin at JWST precision | Met on point values; the solar-metallicity bin's crossed interval includes zero |
| AD4 | Other pressure windows or a log-mean flip at most 10 % of labels, mostly near 10⁻⁴; the gain moves at most 0.03; the ensemble stays above the retrieval | Met, except that only 55 % of the deeper window's flips on the ATMO grid lie within half a decade |
| AD5 | The four-learner vote candidate scores between routing and the ensemble, below the ensemble by at least 0.03 in 3 of 4 cases (post hoc) | Not met: between the two in 3 of 4; below by 0.018-0.028, above by 0.020 at JWST precision on the photochemical grid |
| AD6 | The classifier's majority vote at Ariel coverage is within 2 points of its mean single-learner accuracy | In part: within 2 points in 6 of 7; 2.02 below under the confined haze |
| AD7 | At the routing method's false-present rate the ensemble's recall is higher on both grids at both precisions | Met: 16 of 16 per-gas cases |
| AF1 | Retrieval against the ensemble at the ensemble's false-present rate and at each method's best threshold: the ensemble stays above at both precisions; the matched-rate gap is at least half the gap at p > 0.5 | In part: matched rate 0.245 and 0.154; best thresholds 0.159 and 0.081 averaged over gases, but the sign at Tier-1 depends on the pooling |
| AF2 | The ensemble's lead over the routing method at Tier-1 noise stays positive on the 65-label, 59-label and uniform-rule sets, its interval excluding zero on at most two | Met: 6.0, 6.5, 5.6 and 4.7, intervals excluding zero on three and touching zero on the fourth |
| AF3 | Class-conditional Δχ² thresholds bring the clean share of errors on confidently recoverable labels within 10 points of the posterior's for every gas; aerosol errors stay mostly on labels the test resolves, noise errors mostly not | In part: within 5-12 points (CH₄ 11.5); majority holds for CH₄ and NH₃, about half for H₂O and CO₂; noise clause met and stronger |
| AF4 | Clean-model and free-haze retrievals agree on at least 95 % of 108 labels; the oracle-assisted model choice changes the f = 20 % budget by at most one target | Met: 98 %; no draw changed |
| AE1 | The noisy reference rule under POP-I's own prior still beats the classifier on every gas, with an excess error within 10 points of the 38-48 % under POP-III's prior | Met: 6.4-9.6 points on every gas; excess 38-55 % |
| AD8 | Minimising over the full opposite abundance range lowers Δχ² by more than 0.1 on at most 10 % of labels and changes the verdict on at most 5 % | Met: more than 0.1 on 8.8 %, verdict changed on 0.8 % (3 of 400); 99 % of full-range optima lie at the boundary, so the gain comes from the nuisance search, not from moving the molecule |

### S10.3 What was fixed before what on the real panel (from old Appendix C)

**Table SC4.** What was fixed before what on the real panel, and what the later batches then showed (panel score against the re-implemented classifier: second batch of 19 labels, third batch of 7).

| Element | Fixed after | Later batches, gain over the re-implemented classifier |
| :-- | :-- | :-- |
| Labels of each batch | The literature survey or the published retrievals; committed before the verdicts for the first and third batches, with them for the second, after them for WASP-39 b (Supplementary Section S4.1) | Not applicable |
| Optical-excess score, input disagreement, clean thresholds | The simulated haze mechanism | Not applicable on their own; see the shape flag |
| Shape flag | The first batch's verdicts | +1.5 of 19; −0.5 of 7 |
| Haze and haze+deck training sets | The first batch's muting census | Haze+deck: +2.5 of 19; 0.0 of 7 |
| Muting-census routing | The second batch | 0.0 of 7 |
| Amplitude flag, first form, its statistic and lower cut; choice of the haze set | All three batches, with the flag's panel values seen | None |
| Amplitude flag, per-reduction thresholds (the rule) | All three batches; the rule committed before it was computed | None |
| The frozen rule, on the fourth batch | Rule, code and expectations committed before any of its labels or spectra | 0.0 of 24 |

### S10.4 The outcome of the recorded expectations (from old Section 4)

**The outcome of the recorded expectations.** Of the 104 expectations recorded before their runs (Table SC1), 51 were met as written, 36 in part and 15 not met, and two were never run. Several expectations about the matched ensemble erred in its favour: how much it reads from other gases, and its accuracy at Ariel's coverage. The misses include WASP-39 b's water at Tier-1 noise and the unresolved fractions at the 0.95 level for three of four molecules. They also include the selective credit of every candidate, the routing method's gain on new planets and the matched ensemble's fall in absent credit on real labels. Two results were not among the expectations, and each changed the study's conclusions. First, the scale of the Δχ² test differed by an order of magnitude from the posterior. Second, at their published compositions the real giants lie outside the simulator population in feature amplitude. Yet they lie inside it in every bulk parameter and, for seven of the ten, by all three distance rules.

## S11. Remaining limitations and scope

The paragraphs on limitations and scope of the first revision's Discussion follow. Those on the reference retrieval and the label categories are in Supplementary Section S3.5. The results on real spectra are descriptive throughout (Supplementary Sections S4.2 and S8.2).

### S11.1 Limitations of the departures and the simulations (from old Section 4)

**Limitations of the departures and the simulations.** The size of the column-filling haze used by the retrievals and the retrained designs depends on the model's top boundary. It also depends on an order-of-magnitude conversion to the observed opacity scale that holds at one pressure level (Supplementary Section S2.2). For 0.1 µm particles of density 10³ kg m⁻³ at 1,000 K, a haze of 3 × 10⁷ m⁻³ exceeds 1 % of the gas mass above about 0.05 Pa. Its upper layers are therefore not physical. The re-implemented classifier's failure and the flags' firing were re-measured under three confined hazes (Supplementary Section S2.3). A power-law aerosol was also tried as a wrong-family repair (Supplementary Section S7.2). The retrievals, the label categories of the errors and the budget, however, were not re-measured under confined hazes. On the model grids every design is scored through a simplified observation operator: each reduction's binary coverage mask with independent Gaussian noise at its per-bin errors (Supplementary Section S8.1), whereas the real inputs pass through overlap-weighted binning and fitted inter-mode offsets (Supplementary Section S4.1), which correlate neighbouring bins. All designs are scored through the same operator, and the gains were re-measured on a subset through the full conversion (Supplementary Section S8.2; Supplementary Section S8.3): they moved by at most 0.008.

The mixed-population test of the retrieval budget used one haze density and one particle size, with the fallback's forward model correct up to one parameter. At that density the optical-excess score flags every hazed planet, so matching the haze oracle is the expected outcome. At the weaker density it finds only 60 % of the hazed planets. There the no-retrieval routing recovers little of the loss, which is in H₂O (Supplementary Section S7.2). The budgeted retrieval at the weaker density or with mixed particle sizes is not reported. Nor is the free-haze fallback on spotted spectra, which the score sends to it.

The rules' clean decline rates are fixed by construction. In the held-out check of Supplementary Section S2.2 (20 splits), every rule's decline rate under every departure is reproduced within 0.5 points. The clean rates lie at 7.6-10.7 %. The single-departure selection simulation of Table SE9 is one noise draw. Over ten draws its rows move by 3-5 targets. Over the same ten draws the optical-excess score's routing recovers about half of the added loss, rather than the two thirds of Table SE9 (Supplementary Section S5.3). The selection ranks by a molecule's probability, as a proxy for the mission's selection by theme and signal-to-noise. It does not model observing costs, target priorities or follow-up opportunities. The payload noise model was checked against published bands for AIRS only. The size of the optical points' noise is therefore unchecked, and the mechanism of Supplementary Section S2.3 depends on it.

### S11.2 Limitations of the real panel and the routing method (from old Section 4)

**Limitations of the real panel and the routing method.** No stellar-contamination correction was applied beyond the source papers' own, and all five methane planets orbit M dwarfs (Supplementary Section S4.1). A stellar contribution to their short-wavelength shape therefore cannot be excluded. The simulated spot departure shows what 10-20 % coverage would cost, and the shape flag fires on two thirds of the spotted simulated planets. The real labels come from the literature, and ambiguous ones are not scored. Thirteen of the 104 cells carry a departure from the rule or a judgement call (Supplementary Section S4.1; Supplementary Section S4.3). For every panel planet, JWST covers the Ariel grid only in part. The flat fill itself makes the re-implemented classifier miss present labels (Supplementary Section S4.2). The conversion was validated only at near-complete coverage, and the mask control stands in at partial coverage. The flags' clean thresholds, set at Tier-1 noise, are also applied at JWST precision. There a spectrum carries much less noise than the flags saw in simulation. The eight methane reductions come from five planets, so the methane result is a pattern, not a rate. Two of the eight labels rest on detections at or below about 3σ.

The routing method was assembled on this panel, so its intervals are descriptive (Supplementary Section S5.1). Half credit for a split or withheld verdict is itself a scoring choice. The muting intervals cover the depth errors only, not the reduction, the mass, the temperature or the published composition behind each twin. Fifteen of the 24 present labels with a twin have published abundances above the training upper bound of 10⁻² (Table S2). Those labels may therefore be out of the classifier's reach by construction. The real-panel retrievals use the training prior and a fixed radius. They and the grid retrieval of Supplementary Section S8.2, whose verdicts moved between its two runs, are no test of what a richer retrieval could do. The independent batch is small, and five of its eight present labels fail the mask control. Many of its absent labels are also detections below the threshold. A classifier that reads real features is scored as wrong on those labels.

The amplitude flag assumes an H₂/He scale height, so high-metallicity or steam atmospheres read as muted for reasons other than aerosols. It also relies on catalogue masses. The Mission Candidate Sample lists HIP 67522 b at 186 Earth masses (−120/+338). That entry carries a mass flag, which the sample also carries on 13 % of its entries. The catalogue mass is an order of magnitude above the 13.8 ± 1.0 inferred from the planet's JWST transmission spectrum [@96]. The flag's lower cut has fired only there, at the wrong catalogue mass. It has fired on no real planet of the panel or the fourth batch at a correct mass. The sample also lists several panel planets with eclipse as the preferred method, so their Tier-1 transit counts are not what the mission would schedule. The corrections of Supplementary Section S8.1 were made after the independent test, were prompted by its failure and changed scores on the panel. It is therefore post hoc, and the corrected panel is a development set for everything designed after it.

### S11.3 Scope (from old Section 4)

**Scope.** The results concern the design as re-implemented, on the stated simulator, under two named populations. The prevalences hold under each stated population, forward model and prior; they are not information limits. The two populations give unresolved fractions of 32-54 % and 7-24 %, so the prevalence is chiefly a statement about the population's chemistry. The Mission Candidate Sample run used equilibrium chemistry and clear atmospheres on 200 planets. The correlated population of Supplementary Section S8.1, which lies between the two, was not retrieved. The experiments cover a selected collection of departures and do not show how far the classifier can be relied on outside that collection. The second classifier of Supplementary Section S9, built for a different objective, showed a nearly opposite departure profile. This limits any generalisation from one classifier to another.

## S12. The factorial decomposition in full

This section gives the full results of the 2⁴ factorial of the main text: every cell, every effect and the cells on the real labels. Each factor has the level of the re-implemented classifier (−) and that of the matched ensemble (+): the training population (P), the input and noise matching (I), the decision thresholds (T) and the architecture (A). The cells were trained on 3,809 spectra with three seeds each, and the scores are means over the seeds. The score is the mean over the four molecules of the per-molecule balanced credit. Intervals are 95 % intervals from a bootstrap crossed over planets and source models. The numbers are those of `results/factorial/factorial_effects.csv`, written by `checks/factorial_effects.py`.

**Table S17.** The sixteen cells of the factorial on the two held-out grids, ordered by their mean over the four cases, with the eight cells of the combined population trained on all 23,111 spectra (one seed) and the frozen designs scored by the same script on the same spectra. Columns five to eight are means over the four cases; the last two are the share of truly present labels called present and the false-present rate, pooled over the molecules.

| Cell (P I T A) or design | Local condensation, JWST | Local condensation, Tier-1 | Photochemical, JWST | Photochemical, Tier-1 | Mean | Present called present (%) | False-present rate (%) |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| P+ I+ T− A+ | 0.700 | 0.634 | 0.734 | 0.662 | 0.683 | 72 | 18 |
| P+ I+ T+ A+ | 0.706 | 0.627 | 0.729 | 0.650 | 0.678 | 57 | 14 |
| P+ I+ T− A− | 0.691 | 0.608 | 0.724 | 0.641 | 0.666 | 66 | 16 |
| P+ I+ T+ A− | 0.688 | 0.592 | 0.715 | 0.623 | 0.655 | 50 | 14 |
| P+ I− T− A+ | 0.657 | 0.610 | 0.703 | 0.643 | 0.653 | 71 | 26 |
| P+ I− T+ A+ | 0.662 | 0.608 | 0.701 | 0.641 | 0.653 | 54 | 19 |
| P+ I− T− A− | 0.648 | 0.592 | 0.686 | 0.624 | 0.638 | 65 | 21 |
| P+ I− T+ A− | 0.643 | 0.585 | 0.680 | 0.619 | 0.632 | 48 | 17 |
| P− I+ T+ A+ | 0.630 | 0.572 | 0.646 | 0.603 | 0.612 | 44 | 11 |
| P− I+ T+ A− | 0.616 | 0.558 | 0.648 | 0.588 | 0.603 | 41 | 11 |
| P− I+ T− A+ | 0.612 | 0.556 | 0.631 | 0.588 | 0.597 | 37 | 8 |
| P− I+ T− A− | 0.589 | 0.539 | 0.631 | 0.572 | 0.583 | 26 | 6 |
| P− I− T+ A− | 0.591 | 0.535 | 0.639 | 0.557 | 0.580 | 31 | 7 |
| P− I− T+ A+ | 0.583 | 0.537 | 0.605 | 0.548 | 0.568 | 21 | 4 |
| P− I− T− A− | 0.564 | 0.519 | 0.605 | 0.532 | 0.555 | 13 | 2 |
| P− I− T− A+ | 0.565 | 0.525 | 0.580 | 0.534 | 0.551 | 15 | 2 |
| P+ I− T− A−, all 23,111 spectra | 0.648 | 0.592 | 0.698 | 0.629 | 0.642 | 61 | 18 |
| P+ I− T− A+, all 23,111 spectra | 0.644 | 0.606 | 0.697 | 0.647 | 0.649 | 69 | 25 |
| P+ I− T+ A−, all 23,111 spectra | 0.650 | 0.589 | 0.670 | 0.619 | 0.632 | 41 | 15 |
| P+ I− T+ A+, all 23,111 spectra | 0.656 | 0.613 | 0.687 | 0.646 | 0.651 | 52 | 18 |
| P+ I+ T− A−, all 23,111 spectra | 0.691 | 0.607 | 0.730 | 0.644 | 0.668 | 65 | 15 |
| P+ I+ T− A+, all 23,111 spectra | 0.707 | 0.626 | 0.731 | 0.662 | 0.682 | 69 | 17 |
| P+ I+ T+ A−, all 23,111 spectra | 0.688 | 0.599 | 0.722 | 0.633 | 0.661 | 49 | 13 |
| P+ I+ T+ A+, all 23,111 spectra | 0.706 | 0.634 | 0.723 | 0.658 | 0.680 | 55 | 14 |
| Re-implemented classifier | 0.552 | 0.518 | 0.581 | 0.527 | 0.545 | 10 | 1 |
| Haze+deck-retrained design | 0.576 | 0.524 | 0.633 | 0.548 | 0.570 | 24 | 7 |
| Routing method | 0.575 | 0.527 | 0.625 | 0.546 | 0.568 | 21 | 7 |
| Four-learner vote, broad population | 0.651 | 0.582 | 0.691 | 0.615 | 0.635 | 54 | 18 |
| Matched ensemble (frozen) | 0.706 | 0.634 | 0.723 | 0.658 | 0.680 | 55 | 14 |

**Table S18.** All fifteen effects of the factorial on the mean of per-molecule balanced credit, and the paired differences between cells and designs, with 95 % crossed-bootstrap intervals. A main effect is the mean of the eight cells at the + level minus the mean of the eight at the − level; interactions are the corresponding contrasts.

| Effect or difference | Local condensation, JWST | Local condensation, Tier-1 | Photochemical, JWST | Photochemical, Tier-1 | Mean |
| :-- | :-- | :-- | :-- | :-- | --: |
| P | +0.081 (0.057 to 0.099) | +0.064 (0.049 to 0.075) | +0.086 (0.065 to 0.104) | +0.073 (0.059 to 0.085) | +0.076 |
| I | +0.040 (0.025 to 0.054) | +0.022 (0.014 to 0.031) | +0.033 (0.016 to 0.048) | +0.029 (0.019 to 0.038) | +0.031 |
| T | +0.012 (0.007 to 0.017) | +0.004 (−0.002 to 0.010) | +0.009 (0.004 to 0.013) | +0.004 (−0.001 to 0.009) | +0.007 |
| A | +0.011 (0.003 to 0.017) | +0.018 (0.013 to 0.022) | −0.000 (−0.008 to 0.008) | +0.014 (0.009 to 0.020) | +0.011 |
| P × I | +0.004 (−0.014 to 0.021) | −0.005 (−0.014 to 0.002) | +0.001 (−0.012 to 0.014) | −0.016 (−0.025 to −0.008) | −0.004 |
| P × T | −0.011 (−0.014 to −0.007) | −0.012 (−0.017 to −0.006) | −0.014 (−0.019 to −0.009) | −0.013 (−0.018 to −0.009) | −0.013 |
| P × A | +0.003 (−0.003 to 0.009) | +0.008 (0.005 to 0.011) | +0.015 (0.010 to 0.022) | +0.008 (0.004 to 0.012) | +0.009 |
| I × T | +0.000 (−0.003 to 0.004) | −0.001 (−0.002 to 0.002) | −0.004 (−0.007 to −0.001) | −0.004 (−0.006 to −0.001) | −0.002 |
| I × A | +0.005 (0.000 to 0.010) | +0.006 (0.002 to 0.008) | +0.005 (−0.001 to 0.011) | +0.006 (0.002 to 0.009) | +0.005 |
| T × A | +0.000 (−0.002 to 0.002) | +0.001 (−0.001 to 0.002) | −0.000 (−0.002 to 0.002) | −0.000 (−0.002 to 0.002) | −0.000 |
| P × I × T | +0.000 (−0.002 to 0.003) | −0.003 (−0.005 to −0.000) | +0.003 (−0.001 to 0.006) | −0.002 (−0.004 to 0.001) | −0.000 |
| P × I × A | −0.005 (−0.011 to −0.001) | −0.000 (−0.003 to 0.002) | −0.009 (−0.015 to −0.003) | −0.004 (−0.007 to −0.001) | −0.005 |
| P × T × A | +0.005 (0.003 to 0.007) | +0.003 (0.001 to 0.005) | +0.002 (0.000 to 0.004) | +0.003 (0.001 to 0.005) | +0.003 |
| I × T × A | −0.000 (−0.002 to 0.001) | +0.000 (−0.001 to 0.002) | +0.001 (−0.001 to 0.003) | +0.001 (−0.000 to 0.003) | +0.001 |
| P × I × T × A | −0.000 (−0.002 to 0.002) | +0.000 (−0.001 to 0.002) | −0.001 (−0.003 to 0.001) | −0.001 (−0.003 to 0.001) | −0.000 |
| All plus minus all minus | +0.143 (0.110 to 0.166) | +0.108 (0.091 to 0.122) | +0.125 (0.093 to 0.152) | +0.118 (0.099 to 0.136) | +0.123 |
| All plus minus the same cell with four learners | +0.018 (−0.001 to 0.032) | +0.035 (0.026 to 0.043) | +0.014 (0.002 to 0.024) | +0.027 (0.017 to 0.037) | +0.023 |
| All plus minus the frozen matched ensemble | +0.001 (−0.011 to 0.012) | −0.007 (−0.015 to 0.001) | +0.006 (−0.005 to 0.019) | −0.008 (−0.015 to −0.001) | −0.002 |
| Frozen ensemble minus the four-learner cell at full size | +0.017 (0.003 to 0.029) | +0.035 (0.022 to 0.046) | +0.000 (−0.015 to 0.013) | +0.024 (0.013 to 0.036) | +0.019 |
| Frozen ensemble minus the four-learner cell at full size, threshold 0.5 | +0.015 (0.000 to 0.026) | +0.027 (0.014 to 0.041) | −0.007 (−0.025 to 0.011) | +0.014 (0.001 to 0.027) | +0.012 |
| Frozen ensemble minus the haze+deck-retrained design | +0.130 (0.103 to 0.150) | +0.110 (0.093 to 0.123) | +0.089 (0.060 to 0.117) | +0.109 (0.088 to 0.129) | +0.110 |
| Frozen ensemble minus the four-learner vote, broad population | +0.054 (0.033 to 0.070) | +0.052 (0.034 to 0.068) | +0.031 (0.009 to 0.053) | +0.043 (0.025 to 0.060) | +0.045 |

**Table S19.** The effects of Table S18 on each molecule's balanced credit: the mean over the four cases, with the smallest and largest of the four in parentheses.

| Effect | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | :-- | :-- | :-- | :-- |
| P | +0.126 (0.074 to 0.173) | +0.039 (0.021 to 0.063) | +0.049 (0.034 to 0.069) | +0.089 (0.051 to 0.148) |
| I | +0.064 (0.047 to 0.093) | +0.030 (0.008 to 0.061) | +0.031 (0.015 to 0.045) | −0.002 (−0.012 to 0.009) |
| T | +0.005 (−0.006 to 0.015) | +0.008 (0.003 to 0.015) | +0.015 (0.010 to 0.024) | +0.000 (−0.003 to 0.007) |
| A | −0.001 (−0.028 to 0.016) | +0.021 (0.011 to 0.028) | +0.012 (0.007 to 0.016) | +0.011 (0.005 to 0.016) |
| P × I | −0.055 (−0.076 to −0.036) | +0.028 (0.009 to 0.054) | +0.016 (0.007 to 0.025) | −0.006 (−0.010 to −0.002) |
| P × T | −0.027 (−0.041 to −0.012) | −0.004 (−0.007 to −0.002) | −0.007 (−0.014 to −0.001) | −0.013 (−0.018 to −0.007) |
| P × A | +0.015 (0.007 to 0.029) | +0.006 (−0.006 to 0.022) | +0.005 (0.000 to 0.008) | +0.009 (0.005 to 0.016) |
| I × T | −0.006 (−0.007 to −0.003) | −0.004 (−0.011 to 0.004) | +0.002 (0.001 to 0.004) | −0.001 (−0.002 to 0.003) |
| I × A | +0.015 (0.009 to 0.021) | +0.005 (−0.003 to 0.012) | +0.005 (0.002 to 0.008) | −0.003 (−0.006 to 0.004) |
| T × A | +0.003 (−0.001 to 0.006) | +0.001 (−0.001 to 0.004) | −0.002 (−0.004 to 0.001) | −0.003 (−0.005 to −0.001) |
| P × I × T | +0.003 (−0.003 to 0.013) | −0.001 (−0.003 to 0.003) | −0.001 (−0.002 to −0.000) | −0.003 (−0.004 to −0.001) |
| P × I × A | −0.017 (−0.033 to −0.007) | +0.004 (−0.001 to 0.009) | −0.003 (−0.007 to −0.000) | −0.002 (−0.011 to 0.005) |
| P × T × A | +0.005 (0.002 to 0.008) | +0.006 (0.003 to 0.009) | −0.001 (−0.003 to 0.001) | +0.003 (0.000 to 0.008) |
| I × T × A | +0.001 (−0.001 to 0.002) | +0.003 (0.002 to 0.006) | −0.000 (−0.002 to 0.001) | −0.002 (−0.002 to −0.001) |
| P × I × T × A | −0.001 (−0.003 to 0.001) | −0.000 (−0.002 to 0.003) | +0.000 (−0.001 to 0.001) | −0.000 (−0.001 to 0.001) |

**Table S20.** The sixteen cells on the real labels, scored 1 if right, one half if split and 0 if wrong: 105 labels at JWST precision (41 present) and 88 with Tier-1 noise added (34 present; mean of the noise draws). Scores are means over three seeds. The paired differences from the haze+deck-retrained design and from calling every label absent have 95 % intervals from a bootstrap over planets. The frozen matched ensemble's scores are in Table S23. These results are descriptive: every label had been seen before the factorial was run.

| Cell (P I T A) | JWST: score of 105 | on present labels | minus haze+deck-retrained | minus all absent | Tier-1: score of 88 | on present labels | minus haze+deck-retrained | minus all absent |
| :-- | --: | --: | :-- | :-- | --: | --: | :-- | :-- |
| P− I− T− A− | 76.8 | 16.2 | −6.2 (−11.7 to −0.8) | +12.8 (5.7 to 20.2) | 56.7 | 4.2 | −1.4 (−3.4 to 0.7) | +2.7 (−0.5 to 6.0) |
| P− I− T− A+ | 72.7 | 13.0 | −10.3 (−17.5 to −3.5) | +8.7 (1.0 to 16.7) | 56.0 | 3.7 | −2.0 (−4.6 to 0.4) | +2.0 (−1.5 to 5.7) |
| P− I− T+ A− | 80.0 | 23.0 | −3.0 (−8.8 to 2.2) | +16.0 (6.3 to 25.7) | 58.8 | 8.3 | +0.8 (−1.2 to 2.5) | +4.8 (0.1 to 9.6) |
| P− I− T+ A+ | 73.0 | 15.3 | −10.0 (−18.0 to −3.0) | +9.0 (0.0 to 18.0) | 56.8 | 5.3 | −1.2 (−3.5 to 0.7) | +2.8 (−1.3 to 7.0) |
| P− I+ T− A− | 79.2 | 17.2 | −3.8 (−11.7 to 4.0) | +15.2 (7.8 to 22.8) | 59.6 | 8.0 | +1.5 (−0.8 to 3.7) | +5.6 (1.2 to 10.0) |
| P− I+ T− A+ | 81.0 | 18.3 | −2.0 (−11.2 to 7.0) | +17.0 (8.7 to 26.0) | 60.9 | 9.6 | +2.9 (−0.2 to 5.8) | +6.9 (1.9 to 12.1) |
| P− I+ T+ A− | 81.7 | 21.0 | −1.3 (−8.8 to 6.3) | +17.7 (9.3 to 26.7) | 61.5 | 11.5 | +3.5 (1.1 to 6.0) | +7.5 (1.9 to 13.2) |
| P− I+ T+ A+ | 83.0 | 20.7 | +0.0 (−8.7 to 8.5) | +19.0 (10.3 to 28.3) | 62.6 | 12.2 | +4.6 (1.3 to 8.0) | +8.6 (2.8 to 14.6) |
| P+ I− T− A− | 82.3 | 33.7 | −0.7 (−8.8 to 7.2) | +18.3 (4.2 to 32.2) | 64.4 | 25.0 | +6.3 (−2.5 to 14.5) | +10.4 (−1.1 to 21.2) |
| P+ I− T− A+ | 83.3 | 35.0 | +0.3 (−9.0 to 9.0) | +19.3 (4.3 to 33.7) | 64.3 | 25.3 | +6.3 (−2.9 to 14.7) | +10.3 (−1.5 to 21.5) |
| P+ I− T+ A− | 80.7 | 27.3 | −2.3 (−7.8 to 2.8) | +16.7 (5.0 to 28.3) | 60.6 | 15.9 | +2.6 (−1.8 to 6.8) | +6.6 (−1.0 to 14.2) |
| P+ I− T+ A+ | 81.0 | 31.0 | −2.0 (−9.0 to 4.7) | +17.0 (3.7 to 30.0) | 61.5 | 17.9 | +3.5 (−1.8 to 8.7) | +7.5 (−1.2 to 16.2) |
| P+ I+ T− A− | 87.7 | 33.8 | +4.7 (−3.7 to 12.7) | +23.7 (10.5 to 36.5) | 67.6 | 24.1 | +9.6 (1.4 to 17.1) | +13.6 (2.9 to 23.6) |
| P+ I+ T− A+ | 87.3 | 34.7 | +4.3 (−4.7 to 13.0) | +23.3 (9.7 to 36.7) | 68.0 | 25.5 | +9.9 (1.2 to 17.9) | +14.0 (2.9 to 24.4) |
| P+ I+ T+ A− | 84.7 | 27.3 | +1.7 (−5.3 to 9.2) | +20.7 (9.7 to 31.7) | 62.1 | 14.0 | +4.0 (0.5 to 7.7) | +8.1 (1.5 to 14.9) |
| P+ I+ T+ A+ | 86.7 | 31.7 | +3.7 (−4.8 to 11.8) | +22.7 (10.3 to 34.7) | 64.3 | 17.6 | +6.3 (1.5 to 11.1) | +10.3 (2.4 to 18.3) |
| Matched ensemble (frozen) |  |  | +1.0 (−9.0 to 11.0) | +20.0 (7.0 to 33.0) |  |  | +5.4 (0.4 to 10.4) | +9.4 (1.2 to 17.7) |

## S13. Baselines, per-molecule rates and the real labels with an all-absent baseline

This section sets the matched ensemble against the simpler designs with paired intervals, and gives the per-molecule rates behind each balanced credit. The numbers are those of `results/round3/r2_baselines.csv`, written by `checks/r2_baselines.py`, which first recomputes the scores of Tables S13 and S15.

**Table S21.** The designs on the three model grids, scored by the mean over the four molecules of the per-molecule balanced credit. Each cell gives the design's score and, after the semicolon, the matched ensemble's score minus it, with a 95 % interval from a bootstrap crossed over planets and source models. The last row is the matched ensemble's own score with its interval. The pooled balanced credit of Table S13 weights the molecules by their label counts and so differs slightly.

| Design | Rainout (development), JWST | Rainout (development), Tier-1 | Local condensation, JWST | Local condensation, Tier-1 | Photochemical, JWST | Photochemical, Tier-1 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| Re-implemented classifier | 0.571; +0.178 (0.145 to 0.201) | 0.527; +0.154 (0.132 to 0.173) | 0.552; +0.154 (0.125 to 0.176) | 0.518; +0.116 (0.097 to 0.133) | 0.581; +0.142 (0.107 to 0.170) | 0.527; +0.130 (0.111 to 0.150) |
| AIRS-only input | 0.628; +0.121 (0.094 to 0.142) | 0.560; +0.121 (0.104 to 0.136) | 0.581; +0.124 (0.095 to 0.147) | 0.530; +0.104 (0.086 to 0.118) | 0.627; +0.096 (0.067 to 0.122) | 0.551; +0.107 (0.085 to 0.128) |
| Haze+deck-retrained design | 0.635; +0.114 (0.085 to 0.134) | 0.556; +0.125 (0.107 to 0.140) | 0.576; +0.130 (0.102 to 0.148) | 0.524; +0.110 (0.093 to 0.124) | 0.633; +0.089 (0.059 to 0.116) | 0.548; +0.109 (0.088 to 0.130) |
| Routing method | 0.625; +0.124 (0.096 to 0.145) | 0.553; +0.128 (0.109 to 0.145) | 0.575; +0.130 (0.101 to 0.153) | 0.527; +0.107 (0.088 to 0.122) | 0.625; +0.098 (0.068 to 0.124) | 0.546; +0.111 (0.090 to 0.132) |
| Four-learner vote, broad population | 0.710; +0.039 (0.013 to 0.057) | 0.637; +0.044 (0.025 to 0.059) | 0.651; +0.054 (0.032 to 0.069) | 0.582; +0.052 (0.033 to 0.068) | 0.691; +0.031 (0.007 to 0.051) | 0.615; +0.043 (0.025 to 0.060) |
| Matched ensemble (frozen) | 0.749 (0.721 to 0.769) | 0.681 (0.655 to 0.702) | 0.706 (0.682 to 0.724) | 0.634 (0.611 to 0.657) | 0.723 (0.699 to 0.746) | 0.658 (0.634 to 0.684) |

**Table S22.** Per-molecule rates on the two held-out grids (%): sensitivity (truly present labels called present), specificity (truly absent labels called absent), the false-present rate, and the positive predictive value that these rates imply at a prevalence of 2, 10, 30 and 50 % of present labels. Intervals are 95 % crossed-bootstrap intervals. The grids' own prevalences are not those of any observed population, so the predictive values are given at stated prevalences.

| Grid, precision | Molecule | Design | Sensitivity | Specificity | False-present rate | PPV at 2 % | PPV at 10 % | PPV at 30 % | PPV at 50 % |
| :-- | :-- | :-- | :-- | :-- | --: | --: | --: | --: | --: |
| Local condensation, JWST | CH₄ | Matched ensemble (frozen) | 87 (78 to 93) | 66 (54 to 77) | 34 | 5 | 22 | 52 | 72 |
| Local condensation, JWST | CH₄ | Four-learner vote, broad population | 90 (83 to 94) | 59 (47 to 69) | 39 | 4 | 19 | 48 | 69 |
| Local condensation, JWST | CH₄ | Haze+deck-retrained design | 72 (61 to 83) | 67 (57 to 75) | 30 | 4 | 19 | 48 | 69 |
| Local condensation, JWST | CH₄ | Re-implemented classifier | 26 (16 to 38) | 90 (85 to 95) | 7 | 5 | 23 | 53 | 73 |
| Local condensation, JWST | H₂O | Matched ensemble (frozen) | 58 (49 to 66) | 83 (75 to 88) | 17 | 6 | 27 | 59 | 77 |
| Local condensation, JWST | H₂O | Four-learner vote, broad population | 67 (63 to 72) | 49 (43 to 56) | 46 | 3 | 13 | 36 | 57 |
| Local condensation, JWST | H₂O | Haze+deck-retrained design | 27 (19 to 36) | 75 (65 to 85) | 20 | 2 | 11 | 32 | 52 |
| Local condensation, JWST | H₂O | Re-implemented classifier | 16 (10 to 23) | 94 (90 to 98) | 3 | 5 | 24 | 55 | 74 |
| Local condensation, JWST | CO₂ | Matched ensemble (frozen) | 49 (37 to 61) | 88 (84 to 92) | 12 | 8 | 31 | 64 | 80 |
| Local condensation, JWST | CO₂ | Four-learner vote, broad population | 43 (31 to 54) | 91 (88 to 94) | 7 | 9 | 35 | 67 | 83 |
| Local condensation, JWST | CO₂ | Haze+deck-retrained design | 30 (20 to 42) | 88 (81 to 93) | 11 | 5 | 21 | 51 | 71 |
| Local condensation, JWST | CO₂ | Re-implemented classifier | 15 (8 to 23) | 98 (96 to 99) | 1 | 13 | 45 | 76 | 88 |
| Local condensation, JWST | NH₃ | Matched ensemble (frozen) | 41 (25 to 51) | 93 (90 to 96) | 7 | 11 | 40 | 72 | 86 |
| Local condensation, JWST | NH₃ | Four-learner vote, broad population | 35 (26 to 42) | 88 (83 to 92) | 9 | 6 | 24 | 55 | 74 |
| Local condensation, JWST | NH₃ | Haze+deck-retrained design | 3 (1 to 5) | 99 (98 to 99) | 0 | 5 | 22 | 53 | 72 |
| Local condensation, JWST | NH₃ | Re-implemented classifier | 2 (0 to 4) | 100 (100 to 100) | 0 | 29 | 69 | 89 | 95 |
| Local condensation, Tier-1 | CH₄ | Matched ensemble (frozen) | 73 (65 to 79) | 69 (59 to 78) | 31 | 5 | 21 | 50 | 70 |
| Local condensation, Tier-1 | CH₄ | Four-learner vote, broad population | 73 (65 to 81) | 62 (53 to 69) | 34 | 4 | 17 | 45 | 66 |
| Local condensation, Tier-1 | CH₄ | Haze+deck-retrained design | 27 (20 to 36) | 86 (82 to 90) | 10 | 4 | 18 | 46 | 67 |
| Local condensation, Tier-1 | CH₄ | Re-implemented classifier | 9 (5 to 14) | 97 (95 to 98) | 2 | 5 | 24 | 55 | 74 |
| Local condensation, Tier-1 | H₂O | Matched ensemble (frozen) | 42 (36 to 48) | 79 (73 to 85) | 21 | 4 | 18 | 46 | 67 |
| Local condensation, Tier-1 | H₂O | Four-learner vote, broad population | 51 (46 to 56) | 55 (50 to 62) | 36 | 2 | 11 | 33 | 53 |
| Local condensation, Tier-1 | H₂O | Haze+deck-retrained design | 15 (10 to 20) | 84 (75 to 92) | 12 | 2 | 9 | 28 | 48 |
| Local condensation, Tier-1 | H₂O | Re-implemented classifier | 7 (4 to 11) | 95 (92 to 98) | 2 | 3 | 15 | 40 | 61 |
| Local condensation, Tier-1 | CO₂ | Matched ensemble (frozen) | 33 (24 to 44) | 88 (84 to 92) | 12 | 5 | 24 | 55 | 74 |
| Local condensation, Tier-1 | CO₂ | Four-learner vote, broad population | 32 (23 to 42) | 85 (81 to 89) | 11 | 4 | 19 | 48 | 69 |
| Local condensation, Tier-1 | CO₂ | Haze+deck-retrained design | 12 (5 to 20) | 95 (91 to 98) | 4 | 4 | 20 | 49 | 70 |
| Local condensation, Tier-1 | CO₂ | Re-implemented classifier | 6 (2 to 12) | 99 (97 to 99) | 0 | 8 | 32 | 65 | 81 |
| Local condensation, Tier-1 | NH₃ | Matched ensemble (frozen) | 31 (23 to 37) | 91 (89 to 94) | 9 | 7 | 29 | 61 | 78 |
| Local condensation, Tier-1 | NH₃ | Four-learner vote, broad population | 27 (21 to 32) | 80 (75 to 85) | 14 | 3 | 13 | 37 | 58 |
| Local condensation, Tier-1 | NH₃ | Haze+deck-retrained design | 3 (2 to 5) | 97 (96 to 98) | 1 | 3 | 13 | 37 | 58 |
| Local condensation, Tier-1 | NH₃ | Re-implemented classifier | 2 (1 to 3) | 99 (99 to 100) | 0 | 7 | 28 | 60 | 78 |
| Photochemical, JWST | CH₄ | Matched ensemble (frozen) | 80 (70 to 88) | 96 (93 to 98) | 4 | 28 | 68 | 89 | 95 |
| Photochemical, JWST | CH₄ | Four-learner vote, broad population | 91 (87 to 94) | 91 (86 to 94) | 8 | 16 | 51 | 80 | 91 |
| Photochemical, JWST | CH₄ | Haze+deck-retrained design | 72 (62 to 81) | 93 (89 to 96) | 6 | 18 | 54 | 82 | 91 |
| Photochemical, JWST | CH₄ | Re-implemented classifier | 26 (15 to 39) | 98 (96 to 99) | 1 | 22 | 61 | 86 | 93 |
| Photochemical, JWST | H₂O | Matched ensemble (frozen) | 58 (50 to 66) | 78 (65 to 89) | 22 | 5 | 23 | 54 | 73 |
| Photochemical, JWST | H₂O | Four-learner vote, broad population | 80 (75 to 85) | 42 (31 to 55) | 51 | 3 | 13 | 37 | 58 |
| Photochemical, JWST | H₂O | Haze+deck-retrained design | 40 (29 to 53) | 79 (69 to 88) | 13 | 4 | 18 | 45 | 66 |
| Photochemical, JWST | H₂O | Re-implemented classifier | 25 (16 to 37) | 95 (89 to 99) | 4 | 10 | 38 | 70 | 85 |
| Photochemical, JWST | CO₂ | Matched ensemble (frozen) | 68 (58 to 79) | 87 (81 to 92) | 13 | 10 | 37 | 70 | 84 |
| Photochemical, JWST | CO₂ | Four-learner vote, broad population | 56 (45 to 69) | 89 (83 to 93) | 9 | 9 | 35 | 68 | 83 |
| Photochemical, JWST | CO₂ | Haze+deck-retrained design | 36 (26 to 49) | 86 (77 to 92) | 13 | 5 | 22 | 52 | 72 |
| Photochemical, JWST | CO₂ | Re-implemented classifier | 24 (15 to 34) | 96 (93 to 98) | 2 | 10 | 38 | 71 | 85 |
| Photochemical, JWST | NH₃ | Matched ensemble (frozen) | 16 (7 to 24) | 94 (91 to 96) | 6 | 5 | 23 | 53 | 73 |
| Photochemical, JWST | NH₃ | Four-learner vote, broad population | 19 (12 to 27) | 87 (82 to 90) | 10 | 3 | 14 | 38 | 59 |
| Photochemical, JWST | NH₃ | Haze+deck-retrained design | 2 (0 to 5) | 98 (97 to 99) | 1 | 3 | 14 | 38 | 59 |
| Photochemical, JWST | NH₃ | Re-implemented classifier | 1 (0 to 2) | 100 (99 to 100) | 0 | 4 | 20 | 49 | 69 |
| Photochemical, Tier-1 | CH₄ | Matched ensemble (frozen) | 72 (66 to 78) | 94 (90 to 96) | 6 | 19 | 55 | 83 | 92 |
| Photochemical, Tier-1 | CH₄ | Four-learner vote, broad population | 76 (71 to 82) | 87 (82 to 90) | 10 | 10 | 39 | 71 | 85 |
| Photochemical, Tier-1 | CH₄ | Haze+deck-retrained design | 29 (22 to 40) | 96 (93 to 98) | 3 | 12 | 44 | 75 | 87 |
| Photochemical, Tier-1 | CH₄ | Re-implemented classifier | 9 (5 to 13) | 99 (99 to 100) | 0 | 22 | 60 | 85 | 93 |
| Photochemical, Tier-1 | H₂O | Matched ensemble (frozen) | 52 (44 to 61) | 74 (64 to 83) | 26 | 4 | 18 | 46 | 67 |
| Photochemical, Tier-1 | H₂O | Four-learner vote, broad population | 63 (56 to 69) | 48 (38 to 57) | 43 | 2 | 12 | 34 | 54 |
| Photochemical, Tier-1 | H₂O | Haze+deck-retrained design | 24 (17 to 33) | 86 (77 to 92) | 10 | 3 | 16 | 42 | 63 |
| Photochemical, Tier-1 | H₂O | Re-implemented classifier | 14 (8 to 22) | 96 (92 to 99) | 3 | 6 | 27 | 59 | 77 |
| Photochemical, Tier-1 | CO₂ | Matched ensemble (frozen) | 39 (29 to 50) | 85 (79 to 89) | 15 | 5 | 22 | 52 | 72 |
| Photochemical, Tier-1 | CO₂ | Four-learner vote, broad population | 39 (32 to 49) | 81 (74 to 86) | 16 | 4 | 18 | 47 | 67 |
| Photochemical, Tier-1 | CO₂ | Haze+deck-retrained design | 11 (5 to 19) | 92 (87 to 96) | 6 | 3 | 14 | 38 | 59 |
| Photochemical, Tier-1 | CO₂ | Re-implemented classifier | 6 (2 to 12) | 97 (95 to 99) | 1 | 5 | 22 | 52 | 72 |
| Photochemical, Tier-1 | NH₃ | Matched ensemble (frozen) | 21 (15 to 28) | 89 (86 to 92) | 11 | 4 | 18 | 46 | 66 |
| Photochemical, Tier-1 | NH₃ | Four-learner vote, broad population | 22 (16 to 29) | 76 (72 to 81) | 17 | 2 | 10 | 29 | 49 |
| Photochemical, Tier-1 | NH₃ | Haze+deck-retrained design | 3 (1 to 6) | 97 (96 to 98) | 1 | 2 | 11 | 33 | 53 |
| Photochemical, Tier-1 | NH₃ | Re-implemented classifier | 1 (0 to 3) | 99 (99 to 100) | 0 | 3 | 14 | 39 | 60 |

**Table S23.** Every design on the real labels, with the all-absent baseline: 105 labels at JWST precision (41 present, 64 absent) and 88 with Tier-1 noise added (34 present, 54 absent). A label scores 1 if right, one half if split or withheld and 0 if wrong; balanced credit is the mean of the fractions of present and absent labels credited. These results are descriptive.

| Design | JWST: all (105) | present (41) | absent (64) | balanced | Tier-1: all (88) | present (34) | absent (54) | balanced |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| Re-implemented classifier | 75.0 | 14.0 | 61.0 | 0.647 | 55.8 | 3.3 | 52.5 | 0.535 |
| AIRS-only input | 76.5 | 19.0 | 57.5 | 0.681 | 57.1 | 7.7 | 49.4 | 0.571 |
| Haze+deck-retrained design | 83.0 | 24.0 | 59.0 | 0.754 | 58.0 | 7.1 | 51.0 | 0.576 |
| Routing method | 81.5 | 22.5 | 59.0 | 0.735 | 57.9 | 7.1 | 50.7 | 0.575 |
| Four-learner vote, broad population | 86.0 | 32.5 | 53.5 | 0.814 | 62.9 | 19.7 | 43.2 | 0.690 |
| Matched ensemble (frozen) | 84.0 | 30.0 | 54.0 | 0.788 | 63.4 | 17.3 | 46.2 | 0.682 |
| Every label called absent | 64.0 | 0.0 | 64.0 | 0.500 | 54.0 | 0.0 | 54.0 | 0.500 |

**Table S24.** Paired differences in score on the real labels of Table S23, with 95 % intervals from a bootstrap over planets.

| Difference | JWST: all | present | absent | Tier-1: all | present | absent |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| Matched ensemble (frozen) minus haze+deck-retrained design | +1.0 (−8.5 to 11.0) | +6.0 (−1.0 to 14.5) | −5.0 (−12.0 to 1.0) | +5.4 (0.3 to 10.5) | +10.2 (6.2 to 14.7) | −4.8 (−7.7 to −2.3) |
| Matched ensemble (frozen) minus four-learner vote, broad population | −2.0 (−10.5 to 7.5) | −2.5 (−7.0 to 2.0) | +0.5 (−6.0 to 9.0) | +0.5 (−2.0 to 3.2) | −2.5 (−4.3 to −0.6) | +3.0 (1.2 to 5.0) |
| Matched ensemble (frozen) minus every label called absent | +20.0 (7.0 to 33.0) | +30.0 (20.0 to 41.0) | −10.0 (−17.0 to −4.0) | +9.4 (1.2 to 17.8) | +17.3 (11.1 to 24.1) | −7.8 (−11.8 to −4.3) |
| Haze+deck-retrained design minus every label called absent | +19.0 (9.0 to 29.0) | +24.0 (16.5 to 32.5) | −5.0 (−9.0 to −1.5) | +4.0 (−0.5 to 8.6) | +7.1 (3.9 to 10.7) | −3.0 (−5.6 to −1.2) |
| Four-learner vote, broad population minus every label called absent | +22.0 (8.0 to 35.0) | +32.5 (23.0 to 42.0) | −10.5 (−19.0 to −3.5) | +8.9 (−0.1 to 17.8) | +19.7 (13.5 to 26.2) | −10.8 (−15.3 to −6.8) |
| Re-implemented classifier minus every label called absent | +11.0 (4.0 to 18.5) | +14.0 (8.0 to 20.5) | −3.0 (−6.0 to −0.5) | +1.8 (−1.3 to 4.7) | +3.3 (1.5 to 5.7) | −1.5 (−3.6 to −0.3) |

## S14. The label categories as a function of the probability threshold

This section tabulates the threshold curves of the main text. A label is confidently recoverable at level *q* if the reference retrieval gives its true class a posterior probability above *q*, confidently misclassified if below 1 − *q*, and unresolved otherwise. The numbers are those of `results/threshold_curves.csv`, written by `checks/threshold_curves.py`, which holds the curves on a grid of 108 values of *q* for every set and for present and absent labels separately.

**Table S25.** Shares of labels that are confidently recoverable / unresolved / confidently misclassified (%) at eight values of *q*, for each population, prior and spectrum. At *q* = 0.5 no label is unresolved and the first share is the accuracy of the reference rule.

| Population, prior and spectrum (planets) | *q* | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | --: | :-- | :-- | :-- | :-- |
| POP-I, POP-III prior, noise-free (955 planets) | 0.5 | 93.7 / 0.0 / 6.3 | 91.6 / 0.0 / 8.4 | 93.8 / 0.0 / 6.2 | 93.9 / 0.0 / 6.1 |
|  | 0.6 | 91.2 / 5.1 / 3.7 | 87.9 / 6.0 / 6.2 | 89.5 / 6.8 / 3.7 | 90.9 / 5.1 / 4.0 |
|  | 0.7 | 88.6 / 9.1 / 2.3 | 82.5 / 14.5 / 3.0 | 83.4 / 15.0 / 1.7 | 87.7 / 9.8 / 2.4 |
|  | 0.8 | 84.4 / 14.6 / 1.0 | 76.1 / 22.7 / 1.2 | 76.9 / 22.5 / 0.6 | 82.7 / 16.2 / 1.0 |
|  | 0.9 | 76.9 / 23.0 / 0.1 | 60.0 / 39.7 / 0.3 | 65.7 / 34.3 / 0.0 | 75.7 / 23.9 / 0.4 |
|  | 0.95 | 67.5 / 32.5 / 0.0 | 45.8 / 54.2 / 0.0 | 55.8 / 44.2 / 0.0 | 68.0 / 31.9 / 0.1 |
|  | 0.99 | 50.2 / 49.8 / 0.0 | 26.9 / 73.1 / 0.0 | 35.2 / 64.8 / 0.0 | 55.2 / 44.8 / 0.0 |
|  | 0.999 | 34.2 / 65.8 / 0.0 | 17.2 / 82.8 / 0.0 | 21.3 / 78.7 / 0.0 | 38.8 / 61.2 / 0.0 |
| Mission Candidate Sample, POP-III prior, noise-free (200) | 0.5 | 95.0 / 0.0 / 5.0 | 93.5 / 0.0 / 6.5 | 99.5 / 0.0 / 0.5 | 99.0 / 0.0 / 1.0 |
|  | 0.6 | 94.5 / 2.5 / 3.0 | 93.0 / 1.5 / 5.5 | 99.0 / 1.0 / 0.0 | 99.0 / 1.0 / 0.0 |
|  | 0.7 | 91.5 / 7.0 / 1.5 | 89.5 / 7.5 / 3.0 | 98.5 / 1.5 / 0.0 | 98.5 / 1.5 / 0.0 |
|  | 0.8 | 89.5 / 10.5 / 0.0 | 85.5 / 14.0 / 0.5 | 96.5 / 3.5 / 0.0 | 97.0 / 3.0 / 0.0 |
|  | 0.9 | 85.0 / 15.0 / 0.0 | 81.5 / 18.5 / 0.0 | 92.0 / 8.0 / 0.0 | 96.0 / 4.0 / 0.0 |
|  | 0.95 | 81.0 / 19.0 / 0.0 | 76.5 / 23.5 / 0.0 | 86.0 / 14.0 / 0.0 | 93.0 / 7.0 / 0.0 |
|  | 0.99 | 72.0 / 28.0 / 0.0 | 68.5 / 31.5 / 0.0 | 77.0 / 23.0 / 0.0 | 84.5 / 15.5 / 0.0 |
|  | 0.999 | 61.0 / 39.0 / 0.0 | 63.5 / 36.5 / 0.0 | 63.5 / 36.5 / 0.0 | 77.0 / 23.0 / 0.0 |
| POP-I, POP-III prior, noise-free (200-planet subsample) | 0.5 | 95.5 / 0.0 / 4.5 | 90.0 / 0.0 / 10.0 | 95.0 / 0.0 / 5.0 | 92.5 / 0.0 / 7.5 |
|  | 0.6 | 94.0 / 3.5 / 2.5 | 86.0 / 6.0 / 8.0 | 91.0 / 6.5 / 2.5 | 89.5 / 7.0 / 3.5 |
|  | 0.7 | 92.0 / 7.5 / 0.5 | 80.5 / 16.0 / 3.5 | 86.5 / 11.5 / 2.0 | 88.0 / 10.5 / 1.5 |
|  | 0.8 | 88.5 / 11.0 / 0.5 | 73.0 / 25.0 / 2.0 | 80.5 / 18.5 / 1.0 | 81.5 / 18.0 / 0.5 |
|  | 0.9 | 78.0 / 22.0 / 0.0 | 57.0 / 42.5 / 0.5 | 65.5 / 34.5 / 0.0 | 73.0 / 27.0 / 0.0 |
|  | 0.95 | 70.5 / 29.5 / 0.0 | 44.0 / 56.0 / 0.0 | 55.0 / 45.0 / 0.0 | 66.5 / 33.5 / 0.0 |
|  | 0.99 | 52.0 / 48.0 / 0.0 | 24.5 / 75.5 / 0.0 | 35.5 / 64.5 / 0.0 | 54.5 / 45.5 / 0.0 |
|  | 0.999 | 35.0 / 65.0 / 0.0 | 18.0 / 82.0 / 0.0 | 23.5 / 76.5 / 0.0 | 38.0 / 62.0 / 0.0 |
| POP-I, its own prior, noise-free (200) | 0.5 | 95.5 / 0.0 / 4.5 | 90.5 / 0.0 / 9.5 | 94.0 / 0.0 / 6.0 | 93.0 / 0.0 / 7.0 |
|  | 0.6 | 94.5 / 3.5 / 2.0 | 87.0 / 8.5 / 4.5 | 91.0 / 6.5 / 2.5 | 92.0 / 4.5 / 3.5 |
|  | 0.7 | 90.0 / 9.5 / 0.5 | 81.0 / 16.5 / 2.5 | 86.5 / 12.0 / 1.5 | 86.5 / 12.5 / 1.0 |
|  | 0.8 | 85.0 / 14.5 / 0.5 | 69.0 / 29.5 / 1.5 | 77.5 / 22.0 / 0.5 | 81.0 / 19.0 / 0.0 |
|  | 0.9 | 76.0 / 24.0 / 0.0 | 47.5 / 52.5 / 0.0 | 63.0 / 37.0 / 0.0 | 69.5 / 30.5 / 0.0 |
|  | 0.95 | 66.5 / 33.5 / 0.0 | 37.5 / 62.5 / 0.0 | 49.0 / 51.0 / 0.0 | 63.5 / 36.5 / 0.0 |
|  | 0.99 | 48.0 / 52.0 / 0.0 | 23.5 / 76.5 / 0.0 | 32.0 / 68.0 / 0.0 | 51.5 / 48.5 / 0.0 |
|  | 0.999 | 29.0 / 71.0 / 0.0 | 16.0 / 84.0 / 0.0 | 21.0 / 79.0 / 0.0 | 35.0 / 65.0 / 0.0 |
| POP-I, POP-III prior, noisy realisation (200) | 0.5 | 92.5 / 0.0 / 7.5 | 84.0 / 0.0 / 16.0 | 89.5 / 0.0 / 10.5 | 91.0 / 0.0 / 9.0 |
|  | 0.6 | 91.5 / 4.0 / 4.5 | 80.5 / 4.5 / 15.0 | 85.5 / 7.0 / 7.5 | 88.5 / 3.5 / 8.0 |
|  | 0.7 | 86.5 / 10.5 / 3.0 | 75.5 / 12.0 / 12.5 | 83.0 / 11.0 / 6.0 | 85.0 / 11.0 / 4.0 |
|  | 0.8 | 82.0 / 16.0 / 2.0 | 69.0 / 23.0 / 8.0 | 75.5 / 20.0 / 4.5 | 79.0 / 18.0 / 3.0 |
|  | 0.9 | 72.5 / 26.0 / 1.5 | 59.5 / 38.5 / 2.0 | 64.0 / 33.5 / 2.5 | 72.5 / 26.0 / 1.5 |
|  | 0.95 | 65.0 / 34.0 / 1.0 | 48.5 / 50.5 / 1.0 | 55.5 / 43.0 / 1.5 | 65.5 / 34.0 / 0.5 |
|  | 0.99 | 49.5 / 50.0 / 0.5 | 32.5 / 67.5 / 0.0 | 39.5 / 60.5 / 0.0 | 53.5 / 46.0 / 0.5 |
|  | 0.999 | 36.0 / 64.0 / 0.0 | 20.5 / 79.5 / 0.0 | 24.5 / 75.5 / 0.0 | 41.0 / 59.0 / 0.0 |
| POP-I, its own prior, noisy realisation (200) | 0.5 | 93.5 / 0.0 / 6.5 | 84.0 / 0.0 / 16.0 | 89.5 / 0.0 / 10.5 | 90.0 / 0.0 / 10.0 |
|  | 0.6 | 90.5 / 5.0 / 4.5 | 81.0 / 5.5 / 13.5 | 84.5 / 9.5 / 6.0 | 85.5 / 8.5 / 6.0 |
|  | 0.7 | 86.0 / 10.5 / 3.5 | 74.5 / 15.5 / 10.0 | 82.0 / 12.5 / 5.5 | 84.0 / 12.0 / 4.0 |
|  | 0.8 | 80.0 / 18.0 / 2.0 | 67.5 / 25.5 / 7.0 | 75.5 / 21.0 / 3.5 | 77.0 / 21.0 / 2.0 |
|  | 0.9 | 69.5 / 29.5 / 1.0 | 51.0 / 46.5 / 2.5 | 61.0 / 36.5 / 2.5 | 70.0 / 28.5 / 1.5 |
|  | 0.95 | 62.5 / 36.5 / 1.0 | 40.5 / 59.0 / 0.5 | 52.0 / 46.5 / 1.5 | 63.0 / 36.5 / 0.5 |
|  | 0.99 | 48.0 / 51.5 / 0.5 | 27.5 / 72.5 / 0.0 | 35.5 / 64.5 / 0.0 | 53.0 / 47.0 / 0.0 |
|  | 0.999 | 33.5 / 66.5 / 0.0 | 17.0 / 83.0 / 0.0 | 22.5 / 77.5 / 0.0 | 37.5 / 62.5 / 0.0 |
| POP-I, POP-III prior, noise-free, radius free (200) | 0.5 | 96.0 / 0.0 / 4.0 | 90.0 / 0.0 / 10.0 | 95.0 / 0.0 / 5.0 | 93.0 / 0.0 / 7.0 |
|  | 0.6 | 94.5 / 3.0 / 2.5 | 86.5 / 6.0 / 7.5 | 90.0 / 7.0 / 3.0 | 92.5 / 3.0 / 4.5 |
|  | 0.7 | 92.0 / 7.5 / 0.5 | 81.0 / 15.0 / 4.0 | 86.0 / 12.0 / 2.0 | 87.0 / 10.0 / 3.0 |
|  | 0.8 | 87.5 / 12.0 / 0.5 | 73.0 / 25.5 / 1.5 | 80.0 / 19.5 / 0.5 | 82.0 / 17.5 / 0.5 |
|  | 0.9 | 80.0 / 20.0 / 0.0 | 60.5 / 39.0 / 0.5 | 66.0 / 34.0 / 0.0 | 73.0 / 27.0 / 0.0 |
|  | 0.95 | 71.5 / 28.5 / 0.0 | 43.0 / 56.5 / 0.5 | 54.0 / 46.0 / 0.0 | 68.5 / 31.5 / 0.0 |
|  | 0.99 | 50.5 / 49.5 / 0.0 | 26.5 / 73.5 / 0.0 | 35.0 / 65.0 / 0.0 | 54.5 / 45.5 / 0.0 |
|  | 0.999 | 31.5 / 68.5 / 0.0 | 18.0 / 82.0 / 0.0 | 22.0 / 78.0 / 0.0 | 37.5 / 62.5 / 0.0 |
| Hazed POP-I (3 × 10⁷ m⁻³), haze density free, noise-free (954) | 0.5 | 92.3 / 0.0 / 7.7 | 87.3 / 0.0 / 12.7 | 93.7 / 0.0 / 6.3 | 91.4 / 0.0 / 8.6 |
|  | 0.6 | 90.3 / 4.9 / 4.8 | 82.6 / 8.2 / 9.2 | 91.1 / 4.7 / 4.2 | 87.8 / 7.0 / 5.1 |
|  | 0.7 | 87.3 / 9.2 / 3.5 | 77.9 / 16.4 / 5.8 | 87.4 / 10.8 / 1.8 | 83.4 / 12.9 / 3.7 |
|  | 0.8 | 83.5 / 15.1 / 1.4 | 69.6 / 27.7 / 2.7 | 81.8 / 17.7 / 0.5 | 77.3 / 20.8 / 2.0 |
|  | 0.9 | 73.7 / 26.1 / 0.2 | 49.9 / 49.8 / 0.3 | 72.5 / 27.5 / 0.0 | 69.5 / 29.8 / 0.7 |
|  | 0.95 | 63.5 / 36.5 / 0.0 | 33.6 / 66.0 / 0.3 | 62.8 / 37.2 / 0.0 | 60.9 / 39.0 / 0.1 |
|  | 0.99 | 43.9 / 56.1 / 0.0 | 18.2 / 81.4 / 0.3 | 46.0 / 54.0 / 0.0 | 41.4 / 58.6 / 0.0 |
|  | 0.999 | 31.1 / 68.9 / 0.0 | 11.0 / 88.7 / 0.3 | 32.6 / 67.4 / 0.0 | 25.4 / 74.6 / 0.0 |
| Hazed POP-I (3 × 10⁷ m⁻³), clear-model retrieval, noise-free (936 completed of 954) | 0.5 | 62.5 / 0.0 / 37.5 | 61.5 / 0.0 / 38.5 | 59.3 / 0.0 / 40.7 | 60.3 / 0.0 / 39.7 |
|  | 0.6 | 62.5 / 0.0 / 37.5 | 61.5 / 0.0 / 38.5 | 59.3 / 0.0 / 40.7 | 60.3 / 0.0 / 39.7 |
|  | 0.7 | 62.5 / 0.0 / 37.5 | 61.5 / 0.0 / 38.5 | 59.3 / 0.0 / 40.7 | 60.3 / 0.0 / 39.7 |
|  | 0.8 | 62.5 / 0.0 / 37.5 | 61.5 / 0.0 / 38.5 | 59.3 / 0.0 / 40.7 | 60.3 / 0.0 / 39.7 |
|  | 0.9 | 62.5 / 0.0 / 37.5 | 61.5 / 0.0 / 38.5 | 59.3 / 0.0 / 40.7 | 60.3 / 0.0 / 39.7 |
|  | 0.95 | 62.5 / 0.0 / 37.5 | 61.5 / 0.0 / 38.5 | 59.3 / 0.0 / 40.7 | 60.3 / 0.0 / 39.7 |
|  | 0.99 | 62.4 / 0.2 / 37.4 | 61.5 / 0.0 / 38.5 | 59.3 / 0.0 / 40.7 | 60.3 / 0.0 / 39.7 |
|  | 0.999 | 62.4 / 0.4 / 37.2 | 61.2 / 0.4 / 38.4 | 59.2 / 0.1 / 40.7 | 60.3 / 0.1 / 39.6 |

**Table S26.** The shares of Table S25 for truly present and truly absent labels separately, at *q* = 0.80 and 0.95.

| Population, prior and spectrum (planets) | *q* | Labels | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | --: | :-- | :-- | :-- | :-- | :-- |
| POP-I, POP-III prior, noise-free (955 planets) | 0.8 | present | 73.8 / 23.4 / 2.8 | 58.0 / 39.3 / 2.7 | 64.5 / 33.9 / 1.6 | 70.2 / 27.2 / 2.7 |
|  |  | absent | 90.8 / 9.2 / 0.0 | 87.3 / 12.5 / 0.2 | 85.2 / 14.8 / 0.0 | 90.7 / 9.3 / 0.0 |
|  | 0.95 | present | 62.4 / 37.6 / 0.0 | 42.9 / 57.1 / 0.0 | 41.7 / 58.3 / 0.0 | 54.3 / 45.4 / 0.3 |
|  |  | absent | 70.6 / 29.4 / 0.0 | 47.5 / 52.5 / 0.0 | 65.4 / 34.6 / 0.0 | 76.7 / 23.3 / 0.0 |
| Mission Candidate Sample, POP-III prior, noise-free (200) | 0.8 | present | 96.6 / 3.4 / 0.0 | 90.1 / 9.9 / 0.0 | 0.0 / 100.0 / 0.0 | 50.0 / 50.0 / 0.0 |
|  |  | absent | 83.9 / 16.1 / 0.0 | 80.8 / 18.2 / 1.0 | 97.5 / 2.5 / 0.0 | 98.0 / 2.0 / 0.0 |
|  | 0.95 | present | 86.4 / 13.6 / 0.0 | 75.2 / 24.8 / 0.0 | 0.0 / 100.0 / 0.0 | 25.0 / 75.0 / 0.0 |
|  |  | absent | 76.8 / 23.2 / 0.0 | 77.8 / 22.2 / 0.0 | 86.9 / 13.1 / 0.0 | 94.4 / 5.6 / 0.0 |

**Table S27.** The classifier's errors by the category of the label they fall on: the percentage of a design's errors on confidently recoverable / unresolved / confidently misclassified labels, with the number of errors in parentheses, at five values of *q*.

| Design and label set | *q* | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | --: | :-- | :-- | :-- | :-- |
| Re-implemented classifier, four learners pooled; labels classed on the noise-free spectrum (955 planets) | 0.7 | 53.3 / 34.9 / 11.7 (598) | 51.3 / 37.9 / 10.8 (942) | 54.4 / 39.6 / 6.0 (737) | 52.5 / 35.7 / 11.9 (589) |
|  | 0.8 | 42.5 / 52.0 / 5.5 (598) | 42.8 / 53.2 / 4.0 (942) | 41.5 / 56.4 / 2.0 (737) | 40.1 / 54.2 / 5.8 (589) |
|  | 0.9 | 33.1 / 66.4 / 0.5 (598) | 30.0 / 68.7 / 1.3 (942) | 27.4 / 72.6 / 0.0 (737) | 27.2 / 70.3 / 2.5 (589) |
|  | 0.95 | 25.3 / 74.7 / 0.0 (598) | 21.8 / 78.2 / 0.0 (942) | 19.7 / 80.3 / 0.0 (737) | 19.5 / 79.8 / 0.7 (589) |
|  | 0.99 | 13.5 / 86.5 / 0.0 (598) | 13.2 / 86.8 / 0.0 (942) | 9.4 / 90.6 / 0.0 (737) | 12.4 / 87.6 / 0.0 (589) |
| Re-implemented classifier, four learners pooled; labels classed on the noisy realisation (200) | 0.7 | 53.0 / 31.3 / 15.7 (115) | 35.1 / 27.8 / 37.1 (205) | 44.4 / 30.4 / 25.2 (135) | 50.4 / 28.9 / 20.7 (135) |
|  | 0.8 | 41.7 / 47.0 / 11.3 (115) | 27.8 / 46.8 / 25.4 (205) | 33.3 / 48.9 / 17.8 (135) | 37.8 / 46.7 / 15.6 (135) |
|  | 0.9 | 25.2 / 67.0 / 7.8 (115) | 20.0 / 72.2 / 7.8 (205) | 13.3 / 75.6 / 11.1 (135) | 28.9 / 63.0 / 8.1 (135) |
|  | 0.95 | 19.1 / 75.7 / 5.2 (115) | 13.2 / 82.9 / 3.9 (205) | 9.6 / 82.2 / 8.1 (135) | 19.3 / 77.8 / 3.0 (135) |
|  | 0.99 | 7.8 / 88.7 / 3.5 (115) | 4.9 / 95.1 / 0.0 (205) | 7.4 / 92.6 / 0.0 (135) | 8.9 / 88.1 / 3.0 (135) |
| Re-implemented classifier, majority vote, ten noise draws; Mission Candidate Sample (200) | 0.7 | 59.8 / 33.2 / 7.1 (40) | 74.5 / 15.3 / 10.3 (48) | 54.9 / 45.1 / 0.0 (4) | 85.9 / 14.1 / 0.0 (7) |
|  | 0.8 | 56.7 / 43.3 / 0.0 (40) | 64.7 / 33.6 / 1.7 (48) | 41.5 / 58.5 / 0.0 (4) | 75.8 / 24.2 / 0.0 (7) |
|  | 0.9 | 44.6 / 55.4 / 0.0 (40) | 58.6 / 41.4 / 0.0 (48) | 26.8 / 73.2 / 0.0 (4) | 63.8 / 36.2 / 0.0 (7) |
|  | 0.95 | 39.2 / 60.8 / 0.0 (40) | 49.0 / 51.0 / 0.0 (48) | 11.0 / 89.0 / 0.0 (4) | 49.7 / 50.3 / 0.0 (7) |
|  | 0.99 | 32.0 / 68.0 / 0.0 (40) | 33.1 / 66.9 / 0.0 (48) | 3.7 / 96.3 / 0.0 (4) | 17.4 / 82.6 / 0.0 (7) |
| Matched ensemble, ten noise draws; Mission Candidate Sample (200) | 0.7 | 46.4 / 43.8 / 9.8 (31) | 38.7 / 39.5 / 21.8 (27) | 89.9 / 10.1 / 0.0 (13) | 80.2 / 19.8 / 0.0 (9) |
|  | 0.8 | 43.1 / 56.9 / 0.0 (31) | 34.7 / 61.6 / 3.7 (27) | 76.7 / 23.3 / 0.0 (13) | 62.8 / 37.2 / 0.0 (9) |
|  | 0.9 | 28.4 / 71.6 / 0.0 (31) | 29.2 / 70.8 / 0.0 (27) | 51.9 / 48.1 / 0.0 (13) | 55.8 / 44.2 / 0.0 (9) |
|  | 0.95 | 23.2 / 76.8 / 0.0 (31) | 24.4 / 75.6 / 0.0 (27) | 30.2 / 69.8 / 0.0 (13) | 40.7 / 59.3 / 0.0 (9) |
|  | 0.99 | 17.6 / 82.4 / 0.0 (31) | 15.1 / 84.9 / 0.0 (27) | 13.2 / 86.8 / 0.0 (13) | 9.3 / 90.7 / 0.0 (9) |

## S15. The reference retrieval relaxed one assumption at a time

This section gives every run of the retrieval ladder of the main text. The baseline (L0) is the reference retrieval as it was run on the real spectra: CH₄, H₂O, CO₂ and NH₃ free over 10⁻⁹ to 10⁻² in a hydrogen-helium atmosphere, an isothermal temperature between 0.7 and 1.05 of the catalogue's equilibrium temperature, a grey cloud top between 5 × 10² and 10⁶ Pa, the radius fixed and a depth offset free. Each rung changes what Table S28 lists. Every run used nested sampling with 200 live points on the measured bins, once with the spectrum's JWST errors and once with Ariel's Tier-1 σ in the likelihood. The numbers are those of `results/ladder/ladder.csv`, written by `ladder_retrieval.py`, and of `results/ladder/ladder_summary.txt`, written by `checks/ladder_tables.py`. [[TODO: 38 runs had not finished when this was written.]]

**Table S28.** The rungs of the ladder. Rungs L2t and L6 were added after the expectations were recorded and before any rung ran.

| Rung | Change from the baseline |
| :-- | :-- |
| L0 | None |
| L1 | Planetary radius free between 0.8 and 1.2 of the catalogue value |
| L2 | Abundance prior of every free gas widened to 10⁻¹² to 10⁻⁰·³ |
| L2t | Temperature prior widened to 0.3 to 1.5 of the equilibrium temperature |
| L3 | Cloud top free between 1 and 10⁶ Pa, and a power-law haze with free amplitude and slope |
| L3a | Cloud top free between 1 and 10⁶ Pa, no haze (WASP-39 b only) |
| L3m | Cloud top free between 1 and 10⁶ Pa, and a Mie haze with free density (WASP-39 b only) |
| L4 | CO, SO₂ and H₂S added as free gases over 10⁻⁹ to 10⁻²; Na and K as well for WASP-39 b |
| L5 | L1, L2, L3 and L4 together |
| L6 | L5 with the temperature prior of L2t |

**Table S29.** Every run of the ladder on the real spectra. Δ ln Z is the log-evidence minus the baseline's for the same spectrum and errors; χ² per bin is that of the best-fitting sample over the measured bins; T is the posterior median temperature. For each molecule the cell gives the posterior median of the logarithm of the abundance, its 16th to 84th percentiles and, after the semicolon, the posterior probability that the abundance exceeds 10⁻⁴.

| Planet, errors | Rung | Free parameters | Δ ln Z | χ² per bin | T (K) | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | :-- | --: | --: | --: | --: | :-- | :-- | :-- | :-- |
| WASP-39 b, JWST errors | L0 | 7 | 0.0 | 19.27 | 820 | −8.87 (−8.96 to −8.75); 0.00 | −4.99 (−5.01 to −4.98); 0.00 | −7.05 (−7.08 to −7.01); 0.00 | −7.90 (−8.10 to −7.74); 0.00 |
| WASP-39 b, Tier-1 σ | L0 | 7 | 0.0 | 0.24 | 871 | −8.25 (−8.75 to −7.69); 0.00 | −5.02 (−5.25 to −4.81); 0.00 | −7.14 (−7.56 to −6.77); 0.00 | −7.92 (−8.63 to −7.15); 0.00 |
|  | L1 | 8 | 3.0 | 0.17 | 874 | −8.30 (−8.74 to −7.74); 0.00 | −4.73 (−5.01 to −4.45); 0.01 | −6.57 (−7.14 to −6.03); 0.00 | −8.08 (−8.68 to −7.44); 0.00 |
|  | L2 | 7 | −0.1 | 0.23 | 871 | −9.80 (−11.20 to −8.27); 0.00 | −5.03 (−5.27 to −4.79); 0.00 | −7.17 (−7.60 to −6.78); 0.00 | −9.26 (−11.17 to −7.63); 0.00 |
|  | L2t | 7 | 4.7 | 0.18 | 428 | −8.03 (−8.69 to −7.23); 0.00 | −3.51 (−3.97 to −3.03); 0.86 | −4.29 (−5.26 to −3.56); 0.34 | −7.64 (−8.53 to −6.69); 0.00 |
|  | L3 | 9 | −1.1 | 0.23 | 883 | −7.79 (−8.58 to −6.75); 0.00 | −4.03 (−4.90 to −2.64); 0.49 | −6.16 (−7.08 to −4.82); 0.01 | −7.49 (−8.46 to −6.10); 0.00 |
|  | L4 | 12 | −1.9 | 0.22 | 859 | −7.97 (−8.63 to −7.27); 0.00 | −4.28 (−4.66 to −3.95); 0.21 | −6.44 (−6.91 to −6.05); 0.00 | −7.54 (−8.45 to −6.63); 0.00 |
| TOI-270 d, JWST errors | L0 | 7 | 0.0 | 8.96 | 274 | −3.21 (−3.50 to −3.01); 0.99 | −2.15 (−2.40 to −2.04); 1.00 | −7.88 (−8.65 to −6.95); 0.00 | −7.58 (−8.47 to −6.51); 0.00 |
| TOI-270 d, Tier-1 σ | L0 | 7 | 0.0 | 0.74 | 304 | −4.57 (−6.86 to −3.49); 0.34 | −6.56 (−8.15 to −4.56); 0.08 | −7.53 (−8.40 to −6.25); 0.00 | −6.87 (−8.24 to −5.32); 0.04 |
|  | L1 | 8 | 0.5 | 0.72 | 298 | −3.66 (−5.66 to −2.75); 0.58 | −6.21 (−7.98 to −4.03); 0.15 | −7.12 (−8.36 to −5.79); 0.01 | −6.12 (−8.03 to −3.56); 0.20 |
|  | L2 | 7 | 1.6 | 0.69 | 300 | −1.96 (−6.77 to −0.92); 0.69 | −5.99 (−9.62 to −1.88); 0.32 | −7.51 (−10.39 to −4.47); 0.13 | −0.78 (−7.24 to −0.46); 0.79 |
|  | L2t | 7 | 1.8 | 0.70 | 168 | −3.00 (−4.03 to −2.41); 0.83 | −5.87 (−7.97 to −3.68); 0.20 | −6.90 (−8.22 to −5.10); 0.06 | −5.61 (−7.84 to −2.87); 0.31 |
|  | L3 | 9 | 3.8 | 0.62 | 316 | −3.25 (−6.70 to −2.36); 0.64 | −5.94 (−7.99 to −3.24); 0.26 | −6.43 (−8.03 to −4.46); 0.10 | −5.94 (−7.99 to −3.79); 0.19 |
|  | L4 | 10 | −0.3 | 0.70 | 297 | −3.89 (−5.71 to −3.23); 0.54 | −6.24 (−7.85 to −4.34); 0.11 | −7.24 (−8.36 to −5.91); 0.00 | −6.78 (−8.16 to −5.10); 0.06 |
| K2-18 b, JWST errors | L0 | 7 | 0.0 | 4.16 | 274 | −5.12 (−5.35 to −4.88); 0.00 | −8.77 (−8.94 to −8.45); 0.00 | −4.83 (−5.26 to −4.33); 0.04 | −8.47 (−8.84 to −7.99); 0.00 |
| K2-18 b, Tier-1 σ | L0 | 7 | 0.0 | 1.41 | 242 | −5.09 (−5.91 to −3.93); 0.17 | −7.82 (−8.61 to −6.19); 0.02 | −4.88 (−6.18 to −3.25); 0.30 | −7.88 (−8.64 to −6.74); 0.00 |
|  | L1 | 8 | −0.2 | 1.41 | 242 | −4.80 (−5.78 to −3.76); 0.22 | −7.77 (−8.58 to −6.22); 0.02 | −4.72 (−5.99 to −3.18); 0.32 | −7.81 (−8.62 to −6.63); 0.00 |
|  | L2 | 7 | 0.0 | 1.39 | 246 | −5.46 (−6.26 to −4.04); 0.16 | −9.65 (−11.17 to −7.32); 0.03 | −5.41 (−6.58 to −3.13); 0.24 | −9.39 (−11.10 to −7.53); 0.00 |
|  | L2t | 7 | −0.5 | 1.40 | 260 | −4.99 (−5.99 to −3.95); 0.18 | −7.72 (−8.59 to −5.96); 0.03 | −4.76 (−6.16 to −3.31); 0.30 | −7.72 (−8.52 to −6.59); 0.00 |
|  | L3 | 9 | −1.2 | 1.41 | 248 | −4.65 (−5.75 to −3.49); 0.30 | −7.21 (−8.45 to −5.10); 0.07 | −4.13 (−5.66 to −2.69); 0.47 | −7.50 (−8.45 to −6.01); 0.02 |
|  | L4 | 10 | 0.7 | 1.36 | 235 | −4.97 (−5.71 to −4.09); 0.14 | −7.77 (−8.63 to −6.26); 0.01 | −5.22 (−6.39 to −3.59); 0.21 | −7.75 (−8.59 to −6.70); 0.00 |
| GJ 1214 b, JWST errors | L0 | 7 | 0.0 | 1.33 | 443 | −8.13 (−8.62 to −7.68); 0.00 | −6.14 (−7.10 to −5.53); 0.00 | −7.64 (−8.19 to −7.14); 0.00 | −8.22 (−8.69 to −7.59); 0.00 |
| GJ 1214 b, Tier-1 σ | L0 | 7 | 0.0 | 0.00 | 471 | −7.32 (−8.31 to −6.16); 0.00 | −6.50 (−8.11 to −4.78); 0.04 | −7.55 (−8.48 to −6.41); 0.00 | −7.26 (−8.38 to −5.95); 0.00 |
|  | L1 | 8 | 0.4 | 0.00 | 462 | −7.16 (−8.40 to −5.84); 0.01 | −6.30 (−7.96 to −4.38); 0.11 | −7.32 (−8.28 to −5.82); 0.00 | −6.98 (−8.30 to −5.59); 0.01 |
|  | L2 | 7 | 0.8 | 0.01 | 478 | −8.28 (−10.48 to −4.54); 0.14 | −7.46 (−10.53 to −4.19); 0.15 | −8.15 (−10.60 to −0.71); 0.24 | −8.37 (−10.68 to −4.43); 0.15 |
|  | L2t | 7 | 0.5 | 0.00 | 267 | −6.54 (−8.16 to −4.58); 0.06 | −6.23 (−7.99 to −4.08); 0.15 | −6.88 (−8.29 to −5.13); 0.05 | −6.89 (−8.35 to −5.08); 0.06 |
|  | L3 | 9 | 2.1 | 0.01 | 469 | −6.17 (−7.96 to −4.53); 0.09 | −5.85 (−7.96 to −3.54); 0.22 | −6.39 (−8.03 to −4.65); 0.08 | −6.25 (−8.01 to −4.38); 0.09 |
|  | L4 | 10 | −0.4 | 0.01 | 465 | −6.93 (−8.31 to −5.78); 0.00 | −6.59 (−8.05 to −4.81); 0.06 | −7.36 (−8.38 to −6.26); 0.00 | −6.88 (−8.14 to −5.64); 0.00 |
|  | L5 | 13 | 2.0 | 0.01 | 476 | −6.81 (−10.38 to −3.29); 0.22 | −5.87 (−9.71 to −1.83); 0.30 | −6.12 (−9.66 to −2.02); 0.28 | −6.46 (−10.13 to −3.00); 0.26 |
|  | L6 | 13 | 1.8 | 0.00 | 334 | −6.91 (−10.19 to −3.33); 0.22 | −6.22 (−9.60 to −1.77); 0.33 | −6.16 (−10.00 to −2.08); 0.30 | −6.37 (−9.78 to −3.16); 0.23 |

**Table S30.** The added absorbers on the rungs that include them: posterior median of the logarithm of the abundance with its 16th to 84th percentiles. An interval that spans most of the prior means that the gas is not constrained.

| Planet, errors | Rung | CO | SO₂ | H₂S | Na | K |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| WASP-39 b, Tier-1 σ | L4 | −6.25 (−7.99 to −4.73) | −7.39 (−8.45 to −6.35) | −5.48 (−7.62 to −4.44) | −5.35 (−6.39 to −4.58) | −8.14 (−8.72 to −7.27) |
| TOI-270 d, Tier-1 σ | L4 | −6.47 (−8.18 to −4.65) | −6.95 (−8.24 to −5.49) | −4.48 (−7.35 to −2.63) |  |  |
| K2-18 b, Tier-1 σ | L4 | −4.37 (−6.57 to −2.84) | −5.41 (−7.60 to −3.23) | −7.55 (−8.48 to −6.19) |  |  |
| GJ 1214 b, Tier-1 σ | L4 | −5.97 (−7.75 to −4.01) | −6.69 (−8.12 to −5.25) | −5.72 (−7.83 to −3.61) |  |  |
| GJ 1214 b, Tier-1 σ | L5 | −5.42 (−9.41 to −1.36) | −5.19 (−9.46 to −1.21) | −5.29 (−9.62 to −1.29) |  |  |
| GJ 1214 b, Tier-1 σ | L6 | −5.42 (−9.58 to −1.79) | −6.46 (−9.80 to −2.07) | −6.02 (−9.87 to −1.99) |  |  |

## S16. The expectations recorded for the second revision and their outcomes

Nineteen expectations were recorded for the new runs of the second revision, in `REVISION_EXPECTATIONS.md` of the repository. They were committed on 13 December 2026, before the runs, and pushed to the public repository on 14 December, after most of the runs had finished. They are the author's own record and not a registration with an independent registry. Table S32 quotes each as it was recorded, with its outcome. The quotations keep the wording of the record: a gas is a molecule, the broader population is the combined population of the main text, and the vote on the broad population is its broad-population vote. Of the 19, 6 were met, 3 in part and 3 not met; 7 had no outcome when this was written.

**Table S32.** The expectations AG1 to AG19 and their outcomes.

| No. | Experiment | Expectation as recorded | Outcome |
| :-- | :-- | :-- | :-- |
| AG1 | Factorial | P has the largest main effect of the four in all four cases, between +0.04 and +0.10. | Met. The population has the largest main effect in all four cases: +0.081, +0.064, +0.086 and +0.073 (every interval above zero; seed range at most 0.004). |
| AG2 | Factorial | I has a positive main effect, between +0.01 and +0.05, holding in at least three of the four cases, and larger at JWST precision than at Tier-1 noise on both grids. | Met. Input and noise matching adds +0.040, +0.022, +0.033 and +0.029, every interval above zero, more at JWST precision than at Tier-1 noise on both grids. |
| AG3 | Factorial | T has a positive main effect, between +0.01 and +0.05, and raises the false-present rate in every one of the eight trained configurations. | Not met. Calibrated thresholds add +0.012, +0.004, +0.009 and +0.004, below the 0.01 expected in three cases and with the interval above zero in two; they raise the false-present rate in only 4 or 5 of the 8 trained configurations, because on the broader population the uncalibrated cells already call present more often than a 10 % cap allows and calibration lowers their rate (the P × T interaction is −0.011 to −0.014, every interval below zero). |
| AG4 | Factorial | A has the smallest main effect in absolute value, within ±0.03, in at least three of the four cases. | In part. The architecture's effect is within ±0.03 everywhere (+0.011, +0.018, −0.000, +0.014; above zero in three cases), but it is the smallest main effect in two cases only; the thresholds' is smaller in the other two. |
| AG5 | Factorial | The P × I interaction is positive (the matched input gains more on the broader population), holding in at least three of the four cases. No three- or four-factor interaction exceeds 0.02 in absolute value. | Not met on its first clause. The P × I interaction on the mean is +0.004, −0.005, +0.001 and −0.016, with one interval excluding zero and that one negative: no synergy. It hides opposite signs by gas: negative for CH₄ in all four cases (−0.036 to −0.076, every interval below zero) and positive for H₂O and CO₂ (H₂O +0.040 and +0.054 at JWST precision). The second clause is met: no three- or four-factor interaction exceeds 0.009. |
| AG6 | Factorial | By gas: P is the largest main effect for H₂O and CO₂; I is the largest for CH₄; no cell brings NH₃ above 0.65 on the photochemical grid at either precision. | In part. The population is the largest main effect for CO₂ in all four cases and for H₂O in two (matching and architecture lead in the other two); for CH₄ the population leads in all four, not matching as expected, although matching adds +0.047 to +0.093 for CH₄. No cell brings NH₃ above 0.591 on the photochemical grid. |
| AG7 | Factorial | No cell exceeds the all-plus cell by more than 0.01 on the mean over the four cases. The cell that differs from it only in architecture (P+, I+, T+, A−) lies 0.02 to 0.06 below it. | Met. Averaged over the four cases the all-plus cell scores 0.678; the best other cell, all-plus without calibrated thresholds, scores 0.683; the cell that differs only in architecture lies 0.023 below (0.014 to 0.035 by case, the interval above zero in three cases and reaching −0.001 in the fourth). |
| AG8 | Factorial | On the 105 real labels at JWST precision the eight cells with P+ differ from one another by at most 6 labels, and none is separated from the haze+deck-retrained design. | In part. On the 105 real labels at JWST precision the eight cells with the broader population span 80.7 to 87.7, seven labels where six were expected; none is separated from the haze+deck-retrained design (83.0), and neither is any cell with matched input. |
| AG9 | Retrieval ladder | WASP-39 b at JWST precision: the best-fit χ² per measured bin falls by more than half from L0 to L5, and it stays above 2 at L5. | [[TODO: outcome not yet recorded]] |
| AG10 | Retrieval ladder | WASP-39 b: of the single relaxations, the aerosol rung (L3) moves the H₂O posterior median upward the most, by at least one decade; the free radius (L1) alone moves it by less than half a decade. | [[TODO: outcome not yet recorded]] |
| AG11 | Retrieval ladder | WASP-39 b at L5: p_present for H₂O exceeds 0.5 at JWST precision. At the Tier-1 σ it lies between 0.05 and 0.95, that is, the label is unresolved and no longer confidently misclassified. | [[TODO: outcome not yet recorded]] |
| AG12 | Retrieval ladder | WASP-39 b at L5: CO₂ is found with a bounded posterior at JWST precision, with its median within one decade of 10⁻⁴·⁵. | [[TODO: outcome not yet recorded]] |
| AG13 | Retrieval ladder | Spectra simulated from WASP-39 b's best L5 model at Tier-1 noise (20 draws): retrieved with L5, H₂O has p_present > 0.5 in at least 15 draws and > 0.95 in fewer than 10; retrieved with L0, p_present < 0.5 in at least 15. So the Tier-1 failure is mostly the model's, and Tier-1 data alone leave the label unresolved more often than not. | [[TODO: outcome not yet recorded]] |
| AG14 | Retrieval ladder | The methane planets (TOI-270 d, K2-18 b, GJ 1214 b) at JWST precision: p_present for CH₄ rises from L0 to L5 on TOI-270 d and K2-18 b and exceeds 0.5 at L5 on both; on GJ 1214 b it stays below 0.5 at every rung. | [[TODO: outcome not yet recorded]] |
| AG15 | Retrieval ladder | Taken together: the cause is graded model misspecification first (aerosols and mean molecular weight), prior second, information third. This expectation fails if widening the priors alone (L2 without L3 or L4) moves more labels across 0.5 than L3 does. | [[TODO: outcome not yet recorded]] |
| AG16 | Threshold curves | For POP-I under POP-III's prior on noise-free spectra, the unresolved share of every gas falls by at least 15 points between q = 0.95 and q = 0.80, and is below 25 % for every gas at q = 0.70. | Met. On the 955 noise-free planets under POP-III's prior the unresolved share falls from 32.5, 54.2, 44.2 and 31.9 % at q = 0.95 to 14.6, 22.7, 22.5 and 16.2 % at q = 0.80 (falls of 17.9, 31.5, 21.7 and 15.7 points; NH₃ clears the 15-point bar by 0.7) and to 9.1, 14.5, 15.0 and 9.8 % at q = 0.70. |
| AG17 | Threshold curves | The confidently misclassified share stays below 2 % of labels for every gas, population and prior at every q ≥ 0.80 on noise-free spectra, and below 6 % on the noisy realisations. | Not met. On noise-free spectra the confidently misclassified share stays at or below 1.5 % for every gas, population and prior at q ≥ 0.80, but on the noisy realisations H₂O reaches 8.0 % under POP-III's prior and 7.0 % under POP-I's own at q = 0.80, above the 6 % expected; the other gases are at 2.0-4.5 %. |
| AG18 | Threshold curves | The ordering of the populations holds at every q from 0.6 to 0.99: the Mission Candidate Sample under equilibrium chemistry has a smaller unresolved share than POP-I for every gas. | Met. The Mission Candidate Sample under equilibrium chemistry has the smaller unresolved share at every q from 0.60 to 0.99 for every gas; for CH₄ the gap narrows to 0.2 points near q = 0.62. |
| AG19 | Threshold curves | The share of the re-implemented classifier's clean errors that falls on unresolved labels is below one half for every gas at q = 0.70 (it is about four fifths at q = 0.95). | Met. At q = 0.70, 34.9, 37.9, 39.6 and 35.7 % of the re-implemented classifier's clean errors fall on unresolved labels (learners pooled; 39.0-43.0 % by majority vote), against about four fifths at q = 0.95; q = 0.70 is also the prior's own value for an absent label (0.71), so at that level the prior alone resolves absent labels. The matched ensemble's errors on POP-I were not split, because its per-planet verdicts there are not on disk. |

## Abbreviations and notation

AIRS, Ariel InfraRed Spectrometer; AUROC, area under the receiver operating characteristic curve; HST, Hubble Space Telescope; JWST, James Webb Space Telescope; KNN, k-nearest neighbours learner; k-NN distance, the mean distance to the 10 nearest training spectra; LRS, Low Resolution Spectrometer; MIRI, Mid-Infrared Instrument; MLP, multilayer perceptron; NIRCam, Near-Infrared Camera; NIRISS, Near-Infrared Imager and Slitless Spectrograph; NIRSpec, Near-Infrared Spectrograph (JWST's instrument, and also the name of one of Ariel's channels); PCA, principal component analysis; POP-I, the consortium's test population; POP-III, its training population; p_true, the posterior probability of a label's true class; RFC, random forest classifier; STScI, Space Telescope Science Institute; SVC, support-vector classifier; TESS, Transiting Exoplanet Survey Satellite; WFC3, Wide Field Camera 3; a, haze opacity at 0.35 µm as a multiple of the H₂ Rayleigh opacity; A₅, five-scale-height modulation; c, a multiple of the noise; D, D₁ and D₂, input disagreements of (eqS3); E, optical-excess score of (eqS4); balanced credit, the mean of the credit on present and on absent labels; f, the fraction of planets given a retrieval; h, the fraction of planets hazed; M, muting of (eqS2); q, the level of the posterior decision threshold; R, the amplitude ratio of (eqS5); Δχ², the chi-squared difference of (eqS1); S_b, σ_b, θ and δ, the model depth, noise, parameters and depth offset of (eqS1); s_twin, s_real and ε, the dispersions and mean error of (eqS2); s and ε in (eqS5), the dispersion and mean error of the measured bins; μ and s in (eqS4), the mean and standard deviation of the clean difference; T_eq, equilibrium temperature; T_eff, host effective temperature; Z, Bayesian evidence; split, a verdict of two learners each way.
