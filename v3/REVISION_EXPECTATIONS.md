# Expectations for the revision, written before any run

> Note added 14 December 2026. "Pre-registered" and "committed" in this file mean that the author recorded these expectations in a timestamped commit of this repository before the runs. They were not registered with an independent registry. The commit time is the author's own record; the expectations AG1 to AG19 of the second revision were committed on 13 December 2026 and pushed to the public repository on 14 December, after most of their runs had finished.

Written 2026-10-16, before the JWST spectra were downloaded and before any identifiability or
diagnostic code existed. Companion to `REVISION_PLAN.md`; same practice as
`alfnoor_trust_expectations.md` and `PREREGISTERED_PREDICTIONS.md`: each expectation is scored
met or not met in the results, and misses are reported as misses. Labels follow the classifier's
convention (abundance above 10⁻⁴ unless stated); "the classifier" is the consortium design as
re-implemented, averaged over its four learners, as in the note.

## A. External validation on JWST spectra

### WASP-39 b (Carter & May et al. 2024 benchmark + Powell et al. 2024 MIRI)

A1. At JWST precision, all four learners report H₂O present, CH₄ absent and NH₃ absent at 10⁻⁴;
    the CO₂ verdict is split across learners (the published abundance straddles 10⁻⁴).
A2. Under Ariel Tier-1 noise at WASP-39 b's one transit (1,000 draws), the H₂O detection
    frequency exceeds 80 %, the CH₄ and NH₃ false-positive frequencies are below 20 %, and the
    CO₂ detection frequency lies between 30 and 70 %.
A3. Risk stated as a prediction: the real optical points (gray cloud, Na and K wings, optical
    slope) push at least one learner with all 104 inputs to call H₂O absent, and the variant
    without the photometric points does not. This is the haze failure mode of Section 3.3 seen
    in real data.
A4. The Mugnai band metric agrees with the classifier on H₂O (present) and CH₄ (absent).
A5. The H₂O and CH₄ verdicts are the same for every published reduction (Feinstein, Ahrer,
    Alderson, Rustamkulov, Carter benchmark, and the three MIRI reductions); the CO₂ verdict
    is not.
A6. The round-trip test (the benchmark model sampled at the JWST grids, noised, converted)
    changes no learner's verdict relative to the directly binned model, and changes the mean
    learner probability by less than 0.05.
A7. Masking the bins that carry absorbers absent from the training grid (SO₂ at 4.05 µm, CO at
    4.6 µm, Na and K in the optical) changes no verdict at JWST precision.

### The panel (labels from the survey of 2026-10-15; "amb." is not scored)

| Planet | CH₄ | H₂O | CO₂ | NH₃ | Expected verdicts at JWST precision | Expected trouble |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| TOI-270 d | present | amb. | present | absent | CH₄ present, CO₂ present, NH₃ absent | none: clear, quiet star |
| K2-18 b | present | absent | amb. | absent | CH₄ present, H₂O absent, NH₃ absent | haze + spots: all-input learners may miss CH₄ (A3 mode) |
| TOI-1231 b | present | amb. | present | amb. | CH₄ present, CO₂ present | clouds + haze + spot crossings: same risk |
| WASP-166 b | absent | present | present | amb. | CH₄ absent, H₂O present, CO₂ present | none expected |
| TOI-421 b | absent | amb. | absent | — | CH₄ absent, CO₂ absent | near-featureless: learners may call everything absent, which is correct here |
| HAT-P-18 b | absent | amb. | absent | absent | CH₄ absent, CO₂ absent, NH₃ absent | unocculted spots at 5.8 %: the all-input learners' verdicts move when the optical points are removed |
| WASP-107 b (AIRS only) | absent | present | amb. | absent | CH₄ absent, H₂O present, NH₃ absent | partial coverage; filled bins flagged |
| HD 189733 b (AIRS only) | absent | amb. | absent | absent | CH₄ absent, CO₂ absent, NH₃ absent | partial coverage |
| HAT-P-26 b (AIRS only) | absent | present | present | absent | CH₄ absent, H₂O present, CO₂ present, NH₃ absent | partial coverage; SO₂ present |
| GJ 3470 b (AIRS only) | amb. | present | present | absent | H₂O present, CO₂ present, NH₃ absent | partial coverage |

P1. Over the scored planet–molecule labels of the panel (about 30), the classifier at JWST
    precision agrees with at least 75 % (its clean in-simulator accuracy is 81 %).
P2. Its accuracy on the CH₄ positives (three planets) is lower than on the CH₄ negatives, and
    every CH₄ positive missed is recovered by the no-photometric or AIRS-only variant: the
    misses are the recoverable class.
P3. The three CH₄ positives (temperate sub-Neptunes around M dwarfs, high mean molecular
    weight) are flagged by the Mahalanobis and k-NN distance scores as outside the training
    distribution (above the threshold that declines 10 % of clean planets), while the hot
    giants (WASP-39 b, WASP-166 b, HAT-P-18 b, HD 189733 b) are not.
P4. HAT-P-18 b: removing the photometric points changes at least one learner's verdict on at
    least one molecule (spot contamination enters through the optical points).
P5. Under Ariel Tier-1 noise at each planet's MCS transit count, the detection frequency of a
    present molecule is above 50 % for the hot giants and below 50 % for at least one of the
    temperate sub-Neptunes (their Tier-1 noise is large).
P6. The NH₃ classifier produces no false positive on any panel planet at JWST precision.

## B. Identifiability

B1. The cheap Δχ² test and the nested-sampling posterior agree: Spearman correlation between
    Δχ² and logit P(X > 10⁻⁴) above 0.7 on the 200-planet calibration subset, for every
    molecule. (Kill criterion in the plan if not met.)
B2. On POP-I at Tier-1 noise, the fraction of planets whose label is undecidable at the
    calibrated 95 % level is between 10 and 30 % for CH₄ and CO₂, and between 20 and 40 % for
    H₂O and NH₃ (H₂O was the hardest molecule in the reproduction; NH₃ overlaps H₂O).
B3. The implied ceiling on accuracy is at least 8 points above the classifier's clean accuracy
    (81.1 %), so most of its clean errors are recoverable, not irrecoverable.
B4. Under haze at 3 × 10⁷ m⁻³, at least 70 % of the classifier's errors fall in the recoverable
    class (the retraining ceiling found 87 % of the loss reducible); under noise × 3, at most
    30 % do (13 % reducible); spots 20 % in between.
B5. The two methods of locating the information (the Δχ² contribution per channel and the
    input-variant test) agree that the molecular information of hazy planets sits in the AIRS
    bins.
B6. WASP-39 b at Tier-1 precision: H₂O at 10⁻⁴ is decidable; CO₂ at 10⁻⁴ is not (its abundance
    is within a decade of the threshold); CH₄ absence at 10⁻⁴ is decidable.
B7. Undecidable fractions fall with tier: Tier-2 counts halve them relative to Tier 1 for every
    molecule.

## C. The diagnostic

C1. Candidate (a), input-subset disagreement, or (b), the optical-excess score, has positive
    selective credit under haze 3 × 10⁷ m⁻³ and spots 20 % at the threshold that declines 10 % of
    clean planets (the five existing rules: −6.5 to −25.8).
C2. Candidate (d), predicted decidability, separates recoverable from irrecoverable errors on
    clean spectra with AUROC ≥ 0.75.
C3. In the Tier-2 selection simulation (600 slots of 1,000) under haze, classifier + diagnostic
    loses fewer than half the CH₄-bearing targets that the classifier alone loses, at a
    lost-target weight of 3.
C4. Neither (a) nor (b) has positive credit under noise × 2 or × 3 (nothing to recover); (d) does,
    by abstaining.
C5. The diagnostic fires on WASP-39 b for at least one learner if and only if A3 occurs, and
    fires on HAT-P-18 b (spots) and K2-18 b (haze); it does not fire on WASP-166 b.
C6. Across the lost-target weights 1, 3 and 10, the ranking of strategies in the selection
    simulation is unchanged.

## F. The amplitude flag through each planet's coverage, and physically confined hazes

Added 2026-10-30 after the four-reviewer pass, before either run (`amplitude_flag.py`, `haze_confined.py`). Earlier versions of the
flag were chosen after its panel values were seen; this rule is fixed here so that no further choice is made from the panel.

Rule. A reduction's ratio is the catalogue's five-scale-height modulation over the noise-corrected dispersion of its measured bins.
Its upper threshold is the largest ratio of any clear POP-I planet through that reduction's measured bins, and its lower cut is the first
percentile of POP-I with its own decks through the same bins. Every reduction with a measured dispersion gets a ratio, including the two without a
clear twin. Flagged planets go to the design retrained with haze; the rest take the shape flag. The 99th-percentile and AIRS-range forms are
reported as sensitivities and are not candidates to replace the rule.

F1. At least seven of the ten giants the census places beyond the prior stay flagged. At least one of the four planets within 0.25 of the old threshold drops out.
F2. The fixed-denominator panel score stays within 2 labels of the 53.5 of 66 scored with the full-bin threshold.
F3. The 95 % planet-bootstrap interval against AIRS-only everywhere still includes zero; the interval against the published classifier still excludes it.

Hazes: Lee-Mie 3 × 10⁷ m⁻³ below 1 Pa; power law at constant mixing ratio with slope 4 and log₁₀ σ₀(1 µm) of -29 and -28 (about 10³ and 10⁴ times H₂ Rayleigh).

G1. The optical-point mechanism survives: under each haze the all-input design loses more accuracy than the no-optical design, which loses more than the AIRS-only one.
G2. The all-input loss is smaller than the 17.7 points of the column-filling haze, between 5 and 15 points at the weakest of the three.
G3. The optical flag fires on fewer planets than the 100 % of the column-filling haze at the same clean threshold, between 40 and 95 % at the weakest.
G4. The AIRS-only design stays within 2 points of its clean accuracy under each haze.
G5. The design retrained on the column-filling haze recovers at least half of the all-input loss under each confined haze.

## H. The independent test of the frozen routing method (written 2026-10-30, before any fourth-batch label, spectrum or verdict was seen by the code or by me)

The rule under test is the one of section F (commit b09b253) as implemented at the commit that adds this section: the amplitude flag of `amplitude_flag.py`, with each new
reduction's upper threshold (largest ratio of any clear POP-I planet through its bins) and lower cut (first percentile of POP-I with its own decks through its bins); the shape flag at
the clean thresholds of `alfnoor_diagnostic.py`; the haze-retrained and AIRS-only learners already trained; a majority of four learners; right 1, split or withheld 0.5, wrong 0. Nothing is
retrained or re-thresholded on the fourth batch. New planets enter only through `jwst_panel.LABELS`, `jwst_panel.segments` and the catalogue. Labels come from the papers by the rule of the
manuscript's Section 2.6 and are committed before any verdict is computed. The batch is the set of planets the survey finds qualifying, all of them, whatever they turn out to do; planets
rejected are listed with the reason. The fourth-batch score is reported whichever way it goes.

On the 66 labels the method was built on, it gained 0.13 labels per label over the published classifier at JWST precision (8.5 of 66) and 0.04 at Tier-1 noise (2.7 of 66), and was not
separable from the AIRS-only input (+1.5, interval -1.5 to 5.7) or the haze+deck-retrained design (+2.0, -2.2 to 5.9). Expected on the fourth batch:

- H1. At JWST precision the method scores above the published classifier (difference > 0).
- H2. At JWST precision the method is within two labels, either way, of the AIRS-only input and of the haze+deck-retrained design.
- H3. The gain over the published classifier at Tier-1 noise is smaller than at JWST precision.
- H4. The method moves at most one label from right to wrong against the published classifier.
- H5. The amplitude flag fires on at least half of the giants among the new planets (planets above 0.1 Jupiter masses with a published H2/He-dominated atmosphere).
- H6. Any new methane-present label on an H2-dominated planet is called absent by the all-input design and present by the AIRS-only input.

## I. A method built for each reduction (written 2026-10-30, after the fourth batch was seen; no verdict of this design computed yet)

Reason: the frozen method fills unmeasured bins with a flat value and feeds learners trained on full-coverage spectra at another noise; five of the eight new present labels fail the mask control, so those learners could not read even a clear twin through that mask. This design removes that step. All 35 planets have been seen, so scores here are development scores; only unseen spectra or an independent simulator can confirm a gain.

Rule, fixed before the first run. For each reduction, four learners of the same kinds and settings per molecule, trained on the POP-III natives (the faithful and haze+deck sets pooled) binned to the same 104 bins, cut to that reduction's measured bins only with no fill, each spectrum's depth deviations rescaled by the ratio of the planet's five-scale-height modulation to the training planet's, with the reduction's own per-bin errors added as noise (in quadrature with the Tier-1 sigma at Tier-1). Label above 1e-4; majority of four; right 1, split 0.5, wrong 0. "matched" uses the z-score of the published design. "matched+amp" also draws a muting factor log-uniform in 0.1 to 1 on half the training rows, and gives the learners the logarithm of the spectrum's dispersion over its noise as one more input. matched+amp is the primary design.

Expected:
- I1. matched+amp finds more present labels than the frozen method on the 35 planets at JWST precision.
- I2. It raises the score on the fourth batch above 16.0 of 24 at JWST precision, with no more false present calls than the frozen method's 2.5 lost there.
- I3. Its AUROC at Tier-1 on the fourth batch exceeds the frozen method's 0.60.

Added before its first run, the same design for Ariel, where coverage is complete and one set of learners serves every planet (`matched_ariel.py`): the pooled natives at the Tier-1 noise of each training planet, the muting factor on half the rows, and the dispersion-over-noise input; scored as `pipeline_sim.py` on POP-I.
- I4. Clean accuracy within 3 points of the published design (81.2), and above it under haze3e7 by at least 5 points and under mute3.

## J. Confirmation of the per-reduction design on a forward model it never saw (written 2026-10-30, before any verdict on this grid)

Design under test: matched+amp of section I, unchanged. Comparators: published, AIRS-only, shape flag, haze+deck-retrained and the frozen method. Data: the Goyal et al. (2019) generic ATMO grid, rainout condensation (36,864 models from a different code, opacities and aerosol scheme; local condensation as a later sensitivity test). For each of the 35 reductions, 200 models drawn at random with grid temperature within 200 K of the planet's and the grid gravity nearest the planet's, rescaled to the planet by the grid's published scaling, binned to the 104 bins, passed through the reduction's mask with its real errors added (and the Tier-1 sigma at Tier-1). Truth: log10 of the mole fraction averaged over 0.1 to 100 mbar, above -4. Learners and thresholds as trained on the real run; nothing is refitted to this grid.

Primary measure: balanced credit, the mean of the credit on present and on absent labels, with right 1, split or withheld 0.5, wrong 0, over all molecules; 95 % bootstrap over planets. Expected:
- J1. matched+amp above the frozen method at JWST precision, interval excluding zero.
- J2. matched+amp above the frozen method at Tier-1, interval excluding zero.
- J3. matched+amp above AIRS-only and above haze+deck-retrained at JWST precision.
- J4. matched+amp's false-present rate no higher than the frozen method's at JWST precision.
Sensitivities fixed now: labels within 0.5 dex of the threshold removed; each molecule alone. These grid abundances are equilibrium values tied to temperature, so this tests a different forward model, not real atmospheres.

## K. Real spectra unseen by any design (written 2026-10-30, before any verdict on them)

Design under test: matched+amp of section I, unchanged, against the frozen method and the other designs. Spectra and labels: `independent_test.py` (LABELS), from `independent_data_survey.md`; provenance in `results/independent_test/SOURCES.md`. 17 labels on 12 planets (7 present, 10 absent): V1298 Tau c JWST (H2O present; CH4, CO2, NH3 absent), HAT-P-14 b JWST (CH4, CO2 absent), and HST G141 water on 11 planets. LTT 9779 b is not scored: its absent label and a companion paper's 3.1-sigma water disagree. Scored at the observed precision only; right 1, split or withheld 0.5, wrong 0. The HST labels are mostly TauREx retrievals of one water band, and absent there mostly means a flat spectrum, so the HST part tests water at G141 coverage and nothing more; the frozen designs must see it through a flat fill of about nine tenths of their bins, which is the handicap the new design was built to remove.
- K1. matched+amp scores above the frozen method on the 17 labels.
- K2. matched+amp's balanced credit is above 0.5 on the HST labels.
- K3. It finds at least 4 of the 7 present labels with at most 3 of the 10 absent labels wrong.

## L. Second round: a broader training population (written 2026-10-30, before its first run)

Sections I to K measured matched+amp. On the rainout grid it beat the frozen method at both noise levels, while on the 17 unseen real labels it did not clearly beat it, and absolute recall stayed low (0.40). The training population has CO switched off, no gas above 1e-2 and a single mean molecular weight near hydrogen, all of which real spectra and the grid violate. This round changes the population.

Development data: the rainout grid only, by the balanced credit of section J. The real spectra are not consulted for any choice in this round, though they have been seen; choices cannot be blind to what the earlier scores suggested. Candidates, in order: B, 8,000 new spectra of POP-III planets with CH4, H2O, CO2, NH3 and CO each log-uniform in -9 to -1, a third clear, a third with a Lee-Mie haze, a third with a grey deck at 5 to 500 Pa; B+bal, the same with classes balanced in training; B+bal+ens, adding a vote from the haze+deck-retrained design. The candidate with the highest balanced credit at Tier-1 on rainout is frozen and committed, then scored once on data no design has seen: the local-condensation grid, and the photochemical Crossfield et al. (2025) grid. The 107 real labels are then reported as they fall, as descriptive results.

## M. Corrections from the pipeline audit, and the third round (written 2026-10-30, before any of these ran)

An audit of the data path found errors. They are corrected here, for every design, frozen ones included, and every score is recomputed; earlier scores remain in the git history. The planets on which they were noticed are no longer unseen for any purpose.

Corrections. (1) `jwst_to_ariel.align_offsets` gave NRS1 and NRS2 separate offsets although the two detectors of one grating do not overlap, which put an artificial step between them; on TOI-270 d it reversed the 3.3 um CH4 contrast (+87 ppm in the published file, -110 after alignment; +83 in the independent Holmberg reduction). The detectors of a grating now share one offset. (2) WASP-107 b NIRCam and MIRI files give half-widths, read as full widths, which dropped 13 bins. (3) The Felix TOI-270 d files' fourth column is an instrument profile width, not a bin width, and is no longer read as one. (4) HIP 67522 b has 186 Earth masses in the catalogue; Thao et al. (2024) give 13.8, and `mcs_corrections.py` corrects it. (5) K2-18 b H2O in the Madhusudhan and Schmidt reductions were labelled absent on limits above 1e-4 (-3.06 and -2.44), against the stated rule; both labels are withdrawn, leaving 88 scored labels. Other findings were checked and left unchanged, GJ 3470 b NH3 among them (its 1-sigma upper bound -4.52 meets the rule).

Expectation for corrections alone: small. About +1 present label on the real panel, TOI-270 d CH4; HIP 67522 b CO2 absent may be recovered by the amplitude flag.

Third-round design, from two audit findings: in the training populations the target gas is usually the most abundant of the four because draws are independent, unlike the grid; and hard votes on an imbalanced population set a threshold nobody chose (grid CO2: AUROC .86, recall .18). Population C: 16,000 POP-III planets with temperature log-uniform in 250 to 2500 K; composition from FastChem (`generate_grid.Chemistry`), metallicity log-uniform -1 to +3 dex solar, C/O uniform 0.2 to 1.5, half equilibrium and half quenched; every gas then scattered by a normal of 0 to 1.5 dex (width uniform per planet), with a 15 % chance per gas of being replaced by a log-uniform draw in -9 to -1, standing for photochemistry and other disequilibrium; abundances capped at -0.3 and CO retained; a third clear, a third with a Lee-Mie haze, a third with a grey deck at 5 to 500 Pa. Mean molecular weight then follows from the composition.

Candidates: population C or C plus B, each with (a) the four-learner vote or (b) five multi-label neural networks with early stopping, each trained with three fresh noise and muting draws per row, averaged. Candidates of kind (b) use one threshold per molecule and reduction, set on held-out simulated spectra at that reduction's noise: the threshold giving the highest balanced accuracy among those with a simulated false-present rate of at most 10 %. Selection: highest mean of the balanced credit at JWST precision and at Tier-1 on the rainout grid, with the corrected masks. No real label is consulted for selection.

The choice is committed, then scored once on the local-condensation grid and on the photochemical Crossfield et al. (2025) grid, which no design has seen. Real labels are reported as they fall; they have been seen and cannot confirm. Chemistry in C makes verdicts partly follow correlations between gases, so a grid built on equilibrium chemistry may flatter it: the photochemical grid is the fairer test, and the false-present rate on labels outside a molecule's correlated range, and the band-masked control, are reported beside the score.

Expectations: on rainout, balanced credit above .70 at JWST precision and .65 at Tier-1 (matched+amp: .661, .597), with false-present no more than .15. M1: on local condensation it beats the frozen method at both precisions with the interval excluding 0. M2: on Crossfield it beats the frozen method at Tier-1 with the interval excluding 0; I rate this less likely than not to hold at the rainout size. M3: on the real labels, present credit rises above the method's without absent credit falling more than 3 labels. If M1 or M2 fails, the paper says so.

Addendum to M (written 2026-10-30, after the section L scores on the rainout grid with the masks before correction, before any third-round score): B+bal had the highest balanced credit of round two (JWST .762, Tier-1 .673; the method .641, .565), at false-present .139 and .157 (the method .067, .028). B+bal+ens scored lower (.712, .624). By the rule of section L, B+bal is that round's choice. It is refit on the corrected masks and joins the candidates of M under the same selection rule, with the same requirement of false-present no more than .15, which at Tier-1 it does not meet on the old masks. If the selected design exceeds .15, the paper reports that rate beside the score.

Selection under M (written 2026-10-30, before any verdict on either held-out grid): C+B-mlp is chosen, with the highest mean balanced credit on rainout, (.765 + .698) / 2 = .732, against C-mlp .724 and B+bal-vote .720. Its false-present rate is .107 at JWST precision and .109 at Tier-1. Its settings are frozen as in `round3_learner.py` at this commit. The vote candidates on C were not run: the rule's other four candidates already spanned the choice and the vote on C costs about 15 core-hours. M3 as written can already be read on the seen real labels: at JWST precision present credit rises from 22.5 to 30.0 and absent credit falls from 59.0 to 54.0, of 105 labels, so absent falls by more than the 3 labels allowed. M3 fails at JWST precision. At Tier-1, of 88 labels, present 7.2 to 17.3, absent 50.7 to 46.2, also more than 3.

Results under M, read once (written 2026-10-30). M1 met: on local condensation C+B-mlp minus the frozen method is +.137 (.110, .156) at JWST precision and +.105 (.089, .119) at Tier-1. M2 met, against my rating: on the photochemical grid +.115 (.089, .136) and +.133 (.120, .144). The false-present rate on local condensation, .173 at both precisions, exceeds the .15 limit; on the photochemical grid it is .081 and .116. All held-out verdicts are in `results/goyal_test/goyal_{local,crossfield}.txt`.

N. Two checks on that result, before they run. N1, stability: two further seeds of the whole design (networks and thresholds) on all three grids and the real labels; expectation, balanced credit moves by less than .01 and the real JWST score by no more than 2 labels of 105. N2, what the verdict reads: for each molecule the design is refit with that molecule's bands removed from the input (CH4 2.15-2.45, 3.1-3.7; H2O 1.3-1.5, 1.75-2.05, 2.5-3.0, 5.5-7; CO2 4.2-4.45; NH3 2.9-3.1, 5.8-6.5 um), at JWST precision. What survives comes from other bands and correlations between gases. Expectation: on the grids a clear part of the score survives, more for H2O and NH3 than for CH4 and CO2, since correlation is what the audit warned about; balanced credit stays above .5 for most molecules. The share of the gain over the frozen method that depends on the bands is reported with the score.

Results under N (written 2026-10-30; `results/round3/round3_checks.txt`). N1 narrowly missed: balanced credit moves by up to .011 across three seeds, the real JWST score from 83 to 86 of 105 (allowed 2); the unseen 12 and 17 planets do not move at all (19.0, 16.0). N2: on the grids most of the score survives removal of the main bands (rainout .736 of .765, local .678 of .711, photochemical .726 of .773), so most of the gain over the frozen method is not read from those bands. Removal leaves a molecule's other bands in the input, so this does not yet separate secondary bands from correlation between gases. On the real labels removal halves present credit (30.0 to 15.0 of 41; 15 lost, none gained) and leaves absent credit level.

N3, written before it runs: the photochemical grid gives each model's spectrum with one molecule's opacity removed and its chemistry unchanged (`rprs2_no_<gas>`). The frozen design, refit with the same seeds, reads these at both precisions. A "present" call on a spectrum without the gas's opacity can only come from other gases: call this the correlation rate, measured where the gas is truly above 1e-4. Reading the molecule's own absorption is the difference between the present rate on the full spectrum and the correlation rate. Expectation: correlation rate about .35 at JWST precision, against a full rate of .63, so somewhat more than half of what it calls present relies on the correlation; CH4 and CO2 lowest, H2O and NH3 highest. The result sets the wording of the claim: if the correlation rate is close to the full rate, the method is inference from chemistry rather than detection.

Result of N3 (written 2026-10-30): my expectation was wrong, in the design's favour. Where the gas is truly above 1e-4, at JWST precision, it is called present on .627 of full spectra and on .114 with that gas's opacity removed (expected .35); 82 % of present calls flip to absent. By gas, called present with opacity removed: CH4 .003 (.803 full), CO2 .152 (.682), H2O .159 (.582), NH3 .020 (.161). At Tier-1: .096 of .516. So the verdict mostly reads the molecule's own absorption, across more of the spectrum than the main bands of N2. About a fifth of present calls (a quarter for H2O and CO2) rest on other gases. This is one grid, without clouds or hazes; the same test was not run on the frozen method. `results/round3/counterfactual.txt`.

O. The design at Ariel coverage, before it runs: C+B-mlp at complete coverage, Tier-1 noise, scored on POP-I and the departures of `pipeline_sim.py`, as in section I. POP-I draws gases independently with a ceiling of -2, unlike C, and the threshold is set on C+B, so I expect clean accuracy below the published 81 %, perhaps 72 to 78 %, and a smaller loss under haze and clouds than the published 63.5 % at haze 3e7. If clean accuracy falls below 70 %, the design is not offered for Ariel's own population without retraining.

Result of O (written 2026-10-30): my expectation was wrong again, in the design's favour. On POP-I, C+B-mlp reaches 84.2 % clean (published 81.2 %; expected 72 to 78 %), 80.5 % at haze 3e7 (published 63.5 %, retrained haze+deck 73.6 %) and 74.6 % muted threefold (published 67.7 %). Recall rises most: clean 81.3 %, haze 3e7 59.2 %, against 63.8 % and 35.3 % for matched+amp. POP-I comes from the same forward model as training and was not used to select the design. `results/round3/round3_ariel.txt`.

P. Does the design's own probability mark unreliable verdicts (written 2026-10-30, before computing it)? On the held-out grids and the real labels: AUROC of the probability for the label, AUROC of the distance from the threshold for ranking errors, and accuracy on the most confident 70 %. Expectation: label AUROC above .85 on the grids and above .75 on the real labels; error-ranking AUROC near .70, higher than the .44 to .52 of the distance rules under haze but on a different shift; a gain of at least 5 points on the kept 70 %.

Q. Error classes of the design at Ariel coverage (written 2026-10-30, before computing them): by the clean-spectrum posterior of Section 2.5, on clean spectra and under the column-filling haze. Expectation: its gain over the re-implemented classifier is mostly recoverable errors removed, with the errors on undecidable labels falling little; under haze its recoverable errors are less than half of the re-implemented classifier's 675.

T. Recognising unreliable verdicts, against the existing rules, and the counterfactual for the routing method (written 2026-10-31, before computing them). On the two held-out grids through the real masks, the ensemble keeping its most confident 70 % of labels is compared with the re-implemented classifier keeping the 70 % each of the five existing rules accepts, and with no decline. Measure: balanced credit on the kept labels; 95 % bootstrap over planets. T1: the ensemble's kept labels score above every rule's at both precisions on both grids, with the interval against the best rule excluding zero. T2: the gain over its own undeclined score is smaller than the gain over the rules, since most of the difference is the learner. T3: for H2O its confidence adds under .02. T4: the routing method on the opacity-removed spectra of N3: its present rate falls by a share at least as large as the ensemble's 82 %, because it holds no correlated training, from its .399 at JWST precision.

Result of T (written 2026-10-31). T1 met: the ensemble's most confident 70 % beat the classifier with every rule by .117 to .173, each interval excluding zero; best rule k-NN distance throughout. T2 met: declining adds .010 to .039 to its own score. T3 not met, in its favour: .019 to .042 for H2O; it lowers NH3. T4 met: the routing method's present rate falls .354 to .020, 95 % of its calls flipping, against the ensemble's 82 %; own-absorption share .334 against .513.

U. What declining adds, and what a retrieval does on the grids (written 2026-10-31, before these run; a referee reading showed that section T mostly measures the learner).
U1, the same design with each rule: the five rules applied to the ensemble itself (margin about .5, spread of its five networks, k-NN distance, Mahalanobis distance and principal-component error in its own input), against its own distance from the threshold, at 70 % coverage on the held-out grids. Expectation: its own distance is within .01 of the best rule, not clearly above it.
U2, in selection: at Ariel coverage on the cases of Table 21, confidence decline to the back of the queue, against the same for the margin rule on the re-implemented classifier. Expectation: declining loses more targets than not declining, for both, and the ensemble loses fewer.
U3, under departures: the ensemble's error AUROC under each departure at Ariel coverage, against the margin rule on the classifier (.70 under haze). Expectation: within .05 of its clean value, unlike the classifier's collapse in selective credit.
U4, classes: AUROC of the ensemble's confidence for recognising undecidable labels on clean spectra, against the classifier's .59 to .77. Expectation: within .05.
U5, spread: ten test-noise draws of Table 21's selection. Expectation: 3 to 5 targets, so its lead on clean spectra (7 CH4, 17 H2O) holds.
U6, Ariel's configuration on other codes: the Ariel-coverage ensemble reads both held-out grids through all 104 bins at Tier-1 noise, against the re-implemented classifier and the haze+deck design. Expectation: a gain of at least .05 in balanced credit on both, interval excluding zero, smaller than through the JWST masks.
U7, retrieval on the photochemical grid: a fixed random 90 of its reduction-model pairs, retrieved with the clear model through each reduction's mask at JWST errors and at Tier-1 sigma (prior 1e-9 to 1e-1 for the four gases; CO off and the radius fixed, as the retrieval of Section 2.4). Verdict p >= .5. Expectation: at JWST precision, balanced credit above the ensemble's .773, at about 20 core-minutes a spectrum, because the model and the grid differ little without aerosols; at Tier-1 about level with it.

Results of U (written 2026-10-31). U1 wrong: at 70 % coverage the margin rule on the ensemble (distance of the probability from .5) beats its own distance from the threshold by .065 to .078 (intervals excluding zero), and spread comes second; the distance rules add nothing. Margin keeps balanced credit .786 and .713, .880 and .817, against .711, .636, .773 and .700 with no decline. On the real labels at JWST precision, .888 against .788. U2 met: declining to the back loses more targets for both designs, 50 and 65 against 13 and 34 on clean spectra. U3 in part: error AUROC .69 to .75 under departures, against .75 clean, three cases just beyond .05. U4 in part: .72, .66, .59, .79 (the classifier .71 to .77 for three molecules, .59 to .61 for H2O). U5 not met for CH4: over ten draws the ensemble loses 16.2 clean against the classifier's 16.0, so the one-draw lead (13 against 20) was noise; its lead under haze holds, 15.8 against 35.8. U6 met: through all bins at Tier-1, +.116 (.101, .129) and +.122 (.106, .134) over the classifier.

V. The margin rule as the design's diagnostic, chosen after U1 on the same grids, so its gain there is post hoc (written before these run). V1: on the rainout grid, where no decline rule has been scored, margin on the ensemble adds at least .05 to its balanced credit at both precisions, and more than the best rule adds to the classifier, the interval on the difference of increments excluding zero. V2: the same difference of increments on the held-out grids excludes zero. V3: at Ariel coverage under each departure, the margin's error AUROC stays within .05 of clean, and above the margin rule on the classifier (Table D3). V4: over ten draws, the ensemble loses fewer H2O targets than the classifier on clean spectra, by more than the spread.

Results of V (written 2026-10-31). Pooled over gases, V1 and V2 are met: margin on the ensemble adds .075 to .117, against .007 to .039 for the classifier's best rule, every interval on the difference excluding zero. That is mostly the mix of gases a pooled cut keeps, which was not foreseen. With 70 % kept within each gas (`checks/round3_margin_within.py`) margin adds .007 to .045, the classifier's best rule .006 to .033, and the difference is -.002 to +.026, excluding zero in two of six cases. V1 and V2 are therefore met only in part, and declining's own increment is not separated from the best existing rule. V3 in part: margin error AUROC .70 to .78 under aerosols and spots (classifier .64 to .78), .62 to .67 under extra noise and muting, below the classifier's .67 to .70. V4 met: on clean spectra over ten draws, H2O targets lost 30.9 against 47.3; CH4 16.2 against 15.4.

## W. Why declining adds little, and a stratified margin rule (written 2026-10-31, before running)

Seen before writing this: on the local grid at JWST precision the 30 % declined by the margin rule hold most present calls (CO2: 7 % of kept calls are present against 61 % of declined; NH3 3 % against 33 %), and balanced credit falls while accuracy rises. Margin is measured from a threshold capped at 10 % simulated false-present, so present calls sit near it. These grids have been seen, so this section is a post hoc diagnosis and cannot be a held-out result.

Rule: within each gas and precision, keep the most confident 70 % of present calls and, separately, of absent calls. The same stratification is applied to all five rules on the re-implemented classifier, and the best in sample is taken for it, as in round3_margin_within.py.

- W1. Stratified margin adds more balanced credit than the unstratified margin in at least 4 of the 6 grid-precision cases.
- W2. Stratified margin minus the classifier's best stratified rule: interval above zero in at least 4 of the 6 cases.
- W3. If W2 holds, the rule still needs a test on spectra not used to design it before the paper may claim it as a measured gain.

Correction to W (written 2026-10-31, after the first run): the opening paragraph is wrong about the mechanism. The margin rule is distance of the probability from .5, not from the threshold (U1). Calls on the rarer answer sit near .5, so a single scale declines most of them; thresholds capped at 10 % false-present are not the stated cause.

Results of W, seen grids, post hoc: W1 met in 6 of 6 (stratified adds .044 to .078, flat .007 to .045). W2 met in 5 of 6: difference from the classifier's best stratified rule +.034 to +.055; the photochemical grid at JWST precision has interval (-.007,+.055). W3 not yet tested.

## X. Identifiability under the second population (written 2026-11-01)

Seen before writing this: the run on 200 Mission Candidate Sample planets with FastChem equilibrium chemistry, clear, retrieved under the training prior, leaves 7-24 % of labels undecided against 30-57 % for POP-I on the same planets (`results/identifiability_mcs.txt`). The prevalence was run without a committed expectation.

Written before running: the four re-implemented learners, majority at 10^-4, on the same 200 spectra at Tier-1 noise (one draw, seed fixed in the script). X1: classifier accuracy is at or above its 74-85 % range on POP-I labels only for CO2 and NH3, whose labels are almost all absent. X2: the share of its errors falling on undecidable labels is below POP-I's four fifths, between 40 and 70 %. X3: its errors on decidable labels therefore outnumber those on undecidable labels for CO2 or NH3 only if it calls them present, which I do not expect.

Results of X (written 2026-11-01). X1 met: credit .97 for CO2 and NH3, .81 and .76 for CH4 and H2O. X2 met: .56 of errors on undecidable labels, against .88 for POP-I on the same planets by the same majority vote. X3 met: decidable errors do not outnumber undecidable ones for any gas, level for NH3. Errors on decidable labels rise from 17.5 to 42.5 per about 800 labels, though errors overall fall.

X4 to X6 (written 2026-11-01, before running): the matched ensemble at Ariel coverage, unchanged from round3_ariel.py, on the second population at Tier-1 noise, against the re-implemented classifier on the same noise draw. Its training population shares FastChem with this test, so this flatters it and is reported with that caveat. X4: on the 200 retrieved planets, its errors on decidable labels are at least 30 % below the classifier's 42.5. X5: its errors on undecidable labels are within 20 % of the classifier's 55.0. X6: over all planets of the population, balanced credit for CH4 and H2O is at least .02 above the classifier's, and false-present stays at or under 15 % for each gas.

Results of X4 to X6 (written 2026-11-01). Over ten noise draws, added after the first run because two draws of the classifier differed by nine errors. X4 met: errors on decidable labels 21.1 against 43.3, a fall of 51 % (draw 0, difference 20.0, interval 9.0 to 30.0). X5 met: errors on undecidable labels 58.1 against 56.0. X6 in part: balanced credit CH4 .883 against .839 and H2O .853 against .752, met; false-present .231 for CH4 and .251 for H2O, above 15 %, against .291 and .182 for the classifier. CO2 accuracy falls, .922 against .970, on a label present on 2 % of planets, while its balanced credit rises from .547 to .731.

Results of U7, first run (written 2026-11-02). Not met, in the other direction: on the photochemical grid the retrieval scores below the matched ensemble at both precisions. JWST, 77 of 90 spectra finished (13 hit the 3-hour limit): balanced credit .567 against .764, difference +.197 (+.128, +.269), bootstrap over planets; counting the timed-out spectra as no verdict, .554 against .773. Tier-1, all 90 finished: .554 against .649, +.095 (+.039, +.150). The routing method is level with the retrieval at Tier-1 (+.001) and above it at JWST (+.060, interval reaching -.010). `checks/grid_retrieval_intervals.py`.

A setup error found after this run, in the retrieval's favour to fix: each grid spectrum is rescaled to the target's scale height at the catalogue temperature, but the retrieval's temperature prior (0.7 to 1.05 of a centre) was centred on the grid model's own temperature. On 30 of the 77 JWST spectra the scale height the spectrum carries lies outside that prior; there the retrieval finds .18 of present labels, against .37 elsewhere. The retrieval also fills with H2/He, so it cannot fit the grid's high mean molecular weights (up to 15) except through its four gases; on spectra with a weight above 3 it finds .21 of present labels against .54. The second is the paper's retrieval as specified and stays; the first is an error.

U7b (written 2026-11-02, before the rerun): the same 90 spectra, noise draws and settings, with the prior centred on the catalogue temperature the spectrum was rescaled to. Expectation: the retrieval improves, most on the 30 spectra outside the old prior, but stays below the ensemble at JWST precision (the high-weight models still misfit), interval excluding zero; at Tier-1 the difference shrinks and may include zero. The first run stays reported.

Results of U7b (written 2026-11-03). With the prior centred on the catalogue temperature, 89 of 90 JWST spectra finished (one hit the limit) and all 90 at Tier-1. The retrieval did not improve: balanced credit .540 at JWST precision and .523 at Tier-1, against .773 and .649 for the ensemble on the same labels, differences +.236 (+.165, +.305) and +.126 (+.065, +.186); the routing method +.099 (+.029, +.166) and +.031 (-.030, +.094) over the retrieval. On the same 77 JWST spectra the rerun scores slightly below the first run, most on the spectra the change was meant to help, and between the two runs 4 to 15 of each gas's verdicts flip, so these retrieval verdicts are poorly determined under either prior. The diagnosis above was therefore wrong: the centring was not what held the retrieval back. The likelier cause is the misfit of a four-gas H2/He retrieval to photochemical atmospheres with other absorbers and heavier mean molecular weights. U7b: improvement not met; the ensemble's lead at JWST precision met; at Tier-1 the lead grew rather than shrank. Both runs are reported; the paper quotes the range of the two.

## AD. Checks prompted by a close read (written 2026-11-04, before running)

Four points raised by a careful reader: (1) p_true > 0.95 measures posterior assurance, not unfixable error; (5) the grid bootstrap resamples planets but not the reused source models; (4) grid truth is the unweighted mean mole fraction over 10-10⁴ Pa; (3) which design change drives the matched ensemble's gain. Results will be reported whichever way they fall, and the manuscript wording will follow them.

- AD1 (point 1). On the 200 noisy realisations, the noisy retrieval posterior read at p ≥ 0.5 is more accurate than the re-implemented classifier on every gas, by 5-15 points; the classifier's excess error over that rule is less than half of its total error on CH₄, CO₂ and NH₃.
- AD2 (point 5). A bootstrap crossed over planets and source models widens the intervals on the ensemble-minus-routing gain by a factor of 1.2-2 on both held-out grids; the four pooled gains still exclude zero; at most 3 of the 16 per-gas intervals reach zero.
- AD3 (point 5). On the photochemical grid, the ensemble's gain over the routing method is positive in every temperature, metallicity and C/O tercile at JWST precision.
- AD4 (point 4). Redefining grid truth with other pressure windows (1-10³ Pa, 10²-10⁵ Pa) or a log-mean flips at most 10 % of labels, mostly within half a decade of 10⁻⁴; the ensemble-minus-routing gain moves by at most 0.03, and the ensemble stays above the four-gas retrieval on the photochemical grid.
- AD5 (point 3, post hoc). The frozen four-learner vote on the broad population with balanced classes (B+bal-vote) scores between the routing method and the matched ensemble on the held-out grids, below the ensemble by at least 0.03 in at least 3 of the 4 grid-precision cases.
- AD6 (point 3). At Ariel coverage the re-implemented classifier's majority vote is within 2 points of its mean single-learner accuracy, so Table 16's comparison holds.
- AD7 (point 3). At the routing method's false-present rate, the ensemble's recall of present labels exceeds the routing method's on both held-out grids at both precisions.
- AD8 (Section 2.4, written before running). Minimising over the full opposite abundance class (10⁻⁹ to 10⁻⁴ for a present label, 10⁻⁴ to 10⁻² for an absent one) instead of at the 10⁻⁴ boundary, with the nuisance parameters re-optimised, on a fixed random 100 planets (400 labels) at Tier-1 precision on clean spectra: the full-class Δχ² is at most the boundary Δχ² by construction; it is lower by more than 0.1 on at most 10 % of labels, and the test's decidable/undecidable verdict at the calibrated thresholds changes on at most 5 % of labels.

Results of AD1 to AD7 (written 2026-11-04). AD1 met: on the 200 noisy realisations the noisy posterior read at p ≥ 0.5 beats the classifier by 6.4-9.6 points on every gas; the classifier's excess error is 38-48 % of its error (`results/excess_error.txt`). AD2 in part: all four pooled crossed intervals exclude zero, but they widen by only 1.05-1.29, below the predicted 1.2-2 in three of four cases; 0 of 16 per-gas crossed intervals reach zero, the lowest being photochemical CH₄ at JWST precision (+0.005, +0.120) (`results/round3/grid_crossed_bootstrap.txt`). AD3 met on point values: positive in every temperature, metallicity and C/O bin; the solar-metallicity bin at JWST precision (+0.042) has a crossed interval that includes zero (−0.038, +0.102). AD4 met except one clause: flips 1.0-4.5 % of labels; on the ATMO grid under the deeper window only 55 % of flips lie within half a decade; the gain moves by at most 0.017 and the ensemble stays above the retrieval under every definition (`results/round3/grid_truth_windows.txt`). AD5 not met: the frozen B+bal-vote scores 0.691, 0.608, 0.793 and 0.682 on the held-out grids, between routing and the ensemble in three of four cases and above the ensemble on the photochemical grid at JWST precision; the ensemble leads by +0.019 (−0.006, +0.039), +0.028, −0.020 (−0.047, +0.002) and +0.018, never by 0.03; the vote's false-present rate is 0.11-0.22 against the ensemble's 0.08-0.17 (`results/round3/ablation_vote.txt`). So most of the gain over routing lies in what the two candidates share. AD6 in part: majority minus mean single learner is within 2 points in 6 of 7 cases (confined haze −2.02); the ensemble still leads the majority by 1.3-18.5 points (`results/round3/ariel_majority.txt`). AD7 met: at the routing method's false-present rate the ensemble's recall is higher in 16 of 16 per-gas cases, pooled +0.12 to +0.28 (`results/round3/matched_fp_recall.txt`).

Results of AD8 (written 2026-11-04). Met on both clauses: minimising over the full opposite abundance range lowered Δχ² by more than 0.1 on 8.8 % of the 400 labels and changed the verdict on 0.8 % (3 labels, all decidable to undecidable). The gain does not come from the boundary restriction: 99 % of full-class optima lie at the boundary (none more than 0.16 dex inside), and all 35 labels that gained more than 0.1 did so with the molecule at the boundary, so the gain is the boundary optimiser's incomplete convergence on the nuisance parameters, with the full-class run's larger call budget (1,600 against 1,200). The monotone-band-depth argument holds; the stored Δχ² is overstated by optimiser noise on about 9 % of labels, which the paper already states as the direction of that bias (`checks/dchi2_full_class.py`, `results/dchi2_full_class.txt`).

## AE. The reference rule under the population's own prior (written 2026-11-04, before running)

AE1. The noisy-realisation retrieval of the same 200 planets, rerun under POP-I's own abundance prior (10⁻⁷ to 10⁻²) instead of POP-III's, read at p ≥ 0.5, still beats the re-implemented classifier on every gas; the classifier's excess error over it lies within 10 points of the 38-48 % found under POP-III's prior.

Results of AE1 (written 2026-11-04). Met: under POP-I's own prior the noisy posterior at p ≥ 0.5 beats the classifier by 6.4-9.6 points on every gas (reference error 6.5, 16.0, 10.5 and 10.0 % for CH₄, H₂O, CO₂ and NH₃); the excess is 38-55 % of the classifier's error, against 38-48 % under POP-III's prior, within 10 points on every gas (`checks/excess_error_popprior.py`, `results/excess_error_popprior.txt`).

## AF. Operating points, label rules, class-conditional calibration and the fallback's model choice (written 2026-11-04, before running)

- AF1. Retrieval against the ensemble on the 90 photochemical-grid spectra at a common false-present rate (the retrieval's posterior thresholded per gas to match the ensemble's false-present rate on the same spectra), and with the retrieval given its best possible per-gas threshold for balanced credit on those spectra (an upper bound it could not set itself): the ensemble stays above the retrieval at both precisions in both comparisons; the gap at the matched rate is at least half the gap at p > 0.5 (so at least 0.10 at JWST precision in the rerun, 0.05 at Tier-1).
- AF2. The ensemble, the routing method and the re-implemented classifier rescored on the real labels under the 65-label rule-consistent set, the 59-label judgement-free set, and one uniform rule across panel, fourth batch and the 17 further labels (any printed free-chemistry variant crossing 10⁻⁴ leaves the label unscored, as for the fourth batch): the ensemble's lead over the routing method at Tier-1 noise stays positive on every set; its interval excludes zero on at most two of the three sets.
- AF3. Class-conditional calibration of the Δχ² test (separate thresholds for truly present and truly absent labels, each from a logistic fit of 1[p_true > 0.95] on Δχ²): on clean spectra the recoverable share of the classifier's errors by the test moves to within 10 points of the posterior's for every gas (from 50 against 25 for CH₄ now); under haze and spots the majority of introduced errors stays recoverable by the class-conditional test; under extra noise the majority stays irrecoverable.
- AF4. On the 27 clean planets with both a clean-model and a free-haze retrieval, the two give the same label at p ≥ 0.5 on at least 95 % of the 108 labels, so scoring routed clean planets with the clean retrieval (an oracle-assisted model choice) changes the budget results by at most one target at f = 20 %.

Results of AF (written 2026-11-04). AF1 in part: at the ensemble's false-present rate the ensemble-minus-retrieval gap is +0.245 (0.168, 0.301) at JWST precision and +0.154 (0.024, 0.205) at Tier-1 in the rerun, so the matched-rate clause is met; with the prior's head start removed (Bayes factor above one) +0.214 and +0.067 (0.006, 0.134); with both methods at their best per-gas thresholds on the same spectra, macro-averaged over gases, +0.159 (0.093, 0.224) and +0.081 (0.023, 0.150), so the oracle clause is met at JWST precision but under the label-pooled score at Tier-1 the sign depends on the pooling (`checks/retrieval_operating_point.py`). AF2 met: the ensemble's lead over the routing method at Tier-1 noise is +6.0 (0.9, 11.1) on the 65-label rule-consistent panel with the fourth batch, +6.5 (1.6, 11.5) on the 59-label judgement-free set, +5.6 (0.7, 10.7) under one uniform rule across all three batches (67 labels) and +4.7 (0.0, 9.7) with weak limits treated as uninformative (76 labels); every lead is in present labels (`checks/real_label_rules.py`). AF3 in part: class-conditional thresholds (present 1.60-1.99, absent 0.26-0.68) bring the clean recoverable share to within 5-12 points of the posterior (CH₄ 36.8 against 25.3, the only gas beyond 10 points), with the residual on absent-label errors; introduced errors recoverable under haze 75/49/76/62 %, spots 68/53/42/67 %, deck 71/41/35/68 %, noise ×2 33/22/12/31 %, noise ×3 18/8/5/17 % for CH₄/H₂O/CO₂/NH₃, so the majority clause holds for CH₄ and NH₃ but not for H₂O under haze or CO₂ under spots, and the noise clause holds and strengthens (`checks/class_conditional_calibration.py`). AF4 met: 106 of 108 labels agree (98 %); substituting the free-haze retrieval on routed clean planets wherever it exists changes no draw of Table 12's f = 20 % column; the bound from the unrun planets is ±0.6 targets for the optical-excess and oracle orderings and up to ±20 for the confidence rules (`checks/fallback_model_choice.py`).

## AG. Second revision: the factorial, the retrieval ladder and the threshold curves (written 2026-12-13, before any of them ran)

Written for the decision of 13 December 2026 (`jhss/decision_2026-12-13.md`; plan in `REVISION2_PLAN.md`). These are the author's recorded expectations, timestamped by the commit that adds them (13 December 2026; pushed to the public repository on 14 December, after most of the runs had finished); they are not a registration with an independent registry.

Seen before writing: Table 13 and `results/round3/ablation_vote.txt` (the re-implemented classifier, the per-reduction design, the vote on the broad population and the matched ensemble on all three grids); a first pass today of the mean per-molecule balanced credit of those designs on the held-out grids (the ensemble leads the vote on the broad population by 0.031-0.054 and the haze+deck-retrained design by 0.089-0.130); and the existing retrievals of WASP-39 b (log-evidence −1,015 at JWST precision; H₂O at 10⁻⁵·⁰ and p_present 0.0006 at the Tier-1 σ, 0.031 with a free haze). No factorial cell other than those two corners has been trained, no ladder rung above the baseline has been run on a real spectrum except the free haze, and no threshold curve has been drawn.

### The 2⁴ factorial (E1)

Factors and levels as in `REVISION2_PLAN.md`, Section 2: population P, input and noise I, thresholds T, architecture A. Metric: mean over the four gases of the per-gas balanced credit, on the local-condensation and photochemical grids at JWST precision and Tier-1 noise (four cases). An effect "holds" when its crossed-bootstrap 95 % interval excludes zero.

- AG1. P has the largest main effect of the four in all four cases, between +0.04 and +0.10.
- AG2. I has a positive main effect, between +0.01 and +0.05, holding in at least three of the four cases, and larger at JWST precision than at Tier-1 noise on both grids.
- AG3. T has a positive main effect, between +0.01 and +0.05, and raises the false-present rate in every one of the eight trained configurations.
- AG4. A has the smallest main effect in absolute value, within ±0.03, in at least three of the four cases.
- AG5. The P × I interaction is positive (the matched input gains more on the broader population), holding in at least three of the four cases. No three- or four-factor interaction exceeds 0.02 in absolute value.
- AG6. By gas: P is the largest main effect for H₂O and CO₂; I is the largest for CH₄; no cell brings NH₃ above 0.65 on the photochemical grid at either precision.
- AG7. No cell exceeds the all-plus cell by more than 0.01 on the mean over the four cases. The cell that differs from it only in architecture (P+, I+, T+, A−) lies 0.02 to 0.06 below it.
- AG8. On the 105 real labels at JWST precision the eight cells with P+ differ from one another by at most 6 labels, and none is separated from the haze+deck-retrained design.

### The retrieval ladder on real spectra (E2)

Rungs L0 to L5 as in the plan: baseline; free radius; abundances to 10⁻⁰·³ with the mean molecular weight following; aerosols with the cloud top free up to 1 Pa; added absorbers; all together.

- AG9. WASP-39 b at JWST precision: the best-fit χ² per measured bin falls by more than half from L0 to L5, and it stays above 2 at L5.
- AG10. WASP-39 b: of the single relaxations, the aerosol rung (L3) moves the H₂O posterior median upward the most, by at least one decade; the free radius (L1) alone moves it by less than half a decade.
- AG11. WASP-39 b at L5: p_present for H₂O exceeds 0.5 at JWST precision. At the Tier-1 σ it lies between 0.05 and 0.95, that is, the label is unresolved and no longer confidently misclassified.
- AG12. WASP-39 b at L5: CO₂ is found with a bounded posterior at JWST precision, with its median within one decade of 10⁻⁴·⁵.
- AG13. Spectra simulated from WASP-39 b's best L5 model at Tier-1 noise (20 draws): retrieved with L5, H₂O has p_present > 0.5 in at least 15 draws and > 0.95 in fewer than 10; retrieved with L0, p_present < 0.5 in at least 15. So the Tier-1 failure is mostly the model's, and Tier-1 data alone leave the label unresolved more often than not.
- AG14. The methane planets (TOI-270 d, K2-18 b, GJ 1214 b) at JWST precision: p_present for CH₄ rises from L0 to L5 on TOI-270 d and K2-18 b and exceeds 0.5 at L5 on both; on GJ 1214 b it stays below 0.5 at every rung.
- AG15. Taken together: the cause is graded model misspecification first (aerosols and mean molecular weight), prior second, information third. This expectation fails if widening the priors alone (L2 without L3 or L4) moves more labels across 0.5 than L3 does.

Addition of 17 December 2026 to the simulated-spectrum test (not one of the 19 expectations; written after the ladder's results on the real spectra were seen and before any of these runs). AG13 draws its spectra from the best fit of L5, as recorded. That fit, now converged, has log H₂O = −4.15 at 819 K: water just below the label threshold, and a temperature inside the baseline's prior. The best-fitting rung is L6 (ln Z higher than L5's by 42), with log H₂O = −3.79 at 719 K, below the baseline's lower temperature bound of 819 K. A second set of 20 spectra is therefore drawn from the best fit of L6 with the same Tier-1 noise draws, and each is retrieved with L6 and with the baseline (spectra 100 to 119 in `results/ladder/ladder.csv`). Expected: with the baseline, p_present for H₂O is below 0.05 in at least 15 of the 20 and the median of the posterior medians lies within half a decade of −5.0, as on the real spectrum, because the temperature bound excludes the simulated planet. With L6, p_present exceeds 0.5 in at least 15, and the posterior median lies more than one decade above the simulated value in at least 10, as on the real spectrum at the Tier-1 σ (−1.65).

Note of 18 December 2026 on the sampler of the combined rungs (no expectation is changed). nestle finished every baseline and single-change run, 13 of the 16 combined-rung runs on the measured spectra, and 4 of the 11 combined-rung runs it began on simulated spectra; on the others its acceptance fell to one proposal in 1,100 to 16,700. Every combined-rung run, on measured and on simulated spectra, is therefore made with dynesty's random-slice sampling (45 slices, 100 live points, the same prior, likelihood and stopping rule; `ladder_rest.py`), and the combined runs that nestle finished are kept as a comparison. Seen before this decision: nestle's results on the measured spectra (above), the 20 baseline runs of the AG13 set (p_present below 0.05 in 19, median of the posterior medians −4.97), nestle's L5 runs of spectra 0 and 4 of that set (posterior medians −1.01 and −1.16, p_present 1.00), and a first version of the added set, simulated from nestle's L6 run: its 20 baseline runs (p_present below 0.05 in 19, median of the posterior medians −4.93) and nestle's L6 runs of spectra 100, 102 and 103 (posterior medians −1.26, −1.86 and −1.80, p_present 1.00). The added set is simulated again, from the best fit of the dynesty run of L6, with the same noise draws, and what is expected of it stays as written above; its simulated values of log H₂O and temperature are recorded here when that run is done, before the set's runs.

Recorded on 19 December 2026, before any run of the added set (the set's 40 runs wait behind the AG13 set's in `ladder_rest.py`; none had been started). The dynesty run of L6 on the WASP-39 b spectrum at JWST errors ended at 04:33 (1,088,239 likelihood calls, not stopped at a cap; ln Z = −494.94 ± 0.64, χ² per bin 8.73, posterior median log H₂O = −3.78 (−3.91 to −3.62), T = 703 K). Its best fit, from which the 20 spectra of the added set are simulated (`results/ladder/simulated_from_L6.npz`, spectra 100 to 119, the same Tier-1 noise draws), has log H₂O = −3.886 and T = 717.65 K. The simulated planet therefore has water above the label threshold of −4 by 0.11 decade and a temperature 101 K below the baseline's lower bound, as the first version had (−3.794, 719.22 K).

Note of 21 December 2026 on runs that do not repeat (no expectation is changed). Every combined-rung case on a measured spectrum is run twice independently: by nestle and by dynesty where nestle finished (13 cases), and by dynesty with two seeds where it did not (GJ 1214 b at JWST errors, L5 and L6; WASP-39 b at JWST errors, L5, whose second seed is added today). Rule, written before any run with more live points and before 11 of the 13 nestle and dynesty pairs existed: where the two runs of a case put a scored label in different categories at q = 0.95, or differ by more than 0.2 in the posterior probability that any of CH₄, H₂O, CO₂ or NH₃ exceeds 10⁻⁴, the case is run again with 400 live points (dynesty, 45 slices, the same prior, likelihood and stopping rule), the tables give that run, and the two runs with 100 live points are listed beside it in the supplement. Seen when this was written: the pair on WASP-39 b at JWST errors, L6 (probabilities within 0.01); the pair on GJ 1214 b at the Tier-1 σ, L5 (within 0.12, no category differs); and the two seeds of GJ 1214 b at JWST errors, L6, which do not agree (ln Z −41.25 ± 0.36 and −42.82 ± 0.34; highest ln L found −24.5 and −28.4; probability for H₂O 0.52 and 0.19, for CH₄ 0.18 and 0.01, so that the CH₄ label, scored present, is unresolved in one and confidently misclassified in the other). The second seed never reached the region above ln L = −27 that holds 0.39 of the first seed's posterior: 100 live points do not sample this posterior reliably, and the rule applies to this case. The second seed of GJ 1214 b at JWST errors, L5, was still running.

Note of 22 December 2026 on the rule of 21 December (the rule is not changed; `ladder_rows.py`, `repeats()`, applies it as written). State when this was written: 12 of the 16 combined-rung cases on the measured spectra have their two runs with 100 live points; the dynesty runs of K2-18 b and TOI-270 d at JWST errors (L5 and L6) and the second seed of WASP-39 b at JWST errors, L5, are still running. Eight pairs agree under the rule (largest difference in a probability 0.03 to 0.15, no scored label in two categories). Four do not. (1) and (2) GJ 1214 b at JWST errors, L6 and L5, by the probabilities (largest differences 0.34 and 0.27). Their runs with 400 live points are done: L6 gives ln Z −41.64 ± 0.18, highest ln L −24.38, probabilities H₂O 0.75, CH₄ 0.14, CO₂ 0.62, NH₃ 0.07, and 0.32 of its posterior lies above ln L = −27 (0.39 in the first run with 100 live points, none in the second); L5 gives ln Z −43.47 ± 0.18, highest ln L −25.35, probabilities H₂O 0.54, CH₄ 0.26, CO₂ 0.60, NH₃ 0.10, and 0.07 of its posterior lies above ln L = −27 (0.31 in the first run, none in the second). In both cases every scored label is unresolved in the run with 400 live points, and each of its four probabilities lies between or within 0.23 of the two runs with 100 live points; the weight of the best-fitting region is the quantity that 100 live points do not repeat. (3) WASP-39 b at JWST errors, L6: the probability for H₂O is 0.953 from nestle and 0.944 from dynesty, 0.01 apart and on the two sides of q = 0.95, so the label, scored present, is confidently recoverable in one run and unresolved in the other. (4) K2-18 b at the Tier-1 σ, L6: the probability for NH₃ is 0.027 from nestle and 0.063 from dynesty, 0.04 apart and on the two sides of 1 − q, so the label, scored absent, is confidently recoverable in one and unresolved in the other. The rule as written covers (3) and (4), although the note of 21 December listed pair (3) among those seen without remarking that its two probabilities straddle 0.95. It is applied as written: both cases are run with 400 live points, started today after this note, and the tables give those runs. No further rule is added for a run with 400 live points: it is not repeated, and where its category of a label differs from that of a run with 100 live points the text says so.

Note of 23 December 2026 (no rule is changed). The four dynesty runs at JWST errors on K2-18 b and TOI-270 d are done, so 15 of the 16 combined-rung cases have their two runs with 100 live points; the second seed of WASP-39 b at JWST errors, L5, and the run with 400 live points of L6 on the same spectrum are still running. Three of the four new pairs agree under the rule (largest difference in a probability 0.00, 0.10 and 0.04). The fourth does not: on K2-18 b at JWST errors, L6, nestle gives log CH₄ = −5.12 and log CO₂ = −5.39 with probabilities 0.21 and 0.21 (T = 404 K, ln Z = −217.88 ± 0.46), and dynesty gives −2.56 and −2.01 with probabilities 0.98 and 0.99 (T = 414 K, ln Z = −219.66 ± 0.47), at the same χ² per bin (3.91). The CH₄ label, scored present, is unresolved in one run and confidently recoverable in the other. The rule applies, and the case is run with 400 live points, started today after this note. The run with 400 live points of K2-18 b at the Tier-1 σ, L6, is done: ln Z −84.37 ± 0.17, probabilities CH₄ 0.60, H₂O 0.21, CO₂ 0.59, NH₃ 0.04, so the NH₃ label, scored absent, is confidently recoverable (0.959), as in nestle's run and by 0.02 in probability unlike dynesty's with 100 live points.

### Threshold curves (E3)

- AG16. For POP-I under POP-III's prior on noise-free spectra, the unresolved share of every gas falls by at least 15 points between q = 0.95 and q = 0.80, and is below 25 % for every gas at q = 0.70.
- AG17. The confidently misclassified share stays below 2 % of labels for every gas, population and prior at every q ≥ 0.80 on noise-free spectra, and below 6 % on the noisy realisations.
- AG18. The ordering of the populations holds at every q from 0.6 to 0.99: the Mission Candidate Sample under equilibrium chemistry has a smaller unresolved share than POP-I for every gas.
- AG19. The share of the re-implemented classifier's clean errors that falls on unresolved labels is below one half for every gas at q = 0.70 (it is about four fifths at q = 0.95).

Results of AG16 to AG19 (written 2026-12-13; `checks/threshold_curves.py`, `results/threshold_curves.txt`). AG16 met: on the 955 noise-free planets under POP-III's prior the unresolved share falls from 32.5, 54.2, 44.2 and 31.9 % at q = 0.95 to 14.6, 22.7, 22.5 and 16.2 % at q = 0.80 (falls of 17.9, 31.5, 21.7 and 15.7 points; NH₃ clears the 15-point bar by 0.7) and to 9.1, 14.5, 15.0 and 9.8 % at q = 0.70. AG17 not met: on noise-free spectra the confidently misclassified share stays at or below 1.5 % for every gas, population and prior at q ≥ 0.80, but on the noisy realisations H₂O reaches 8.0 % under POP-III's prior and 7.0 % under POP-I's own at q = 0.80, above the 6 % expected; the other gases are at 2.0-4.5 %. AG18 met: the Mission Candidate Sample under equilibrium chemistry has the smaller unresolved share at every q from 0.60 to 0.99 for every gas; for CH₄ the gap narrows to 0.2 points near q = 0.62. AG19 met: at q = 0.70, 34.9, 37.9, 39.6 and 35.7 % of the re-implemented classifier's clean errors fall on unresolved labels (learners pooled; 39.0-43.0 % by majority vote), against about four fifths at q = 0.95; q = 0.70 is also the prior's own value for an absent label (0.71), so at that level the prior alone resolves absent labels. The matched ensemble's errors on POP-I were not split, because its per-planet verdicts there are not on disk.

First results of the baseline re-analysis (2026-12-13; `checks/r2_baselines.py`, `results/round3/r2_baselines.txt`; post hoc, no expectation). On the mean of per-gas balanced credit the frozen matched ensemble leads the haze+deck-retrained design by 0.089-0.130 and the vote on the broad population by 0.031-0.054 on the four held-out cases, every crossed interval above zero. On the real labels it is not separated from either at JWST precision (84.0 of 105 against 83.0 and 86.0; all-absent 64.0); at Tier-1 noise it leads the haze+deck-retrained design by 5.4 (0.3 to 10.5) of 88 and is level with the vote (+0.5; −2.0 to +3.2). Two present-credit entries of Table 13 are one unit off in the second decimal (0.45 for 0.44, local condensation at Tier-1 noise, matched ensemble; 0.24 for 0.23, photochemical at JWST precision, re-implemented classifier).

Results of AG1 to AG8 (written 2026-12-13; `factorial.py`, `checks/factorial_effects.py`, `results/factorial/factorial_effects.txt`; three training seeds at equal training-set size, 3,809 spectra per population; effects on the mean of per-gas balanced credit, in the order local condensation at JWST precision and Tier-1 noise, photochemical at JWST precision and Tier-1 noise). Totals: three met, three in part, two not met.
- AG1 met. The population has the largest main effect in all four cases: +0.081, +0.064, +0.086 and +0.073 (every interval above zero; seed range at most 0.004).
- AG2 met. Input and noise matching adds +0.040, +0.022, +0.033 and +0.029, every interval above zero, more at JWST precision than at Tier-1 noise on both grids.
- AG3 not met. Calibrated thresholds add +0.012, +0.004, +0.009 and +0.004, below the 0.01 expected in three cases and with the interval above zero in two; they raise the false-present rate in only 4 or 5 of the 8 trained configurations, because on the broader population the uncalibrated cells already call present more often than a 10 % cap allows and calibration lowers their rate (the P × T interaction is −0.011 to −0.014, every interval below zero).
- AG4 in part. The architecture's effect is within ±0.03 everywhere (+0.011, +0.018, −0.000, +0.014; above zero in three cases), but it is the smallest main effect in two cases only; the thresholds' is smaller in the other two.
- AG5 not met on its first clause. The P × I interaction on the mean is +0.004, −0.005, +0.001 and −0.016, with one interval excluding zero and that one negative: no synergy. It hides opposite signs by gas: negative for CH₄ in all four cases (−0.036 to −0.076, every interval below zero) and positive for H₂O and CO₂ (H₂O +0.040 and +0.054 at JWST precision). The second clause is met: no three- or four-factor interaction exceeds 0.009.
- AG6 in part. The population is the largest main effect for CO₂ in all four cases and for H₂O in two (matching and architecture lead in the other two); for CH₄ the population leads in all four, not matching as expected, although matching adds +0.047 to +0.093 for CH₄. No cell brings NH₃ above 0.591 on the photochemical grid.
- AG7 met. Averaged over the four cases the all-plus cell scores 0.678; the best other cell, all-plus without calibrated thresholds, scores 0.683; the cell that differs only in architecture lies 0.023 below (0.014 to 0.035 by case, the interval above zero in three cases and reaching −0.001 in the fourth).
- AG8 in part. On the 105 real labels at JWST precision the eight cells with the broader population span 80.7 to 87.7, seven labels where six were expected; none is separated from the haze+deck-retrained design (83.0), and neither is any cell with matched input.
Not among the expectations: the all-plus cell trained on 3,809 spectra is within 0.008 of the frozen matched ensemble trained on 23,111 in all four cases, so the gain is not one of training-set size. Every one of the sixteen cells is above the all-absent score on the real labels at JWST precision.
