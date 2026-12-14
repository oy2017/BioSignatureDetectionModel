## S12. The factorial decomposition in full

This section gives the full results of the 2⁴ factorial of the main text: every cell, every effect and the cells on the real labels. Each factor has the level of the re-implemented classifier (−) and that of the matched ensemble (+): the training population (P), the input and noise matching (I), the decision thresholds (T) and the architecture (A). The cells were trained on 3,809 spectra with three seeds each, and the scores are means over the seeds. The score is the mean over the four molecules of the per-molecule balanced credit. Intervals are 95 % intervals from a bootstrap crossed over planets and source models. The numbers are those of `results/factorial/factorial_effects.csv`, written by `checks/factorial_effects.py`.

**Table S17.** The sixteen cells of the factorial on the two held-out grids, ordered by their mean over the four cases, with the eight cells of the broader population trained on all 23,111 spectra (one seed) and the frozen designs scored by the same script on the same spectra. Columns five to eight are means over the four cases; the last two are the share of truly present labels called present and the false-present rate, pooled over the molecules.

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
| P− I− T− A− | 76.8 | 16.2 | −6.2 (−11.8 to −1.0) | +12.8 (6.0 to 19.8) | 56.7 | 4.2 | −1.4 (−3.4 to 0.7) | +2.7 (−0.5 to 6.0) |
| P− I− T− A+ | 72.7 | 13.0 | −10.3 (−17.8 to −3.5) | +8.7 (1.3 to 16.3) | 56.0 | 3.7 | −2.0 (−4.6 to 0.4) | +2.0 (−1.5 to 5.7) |
| P− I− T+ A− | 80.0 | 23.0 | −3.0 (−9.2 to 2.0) | +16.0 (6.7 to 25.0) | 58.8 | 8.3 | +0.8 (−1.2 to 2.5) | +4.8 (0.1 to 9.6) |
| P− I− T+ A+ | 73.0 | 15.3 | −10.0 (−18.0 to −3.0) | +9.0 (0.7 to 17.7) | 56.8 | 5.3 | −1.2 (−3.5 to 0.7) | +2.8 (−1.3 to 7.0) |
| P− I+ T− A− | 79.2 | 17.2 | −3.8 (−11.7 to 4.0) | +15.2 (8.0 to 22.8) | 59.6 | 8.0 | +1.5 (−0.8 to 3.7) | +5.6 (1.2 to 10.0) |
| P− I+ T− A+ | 81.0 | 18.3 | −2.0 (−10.7 to 6.8) | +17.0 (8.7 to 26.0) | 60.9 | 9.6 | +2.9 (−0.2 to 5.8) | +6.9 (1.9 to 12.1) |
| P− I+ T+ A− | 81.7 | 21.0 | −1.3 (−8.8 to 6.3) | +17.7 (9.3 to 26.7) | 61.5 | 11.5 | +3.5 (1.1 to 6.0) | +7.5 (1.9 to 13.2) |
| P− I+ T+ A+ | 83.0 | 20.7 | +0.0 (−8.2 to 8.3) | +19.0 (10.3 to 28.3) | 62.6 | 12.2 | +4.6 (1.3 to 8.0) | +8.6 (2.8 to 14.6) |
| P+ I− T− A− | 82.3 | 33.7 | −0.7 (−9.0 to 7.0) | +18.3 (4.3 to 31.8) | 64.4 | 25.0 | +6.3 (−2.5 to 14.5) | +10.4 (−1.1 to 21.2) |
| P+ I− T− A+ | 83.3 | 35.0 | +0.3 (−9.0 to 8.8) | +19.3 (4.3 to 33.0) | 64.3 | 25.3 | +6.3 (−2.9 to 14.7) | +10.3 (−1.5 to 21.5) |
| P+ I− T+ A− | 80.7 | 27.3 | −2.3 (−7.8 to 3.0) | +16.7 (5.3 to 28.0) | 60.6 | 15.9 | +2.6 (−1.8 to 6.8) | +6.6 (−1.0 to 14.2) |
| P+ I− T+ A+ | 81.0 | 31.0 | −2.0 (−9.0 to 4.5) | +17.0 (3.7 to 29.7) | 61.5 | 17.9 | +3.5 (−1.8 to 8.7) | +7.5 (−1.2 to 16.2) |
| P+ I+ T− A− | 87.7 | 33.8 | +4.7 (−3.5 to 12.7) | +23.7 (10.7 to 36.0) | 67.6 | 24.1 | +9.6 (1.4 to 17.1) | +13.6 (2.9 to 23.6) |
| P+ I+ T− A+ | 87.3 | 34.7 | +4.3 (−4.7 to 12.8) | +23.3 (9.7 to 36.3) | 68.0 | 25.5 | +9.9 (1.2 to 17.9) | +14.0 (2.9 to 24.4) |
| P+ I+ T+ A− | 84.7 | 27.3 | +1.7 (−5.3 to 9.2) | +20.7 (9.7 to 31.7) | 62.1 | 14.0 | +4.0 (0.5 to 7.7) | +8.1 (1.5 to 14.9) |
| P+ I+ T+ A+ | 86.7 | 31.7 | +3.7 (−4.7 to 11.8) | +22.7 (10.7 to 34.3) | 64.3 | 17.6 | +6.3 (1.5 to 11.1) | +10.3 (2.4 to 18.3) |
| Matched ensemble (frozen) |  |  | +1.0 (−8.5 to 11.5) | +20.0 (7.0 to 33.0) |  |  | +5.4 (0.4 to 10.4) | +9.4 (1.2 to 17.7) |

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

**Table S22.** Per-molecule rates on the two held-out grids (%): sensitivity (truly present labels called present), specificity (truly absent labels called absent), the false-present rate, and the positive predictive value that these rates imply at a prevalence of 10, 30 and 50 % of present labels. Intervals are 95 % crossed-bootstrap intervals. The grids' own prevalences are not those of any observed population, so the predictive values are given at stated prevalences.

| Grid, precision | Molecule | Design | Sensitivity | Specificity | False-present rate | PPV at 10 % | PPV at 30 % | PPV at 50 % |
| :-- | :-- | :-- | :-- | :-- | --: | --: | --: | --: |
| Local condensation, JWST | CH₄ | Matched ensemble (frozen) | 87 (78 to 93) | 66 (54 to 77) | 34 | 22 | 52 | 72 |
| Local condensation, JWST | CH₄ | Four-learner vote, broad population | 90 (83 to 94) | 59 (47 to 69) | 39 | 19 | 48 | 69 |
| Local condensation, JWST | CH₄ | Haze+deck-retrained design | 72 (61 to 83) | 67 (57 to 75) | 30 | 19 | 48 | 69 |
| Local condensation, JWST | CH₄ | Re-implemented classifier | 26 (16 to 38) | 90 (85 to 95) | 7 | 23 | 53 | 73 |
| Local condensation, JWST | H₂O | Matched ensemble (frozen) | 58 (49 to 66) | 83 (75 to 88) | 17 | 27 | 59 | 77 |
| Local condensation, JWST | H₂O | Four-learner vote, broad population | 67 (63 to 72) | 49 (43 to 56) | 46 | 13 | 36 | 57 |
| Local condensation, JWST | H₂O | Haze+deck-retrained design | 27 (19 to 36) | 75 (65 to 85) | 20 | 11 | 32 | 52 |
| Local condensation, JWST | H₂O | Re-implemented classifier | 16 (10 to 23) | 94 (90 to 98) | 3 | 24 | 55 | 74 |
| Local condensation, JWST | CO₂ | Matched ensemble (frozen) | 49 (37 to 61) | 88 (84 to 92) | 12 | 31 | 64 | 80 |
| Local condensation, JWST | CO₂ | Four-learner vote, broad population | 43 (31 to 54) | 91 (88 to 94) | 7 | 35 | 67 | 83 |
| Local condensation, JWST | CO₂ | Haze+deck-retrained design | 30 (20 to 42) | 88 (81 to 93) | 11 | 21 | 51 | 71 |
| Local condensation, JWST | CO₂ | Re-implemented classifier | 15 (8 to 23) | 98 (96 to 99) | 1 | 45 | 76 | 88 |
| Local condensation, JWST | NH₃ | Matched ensemble (frozen) | 41 (25 to 51) | 93 (90 to 96) | 7 | 40 | 72 | 86 |
| Local condensation, JWST | NH₃ | Four-learner vote, broad population | 35 (26 to 42) | 88 (83 to 92) | 9 | 24 | 55 | 74 |
| Local condensation, JWST | NH₃ | Haze+deck-retrained design | 3 (1 to 5) | 99 (98 to 99) | 0 | 22 | 53 | 72 |
| Local condensation, JWST | NH₃ | Re-implemented classifier | 2 (0 to 4) | 100 (100 to 100) | 0 | 69 | 89 | 95 |
| Local condensation, Tier-1 | CH₄ | Matched ensemble (frozen) | 73 (65 to 79) | 69 (59 to 78) | 31 | 21 | 50 | 70 |
| Local condensation, Tier-1 | CH₄ | Four-learner vote, broad population | 73 (65 to 81) | 62 (53 to 69) | 34 | 17 | 45 | 66 |
| Local condensation, Tier-1 | CH₄ | Haze+deck-retrained design | 27 (20 to 36) | 86 (82 to 90) | 10 | 18 | 46 | 67 |
| Local condensation, Tier-1 | CH₄ | Re-implemented classifier | 9 (5 to 14) | 97 (95 to 98) | 2 | 24 | 55 | 74 |
| Local condensation, Tier-1 | H₂O | Matched ensemble (frozen) | 42 (36 to 48) | 79 (73 to 85) | 21 | 18 | 46 | 67 |
| Local condensation, Tier-1 | H₂O | Four-learner vote, broad population | 51 (46 to 56) | 55 (50 to 62) | 36 | 11 | 33 | 53 |
| Local condensation, Tier-1 | H₂O | Haze+deck-retrained design | 15 (10 to 20) | 84 (75 to 92) | 12 | 9 | 28 | 48 |
| Local condensation, Tier-1 | H₂O | Re-implemented classifier | 7 (4 to 11) | 95 (92 to 98) | 2 | 15 | 40 | 61 |
| Local condensation, Tier-1 | CO₂ | Matched ensemble (frozen) | 33 (24 to 44) | 88 (84 to 92) | 12 | 24 | 55 | 74 |
| Local condensation, Tier-1 | CO₂ | Four-learner vote, broad population | 32 (23 to 42) | 85 (81 to 89) | 11 | 19 | 48 | 69 |
| Local condensation, Tier-1 | CO₂ | Haze+deck-retrained design | 12 (5 to 20) | 95 (91 to 98) | 4 | 20 | 49 | 70 |
| Local condensation, Tier-1 | CO₂ | Re-implemented classifier | 6 (2 to 12) | 99 (97 to 99) | 0 | 32 | 65 | 81 |
| Local condensation, Tier-1 | NH₃ | Matched ensemble (frozen) | 31 (23 to 37) | 91 (89 to 94) | 9 | 29 | 61 | 78 |
| Local condensation, Tier-1 | NH₃ | Four-learner vote, broad population | 27 (21 to 32) | 80 (75 to 85) | 14 | 13 | 37 | 58 |
| Local condensation, Tier-1 | NH₃ | Haze+deck-retrained design | 3 (2 to 5) | 97 (96 to 98) | 1 | 13 | 37 | 58 |
| Local condensation, Tier-1 | NH₃ | Re-implemented classifier | 2 (1 to 3) | 99 (99 to 100) | 0 | 28 | 60 | 78 |
| Photochemical, JWST | CH₄ | Matched ensemble (frozen) | 80 (70 to 88) | 96 (93 to 98) | 4 | 68 | 89 | 95 |
| Photochemical, JWST | CH₄ | Four-learner vote, broad population | 91 (87 to 94) | 91 (86 to 94) | 8 | 51 | 80 | 91 |
| Photochemical, JWST | CH₄ | Haze+deck-retrained design | 72 (62 to 81) | 93 (89 to 96) | 6 | 54 | 82 | 91 |
| Photochemical, JWST | CH₄ | Re-implemented classifier | 26 (15 to 39) | 98 (96 to 99) | 1 | 61 | 86 | 93 |
| Photochemical, JWST | H₂O | Matched ensemble (frozen) | 58 (50 to 66) | 78 (65 to 89) | 22 | 23 | 54 | 73 |
| Photochemical, JWST | H₂O | Four-learner vote, broad population | 80 (75 to 85) | 42 (31 to 55) | 51 | 13 | 37 | 58 |
| Photochemical, JWST | H₂O | Haze+deck-retrained design | 40 (29 to 53) | 79 (69 to 88) | 13 | 18 | 45 | 66 |
| Photochemical, JWST | H₂O | Re-implemented classifier | 25 (16 to 37) | 95 (89 to 99) | 4 | 38 | 70 | 85 |
| Photochemical, JWST | CO₂ | Matched ensemble (frozen) | 68 (58 to 79) | 87 (81 to 92) | 13 | 37 | 70 | 84 |
| Photochemical, JWST | CO₂ | Four-learner vote, broad population | 56 (45 to 69) | 89 (83 to 93) | 9 | 35 | 68 | 83 |
| Photochemical, JWST | CO₂ | Haze+deck-retrained design | 36 (26 to 49) | 86 (77 to 92) | 13 | 22 | 52 | 72 |
| Photochemical, JWST | CO₂ | Re-implemented classifier | 24 (15 to 34) | 96 (93 to 98) | 2 | 38 | 71 | 85 |
| Photochemical, JWST | NH₃ | Matched ensemble (frozen) | 16 (7 to 24) | 94 (91 to 96) | 6 | 23 | 53 | 73 |
| Photochemical, JWST | NH₃ | Four-learner vote, broad population | 19 (12 to 27) | 87 (82 to 90) | 10 | 14 | 38 | 59 |
| Photochemical, JWST | NH₃ | Haze+deck-retrained design | 2 (0 to 5) | 98 (97 to 99) | 1 | 14 | 38 | 59 |
| Photochemical, JWST | NH₃ | Re-implemented classifier | 1 (0 to 2) | 100 (99 to 100) | 0 | 20 | 49 | 69 |
| Photochemical, Tier-1 | CH₄ | Matched ensemble (frozen) | 72 (66 to 78) | 94 (90 to 96) | 6 | 55 | 83 | 92 |
| Photochemical, Tier-1 | CH₄ | Four-learner vote, broad population | 76 (71 to 82) | 87 (82 to 90) | 10 | 39 | 71 | 85 |
| Photochemical, Tier-1 | CH₄ | Haze+deck-retrained design | 29 (22 to 40) | 96 (93 to 98) | 3 | 44 | 75 | 87 |
| Photochemical, Tier-1 | CH₄ | Re-implemented classifier | 9 (5 to 13) | 99 (99 to 100) | 0 | 60 | 85 | 93 |
| Photochemical, Tier-1 | H₂O | Matched ensemble (frozen) | 52 (44 to 61) | 74 (64 to 83) | 26 | 18 | 46 | 67 |
| Photochemical, Tier-1 | H₂O | Four-learner vote, broad population | 63 (56 to 69) | 48 (38 to 57) | 43 | 12 | 34 | 54 |
| Photochemical, Tier-1 | H₂O | Haze+deck-retrained design | 24 (17 to 33) | 86 (77 to 92) | 10 | 16 | 42 | 63 |
| Photochemical, Tier-1 | H₂O | Re-implemented classifier | 14 (8 to 22) | 96 (92 to 99) | 3 | 27 | 59 | 77 |
| Photochemical, Tier-1 | CO₂ | Matched ensemble (frozen) | 39 (29 to 50) | 85 (79 to 89) | 15 | 22 | 52 | 72 |
| Photochemical, Tier-1 | CO₂ | Four-learner vote, broad population | 39 (32 to 49) | 81 (74 to 86) | 16 | 18 | 47 | 67 |
| Photochemical, Tier-1 | CO₂ | Haze+deck-retrained design | 11 (5 to 19) | 92 (87 to 96) | 6 | 14 | 38 | 59 |
| Photochemical, Tier-1 | CO₂ | Re-implemented classifier | 6 (2 to 12) | 97 (95 to 99) | 1 | 22 | 52 | 72 |
| Photochemical, Tier-1 | NH₃ | Matched ensemble (frozen) | 21 (15 to 28) | 89 (86 to 92) | 11 | 18 | 46 | 66 |
| Photochemical, Tier-1 | NH₃ | Four-learner vote, broad population | 22 (16 to 29) | 76 (72 to 81) | 17 | 10 | 29 | 49 |
| Photochemical, Tier-1 | NH₃ | Haze+deck-retrained design | 3 (1 to 6) | 97 (96 to 98) | 1 | 11 | 33 | 53 |
| Photochemical, Tier-1 | NH₃ | Re-implemented classifier | 1 (0 to 3) | 99 (99 to 100) | 0 | 14 | 39 | 60 |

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
| Matched ensemble (frozen) minus four-learner vote, broad population | −2.0 (−10.5 to 7.0) | −2.5 (−7.0 to 2.0) | +0.5 (−6.5 to 9.0) | +0.5 (−2.0 to 3.2) | −2.5 (−4.3 to −0.6) | +3.0 (1.2 to 5.0) |
| Matched ensemble (frozen) minus every label called absent | +20.0 (7.0 to 33.0) | +30.0 (20.0 to 41.0) | −10.0 (−17.0 to −4.0) | +9.4 (1.2 to 17.8) | +17.3 (11.1 to 24.1) | −7.8 (−11.8 to −4.3) |
| Haze+deck-retrained design minus every label called absent | +19.0 (9.5 to 28.5) | +24.0 (16.5 to 32.0) | −5.0 (−9.0 to −1.5) | +4.0 (−0.5 to 8.6) | +7.1 (3.9 to 10.7) | −3.0 (−5.6 to −1.2) |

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
