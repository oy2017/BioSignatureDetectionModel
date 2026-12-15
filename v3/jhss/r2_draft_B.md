<!-- r2_draft_B.md: condensed main-text blocks 3.4a, 3.6, 3.7 and three Discussion blocks. Sources: manuscript.md (line ranges in the notes), ../results/round3/r2_baselines.txt, ../results/round3/round3_ariel_tests.txt. -->

### 3.4a The re-implemented classifier on real JWST spectra

On real JWST spectra the re-implemented classifier found few of the present labels, and the reference retrieval under its training prior confidently recovered none at the Tier-1 σ. The results are descriptive (Section 2.4). On WASP-39 b at JWST precision [@24; @25], three of the four learners called H₂O present, and all four called CH₄, CO₂ and NH₃ absent. Both scored labels, H₂O present and CH₄ absent, were therefore right. They were fixed after the verdicts were known, and CO₂ and SO₂ were not scored (Section 2.4). Under Ariel Tier-1 noise at one transit, the learners reported H₂O in 58 % of draws with all inputs, 86 % without the three optical points and 100 % on its clear twin, a cloud-free H₂/He model at the published abundances.

The panel comprises 23 planets in 26 published reductions, with 64 scored labels, 38 absent and 26 present, so the all-absent answer scores 38. At JWST precision the re-implemented classifier was right on 36 absent labels and found 3 present ones, the H₂O of WASP-39 b, WASP-17 b and WASP-94A b. With a split counted as one half, it scored 43.5. At Tier-1 noise it found 3.1 of the 26 present labels on average and scored 39.6, 1.6 above the all-absent score. It called CH₄ absent or split on all eight reductions of the five methane-bearing sub-Neptunes [@31; @32; @33; @34; @35; @36; @86; @87]. On the fourth batch of 12 planets it called all 24 labels absent, equal to the all-absent score of 16 (Supplementary [[Table:S-panel]]).

The missed present labels have several candidate causes of differing evidential strength ([[Table:causes]]). Two were isolated by controlled comparisons. In the mask control, each clear twin was read through its reduction's coverage mask at the real errors. The classifier missed 11 of the 24 present labels with a twin on the twin itself, so coverage alone is enough to produce these misses. In the bin-replacement control, replacing the real bins below 1.95 µm with the twin's brought methane to a majority on all seven methane reductions with a twin. The same replacement turned 9 of 34 absent labels to present, and a methane-free twin's bins restored methane on three of the seven. Those inputs therefore set the verdict, but what differs in the real spectra at those wavelengths was not identified.

Feature amplitude is not established as a cause. Ten of twelve giant and Neptune-mass planets were muted by factors of 2.4 to 5.3 against their clear twins, 1.7 to 2.7 times beyond the most muted atmosphere the training population allows at their published composition. This muting co-occurred with the misses, but three facts prevent a causal reading. At another composition, with the highest cloud deck of the prior and H₂O at 10⁻⁵, the population reached the observed amplitude on all ten. The classifier's input is normalised, which removes amplitude. And a twin scaled to the real amplitude was found about as often as the unscaled twin at JWST precision (11 against 12 of 23 labels), and less often at Tier-1 noise (4 against 8). Muting is therefore an association at JWST precision and a plausible contributing cause at Tier-1 noise. The remaining candidates were not isolated by any test (Supplementary [[Section:S-muting]]).

**Table [[Table:causes]].** Candidate causes of the present labels that the re-implemented classifier missed on real spectra, with the evidence in this study and its grade. A cause is graded a demonstrated mechanism only where a controlled comparison isolates it, an association where it co-occurs with the misses, and a plausible explanation otherwise. Clear twins are cloud-free H₂/He models at each planet's published abundances. The controls are given in full in Supplementary [[Section:S-muting]].

| Candidate cause | Evidence in this study | Grade |
| :-- | :-- | :-- |
| Incomplete wavelength coverage and the flat fill | Clear twins read through each reduction's mask at the real errors: the classifier missed 11 of 24 present labels on the twin itself. | Demonstrated mechanism for these 11 labels |
| Inputs below 1.95 µm, including the three optical points | Replacing the real bins below 1.95 µm with the twin's restored methane on all seven methane reductions with a twin, and also turned 9 of 34 absent labels to present. | Demonstrated that these inputs set the methane verdict; the physical origin of the mismatch was not isolated |
| Feature amplitude below the training population's (muting) | Ten of twelve giants are muted by factors of 2.4 to 5.3 against their clear twins. A twin scaled to the real amplitude was found about as often as the unscaled twin at JWST precision (11 against 12 of 23 labels) and less often at Tier-1 noise (4 against 8). | Association at JWST precision; plausible contributing cause at Tier-1 noise |
| Abundances above the upper bound of the training range (10⁻²) | Fifteen of the 24 present labels with a twin have published abundances above 10⁻². No test varied abundance alone. | Plausible explanation |
| Model misspecification shared with the reference retrieval | The retrieval, which shares the classifier's forward model and prior, also read the panel's present labels as absent. | Association; the retrieval's assumptions are relaxed one at a time below |
| Stellar contamination | No correction was applied beyond each source paper's own, and all five methane planets orbit M dwarfs. No test was made on real spectra. | Plausible explanation |

<!-- words: 598 -->

### 3.6 Observational performance of the designs

On the real labels the matched ensemble was not separated from either of the two simpler designs at JWST precision, and with Tier-1 noise it led one of them by a margin whose interval nearly reaches zero ([[Table:real]]). The table gives the scores of the re-implemented classifier, the two principal baselines of Section 2.5, the matched ensemble and the fixed answer that every label is absent. The 105 labels were scored at JWST precision and the 88 with Tier-1 noise added through JWST coverage. A right verdict scored 1, a split or withheld verdict one half and a wrong one 0. The intervals are 95 % bootstrap intervals over planets.

These results are descriptive (Section 2.4). None of the scores was used to choose a design, but all the labels had been seen before the matched ensemble and the broad-population vote were developed.

At JWST precision the matched ensemble scored 84.0 of 105, against 83.0 for the haze+deck-retrained design and 86.0 for the broad-population vote, and neither paired difference excluded zero. All four designs were separated from the all-absent score of 64.0, the re-implemented classifier by 11.0 (4.0 to 18.5) and the other three by 19.0 to 22.0.

With Tier-1 noise the ensemble scored 63.4 of 88. It led the haze+deck-retrained design by 5.4 (0.3 to 10.5) and was level with the broad-population vote, at +0.5 (−2.0 to 3.2). The lower bound of the first interval is close to zero, and a few labels could move it. The ensemble exceeded the all-absent score of 54.0 by 9.4 (1.2 to 17.8), and no other design was separated from that score (Supplementary [[Table:S-real-baselines]]). The broad-population vote's difference from it, +8.9 (−0.1 to 17.8), has its lower bound at zero, so this does not separate the ensemble from that vote. On balanced credit, which weights present and absent labels equally, the broad-population vote scored above the ensemble at both precisions (0.814 against 0.788, and 0.690 against 0.682). The intervals in this section are not adjusted for the number of comparisons.

The ensemble's gain lay in present labels, and it lost absent ones ([[Table:real]]). With Tier-1 noise it gained 10.2 present labels over the haze+deck-retrained design and lost 4.8 absent ones. Against the all-absent answer it gained 17.3 of the 34 present labels and lost 7.8 of the 54 absent ones. The broad-population vote found 2.5 more present labels than the ensemble and lost 3.0 more absent ones. At JWST precision the ensemble got ten absent labels wrong, some of which have published abundances just below the 10⁻⁴ threshold (Supplementary [[Table:S-absent-errors]]).

The real-label scores of the sixteen factorial cells are in Supplementary [[Table:S-factorial-real]], and a split of the labels that was drawn after the scores were seen is reported in Supplementary [[Table:S-real-split]] only.

**Table [[Table:real]].** Scores on the real labels: total credit, credit on present labels, credit on absent labels, and balanced credit (the mean of the present and absent shares, 0.5 for any fixed answer). Lower part: paired differences in credit with 95 % bootstrap intervals over planets; an asterisk marks an interval that excludes zero; the other designs' differences from the all-absent answer are in Supplementary [[Table:S-real-baselines]]. Tier-1 values are means over noise draws, so the parts may differ from the total in the last digit.

| Design | JWST precision, 105 labels: total | present (of 41) | absent (of 64) | balanced | Tier-1 noise, 88 labels: total | present (of 34) | absent (of 54) | balanced |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| Re-implemented classifier | 75.0 | 14.0 | 61.0 | 0.647 | 55.8 | 3.3 | 52.5 | 0.535 |
| Haze+deck-retrained design | 83.0 | 24.0 | 59.0 | 0.754 | 58.0 | 7.1 | 51.0 | 0.576 |
| Broad-population vote | 86.0 | 32.5 | 53.5 | 0.814 | 62.9 | 19.7 | 43.2 | 0.690 |
| Matched ensemble | 84.0 | 30.0 | 54.0 | 0.788 | 63.4 | 17.3 | 46.2 | 0.682 |
| All labels called absent | 64.0 | 0.0 | 64.0 | 0.500 | 54.0 | 0.0 | 54.0 | 0.500 |
| Matched ensemble minus haze+deck-retrained | +1.0 (−8.5, +11.0) | +6.0 (−1.0, +14.5) | −5.0 (−12.0, +1.0) |  | +5.4 (+0.3, +10.5)* | +10.2 (+6.2, +14.7)* | −4.8 (−7.7, −2.3)* |  |
| Matched ensemble minus broad-population vote | −2.0 (−10.5, +7.5) | −2.5 (−7.0, +2.0) | +0.5 (−6.0, +9.0) |  | +0.5 (−2.0, +3.2) | −2.5 (−4.3, −0.6)* | +3.0 (+1.2, +5.0)* |  |
| Matched ensemble minus all-absent | +20.0 (+7.0, +33.0)* | +30.0 (+20.0, +41.0)* | −10.0 (−17.0, −4.0)* |  | +9.4 (+1.2, +17.8)* | +17.3 (+11.1, +24.1)* | −7.8 (−11.8, −4.3)* |  |

<!-- words: 458 -->

### 3.7 Consequences for target selection

A flag that detected the haze correctly lost more targets than no flag when its fallback shared the classifier's clear-atmosphere model: 71 against 29 of 359 CH₄ targets. The count comes from the selection simulation of Section 2.8, in which the 60 % of the POP-I planets ranked highest by a molecule's present-probability received Tier-2 slots. A target lost is a planet that carries the molecule and is not selected; 359 planets carried CH₄ and 364 carried H₂O.

**A correct flag routed to a fallback that shares the misspecification.** In a mixed population, a fifth of the planets carried a column-filling haze of 3 × 10⁷ m⁻³, and the 20 % of planets that a rule ranked most suspect were re-scored by a retrieval. The optical-excess flag detected the haze: its top 20 % held 98 % of the hazed planets and 1 % of the clean ones. Routed to the clear-model retrieval, which has no haze, it lost 71 of the 359 CH₄ targets (standard deviation 8 over 20 draws), against 29 (4) for the re-implemented classifier with no flag. For H₂O the losses were 94 against 73. Routed to the free-haze retrieval, the same flag lost 13 CH₄ targets. The Mahalanobis rule also lost 13, and an oracle that knows which planets are hazed lost 12, each with a standard deviation of 2. Clean planets that the budget reached were scored by the clean retrieval, an oracle-assisted choice. The stakes in this simulation were modest: the best ordering of the budget saved 16 methane targets (13 lost against 29), or 3 % of the Tier-2 queue.

The clear-model retrieval failed more confidently than the classifier under haze. It drove every abundance 3.5 to 4 dex towards the lower edge of the prior, recalled fewer than 1 % of the present CH₄ and H₂O labels, and gave p_true below 0.05 to 99 % of present labels. Of the planets whose CH₄ label was present and resolved at the 0.95 level on the clean spectrum, it recovered 2 of the 219 for which it completed. The free-haze retrieval recovered 222 of 224. Eighteen of the 954 clear-model retrievals did not complete. This is the aerosol misspecification known from retrievals of real spectra [@16; @116; @117]. The misfit was visible in the Bayesian evidence, which fell below the first percentile of the clean evidences for 99.6 % of hazed spectra, but not in the posterior a pipeline would read. With every hazed planet re-run under the free-haze model, no CH₄ target was lost, at about 520 core-hours against 127 for the budget. A gate on the evidence would select 99.6 % of those planets; the gate itself was not simulated. The free-haze model contains the simulated haze, so this repair is a best case (Supplementary [[Section:S-fallback]]).

**The diagnostic objective.** The rules for recognising unreliable verdicts met their objective only in part (Supplementary [[Section:S-decline]]). The routing method, an earlier design that sends flagged spectra to another input or design, was frozen and scored once on the 12 planets of the fourth batch. It scored 16.0 of 24 at JWST precision, equal to the re-implemented classifier and to the all-absent answer, with an interval on the difference from the classifier of −3.5 to 4.3. With Tier-1 noise it scored 15.9 against the classifier's 16.2, a difference of −0.2 (−2.3 to 2.0) (Supplementary [[Section:S-routing]]). Declining on the matched ensemble's confidence added little within a gas. With 70 % of the labels kept in each gas, declining the labels closest to the decision threshold added 0.007 to 0.045 of balanced credit on the two held-out grids. In four of the six grid cases (three grids at two precisions) this gain was not separated from that of the best decline rule on the re-implemented classifier. The optical-excess flag did not beat the Mahalanobis rule in the budget experiment, although it was more selective: the Mahalanobis rule's top 20 % held 73 % of the hazed planets and 7 % of the clean ones. Declining also cost targets. On clean spectra in one noise draw, sending the ensemble's 10 % least confident planets to the back of the queue lost 50 CH₄ and 65 H₂O targets, against 13 and 34 without declining.

Inside the simulator the two designs also differed in targets lost. At Ariel's coverage and Tier-1 noise, the matched ensemble lost fewer H₂O targets than the re-implemented classifier under every departure tested, and no fewer CH₄ targets on clean spectra (Supplementary [[Table:S-targets]]).

<!-- words: 746 -->

### 4.x Discussion blocks

**Finding unreliable predictions and correcting them are separate problems.** A diagnostic has a detector and a destination, and in this study they failed independently. The optical-excess flag placed 98 % of the hazed planets in its top fifth, and the outcome still depended on where the flagged spectra were sent. Sent to a retrieval that modelled the haze, the flag matched an oracle. Sent to a clear-atmosphere retrieval, it lost 71 methane targets where no flag lost 29, because that retrieval lacked the same physics and was more confident in its wrong answer. A flag should therefore be evaluated together with its fallback and by the decision it changes. Its detection score was the same in both cases.

The result was shown for one haze and one fallback. Its logic may extend further: a fallback built on the same simulator as the learned model can inherit the simulator's omissions, and here its greater cost gave no protection against them. Loss of calibration under dataset shift is known for classifiers [@51]. Here a Bayesian retrieval showed the same behaviour, with confident posteriors at wrong abundances. Its fit did reveal the failure, since the evidence flagged 99.6 % of the hazed spectra. A check of fit was, in this case, a better gate on the fallback than its posterior.

The four-gas retrieval on the photochemical grid is a second illustration. That grid's atmospheres carry other absorbers and mean molecular weights up to 20, which the retrieval's H₂/He model can match only by misplacing abundance. On the spectra of that grid that were retrieved, 89 at JWST precision and 90 at Tier-1 noise, the retrieval reached a pooled balanced credit of 0.540 and 0.523, against 0.777 and 0.649 for the matched ensemble on the same spectra (Supplementary [[Section:S-ensemble]]). This shows what misspecification costs a more expensive method. It does not show that classification outperforms retrieval, because no retrieval with a model suited to that grid was run.

<!-- words: 295 -->

**The diagnostic objective was only partly achieved.** One objective of this study was a diagnostic that recognises the classifier's unreliable verdicts and improves on existing rules. Section 3.7 shows that it was only partly achieved: the routing method gained nothing on new planets, declining on the matched ensemble's confidence added little, the optical-excess flag ordered a retrieval budget no better than the Mahalanobis rule, and declining cost targets.

Improving the classifier removed more error than recognising its unreliable verdicts did. On the two held-out grids the matched ensemble gained 0.116 to 0.154 of mean balanced credit over the re-implemented classifier, against at most 0.045 from declining. The factorial attributes most of that gain to the training population and the inputs (Section 3.5). The supported conclusion concerns where effort is best spent, on the training population and the inputs; it is not a new diagnostic.

<!-- words: 199 -->

**Beyond Ariel.** The decomposition does not depend on transmission spectroscopy. Any inference system that is trained on a simulator and used to make decisions can be audited by running the expensive method on the population the cheap one is tested on. Where the expensive method's model is adequate, this gives the share of answers the data resolve at a stated level under a stated population and prior, and the share of the cheap method's error that a reference rule removes. The two are different quantities (Section 3.3). A factorial then attributes a new design's gain to its parts, and a fallback can be tested for whether it shares the failure it is meant to repair. The audit was run on one classifier and its successor, so the procedure may transfer and these numbers do not.

**Limitations.** The reference retrieval is a reference rule under a stated model and prior, and every share in this paper inherits both. Its prior favours absent labels, so a present label reaches a p_true of 0.95 only at a Bayes factor of 48 and an absent one at 8. The shares come from noise-free spectra; on the classifier's noisy realisation of 200 planets they differed by up to 5.5 points in either direction, and 5.5-11 % of labels left the confidently recoverable category and 4.5-12.5 % entered it (Section 3.2).

The haze results rest on one density and one particle size, and on a fallback whose model was correct up to one parameter. That haze exceeds 1 % of the gas mass above about 0.05 Pa, so its upper layers are not physical. The classifier's failure was re-measured under three hazes confined in altitude or strength, but the retrievals and the budget experiment were not.

On the model grids every design was scored through a simplified observation operator; re-scoring a subset through the full conversion moved the gains by at most 0.008. The grids are themselves models. Two of them share a code and equilibrium chemistry, which may flatter a design trained on correlated chemistry, and the photochemical grid has no aerosols. Two factors of the factorial bundle several changes and were not split.

The real labels are literature labels at a fixed threshold, and all had been seen before the later designs were built, so every real-label result is post hoc and descriptive. JWST covers Ariel's grid only in part for every panel planet. The numbers are small: the eight methane reductions come from five planets, all orbiting M dwarfs.

The selection simulation ranks planets by one molecule's probability and models no observing cost or target priority, and some of its results rest on one noise draw. The payload noise model was checked against published values for AIRS only, so the noise of the optical points, on which the haze mechanism depends, is unchecked. The remaining limitations are listed in Supplementary [[Section:S-limitations]].

<!-- words: 541 -->

## Notes for the integrator

Word counts above include bold run-in headings, citation keys and tags; headings, tables and table captions are excluded.

**TODOs left in the text**

1. Section 3.6, last sentence: `[[TODO: cross-reference to factorial subsection]]`.
2. Caption of [[Table:real]]: paired bootstrap intervals for the vote minus all-absent and for the re-implemented classifier minus all-absent. `r2_baselines.txt` and `.csv` hold only the ensemble and the haze+deck-retrained design against all-absent. The scores themselves (86.0 and 75.0 against 64.0; 62.9 and 55.8 against 54.0) are in the table.
3. Discussion block "The diagnostic objective was only partly achieved": `[[TODO: factorial numbers]]`.

**Sources of the numbers, and numbers not found**

- 3.4a: manuscript.md lines 426-465 (Section 3.4), 125 and 1090 (WASP-39 b's labels; its H₂O is one of seven judgement calls), Table 2 line 139 (CO₂ and NH₃ ambiguous), 673 and 709 (ten missed labels also missed on the twin; 15 of 24 labels above 10⁻²), Table 10 (AIRS-only on the fourth batch), Table 16 (spots). Present and absent credit behind 43.5 is 7.0 and 36.5 (`r2_baselines.txt`), not quoted.
- Not found: the reason WASP-39 b's CO₂ is ambiguous under the label rule. Table 2 gives "amb." and log₁₀ −4.5; the text gives no interval. The block says "ambiguous under the label rule (published abundance about 10⁻⁴·⁵)". Please check the wording against `results/jwst_panel/label_sources.csv`.
- 3.6: every number is from `r2_baselines.txt`, sections "all, JWST" and "all, Tier-1"; balanced credit from the same sections. The ten wrong absent labels are from manuscript line 625.
- 3.7: Table 16 rows 651-652; Table 12 and lines 511-540 (71 against 29, 94 against 73, 13, 13, 12, standard deviations, 98 and 1 %, 73 and 7 %, 2 of 219, 222 of 224, 99.6 %, 520 and 127 core-hours); line 679 (16 of 359, 3 % of the queue); lines 482 and 657 (routing method, margin rule); `round3_ariel_tests.txt` line 2 and Table C1 row Y2 (50 and 65 against 13 and 34).
- The back-of-the-queue comparison (13 and 34 without declining) is one noise draw, whereas [[Table:targets]] gives the ten-draw means (16.2 and 30.9). The text says "in one noise draw". No ten-draw version was found.
- Not found: targets lost by the haze+deck-retrained design as a ten-draw mean. Table 16 has only its accuracy; Table E9 has one draw (21 / 53 clean, 24 / 79 under haze). [[Table:targets]] therefore lacks the principal comparator of R5.
- Discussion: 0.540, 0.523, 0.777, 0.649 from line 577 (the rerun with the temperature prior centred correctly, 89 spectra at JWST precision). 0.116 to 0.154 from `r2_baselines.txt` line 22; this is the mean over the four gases of the per-gas balanced credit on the two held-out grids, not the pooled credit of the old Table 13. 0.768 against 0.614 from line 661. "Four of six cases" is the complement of "interval excluded zero in two of six" (line 659).
- Limitations: Bayes factors 47 and 8 from line 90; the rest from lines 695-709 and 275-277.
- Supplementary tags are my inventions: S-conversion, S-panel, S-muting, S-absent-errors, S-real-split, S-fallback, S-routing, S-decline, S-noise, S-limitations.

**Claims changed for R5, R6, R8, R9, R10 (old, then new)**

- R9, muting. Old: "Most of the giant planets on the panel had smaller spectral features than any H₂/He atmosphere the population allows for them" given as the explanation of the misses. New: "Feature amplitude is not established as a cause"; an association at JWST precision and a plausible contributing cause at Tier-1 noise.
- R9, methane misses. Old: "In the operational sense of Section 2.5, these errors are recoverable." New: dropped; "Those inputs therefore set the verdict, but what differs in the real spectra at those wavelengths was not identified."
- R9, clean-spectrum classes. Old: "planets with CH₄ present and decidable on the clean spectrum" and the last row of Table 16 ("Errors recoverable / on undecidable labels"). New: "present and resolved at the 0.95 level on the clean spectrum"; the row is not reproduced.
- R9 and R1, the panel retrieved. Old: "one of the classifier's 16 wrong labels is recoverable, 6 are undecidable and 9 are misled". New: not carried over; the retrieval "confidently recovered no present label (9 unresolved and 17 confidently misclassified)", graded as an association.
- R8, WASP-39 b. Old: "the classifier agreed with the published composition on every label the literature decides". New: two labels scored, fixed after the verdicts, one a judgement; CO₂ and NH₃ not scored; SO₂ outside the labels.
- R8, post-hoc subset. Old: "it scored 35.0 of 41 against 29.5 on the labels outside the panel on which the routing method was built (+5.5; 0.5 to 10.5)". New: one clause, "reported in Supplementary [[Table:S-real-split]] and supports no claim here".
- R5, comparators. Old: "The routing method scored 57.9, so the gain was 5.6 (0.7 to 10.7)". New: "not separated from either simple baseline" at JWST precision (84.0 against 83.0 and 86.0); at Tier-1 noise ahead of the haze+deck-retrained design by 5.4 (0.3 to 10.5) and level with the vote; every score beside the all-absent score.
- R6, declining. Old: "What differs is the combination. Confidence rules that failed on the classifier worked on the ensemble". New: "The rules for recognising unreliable verdicts met their objective only in part", and the Discussion block of that name.
- R6, the flag. Old: "The score's advantage over the distance rules therefore lies in its recall and selectivity on the hazed planets". New: "did not beat the Mahalanobis rule in the budget experiment, although it was more selective".
- R10. Old: one sentence inside "Why confidence rules fail and when a shift flag helps". New: a named paragraph in 3.7, stated as the main finding of the subsection, and the first Discussion block.
- R7 (in the R10 block). Old: "A full retrieval scored below the matched ensemble at both precisions". New: "a second illustration ... It does not show that classification outperforms retrieval".

**Contradictions and points to check**

1. Planet count of the 17 further labels: Table 15 and Section 2.10 say 12 planets; `r2_baselines.txt` says 13 planets and 13 spectra (48 planets for all 105 labels). No count is stated in 3.6.
2. Mask control: Section 3.4 counts 11 present labels missed on the twin; the Discussion counts ten missed labels (the eleventh, WASP-94A b's H₂O, was found on the real spectrum). [[Table:causes]] states both.
3. Interval for the ensemble minus the haze+deck-retrained design over all 105 labels: `r2_baselines.txt` gives −8.5 to 11.0; `round3_real.txt` gave −9.0 to 11.5 (a different set of resamples). The newer file is used.
4. `r2_baselines.txt` reports two parenthesised values of Table 13 as not reproduced in the second decimal (0.4447 for 0.45, 0.2346 for 0.24). Neither is used here.
5. Section 2.6 says no free retrieval prints a CH₄ limit for WASP-39 b; `REVISION2_PLAN.md` section 9 says Niraula et al. print 10⁻⁵·⁵⁵. The block does not repeat the sentence and cites only [@29] for the CH₄ label.
6. The brief says "training ceiling of 10⁻²"; the style sheet lists "ceiling" as not used. The draft writes "upper bound of the training range".
7. Muting grade. The style sheet calls muting "a plausible contributing cause". The scaled-twin control at JWST precision (11 against 12) shows that scale alone did not produce the misses, so the grade there is "association". At Tier-1 noise the same control (4 against 8) is a controlled comparison on twins and could be read as demonstrated in simulation; it is held at "plausible" because the muting factor rests on the published composition and the counts are small.
8. The brief lists "departures at one strength" as a limitation. The stress test has a dose-response curve and the Ariel-coverage table two noise levels, so the Limitations block restricts the statement to the retrievals under haze and the budget experiment.
9. The Limitations block writes "shares of confidently recoverable labels are therefore upper bounds" for the old "recoverable shares are upper bounds". Please align with the identifiability section.
10. [[Table:real]] carries the paired differences as its lower rows so that 3.6 has one table, as the brief asks. The "17 further labels" include HST spectra, so "JWST precision" there means the spectra as delivered.
11. Present tense is used in the Discussion blocks for interpretation, past tense for results.
