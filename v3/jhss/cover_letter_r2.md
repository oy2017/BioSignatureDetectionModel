# Cover letter for the second resubmission

Manuscript: "Separating recoverable from irrecoverable errors in Ariel Tier-1 molecular classification: a new design tested on model grids and James Webb Space Telescope spectra" (JHSS; decision of 13 December 2026: revise and resubmit).

Resubmitted under the title "{{TITLE}}".

---

## Message to the editor on resubmission

Dear Dr Apte,

Thank you for the second round of review. I have addressed every comment. The separate Word file lists each of the reviewer's comments verbatim, with how and where the revision addresses it. The main changes are these.

1. **A shorter paper with a different frame.** The paper now separates three sources of a simulator-trained classifier's error, in the reviewer's terms: population misspecification, observational uncertainty and inference inefficiency. It follows the order the reviewer set out. The main text is [[TODO: pages]] pages ([[TODO: words]] words), against 101 pages before, with [[TODO: n]] tables and [[TODO: n]] figures. Everything else is in a supplement, so that nothing is removed from the record.

2. **New terms and no claim of a limit.** Labels are now confidently recoverable, unresolved or confidently misclassified at a stated posterior threshold, and their shares are given as curves over that threshold for each population and prior. The retrieval is described as a reference rule under a stated model and prior, and the earlier statements that it sets a limit are withdrawn.

3. **A factorial test of the new design.** The four changes that make up the matched ensemble were crossed in a 2⁴ factorial, as the reviewer asked. The training population carried most of the gain (a main effect of +0.076 of balanced credit, of 0.123 between the two extreme cells), and input matching added +0.031. The architecture added +0.011 and calibrated thresholds +0.007. A conventional four-learner classifier with the same population and inputs captures about four fifths of the gain, and the manuscript says so.

4. **The reference retrieval relaxed on real spectra.** The reference retrieval was relaxed one assumption at a time on four planets, at JWST errors and at Ariel's Tier-1 σ. On WASP-39 b at JWST errors the baseline places water below 10⁻⁴ with confidence; a free radius and a haze improve the fit (by 434 and 88 in ln Z) without moving the label, and the lower bound of the temperature prior is what moves it (with that bound widened and the other relaxations combined, the retrieval returns water at 10⁻³·⁷⁷ with a probability of 0.94), although no rung fits the spectrum. At Tier-1 precision the spectrum carries too little information to overrule the model and its prior, which then set the label: on spectra simulated with water near 10⁻⁴ the baseline returned about 10⁻⁵ and the relaxed model 10⁻¹·³ to 10⁻¹·⁸, so relaxing the model replaced one confident answer with another and did not make the retrieval a reference there. [[TODO: the set simulated from L6 is being run again with 400 live points (note of 29 December); every number and statement about that set with L6, here, is from the runs with 100 live points and is to be rewritten from the new runs.]]

5. **Baselines, significance and rates.** The matched ensemble is now compared first with two simpler designs and with the answer that every label is absent, with paired intervals. On the held-out model grids it leads both simpler designs. On the real labels at JWST precision it is not separated from either, and the manuscript states this. Sensitivity, specificity, false-present rate and predictive value are tabulated for each molecule.

6. **Claims withdrawn or softened.** The comparison of the ensemble with a retrieval is no longer a headline. Muting of real spectra is described as an association, not an established cause. The results on real labels are described as descriptive. The diagnostic objective is reported as met only in part, and the finding that a correct flag routed to a fallback with the same misspecification does harm is given more prominence.

7. **Disclosure.** A related workshop paper of mine, accepted at the non-archival Machine Learning and the Physical Sciences workshop (ML4PS 2026), is now cited and its overlap with this manuscript is stated in the Introduction and in the Data and Code Availability section. No other related manuscript has been submitted anywhere. The word "preregistered" is replaced by a statement of what was done: I recorded expected outcomes in timestamped commits of the public repository before each run, which is not a registration with an independent registry. The 19 expectations of this revision were committed before the runs and became public a day later, when most of the runs had finished; the manuscript says so.

For this revision I recorded 19 further expectations before the new runs. Seven were met, three were met in part and nine were not met. All outcomes are reported, those not met included.

All code and result files are public at https://github.com/oy2017/BioSignatureDetectionModel.

With thanks,
Owen Yang
