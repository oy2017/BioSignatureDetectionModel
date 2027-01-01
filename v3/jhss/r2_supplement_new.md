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

This section gives every run of the retrieval ladder of the main text. The baseline (L0) is the reference retrieval as it was run on the real spectra: CH₄, H₂O, CO₂ and NH₃ free over 10⁻⁹ to 10⁻² in a hydrogen-helium atmosphere, an isothermal temperature between 0.7 and 1.05 of the catalogue's equilibrium temperature, a grey cloud top between 5 × 10² and 10⁶ Pa, the radius fixed and a depth offset free. Each rung changes what Table S28 lists. Every run used nested sampling on the measured bins, stopped when the remaining evidence would raise ln Z by less than 0.5, once with the spectrum's JWST errors and once with Ariel's Tier-1 σ in the likelihood. The sampler was set by the kind of rung. The baseline and the single-change rungs (7 to 12 free parameters) used nestle (multi-ellipsoid bounds, each new point drawn uniformly within them) with 200 live points. The combined rungs L5 and L6 (13 to 15 free parameters) used dynesty 3.2.0 (multi-ellipsoid bounds, each new point found by random-slice sampling with 45 slices) with 100 live points (400 in the cases named below) and the same prior, likelihood and stopping rule, on the measured and on the simulated spectra alike, because a uniform draw within ellipsoids is accepted ever more rarely as the number of parameters grows. nestle was also run on the combined rungs with 100 live points: it reached the stopping rule in 13 of the 16 on the measured spectra, and Table S33 sets its results beside those of dynesty with 100 live points for those and for 2 of the simulated spectra. On a 15-dimensional correlated Gaussian with a known evidence and 100 live points, dynesty at this setting returns the posterior widths to within 1 % and a ln Z that is 0.29 ± 0.14 too high, and nestle a ln Z that is 2.39 ± 0.09 too high (`checks/sampler_bias_check.py`). Differences of ln Z of a few units are therefore not interpreted, between a single-change rung and a combined one least of all; the differences the text relies on are of tens to hundreds. Slice sampling keeps the shares of separate solutions less well than a uniform draw does (`checks/dynesty_check.py`), so each of the 85 dynesty runs was checked for separate solutions (`checks/modes_check.py`). In 67 the live points never divided in two groups of 15 or more. In 5 (WASP-39 b, JWST errors, L5; GJ 1214 b, JWST errors, L6, 400 live points; WASP-39 b, Tier-1 σ, L6, simulated spectrum 110; WASP-39 b, JWST errors, L5, second seed; WASP-39 b, Tier-1 σ, L5, simulated spectrum 7, 400 live points) they did for a time, and the smaller group lay more than 10 units of ln L below the final posterior, so it has no share in it. In 8 runs of simulated spectra the smaller group reached within a few units of ln L of the final posterior with H₂O above 10⁻⁴ in both groups: WASP-39 b, Tier-1 σ, L5, simulated spectrum 7 (median log H₂O −0.98 in the smaller group and −0.99 in the other, 0.0 units apart); WASP-39 b, Tier-1 σ, L6, simulated spectrum 101 (median log H₂O −1.58 in the smaller group and −2.27 in the other, 0.3 units apart); WASP-39 b, Tier-1 σ, L5, simulated spectrum 10, 400 live points (median log H₂O −1.18 in the smaller group and −2.06 in the other, 1.4 units apart); WASP-39 b, Tier-1 σ, L5, simulated spectrum 16, 400 live points (median log H₂O −0.90 in the smaller group and −1.84 in the other, 0.1 units apart); WASP-39 b, Tier-1 σ, L5, simulated spectrum 1, 400 live points (median log H₂O −2.32 in the smaller group and −1.03 in the other, 1.6 units apart); WASP-39 b, Tier-1 σ, L5, simulated spectrum 3, 400 live points (median log H₂O −1.98 in the smaller group and −1.06 in the other, 2.1 units apart); WASP-39 b, Tier-1 σ, L5, simulated spectrum 6, 400 live points (median log H₂O −2.59 in the smaller group and −1.04 in the other, 0.8 units apart); WASP-39 b, Tier-1 σ, L5, simulated spectrum 8, 400 live points (median log H₂O −2.59 in the smaller group and −1.34 in the other, 0.8 units apart); the counts of Tables S31 and S32 do not depend on the shares of these groups. In 1 more the two groups lie on the two sides of 10⁻⁴: WASP-39 b, Tier-1 σ, L5, simulated spectrum 13, 400 live points (median log H₂O −1.14 in the smaller group and −4.50 in the other, 4.5 units apart); there the probability that H₂O exceeds 10⁻⁴ rests on the shares of the two groups, and Table S34 gives it as the run returned it. The other 4 are runs of GJ 1214 b at JWST errors, the case of the next paragraph. 6 of the dynesty runs evaluated four proposals at once on four processes. 20 of the runs computed the molecular opacity sum with a replacement that performs TauREx's arithmetic in the same order without its repeated look-ups (`fast_absorption.py`); on 880 test models across the four planets and every rung its spectra equal TauREx's to the last bit (`checks/fast_absorption_check.py`). The numbers are those of `results/ladder/ladder.csv`, written by `ladder_retrieval.py`, and of `results/ladder/ladder_summary.txt`, written by `checks/ladder_tables.py`; where a run was made more than once, the tables use the last attempt with the rung's sampler that reached the stopping rule, or the run with 400 live points where the rule below calls for one (`ladder_rows.py`).

Every combined rung on a measured spectrum was run twice independently with 100 live points: by nestle and by dynesty where nestle reached the stopping rule (13 cases), and by dynesty under two seeds where it did not (WASP-39 b, JWST errors, L5; GJ 1214 b, JWST errors, L6; GJ 1214 b, JWST errors, L5). A rule recorded on 21 December 2026, before 11 of the 13 pairs of samplers existed and before any run with more live points (`REVISION_EXPECTATIONS.md`), says what follows from a pair that does not agree: where the two runs put a scored label in different categories at q = 0.95, or differ by more than 0.2 in the posterior probability that any of the four abundances exceeds 10⁻⁴, the case is run again with 400 live points, and Tables S29 and S30, the figure and the main text give that run. In 11 cases the two runs agree: no label changes category, and the largest difference in a probability is 0.15. The rule applies in 5: WASP-39 b, JWST errors, L6, where the probability for H₂O is 0.953 from nestle and 0.944 from dynesty, on the two sides of the threshold; K2-18 b, Tier-1 σ, L6, where the probability for NH₃ is 0.027 from nestle and 0.063 from dynesty, on the two sides of the threshold; K2-18 b, JWST errors, L6, where the probabilities differ by up to 0.78 between the two samplers; GJ 1214 b, JWST errors, L6, where the probabilities differ by up to 0.34 between the two seeds; GJ 1214 b, JWST errors, L5, where the probabilities differ by up to 0.27 between the two seeds. Table S33 lists every one of these runs. On GJ 1214 b, JWST errors, L6, the second seed found no fit better than ln L = −28.4; 0.60 of the other seed's posterior lies above that value (best fit −24.5), and 0.54 of the posterior of the run with 400 live points (best fit −24.4). With 400 live points ln Z is −41.64 ± 0.18, between the −41.25 and −42.82 of the two seeds, and the probabilities are CH₄ 0.14, H₂O 0.75, CO₂ 0.62, NH₃ 0.07; every scored label is unresolved. On GJ 1214 b, JWST errors, L5, the second seed found no fit better than ln L = −28.5; 0.51 of the other seed's posterior lies above that value (best fit −24.4), and 0.24 of the posterior of the run with 400 live points (best fit −25.3). With 400 live points ln Z is −43.47 ± 0.18, between the −42.63 and −44.02 of the two seeds, and the probabilities are CH₄ 0.26, H₂O 0.54, CO₂ 0.60, NH₃ 0.10; every scored label is unresolved. In these cases 100 live points do not settle how much weight the best-fitting region carries, and the text relies only on what the three runs share. On WASP-39 b, JWST errors, L6, the run with 400 live points gives ln Z = −494.72 ± 0.32 (nestle −491.38 ± 0.61, dynesty with 100 live points −494.94 ± 0.64) and the probabilities CH₄ 0.00, H₂O 0.94, CO₂ 0.00, NH₃ 0.00; the scored labels are CH₄ confidently recoverable, H₂O unresolved. On K2-18 b, Tier-1 σ, L6, the run with 400 live points gives ln Z = −84.37 ± 0.17 (nestle −83.23 ± 0.32, dynesty with 100 live points −84.11 ± 0.34) and the probabilities CH₄ 0.60, H₂O 0.20, CO₂ 0.59, NH₃ 0.04; the scored labels are CH₄ unresolved, NH₃ confidently recoverable. On K2-18 b, JWST errors, L6, the run with 400 live points gives ln Z = −220.01 ± 0.24 (nestle −217.88 ± 0.46, dynesty with 100 live points −219.66 ± 0.47) and the probabilities CH₄ 0.44, H₂O 0.01, CO₂ 0.44, NH₃ 0.00; the scored labels are CH₄ unresolved, NH₃ confidently recoverable. Its posterior has two parts that fit equally well: CH₄ above 10⁻⁴ (median log abundance −2.36, best fit ln L = −193.9) and below it (median −5.24, best fit −192.6). The first part holds 0.21 of nestle's posterior, 0.98 of dynesty's with 100 live points and 0.44 with 400. The three runs agree on the two parts and on their equal fit and not on their weights, so the text states the weight as that of the largest run and draws no conclusion that needs it.

The combined-rung runs of the simulated spectra (Tables S31 and S32) were first made once each with 100 live points, so the rule above did not cover them. In 5 of the 20 runs of the set simulated from L5, the simulated model itself had a higher likelihood than any point the sampler had kept (by 1.0 to 3.8 in ln L). A check recorded on 23 December 2026, before it was run, took the spectrum with the largest such excess (spectrum 13) and one spectrum of the set simulated from L6 (spectrum 106) and ran each again with 400 live points. Its criterion: a set stands as run if the probability that H₂O exceeds 10⁻⁴ is within 0.2 of the run with 100 live points and the posterior median of log H₂O is within one decade of it; otherwise every combined-rung run of that set is made again with 400 live points and the set is reported from those. Spectrum 106 met it: the probability is 0.993 with 400 live points and 1.000 with 100, and the median −1.55 and −1.46. Spectrum 13 did not: the probability is 0.759 with 400 live points and 0.999 with 100 (medians −1.72 and −1.18). The larger run found a best fit 5.5 higher in ln L and has 0.18 of its posterior within half a decade of the simulated log H₂O, where the smaller run has 0.002: the smaller run had missed the region of the simulated model. The other 19 combined-rung runs of the set simulated from L5 were therefore made again with 400 live points, and Table S31, the main text and expectation AG13 use the 20 runs with 400 live points. Over the 20 spectra the probability differs between the two runs by more than 0.2 in 2 (spectra 13 and 17) and by at most 0.10 in the others, and the posterior medians differ by at most 1.8 decades. No probability lies on different sides of 0.5, and 6 lie on different sides of 0.95 (spectra 2, 9, 13, 15, 17 and 19), so that 16 of the 20 are above 0.95 with 400 live points and 18 with 100. Because single runs with 100 live points moved across the 0.95 line in this way, the set simulated from L6 was also run again with 400 live points, although its check had passed and the criterion did not require it (recorded on 29 December 2026, before any of those runs). [[TODO: 1 of the 20 runs of the set simulated from L6 with 400 live points had finished when this was written; Table S32 gives the runs with 100 live points until all have.]] Table S34 lists both runs of every simulated spectrum. The baseline runs of the simulated spectra (nestle, 200 live points, 7 free parameters) were not part of the check and stand.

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

**Table S29.** Every run of the ladder on the real spectra. Δ ln Z is the log-evidence minus the baseline's for the same spectrum and errors; χ² per bin is that of the best-fitting sample over the measured bins; T is the posterior median temperature. For each molecule the cell gives the posterior median of the logarithm of the abundance, its 16th to 84th percentiles and, after the semicolon, the posterior probability that the abundance exceeds 10⁻⁴. A dagger marks a run with 400 live points (see the text above and Table S33).

| Planet, errors | Rung | Free parameters | Δ ln Z | χ² per bin | T (K) | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | :-- | --: | --: | --: | --: | :-- | :-- | :-- | :-- |
| WASP-39 b, JWST errors | L0 | 7 | 0.0 | 19.27 | 820 | −8.87 (−8.96 to −8.75); 0.00 | −4.99 (−5.01 to −4.98); 0.00 | −7.05 (−7.08 to −7.01); 0.00 | −7.90 (−8.10 to −7.74); 0.00 |
|  | L1 | 8 | 433.9 | 10.77 | 821 | −8.96 (−8.99 to −8.90); 0.00 | −4.50 (−4.54 to −4.45); 0.00 | −5.84 (−5.90 to −5.79); 0.00 | −8.88 (−8.97 to −8.73); 0.00 |
|  | L2 | 7 | −0.5 | 19.27 | 820 | −9.36 (−10.62 to −8.94); 0.00 | −4.99 (−5.01 to −4.97); 0.00 | −7.05 (−7.08 to −7.02); 0.00 | −7.93 (−8.21 to −7.76); 0.00 |
|  | L2t | 7 | 367.9 | 12.17 | 430 | −8.92 (−8.98 to −8.81); 0.00 | −3.36 (−3.44 to −3.30); 1.00 | −4.23 (−4.32 to −4.14); 0.01 | −8.77 (−8.94 to −8.52); 0.00 |
|  | L3 | 9 | 87.6 | 17.35 | 820 | −8.91 (−8.97 to −8.81); 0.00 | −4.95 (−4.98 to −4.91); 0.00 | −6.94 (−6.98 to −6.90); 0.00 | −8.52 (−8.80 to −8.22); 0.00 |
|  | L3a | 7 | −0.8 | 19.27 | 820 | −8.88 (−8.97 to −8.75); 0.00 | −5.00 (−5.01 to −4.98); 0.00 | −7.05 (−7.08 to −7.01); 0.00 | −7.91 (−8.16 to −7.75); 0.00 |
|  | L3m | 8 | −3.2 | 19.29 | 820 | −8.87 (−8.97 to −8.75); 0.00 | −4.99 (−5.01 to −4.97); 0.00 | −7.04 (−7.07 to −7.01); 0.00 | −7.90 (−8.12 to −7.73); 0.00 |
|  | L4 | 12 | 15.0 | 18.72 | 820 | −8.74 (−8.89 to −8.58); 0.00 | −4.95 (−4.97 to −4.93); 0.00 | −6.99 (−7.03 to −6.96); 0.00 | −7.43 (−7.54 to −7.33); 0.00 |
|  | L5 | 15 | 490.7 | 8.96 | 822 | −10.63 (−11.62 to −9.62); 0.00 | −4.09 (−4.20 to −3.97); 0.23 | −5.55 (−5.66 to −5.44); 0.00 | −10.28 (−11.41 to −9.20); 0.00 |
|  | L6† | 15 | 529.2 | 8.71 | 703 | −10.68 (−11.59 to −9.69); 0.00 | −3.77 (−3.92 to −3.61); 0.94 | −5.07 (−5.23 to −4.90); 0.00 | −10.51 (−11.54 to −9.37); 0.00 |
| WASP-39 b, Tier-1 σ | L0 | 7 | 0.0 | 0.24 | 871 | −8.25 (−8.75 to −7.69); 0.00 | −5.02 (−5.25 to −4.81); 0.00 | −7.14 (−7.56 to −6.77); 0.00 | −7.92 (−8.63 to −7.15); 0.00 |
|  | L1 | 8 | 3.0 | 0.17 | 874 | −8.30 (−8.74 to −7.74); 0.00 | −4.73 (−5.01 to −4.45); 0.01 | −6.57 (−7.14 to −6.03); 0.00 | −8.08 (−8.68 to −7.44); 0.00 |
|  | L2 | 7 | −0.1 | 0.23 | 871 | −9.80 (−11.20 to −8.27); 0.00 | −5.03 (−5.27 to −4.79); 0.00 | −7.17 (−7.60 to −6.78); 0.00 | −9.26 (−11.17 to −7.63); 0.00 |
|  | L2t | 7 | 4.7 | 0.18 | 428 | −8.03 (−8.69 to −7.23); 0.00 | −3.51 (−3.97 to −3.03); 0.86 | −4.29 (−5.26 to −3.56); 0.34 | −7.64 (−8.53 to −6.69); 0.00 |
|  | L3 | 9 | −1.1 | 0.23 | 883 | −7.79 (−8.58 to −6.75); 0.00 | −4.03 (−4.90 to −2.64); 0.49 | −6.16 (−7.08 to −4.82); 0.01 | −7.49 (−8.46 to −6.10); 0.00 |
|  | L3a | 7 | −1.1 | 0.24 | 874 | −8.27 (−8.74 to −7.67); 0.00 | −5.02 (−5.25 to −4.77); 0.02 | −7.13 (−7.51 to −6.72); 0.00 | −7.85 (−8.65 to −7.14); 0.00 |
|  | L3m | 8 | −0.4 | 0.24 | 874 | −7.91 (−8.62 to −6.85); 0.00 | −4.29 (−4.96 to −2.74); 0.42 | −6.44 (−7.11 to −4.99); 0.01 | −7.44 (−8.48 to −6.16); 0.00 |
|  | L4 | 12 | −1.9 | 0.22 | 859 | −7.97 (−8.63 to −7.27); 0.00 | −4.28 (−4.66 to −3.95); 0.21 | −6.44 (−6.91 to −6.05); 0.00 | −7.54 (−8.45 to −6.63); 0.00 |
|  | L5 | 15 | 1.7 | 0.17 | 955 | −7.59 (−9.89 to −5.23); 0.03 | −0.95 (−1.33 to −0.67); 1.00 | −2.57 (−3.35 to −2.08); 0.97 | −7.60 (−10.70 to −4.90); 0.04 |
|  | L6 | 15 | 3.6 | 0.14 | 589 | −8.88 (−10.84 to −6.98); 0.00 | −1.86 (−2.86 to −1.32); 0.97 | −3.30 (−4.32 to −2.58); 0.76 | −8.66 (−10.80 to −6.51); 0.00 |
| TOI-270 d, JWST errors | L0 | 7 | 0.0 | 8.96 | 274 | −3.21 (−3.50 to −3.01); 0.99 | −2.15 (−2.40 to −2.04); 1.00 | −7.88 (−8.65 to −6.95); 0.00 | −7.58 (−8.47 to −6.51); 0.00 |
|  | L1 | 8 | 14.6 | 8.56 | 275 | −2.20 (−2.36 to −2.08); 1.00 | −2.31 (−2.71 to −2.09); 0.98 | −7.39 (−8.41 to −6.20); 0.00 | −2.07 (−2.15 to −2.02); 1.00 |
|  | L2 | 7 | 35.3 | 8.20 | 275 | −1.32 (−1.53 to −1.13); 1.00 | −1.90 (−4.31 to −1.35); 0.83 | −8.65 (−10.93 to −6.30); 0.00 | −0.87 (−0.98 to −0.76); 1.00 |
|  | L2t | 7 | 54.6 | 7.73 | 151 | −2.06 (−2.15 to −2.01); 1.00 | −2.59 (−3.26 to −2.23); 0.94 | −6.58 (−7.94 to −5.59); 0.00 | −2.12 (−2.31 to −2.03); 1.00 |
|  | L3 | 9 | 165.2 | 5.18 | 292 | −2.69 (−3.17 to −2.30); 0.99 | −3.35 (−5.88 to −2.59); 0.68 | −4.47 (−5.15 to −3.91); 0.20 | −7.33 (−8.43 to −6.12); 0.00 |
|  | L4 | 10 | 22.9 | 8.39 | 277 | −3.09 (−3.30 to −2.89); 1.00 | −2.64 (−3.25 to −2.19); 0.96 | −7.88 (−8.62 to −6.95); 0.00 | −7.71 (−8.58 to −6.60); 0.00 |
|  | L5 | 13 | 165.2 | 5.05 | 286 | −2.58 (−3.26 to −2.00); 1.00 | −2.92 (−4.84 to −1.97); 0.80 | −4.39 (−5.15 to −3.71); 0.32 | −8.77 (−10.86 to −6.78); 0.00 |
|  | L6 | 13 | 172.9 | 4.86 | 191 | −1.92 (−2.27 to −1.64); 1.00 | −7.40 (−10.30 to −3.91); 0.17 | −3.76 (−4.37 to −3.27); 0.67 | −9.04 (−11.03 to −6.74); 0.00 |
| TOI-270 d, Tier-1 σ | L0 | 7 | 0.0 | 0.74 | 304 | −4.57 (−6.86 to −3.49); 0.34 | −6.56 (−8.15 to −4.56); 0.08 | −7.53 (−8.40 to −6.25); 0.00 | −6.87 (−8.24 to −5.32); 0.04 |
|  | L1 | 8 | 0.5 | 0.72 | 298 | −3.66 (−5.66 to −2.75); 0.58 | −6.21 (−7.98 to −4.03); 0.15 | −7.12 (−8.36 to −5.79); 0.01 | −6.12 (−8.03 to −3.56); 0.20 |
|  | L2 | 7 | 1.6 | 0.69 | 300 | −1.96 (−6.77 to −0.92); 0.69 | −5.99 (−9.62 to −1.88); 0.32 | −7.51 (−10.39 to −4.47); 0.13 | −0.78 (−7.24 to −0.46); 0.79 |
|  | L2t | 7 | 1.8 | 0.70 | 168 | −3.00 (−4.03 to −2.41); 0.83 | −5.87 (−7.97 to −3.68); 0.20 | −6.90 (−8.22 to −5.10); 0.06 | −5.61 (−7.84 to −2.87); 0.31 |
|  | L3 | 9 | 3.8 | 0.62 | 316 | −3.25 (−6.70 to −2.36); 0.64 | −5.94 (−7.99 to −3.24); 0.26 | −6.43 (−8.03 to −4.46); 0.10 | −5.94 (−7.99 to −3.79); 0.19 |
|  | L4 | 10 | −0.3 | 0.70 | 297 | −3.89 (−5.71 to −3.23); 0.54 | −6.24 (−7.85 to −4.34); 0.11 | −7.24 (−8.36 to −5.91); 0.00 | −6.78 (−8.16 to −5.10); 0.06 |
|  | L5 | 13 | 3.5 | 0.63 | 311 | −1.88 (−6.43 to −0.74); 0.73 | −6.29 (−10.06 to −1.92); 0.32 | −8.87 (−11.00 to −5.90); 0.06 | −7.44 (−10.33 to −3.06); 0.22 |
|  | L6 | 13 | 3.8 | 0.61 | 227 | −2.44 (−8.32 to −1.07); 0.62 | −6.00 (−9.27 to −2.78); 0.29 | −7.35 (−10.25 to −4.48); 0.12 | −7.92 (−10.74 to −3.82); 0.17 |
| K2-18 b, JWST errors | L0 | 7 | 0.0 | 4.16 | 274 | −5.12 (−5.35 to −4.88); 0.00 | −8.77 (−8.94 to −8.45); 0.00 | −4.83 (−5.26 to −4.33); 0.04 | −8.47 (−8.84 to −7.99); 0.00 |
|  | L1 | 8 | −0.5 | 4.16 | 274 | −5.13 (−5.35 to −4.86); 0.00 | −8.77 (−8.93 to −8.47); 0.00 | −4.83 (−5.32 to −4.26); 0.09 | −8.51 (−8.86 to −8.04); 0.00 |
|  | L2 | 7 | 2.9 | 4.12 | 278 | −5.28 (−5.51 to −5.04); 0.00 | −10.69 (−11.58 to −9.65); 0.00 | −5.05 (−5.46 to −4.57); 0.02 | −10.33 (−11.49 to −8.94); 0.00 |
|  | L2t | 7 | 1.0 | 4.13 | 328 | −5.27 (−5.49 to −5.01); 0.00 | −8.74 (−8.92 to −8.43); 0.00 | −5.36 (−5.73 to −4.92); 0.01 | −8.59 (−8.88 to −8.15); 0.00 |
|  | L3 | 9 | −2.0 | 4.17 | 274 | −5.07 (−5.31 to −4.82); 0.00 | −8.74 (−8.92 to −8.41); 0.00 | −4.77 (−5.20 to −4.26); 0.07 | −8.45 (−8.84 to −8.00); 0.00 |
|  | L4 | 10 | 4.3 | 4.01 | 279 | −5.14 (−5.35 to −4.91); 0.00 | −8.74 (−8.92 to −8.42); 0.00 | −5.49 (−5.89 to −5.10); 0.00 | −8.25 (−8.74 to −7.74); 0.00 |
|  | L5 | 13 | 1.1 | 3.97 | 277 | −5.31 (−5.51 to −5.08); 0.00 | −10.65 (−11.58 to −9.70); 0.00 | −5.67 (−6.01 to −5.26); 0.00 | −10.00 (−11.38 to −8.62); 0.00 |
|  | L6† | 13 | 6.1 | 3.89 | 408 | −4.71 (−5.41 to −2.20); 0.44 | −9.98 (−11.34 to −7.91); 0.01 | −4.79 (−5.82 to −1.48); 0.44 | −9.78 (−11.28 to −8.05); 0.00 |
| K2-18 b, Tier-1 σ | L0 | 7 | 0.0 | 1.41 | 242 | −5.09 (−5.91 to −3.93); 0.17 | −7.82 (−8.61 to −6.19); 0.02 | −4.88 (−6.18 to −3.25); 0.30 | −7.88 (−8.64 to −6.74); 0.00 |
|  | L1 | 8 | −0.2 | 1.41 | 242 | −4.80 (−5.78 to −3.76); 0.22 | −7.77 (−8.58 to −6.22); 0.02 | −4.72 (−5.99 to −3.18); 0.32 | −7.81 (−8.62 to −6.63); 0.00 |
|  | L2 | 7 | 0.0 | 1.39 | 246 | −5.46 (−6.26 to −4.04); 0.16 | −9.65 (−11.17 to −7.32); 0.03 | −5.41 (−6.58 to −3.13); 0.24 | −9.39 (−11.10 to −7.53); 0.00 |
|  | L2t | 7 | −0.5 | 1.40 | 260 | −4.99 (−5.99 to −3.95); 0.18 | −7.72 (−8.59 to −5.96); 0.03 | −4.76 (−6.16 to −3.31); 0.30 | −7.72 (−8.52 to −6.59); 0.00 |
|  | L3 | 9 | −1.2 | 1.41 | 248 | −4.65 (−5.75 to −3.49); 0.30 | −7.21 (−8.45 to −5.10); 0.07 | −4.13 (−5.66 to −2.69); 0.47 | −7.50 (−8.45 to −6.01); 0.02 |
|  | L4 | 10 | 0.7 | 1.36 | 235 | −4.97 (−5.71 to −4.09); 0.14 | −7.77 (−8.63 to −6.26); 0.01 | −5.22 (−6.39 to −3.59); 0.21 | −7.75 (−8.59 to −6.70); 0.00 |
|  | L5 | 13 | −1.1 | 1.39 | 252 | −4.23 (−5.55 to −2.61); 0.43 | −8.25 (−10.54 to −5.05); 0.11 | −4.13 (−6.26 to −1.77); 0.48 | −8.44 (−10.54 to −6.21); 0.03 |
|  | L6† | 13 | −1.7 | 1.35 | 333 | −3.47 (−5.40 to −1.68); 0.60 | −7.56 (−10.58 to −3.36); 0.20 | −3.23 (−6.12 to −1.37); 0.59 | −8.17 (−10.59 to −5.62); 0.04 |
| GJ 1214 b, JWST errors | L0 | 7 | 0.0 | 1.33 | 443 | −8.13 (−8.62 to −7.68); 0.00 | −6.14 (−7.10 to −5.53); 0.00 | −7.64 (−8.19 to −7.14); 0.00 | −8.22 (−8.69 to −7.59); 0.00 |
|  | L1 | 8 | 0.1 | 1.32 | 461 | −7.93 (−8.54 to −7.33); 0.00 | −6.00 (−7.04 to −5.24); 0.00 | −7.44 (−8.09 to −6.86); 0.00 | −8.10 (−8.71 to −7.36); 0.00 |
|  | L2 | 7 | −0.1 | 1.33 | 466 | −9.09 (−10.47 to −8.15); 0.00 | −7.30 (−9.50 to −6.08); 0.00 | −8.40 (−9.45 to −7.59); 0.00 | −10.11 (−11.29 to −8.74); 0.00 |
|  | L2t | 7 | 0.7 | 1.29 | 252 | −7.84 (−8.47 to −7.14); 0.00 | −5.36 (−6.61 to −4.43); 0.04 | −6.61 (−7.52 to −5.81); 0.00 | −8.04 (−8.65 to −7.32); 0.00 |
|  | L3 | 9 | 0.8 | 1.34 | 456 | −6.49 (−7.70 to −5.57); 0.00 | −4.30 (−5.83 to −3.38); 0.40 | −5.71 (−6.69 to −4.95); 0.00 | −7.34 (−8.36 to −6.00); 0.00 |
|  | L4 | 10 | −2.1 | 1.32 | 440 | −7.99 (−8.52 to −7.58); 0.00 | −5.95 (−6.79 to −5.42); 0.00 | −7.44 (−7.90 to −7.02); 0.00 | −8.10 (−8.67 to −7.47); 0.00 |
|  | L5† | 13 | −1.9 | 1.33 | 466 | −5.50 (−9.83 to −2.17); 0.26 | −3.66 (−8.94 to −0.76); 0.54 | −3.22 (−5.67 to −0.39); 0.60 | −8.60 (−10.11 to −5.31); 0.10 |
|  | L6† | 13 | −0.0 | 1.28 | 275 | −5.35 (−9.09 to −4.12); 0.14 | −2.53 (−5.56 to −1.27); 0.75 | −3.57 (−4.96 to −1.23); 0.62 | −7.05 (−9.95 to −4.63); 0.07 |
| GJ 1214 b, Tier-1 σ | L0 | 7 | 0.0 | 0.00 | 471 | −7.32 (−8.31 to −6.16); 0.00 | −6.50 (−8.11 to −4.78); 0.04 | −7.55 (−8.48 to −6.41); 0.00 | −7.26 (−8.38 to −5.95); 0.00 |
|  | L1 | 8 | 0.4 | 0.00 | 462 | −7.16 (−8.40 to −5.84); 0.01 | −6.30 (−7.96 to −4.38); 0.11 | −7.32 (−8.28 to −5.82); 0.00 | −6.98 (−8.30 to −5.59); 0.01 |
|  | L2 | 7 | 0.8 | 0.01 | 478 | −8.28 (−10.48 to −4.54); 0.14 | −7.46 (−10.53 to −4.19); 0.15 | −8.15 (−10.60 to −0.71); 0.24 | −8.37 (−10.68 to −4.43); 0.15 |
|  | L2t | 7 | 0.5 | 0.00 | 267 | −6.54 (−8.16 to −4.58); 0.06 | −6.23 (−7.99 to −4.08); 0.15 | −6.88 (−8.29 to −5.13); 0.05 | −6.89 (−8.35 to −5.08); 0.06 |
|  | L3 | 9 | 2.1 | 0.01 | 469 | −6.17 (−7.96 to −4.53); 0.09 | −5.85 (−7.96 to −3.54); 0.22 | −6.39 (−8.03 to −4.65); 0.08 | −6.25 (−8.01 to −4.38); 0.09 |
|  | L4 | 10 | −0.4 | 0.01 | 465 | −6.93 (−8.31 to −5.78); 0.00 | −6.59 (−8.05 to −4.81); 0.06 | −7.36 (−8.38 to −6.26); 0.00 | −6.88 (−8.14 to −5.64); 0.00 |
|  | L5 | 13 | 2.3 | 0.01 | 466 | −7.17 (−10.42 to −2.76); 0.24 | −6.73 (−10.17 to −2.40); 0.26 | −6.95 (−10.35 to −1.05); 0.27 | −7.66 (−10.95 to −4.21); 0.15 |
|  | L6 | 13 | 1.7 | 0.01 | 396 | −6.43 (−10.50 to −2.83); 0.28 | −4.92 (−9.16 to −1.05); 0.45 | −6.64 (−9.98 to −3.02); 0.27 | −5.84 (−9.61 to −1.88); 0.32 |

**Table S30.** The added absorbers on the rungs that include them: posterior median of the logarithm of the abundance with its 16th to 84th percentiles. An interval that spans most of the prior means that the gas is not constrained.

| Planet, errors | Rung | CO | SO₂ | H₂S | Na | K |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| WASP-39 b, JWST errors | L4 | −5.89 (−6.08 to −5.74) | −7.78 (−8.34 to −7.47) | −5.33 (−5.41 to −5.26) | −8.38 (−8.74 to −8.04) | −8.97 (−8.99 to −8.92) |
| WASP-39 b, JWST errors | L5 | −9.66 (−11.16 to −7.45) | −6.87 (−7.04 to −6.70) | −5.36 (−5.51 to −5.20) | −7.56 (−8.53 to −7.04) | −11.53 (−11.87 to −11.01) |
| WASP-39 b, JWST errors | L6 | −9.13 (−11.04 to −6.57) | −6.89 (−7.09 to −6.70) | −5.53 (−5.72 to −5.35) | −7.28 (−7.98 to −6.74) | −11.51 (−11.86 to −10.94) |
| WASP-39 b, Tier-1 σ | L4 | −6.25 (−7.99 to −4.73) | −7.39 (−8.45 to −6.35) | −5.48 (−7.62 to −4.44) | −5.35 (−6.39 to −4.58) | −8.14 (−8.72 to −7.27) |
| WASP-39 b, Tier-1 σ | L5 | −5.97 (−9.45 to −2.55) | −3.51 (−5.74 to −2.07) | −3.18 (−8.91 to −0.91) | −6.70 (−10.36 to −3.45) | −5.51 (−8.21 to −3.75) |
| WASP-39 b, Tier-1 σ | L6 | −6.49 (−9.77 to −3.16) | −7.38 (−10.45 to −4.82) | −7.61 (−10.57 to −4.55) | −4.23 (−7.90 to −2.26) | −9.17 (−11.03 to −6.88) |
| TOI-270 d, JWST errors | L4 | −7.40 (−8.48 to −5.93) | −8.03 (−8.68 to −7.28) | −2.04 (−2.10 to −2.01) |  |  |
| TOI-270 d, JWST errors | L5 | −5.81 (−9.94 to −3.60) | −9.27 (−10.97 to −7.40) | −8.29 (−10.87 to −5.29) |  |  |
| TOI-270 d, JWST errors | L6 | −6.16 (−10.10 to −3.83) | −9.09 (−11.04 to −6.83) | −7.14 (−10.29 to −4.11) |  |  |
| TOI-270 d, Tier-1 σ | L4 | −6.47 (−8.18 to −4.65) | −6.95 (−8.24 to −5.49) | −4.48 (−7.35 to −2.63) |  |  |
| TOI-270 d, Tier-1 σ | L5 | −6.24 (−9.85 to −2.02) | −7.41 (−10.51 to −3.82) | −6.86 (−10.46 to −2.42) |  |  |
| TOI-270 d, Tier-1 σ | L6 | −4.88 (−8.97 to −1.09) | −6.31 (−9.61 to −3.32) | −6.73 (−10.34 to −3.19) |  |  |
| K2-18 b, JWST errors | L4 | −4.67 (−5.40 to −3.91) | −7.63 (−8.56 to −6.78) | −8.06 (−8.68 to −7.26) |  |  |
| K2-18 b, JWST errors | L5 | −5.10 (−5.87 to −4.40) | −9.33 (−11.25 to −7.54) | −9.64 (−11.24 to −7.98) |  |  |
| K2-18 b, JWST errors | L6 | −3.95 (−5.29 to −1.44) | −8.84 (−10.96 to −6.15) | −8.96 (−11.03 to −6.59) |  |  |
| K2-18 b, Tier-1 σ | L4 | −4.37 (−6.57 to −2.84) | −5.41 (−7.60 to −3.23) | −7.55 (−8.48 to −6.19) |  |  |
| K2-18 b, Tier-1 σ | L5 | −4.40 (−8.30 to −1.60) | −4.93 (−9.84 to −1.94) | −8.54 (−10.96 to −5.97) |  |  |
| K2-18 b, Tier-1 σ | L6 | −3.88 (−7.96 to −1.22) | −4.94 (−9.37 to −1.68) | −8.11 (−10.62 to −4.75) |  |  |
| GJ 1214 b, JWST errors | L4 | −7.53 (−8.41 to −6.54) | −7.75 (−8.55 to −6.94) | −7.63 (−8.47 to −6.78) |  |  |
| GJ 1214 b, JWST errors | L5 | −5.87 (−10.38 to −0.70) | −8.79 (−10.57 to −7.03) | −6.23 (−9.65 to −1.50) |  |  |
| GJ 1214 b, JWST errors | L6 | −5.36 (−9.40 to −2.03) | −8.42 (−10.83 to −3.44) | −7.23 (−10.95 to −3.40) |  |  |
| GJ 1214 b, Tier-1 σ | L4 | −5.97 (−7.75 to −4.01) | −6.69 (−8.12 to −5.25) | −5.72 (−7.83 to −3.61) |  |  |
| GJ 1214 b, Tier-1 σ | L5 | −6.75 (−10.27 to −1.49) | −6.98 (−10.43 to −1.50) | −5.26 (−9.52 to −1.60) |  |  |
| GJ 1214 b, Tier-1 σ | L6 | −4.43 (−8.69 to −1.21) | −4.90 (−9.54 to −1.06) | −6.60 (−10.62 to −1.82) |  |  |

**Table S31.** Spectra simulated from the best fit of the combined rung L5 to WASP-39 b at JWST errors (log H₂O = −4.15, T = 819 K) with Tier-1 noise, retrieved with L5 and with the baseline: the number of noise draws in which the posterior probability that H₂O exceeds 10⁻⁴ is above 0.5, above 0.95 and below 0.05; the median and the range over draws of the posterior median; and the number of draws in which the simulated value lies between the 16th and 84th percentiles of the posterior. The text uses the runs of L5 with 400 live points; the runs with 100 live points were made first (see the text above and Table S34).

| Retrieved with | Draws | Above 0.5 | Above 0.95 | Below 0.05 | Median log H₂O | Range of medians | Truth inside 16th to 84th |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| L0 | 20 | 0 | 0 | 19 | −4.97 | −5.34 to −4.39 | 1 |
| L5, 400 live points | 20 | 20 | 16 | 0 | −1.33 | −3.11 to −1.01 | 2 |
| L5, 100 live points | 20 | 20 | 18 | 0 | −1.47 | −3.03 to −0.61 | 0 |

**Table S32.** Spectra simulated from the best fit of the combined rung L6 to WASP-39 b at JWST errors (log H₂O = −3.89, T = 718 K) with Tier-1 noise, retrieved with L6 and with the baseline: the number of noise draws in which the posterior probability that H₂O exceeds 10⁻⁴ is above 0.5, above 0.95 and below 0.05; the median and the range over draws of the posterior median; and the number of draws in which the simulated value lies between the 16th and 84th percentiles of the posterior. This set was added after the ladder's results on the real spectra were seen and is not one of the recorded expectations; its noise draws are those of Table S31.

| Retrieved with | Draws | Above 0.5 | Above 0.95 | Below 0.05 | Median log H₂O | Range of medians | Truth inside 16th to 84th |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| L0 | 20 | 0 | 0 | 19 | −4.97 | −5.32 to −4.44 | 0 |
| L6 | 20 | 20 | 18 | 0 | −1.77 | −3.18 to −1.30 | 1 |

**Table S33.** Independent runs of the combined rungs: every run on the measured spectra, and the 2 simulated spectra that both samplers completed (columns as in Table S29, with the number of likelihood calls and ln Z in place of Δ ln Z; 100 live points unless stated). Over the 15 pairs of nestle and dynesty, dynesty's ln Z minus nestle's has a median of −0.88 (range −3.55 to 0.18); the largest difference in the probability that an abundance exceeds 10⁻⁴ is 0.78, and 2 of the 60 probabilities lie on different sides of 0.5.

| Run | Sampler | Likelihood calls | ln Z | χ² per bin | T (K) | CH₄ | H₂O | CO₂ | NH₃ |
| :-- | :-- | --: | --: | --: | --: | :-- | :-- | :-- | :-- |
| WASP-39 b, JWST errors, L5 | dynesty | 1,810,474 | −533.29 ± 0.82 | 8.96 | 822 | −10.63 (−11.62 to −9.62); 0.00 | −4.09 (−4.20 to −3.97); 0.23 | −5.55 (−5.66 to −5.44); 0.00 | −10.28 (−11.41 to −9.20); 0.00 |
|  | dynesty, second seed | 1,708,555 | −531.48 ± 0.80 | 8.98 | 822 | −10.65 (−11.60 to −9.61); 0.00 | −4.09 (−4.21 to −3.97); 0.24 | −5.55 (−5.66 to −5.43); 0.00 | −10.36 (−11.48 to −9.20); 0.00 |
| WASP-39 b, JWST errors, L6 | nestle | 523,984 | −491.38 ± 0.61 | 8.73 | 702 | −10.58 (−11.56 to −9.73); 0.00 | −3.77 (−3.92 to −3.61); 0.95 | −5.07 (−5.22 to −4.91); 0.00 | −10.49 (−11.48 to −9.35); 0.00 |
|  | dynesty | 1,088,239 | −494.94 ± 0.64 | 8.73 | 703 | −10.67 (−11.60 to −9.81); 0.00 | −3.78 (−3.91 to −3.62); 0.94 | −5.08 (−5.23 to −4.91); 0.00 | −10.54 (−11.47 to −9.48); 0.00 |
|  | dynesty, 400 live points | 4,365,381 | −494.72 ± 0.32 | 8.71 | 703 | −10.68 (−11.59 to −9.69); 0.00 | −3.77 (−3.92 to −3.61); 0.94 | −5.07 (−5.23 to −4.90); 0.00 | −10.51 (−11.54 to −9.37); 0.00 |
| WASP-39 b, Tier-1 σ, L5 | nestle | 401,168 | −26.24 ± 0.38 | 0.15 | 903 | −8.57 (−10.74 to −5.95); 0.01 | −0.99 (−1.48 to −0.61); 1.00 | −2.76 (−3.46 to −2.19); 0.94 | −7.67 (−10.52 to −5.07); 0.03 |
|  | dynesty | 457,439 | −27.38 ± 0.39 | 0.17 | 955 | −7.59 (−9.89 to −5.23); 0.03 | −0.95 (−1.33 to −0.67); 1.00 | −2.57 (−3.35 to −2.08); 0.97 | −7.60 (−10.70 to −4.90); 0.04 |
| WASP-39 b, Tier-1 σ, L6 | nestle | 189,077 | −24.87 ± 0.39 | 0.13 | 577 | −8.77 (−10.89 to −6.75); 0.00 | −1.65 (−2.40 to −1.09); 1.00 | −3.02 (−3.74 to −2.31); 0.90 | −8.68 (−10.61 to −6.24); 0.01 |
|  | dynesty | 422,719 | −25.47 ± 0.39 | 0.14 | 589 | −8.88 (−10.84 to −6.98); 0.00 | −1.86 (−2.86 to −1.32); 0.97 | −3.30 (−4.32 to −2.58); 0.76 | −8.66 (−10.80 to −6.51); 0.00 |
| TOI-270 d, JWST errors, L5 | nestle | 369,889 | −244.75 ± 0.46 | 5.05 | 284 | −2.54 (−3.05 to −2.01); 1.00 | −2.61 (−3.49 to −1.95); 0.90 | −4.14 (−4.84 to −3.52); 0.40 | −8.87 (−10.90 to −6.66); 0.00 |
|  | dynesty | 670,545 | −246.95 ± 0.48 | 5.05 | 286 | −2.58 (−3.26 to −2.00); 1.00 | −2.92 (−4.84 to −1.97); 0.80 | −4.39 (−5.15 to −3.71); 0.32 | −8.77 (−10.86 to −6.78); 0.00 |
| TOI-270 d, JWST errors, L6 | nestle | 100,459 | −236.42 ± 0.46 | 4.86 | 190 | −1.96 (−2.30 to −1.67); 1.00 | −7.57 (−10.48 to −4.29); 0.13 | −3.77 (−4.31 to −3.26); 0.67 | −8.73 (−10.91 to −6.70); 0.00 |
|  | dynesty | 649,208 | −239.23 ± 0.49 | 4.86 | 191 | −1.92 (−2.27 to −1.64); 1.00 | −7.40 (−10.30 to −3.91); 0.17 | −3.76 (−4.37 to −3.27); 0.67 | −9.04 (−11.03 to −6.74); 0.00 |
| TOI-270 d, Tier-1 σ, L5 | nestle | 58,483 | −39.96 ± 0.30 | 0.61 | 323 | −2.24 (−7.54 to −0.96); 0.66 | −6.22 (−9.99 to −2.27); 0.31 | −7.05 (−10.15 to −4.02); 0.16 | −6.33 (−10.05 to −3.06); 0.27 |
|  | dynesty | 279,290 | −40.43 ± 0.31 | 0.63 | 311 | −1.88 (−6.43 to −0.74); 0.73 | −6.29 (−10.06 to −1.92); 0.32 | −8.87 (−11.00 to −5.90); 0.06 | −7.44 (−10.33 to −3.06); 0.22 |
| TOI-270 d, Tier-1 σ, L6 | nestle | 56,553 | −39.39 ± 0.30 | 0.60 | 227 | −2.00 (−7.40 to −1.03); 0.72 | −6.52 (−9.87 to −3.06); 0.24 | −7.74 (−10.56 to −4.33); 0.15 | −6.66 (−9.81 to −3.25); 0.22 |
|  | dynesty | 286,787 | −40.22 ± 0.30 | 0.61 | 227 | −2.44 (−8.32 to −1.07); 0.62 | −6.00 (−9.27 to −2.78); 0.29 | −7.35 (−10.25 to −4.48); 0.12 | −7.92 (−10.74 to −3.82); 0.17 |
| K2-18 b, JWST errors, L5 | nestle | 23,330 | −222.11 ± 0.46 | 3.98 | 277 | −5.32 (−5.52 to −5.09); 0.00 | −10.64 (−11.50 to −9.70); 0.00 | −5.69 (−6.04 to −5.30); 0.00 | −9.93 (−11.38 to −8.64); 0.00 |
|  | dynesty | 644,911 | −224.97 ± 0.49 | 3.97 | 277 | −5.31 (−5.51 to −5.08); 0.00 | −10.65 (−11.58 to −9.70); 0.00 | −5.67 (−6.01 to −5.26); 0.00 | −10.00 (−11.38 to −8.62); 0.00 |
| K2-18 b, JWST errors, L6 | nestle | 121,708 | −217.88 ± 0.46 | 3.91 | 404 | −5.12 (−5.46 to −3.30); 0.21 | −10.22 (−11.36 to −8.97); 0.00 | −5.39 (−5.89 to −2.98); 0.21 | −9.86 (−11.24 to −8.32); 0.00 |
|  | dynesty | 627,700 | −219.66 ± 0.47 | 3.91 | 414 | −2.56 (−3.14 to −2.13); 0.98 | −8.63 (−10.33 to −6.72); 0.00 | −2.01 (−2.61 to −1.51); 0.99 | −9.07 (−10.64 to −7.57); 0.00 |
|  | dynesty, 400 live points | 2,547,493 | −220.01 ± 0.24 | 3.89 | 408 | −4.71 (−5.41 to −2.20); 0.44 | −9.98 (−11.34 to −7.91); 0.01 | −4.79 (−5.82 to −1.48); 0.44 | −9.78 (−11.28 to −8.05); 0.00 |
| K2-18 b, Tier-1 σ, L5 | nestle | 29,452 | −83.94 ± 0.34 | 1.36 | 246 | −4.50 (−5.63 to −2.94); 0.36 | −8.77 (−10.94 to −5.31); 0.09 | −4.55 (−6.00 to −2.22); 0.40 | −8.92 (−10.97 to −6.70); 0.01 |
|  | dynesty | 334,589 | −83.80 ± 0.33 | 1.39 | 252 | −4.23 (−5.55 to −2.61); 0.43 | −8.25 (−10.54 to −5.05); 0.11 | −4.13 (−6.26 to −1.77); 0.48 | −8.44 (−10.54 to −6.21); 0.03 |
| K2-18 b, Tier-1 σ, L6 | nestle | 94,007 | −83.23 ± 0.32 | 1.36 | 325 | −3.71 (−5.54 to −1.87); 0.57 | −7.83 (−10.80 to −4.13); 0.15 | −3.11 (−5.77 to −1.23); 0.63 | −8.51 (−10.63 to −6.22); 0.03 |
|  | dynesty | 328,996 | −84.11 ± 0.34 | 1.39 | 327 | −2.92 (−4.82 to −1.27); 0.69 | −8.27 (−10.74 to −4.78); 0.10 | −1.82 (−4.69 to −0.87); 0.76 | −8.24 (−10.49 to −5.28); 0.06 |
|  | dynesty, 400 live points | 1,521,312 | −84.37 ± 0.17 | 1.35 | 333 | −3.47 (−5.40 to −1.68); 0.60 | −7.56 (−10.58 to −3.36); 0.20 | −3.23 (−6.12 to −1.37); 0.59 | −8.17 (−10.59 to −5.62); 0.04 |
| GJ 1214 b, JWST errors, L5 | dynesty | 417,922 | −42.63 ± 0.37 | 1.28 | 517 | −4.79 (−8.22 to −3.31); 0.35 | −2.66 (−8.37 to −1.06); 0.61 | −3.55 (−5.72 to −2.59); 0.60 | −7.32 (−8.43 to −5.88); 0.04 |
|  | dynesty, second seed | 369,799 | −44.02 ± 0.36 | 1.50 | 516 | −10.08 (−11.49 to −7.80); 0.08 | −7.31 (−11.32 to −1.47); 0.43 | −4.27 (−9.32 to −2.34); 0.43 | −6.77 (−8.44 to −4.04); 0.11 |
|  | dynesty, 400 live points | 1,640,381 | −43.47 ± 0.18 | 1.33 | 466 | −5.50 (−9.83 to −2.17); 0.26 | −3.66 (−8.94 to −0.76); 0.54 | −3.22 (−5.67 to −0.39); 0.60 | −8.60 (−10.11 to −5.31); 0.10 |
| GJ 1214 b, JWST errors, L6 | dynesty | 389,186 | −41.25 ± 0.36 | 1.29 | 313 | −5.70 (−9.69 to −3.89); 0.18 | −3.91 (−7.46 to −1.81); 0.52 | −3.46 (−5.84 to −0.87); 0.65 | −8.34 (−10.23 to −5.34); 0.11 |
|  | dynesty, second seed | 306,712 | −42.82 ± 0.34 | 1.50 | 315 | −9.45 (−11.32 to −7.87); 0.01 | −6.16 (−7.59 to −3.63); 0.19 | −3.92 (−4.83 to −3.07); 0.53 | −5.39 (−8.13 to −4.56); 0.02 |
|  | dynesty, 400 live points | 1,537,694 | −41.64 ± 0.18 | 1.28 | 275 | −5.35 (−9.09 to −4.12); 0.14 | −2.53 (−5.56 to −1.27); 0.75 | −3.57 (−4.96 to −1.23); 0.62 | −7.05 (−9.95 to −4.63); 0.07 |
| GJ 1214 b, Tier-1 σ, L5 | nestle | 13,396 | −6.45 ± 0.23 | 0.01 | 468 | −6.89 (−10.01 to −3.15); 0.22 | −5.22 (−9.62 to −1.58); 0.38 | −5.80 (−9.73 to −1.37); 0.33 | −6.77 (−10.13 to −2.78); 0.25 |
|  | dynesty | 99,443 | −6.26 ± 0.23 | 0.01 | 466 | −7.17 (−10.42 to −2.76); 0.24 | −6.73 (−10.17 to −2.40); 0.26 | −6.95 (−10.35 to −1.05); 0.27 | −7.66 (−10.95 to −4.21); 0.15 |
| GJ 1214 b, Tier-1 σ, L6 | nestle | 8,689 | −6.65 ± 0.24 | 0.01 | 352 | −7.06 (−10.47 to −3.36); 0.20 | −6.02 (−9.67 to −2.20); 0.30 | −6.59 (−10.16 to −2.76); 0.24 | −6.26 (−9.87 to −2.51); 0.27 |
|  | dynesty | 93,581 | −6.89 ± 0.25 | 0.01 | 396 | −6.43 (−10.50 to −2.83); 0.28 | −4.92 (−9.16 to −1.05); 0.45 | −6.64 (−9.98 to −3.02); 0.27 | −5.84 (−9.61 to −1.88); 0.32 |
| WASP-39 b, Tier-1 σ, L5, simulated spectrum 0 | nestle | 267,866 | −63.13 ± 0.37 | 0.89 | 1000 | −7.70 (−10.40 to −5.51); 0.01 | −1.01 (−1.49 to −0.65); 1.00 | −3.65 (−4.39 to −3.03); 0.68 | −7.69 (−10.41 to −4.98); 0.03 |
|  | dynesty | 397,175 | −63.51 ± 0.38 | 0.89 | 976 | −8.09 (−10.76 to −5.72); 0.00 | −1.20 (−1.58 to −0.80); 1.00 | −3.86 (−4.52 to −3.05); 0.58 | −6.37 (−9.12 to −4.57); 0.04 |
| WASP-39 b, Tier-1 σ, L5, simulated spectrum 4 | nestle | 210,495 | −70.10 ± 0.39 | 0.99 | 880 | −9.02 (−11.00 to −6.63); 0.00 | −1.16 (−1.80 to −0.72); 1.00 | −3.45 (−4.19 to −2.90); 0.78 | −8.34 (−10.59 to −5.79); 0.02 |
|  | dynesty | 442,981 | −71.58 ± 0.41 | 1.01 | 893 | −9.12 (−11.03 to −6.76); 0.00 | −1.27 (−1.74 to −0.76); 1.00 | −3.53 (−4.11 to −2.86); 0.76 | −8.96 (−10.98 to −6.41); 0.00 |

**Table S34.** The combined-rung runs of the simulated spectra with 400 and with 100 live points (dynesty, random-slice sampling with 45 slices): the posterior probability that H₂O exceeds 10⁻⁴ (p), the posterior median of log H₂O with its 16th to 84th percentiles, and ln Z. Spectra 0 to 19 were simulated from the best fit of L5 (log H₂O = −4.15) and retrieved with L5; spectra 100 to 119 from the best fit of L6 (log H₂O = −3.89) and retrieved with L6. [[TODO: 19 of the runs with 400 live points had not finished when this was written.]]

| Spectrum | Rung | p, 400 | log H₂O, 400 | ln Z, 400 | p, 100 | log H₂O, 100 | ln Z, 100 |
| --: | :-- | --: | :-- | --: | --: | :-- | --: |
| 0 | L5 | 1.000 | −1.13 (−1.50 to −0.70) | −64.29 ± 0.19 | 1.000 | −1.20 (−1.58 to −0.80) | −63.51 ± 0.38 |
| 1 | L5 | 0.990 | −1.42 (−2.38 to −0.98) | −63.73 ± 0.20 | 0.992 | −2.35 (−3.05 to −1.70) | −63.06 ± 0.38 |
| 2 | L5 | 0.991 | −1.28 (−2.55 to −0.75) | −63.51 ± 0.20 | 0.928 | −2.25 (−3.59 to −1.22) | −64.36 ± 0.43 |
| 3 | L5 | 1.000 | −1.48 (−2.14 to −0.87) | −69.02 ± 0.20 | 1.000 | −2.00 (−2.33 to −1.55) | −67.02 ± 0.40 |
| 4 | L5 | 1.000 | −1.21 (−1.99 to −0.75) | −72.53 ± 0.21 | 1.000 | −1.27 (−1.74 to −0.76) | −71.58 ± 0.41 |
| 5 | L5 | 0.999 | −1.01 (−2.08 to −0.62) | −66.33 ± 0.19 | 0.994 | −1.80 (−2.57 to −1.19) | −64.92 ± 0.37 |
| 6 | L5 | 0.999 | −1.29 (−2.66 to −0.77) | −61.69 ± 0.19 | 1.000 | −1.40 (−2.28 to −0.92) | −60.69 ± 0.38 |
| 7 | L5 | 0.999 | −1.11 (−2.18 to −0.67) | −74.12 ± 0.19 | 1.000 | −1.01 (−1.21 to −0.81) | −74.26 ± 0.38 |
| 8 | L5 | 0.973 | −1.83 (−2.89 to −1.05) | −67.00 ± 0.20 | 0.997 | −1.99 (−2.73 to −1.35) | −66.35 ± 0.39 |
| 9 | L5 | 0.947 | −3.11 (−3.68 to −2.51) | −81.18 ± 0.22 | 0.993 | −3.03 (−3.46 to −2.41) | −79.41 ± 0.44 |
| 10 | L5 | 1.000 | −1.37 (−2.12 to −0.83) | −76.13 ± 0.21 | 1.000 | −1.33 (−1.71 to −0.97) | −76.03 ± 0.41 |
| 11 | L5 | 0.984 | −1.14 (−1.85 to −0.65) | −73.13 ± 0.20 | 1.000 | −0.61 (−0.87 to −0.43) | −73.46 ± 0.39 |
| 12 | L5 | 0.966 | −1.75 (−3.11 to −0.61) | −56.73 ± 0.20 | 1.000 | −1.45 (−2.07 to −0.97) | −56.11 ± 0.38 |
| 13 | L5 | 0.759 | −1.72 (−4.42 to −0.76) | −66.03 ± 0.19 | 0.999 | −1.18 (−1.81 to −0.70) | −66.40 ± 0.37 |
| 14 | L5 | 1.000 | −1.22 (−1.54 to −0.80) | −76.37 ± 0.20 | 0.996 | −1.20 (−3.01 to −0.83) | −77.22 ± 0.39 |
| 15 | L5 | 0.999 | −1.18 (−1.83 to −0.67) | −78.37 ± 0.19 | 0.932 | −1.86 (−3.32 to −1.25) | −79.09 ± 0.41 |
| 16 | L5 | 0.997 | −1.27 (−1.97 to −0.76) | −63.00 ± 0.20 | 1.000 | −1.48 (−1.90 to −1.16) | −63.25 ± 0.40 |
| 17 | L5 | 0.761 | −2.92 (−4.23 to −1.10) | −61.11 ± 0.20 | 1.000 | −1.11 (−1.58 to −0.72) | −62.04 ± 0.38 |
| 18 | L5 | 0.999 | −1.70 (−2.35 to −1.13) | −68.03 ± 0.20 | 1.000 | −1.81 (−2.49 to −0.90) | −67.48 ± 0.39 |
| 19 | L5 | 0.904 | −2.13 (−3.66 to −0.91) | −70.08 ± 0.19 | 1.000 | −1.91 (−2.24 to −1.57) | −70.70 ± 0.39 |
| 100 | L6 |  |  |  | 0.986 | −2.10 (−3.14 to −0.93) | −64.53 ± 0.40 |
| 101 | L6 |  |  |  | 1.000 | −1.69 (−2.34 to −1.23) | −66.02 ± 0.43 |
| 102 | L6 |  |  |  | 0.998 | −1.82 (−2.59 to −1.19) | −63.13 ± 0.41 |
| 103 | L6 |  |  |  | 1.000 | −1.65 (−2.18 to −1.13) | −69.79 ± 0.43 |
| 104 | L6 |  |  |  | 1.000 | −1.56 (−2.39 to −0.99) | −71.67 ± 0.41 |
| 105 | L6 |  |  |  | 0.930 | −2.31 (−3.52 to −1.36) | −66.15 ± 0.39 |
| 106 | L6 | 0.993 | −1.55 (−2.66 to −0.73) | −61.76 ± 0.20 | 1.000 | −1.46 (−2.20 to −0.83) | −61.06 ± 0.38 |
| 107 | L6 |  |  |  | 1.000 | −1.47 (−2.17 to −0.99) | −73.71 ± 0.37 |
| 108 | L6 |  |  |  | 1.000 | −1.48 (−2.23 to −0.91) | −68.25 ± 0.41 |
| 109 | L6 |  |  |  | 0.980 | −2.61 (−3.32 to −1.70) | −81.09 ± 0.44 |
| 110 | L6 |  |  |  | 1.000 | −2.06 (−2.99 to −1.27) | −75.82 ± 0.42 |
| 111 | L6 |  |  |  | 0.974 | −2.32 (−3.22 to −1.64) | −72.64 ± 0.41 |
| 112 | L6 |  |  |  | 1.000 | −1.69 (−2.40 to −1.13) | −53.42 ± 0.41 |
| 113 | L6 |  |  |  | 0.972 | −1.30 (−3.31 to −0.72) | −65.99 ± 0.39 |
| 114 | L6 |  |  |  | 1.000 | −2.02 (−2.42 to −1.63) | −78.40 ± 0.42 |
| 115 | L6 |  |  |  | 0.858 | −3.18 (−3.95 to −2.24) | −76.54 ± 0.42 |
| 116 | L6 |  |  |  | 1.000 | −1.75 (−2.50 to −1.31) | −62.91 ± 0.40 |
| 117 | L6 |  |  |  | 0.997 | −1.79 (−2.85 to −1.13) | −58.30 ± 0.40 |
| 118 | L6 |  |  |  | 1.000 | −1.66 (−2.30 to −1.17) | −67.13 ± 0.40 |
| 119 | L6 |  |  |  | 0.960 | −2.27 (−3.17 to −1.49) | −68.45 ± 0.41 |

## S16. The expectations recorded for the second revision and their outcomes

Nineteen expectations were recorded for the new runs of the second revision, in `REVISION_EXPECTATIONS.md` of the repository. They were committed on 13 December 2026, before the runs, and pushed to the public repository on 14 December, after most of the runs had finished. They are the author's own record and not a registration with an independent registry. Table S33 quotes each as it was recorded, with its outcome. The quotations keep the wording of the record: a gas is a molecule, the broader population is the combined population of the main text, and the vote on the broad population is its broad-population vote. Of the 19, 7 were met, 3 in part and 9 not met.

**Table S35.** The expectations AG1 to AG19 and their outcomes.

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
| AG9 | Retrieval ladder | WASP-39 b at JWST precision: the best-fit χ² per measured bin falls by more than half from L0 to L5, and it stays above 2 at L5. | Met. On WASP-39 b at JWST errors the best-fit χ² per measured bin falls from 19.27 with the baseline to 8.96 at L5, by more than half, and stays above 2. |
| AG10 | Retrieval ladder | WASP-39 b: of the single relaxations, the aerosol rung (L3) moves the H₂O posterior median upward the most, by at least one decade; the free radius (L1) alone moves it by less than half a decade. | Not met. At JWST errors the shifts of the H₂O posterior median from the baseline are +0.50 decade with the free radius (L1), 0.00 with the wide abundance prior (L2), +0.05 with the aerosols (L3) and +0.04 with the added absorbers (L4); the largest single shift, +1.63, comes from the wide temperature prior (L2t), a rung added after the expectation. At the Tier-1 σ the aerosols move the median the most of the four expected rungs (+0.99, just under the decade expected; L1 +0.29, L2 −0.01, L4 +0.74), and L2t again more (+1.51). |
| AG11 | Retrieval ladder | WASP-39 b at L5: p_present for H₂O exceeds 0.5 at JWST precision. At the Tier-1 σ it lies between 0.05 and 0.95, that is, the label is unresolved and no longer confidently misclassified. | Not met. At L5 the probability that H₂O exceeds 10⁻⁴ is 0.23 at JWST errors (two seeds: 0.228 and 0.235), below the 0.5 expected, and 1.00 at the Tier-1 σ, above the 0.95 expected: the label is unresolved at JWST errors and called present with confidence at the Tier-1 σ, where an unresolved label was expected. |
| AG12 | Retrieval ladder | WASP-39 b at L5: CO₂ is found with a bounded posterior at JWST precision, with its median within one decade of 10⁻⁴·⁵. | Not met. At L5 and JWST errors CO₂ has a bounded posterior, as expected, but its median is −5.55 (16th to 84th percentile −5.66 to −5.44), 1.05 decades below −4.5 where at most one decade was expected. |
| AG13 | Retrieval ladder | Spectra simulated from WASP-39 b's best L5 model at Tier-1 noise (20 draws): retrieved with L5, H₂O has p_present > 0.5 in at least 15 draws and > 0.95 in fewer than 10; retrieved with L0, p_present < 0.5 in at least 15. So the Tier-1 failure is mostly the model's, and Tier-1 data alone leave the label unresolved more often than not. | Not met. Of its three parts two hold and the one that carried the expectation fails. Retrieved with L5, the probability that H₂O exceeds 10⁻⁴ is above 0.5 in all 20 draws, as expected, but above 0.95 in 16, where fewer than 10 were expected (18 in the runs with 100 live points). Retrieved with the baseline it is below 0.5 in all 20 (below 0.05 in 19), as expected. With L5 the posterior median of log H₂O lies more than a decade above the simulated −4.15 in all 20 (median of the medians −1.33, range −3.11 to −1.01), and the simulated value lies within the 16th to 84th percentiles in 2. So from Tier-1 draws of its own best fit the relaxed model returns too much water, with confidence in 16 of 20 and unresolved in 4, where an unresolved label was expected more often than not. Between the runs with 100 and with 400 live points the probability differs by more than 0.2 in two spectra (13 and 17: 0.999 and 1.000 with 100 live points, 0.759 and 0.761 with 400) and by at most 0.10 in the others; none lies on different sides of 0.5 and six lie on different sides of 0.95 (spectra 2, 9, 13, 15, 17 and 19). |
| AG14 | Retrieval ladder | The methane planets (TOI-270 d, K2-18 b, GJ 1214 b) at JWST precision: p_present for CH₄ rises from L0 to L5 on TOI-270 d and K2-18 b and exceeds 0.5 at L5 on both; on GJ 1214 b it stays below 0.5 at every rung. | Not met. Of its three parts two hold and the one that carried the expectation fails. On TOI-270 d the probability that CH₄ exceeds 10⁻⁴ is 0.989 with the baseline and 1.00 at L5, so it was already high and rose by 0.01. On K2-18 b it is below 0.001 at the baseline, at every single-change rung and at L5, where more than 0.5 was expected. On GJ 1214 b it stays below 0.5 at every rung, as expected (at most 0.26, at L5 with 400 live points). |
| AG15 | Retrieval ladder | Taken together: the cause is graded model misspecification first (aerosols and mean molecular weight), prior second, information third. This expectation fails if widening the priors alone (L2 without L3 or L4) moves more labels across 0.5 than L3 does. | Not met. Of the 18 scored labels (9 at each precision) the single relaxations move across a probability of 0.5: the free radius 2, the wide abundance prior 3, the aerosols 1, the added absorbers 1; the wide temperature prior, added after the expectation, moves 4. Widening the abundance prior alone moves more labels than the aerosols do, which is the condition under which the expectation was recorded to fail. |
| AG16 | Threshold curves | For POP-I under POP-III's prior on noise-free spectra, the unresolved share of every gas falls by at least 15 points between q = 0.95 and q = 0.80, and is below 25 % for every gas at q = 0.70. | Met. On the 955 noise-free planets under POP-III's prior the unresolved share falls from 32.5, 54.2, 44.2 and 31.9 % at q = 0.95 to 14.6, 22.7, 22.5 and 16.2 % at q = 0.80 (falls of 17.9, 31.5, 21.7 and 15.7 points; NH₃ clears the 15-point bar by 0.7) and to 9.1, 14.5, 15.0 and 9.8 % at q = 0.70. |
| AG17 | Threshold curves | The confidently misclassified share stays below 2 % of labels for every gas, population and prior at every q ≥ 0.80 on noise-free spectra, and below 6 % on the noisy realisations. | Not met. On noise-free spectra the confidently misclassified share stays at or below 1.5 % for every gas, population and prior at q ≥ 0.80, but on the noisy realisations H₂O reaches 8.0 % under POP-III's prior and 7.0 % under POP-I's own at q = 0.80, above the 6 % expected; the other gases are at 2.0-4.5 %. |
| AG18 | Threshold curves | The ordering of the populations holds at every q from 0.6 to 0.99: the Mission Candidate Sample under equilibrium chemistry has a smaller unresolved share than POP-I for every gas. | Met. The Mission Candidate Sample under equilibrium chemistry has the smaller unresolved share at every q from 0.60 to 0.99 for every gas; for CH₄ the gap narrows to 0.2 points near q = 0.62. |
| AG19 | Threshold curves | The share of the re-implemented classifier's clean errors that falls on unresolved labels is below one half for every gas at q = 0.70 (it is about four fifths at q = 0.95). | Met. At q = 0.70, 34.9, 37.9, 39.6 and 35.7 % of the re-implemented classifier's clean errors fall on unresolved labels (learners pooled; 39.0-43.0 % by majority vote), against about four fifths at q = 0.95; q = 0.70 is also the prior's own value for an absent label (0.71), so at that level the prior alone resolves absent labels. The matched ensemble's errors on POP-I were not split, because its per-planet verdicts there are not on disk. |