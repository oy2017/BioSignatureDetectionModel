# Response to the reviewer's comments (second revision)

Manuscript: "Separating recoverable from irrecoverable errors in Ariel Tier-1 molecular classification: a new design tested on model grids and James Webb Space Telescope spectra" (JHSS; revise and resubmit, 13 December 2026). Resubmitted under the title "{{TITLE}}".

As the editor's message asks, this file lists verbatim each comment of the reviewer's report, with how and where the revised manuscript addresses it. The report is quoted in full and in its own order; its paragraphs are numbered here as Comments 1 to 12, with its opening and closing paragraphs. Section, table and figure numbers refer to the revised manuscript; "Supplementary" refers to the Supplementary Material submitted with it. Three things changed throughout and are referred to below instead of being repeated: the terminology (Comment 1), the organisation of the paper around three sources of error (Comment 12), and the length (Comment 11).

Two new experiments were run for this revision, the factorial of Comment 3 and the retrieval study of Comment 2, and two re-analyses of existing results, the threshold curves of Comment 1 and the baselines of Comment 4. For each, the expected outcome was recorded in the repository before the run (Comment 10), and the outcomes are reported whether or not they matched: of the 19 expectations recorded for this revision, seven were met, three were met in part and nine were not met.

---

## Opening paragraph

*"{{R0}}"*

**Response.** I thank the reviewer for the careful reading and for recommendations that changed what the paper is about. Each remaining issue is answered below.

## Comment 1. Recoverable and irrecoverable errors

*"{{R1}}"*

**Response.** Accepted in full. The reviewer's reading is correct: the analysis measures posterior assurance under a stated model and prior, and the manuscript's own result, that a reference rule removes 38-48 % of the classifier's error on the same noisy spectra, contradicts the word irrecoverable.

1. *Terminology.* The words recoverable, irrecoverable, decidable, undecidable and misled no longer describe labels or errors anywhere in the manuscript or the supplement. A label is now confidently recoverable (the posterior probability of its true class, p_true, exceeds a threshold q), unresolved (p_true between 1 − q and q) or confidently misclassified (p_true below 1 − q), always "under the stated model and prior". The title no longer names the old distinction.
2. *Continuous threshold.* The prevalence of the three categories is now shown as a function of q from 0.5 to 0.999 for every population and prior that was retrieved: the test population under the training prior on noise-free and on noisy spectra, the same under the test population's own prior, the Mission Candidate Sample under equilibrium chemistry, the free-radius retrieval and the hazed population ({{Figure:threshold}}), with the shares at q = 0.80 and 0.95 tabulated ({{Table:categories}}) and the full curves in the supplement. The curves are steep: for H₂O the unresolved share is 54 % at q = 0.95, 23 % at 0.80 and 15 % at 0.70. The distribution of p_true itself is shown, so that a label at 0.94 and a label at 0.50 are no longer counted alike. The classifier's errors are split by category at every q as well: about four fifths fall on unresolved labels at q = 0.95 and about half at q = 0.80 (Section 3.3; every q in Supplementary Table S27).
3. *Claims withdrawn.* The statements that the retrieval "set the limit" and the Conclusion's "limit set by the spectra" are removed. The retrieval is described as a reference rule under a stated model and prior, and Section 2.3 states that the categories measure posterior assurance and not the information content of a spectrum, and that the reference rule is not a bound on any classifier. The classifier's excess error over that rule is presented as the measure of inference inefficiency.

One result of the new curves is reported although it went against the recorded expectation: on noisy spectra up to 8 % of H₂O labels are confidently misclassified at q = 0.80, where under 6 % was expected.

**Where.** Title; Abstract; Section 1; Section 2.3; Section 3.2 with {{Figure:threshold}} and {{Table:categories}}; Section 3.3; Sections 4 and 5; Supplementary Section S3.

## Comment 2. The reference retrieval on real spectra

*"{{R2}}"*

**Response.** Done as a new experiment, described in Section 2.7 and reported in Section 3.4. The reference retrieval was repeated with each assumption the reviewer names relaxed in turn, then all together, and once more with the temperature prior widened (ten retrievals, called rungs, {{Table:rungs}}). It was run on WASP-39 b and on three methane-bearing sub-Neptunes (TOI-270 d, K2-18 b and GJ 1214 b), each at the spectrum's JWST errors and at Ariel's Tier-1 σ: 68 retrievals on measured spectra, all carried to the sampler's stopping rule. Two sets of 20 simulated spectra were then retrieved with the baseline and with the relaxed model.

*(a) The origin of the failure on WASP-39 b.* At JWST errors the baseline does not fit the spectrum (χ² per bin 19.3). Its water posterior is narrow at 10⁻⁵·⁰, a decade below the threshold, and its temperature lies against the lower bound of its prior, 819 K. Freeing the radius and adding a haze improve the fit by 434 and 88 in ln Z and do not move the label. The wide abundance prior, a higher cloud top and the added absorbers change neither. Only the widened temperature prior moves the label: with every relaxation together (L6) the temperature falls to 703 K (667 to 726), inside the published range, and water rises to 10⁻³·⁷⁷ (10⁻³·⁹² to 10⁻³·⁶¹), at the lower edge of the published retrievals, with a probability of 0.94 of exceeding the threshold. No rung fits the JWST spectrum within its errors (lowest χ² per bin 8.7).

*(b) JWST precision against Tier-1 precision.* At the Tier-1 σ every rung fits the same spectrum, the evidence does not separate the rungs, and the label follows the assumptions: confidently absent in the baseline, 0.86 with the wide temperature prior, 0.49 with the haze, and confidently present, at 10⁻¹ to 10⁻², in the combined rungs.

*(c) The methane planets.* On TOI-270 d CH₄ is recovered at every rung at JWST errors, and the missing haze explains the failure on CO₂. On K2-18 b no relaxation improves the fit, and CH₄ stays near 10⁻⁵ until the temperature prior is widened, when a second solution with CH₄ near 10⁻²·⁴ fits equally well. It holds 0.44 of the posterior, so the label becomes unresolved and is not recovered. On GJ 1214 b the baseline already fits the flat spectrum, and the combined rungs turn two confident misclassifications into unresolved labels.

*(d) Published constraints and Radica et al.* The posteriors are set beside published retrievals in Section 3.4 and Supplementary Section S15, and Section 3.4 has a paragraph on the comparison with Radica et al. The contrast with Radica et al. is one of question and of conditions, and the two studies agree where they overlap. Their retrieval uses the model that generated their spectra, frees the radius, the aerosols and nine gases, and counts a molecule as constrained when its posterior is bounded away from the lower edge of the prior. By that criterion the baseline here also constrains water on WASP-39 b; by the abundance-class criterion of this paper it is confidently wrong. Their benchmark planet has water at 10⁻²·⁵, far above the threshold, where a bounded posterior also resolves the label. The noise levels are also defined differently. Their Tier 1 is a signal-to-noise level, which WASP-39 b reaches in less than one transit (about 0.3 of a transit in their figures); the Tier-1 σ used here is that of the one transit that the Mission Candidate Sample assigns to the planet, which in their terms lies between Tier 1 and Tier 2. The first simulated set of this revision shares their condition of a retrieval with the generating model, at a water abundance about 45 times lower and close to the threshold, and there the posterior lay one to three decades above the simulated value. No spectrum was simulated at their abundance, and the manuscript says so. [[TODO: the control at the water abundance of Radica et al. is running (note of 31 December; spectra 200 to 204, rows in ladder_control.csv); this sentence is to be rewritten from its outcome, as that note fixes.]]

*(e) The verdict among the three causes.* All three occur, and the ladder says where. On WASP-39 b at JWST errors the label was set by a restrictive prior, the temperature bound, inside a misspecified model. On TOI-270 d the cause was misspecification, the missing haze. On GJ 1214 b, and on every planet at the Tier-1 σ, the spectrum carried too little information to overrule the model and its prior, which then set the label. This agrees with the reviewer's reading of the probability of 0.0006: it is confidence that comes from the assumed model and prior, and not a lack of information alone, which would have left the label unresolved. The simulated spectra show it: for two simulated planets with water at 10⁻⁴·¹⁵ and 10⁻³·⁸⁹, the baseline returned about 10⁻⁵, and the relaxed model returned medians of 10⁻¹·³ and 10⁻¹·⁸ and called water present with confidence in 16 and 18 of the 20 noise draws. At Tier-1 noise the retrieved abundance was set by the model and its prior. Relaxing the model therefore did not make the retrieval a reference at Tier-1 precision, and the manuscript now says so in Sections 3.4 and 4. The relaxed-model runs on the simulated spectra were made with 400 live points, after a check showed that 100 were too few for one spectrum; the check and both sets of runs are in Supplementary Section S15 (Table S34). [[TODO: the set simulated from L6 is being run again with 400 live points (note of 29 December); every number and statement about that set with L6, here, is from the runs with 100 live points and is to be rewritten from the new runs.]]

*(f) Expectations.* Seven outcomes were recorded before the ladder ran. One was met and six were not; the largest surprise was that the temperature prior, and not the aerosols, was the lever on WASP-39 b. All seven are reported in Section 3.4 and Supplementary Section S16.

*(g) The sampler.* The combined rungs have 13 to 15 free parameters, and the first sampler could not finish three of them. Every combined rung was therefore run with a second sampler (slice sampling), and each was run twice independently. A rule recorded beforehand sent the five cases whose two runs disagreed to a run with four times as many live points, and those runs are the ones reported. The supplement lists every run (Supplementary Table S33).

**Where.** Sections 2.7 and 3.4; {{Table:rungs}}, {{Table:ladder}} and {{Figure:ladder}}; Section 4; Supplementary Section S15 (Tables S28 to S34).

## Comment 3. The source of the matched ensemble's improvement

*"{{R3}}"*

*"{{R4}}"*

**Response.** Done as specified. All sixteen configurations were trained and scored by one script on identical held-out spectra (Section 2.6; Section 3.5; {{Table:factorial}}; {{Figure:factorial}}).

1. *Design.* The four factors are the reviewer's: the original population against the broader chemically correlated one (called the combined population in the manuscript), fixed against observation-matched inputs and noise, original against calibrated thresholds, and the four conventional learners against the network ensemble. Thresholds are applied after training, so eight trained configurations give the sixteen cells. Every configuration trains on the same 85 % of its population and reads the same grid spectra with the same noise draws. To keep computational budgets comparable, the combined population was subsampled to the 3,809 spectra of the original one; a full-size run is reported beside it and reproduces the frozen matched ensemble exactly. Each configuration was trained with three seeds.
2. *Metric.* Performance is reported for each molecule, and the primary aggregate is the mean of the per-molecule balanced scores, as requested. It is the primary metric throughout. Where a pooled score is still quoted it is named, and Section 3.5 states that the ensemble's lead over the four-learner vote on the broad population (the broad-population vote) is smaller on the pooled score, where its interval excludes zero only in the two Tier-1 cases.
3. *Main effects* (the four held-out cases: two grids at two precisions). Population +0.064 to +0.086, the largest in every case; input matching +0.022 to +0.040; architecture −0.000 to +0.018; thresholds +0.004 to +0.012. All intervals for population and matching exclude zero.
4. *Interactions.* Population realism and instrumental matching do not interact synergistically overall (−0.016 to +0.004). By molecule they do interact, with opposite signs: they are partly redundant for CH₄ (−0.036 to −0.076 in every case) and complementary for H₂O and CO₂ at JWST precision. The population and the thresholds interact negatively in every case (−0.011 to −0.014), because calibration raises recall on the original population and lowers the false-present rate on the combined one. No three- or four-factor interaction exceeds 0.009.
5. *By molecule.* The population dominates for CH₄, CO₂ and NH₃ in every case; for H₂O the population, the matching and the architecture are of similar size; matching adds nothing for NH₃.
6. *The simpler classifier.* The reviewer's reading is confirmed and quantified: four conventional learners trained on the combined population with matched inputs capture about four fifths of the gain of the all-plus cell over the all-minus cell (0.100 of 0.123). At full training size the frozen ensemble leads it by 0.000 to 0.035 and is distinguishable from it in three of the four cases.

The manuscript now presents the matched ensemble as this decomposition, not as a new method whose parts are new. Of the eight expectations recorded before the factorial ran, three were met, three in part and two were not; the misses, an overestimate of the thresholds' effect and of the synergy, are reported in the text.

**Where.** Sections 2.5, 2.6 and 3.5; {{Table:factorial}}; {{Figure:factorial}}; Section 4; Supplementary Section S12 (Tables S17 to S20).

## Comment 4. Comparators, significance, baselines and per-molecule rates

*"{{R5}}"*

**Response.** Each of the five requests was carried out.

1. *Principal baselines.* The matched ensemble is now compared first with the haze+deck-retrained design and with the four-learner vote on the broad population, called the broad-population vote. The routing method is no longer a principal comparator and has moved to the supplement.
2. *Statistical separation.* On the held-out grids the ensemble leads the haze+deck-retrained design by 0.089 to 0.130 and the broad-population vote by 0.031 to 0.054 on the primary metric, every interval above zero; against the four conventional learners trained on the full combined population with matched inputs the lead is 0.000 to 0.035, above zero in three of four cases (Comment 3). On the real spectra the ensemble is not separated from either simple baseline at JWST precision (84.0 of 105 labels, against 83.0 and 86.0); at Tier-1 noise it leads the haze+deck-retrained design by 5.4 of 88 (0.3 to 10.5) and is level with the broad-population vote (+0.5; −2.0 to +3.2). The manuscript states both results.
3. *All-absent baseline.* Every real-label score is now given beside the score of calling every label absent ({{Table:real}}): 64 of 105 at JWST precision and 54 of 88 at Tier-1 noise. Paired intervals against that score are given for every design ({{Table:real}} for the ensemble; Supplementary Tables S23 and S24 for the others). At JWST precision every design exceeds it. At Tier-1 noise only the matched ensemble's interval excludes zero (+9.4; 1.2 to 17.8); the broad-population vote stands at +8.9 (−0.1 to 17.8), the haze+deck-retrained design at +4.0 (−0.5 to 8.6) and the re-implemented classifier at +1.8 (−1.3 to 4.7).
4. *Per-molecule rates.* Sensitivity, specificity and false-present rate per molecule, and the positive predictive value expected at prevalences of 2, 10, 30 and 50 %, are tabulated for each design on each grid and precision (Supplementary Table S22), and the main text (Section 3.5) gives the ensemble's rates at Tier-1 noise and their consequence: if 10 % of labels were present, a present call from the ensemble would be right in 18 to 55 % of cases, depending on the molecule and grid, and in 46 to 83 % at 30 % prevalence (4 to 19 % at 2 % prevalence, in the supplementary table).
5. *Column headings.* The reviewer is right about the repository. The file `results/round3/ablation_vote.txt` printed its per-molecule values in the order routing method, matched ensemble, vote, under a heading that read routing method, vote, matched ensemble. The manuscript's per-molecule values were the ensemble's and were correct. The script and the file are corrected, and the file now states the order it prints. Checking it also showed two rounding slips in the former Table 13 (0.45 for 0.44 and 0.24 for 0.23, both in the present-credit column), now corrected in the supplement.

**Where.** Sections 3.5 and 3.6; {{Table:real}}; Supplementary Sections S8 and S13 (Tables S21 to S24); repository files `checks/ablation_vote.py`, `checks/r2_baselines.py`.

## Comment 5. The diagnostic objective

*"{{R6}}"*

**Response.** Accepted, and now stated explicitly in the Abstract, in Section 3.7 and in the Discussion under its own heading: the diagnostic objective of the first review was only partly achieved. The three pieces of evidence the reviewer lists are given together in Section 3.7: the routing method gained nothing on 12 new planets when frozen; declining on the matched ensemble's confidence added 0.007 to 0.045 of balanced credit within a molecule; and the optical-excess flag lost the same number of targets as the Mahalanobis rule in the retrieval-budget experiment.

The manuscript takes up the reviewer's suggested framing and supports it with the factorial: changing the training population alone added 0.064 to 0.086, and the full redesign 0.108 to 0.143, against at most 0.045 from recognising and declining unreliable verdicts.

**Where.** Abstract; Section 3.7; Section 4, "The diagnostic objective was only partly achieved".

## Comment 6. The comparison with the four-gas retrieval

*"{{R7}}"*

**Response.** The comparison is removed from the Abstract and the Conclusion and is no longer presented as a result about classifiers and retrievals. It is kept, as the reviewer allows, as an illustration of misspecification in the Discussion: a four-gas hydrogen-helium retrieval misfits a photochemical grid that contains other absorbers and higher mean molecular weights, and a more expensive method then does worse than a cheaper one that was trained on a broader population. The full comparison, with its operating points, is in the supplement.

**Where.** Abstract and Section 5 (claim removed); Section 4, "Finding unreliable predictions and correcting them are separate problems"; Supplementary Section S8.

## Comment 7. Limits of the observational validation

*"{{R8}}"*

**Response.** Each point is now stated where the real-spectrum results are reported, not only among the limitations.

1. Section 2.4 states that WASP-39 b's two scored labels were fixed after the classifier's predictions were known and that the water label rests on a judgement between published constraints.
2. Sections 2.5 and 3.6 state that the matched ensemble was developed after the real labels were available and that its scores on them are descriptive. The word confirm is not used of any real-label result.
3. The comparison with the strongest simple retraining baseline is given in {{Table:real}} and in the text whichever way it falls: the ensemble is not separated from the haze+deck-retrained design at JWST precision, and the broad-population vote scores two labels higher than the ensemble there.
4. The Abstract no longer cites the labels outside the routing method's panel. That split is described as post hoc and is reported only in the supplement.
5. Section 2.4 states that CO₂ was not scored on WASP-39 b, with the reason, and that SO₂ is outside the classifier's four labels.
6. A prospective evaluation was considered and not run, for a stated reason. The systematic search of 30 October 2026 was repeated on 14 December 2026, with labels read from the papers only and no design run on any spectrum. It found five further eligible planets with nine scored labels, all absent; accepting a third-party re-analysis would add three planets and five labels, two of them present. Such a set can count false presents but cannot test whether a design finds a molecule, and the all-absent answer would score nine of nine. The Limitations say so, the survey record is in the repository (`v3/jwst_prospective_survey_2026-12-14.md`), and the frozen design and its thresholds are there too, so the test can be run when spectra with present labels are published.

**Where.** Abstract; Sections 2.4, 2.5, 3.4 and 3.6; {{Table:real}}; Section 4, "Limitations".

## Comment 8. Causal language

*"{{R9}}"*

**Response.** Accepted.

1. The Abstract no longer says that the classifier misses present molecules "because" real giant planets are more muted. Section 3.4 now grades each candidate cause by its evidence in a table ({{Table:causes}}): incomplete wavelength coverage with the flat fill and the inputs below 1.95 µm are demonstrated by controlled comparisons; muting is an association at JWST precision and a plausible contributing cause at Tier-1 noise; misspecification shared with the retrieval is an association; abundances above the training range and stellar contamination are plausible explanations.
2. The same three grades, demonstrated mechanism, association and plausible explanation, are used for causal statements elsewhere, including the haze mechanism of Section 3.3, which is a demonstrated mechanism because identical classifiers with and without the optical inputs were compared.
3. Errors under a departure are no longer classed as recoverable from the clean spectrum's posterior. The row of the former Table 16 that did so is removed from the main text; in the supplement it is relabelled "on labels resolved on the clean spectrum" with the statement that a departure can remove the information. Section 3.3 reports instead what was measured under the departure itself.

**Where.** Abstract; Section 3.3; Section 3.4 with {{Table:causes}}; Supplementary Sections S2 and S8.

## Comment 9. A flag routed to a fallback that shares the misspecification

*"{{R10}}"*

**Response.** The finding now has the prominence the reviewer asks for. It opens Section 3.7, it appears in the Abstract, and it has its own Discussion subsection, "Finding unreliable predictions and correcting them are separate problems". That subsection states the point in the reviewer's terms: a flag that is right about the shift helps only if the method it routes to does not share the assumption that failed, and a more expensive method does not necessarily improve inference while that assumption stands. It also says that the result was shown for one haze and one fallback.

**Where.** Abstract; Section 3.7; Section 4.

## Comment 10. The related workshop paper, and the word preregistration

*"{{R11}}"*

**Response.**

1. *The workshop paper.* "Did your model learn the physics or the simulator?" was accepted at the Machine Learning and the Physical Sciences workshop (ML4PS 2026), which is non-archival. No other related manuscript has been submitted anywhere. It is now disclosed in the Introduction, cited, and distinguished there by its question, its data and its methods. It studies seven generic pipelines for one synthetic label under 48 shifted cases on 9,072 simulated test planets, with no retrieval and no real spectrum. The present manuscript studies a re-implementation of the Ariel consortium's four-molecule classifiers with a reference retrieval, real JWST spectra, a factorial decomposition and a selection simulation. An audit of the two papers found no shared spectra, labels, trained models, figures, tables or numerical results. It found three overlaps, each now stated in the text: the two studies share forward-model and departure code; the second classifier of the supplement reuses the workshop paper's pipeline code and its planets' bulk parameters with another chemistry and label; and both papers find that retraining recovers most of the loss from aerosols and spots and little of the loss from noise, which Section 3.3 now says with a citation.
2. *Preregistration.* The manuscript does not use the word, but a file in the repository did, and the manuscript's "expectations committed before the runs" could be read as more than it is. Section 2.9 now says that the expectations were recorded by the author before each run in timestamped commits of the public repository, that the 19 of this revision became public a day after they were committed, when most of the runs had finished, and that this is not a registration with an independent registry. The repository files carry the same note.

**Where.** Section 1, fifth paragraph; Section 2.9; Section 3.3; Data and Code Availability; Supplementary Sections S9 and S10; the cover letter.

## Comment 11. Restructuring and condensation

*"{{R12}}"*

**Response.** The manuscript was rebuilt. The main text is now [[TODO: pages]] pages ([[TODO: words]] words) with [[TODO: n]] tables and [[TODO: n]] figures, and follows the narrative the reviewer sets out: atmospheric identifiability (Section 3.2), the origins of classifier error (3.3), real spectra and the reference retrieval (3.4), the factorial decomposition (3.5), observational performance (3.6) and the consequences for target selection (3.7). The Abstract is [[TODO: words]] words, against 460, and states findings.

Everything else moved to the Supplementary Material, and nothing was deleted: the reproduction tables, the forward model and the stress test in detail, the detailed sensitivity analyses of the retrieval, the JWST conversion and label audit, the routing method and its independent test, the flags and decline rules, the selection simulation in detail, the development and checks of the matched ensemble, the second classifier, and the audit records with the complete list of recorded expectations. Each supplementary section names the section or appendix of the previous version from which it comes, and tables and figures keep their previous numbers with the prefix S, so that everything can be traced.

**Where.** Whole manuscript; Supplementary Material, whose section heads name their place in the previous version.

## Comment 12. What the remaining work should be, and closing paragraph

*"{{R13}}"*

**Response.** The revision follows this guidance. No generic sensitivity analysis was added. The new work is the two targeted experiments the reviewer specified, and the paper is now organised around the three roles named here. Observational uncertainty is measured by the share of labels a reference retrieval leaves unresolved, as a function of the threshold and the population. Computational inference inefficiency is measured by the classifier's excess error over the reference rule on the same spectra, and by the architecture and threshold factors of the factorial. Atmospheric population misspecification is measured by departures added to the simulator, by the population factor of the factorial, by the classifier and the retrieval on real spectra, by the relaxation of the retrieval's assumptions, and by the fallback that shares the classifier's assumption. {{Table:sources}} sets the three sources side by side, with how each was measured, its size and what reduces it, and the Discussion states that the sizes are on different scales and are not ranked against each other. It also states that input matching does not belong to one source. Their interactions are reported: the unresolved share depends on the population; population realism and input matching are redundant for one molecule and complementary for two; and a retrieval serves as a reference for the first two sources only where its own model is adequate. The ladder found that it was not on WASP-39 b at JWST errors, where no rung fitted the spectrum, and that at Tier-1 precision its answer followed its model and prior (Section 3.4).

**Where.** Section 1; Sections 3.2 to 3.7; Section 4, "Three sources of error" with {{Table:sources}}, and "How the sources interact".
