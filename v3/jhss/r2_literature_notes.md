# Second revision: literature notes for the retrieval ladder

Compiled 13 December 2026. Three parts: (1) Radica et al. 2026 read in full; (2) published retrieval constraints for WASP-39 b, TOI-270 d, K2-18 b and GJ 1214 b; (3) the Exo-Transmit opacity tables for SO2, H2S, Na and K.

Conventions. Abundances are log10 volume mixing ratios with 1 sigma bounds unless a limit level is given. "[paper]" after a claim means I read it in the paper's own text or table. "[figure reading]" means I read it off a rendered figure by eye, so it is approximate. "[inference]" is my own reasoning, not a statement of the paper. "[NOT VERIFIED]" means I could not confirm it from the paper itself. Values already in `v3/results/jwst_panel/label_sources.csv` are repeated only where needed for context and are marked "(in repo)".

What was read, and how. For every paper below I read the full text of the arXiv version (arXiv HTML, or the arXiv PDF converted to text for the 2022 Nature papers and Carter & May 2024). For Radica et al. I read arXiv v1, arXiv v2 and the published open-access AJ page. Tables were read as text; posterior figures were not read except for Radica et al.

---

## Part 1. Radica, Cowan, Cloutier & Wang (2026)

Reference: Radica, M., Cowan, N. B., Cloutier, R., & Wang, L. Y. (2026). On the information content of Ariel transmission spectra: Reassessing the tier system. AJ 172(5), 265. Received 8 April 2026, accepted 8 September 2026, published 13 October 2026. https://doi.org/10.3847/1538-3881/aea56d (volume, issue and article number confirmed through Crossref, https://api.crossref.org/works/10.3847/1538-3881/aea56d). arXiv:2604.07598, v1 of 8 April 2026 and v2 of 9 September 2026 ("Accepted to AJ"): https://arxiv.org/abs/2604.07598

Access: full text of all three versions. The published AJ text matches arXiv v2 in every passage I compared (abstract, criterion paragraph, results, conclusions). v1 differs from v2 in substance; the differences are listed in 1.7, because anyone who read the April preprint will remember different numbers.

### 1.1 Benchmark planets

Three planets, each simulated cloud-free and cloudy: WASP-39 b (hot Saturn, G8V host, T_eq 1166 K), HAT-P-11 b (warm Neptune, K4V, 878 K) and K2-18 b (temperate sub-Neptune, M2.5V, 235 K). WASP-39 b is one of them. [paper, Section II.1 and Table 1] https://arxiv.org/html/2604.07598v2

The paper says the compositions are "simply illustrative ... and not perfect reproductions of any of the three planets". These are simulated planets with WASP-39 b's bulk parameters, not the real JWST spectrum. [paper, Section II.1] https://arxiv.org/html/2604.07598v2

Injected abundances (Table 2 of the paper, log VMR, vertically uniform):

| Species | WASP-39 b | HAT-P-11 b | K2-18 b |
| :-- | --: | --: | --: |
| H2O | -2.49 | -2.10 | -6.87 |
| CO2 | -4.85 | -3.27 | -2.05 |
| CO | -2.35 | -1.68 | -5.00 |
| CH4 | -8.21 | -6.31 | -1.89 |
| Na | -4.54 | -3.91 | not included |
| K | -5.80 | -5.50 | not included |
| NH3 | -8.17 | -7.05 | -5.00 |
| SO2 | -6.00 | not included | not included |
| H2S | -3.81 | -4.35 | not included |
| HCN | not included | not included | -5.00 |

[paper, Table 2] https://arxiv.org/html/2604.07598v2

How these were set: WASP-39 b at 10 x solar and solar C/O (0.54), HAT-P-11 b at 50 x solar and C/O = 0.7, both from FastChem equilibrium profiles averaged over 1e-2 to 1e-5 bar and then injected as vertically constant values; SO2 on WASP-39 b raised by hand to 1e-6. K2-18 b takes CH4 and CO2 from the "two-offsets" retrieval of Madhusudhan et al. (2023) and values "consistent with their 3-sigma upper limits" for the rest. [paper, Section II.1] https://arxiv.org/html/2604.07598v2

Forward model: POSEIDON, plane-parallel, 100 layers from 100 bar to 1e-7 bar, R = 10,000, isothermal at T_eq, reference pressure 10 bar where the radius is set. Cloudy case: opaque, spatially uniform grey deck at 1e-3 bar, plus a Rayleigh slope with gamma = -4 and alpha = 1 (that is, plain H2 Rayleigh). [paper, Section II.1] https://arxiv.org/html/2604.07598v2

### 1.2 Simulated Ariel spectra: tiers, noise, binning

Tier definition used: a spectrum is at Tier X when it reaches S/N >= 7 on atmospheric features at the binning prescribed for Tier X (R about 1, 3, 1 for NIRSpec, AIRS Ch0, AIRS Ch1 at Tier 1; 10, 50, 10 at Tier 2; native at Tier 3). The paper stresses that it uses "Tier" to mean the S/N, not the binning. [paper, Section I.1] https://arxiv.org/html/2604.07598v2

All retrievals are run on native-resolution spectra (the Tier-3 grid); only the noise level changes with tier. "Binning is for plotting purposes only and the retrieval analyses are performed on the native resolution observations." [paper, Figure 2 caption and Section III] https://arxiv.org/html/2604.07598v2

Noise: an "ad-hoc" model that rescales the ArielRad noise of GJ 1214 (one-hour integration) to each star through PHOENIX spectra and the transit duration, with a fixed term p = sqrt(20^2 + 40^2) ppm (noise floor and gain noise), converted to transit-depth error with the Carter et al. (2008) formula, then inflated by 10 %. Gaussian draws; no systematics, no stellar contamination. [paper, Section II.2, equations 1 to 5] https://arxiv.org/html/2604.07598v2

Grid: seven S/N levels per planet, 10 noise realisations each, two cloud cases, three planets, so 420 retrievals. The S/N axis is "number of transits" with errors scaling as 1/sqrt(N); the transit counts for each tier come from the Edwards & Tinetti Mission Candidate Sample. [paper, Sections II.2 and III] https://arxiv.org/html/2604.07598v2

Transit counts. WASP-39 b: "a single transit actually provides Tier-1.5 S/N, with Tier 1 S/N mathematically achievable with less than a single transit"; Tier 2 in two transits. HAT-P-11 b: 14 transits for Tier 2. K2-18 b: "nearly 100 transits" for Tier 2. [paper, Sections III and IV] https://arxiv.org/html/2604.07598v2 . From the figures: WASP-39 b tier lines at about 0.3, 1.5 and 3 transits, sampled at 0.25, 0.5, 1, 2, 3, 5 and about 10 transits; K2-18 b tier lines at about 9, 94 and 186 transits. [figure reading, Figures 4 and 9] https://arxiv.org/html/2604.07598v2

### 1.3 Retrieval set-up

- Code: POSEIDON with MultiNest, 1000 live points. [paper, Section III]
- Chemistry: free. Each gas has its own vertically constant abundance. [paper, Section III]
- Gases retrieved: the same set as injected. WASP-39 b: H2O, CO2, CO, CH4, SO2, H2S, NH3, Na, K. HAT-P-11 b: the same without SO2. K2-18 b: H2O, CO2, CH4, CO, NH3, HCN. H2-H2 and H2-He CIA in all. [paper, Sections II.1 and III]
- Abundance prior: uniform in log VMR from -12 to -1 for every gas. [paper, Table 3]
- Temperature: isothermal, uniform prior 100 to 2000 K. Spot checks with the Madhusudhan & Seager profile gave "nearly identical results". [paper, Section III and Table 3]
- Radius: FREE. "We fix the planet mass ... and fit for the scaled planetary radius", prior 0.75 to 1.25 x R_p. The reference pressure is fixed at 10 bar. [paper, Sections II.1 and III, Table 3]
- Aerosols: grey deck, log P_cloud uniform from -6 to 2 (bar); modified Rayleigh slope with log alpha uniform from -4 to 8 and gamma uniform from -20 to 2; patchy cloud fraction phi uniform from 0 to 1 (Line & Parmentier), although the injected deck is uniform. [paper, Section III and Table 3]
- Free parameters: 15, 14 and 12 for WASP-39 b, HAT-P-11 b and K2-18 b. For WASP-39 b that is 9 gases + T + R_p + P_cloud + log alpha + gamma + phi. [paper, Section III; the breakdown is my count]

All of the above: https://arxiv.org/html/2604.07598v2

The retrieval model is the generating model: same code, same opacities, same gas list, same isothermal and well-mixed structure, same pressure grid and reference pressure. v2 says the retrieval adopts "an atmosphere setup ... identical to that described in Section II.1 for the forward models". v1 spelled out the consequence in a sentence that v2 and the published version drop: "By keeping the atmosphere setup the same in the retrieval as was used to generate the forward models, we ensure that any bias or uncertainty in the atmosphere inferences is purely driven by the simulated data and not differences in the retrieval vs. forward modelling setup." [paper; v2 Section III https://arxiv.org/html/2604.07598v2 ; v1 Section III https://arxiv.org/html/2604.07598v1 ]

### 1.4 Criterion

Not a Bayes factor and not a threshold probability. The paper tests "whether the marginal posterior distribution for a given species is sufficiently bounded". It compares the probability at the peak of the marginal posterior with the probability at the lower edge of the prior (log VMR = -12), against the Gaussian ratio between the 3-sigma tail and the mean, 0.011. A species is "well constrained" at a given S/N if the test passes in at least nine of the ten noise realisations. [paper, Section III] https://arxiv.org/html/2604.07598v2

My reading of the test: the posterior density at log VMR = -12 must be below 0.011 of the peak density. The sentence as printed has the ratio the other way round ("ratio of the probability value at the peak ... to the value at the lower edge ... If the marginal probability ratio is greater than this value"), which cannot be meant literally. [inference]

The paper's own caveats: the lower prior bound is arbitrary and "a different lower bound could change the number of species considered to be well constrained"; a multimodal posterior counts as constrained as long as one mode stays off the lower bound. [paper, Section III] https://arxiv.org/html/2604.07598v2

Full Bayesian model comparison was avoided for cost ("an infeasible number of retrievals"). Leave-one-out spot checks on individual realisations: species that pass the test are "generally" also detected with "decisive" evidence (delta ln B > 5.91), with Na the exception. [paper, Sections III and IV] https://arxiv.org/html/2604.07598v2

Precision is the 1 sigma posterior width in dex, averaged over the ten realisations. The paper also reports MSE = bias^2 + sigma^2. [paper, Section IV and Figure 4 caption] https://arxiv.org/html/2604.07598v2

### 1.5 Findings, tier by tier and molecule by molecule

In the text and conclusions (all [paper], https://arxiv.org/html/2604.07598v2 ):

WASP-39 b-like.
- H2O and CO2: well constrained at Tier 1, cloud-free and cloudy; "< 1 dex precision" cloud-free, "slightly lower precision" cloudy. The abstract says "<~ 1.5 dex", the body and conclusions say "< 1 dex" and "<~ 1 dex".
- "There is a minimal increase in precision moving from Tier 1 to Tier 2 in these major species."
- CO: not constrainable until "Tier 2.5" cloud-free and Tier 3 cloudy, because the CO band sits under CO2. With CO2 lowered by hand to about 1e-6, CO and CO2 are jointly constrained at Tier 1.5 cloud-free, Tier 2 cloudy.
- H2S: Tier 1.5 to 2 cloud-free. Na and K: Tier 1.5 cloud-free. All three "difficult to detect, even at Tier 3 if the atmosphere is cloudy".
- SO2: "remains undetected in both cases, even at Tier 3", because the 4 micron band covers two AIRS Ch1 bins.
- CH4 (injected -8.21) and NH3 (-8.17): never constrained. This is from Figure 5; the text does not discuss them.

HAT-P-11 b-like.
- H2O and CO2: Tier 1, "< 1 dex precision irrespective of cloud cover".
- CO: "Tier 1.5" cloud-free in the body, "Tier 1" in the conclusions; cloudy, "remain unconstrained" in the body, "requires Tier 3+" in the conclusions.
- H2S and CH4: "Tier 3+" cloud-free, unconstrained cloudy. Where constrained, precision is "~ 1 dex in most cases".

K2-18 b-like.
- Only CH4 and CO2 are constrainable at any tier. H2O (injected -6.87), NH3, CO and HCN (-5.00) are never constrained.
- CH4: Tier 1 cloud-free. Cloudy: "Tier 2 is necessary" in the body, "Tier 1 in cloudy and cloud-free atmospheres" in the conclusions and abstract.
- CO2: "Tier 1.5" cloud-free. Cloudy: "remains undetected at any tier" in the body, "2.5+ if cloudy" in the conclusions.
- Feasibility: nearly 100 transits for Tier 2, "likely prohibitive".

The body and the conclusions disagree in the three places noted above (HAT-P-11 b CO, K2-18 b cloudy CH4, K2-18 b cloudy CO2). The disagreement is in the published AJ text as well as in arXiv v2. Figure 5 sides with the conclusions. [paper; published text at https://doi.org/10.3847/1538-3881/aea56d ]

Figure 5 (the summary grid), read by colour. Tier at which each species is first consistently constrained; "no" is a white cell (never), "n/a" a grey cell (not in the model). Good to about half a tier; where it differs from the text, the text is given in brackets.

| Species | W-39 b clear | W-39 b cloudy | HAT-P-11 b clear | HAT-P-11 b cloudy | K2-18 b clear | K2-18 b cloudy |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| H2O | 1 | 1 | 1 | 1 | no | no |
| CH4 | no | no | 3.5+ | no | below 1 | 1 |
| CO2 | 1 | 1 | 1 | 1 | 1.5 | 2.5 |
| CO | 2 to 2.5 (text 2.5) | 3.5 (text 3) | 1.5 | 3.5 (text 3+) | no | no |
| SO2 | palest shade, 4+ (text: never) | palest shade, 4+ (text: never) | n/a | n/a | n/a | n/a |
| H2S | 1.5 | palest shade, 4+ | 3.5 | no | n/a | n/a |
| K | 1.5 | no | 1.5 | no | n/a | n/a |
| Na | 1.5 | palest shade, 4+ | 1 | 3.5 | n/a | n/a |
| NH3 | no | no | no | no | no | no |
| HCN | n/a | n/a | n/a | n/a | no | no |

[figure reading, Figure 5] https://arxiv.org/html/2604.07598v2/Detection_Limits_Summary.png

Numbers behind "< 1 dex", from Figures 4, 6 and 9. The tables of these values are not printed in the paper; they are said to be in the Zenodo archive, which I did not open.

WASP-39 b H2O (injected -2.49), mean 1 sigma precision in dex:

| Transits | 0.25 | 0.5 | 1 | 2 | 3 | 5 |
| :-- | --: | --: | --: | --: | --: | --: |
| Tier (lines at 0.3, 1.5, 3) | just below 1 | 1 to 2 | "1.5" | just above 2 | 3 | above 3 |
| Cloud-free | 0.52 | 0.35 | 0.32 | 0.22 | 0.17 | 0.15 |
| Cloudy | 0.60 | 0.51 | 0.43 | 0.35 | 0.35 | 0.28 |
| Cloudy median log H2O | -3.2 | -2.9 | -3.1 | -3.3 | -2.95 | -2.75 |
| Cloud-free MSE | 0.34 | 0.13 | 0.17 | 0.07 | 0.06 | 0.03 |
| Cloudy MSE | 0.83 | 0.46 | 0.55 | 0.83 | 0.34 | 0.16 |

[figure reading, Figure 4] https://arxiv.org/html/2604.07598v2

WASP-39 b CO2 (injected -4.85): cloud-free precision 0.64, 0.48, 0.40, 0.27, 0.22 dex and cloudy 0.72, 0.63, 0.51, 0.38, 0.37 dex at 0.25, 0.5, 1, 2, 3 transits. At 0.25 and 0.5 transits the pooled posterior has a tail down to the prior edge at -12; the caption says this is one realisation in ten that failed the test. [figure reading and caption, Figure 6] https://arxiv.org/html/2604.07598v2

K2-18 b CH4 (injected -1.89): cloud-free precision 0.27, 0.16, 0.11, 0.08 dex at about 10, 25, 50, 100 transits. Cloudy: an upper-limit triangle at 1 and at about 10 transits (Tier 1 is at about 9), first bounded at 25 transits with 0.47 dex, then 0.38 dex at 50 and 0.25 dex at 100. So in the cloudy case the first bounded CH4 posterior lies between Tier 1 and Tier 2, which is how the body ("Tier 2") and the conclusions ("Tier 1") can both be written from the same figure. [figure reading, Figure 9; the reconciliation is inference] https://arxiv.org/html/2604.07598v2

Bias. The text says the retrievals "generally obtain the input abundance for each chemical species to within 1 sigma" and "there is minimal systematic bias ... for any species at any precision". [paper, Section IV] In Figure 4 the cloudy H2O medians sit 0.3 to 0.8 dex below the injected value at every S/N up to Tier 3, and the cloudy MSE (0.46 to 0.83) is about twice the squared precision (0.12 to 0.36). The cloudy water abundance is therefore biased low by roughly one posterior sigma, a point the text does not draw out. [figure reading and inference] https://arxiv.org/html/2604.07598v2

### 1.6 Main recommendation

- "Ariel's Tier 1 survey need not be a 'vetting sample' to determine planets suitable for the Tier 2 survey, but could themselves yield important constraints on atmospheric chemistry, in line with the simulations of Mugnai et al."
- For giant planets, "Tier 1 already provides a solid foundation to begin to identify population-level trends". Moving up the tiers gives "moderate information gain" on species already constrained; "the real benefits come from unlocking a wider range of species".
- "Tier 3 observations should be prioritized wherever possible for giant planets over Tier 2 in order to unlock the contributions of key species like CO in cloudy atmospheres." (v2 and published only.)
- Temperate sub-Neptunes: the transit counts "may be prohibitive for the inclusion of temperate sub-Neptunes in even the Tier 1 survey".

[paper, abstract and Section V] https://arxiv.org/html/2604.07598v2

### 1.7 v1 against v2 and the published version

- Vocabulary: v1 says "detected / detectable" and calls the test a "posterior odds ratio". v2 says "well constrained" and "marginal posterior ... sufficiently bounded", and adds the caveats on the prior bound and multimodality and the leave-one-out spot checks.
- Retrieval: v1 has 14, 13 and 11 free parameters, no patchy-cloud fraction, alpha uniform from 0 to 10, gamma from -5 to 5, log P_cloud from -6 to 3. v2 adds phi and widens the haze priors.
- Results that moved: Na and K on WASP-39 b from "Tier 3 cloud-free" (v1) to "Tier 1.5" (v2). K2-18 b cloudy CH4 from "requiring Tier 2" (v1 conclusions) to "Tier 1 in cloudy and cloud-free" (v2 conclusions). K2-18 b cloudy CO2 from undetected (v1) to "2.5+" (v2 conclusions). HAT-P-11 b CO cloud-free from Tier 1 (v1 body) to Tier 1.5 (v2 body).
- v2 adds the recommendation to prioritise Tier 3 over Tier 2 for giants.
- v2 drops the sentence quoted in 1.3 on why the retrieval and the generating model were kept identical.

[paper] https://arxiv.org/html/2604.07598v1 and https://arxiv.org/html/2604.07598v2

### 1.8 In what sense the findings could look "contrasting"

What the paper states, set against what the manuscript states:

| | Radica et al. | Manuscript |
| :-- | :-- | :-- |
| Headline for giants at Tier 1 | H2O and CO2 constrained to under 1 dex on a WASP-39 b-like planet, clouds or not; Tier 1 "need not be a vetting sample" | 32 to 54 % of presence labels unresolved at Tier-1 precision; water undecided for half the planets |
| WASP-39 b | retrieved H2O within 1 sigma of the injected -2.49 | reference retrieval on the real spectrum gives a narrow posterior at -5.0, the wrong side of 1e-4 |

A reader who stops at the abstracts would take these as opposite answers to "is Tier 1 enough for water on a hot Saturn". The paper does not address the manuscript, so everything from here on is [inference].

1. Different quantity. Radica's test asks whether the posterior is bounded away from the lower prior edge at 1e-12. The manuscript asks whether the posterior puts at least 0.95 of its mass on one side of 1e-4. The two are not ordered. A gas injected near 1e-4 is "well constrained" for Radica and undecided for the manuscript. A gas at 1e-8 is "not constrained" for Radica (an upper limit) and can be decided "absent" for the manuscript.

2. Their own WASP-39 b numbers show this. CO2 is injected at -4.85, on the absent side of 1e-4, and is one of the two gases "well constrained at Tier 1". With the Tier-1 widths read from Figure 6 (0.64 dex cloud-free, 0.72 cloudy) and a Gaussian posterior centred on the truth, P(CO2 > 1e-4) is about 0.09 cloud-free and 0.12 cloudy: not decided absent at the 0.95 level. Cloudy H2O, with the median near -3.2 and a width of 0.60 dex (Figure 4), gives P(H2O > 1e-4) of about 0.91: not decided present at 0.95 either. Cloud-free H2O (-2.75, 0.52 dex) gives about 0.99, decided. So on Radica's own benchmark, three of the four "well constrained at Tier 1" cells for WASP-39 b (CO2 in both cloud cases, H2O in the cloudy case) would be undecided under the manuscript's rule, and one (cloud-free H2O) decided. The 0.25-transit column stands in for Tier 1, which the figure puts at about 0.3 transits. This rests on figure readings and a Gaussian approximation and should be recomputed from the Zenodo posteriors (https://zenodo.org/records/21456409, not opened) before it is quoted.

3. Three hand-picked points against a population. Radica's planets have fixed abundances, and the constrained gases are the ones injected well above their detection floor on favourable targets (H2O at -2.49 on a hot Saturn with a large scale height). The manuscript's fraction is over a prior population, log-uniform from 1e-9 to 1e-2, where many planets sit within a decade of the threshold or have small features. The manuscript itself attributes about a third of the water fraction to labels within half a decade of 1e-4.

4. Counted per molecule, Radica is not far from the manuscript. For the manuscript's four gases (CH4, H2O, CO2, NH3) on Radica's three cloud-free planets, 5 of 12 planet-gas pairs are well constrained at Tier 1 (H2O and CO2 on the two giants, CH4 on K2-18 b), so 7 of 12 are not. NH3 is never constrained on any planet at any tier.

5. No model error in Radica. The retrieval model is the generating model, the noise is white, and there is no stellar contamination, no missing absorber, no offset between instruments. Radica's result is an upper bound on what an ideal retrieval extracts. The manuscript's WASP-39 b result is a real spectrum fitted with a model that lacks CO, SO2, H2S, Na, K and a haze slope and holds the radius fixed. Radica frees all of these. The two results do not test the same thing, and Radica's v1 sentence (1.3) says so in the authors' own words.

6. The published record agrees that WASP-39 b's water abundance moves by orders of magnitude with the model. Free retrievals on real JWST data give log H2O anywhere from -1.1 to -6.4 (Part 2, 2.1). The manuscript's -5.0 with CO2 at -7 is close to two published results that also lack a short-wavelength baseline: Lueber et al. on G395H with a grey cloud (-5.28, CO2 -6.46) and Constantinou et al. on PRISM 3 to 5 micron alone (-4.85, CO2 -6.28). The CO2-to-H2O ratio is roughly preserved (-1.2 to -2.0 in log) while the absolute level slides, which is the signature of the normalisation degeneracy between abundance, reference radius or pressure and cloud top.

7. Radica's own cloudy case leans the same way, weakly: cloudy H2O medians 0.3 to 0.8 dex below the truth with a model that is exactly right (1.5). The manuscript's 2.5 dex is far larger, but the direction (clouds push retrieved water down) is the same.

8. Different Tier-1 noise for WASP-39 b. In Radica, Tier 1 for WASP-39 b is about 0.3 of a transit and one transit is "Tier 1.5". If the manuscript's Tier-1 noise for WASP-39 b is one whole transit, its "Tier 1" is Radica's "Tier 1.5". Worth one sentence in the response so the two are compared at the same S/N. I did not check the manuscript's transit count for WASP-39 b.

Suggested wording for the response (mine, to be checked against the ladder results): the two studies agree where they overlap. Radica et al. show that an exactly specified retrieval bounds H2O and CO2 on a favourable hot Saturn at Tier 1; the manuscript shows that a bounded posterior does not decide a presence label when the abundance lies within about one posterior width of the threshold, and that on real data the bound can be confidently wrong when the model is not the planet's.

Related preprint surfaced by the search, not read: "Beyond Five Scale Heights: Composition- and Cloud-dependent Ariel Tier-2 Requirements for sub-Neptunes", arXiv:2609.01577. [NOT VERIFIED] https://arxiv.org/abs/2609.01577

---

## Part 2. Published constraints from JWST transmission spectra

### 2.0 What the repo already holds, and disagreements found

`v3/results/jwst_panel/label_sources.csv` already carries H2O, CO2, CH4 and NH3 for all four planets, with alternatives in the notes. I rechecked the entries for these four planets against the papers and they match, with the exceptions below.

Flags.

1. Constantinou et al. (2023) is labelled "G395H" in the notes of the WASP-39b H2O row ("G395H Tiberius -4.85 ..., Eureka -3.29 ..."). The paper used NIRSpec PRISM restricted to 3 to 5 micron (the first ERS release), in the Tiberius and Eureka reductions, alone and with HST WFC3. The numbers in the note are right; the instrument label is not. [paper, abstract, Figure 1 caption and Table 1] https://arxiv.org/abs/2301.02564

2. Manuscript Section 2.6 says "No free retrieval prints a CH4 limit" for WASP-39 b. Niraula et al. (2023), a free retrieval on G395H, prints a bounded CH4 value: -5.55 +0.24/-0.27 (isothermal) and -5.81 +0.39/-9.1 (parametric P-T, unbounded below). Both lie below -4, so the absent label stands; the sentence needs a qualifier. [paper, Table 1] https://arxiv.org/abs/2303.03383 . Lueber et al. Table 2 leaves the CH4 row empty for all eight models, as the repo note says. [paper] https://arxiv.org/abs/2405.02656

3. Schlawin et al. (2024): the abstract of the arXiv version says the CO2+CH4 model is preferred over a flat line at "3.3 and 3.6 sigma" for the two pipelines; the body says 3.3 (tshirt) and 3.8 (Eureka!). The repo note uses 3.8. [paper] https://arxiv.org/abs/2410.10183

4. The reference retrieval's priors against the published values. This is not a disagreement in the table; it bears directly on the ladder. [inference from the values below]
   - Abundance ceiling 1e-2. On the three sub-Neptunes the published CH4 and CO2 medians lie above it: TOI-270 d CH4 -1.64 to -1.72 and CO2 -1.29 to -1.67; K2-18 b CH4 -1.06 to -1.74; GJ 1214 b CO2 at 91 % of the atmosphere. On WASP-39 b several published H2O values (-1.26, -1.45, -1.63) and CO values (-1.5 to -1.7) also exceed it. A ladder step that raises the ceiling, for example to -0.3 as AURA and POSEIDON use, is needed before the sub-Neptune posteriors can be compared with the literature at all.
   - H2/He background. TOI-270 d's retrieved mean molecular weight is 5.47 +1.25/-1.14 (Benneke) and 5.56 +1.10/-0.84 (Felix). A model with a fixed H2/He weight overstates the scale height by a factor above two.
   - Temperature floor 0.7 T_eq. For WASP-39 b that is about 816 K if T_eq = 1166 K (the value in Radica's Table 1; I did not check which T_eq the manuscript uses). Published terminator temperatures: 666 to 862 K (Constantinou, top of atmosphere), 804 to 847 K (Niraula, isothermal), 778 K (Ma). Most of these fall below the floor.
   - Fixed radius. Every published retrieval below either frees the radius or frees the reference pressure at a fixed radius.

### 2.1 WASP-39 b

Published abundances depend strongly on the mode, the reduction and the model. Lueber et al. make that the subject of their paper: the C, O and C/O inferred are "all mode- and model-dependent". [paper, abstract] https://arxiv.org/abs/2405.02656

Free-chemistry retrievals. Blank means not in the model or not tabulated; "unc." means included and unconstrained.

| Source, data, model | H2O | CO2 | CO | CH4 | SO2 | H2S | Na | K | T (K) |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| Constantinou 2023, PRISM 3-5 um Tiberius, AURA Mie | -4.85 +0.38/-0.35 | -6.28 +0.38/-0.31 | -4.25 +0.39/-0.35 | unc. | -7.01 +0.23/-0.20 | -5.32 +0.36/-0.42 | | | 862 +64/-63 |
| same, PRISM 3-5 um Eureka | -3.29 +0.59/-0.56 | -5.11 +0.63/-0.54 | -4.17 +0.61/-0.61 | peak near -7, unc. | -6.40 +0.39/-0.35 | -4.11 +0.49/-0.46 | | | 738 +54/-55 |
| same, Tiberius + HST WFC3 | -3.27 +0.26/-0.24 | -4.52 +0.36/-0.30 | -2.58 +0.51/-0.50 | | -5.94 +0.22/-0.19 | -4.01 +0.27/-0.24 | | | 757 +40/-43 |
| same, Eureka + HST WFC3 | -3.28 +0.33/-0.27 | -4.57 +0.51/-0.38 | -3.61 +0.37/-0.40 | | -6.31 +0.25/-0.24 | -4.17 +0.29/-0.26 | | | 666 +53/-72 |
| same, Tiberius + WFC3, parametric cloud/haze | -3.69 +0.31/-0.25 | -4.75 +0.41/-0.39 | -2.40 +0.47/-0.45 | | -6.21 +0.24/-0.23 | -4.49 +0.31/-0.25 | | | 758 +63/-61 |
| Niraula 2023, G395H, tierra, isothermal, CS-H2-25 | -1.26 +0.18/-0.20 | -2.99 +0.27/-0.27 | -14 +8/-7 (unc.) | -5.55 +0.24/-0.27 | -4.71 +0.27/-0.27 | -1.70 +0.20/-0.24 | | | 812 +47/-35 |
| Lueber 2024, NIRCam, grey, 3-parameter T | -4.15 +0.49/-0.38 | -3.34 +0.44/-0.53 | | | | | | | |
| Lueber 2024, NIRISS, grey / non-grey | -1.45 +0.19/-0.20 / -1.13 +0.08/-0.12 | | | | | | | -7.50 +0.41/-0.40 / -5.59 +0.46/-0.51 | |
| Lueber 2024, G395H, grey, isothermal | -5.28 +0.37/-0.36 | -6.46 +0.44/-0.37 | | | | | | | |
| Lueber 2024, G395H, non-grey, 2-parameter T | -6.35 +0.34/-0.33 | -6.49 +0.34/-0.28 | | | -7.55 +0.18/-0.28 | | | | |
| Lueber 2024, PRISM, grey, isothermal | -3.10 +0.20/-0.19 | -4.34 +0.24/-0.22 | -2.85 +0.17/-0.28 | | -5.68 +0.31/-0.62 | -4.07 +0.27/-0.31 | -3.75 +0.37/-0.38 | -7.01 +1.87/-1.86 | |
| Lueber 2024, PRISM, non-grey, isothermal | -3.53 +0.44/-0.31 | -5.01 +0.53/-0.35 | | | | -4.75 +0.42/-0.38 | -5.15 +0.44/-0.35 | -7.80 +1.43/-1.44 | |
| Powell 2024, MIRI LRS, six codes, Eureka! | -2.4 to -1.2 (range of 1 sigma bounds) | | | | -6.3 to -4.6 (0.5-25 ppm) | | | | |
| Deka 2025, NIRISS + PRISM + MIRI, patchy cloud + haze (in repo for H2O, CO2) | -2.08 +0.09/-0.09 | -3.74 +0.10/-0.10 | not given in the text | | -5.75 +0.15/-0.16 | -4.51 +0.30/-0.67 | -8.97 +1.97/-1.85 | -6.98 +0.17/-0.19 | |
| Deka 2025, same data, Mie aerosols (in repo for H2O, CO2) | -2.64 +0.08/-0.08 | -4.33 +0.09/-0.09 | -1.72 +0.11/-0.10 | | -5.73 +0.15/-0.16 | -3.69 +0.11/-0.11 | -8.64 +0.75/-0.76 | -8.67 +0.21/-0.23 | |
| Ma 2025, NIRISS + NIRSpec + NIRCam, TauREx, median of solution 1 (in repo for H2O, CO2) | -1.629 | -3.118 | | | | | -3.024 | -5.434 | 778 |

Sources: Constantinou Table 1 and Section IV, https://arxiv.org/abs/2301.02564 ; Niraula Table 1, https://arxiv.org/abs/2303.03383 ; Lueber Table 2, https://arxiv.org/abs/2405.02656 ; Powell main text, https://arxiv.org/abs/2407.07965 ; Deka Section III.1.1 and Table 2, https://arxiv.org/abs/2504.18815 ; Ma Table 4, https://arxiv.org/abs/2504.07823 . All [paper].

NH3: no number in any of these. Constantinou include NH3 in the canonical model and print nothing; Powell call it largely unconstrained (in repo).

Set-up of each retrieval.

- Constantinou et al. (2023). AURA, 21 free parameters: nine gases (H2O, CO, CO2, H2S, SO2, CH4, NH3, HCN, C2H2), log-uniform priors 1e-12 to 10^-0.3; Mie aerosols of ZnS and MgSiO3 with fractional coverage (inhomogeneous), particle size and vertical extent; six-parameter P-T; planet radius FREE, defined at a reference pressure of 0.1 bar; an offset between JWST and WFC3. A variant uses inhomogeneous grey cloud plus modified Rayleigh haze and moves abundances by up to 0.5 dex. Elemental enrichments for Tiberius + WFC3: O/H 15 +30/-10, C/H 21 +46/-14, S/H 17 +15/-7 x solar; for Eureka + WFC3: 4, 2 and 11 x solar. Mean molecular weight not quoted. [paper] ApJL 943, L10. https://doi.org/10.3847/2041-8213/acaead ; https://arxiv.org/abs/2301.02564
- Niraula et al. (2023). tierra with emcee, G395H only, seven gases with priors from 0.5 to -25 in log, 11 parameters (isothermal) or 13 (parametric P-T). Free parameters include the planet mass and log P0, the pressure at a fixed reference radius of 1.25 R_Jup (log P0 = -1.72 +/- 0.18). No cloud or haze parameter is described; I could not confirm whether P0 acts as an opaque surface. [paper for the listed items; cloud treatment NOT VERIFIED] log C/O = -1.73; "30 x solar metallicity based on the atmospheric composition". The H2S value, -1.70, is two to three dex above every other retrieval. ApJL 950, L17 (volume and page from memory, NOT VERIFIED). https://doi.org/10.3847/2041-8213/acd6f8 ; https://arxiv.org/abs/2303.03383
- Lueber et al. (2024). Helios-r2 (nested sampling), each of the four ERS spectra separately, abundances log-uniform from 1e-12 to 1e-1, temperature 500 to 3000 K with one to four profile parameters. Planet radius, stellar radius and log g are free under Gaussian priors (R_p = 1.279 +/- 0.051 R_Jup); retrieved R_p 1.27 to 1.31. Grey cloud (cloud-top pressure and optical depth) or a non-grey Mie-like cloud, run separately. Bayes factors: non-grey preferred for G395H (ln B = 34) and NIRISS (11); indifferent for NIRCam (0.41) and PRISM (0.61). The authors regard the G395H non-grey water as spurious: the cloud continuum "compensates for the water opacity". [paper] A&A 687, A110 (volume and page from memory, NOT VERIFIED; DOI taken from the manuscript's reference 46). https://doi.org/10.1051/0004-6361/202348802 ; https://arxiv.org/abs/2405.02656
- Powell et al. (2024). MIRI LRS 5 to 12 micron, six free-retrieval codes on three reductions, a cloud model per code (Extended Data Table 4, not read line by line). SO2 at 0.5 to 25 ppm; photochemical grids give 7.1 to 8.0 x solar, 2.5 to 6.1 ppm SO2 at 7.5 x solar. [paper] Nature 626, 979-983. https://doi.org/10.1038/s41586-024-07040-9 ; https://arxiv.org/abs/2407.07965
- Deka et al. (2025). NEXOTRANS with PyMultiNest on NIRISS (331 points), PRISM (105) and MIRI (28). Free parameters common to all models: log P_ref (the pressure at the fixed white-light radius), P-T parameters, and either patchy cloud deck plus haze (log a = 0.73, gamma = -0.71, log P_cloud = -0.52, f_c = 0.99) or Mie MgSiO3 and ZnS. Reduced chi-squared 3.30 (cloud + haze) and 2.99 (Mie): a poor fit even with nine gases. [paper] DOI from the manuscript's reference 78, NOT VERIFIED by me. https://doi.org/10.3847/1538-4357/add33d ; https://arxiv.org/abs/2504.18815
- Ma et al. (2025). TauREx; R_p free (1.209 R_Jup); isothermal T 778 K; grey cloud at 10^2.4 Pa plus a haze layer (particle size, number density, top and base); mean molecular weight 3.38; the model also retrieves SiO at -1.82. [paper, Table 4] ApJ 1002, 208 (2026). https://doi.org/10.3847/1538-4357/ae5620 ; https://arxiv.org/abs/2504.07823

Grid and equilibrium fits (the ERS papers; none is a free retrieval).

- JTEC ERS team (2023), PRISM 3 to 5.5 micron: 10 x solar, C/O 0.35, grey cloud opacity 7e-3 cm2/g; all four grids land on 10 x solar. [paper] Nature 614, 649. https://doi.org/10.1038/s41586-022-05269-w ; https://arxiv.org/abs/2208.11692
- Rustamkulov et al. (2023), PRISM: 10 x solar, C/O 0.7 (upper limit about 0.7), grey cloud kappa = 10^-2.07 cm2/g; CH4 below 5e-6 between 0.1 and 2 mbar (in repo); SO2 of 1e-5 needed for the 4.05 micron feature; detections of Na (19 sigma), H2O (33), CO2 (28), CO (7), grey cloud (21). [paper] Nature 614, 659. https://doi.org/10.1038/s41586-022-05677-y ; https://arxiv.org/abs/2211.10487
- Alderson et al. (2023), G395H: 3 to 10 x solar, C/O 0.3 to 0.46, grey cloud top near 1 mbar; SO2 about 1e-6 (10^-5.6 in the best PICASO model); CO, H2S and OCS not confirmed. The grids fit radius scaling "to account for the unknown reference pressure". Metallicity is 3 x solar with a physical cloud and 10 x solar with a grey cloud. [paper] Nature 614, 664. https://doi.org/10.1038/s41586-022-05591-3 ; https://arxiv.org/abs/2211.10488
- Ahrer et al. (2023), NIRCam: best PICASO model 10 x solar, C/O 0.229; CH4 below 5.5e-5 at 1 mbar (in repo). [paper] Nature 614, 653. https://doi.org/10.1038/s41586-022-05590-4 ; https://arxiv.org/abs/2211.10489
- Feinstein et al. (2023), NIRISS: 10 to 30 x solar, sub-solar C/O, [K/O] 0.1 to 0.5; "wavelength-dependent, non-gray clouds with inhomogeneous coverage". [paper] Nature 614, 670. https://doi.org/10.1038/s41586-022-05674-1 ; https://arxiv.org/abs/2211.10493
- Tsai et al. (2023): SO2 fitted at 1 to 10 ppm (PRISM) and 2.5 to 4.6 ppm (G395H) as vertically constant values; photochemical profiles peak at 10 to 100 ppm between 0.01 and 1 mbar; equilibrium SO2 below 1e-12 at 10 x solar. [paper] Nature 617, 483. https://doi.org/10.1038/s41586-023-05902-2 ; https://arxiv.org/abs/2211.10490
- Carter & May et al. (2024), the benchmark the manuscript uses: no retrieval. One 1D-RCPE model at 10 x solar and C/O 0.35 is fixed, and only a power-law haze plus grey cloud with a cloud fraction, and a PRISM offset (prior +/- 500 ppm, median -177 ppm), are fitted. [paper] Nature Astronomy 8, 1008. https://doi.org/10.1038/s41550-024-02292-x ; https://arxiv.org/abs/2407.13893

Reading for the ladder [inference]: published log H2O spans -1.1 to -6.4. Every value below -4 comes from a spectrum with no baseline shortward of 2.4 to 3 micron (G395H alone, NIRCam alone, PRISM 3 to 5 micron alone). The converse does not hold: Niraula et al. get -1.26 from G395H alone, so without the short wavelengths the absolute level is not fixed by the data and the model choice sets it. Once the 0.6 to 2.5 micron water bands are included, every retrieval gives -1.1 to -3.7. The manuscript's Ariel-grid spectrum does include the short wavelengths, so if the ladder still returns -5 after the radius is freed, the next suspects are the grey-only cloud (Feinstein and Deka both need non-grey or patchy aerosol) and the missing Na, K and H2S opacity that sets the continuum below 2 micron.

### 2.2 TOI-270 d

| Source, data, model | H2O | CO2 | CO | CH4 | NH3 | SO2 | H2S | Other | T (K) | MMW |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| Benneke 2024, NIRISS + G395H, SCARLET free (in repo for the four) | -1.10 +0.31/-0.92 (2.54 sigma) | -1.67 +0.40/-0.60 (4.80) | < -1.46 (95 %) | -1.64 +0.38/-0.36 (9.43) | < -4.27 (95 %) | -4.39 +1.01/-3.33 | not in model | CS2 -3.44 +0.66/-0.67 (2.55) | 385 +44/-42 | 5.47 +1.25/-1.14 |
| Holmberg 2024, WFC3 + G395H, AURA, one offset (in repo for the four) | < -1.56 (95 %); median -3.92 +1.70/-4.43 | -1.96 +0.49/-0.79 (3.6) | < -1.63 (95 %); median -4.98 +2.52/-4.03 | -2.44 +0.34/-0.46 (4.9) | < -5.75 (95 %) | -8.03 +2.31/-2.35 (unc.) | -6.16 +3.25/-3.57 (unc.) | CS2 -2.59 +0.67/-0.95 (2.8) | 305 +101/-93 at 10 mbar | not quoted |
| Holmberg 2024, G395H only | < -1.99; median -4.80 +2.09/-4.21 | -1.93 +0.49/-0.77 | < -1.63 | -2.42 +0.40/-0.53 | < -5.87 | -8.14 +2.30/-2.38 | -6.65 +3.45/-3.39 | CS2 -2.67 +0.73/-1.06 | 282 +109/-90 at 10 mbar | |
| Felix 2025, NIRISS + G395H at native resolution with LSF, BeAR fiducial (in repo for the four) | -4.11 +1.66/-4.97 | -1.29 +0.17/-0.19 | < -4 | -1.72 +0.28/-0.29 | -3.83 +0.51/-0.77 | < -5 | not in fiducial | CS2 -2.13 +0.37/-0.54 | 357 +23/-29 | 5.56 +1.10/-0.84 |
| Felix 2025, "Sulfur" model | -3.22 +0.66/-0.83 | -1.90 +0.36/-0.46 | | -2.61 +0.36/-0.38 | -5.9 +1.6/-3.9 | | | CS -1.24 +0.18/-0.27; H2CS -3.68 +0.47/-0.56; CS2 -2.56 +0.49/-0.59 | 371 +48/-46 | 5.83 +1.20/-0.95 |

Sources: Benneke Table 2, https://arxiv.org/abs/2403.03325 ; Holmberg Tables 1 and 3, https://arxiv.org/abs/2403.03244 ; Felix Tables 2 and 3, https://arxiv.org/abs/2504.13039 . All [paper]. The limit levels of Felix's "< -4" and "< -5" are not stated in the table.

Set-up.

- Benneke et al. (2024). SCARLET, ten free parameters: seven gases (CH4, CO2, H2O, CO, NH3, CS2, SO2) with log-uniform priors from 1e-10 to 1 and H2/He filling the remainder; isothermal T, prior 50 to 600 K; grey cloud-top pressure (1e-7 to 100 bar) plus a haze factor multiplying Rayleigh scattering. Result: log c_haze < -8.26, log P_cloud > -2.99 bar, so no cloud above about 1 mbar. Metallicity 225 +98/-86 x solar, Z_atm 58 +8/-12 %, C/O 0.47 +0.16/-0.19. A radius or reference-pressure parameter is not among the ten listed; how the continuum level is set is NOT VERIFIED. [paper] Still arXiv only on the abstract page, as the manuscript cites it. https://doi.org/10.48550/arXiv.2403.03325
- Holmberg & Madhusudhan (2024). AURA, fifteen gases with priors from -12 to -0.3, six-parameter P-T, reference pressure FREE at fixed R_p (log P_ref = -5.32 +0.46/-0.39 bar), inhomogeneous cloud and haze (log a, gamma, log P_c = -1.56 +1.58/-2.49, coverage 0.31 +0.30/-0.20, all poorly constrained), NIRSpec offset -84 +15/-14 ppm. "The spectrum does not provide strong constraints on the presence of clouds or hazes." The constant-limb-darkening case changes H2O to -1.04 +0.24/-0.45 and CO2 to -3.95 (in repo). [paper] A&A, DOI from the manuscript's reference 32, NOT VERIFIED by me. https://doi.org/10.1051/0004-6361/202348238 ; https://arxiv.org/abs/2403.03244
- Felix et al. (2025). BeAR; fiducial model cloud-free and isothermal (T prior 100 to 800 K); R_p FREE with a uniform prior from 1.8 to 2.3 R_Earth (retrieved 2.16 +/- 0.05); stellar radius and log g under Gaussian priors; abundances log-uniform from 1e-12 to 1; offsets for NIRISS and NRS2 (-42 +/- 9 and -14 +/- 13 ppm). [M/H] = 2.20 +/- 0.14, C/O 0.77 +0.28/-0.14. Bayes factors in the fiducial model: CH4 3e25, CO2 3e7, CS2 78, NH3 4.08, H2O 1.15, CO 0.56, SO2 0.40. [paper] A&A 701, A296. https://doi.org/10.1051/0004-6361/202555194 ; https://arxiv.org/abs/2504.13039

### 2.3 K2-18 b

| Source, data, model | H2O | CO2 | CO | CH4 | NH3 | Other | T (K) |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| Madhusudhan 2023, NIRISS + G395H, AURA, one offset (in repo for the four) | < -3.06 (95 %) | -2.09 +0.51/-0.94 (2.9 sigma) | < -3.50 (95 %) | -1.74 +0.59/-0.69 (5.0) | < -4.51 (95 %) | DMS -6.35 +1.59/-3.60 (about 1 sigma); HCN < -2.92; CH3Cl < -3.80 | 242 +79/-57 at 10 mbar |
| same, no offset | < -3.21 | -1.75 +0.45/-1.03 (2.9) | < -3.00 | -2.04 +0.61/-0.72 (4.7) | < -4.46 | DMS -4.46 +0.77/-0.88 (2.4) | 257 +127/-74 |
| same, two offsets | < -3.49 | -2.05 +0.50/-0.84 (3.2) | < -3.19 | -1.89 +0.63/-0.70 (5.0) | < -4.93 | DMS -6.87 +1.87/-3.25 | 235 +78/-56 |
| Schmidt 2025, reanalysis, POSEIDON reference (in repo for the four) | < -2.44 (95 %) | not detected; < -1.02 (95 %, conclusions) | < -2.04 | 1 sigma range -2.14 to -0.53 (about 4 sigma) | < -4.70 (95 %) | DMS < -2.51; CS2 < -2.63; CH3Cl < -1.81; OCS < -2.77; N2O < -3.56 | 120 to 358 at 10 mbar |
| Hu 2025, NIRISS + four NIRSpec visits, ExoTR, shifted average (in repo for the four) | < -5.25 (1 sigma), < -3.93 (2 sigma) | -3.35 +0.66/-0.80 | < -6.37 (1 sigma), < -5.01 (2 sigma) | -1.06 +0.24/-0.37 | < -6.87 (1 sigma), < -5.59 (2 sigma) | HCN < -5.20 (2 sigma) | "< ~210" in the text |
| Hu 2025, AURA, inhomogeneous cloud/haze | < -3.52 (2 sigma) | -2.52 +0.48/-0.57 | < -4.07 (2 sigma) | -1.09 +0.21/-0.26 | < -4.93 (2 sigma) | DMS -5.12 +0.41/-0.49; HCN < -3.81 | |

Sources: Madhusudhan Tables 2 and 3, https://arxiv.org/abs/2309.05566 ; Schmidt Sections IV.2 and VII and Table 3, https://arxiv.org/abs/2501.18477 ; Hu Tables 3, 5 and 7, https://arxiv.org/abs/2507.12622 . All [paper]. SO2 and H2S are not in any of these models; Schmidt's sulphur species are CS2 and OCS.

Set-up.

- Madhusudhan et al. (2023). AURA, 22 free parameters: 11 gases, six for P-T, four for inhomogeneous cloud and haze, one for the reference pressure at a FIXED radius of 2.61 R_Earth. Retrieved (one offset): coverage 0.63 +0.19/-0.15, log a = 8.20 +1.24/-1.89, gamma = -11.11 +2.94/-2.61, log P_c = -0.51 +0.98/-1.20 bar, log P_ref = -2.48 +/- 0.47 bar, NIRSpec offset -41 +11/-13 ppm, reduced chi-squared 1.080. Mean molecular weight not quoted. [paper] ApJL 956, L13. DOI from the manuscript's reference 31. https://doi.org/10.3847/2041-8213/acf577 ; https://arxiv.org/abs/2309.05566
- Schmidt et al. (2025). POSEIDON: same eleven gases, six-parameter P-T, patchy cloud plus haze (four parameters), reference pressure free (-6 to 0) at fixed 2.61 R_Earth, abundance priors -12 to -0.3, lowest pressure 1e-8 bar. BeAR cross-check: isothermal (50 to 1000 K), opaque cloud deck, and the 10 bar radius FREE (2.0 to 2.8 R_Earth) in place of the reference pressure. Background mean molecular weight 2.46 to 7.64 amu. CO2 and DMS inferences are "unreliable and low-significance, exhibiting high sensitivity to choices made during the reduction process and retrieval model assumptions". [paper] AJ 170, 298. DOI from the manuscript's reference 34. https://doi.org/10.3847/1538-3881/ae019a ; https://arxiv.org/abs/2501.18477
- Hu et al. (2025). ExoTR: planet radius FREE (1.305 to 5.22 R_Earth), isothermal T (100 to 500 K), one flat opaque cloud deck (log P_top from -1 to 6, in Pa), abundance priors -12 to -0.3, stellar heterogeneity (fraction and two temperatures), offsets of +/- 200 ppm. The "standard" AURA runs add inhomogeneous cloud and haze, a non-isothermal profile and heterogeneity; inhomogeneous cloud/haze is preferred over none. CO2 differs by about 0.5 dex between ExoTR and AURA "due to differences in the CO2 opacities". C/H 122 +93/-71 x solar. The retrieved cloud-top pressure, radius and mean molecular weight were not extracted. [paper for the listed items] arXiv only on the abstract page, as the manuscript cites it. https://doi.org/10.48550/arXiv.2507.12622

### 2.4 GJ 1214 b

There is no usable abundance table for this planet. The one free retrieval gives one bounded number.

- Schlawin et al. (2024), NIRSpec G395H (2.8 to 5.1 micron) with HST WFC3 and MIRI LRS. Aurora, 29 parameters: 14 abundances (H2 + He, H2O, CH4, N2, CO2, CO, HCN, NH3, OCS, CS2, H2S, SO2, C2H2, PH3, with no assumed background gas), six for P-T, four for inhomogeneous clouds and hazes, one reference pressure AND one planet radius at that pressure (both free), three offsets. Result: log CH4 = -2.25 +0.72/-1.08 "in a CO2-rich atmosphere making up 91 +8/-45 % of the bulk atmospheric composition"; CO2 preferred at 2.4 sigma and CH4 at 2.0 sigma; CO2 + CH4 against a flat line 3.3 sigma (tshirt) and 3.8 sigma (Eureka!). All other gases, H2O, NH3, CO, SO2 and H2S included, are unconstrained and no numbers are printed (in repo). The features are 50 to 80 ppm. Retrieved temperature and cloud parameters are not in the text I read. [paper, Sections III and C.1] ApJL 974, L33. https://doi.org/10.3847/2041-8213/ad7fef ; https://arxiv.org/abs/2410.10183
- Ohno et al. (2025), same data, a grid retrieval (not free chemistry) with photochemical haze microphysics: [M/H] = 3.69 +0.16/-0.16, that is about 5000 x solar, a "metal-dominated atmosphere where hydrogen is no longer the main atmospheric constituent"; C/O = 0.43 +0.36/-0.10; haze mass flux log F = -7.61 +0.41/-0.77 (g cm-2 s-1); log K_zz at 1 bar = 5.34 +0.35/-0.23 (cm2 s-1); reduced chi-squared 1.47 for 96 points and 8 parameters, instrument offsets included. With the haze production tied to photolysis, [M/H] = 3.64 +0.17/-0.12. Individual gas abundances are not tabulated. [paper] ApJL 979, L7 (reference and DOI from Crossref). https://doi.org/10.3847/2041-8213/ada02c ; https://arxiv.org/abs/2410.10186
- Kempton et al. (2023), MIRI LRS phase curve, for context: Bond albedo 0.51 +/- 0.06; dayside and nightside brightness temperatures 553 +/- 9 K and 437 +/- 19 K; both spectra show absorption at more than 3 sigma, "with H2O as the most likely cause"; best matched by GCMs with "a metallicity in excess of 100 x solar and a thick haze composed of highly reflective aerosols". The MIRI transmission spectrum is consistent with a flat line. [paper] Nature 620, 67 (volume and page from memory, NOT VERIFIED). https://doi.org/10.1038/s41586-023-06159-5 ; https://arxiv.org/abs/2305.06240

Reading for the ladder [inference]: a reference retrieval in H2/He with abundances capped at 1e-2 cannot represent this atmosphere at any rung. The comparison that can be made is qualitative: whether the retrieval prefers CO2 and CH4 over a flat line, and whether it reports its own failure to fit.

---

## Part 3. Exo-Transmit opacity tables

`fetch_external_data.sh` takes nine tables from `https://raw.githubusercontent.com/elizakempton/Exo_Transmit/master/Opac/` (H2O, CH4, CO2, O2, O3, CO, HCN, C2H2, NH3), each named `opac<Species>.dat` and checked against an md5.

All four requested files exist at the same source. Confirmed two ways without downloading: the GitHub contents listing of the `Opac` directory, and a header-only request to each URL (HTTP 200).

| File | URL | Size (bytes) |
| :-- | :-- | --: |
| opacSO2.dat | https://raw.githubusercontent.com/elizakempton/Exo_Transmit/master/Opac/opacSO2.dat | 24,331,368 |
| opacH2S.dat | https://raw.githubusercontent.com/elizakempton/Exo_Transmit/master/Opac/opacH2S.dat | 24,331,368 |
| opacNa.dat | https://raw.githubusercontent.com/elizakempton/Exo_Transmit/master/Opac/opacNa.dat | 24,628,368 |
| opacK.dat | https://raw.githubusercontent.com/elizakempton/Exo_Transmit/master/Opac/opacK.dat | 24,628,368 |

Directory listing: https://api.github.com/repos/elizakempton/Exo_Transmit/contents/Opac

Notes.

- SO2 and H2S have exactly the byte count of the H2O, CH4, CO2, O2, O3, HCN, C2H2 and NH3 tables (24,331,368), so the same layout is expected. Na and K are 297,000 bytes larger. Check the header and row width of those two before reusing the existing reader. I did not open the files, so the cause is NOT VERIFIED. (`opacCO.dat`, already in use, is also a different size: 24,371,163.)
- No md5 sums: the files were not downloaded. The fetch script needs four new checksum lines, taken on first download.
- The directory holds 31 tables in all. Others that bear on Part 2: opacOCS.dat, opacPH3.dat, opacSiO.dat, opacC2H4.dat, opacC2H6.dat, opacH2CO.dat, opacCIA.dat. There is no CS2 table, so the CS2 reported on TOI-270 d cannot be modelled from this source.
- The line lists behind the SO2 and H2S tables, and their temperature range, were not checked against Kempton et al. (2017). NOT VERIFIED. Niraula et al. warn that HITRAN-based SO2 and H2S are incomplete at WASP-39 b's temperature. [paper] https://arxiv.org/abs/2303.03383

---

## What could not be verified

1. Radica et al., Zenodo tables (https://zenodo.org/records/21456409): not opened. Every precision, median and MSE in 1.5 is read by eye from Figures 4, 6 and 9, and the Figure 5 grid is read by colour, good to about half a tier.
2. The decidability estimates in 1.8, point 2, are mine: figure readings plus a Gaussian approximation.
3. The transit count the manuscript uses for WASP-39 b's Tier-1 noise was not checked against Radica's 0.3 transits.
4. Journal volume and page given from memory, with the DOI confirmed on the arXiv abstract page: Niraula 2023, Kempton 2023, and the first pages of the JTEC, Rustamkulov and Alderson Nature papers. Lueber 2024: volume and page from memory, DOI from the manuscript.
5. DOIs taken from the manuscript's reference list and not re-resolved: Madhusudhan 2023, Holmberg 2024, Schmidt 2025, Lueber 2024, Deka 2025.
6. Niraula 2023: whether the model has any cloud, and what the free "log P0" stands for physically.
7. Benneke 2024: how the radius or reference pressure is handled; it is not among the ten listed free parameters.
8. Felix 2025: the confidence level of the "< -4" (CO) and "< -5" (SO2) limits.
9. Hu 2025: retrieved radius, cloud-top pressure, temperature posterior and mean molecular weight not extracted; only "< ~210 K" from the discussion.
10. Schlawin 2024: retrieved temperature, cloud and haze parameters and offsets; the paper prints posteriors only as figures.
11. Powell 2024: per-code values and cloud models in Extended Data Table 4 not read line by line; only the ranges quoted in the main text.
12. Deka 2025: CO for the patchy-cloud run is not given in the text I read; the retrieved temperature was not extracted.
13. Mean molecular weight is not quoted by Constantinou, Lueber, Holmberg or Madhusudhan; it would have to be derived from the abundances.
14. Posterior figures were not read for any Part 2 paper. Where a paper gives an abundance only in a corner plot, it is recorded here as not printed.
15. Exo-Transmit: contents, format and line-list provenance of the four tables; only existence and size were checked.
16. arXiv:2609.01577 was not read.
