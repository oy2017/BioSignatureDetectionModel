# Prospective survey: planets and labels that appeared after the 30 October 2026 survey

> Note added 14 December 2026. This survey was made to decide whether a prospective test of the frozen designs was feasible for the second revision. On its result (nine scored labels, all absent, under the October requirements) the test was not run: no design was scored on any spectrum listed here. Two of the five planets come from a data record whose licence restricts use for data mining and for AI development; those spectra were not downloaded.

Compiled 2026-12-14. Window: 2026-10-30 to 2026-12-14. Labels come from the papers only. No classifier was run, no script in v3/ was run, and nothing under v3/results, v3/REVISION_FINDINGS.md or v3/jhss was opened. Files read in the repository: `v3/jwst_fourth_batch_survey.md` and `v3/data/mcs/Ariel_MCS_Known_2026-05-11.csv` (column "Planet Name"). Nothing was written inside the repository.

**Result: 5 new planets qualify under the October requirements, giving 9 scored labels, all absent (0 present, 9 absent, 11 None, out of 20 slots). Three more planets qualify only if a third-party re-analysis that prints mass fractions is accepted; they would add 5 labels, 2 of them present, and one of the 3 absent ones (TOI-776c CO2) is prior-dominated and 0.13 dex from the threshold.**

Main group (labels from the observing teams' own papers):

| | present | absent | None |
|---|---|---|---|
| CH4 | 0 | 4 | 1 |
| H2O | 0 | 1 | 4 |
| CO2 | 0 | 1 | 4 |
| NH3 | 0 | 3 | 2 |

With the three conditional planets added (WASP-127b, TOI-836c, TOI-776c):

| | present | absent | None |
|---|---|---|---|
| CH4 | 1 | 5 | 2 |
| H2O | 1 | 1 | 6 |
| CO2 | 0 | 3 | 5 |
| NH3 | 0 | 3 | 5 |

**How I read "qualifies".** As in October: in the Mission Candidate Sample, a public spectrum, a free-chemistry retrieval with printed abundances, and at least one scored label. "New" means not in the used list given with this task.

**How I applied "variant crosses -4".** As in October, strictly: every printed free-chemistry result counts, including single visits, other reductions, other resolutions and limb-resolved runs. Table (e)1 lists what this removes.

Notation: `P` present, `A` absent, `None` not scored. Values are log10 VMR as printed unless marked. Limits are quoted with their level. `$D` is a local working directory outside the repository; the files downloaded to confirm that the spectra exist were not added to the repository.

---

## (a) Qualifying planets

### (a)1 Main group

| MCS name | Source (first author, year, arXiv, DOI) | Data location | Modes, range | CH4 | H2O | CO2 | NH3 | Tentative | Twin log10 (CH4, H2O, CO2, NH3) |
|---|---|---|---|---|---|---|---|---|---|
| Kepler-12b | Holmberg 2026, 2611.41912 (posted 2026-11-30, accepted ApJL, no DOI yet) | OSF 10.17605/OSF.IO/T654A, created 2026-11-13, public; `native_spectra/kepler-12b_normal_transmission_spectrum_average.npz` (714 kB) is the limb-averaged two-visit mean. Not downloaded | NIRSpec PRISM, 0.6-5.4 um (two visits) | **A** <-8.3 (95%) | None: -4.39 +0.12/-0.11, but Visit 1 and morning limb cross | None: -7.61 +0.20/-0.22, but the morning-limb value reaches -3.98 | **A** <-6.8 (95%) | none | -9.3, -4.39, -7.61, -7.8 |
| HATS-75b | Ashtari 2026, 2604.07268, 10.3847/1538-3881/ae552c (AJ 171, 294) | Zenodo 10.5281/zenodo.24296970, created 2026-11-17; `spectra.zip` (249 kB) -> `spectra/hats75b/hats75b_spectrum_coadd_40nm.txt`. Not downloaded. **Usage statement, see (e)2** | NIRSpec PRISM, 0.600-5.280 um, 118 channels of 40 nm (three visits co-added) | **A** -5.73 +0.40/-0.42 | **A** -8.6 +2.0/-2.0 | **A** -6.13 +0.76/-1.05 | **A** -8.6 +1.8/-2.1 | none | -5.73, -8.6, -6.13, -8.6 |
| TOI-5293Ab | Kanodia 2026, 2603.16464, 10.3847/1538-4357/ae801f (ApJ 1006, 119) | Same Zenodo record; `spectra/toi5293Ab/toi5293Ab_spectrum_visit{1,2}_pixel.txt`. No co-added file. Not downloaded. **Usage statement, see (e)2** | NIRSpec PRISM, 0.600-5.301 um (V1), 0.597-5.296 um (V2), 407 channels each | None: -4.1 +/-0.4 (V2), -3.8 +0.6/-0.4 (V1) | None: -4.3 +0.7/-0.8 (V2) | None: -7.2 +1.1/-1.8 (V2), but V1 -4.6 +1.1/-0.8 crosses | **A** -5.7 +0.6/-1.8 (V2), -7.9 +2.1/-2.6 (V1) | none | -4.1, -4.3, -7.2, -5.7 |
| WASP-15b | Ahrer 2026, 2612.07155 (posted 2026-12-04), 10.1093/mnras/stag2026 (MNRAS 554) | Zenodo 10.5281/zenodo.23244472, created 2026-12-03; `BOWIE-ALIGN_Summary_Zenodo.zip` (77.5 MB) -> `transmission_spectra/WASP-15b_{Tiberius,Eureka}_R{100,400}_nrs{1,2}.txt`. The four R=400 files are in `$D/BOWIE_zenodo23244472/`. Also Zenodo 10.5281/zenodo.14779026 (Kirk 2025, public since 2025-01-31) | NIRSpec G395H, 2.7672-5.1539 um (Tiberius R=400, 239 points), 2.7662-5.1661 um (Eureka R=400, 241 points) | **A** -8.4 +1.8/-1.5 | None: -2.8 +1.0/-1.5 straddles | None: -4.3 +1.0/-1.4 straddles | None (fitted, not printed) | none | -8.4, -2.8, -4.3, -7.0 |
| KELT-7b | Ahrer 2026, as above | Same Zenodo record; `transmission_spectra/KELT-7b_{Tiberius,Eureka}_R{100,400}_nrs{1,2}.txt`. The four R=400 files are in `$D/BOWIE_zenodo23244472/`. Also Zenodo 10.5281/zenodo.17092001 (Ahrer 2025, public since 2025-09-10) | NIRSpec G395H, 2.7520-5.1649 um (Tiberius R=400, 241 points), 2.7662-5.1661 um (Eureka R=400, 241 points) | **A** -8.1 +1.7/-1.6 | None: reductions disagree, all rows straddle | None: Tiberius R=100 reaches -3.4; Schmidt 2026 gives -3.35 | None (fitted, not printed) | none | -8.1, -1.8, -4.6, -7.0 (H2O unreliable, see block) |

All five names are in the MCS list (`Kepler-12b`, `HATS-75b`, `TOI-5293Ab`, `WASP-15b`, `KELT-7b`). The twin column follows what I infer to be the October convention: printed median; limit minus 1 for an upper limit; -7.0 where no number is printed.

### (a)2 Qualify only if a third-party re-analysis printed in mass fractions is accepted

Source for all three: Dubey 2026, arXiv 2611.26548 (posted 2026-11-19, "Accepted in Communications Chemistry", no DOI found). It runs petitRADTRANS free-chemistry retrievals on published spectra of 20 planets and prints log10 **mass fractions** (its Table 2). 16 of the 20 are in the used list. I converted with VMR = mass fraction x mu / m_i, using mu = 2.31 for the stated H2 (76.6%) / He (23.4%) background by mass. The conversions are my arithmetic, as for TOI-1130b in October.

| MCS name | Spectrum source and data location | Modes, range | CH4 | H2O | CO2 | NH3 | Twin log10 (converted) |
|---|---|---|---|---|---|---|---|
| WASP-127b | Fu 2025 (2501.02081) spectrum; Zenodo 10.5281/zenodo.13366851, `Spectra.zip` -> `Spectra/WASP 127b.txt`, public since 2024-08-23. Copy in `$D/Fu2025_zenodo13366851/Spectra.zip` | NIRSpec (G395H range), 2.765-5.100 um, 56 points. Retrieved jointly with HST WFC3 (Skaf 2020) | **A** mass fraction -8.23 +1.96/-2.36, VMR -9.07, upper bound -7.11 | **P** mass fraction -1.80 +0.58/-0.73, VMR -2.69, lower bound -3.42 | None: mass fraction -3.03 +0.64/-0.82, VMR -4.31, interval -5.13 to -3.67 | None (not printed) | -9.07, -2.69, -4.31, -7.0 |
| TOI-836c (MCS name `TOI-836.01`) | Wallack 2024 (10.3847/1538-3881/ad3917) spectrum; Zenodo 10.5281/zenodo.13136895, `Spectrum-TOI836c-G395H-30pix-Eureka.nc`, public since 2024-07-30. Not downloaded | NIRSpec G395H, about 2.8-5.2 um (30-pixel bins; range not read from the file) | **P** mass fraction -1.74 +0.53/-0.84, VMR -2.58, lower bound -3.42 | None: mass fraction -4.34 +3.08/-4.71 | **A** mass fraction -5.82 +2.44/-3.41, VMR -7.10, upper bound -4.66 | None (fitted, not printed) | -2.58, -5.23, -7.10, -7.0 |
| TOI-776c | Teske 2025 (2502.20501) spectrum; Zenodo 10.5281/zenodo.14841601, `Eureka-Spectrum-TOI776c-joint-G395H-30pix.nc` and `Tiberius_combined_spectrum_Feb2024.txt`, public since 2025-02-27. Not downloaded | NIRSpec G395H, about 2.8-5.2 um (two visits, 30-pixel bins; range not read from the file) | None: mass fraction -4.52 +2.74/-4.12, VMR upper bound -2.62 | None: mass fraction -5.81 +3.39/-3.57, VMR upper bound -3.31 | **A, marginal**: mass fraction -6.54 +3.69/-3.33, VMR -7.82, upper bound -4.13 | None (fitted, not printed) | -5.36, -6.70, -7.82, -7.0 |

### Evidence for each planet

**Kepler-12b.** Holmberg et al. 2026, JWST-MEP programme GO 3969. Custom retrieval built on the POSEIDON forward model, free chemistry, constant mixing ratios, MgSiO3 fuzzy-deck aerosol with patchy cloud, isothermal. Read from Table 1 (`tab:abundance_params`), Appendix Tables `tab:normal_atm_params` and `tab:asymmetric_atm_params`, and Sections 4.2 to 4.3 of the arXiv source. All limits are 95%.
- CH4 A: limb-averaged <-8.3 (combined), <-8.0 (Visit 1), <-8.3 (Visit 2); limb-resolved with separate abundances <-7.5 (morning), <-8.2 (evening). Not detected.
- NH3 A: <-6.8 (combined), <-6.6 (V1), <-7.0 (V2); <-5.8 (morning), <-6.7 (evening). Not detected.
- H2O None: combined -4.39 +0.12/-0.11 and limb-resolved common-abundance -4.44 +0.10/-0.09 are below -4, but Visit 1 limb-averaged is -4.04 +0.20/-0.16 (upper bound -3.84) and the morning limb in the independent-abundance run is -3.20 +0.64/-0.69. Other printed values: V2 -4.52 +0.14/-0.13; limb-resolved V1 -4.27 +0.14/-0.13, V2 -4.53 +0.12/-0.11; evening -4.49 +/-0.10; without covariance -4.39 +0.19/-0.17. H2O is detected at ln B = 350.9.
- CO2 None under the strict rule: combined -7.61 +0.20/-0.22, V1 -7.06 +0.27/-0.31, V2 -8.54 +0.52/-1.31, limb-resolved -7.75 +0.19/-0.22, -7.26 +0.25/-0.27, -8.62 +0.54/-1.37, evening <-8.1; the morning limb in the independent-abundance run is -4.89 +0.91/-0.97, upper bound -3.98. The paper says the evidence for independent limb abundances is weak (ln B = 1.3). CO2 is detected at ln B = 8.2.
- Retrieved T_iso 1346 +69/-74 K (limb-averaged); evening 1546 K and morning 900 K at 1 mbar.
- The retrievals were run on native-resolution spectra with a full covariance matrix; the OSF files are `.npz` with a `read_data.py` reader. R=15 text files are also given (`lowres_spectra/`).
- Only one JWST paper on this planet was found. October listed it under "no published JWST transmission spectrum".

**HATS-75b.** Ashtari et al. 2026. POSEIDON free chemistry on the co-added spectrum, two competing models. Read from the retrieval table in the arXiv source; the published Table 1 was checked on the journal page and has the same numbers.
- Model A (partial clouds + stellar contamination, the paper's favoured): values in the table above.
- Model B (partial clouds + haze): H2O -5.31 +0.55/-0.67, CH4 -5.84 +0.37/-0.36, CO2 -7.5 +1.0/-1.2, NH3 -7.7 +1.4/-2.8. No value crosses -4; the largest upper bound is H2O -4.76.
- No per-visit retrieval is printed.
- Detected: CH4 ln B = 8.25 ("strong evidence"), CO2 ln B = 3.13, CO ln B = 1.23; H2O ln B = 1.93 in Model B only. They are `A` because they lie below 10^-4.
- Retrieved T 720 +394/-262 K (A), 541 +109/-80 K (B).
- The paper used 120 channels; the co-added file has 118 rows.
- October already recorded these labels; the planet was rejected then only for lack of a public spectrum.

**TOI-5293Ab.** Kanodia et al. 2026. POSEIDON free chemistry on single visits, ExoTiC-JEDI reduction; Visit 2 (model M2.1, clear, no stellar contamination) is the paper's preferred; Visit 1 uses M3.1. Read from the posterior table in the arXiv source; the published Table 3 was checked on the journal page and has the same numbers. Limits are 95%.
- NH3 A in both visits (upper bounds -5.1 and -5.8); ln B 3.5 (V2), 2.4 (V1).
- CH4 None: both visits straddle. CH4 is the one "Major Discovery" (ln B 39.7 and 29).
- H2O None: V2 straddles; V1 -8.5 +2.6/-2.2 is absent.
- CO2 None: V1 upper bound -3.5.
- The paper does not co-add the visits and says Visit 1 should be read with caution. The Eureka repeat is stated consistent within 1 sigma, no numbers.
- Retrieved T 480 +34/-33 K (V2), 438 +43/-42 K (V1).
- October already recorded these labels; rejected then only for lack of a public spectrum.

**WASP-15b.** Ahrer et al. 2026, the BOWIE-ALIGN uniform analysis of seven hot Jupiters (WASP-17b, WASP-94Ab, WASP-15b, HAT-P-30b, KELT-7b, TrES-4b, NGTS-2b; only WASP-15b and KELT-7b are new relative to the used list). petitRADTRANS free chemistry, grey cloud deck, isothermal, NRS1/NRS2 offset; abundances "shown in volume mixing ratios (though retrieved in mass fractions)". Read from Table `tab:bowie-align-free-retrieval-results` (Appendix B2 of the arXiv source). The paper states that NH3, HCN and C2H2 values are not listed because none showed "contributions to the observed spectrum or peaks in the posteriors".
- CH4 A in all four rows: Eureka R=100 -6.1 +1.7/-2.9 (upper bound -4.4), Eureka R=400 -8.5 +1.8/-1.5, Tiberius R=100 -8.0 +2.5/-1.7, Tiberius R=400 -8.4 +1.8/-1.5. Not detected; broad posteriors. The Eureka R=100 row is the closest to the threshold.
- H2O None: -1.86 +0.82/-2.7, -3.6 +1.5/-1.9, -2.4 +1.3/-2.6, -2.8 +1.0/-1.5 all straddle; Kirk 2025 also has BeAR rows near -5.8.
- CO2 None: -3.4 +1.1/-2.0, -4.8 +1.4/-1.6, -3.7 +1.4/-2.1, -4.3 +1.0/-1.4.
- Kirk 2025 (2410.08116) was re-read: its table prints H2O, CO2, CO, SO2 and OCS only, so no earlier CH4 value conflicts. Dubey 2026 prints CH4 mass fraction -8.23 +2.37/-2.25 (VMR about -9.07, upper bound -6.70), consistent with `A`.
- The paper does not name a preferred reduction; Fig. 1 shows Tiberius R=400. The twin uses that row. Retrieved T 1090 +260/-210 K (T_eq 1642 K).
- AmoRET (Heim 2026, 2612.06445) also analyses this spectrum but shows abundances in figures only.

**KELT-7b.** Same paper and table.
- CH4 A in all four rows: -8.3 +1.6/-1.5, -8.9 +2.1/-1.2, -8.0 +1.9/-1.7, -8.1 +1.7/-1.6. Largest upper bound -6.1. Not detected.
- H2O None: -3.1 +2.0/-1.1, -3.8 +3.0/-3.2, -2.0 +1.3/-1.3, -1.8 +1.0/-1.6; the paper describes a low-abundance mode near 10^-7 for Eureka and a mode at the prior edge for Tiberius, which it rules out as unphysical. The twin H2O value is therefore not a measurement.
- CO2 None: -5.9 +1.4/-1.6, -6.6 +2.3/-2.3, -4.5 +1.1/-1.3 (upper bound -3.4), -4.6 +1.4/-1.4; Schmidt 2026 gives -3.35 +0.31/-0.38.
- Ahrer 2025 (2509.12479) and Schmidt 2026 (2607.06708) were re-read for CH4: neither prints a number.
- Retrieved T 1210 +620/-380 K (Tiberius R=400; T_eq 2028 K).

**WASP-127b** (conditional). Dubey 2026 Table 2 (continued). Species fitted for this planet include H2O, CH4, CO, CO2, HCN, H2S, SO2, C2H2, CS2, OCS. H2O `P` holds for any mu >= 2.28. CO2 straddles for any plausible mu. The only earlier JWST paper found (Fu 2025) has forward fits only, so there is no conflicting variant. No observing-team retrieval exists.

**TOI-836c** (conditional). Dubey 2026 Table 2. CH4 `P` holds for any mu >= 2.28. CO2 `A` holds for mu below about 10. Wallack 2024 reported no free retrieval; Dubey's literature row for this planet is empty. The paper's own C/O for this planet is 27.5 +3080/-27.2, and its text says colder, cloudy planets "retain broad posteriors that reflect limited information content of their spectra". October listed TOI-836 c as not in the MCS; the list has it as `TOI-836.01` (2.587 R_E, 9.6 M_E, the parameters of planet c).

**TOI-776c** (conditional, marginal). Dubey 2026 Table 2. All ten fitted gases have 1 sigma widths of 6 to 7 dex against a prior of -12 to -0.3, so the posteriors are close to the prior. H2O and CH4 cross after conversion. CO2 does not: the converted upper bound is -4.13 at mu = 2.31 and reaches -4 at mu = 3.1. By the letter of the rule that is `A`; it carries no information about the planet. Teske 2025 and Rogers 2026 printed no free-chemistry abundance, so there is no conflicting variant. October rejected this planet for having no free retrieval.

---

## (b) Counts of scored labels

Main group, 5 planets, 20 slots:

| | present | absent | None | which |
|---|---|---|---|---|
| CH4 | 0 | 4 | 1 | A: Kepler-12b, HATS-75b, WASP-15b, KELT-7b. None: TOI-5293Ab |
| H2O | 0 | 1 | 4 | A: HATS-75b |
| CO2 | 0 | 1 | 4 | A: HATS-75b |
| NH3 | 0 | 3 | 2 | A: Kepler-12b, HATS-75b, TOI-5293Ab |
| total | 0 | 9 | 11 | |

With (a)2 added, 8 planets, 32 slots: 2 present (WASP-127b H2O, TOI-836c CH4), 12 absent (the main nine, WASP-127b CH4, TOI-836c CO2, TOI-776c CO2), 18 None.

With the looser reading of (e)1 on Kepler-12b: CO2 gains one `A` (10 absent in the main group); H2O would also become `A` if single visits and limb-specific runs were set aside.

No present label exists in the main group for any molecule, so it can test false positives only.

---

## (c) Examined and rejected

**1. Fix at least one label, but no public spectrum found.**

| Planet | Labels it would give | Source | Status on 2026-12-14 |
|---|---|---|---|
| WASP-178b | H2O A, CO2 A (October values) | Lothringer 2025, 10.3847/1538-3881/adc117 | Journal page read in two parts: machine-readable Tables 1 to 4 only (parameters, priors, abundances); no data behind Figure 3 or 4; "All HST and JWST data used in this paper can be found in MAST (doi:10.17909/npy2-w182)" refers to the observations. Zenodo: only a CRIRES+ record. No HLSP on the STScI list. Still rejected |
| WASP-69b | none: H2O is P on the evening limb but the morning limit <-3.20 is above -4 | Wang 2026, 2608.19756 | Still v1, "submitted to ApJL"; no journal record in Crossref; no deposit. Unchanged, and no label even with a spectrum |

HATS-75b and TOI-5293Ab left this group (now in (a)1). HD106315c is in the used list and was skipped.

**2. Spectrum public, retrieval paper not yet public.**

| Planet | Status | Source |
|---|---|---|
| TOI-3714b | In the MCS. Spectra (three visits and co-add, pixel level, 0.598-5.302 um, Eureka) are in Zenodo 24296970. The README cites "Delamer et al., submitted", "DOI and URL: not yet available". Not on arXiv (query `all:"TOI-3714"`, 4 records, none on JWST) | Zenodo 10.5281/zenodo.24296970 |
| TOI-3984Ab | In the MCS. Spectra (three visits and co-add, pixel level, 0.597-5.301 um, ExoTiC-JEDI) in the same record. README cites "Wallack et al., submitted", title "NIRSpec/PRISM Observations Show Muted Methane in the M-dwarf Hosted Sub-Saturn TOI-3984 A b". Not on arXiv | same |

**3. Requirements met or nearly met, but all four labels None.**

| Planet | Why no label | Source |
|---|---|---|
| GJ3090b | New paper in the window, but abundances appear only in a figure (Bayes factor against retrieved CH4, CO2, H2O); Table A.3 prints evidences only. Retrieval outputs are on Zenodo 10.5281/zenodo.22282544, which is not a printed number | Jaziri 2026, 2611.32950, 10.1051/0004-6361/202662883. The other seven planets of this paper are in the used list |
| TRAPPIST-1h | POSEIDON multi-gas retrieval with centred-log-ratio priors: CH4 <-1.02 (95%, Titan-like model), otherwise surface-pressure limits for single-gas atmospheres (CH4 <0.6 mbar, NH3 <0.6 mbar, H2O <2 mbar). No public spectrum found. The last 36,000 characters of the journal page were not read | Peacock 2026, 10.3847/1538-3881/aeb943 (AJ 172, 347, published 2026-11-26); no arXiv version found |
| WASP-15b H2O, CO2; KELT-7b H2O, CO2 | Still None with the new paper; see (a) | Ahrer 2026 |
| TOI-3235b, LTT9779b, GJ1132b, LHS1140b, GJ341b, GJ486b, L98-59b, TOI-260b, LHS475b, LHS1140c, TOI-270b, TRAPPIST-1b to f, WASP-43b | No new paper with a free retrieval in the window. LHS1140b: Gressier 2026 (10.3847/2041-8213/aebf65) is on helium only | October file |
| TOI-125b, TOI-125c | Journal version published in the window (Chai 2026, 10.3847/1538-3881/aeb88b, AJ 172, 344). Abstract unchanged in substance (metallicity or cloud statements). Article page not re-read | October file |

**4. No free-chemistry retrieval, or not JWST transmission.**

- TOI-1685b: Adamski 2026, 2611.35331 (accepted ApJ). NIRISS SOSS + NIRSpec G395H. Chemical-equilibrium retrievals with SCARLET and POSEIDON; a POSEIDON multi-gas set-up is described in an appendix but no abundance is printed. No data statement beyond MAST.
- TOI-6478b: Triantafillides 2026, 2611.25230. HST WFC3 only.
- TOI-270c: Deb 2026, 10.1093/mnras/stag2095. HST WFC3 retrieval only (abstract read through Crossref).
- WASP-77Ab: Wang 2026, 2611.08489 (BeAR). Dayside emission.
- WASP-12b, WASP-121b: Arnav 2026, 2606.18100 / 10.1093/mnras/stag2126. WASP-12b is HST; WASP-121b is in the used list.
- LTT1445Ab, c: Ih 2026, 2611.17300. Secondary eclipse photometry.
- HAT-P-70b, WASP-33b, TOI-1518b, WASP-12b (2611.18835, 2611.30136, 2611.27589, 2612.02757, 2611.27082): ground-based high resolution.
- Mullens 2026, 2605.00700 / 10.3847/psj/aebbba: rocky-planet emission modelling.

**5. Not in the MCS.** TOI-4129b (Lakhanpal 2026, 2611.03810): discovery paper with HARPS-N and TESS, no JWST spectrum, and the name is not in the list.

**6. Papers in the window on planets in the used list (not new).**

- Ahrer 2026 (2612.07155): WASP-17b, WASP-94Ab, HAT-P-30b, TrES-4b, NGTS-2b. New free-chemistry rows for these are printed. I compared them with the October labels of TrES-4b (CH4 A, H2O P, CO2 A), NGTS-2b (CH4 A) and HAT-P-30b (CH4 A): none is overturned. WASP-17b and WASP-94Ab were not checked, because their labels are not in the files I may read.
- Kirk 2026 (2612.07154, 10.1093/mnras/stag1933): spectral colours of the same seven planets, no retrieval; names the same Zenodo record and the per-planet records.
- Heim 2026 (2612.06445, AmoRET): six BOWIE-ALIGN spectra, BeAR forward model, abundances in figures only; "data available upon reasonable request".
- Dubey 2026 (2611.26548): 16 used planets with new mass-fraction rows (HAT-P-18b, WASP-17b, GJ3470b, GJ1214b, K2-18b, TOI-270d, HD189733b, HD209458b, HIP67522b, WASP-80b, WASP-107b, TrES-4b, TOI-421b, WASP-94Ab, WASP-39b, WASP-121b). Checked against October labels only for TrES-4b and WASP-121b CO2: not overturned. If this paper is accepted as a source of variants, the earlier batches need the same check.
- Jaziri 2026 (2611.32950): LP791-18c, TOI-1231b, TOI-732c, TOI-270d, GJ1214b, GJ9827d, TOI-421b; no printed abundances.
- Piaulet-Ghorayeb 2026 (2611.35110) and Kisvárdai 2026 (2611.41475): GJ9827d. Khan 2026 (2611.23818): WASP-39b. Monaghan 2026 (2612.15650): WASP-107b. Mukherjee 2026 (10.3847/2041-8213/aeb6af): WASP-94Ab. A&A 10.1051/0004-6361/202660901: GJ1214b. None was read beyond title or abstract.

**7. Method or prediction papers with no new planet spectrum.** PLATON 7 (2611.26680), Waehner 2026 (2611.38159), Nèmec 2026 (2611.18107), Ko 2026 (2611.34720, simulated WASP-69b-like system), Coria 2026 (2611.08676, host-star abundances), Xuan 2026 (2611.10129, directly imaged planet), Shin 2026 (2611.14703, brown dwarf). Abstracts only.

---

## (d) Search

All requests used the User-Agent `research-script/1.0` (or the fetch tool's own), carried no personal or project details, and submitted no form.

**arXiv API** (`export.arxiv.org/api/query`, window `submittedDate:[202610300000 TO 202612150000]`):

| Query | Entries |
|---|---|
| `(abs:JWST AND abs:transmission)` | 17 |
| `(abs:JWST AND (abs:transit OR abs:transiting OR abs:terminator))` | 35 |
| `(cat:astro-ph.EP AND (abs:NIRSpec OR abs:NIRISS OR abs:NIRCam OR abs:MIRI OR abs:SOSS OR abs:G395H OR abs:PRISM OR abs:"James Webb"))` | 47 |
| `(cat:astro-ph.EP AND (abs:JWST OR abs:NIRSpec OR abs:NIRISS OR abs:"James Webb") AND (abs:retrieval OR abs:retrievals OR abs:"free chemistry" OR abs:abundance OR abs:abundances))` | 24 |
| `(cat:astro-ph.EP AND abs:JWST AND abs:atmosphere)` | 37 |
| union of the five | 86 unique |
| `cat:astro-ph.EP` alone, whole window (two pages) | 539 |
| `cat:astro-ph.EP`, 2026-10-23 to 2026-10-30 (to catch late announcements) | 61 |

The 539 records were screened three ways: a keyword filter on title and abstract (JWST, James Webb, NIRSpec, NIRISS, NIRCam, MIRI, SOSS, G395, transmission or transit spectrum, retrieval: 96 records); a title filter for atmospheres and named planets among the rest (86 records, read by eye); and matching of every abstract against the 977 MCS names at system level (43 records). The 61 earlier records gave 4 keyword hits, none relevant.

Per-target arXiv queries, all dates: `ti:"TRAPPIST-1 h"` 1; `abs:"TRAPPIST-1 h" AND (abs:JWST OR abs:NIRSpec)` 1; `ti:"TRAPPIST-1" AND ti:PRISM` 1; `au:Peacock AND abs:"TRAPPIST-1"` 3; `all:"TOI-270" AND all:"TOI-776"` 2; `ti:"Structural composition" AND ti:"TOI-270"` 0; `ti:"TOI-270" AND ti:"TOI-776"` 0; `ti:"tidal gravity" AND ti:retrieved` 1; `ti:"Rocky Planet Picture Show"` 1; `abs:"WASP-127" AND abs:JWST` 1; `abs:"Kepler-12" AND abs:JWST` 1; `abs:"WASP-15" AND abs:JWST` 0; `abs:"KELT-7" AND abs:JWST` 1; `all:"TOI-3714"` 4; `all:"TOI-3984"` 1; `ti:GEMS AND ti:JWST` 7; `abs:"HATS-75"` 1; `abs:"TOI-5293"` 3; `all:"WASP-178" AND all:JWST` 0; `abs:"WASP-69" AND abs:JWST` 7; `abs:"WASP-69b" AND abs:JWST` 3.

**Crossref API** (journal versions in the window):

- Seven `query.bibliographic` searches with `from-pub-date:2026-10-30, until-pub-date:2026-12-31, type:journal-article`, 200 rows each (totals 5311, 983, 2033, 3230, 5693, 7246, 3279): "JWST transmission spectrum"; "JWST NIRSpec transit atmosphere exoplanet"; "JWST NIRISS SOSS transmission"; "JWST atmospheric retrieval exoplanet transit"; "James Webb transmission spectroscopy exoplanet atmosphere"; "JWST sub-Neptune atmosphere transmission"; "JWST hot Jupiter transmission NIRSpec G395H". 105 titles kept after a journal and keyword filter.
- Complete listings by journal for the same dates: AJ 82, ApJL 112, ApJ 602, ApJS 67, MNRAS 340, A&A 1000, PSJ 34, Nature Astronomy 35, Nature 623, Science 258, Science Advances 573, Nature Communications 1312, RASTI 9, Communications Chemistry 38, MNRAS Letters 0. Title filter: 109 records. The A&A count of exactly 1000 looked like a cap, so five journals were listed again by DOI creation date from 2026-10-20: A&A 817, MNRAS 414, AJ 94, ApJL 145, ApJ 736; 7 further titles, none relevant.
- This found one relevant paper with no arXiv version (Peacock 2026, TRAPPIST-1h) and the journal versions of Chai 2026 and Jaziri 2026.
- Seven title searches for pending papers (WASP-69b, WASP-178b, TOI-3714b, TOI-3984Ab, the GEMS survey paper, HD106315c, Kepler-12b): no new journal record.
- Six DOI look-ups for dates and abstracts. For Ahrer 2026 the DOI was registered 2026-10-23; issue date 2026-12-02, published online 2026-12-07.

**Zenodo API.** Record look-ups: 23244472, 14779026, 17092001, 13366851, 24296970, 13136895, 14841601. Queries (total hits): `"HATS-75"` 1; `"TOI-5293"` 1; `"WASP-178"` 1; `"WASP-69" AND JWST` 1; `"Kepler-12" AND JWST` 0; `"WASP-127" AND JWST` 0; `"GJ 3090"` 2; `"TOI-3235"` 2; `"TRAPPIST-1 h"` 2; `"LTT 9779" AND JWST` 2; `"TOI-836"` 1; `"TOI-836c"` 1; `COMPASS AND JWST AND "TOI-836"` 0; `"TOI-776"` 2.

**OSF API.** Node `t654a` and its two folders (7 and 4 files).

**NASA Exoplanet Archive TAP.** Table `spectra`, `facility like '%James%'`: 413 rows, 276 transmission, 65 planets (October: 409, 274, 65). Every planet there that is not in the used list is already in the October file, so the archive holds no new planet.

**Journal and archive pages** (through the fetch tool): IOP pages for 10.3847/1538-3881/aeb943 (first 200,000 of 236,606 characters), 10.3847/1538-3881/ae552c (first 100,000 of 124,794), 10.3847/1538-4357/ae801f (first 100,000 of 155,769), 10.3847/1538-3881/adc117 (all); the STScI HLSP list page; one general web search for a WASP-178b data release.

**Papers read in source form** (arXiv e-print): new, 2612.07155, 2612.07154, 2612.06445, 2611.41912, 2611.35331, 2611.32950, 2611.26548; older, to verify labels and variants, 2604.07268, 2603.16464, 2410.08116, 2509.12479, 2607.06708. All are under `$D/papers/`. Query responses are under `$D/queries/`.

**Not done.** TrExoLiSTS was not re-read. OUP (MNRAS) article pages were not opened; MNRAS abstracts came from Crossref. The Chai 2026 and Jaziri 2026 journal pages were not opened. Papers not on arXiv and outside the 15 journals listed would be missed. No author was contacted.

---

## (e) Doubts

1. **The strict variant rule removes two Kepler-12b labels.**

| Planet, gas | Strict label | Looser reading | What removes it |
|---|---|---|---|
| Kepler-12b CO2 | None | A | The morning-limb value of the independent-abundance run, upper bound -3.98; the paper finds only weak evidence for that run (ln B = 1.3). Every other printed value is below -7 |
| Kepler-12b H2O | None | A | Visit 1 limb-averaged (-4.04 +0.20/-0.16) and the morning limb (-3.20 +0.64/-0.69). The combined value is -4.39 +0.12/-0.11 |

2. **The GEMS deposit carries a usage statement.** `LICENSE.txt` and the README of Zenodo 24296970 state CC BY-NC 4.0 and then: "Additional statement by the depositors (not part of the license text): use of these data for mining, or for training or developing commercial AI systems, is not permitted." The Zenodo metadata field says cc-by-4.0, which disagrees with the files. Whether running a classifier on two of these spectra counts as "mining" is for you and, if needed, the depositors to settle. I did not download `spectra.zip`. HATS-75b and TOI-5293Ab account for 5 of the 9 scored labels. Both licence files are in `$D/GEMS_zenodo24296970/`.

3. **No present labels in the main group.** All nine labels are absent. The only present labels available today are the two from Dubey 2026 in (a)2.

4. **`A` again often means "detected, but below 10^-4".** HATS-75b CH4 (ln B 8.25) and CO2 are detected. Kepler-12b H2O (ln B 350.9, about -4.4) would be the same case under the looser reading. The four other CH4 labels and the Kepler-12b NH3 label are non-detections; those of WASP-15b and KELT-7b have posteriors two to three dex wide.

5. **(a)2 rests on one third-party paper.** Dubey 2026 is not by the observers, prints mass fractions, gives no mean molecular weight, and argues in its own abstract that free-chemistry inferences "should be interpreted with caution". TOI-836c CH4 `P` comes from a spectrum whose observers reported no molecular detection. TOI-776c CO2 `A` is a prior-dominated posterior that clears the threshold by 0.13 dex and only for mu below 3.1. WASP-127b was retrieved with HST data that are not in the Fu 2025 file.

6. **How new the WASP-15b and KELT-7b labels are.** The arXiv posting (2026-12-04) and the Zenodo record (created 2026-12-03) are after the October survey, but Crossref registered the MNRAS DOI on 2026-10-23, so an accepted manuscript may have been online a week before it. The spectra themselves have been public since January and September 2025, and October listed both planets in (c)2 with their data records. I could not check, blind, whether the classifier was ever run on them.

7. **Possible earlier exposure of WASP-127b and TOI-776c.** October's doubt 12 records a directory `WASP127b/Fu2025_zenodo13366851/Spectra/` on disk before that survey; the WASP-127b file is in the same archive. The same doubt lists a TOI-776c directory that predates that survey.

8. **TOI-836c and the MCS name.** October rejected TOI-836 c as not in the MCS. The list holds it as `TOI-836.01`. The list has 12 names of this form (TOI-1233.01, TOI-1203.01, TOI-1410.01, TOI-150.01, TOI-1774.01, TOI-216.01, TOI-406.01, TOI-469.01, TOI-5388.01, TOI-654.01, TOI-836.01, TOI-880.02); other October "not in the MCS" verdicts were not re-checked against them.

9. **Published versus preprint numbers.** HATS-75b and TOI-5293Ab were checked against the journal tables. Kepler-12b (accepted, ApJL) and Ahrer 2026 (arXiv comment "published in MNRAS") were read from arXiv only. Dubey 2026 is an accepted manuscript.

10. **HATS-75b H2O.** A summary of the journal page reported a sentence giving a 2 sigma upper limit of -5.41 for H2O in the stellar-contamination model, next to the table value -8.6 +/-2.0. I did not find that sentence in the arXiv source. Both are below -4, so the label does not depend on it.

11. **Files and the labels' retrieval.** Kepler-12b: the labels come from native-resolution spectra with covariance; a twin comparison on the R=15 files would not match what was retrieved. TOI-5293Ab: two visits, no co-add, and the visits differ. WASP-15b and KELT-7b: four spectra each with no stated preference. The Tiberius R=400 WASP-15b file has one point fewer per detector than the Eureka one.

12. **Twin values** follow my reading of the October convention and were not asked for explicitly. For KELT-7b the H2O entry is a median of a bimodal posterior.
