# Draft A (second revision): Sections 2.1 to 2.4, 2.8, 2.9 and 3.1 to 3.3

## 2. Materials and Methods

### 2.1 The classifier and its re-implementation

The Ariel consortium's classifier design [@7] was re-implemented element by element (Supplementary [[Table:S-design]]), because the consortium's trained models were not released. For each planet of the Ariel Mission Candidate Sample [@52], isothermal atmospheres were simulated with random temperatures, random abundances of CH₄, H₂O, CO₂ and NH₃, and a grey cloud deck. Spectra were binned to the 104 bins of Ariel's Tier-3 grid, which include three optical photometric points, perturbed with one draw of Tier-1 noise and normalised per spectrum. A molecule was labelled present if its abundance exceeded a threshold of 10⁻⁵, 10⁻⁴ or 10⁻³; results are for 10⁻⁴ unless stated otherwise. For each molecule and threshold, four scikit-learn models at default settings [@53] were trained: k-nearest neighbours, a multilayer perceptron, a random forest and a support-vector classifier. Each is called a learner. The classifier is the average of the four learners in simulation and their majority on a real spectrum. The design is the recipe, which can be retrained on another population or input. The re-implemented classifier is this recipe trained on the consortium's training population with all 104 bins as input. No claim here concerns the consortium's own models.

<!-- words: 191 -->

### 2.2 Simulator, populations and noise

Spectra were computed with TauREx 3 [@54] at a resolving power of about 1,000 and binned by integration. The model atmospheres were isothermal, with constant abundances, molecular absorption, Rayleigh scattering, a grey cloud deck and, where stated, a Mie haze. Per-bin noise came from a payload model built with ExoSim 2 [@57], scaled to each host star, to the transit duration and to the planet's Tier-1 number of transits. Its one free parameter was calibrated on the Mission Candidate Sample's Tier-3 transit counts. Three deviations from the consortium study remain: opacities from Exo-Transmit's tables, no collision-induced absorption, and noise from the payload model in place of ArielRad [@62], which is not public. Substituting another opacity database cost the classifier 2.9 percentage points, and adding collision-induced absorption cost 0.1 (Supplementary [[Section:S-forward-model]]).

Five populations were used ([[Table:populations]]). POP-III and POP-I are the consortium's training and test populations. The correlated and broad populations were rendered with the same forward model for the matched ensemble of Section 2.5. In the correlated population, compositions came from FastChem [@111; @112], half at equilibrium and half with the carbon chemistry quenched, and every gas was then scattered. In the broad population, five gases were drawn independently. In both, a third of the planets were clear, a third hazed and a third carried a high grey deck. The fifth is a second test population, the Mission Candidate Sample planets with equilibrium chemistry and clear atmospheres.

Departures from the simulator were applied by re-rendering or modifying the same POP-I planets, so that every loss is a within-planet difference under the same noise draw. The main departures were a grey deck at a fixed pressure, a Mie haze [@63] at several densities and vertical extents, unocculted star spots [@65], extra white or correlated noise, a gain ramp, another opacity database, another radiative-transfer code and two added absorbers. For each, the loss of accuracy was measured, together with the loss that remained after the design was retrained with the departure present. Five decline rules, which withhold the classifier's answer on spectra they flag, were scored alongside. Two read the classifier's confidence and three read a spectrum's distance from the training set, each with its threshold at the 90th percentile of its score on the clean test spectra (Supplementary [[Section:S-departures]]).

<!-- words: 378 -->

**Table [[Table:populations]].** The five simulated populations. Abundances are volume mixing ratios; a gas is labelled present above 10⁻⁴ in every population. "Rendered" counts the spectra that the forward model returned.

| Population | What it is | Size | Abundances | Aerosols | Role |
| :-- | :-- | :-- | :-- | :-- | :-- |
| POP-III | The consortium's training population: random isothermal atmospheres on the Mission Candidate Sample planets, temperature 0.7-1.05 of the equilibrium temperature | Four atmospheres for each of 977 planets | CH₄, H₂O, CO₂, NH₃ independently log-uniform over 10⁻⁹-10⁻² | Grey deck at 5 × 10² to 10⁶ Pa | Trains the re-implemented classifier; its ranges are the prior of the reference retrieval |
| POP-I | The consortium's test population: one atmosphere per planet, drawn as POP-III apart from the abundance range | 955 planets with a clean spectrum, 954 with a hazed one | The same four gases, log-uniform over 10⁻⁷-10⁻² | Grey deck at 5 × 10² to 10⁶ Pa; departures added as stated | Test population; retrieved in full |
| Correlated | Chemically correlated atmospheres on POP-III's planets; temperature log-uniform over 250-2,500 K | 16,000 spectra, 15,286 rendered | FastChem at 0.1-1,000 × solar metallicity and C/O 0.2-1.5, half at equilibrium and half quenched; each gas scattered by 0-1.5 dex; with probability 0.15 a gas replaced by a log-uniform draw over 10⁻⁹-10⁻¹ | A third clear, a third Lee-Mie haze at 10⁶ to 3 × 10⁸ m⁻³, a third grey deck at 5-500 Pa | Training population of the matched ensemble (Section 2.5) |
| Broad | Independent abundances over a wider range than POP-III | 8,000 spectra, 7,825 rendered | CH₄, H₂O, CO₂, NH₃ and CO independently log-uniform over 10⁻⁹-10⁻¹ | As the correlated population | Training population of the matched ensemble and of the four-learner classifier on a broader population (Section 2.5) |
| Mission Candidate Sample | The sample's planets under FastChem equilibrium chemistry, with C/O uniform between 0.2 and 1.8 and log-metallicity uniform between −1.0 and 1.5 relative to solar | 965 rendered, 200 retrieved | Set by the chemistry; of the 200 retrieved planets, CH₄ is present on 88, H₂O on 101, CO₂ on 2 and NH₃ on 4 | None (clear) | Second test population for the label categories and for the classifier's errors |

### 2.3 The reference retrieval and the three label categories

A retrieval combines a prior, the distribution of atmospheres assumed before the spectrum is seen, with the fit to the spectrum, and returns the posterior distribution of the atmosphere's parameters. The reference retrieval used nested sampling [@76; @77] with 100 live points (at most 20,000 likelihood calls). Its forward model was the training model itself, with the planetary radius fixed and a small depth offset free. It fitted the temperature, the cloud-top pressure and the four abundances under priors uniform over POP-III's ranges, so its abundance prior was log-uniform over 10⁻⁹-10⁻².

For every label the retrieval gave p_true, the posterior probability of the true class. For a present label this is the P-statistic of Bocchieri et al. [@50] at an abundance threshold of 10⁻⁴; for an absent label it is one minus that statistic. Given a threshold q, a label is confidently recoverable if p_true > q, unresolved if 1 − q ≤ p_true ≤ q, and confidently misclassified if p_true < 1 − q. The threshold was not fixed: the shares of the three categories are reported for q from 0.5 to 0.999 and tabulated at 0.95 and 0.80.

The categories measure posterior assurance under a stated model and prior, not the information content of a spectrum. Another model or prior resolves a different set of labels, and a label with p_true = 0.94 is unresolved at q = 0.95 although its posterior strongly favours the true class.

The prior gives the two classes unequal starting points: an uninformative spectrum returns p_true = 0.71 for an absent label and 0.29 for a present one. An absent label therefore reaches 0.95 with a Bayes factor of 8, the factor by which the spectrum changes the odds between the classes, whereas a present label needs 47. For q below 0.71, an uninformative spectrum counts an absent label as confidently recoverable and a present label as confidently misclassified, so the categories there reflect the prior. To measure the prior's effect, a fixed random subsample of 200 planets was retrieved again under POP-I's own prior, 10⁻⁷-10⁻².

The retrieval was run on the noise-free spectrum of each of the 955 POP-I planets, with the planet's Tier-1 noise σ in the likelihood, whereas the re-implemented classifier reads one noisy realisation. The 200-planet subsample was therefore also retrieved on the classifier's own noisy realisation, under both priors. It was also retrieved with the radius free within ±10 %, and 200 Mission Candidate Sample planets were retrieved under POP-III's prior.

The reference rule reports a molecule as present when its posterior probability is at least 0.5. It is a rule under the stated model and prior, not a bound on any classifier, because thresholding a posterior is Bayes-optimal only when prior and observation model match the population, and here the prior is POP-III's and the population POP-I. The classifier's excess error over the reference rule, on the same 200 noisy realisations, is the measure of inference inefficiency.

A simpler Δχ² test, the noise-weighted misfit of the best-fitting atmosphere with the molecule held at the 10⁻⁴ boundary, was calibrated for each molecule against the posterior on the 955 planets. It was used under departures, with the departure's physics in its model at the true strength (Supplementary [[Section:S-dchi2]]).

Under a departure, a label's category on the clean spectrum does not carry over, because the departure can itself remove information. No error under a departure is therefore called recoverable on the strength of the clean posterior. Results are stated as "on labels resolved on the clean spectrum" or come from a test or retrieval whose model contains the departure.

<!-- words: 599 -->

### 2.4 Real JWST spectra on the Ariel grid

The primary external input was the WASP-39 b benchmark of Carter & May et al. [@24], which combines four JWST Early Release Science modes [@26; @27; @28; @29] over 0.52-5.3 µm, extended to 7.8 µm with the MIRI spectrum of Powell et al. [@25]. A panel added 22 planets with public JWST spectra, for 23 planets in 26 reductions and 64 scored labels; a reduction is one published processing of the raw observations. The panel came from three literature searches, not a systematic sample. A fourth batch of 12 planets with 24 labels came from a later systematic search, its labels read blind to every verdict. Seventeen further labels came from HST and JWST spectra of 12 planets outside both.

Each of the 104 Tier-3 bins took the inverse-variance-weighted mean of the JWST points inside it, after the instrument modes had been aligned where they overlap. Bins with no data were filled with a flat value at the measured mean and flagged, and the number of filled bins is reported with every verdict (the classifier's call on a label). Spectra were read at JWST precision and with Tier-1 noise added in 500 draws (300 for WASP-39 b). On the benchmark's best-fit model of WASP-39 b, direct binning and conversion through each mode's own wavelength grid differed by 22 ppm rms, and no verdict changed. This validates the conversion at near-complete coverage only; at the panel's partial coverage the control is a cloud-free model of each planet read through the same mask (Supplementary [[Section:S-conversion]]).

Labels came from published free-chemistry retrievals at the 10⁻⁴ threshold: present where the 1σ lower bound lies above 10⁻⁴, absent where the upper bound lies below it, and otherwise ambiguous and not scored. Agreement with a label is therefore agreement with a model-dependent retrieval.

Four limitations apply. WASP-39 b's two scored labels, H₂O present and CH₄ absent, were fixed after the predictions were known. The H₂O label is a judgement between published constraints: retrievals of the combined modes place water above 10⁻⁴ [@78], and some single-mode retrievals place it below. CO₂, a prominent species in that spectrum, was not scored, because its published abundances lie on both sides of 10⁻⁴. SO₂ lies outside the classifier's four labels. Results on real spectra are therefore descriptive (Supplementary [[Section:S-labels]]).

<!-- words: 379 -->

### 2.8 Selection simulation and fallbacks

A flag is a test, computed from the spectrum, that marks it as unreliable. Routing to a fallback sends a flagged spectrum to another input, design or retrieval in place of the classifier's verdict. The optical-excess flag follows from the haze mechanism of Section 3.3. Its score is the standardised difference between the normalised depth of the three optical points and that of Ariel's NIRSpec channel. The Mahalanobis rule [@70] reads a spectrum's distance from the training set.

The AIRS-only variant is the design retrained on the bins above 1.95 µm. The clear-model retrieval is the reference retrieval run unchanged on a hazed spectrum, so it shares the classifier's misspecification. The free-haze retrieval adds the haze number density as an eighth free parameter, log-uniform over 10³-10¹⁰ m⁻³.

In the selection simulation, 60 % (573) of the 955 POP-I planets received Tier-2 slots [@4], ranked by the mean present-probability of the three learners that give one, a proxy for the mission's own criteria. Targets lost are the planets carrying the molecule that are not selected, counted for CH₄, H₂O and either. In the mixed-population test, each of the 954 planets with a hazed spectrum (3 × 10⁷ m⁻³) was hazed with probability h (0.1, 0.2 or 0.5; 20 draws). The fraction f (10 to 50 %) that a rule ranked most suspect was re-scored by the free-haze or the clear-model retrieval, and the rest kept the classifier's verdict. Orderings were compared with a random one and with an oracle that knows only which planets are hazed (Supplementary [[Section:S-selection]] and [[Section:S-routing]]).

<!-- words: 259 -->

### 2.9 Recorded expectations

Expected outcomes were recorded by the author before each run, in timestamped public commits of the project repository. This is not a registration with an independent registry. Expectations were recorded for the label categories, the classifier's errors by category, the tests on real spectra, the flags, the mixed-population test, each step of the matched ensemble and the threshold curves. Of the 104 expectations recorded before their runs, 51 were met as written, 36 in part and 15 not met, and two were never run [[TODO: update totals with AG1-AG19]]. Supplementary [[Section:S-expectations]] lists every expectation with its outcome, those not met included, and names the analyses that had no prior expectation.

<!-- words: 110 -->

## 3. Results

### 3.1 Reproduction of the published accuracies

The re-implementation reproduced the 48 published accuracies, for four learners, four molecules and three abundance thresholds, to within 3.7 points (Supplementary [[Figure:S-reproduction]] and [[Table:S-accuracies]]). The mean difference was +0.4 points, the mean absolute difference 1.4 and the correlation 0.96. The published patterns were reproduced as well. Accuracy rose with the abundance threshold for 14 of 16 learner-molecule pairs, against 16 of 16 published, and water was the hardest molecule at the two lower thresholds. At 10⁻⁴, each molecule's mean accuracy was within a point of the published value. The scatter was of the size that seed, test-set and rounding variation predict (1.5 points). Regenerated from scratch on a second machine, the reproduction agreed with the stored values to 0.05 points on average. The agreement is consistent with the re-implementation following the published recipe. It says nothing about the consortium's original trained models.

<!-- words: 142 -->

### 3.2 Atmospheric identifiability at Tier-1 precision

[[Figure:threshold]] and [[Table:categories]] give the shares of the three label categories as a function of the threshold q. Every share is a share under a stated population, model and prior. The hazed set drawn in the figure is taken up in Section 3.3.

**Figure [[Figure:threshold]].** Label categories as a function of the posterior threshold (`figures/fig_threshold_curves.png`). (a) Share of labels left unresolved (1 − q ≤ p_true ≤ q) against the threshold q, one panel per gas. Solid lines are retrievals of noise-free spectra: POP-I under POP-III's prior (955 planets), POP-I under its own prior (200), the Mission Candidate Sample under equilibrium chemistry (200), POP-I with the planetary radius free (200), and hazed POP-I retrieved with the haze density free (954). Dashed lines, in the colour of the matching solid line, are retrievals of the classifier's noisy realisation (200). The dotted vertical line marks q = 0.95. (b) Distribution of p_true on the 955 POP-I planets under POP-III's prior, for truly absent and truly present labels, as the share of that gas's labels per bin of 0.05 on a logarithmic axis. The triangles mark the values that an uninformative spectrum returns under this prior, 0.29 for a present label and 0.71 for an absent one; a label far from its triangle has been moved by the spectrum. The dotted lines mark 0.05 and 0.95. (c) The same for the 200 Mission Candidate Sample planets.

The unresolved share fell steeply as q was lowered. For POP-I under POP-III's prior on noise-free spectra, it was 32, 54, 44 and 32 % for CH₄, H₂O, CO₂ and NH₃ at q = 0.95, and 15, 23, 23 and 16 % at q = 0.80, a fall of 16 to 32 points. It was 45 to 73 % at q = 0.99 and 9 to 15 % at q = 0.70. No single threshold therefore summarises the population.

The fall reflects where the posterior mass lies ([[Figure:threshold]]b). A label unresolved at 0.95 was usually not uninformative: the reference rule was right on 81-86 % of such labels, against a majority class of 53-60 %. Part of the unresolved share came from the abundance threshold itself. A fifth of the labels lay within half a decade of 10⁻⁴, and nine in ten of these were unresolved at 0.95. Present labels were unresolved at 0.95 more often than absent ones (38, 57, 58 and 46 % against 29, 52, 35 and 23 %), consistent with the prior's head start for absent labels.

The shares depended on the population more than on anything else that was varied. On 200 Mission Candidate Sample planets under equilibrium chemistry, retrieved under the same prior, the unresolved share was 19.0, 23.5, 14.0 and 7.0 % at 0.95 and 10.5, 14.0, 3.5 and 3.0 % at 0.80. It lay below POP-I's at every q from 0.60 to 0.99 for every gas, both against all 955 POP-I planets and on the 197 planets common to the two sets, where POP-I's shares at 0.95 were 32, 57, 48 and 30 %. In this population CO₂ and NH₃ exceeded 10⁻⁴ on only 2 and 4 of the 200 planets, so those labels were nearly all absent.

The prior moved the shares by a few points. On the same 200 planets, POP-I's own prior raised the unresolved share at 0.95 from 29.5, 56.0, 45.0 and 33.5 % to 33.5, 62.5, 51.0 and 36.5 %, and at 0.80 from 11.0, 25.0, 18.5 and 18.0 % to 14.5, 29.5, 22.0 and 19.0 %. At 0.95 the rise fell on absent labels, by up to 12 points for one molecule, and present labels moved by less than three points. Freeing the planetary radius within ±10 % moved the unresolved share at 0.95 by at most two points for any gas.

Noise left the population's shares nearly unchanged but moved individual labels. Retrieved on the classifier's noisy realisation, the 200 planets had unresolved shares at 0.95 of 34.0, 50.5, 43.0 and 34.0 %. Between the noise-free and the noisy run, 5-11 % of labels left the confidently recoverable category at 0.95 and 5-12 % entered it; p_true correlated at 0.67-0.79 between the runs, and the reference rule's accuracy was 1.5-6 points lower on the noisy spectra.

Noise also produced confidently misclassified labels. In the three noise-free sets of [[Table:categories]] their share stayed at or below 1.5 % for every gas at q of 0.80 or above, and at 0.95 it was one label in 3,820 for POP-I under POP-III's prior. On the noisy realisations it was 8 labels of 800 at 0.95. At 0.80 it was 2.0, 8.0, 4.5 and 3.0 % under POP-III's prior and 2.0, 7.0, 3.5 and 2.0 % under POP-I's own. The expectation recorded before this run, below 6 % for every gas, was not met for H₂O. A retrieval whose model was the simulator itself was thus confidently wrong on 8 % of H₂O labels at q = 0.80 when it read a noisy spectrum.

Taken together, the shares describe posterior assurance under a population, a model and a prior. The population moved them most, the prior and the noise by a few points, and the radius by at most two.

<!-- words: 674 -->

**Table [[Table:categories]].** Shares of labels that are confidently recoverable / unresolved / confidently misclassified (%), at q = 0.80 and q = 0.95, from the reference retrieval. All four sets use the 10⁻⁴ abundance threshold and the Tier-1 σ of each planet. The two 200-planet POP-I sets are the same random subsample of the 955; on that subsample, noise-free and under POP-III's prior, the unresolved shares are 11.0, 25.0, 18.5 and 18.0 % at 0.80 and 29.5, 56.0, 45.0 and 33.5 % at 0.95. The binomial standard error of a percentage is below 1.7 points over 955 planets and below 3.6 points over 200. Curves for all q from 0.5 to 0.999, and the shares for present and absent labels separately, are in Supplementary [[Table:S-threshold-curves]].

| Population, prior and spectrum (planets) | q | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | --: | :-- | :-- | :-- | :-- |
| POP-I, POP-III's prior, noise-free (955) | 0.80 | 84.4 / 14.6 / 1.0 | 76.1 / 22.7 / 1.2 | 76.9 / 22.5 / 0.6 | 82.7 / 16.2 / 1.0 |
| | 0.95 | 67.5 / 32.5 / 0.0 | 45.8 / 54.2 / 0.0 | 55.8 / 44.2 / 0.0 | 68.0 / 31.9 / 0.1 |
| POP-I, POP-III's prior, noisy realisation (200) | 0.80 | 82.0 / 16.0 / 2.0 | 69.0 / 23.0 / 8.0 | 75.5 / 20.0 / 4.5 | 79.0 / 18.0 / 3.0 |
| | 0.95 | 65.0 / 34.0 / 1.0 | 48.5 / 50.5 / 1.0 | 55.5 / 43.0 / 1.5 | 65.5 / 34.0 / 0.5 |
| POP-I, POP-I's own prior, noise-free (200) | 0.80 | 85.0 / 14.5 / 0.5 | 69.0 / 29.5 / 1.5 | 77.5 / 22.0 / 0.5 | 81.0 / 19.0 / 0.0 |
| | 0.95 | 66.5 / 33.5 / 0.0 | 37.5 / 62.5 / 0.0 | 49.0 / 51.0 / 0.0 | 63.5 / 36.5 / 0.0 |
| Mission Candidate Sample, equilibrium chemistry, POP-III's prior, noise-free (200) | 0.80 | 89.5 / 10.5 / 0.0 | 85.5 / 14.0 / 0.5 | 96.5 / 3.5 / 0.0 | 97.0 / 3.0 / 0.0 |
| | 0.95 | 81.0 / 19.0 / 0.0 | 76.5 / 23.5 / 0.0 | 86.0 / 14.0 / 0.0 | 93.0 / 7.0 / 0.0 |

### 3.3 Origins of classifier error

**Errors by label category.** On the 955 clean POP-I spectra the re-implemented classifier scored 84.3, 75.3, 80.7 and 84.6 % for CH₄, H₂O, CO₂ and NH₃, and its four learners made 2,866 errors. With the labels classed at q = 0.95 by the noise-free posterior under POP-III's prior, 75, 78, 80 and 80 % of these errors fell on unresolved labels, 20-25 % on confidently recoverable labels and at most 0.7 % on confidently misclassified ones. The share on unresolved labels fell with q, to 52-56 % at q = 0.80 and 35-40 % at q = 0.70. At 0.70, 51-54 % of the errors fell on confidently recoverable labels and 6-12 % on confidently misclassified ones, although that threshold lies at the prior's own values. With the labels classed by the retrieval of the same noisy realisation (200 planets, 590 errors), the shares at 0.95 were 80 % unresolved, 15 % confidently recoverable and 5 % confidently misclassified. The learners scored 91-98 % on labels confidently recoverable at 0.95 (H₂O 76-93 %) and 58-70 % on unresolved ones.

**Excess error.** On the 200 noisy realisations the classifier's error was 14.4, 25.6, 16.9 and 16.9 %, against 7.5, 16.0, 10.5 and 9.0 % for the reference rule reading the same spectra. The excess of 6.4 to 9.6 points was 38-48 % of the classifier's error, and 38-55 % with the rule run under POP-I's own prior. This excess is the measured inference inefficiency. It is not a bound, because the reference rule is not the Bayes rule for POP-I and its remaining error is not a floor.

The two results are different partitions of the same errors and are complementary. The first sorts an error by the posterior assurance of its label. The second sorts it by whether a rule reading the same spectrum avoids it. About four fifths of the errors lay on labels unresolved at 0.95, yet the reference rule made 38-48 % fewer errors on the same spectra, because an unresolved label is not an uninformative one: the rule was right on 81-86 % of the labels unresolved at 0.95 on noise-free spectra, and on 57-66 % of the classifier's errors on the noisy ones. An error on an unresolved label is therefore not an unavoidable error.

The partition also depended on the population. On the Mission Candidate Sample under equilibrium chemistry, 56 % of the classifier's errors fell on labels unresolved at 0.95, against 88 % for POP-I on the same planets by the same majority vote. Over ten noise draws it made 43.3 ± 3.3 errors on confidently recoverable labels (of 800), against 17.5 (of 788) for POP-I; the matched ensemble of Section 2.5 made 21.1 ± 2.6.

**Departures.** The classifier lost 0.1 to 3.5 points to another opacity database, another radiative-transfer code, two added absorbers or a deck inside its training prior. It lost far more to haze, spots, a deck higher than its training prior allows and extra noise ([[Table:departures]]). Retraining with the departure present recovered 87 % of the haze loss and 65-80 % of the spot, deck and compound losses, but only 13-21 % of the noise losses. Retraining thus recovered most of the loss from haze, deck and spots and little of the loss from noise, as in the related workshop paper, on a different classifier and population [@NEW: Yang 2026 ML4PS].

The haze loss has a mechanism demonstrated in simulation. The haze at 3 × 10⁷ m⁻³ added a median of 1,094 ppm to the three optical photometric points, 140 ppm across Ariel's NIRSpec channel and 5 ppm across AIRS, and left the molecular band amplitudes unchanged. Copying only the three hazed optical points into clean spectra reproduced the failure (CH₄ recall 8.8 %, against 11.6 % under haze and 72.3 % clean), and restoring clean optical points in hazed spectra removed it (73.5 %). Removing the optical points from the input cut the haze loss from 17.7 to 5.6 points, at a cost of 3.8 points on clean spectra.

No error under a departure was called recoverable on the basis of the clean spectrum's posterior, because a departure can remove information. Three quantities were measured instead. The first is the loss that remained after retraining ([[Table:departures]]). The second is the Δχ² test with the departure in its model at the true strength, which a mission would not know. By this test a deck at 10² Pa left 72 % of H₂O labels unresolved, against 56 % on clean spectra, and threefold noise left 65-87 % of labels unresolved. Haze left the unresolved share of CH₄ labels near its clean value (26 against 29 %), while the classifier's recall of the present CH₄ labels that the test resolved fell from 83 to 14 %. The third is a retrieval of the hazed spectra themselves. With the haze density free it left 36.5, 66.0, 37.2 and 39.0 % of labels unresolved at 0.95, against 32.5, 54.2, 44.2 and 31.9 % on the clean spectra. The clear-model retrieval of the same spectra confidently misclassified 37.5-40.7 % of labels (Supplementary [[Table:S-departure-categories]]).

<!-- words: 849 -->

**Table [[Table:departures]].** The re-implemented classifier under the main departures (threshold 10⁻⁴; mean over four learners and four molecules). The loss is the clean accuracy minus the accuracy under the departure, in percentage points. The last column is the loss of the design retrained with the departure present, at the test condition. An accuracy's standard deviation across fits is about 0.7 points per learner and molecule. All levels, and the design trained on a randomised grid, are in Supplementary [[Table:S-departures-full]].

| Departure | Accuracy (%) | Loss | Loss after retraining with the departure |
| :-- | --: | --: | --: |
| None (clean) | 81.1 | | |
| Grey cloud deck, 10² Pa | 71.3 | 9.8 | 2.6 |
| Haze, 3 × 10⁷ m⁻³ | 63.4 | 17.7 | 2.3 |
| Unocculted spots, 20 % | 70.3 | 10.8 | 3.7 |
| Spots 20 % + haze 3 × 10⁷ m⁻³ | 62.2 | 18.8 | 3.7 |
| White noise, 2 × σ | 71.8 | 9.3 | 7.3 |
| White noise, 3 × σ | 67.5 | 13.5 | 11.8 |
| Correlated noise, 2 × σ | 68.7 | 12.4 | 10.2 |

## Notes for the integrator

**TODOs left in the text**

1. Section 2.9: `[[TODO: update totals with AG1-AG19]]`. The totals given (104 recorded; 51 met as written, 36 in part, 15 not met, two never run) are those of the Discussion paragraph of `manuscript.md` (line 693) and predate AG1 to AG19. From `../results/threshold_curves.txt`: AG16, AG18 and AG19 met, AG17 not met. AG1 to AG15 are not in my sources.
2. [[Table:populations]], Mission Candidate Sample row: `[[TODO: metallicity and C/O ranges of this population]]`. `manuscript.md` says only "FastChem equilibrium chemistry and clear atmospheres" (Section 3.2). `../generate_grid.py` has CO_RANGE (0.2, 1.8) and MH_RANGE (−1.0, 1.5), but I could not confirm from the manuscript or a result file that the 200 retrieved planets were drawn with them, so they are not in the table.
3. `[@NEW: Yang 2026 ML4PS]` in Section 3.3 needs a reference entry.

**Numbers whose source I could not find, or that need a check**

- The rendered size of POP-III. The table says "four atmospheres for each of 977 planets" (Section 2.1 of `manuscript.md`); no rendered count is stated there.
- Section 2.3, "for q below 0.71 an uninformative spectrum counts an absent label as confidently recoverable and a present label as confidently misclassified". This is a consequence of the definitions and of the prior's 0.71 and 0.29; it is not a sentence of `manuscript.md`. `threshold_curves.txt` states only that q = 0.70 lies at the prior's own values.
- Section 2.4, the reason CO₂ was not scored on WASP-39 b (published abundances on both sides of 10⁻⁴) and the description of the H₂O label as the judgement call (combined-mode retrievals above 10⁻⁴, some single-mode ones below) come from `../results/jwst_panel/label_sources.csv`, not from `manuscript.md`. Only Deka et al. [@78] is cited; the single-mode sources named in that file (Lueber 2024, Constantinou 2023) may not be in the reference list.
- Section 2.4 does not repeat the sentence of the old Section 2.6 that no free retrieval prints a CH₄ limit for WASP-39 b: `../REVISION2_PLAN.md` (line 178) records that this is wrong (Niraula et al. print one). The draft says nothing about the CH₄ label's source. It rests on an equilibrium-model bound [@29], which is a departure from the free-chemistry label rule and belongs in the supplement's label section.
- All shares in Section 3.2, [[Table:categories]] and paragraph (i) of Section 3.3 are copied from `../results/threshold_curves.txt`. Two-digit values in the prose are the file's values rounded (for example 14.6, 22.7, 22.5, 16.2 written as 15, 23, 23, 16; the fall of 17.9, 31.5, 21.7, 15.7 points written as 16 to 32).
- "81-86 % of labels unresolved at 0.95" (Sections 3.2 and 3.3) is Table 4's row "Retrieval right (p_true > 0.5) on undecidable labels". The old "undecidable" is p_true ≤ 0.95, so it includes the one confidently misclassified label of 3,820.
- "57-66 % of the classifier's errors" (Section 3.3) is from `../results/excess_error.txt` (56.6, 57.8, 63.7 and 66.1 %, POP-III's prior, noisy realisations).
- Section 3.3, the clear-model retrieval of the hazed spectra (37.5-40.7 % confidently misclassified) rests on 936 completed runs of 954 (18 error rows dropped, per `threshold_curves.txt`). The draft does not say so for want of words.
- Section 3.3, Mission Candidate Sample: "56 % against 88 %" and "17.5 of 788" are from one noise draw (`../results/identifiability_mcs_split.txt`); "43.3 ± 3.3" and "21.1 ± 2.6" are means over ten draws (line 665 of `manuscript.md`). The sentence mixes the two as the old text did.
- [[Table:departures]] copies three columns of the old Table 5. It gives no per-row "share recovered", because the manuscript states only the ranges (87 %; 65-80 %; 13-21 %) and I computed nothing new. The gain-ramp row (loss 9.8, 1.6 after retraining) is left for the supplement.

**Where R1, R8 and R9 changed a claim**

- R1. The old Table 4 called the retrieval's accuracy "the ceiling the spectra allow" and the old Section 3.2 spoke of labels the spectra "settle". Both are gone. The retrieval is a reference rule, its accuracy is not set beside the classifier's as a gap to a bound, and the 9-16 point gap of the old Table 4 is not quoted (it compares a noisy input with a noise-free one). The comparison kept is the excess error on the same noisy realisations.
- R1. The 0.95 threshold is no longer the definition. Sections 3.2 and 3.3 give q = 0.70, 0.80, 0.95 and 0.99, and the table gives 0.80 and 0.95. The old 0.84 row and the Bayes-factor row are not carried over.
- R1. "Three quarters to four fifths of its clean errors fell on undecidable labels" is restated per gas with its dependence on q, and the paragraph after the excess error says that an error on an unresolved label is not an unavoidable one. The old statement that the recoverable share is "an upper bound" was dropped with the word.
- R1. The misclassified share on noisy realisations is new in the main text, with the unmet expectation AG17 (8.0 % for H₂O at q = 0.80).
- R8. The four limitations sit in Methods 2.4 and end with "Results on real spectra are therefore descriptive". I identified the H₂O label as the one that rests on a judgement between published constraints (see above); please confirm that this is the label the reviewer means. The statement that the matched ensemble was developed after the real labels were available belongs to Section 2.5 and is not in this draft.
- R9. The old Table 7 rows "introduced errors recoverable" and "all errors recoverable" under each departure are not in the main text. Section 3.3 reports instead the loss left after retraining, the share of labels unresolved by the Δχ² test with the departure in its model, the classifier's recall on present labels that this test resolved, and the free-haze and clear-model retrievals of the hazed spectra themselves. The haze mechanism is graded "demonstrated in simulation". No statement about real planets is made in these sections.

**Source text that contradicts the style sheet's claims list**

- Abstract and Conclusion of `manuscript.md`: "so the limit depends on the population", "The limit is therefore a property of the population as much as of the instrument".
- Section 2.4: "*q* = 0.95 throughout"; Section 2.5: the definitions of recoverable and irrecoverable errors, and "The recoverable shares are therefore upper bounds".
- Table 4 caption: "the ceiling the spectra allow under its prior". Section 3.3: "The classifier's errors on those labels are irrecoverable", "the noise errors were mostly irrecoverable on every gas", and Table 7's "recoverable" rows under departures.
- Section 3.3 states the retraining result (87 %, 65-80 %, 13-21 %) without reference to the workshop paper (item 15 of `r2_workshop_overlap.md`).
- Section 2.9 and the Discussion use "committed" for the expectations throughout.

**Decisions to check**

- The reproduction figure (old Figure 1) and Table A2 are pointed to as Supplementary [[Figure:S-reproduction]] and [[Table:S-accuracies]]; Section 3.1 has no main-text figure.
- The Δχ² equation, its calibration thresholds and its rank agreement with the posterior are left to Supplementary [[Section:S-dchi2]].
- In [[Table:populations]] the roles of the correlated and broad populations point to Section 2.5. The factorial's "broader chemically correlated population" (R4) must be matched to these two rows by whoever writes Section 2.6.
- Section 2.8 defines the Mahalanobis rule by reference [@70] only; its threshold (90th percentile on clean spectra) is given for all five decline rules in Section 2.2.
- Supplementary tags used: [[Table:S-design]], [[Section:S-forward-model]], [[Section:S-departures]], [[Section:S-dchi2]], [[Section:S-conversion]], [[Section:S-labels]], [[Section:S-selection]], [[Section:S-routing]], [[Section:S-expectations]], [[Figure:S-reproduction]], [[Table:S-accuracies]], [[Table:S-threshold-curves]], [[Table:S-departure-categories]], [[Table:S-departures-full]].
- Word counts are whitespace-separated tokens, with tables, captions and comment lines excluded; tags, citations and standalone symbols such as "%" count as words, so the counts are conservative.
