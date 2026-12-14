# Style sheet for the second revision (read before drafting any section)

The current manuscript is `manuscript.md` in this folder (52,000 words, 101 pages). The reviewer's text is `decision_2026-12-13.md` (paragraphs R0 to R13). The plan is `../REVISION2_PLAN.md`. The revised paper has a main text of about 9,000 words and a supplement that holds everything else.

## 1. What the paper is now about

Simulator-trained molecular classifiers for Ariel's Tier-1 survey make errors from three sources, and the paper separates and sizes them:

1. **Observational uncertainty.** At Tier-1 precision some labels are not resolved by the spectrum under a stated model and prior. Measured by a reference retrieval: the share of labels whose posterior probability of the true class, p_true, lies between 1 − q and q, as a function of the threshold q, under each population and prior.
2. **Inference inefficiency.** The classifier makes more errors than a reference rule reading the same noisy spectra. Measured by the classifier's excess error over that rule, and by the architecture and threshold factors of a 2⁴ factorial.
3. **Population misspecification.** The training population, or the retrieval's model, differs from the atmospheres observed. Measured by the population factor of the factorial, by the classifier and the retrieval on real JWST spectra, by relaxing the retrieval's assumptions on WASP-39 b, and by a flag routed to a fallback that shares the misspecification.

Narrative order (R12): atmospheric identifiability, origins of classifier error, real spectra and the reference retrieval, factorial decomposition, observational performance, consequences for target selection.

## 2. Terminology (R1). Use the right-hand term everywhere, including table headings and figure labels

| Old | New |
| :-- | :-- |
| decidable label | confidently recoverable label (p_true > q under the stated model and prior) |
| undecidable label | unresolved label (1 − q ≤ p_true ≤ q) |
| misled label | confidently misclassified label (p_true < 1 − q) |
| recoverable error | error on a confidently recoverable label |
| irrecoverable error | error on an unresolved label (the word irrecoverable is not used) |
| decidability | posterior assurance; or "whether the label is resolved at level q" |
| "the spectrum settles / decides the label" | "the label is resolved at level q under this model and prior" |
| "the limit", "sets the limit", "the limit set by the spectra", "ceiling" | not used; the retrieval is a reference rule under a stated model and prior, not an information limit |
| preregistered, committed expectations | expectations recorded by the author before each run, in timestamped public commits; state once that this is not a registration with an independent registry |
| "the classifier" | "the re-implemented classifier" at first use in each section; the consortium's own models were not released |

Other fixed names: matched ensemble; haze+deck-retrained design; routing method; reference retrieval; reference rule; POP-I, POP-III; Mission Candidate Sample; local-condensation grid; photochemical grid; rainout (development) grid; balanced credit; false-present rate.

Under a departure (haze, deck, spots, noise), never call an error recoverable because the clean spectrum's posterior resolves its label (R9). Say "on labels resolved on the clean spectrum".

## 3. Claims to withdraw, soften or add

- No claim that the retrieval measures a fundamental or information-theoretic limit (R1).
- The matched ensemble scoring above the four-gas retrieval on the photochemical grid is not a headline; it is an illustration of how misspecification compromises a more expensive method (R7).
- Real-spectrum results are descriptive wherever they appear: WASP-39 b's two scored labels were fixed after the predictions were known and one rests on a judgement between published constraints; the matched ensemble was developed after the real labels were available; CO₂ was not scored on WASP-39 b and SO₂ is outside the classifier's labels (R8). No post-hoc subset of the real labels supports a headline.
- Muting of real giant-planet spectra is a plausible contributing cause of the classifier's misses, not the established cause; incomplete wavelength coverage, abundances above the training range and model misspecification also contribute (R9). Grade every causal statement as demonstrated mechanism, association or plausible explanation.
- The diagnostic objective was only partly achieved: the routing method failed its independent test, declining on the ensemble's confidence adds little, and the optical-excess flag does not beat the Mahalanobis rule in the retrieval-budget experiment (R6). Improving the classifier did more than recognising and correcting its errors.
- Principal comparators for the matched ensemble are the haze+deck-retrained design and the four-learner classifier on the broader population, not the routing method (R5). Every real-label score is given beside the all-absent score.
- The flag-to-fallback result is a main finding: a correct flag loses more targets when it routes to a fallback that shares the misspecification (R10).

## 4. Writing rules

- Plain scientific prose in the past tense for what was done and found. Full sentences. One point per paragraph. No em dashes, no rhetorical questions, no hype words, no first-person plural.
- Every number must be copied from `manuscript.md` or from a result file under `../results/`, and you must be able to say which. Do not compute new numbers unless the brief asks for it. Where a number you need does not exist, write `[[TODO: what is missing]]` in the text and list it in your report.
- Define a term at first use in the main text; the reader is a scientist outside exoplanet science.
- Citations: keep the reference numbers of `manuscript.md` and write them as `[@n]`, or `[@n; @m]` for several (for example `[@50]`, `[@5; @50]`). They are renumbered by script later. Do not invent references; for a new source write `[@NEW: author year]`.
- Tables and figures: refer to them by tag, `[[Table:tag]]` and `[[Figure:tag]]`, with a caption block where they appear. Numbers are assigned later. Supplementary items use `[[Table:S-tag]]`, `[[Figure:S-tag]]` and sections `[[Section:S-tag]]`.
- Keep to the word budget in your brief. When something does not fit, it goes to the supplement with a one-sentence pointer in the main text; nothing is deleted from the record.
- Markdown as in `manuscript.md`: `##` and `###` headings, pipe tables, `**Table x.**` caption style, Unicode subscripts and superscripts (CH₄, 10⁻⁴).
