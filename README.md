# All-Sky Gaia DR4 Census of Massive-Companion Binary Candidates, TESS-Resolved Eclipsing Inner Triples, and Close-Pair Contamination of Gaia Flare Stars (AS-028)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** `AS-028` | **Paper:** https://slopdealer.com/research/papers/as-028/ | **Published:** 2026-12-07

> **Correction notice (9 December 2026).** Prior designations are credited for 2 catalogued objects; 2 cross-references to earlier studies are added. See the [notice at the end of this file](#correction-notice-9-december-2026) and `data/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Standard checks notice (9 December 2026).** 1 object is relabelled after standard astronomical checks; notes are added for 4 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `data/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `data/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Abstract


Earlier Gaia DR4 anomaly searches sampled slices of the sky. Here we scan **100% of the 1.8-billion-star Gaia DR4 archive** across five astrophysical frontiers (compact `AstroSpectroSB1` orbits, high-mass astrometric `Orbital` binaries, short-period high-mass-function `SB1` binaries, extreme photometric super-flarers, and high-significance hierarchical triples) to ask a direct physical question: outside Gaia's official black-hole table (`gaiadr4.bh_two_body_orbit`), what are the cleanest dark compact-companion binaries, hidden hierarchical triples, and extreme super-flaring stars left across the entire sky, and what happens when we inspect every bright survivor directly in **live NASA TESS light curves** and **`eROSITA eRASS1` soft X-ray maps**?

The census yields **12 visually verified, non-VSX all-sky discoveries** (strictly zero overlap with `bh_two_body_orbit`, `AS-020`, or `AS-025` through `AS-027`; `10/12` verified in live TESS photometry; `3/12` detected within `3.9"` in `eROSITA eRASS1` X-rays) alongside an important empirical warning for Gaia DR4 flare surveys:

- **Seven TESS-quiet and high-latitude dark compact-companion candidates (`M_2 = 1.80-2.52 M_sun`, `a_0/a_1 = 0.89-1.08`):** Led by **`DR4 6139174404059763328`** (`G = 12.56`, high above the Galactic plane at `b = +21.2 deg`), a red giant on a `103.8-day` orbit around a **`2.43 M_sun` companion** that a comoving neighbour at `5.2"` and a `4.58-day` spot period suggest is an active inner pair of stars (a hierarchical triple) rather than a mass-gap remnant (`a_0/a_1 = 0.97`) with a coincident **`eROSITA eRASS1` soft X-ray detection** (`1eRASS J130635.8-413733` at `3.9"`) and smooth `4.58-day` spot modulation with zero eclipses in live TESS photometry. Six additional dark binaries (`DR4 201407474825030912` at `M_2 = 2.52 M_sun`, `DR4 6021669222751347456` at `M_2 = 2.28 M_sun`, circular `130 sigma` orbit `DR4 4516454846766727424` at `a_0/a_1 = 1.00`, `DR4 5249726023273495936`, bright `G = 11.11` subgiant `DR4 873487878608488832` flat at `1,320 ppm` in TESS, and solo high-latitude `AMF = 2.16 M_sun` orbit `DR4 5210159994249255936`) show zero real eclipses.
- **Two eclipsing inner triples resolved by TESS (one a known Gaia DR3 binary, one first reported in AS-021) (`0` VSX, `0` Gaia EB):** Live TESS `QLP` photometry exposes a clockwork train of **`24` sharp `5-6%`-deep detached inner eclipses (`P_in = 1.844 d`)** plus simultaneous `0.82-mag` `ZTF` dips inside `eRASS1` K0-dwarf `76.9-day` `SB1` **`DR4 3153458619010255360`** (`M_{2,min} >= 1.45 M_sun`), while live TESS-SPOC reveals a textbook **`16.0-hour` (`0.6668 d`) double-eclipsing and ellipsoidal inner binary** inside `91.2-day` `SB1` **`DR4 6684394393180455424`** (`b = -29.7 deg`).
- **Three verified super-flaring systems and a `71.9%` `vari_flaring_star` contamination systematic:** Live TESS `QLP` captures a dramatic **`+43.2%` (`67.5 sigma`) double-peak fast-rise exponential-decay (FRED) super-flare** on South Galactic Pole (`b = -71.7 deg`) `eRASS1` accelerating triple **`DR4 4971735673767357056`**, while `4,545` `ZTF` epochs confirm repeated `-0.48 mag` g-band bursts on `10`-flare `622.6-day` binary **`DR4 1943903027104881792`**. Auditing all `32` clean all-sky extreme flarers (`num_flares >= 6`, `amp >= 0.25 mag`) shows that **`21 of 32` have a neighbour within `0.9"` and `23 of 32` within `2"`**, consistent with mimicking flares via Gaia scan-angle blending.


## 1. Key Discoveries and Results


Table 1 summarizes all 12 visually verified non-VSX all-sky discoveries across the three astrophysical groups.

| # | Class | Gaia DR4 Source ID | `G` (mag) | Gal `b` (deg) | Orbit, Mass & Photocenter | Live TESS / ZTF / X-Ray Evidence |
| :-: | :--- | :--- | :-: | :-: | :--- | :--- |
| 1 | Dark Binary | `6139174404059763328` | `12.56` | `+21.2` | `P = 103.8 d`, `M_2 = 2.43 M_sun`, `a_0/a_1 = 0.97` | `eRASS1` X-ray (`3.9"`) + TESS `4.58 d` mod, zero eclipses |
| 2 | Dark Binary | `201407474825030912` | `13.18` | `+1.5` | `P = 2014.6 d`, `M_2 = 2.52 M_sun`, `a_0/a_1 = 1.08` | Zero `10"` neighbors; flat in live TESS `QLP` & `ZTF` |
| 3 | Dark Binary | `6021669222751347456` | `13.98` | `+9.8` | `P = 1476.1 d`, `sig = 63.5`, `M_2 = 2.28`, `a_0/a_1 = 0.90` | Isolated giant (`0` SIMBAD, `0` VSX, `abbe_rv = 0.56`) |
| 4 | Dark Binary | `4516454846766727424` | `13.65` | `+4.0` | `P = 793.0 d`, `e = 0.04`, `sig = 130`, `M_2 = 2.05`, `a_0/a_1 = 1.00` | Razor-flat live TESS `QLP` (`ls_power = 0.005`) & `ZTF` |
| 5 | Dark Binary | `5249726023273495936` | `12.86` | `-7.3` | `P = 947.6 d`, `sig = 67.5`, `M_2 = 2.07`, `a_0/a_1 = 0.89` | Flat across `10,858` TESS `QLP` epochs (`3,993 ppm`) |
| 6 | Dark Binary | `873487878608488832` | `11.11` | `+19.5` | `SB1 P = 117.0 d`, `f(M) = 0.516`, `M_{2,min} >= 1.80` | Razor-flat live TESS-SPOC (`1,320 ppm`, `10` sectors) |
| 7 | Dark Binary | `5210159994249255936` | `14.51` | `-21.9` | `Orbital P = 658.6 d`, `AMF = 2.16 M_sun`, `M_1 = 0.99` | Solo `LS-DR10` point source (`0` SIMBAD, `0` VSX) |
| 8 | TESS Triple | `3153458619010255360` | `12.69` | `+6.9` | K0 dwarf `SB1 P = 76.9 d`, `M_{2,min} >= 1.45 M_sun` | `eRASS1` X-ray (`3.7"`) + `24` TESS `5-6%` eclipses (`1.84 d`) + ZTF `0.82 mag` |
| 9 | TESS Triple | `6684394393180455424` | `12.84` | `-29.7` | `SB1 P = 91.2 d`, `f(M) = 0.576`, `M_{2,min} >= 1.67` | Live TESS resolves `16.0-hr` double-eclipsing inner pair |
| 10 | Super-Flare | `4971735673767357056` | `13.48` | `-71.7` | `P = 992.0 d` accelerating M-dwarf triple (`iso10 = 0`) | `eRASS1` X-ray (`2.5"`) + `+43.2%` (`67.5 sigma`) FRED flare |
| 11 | Super-Flare | `1943903027104881792` | `15.42` | `-11.5` | `10` Gaia flares + `622.6 d` `Orbital` binary (`S = 13.04`) | `4,545` ZTF epochs confirm repeated `-0.48 mag` g bursts |
| 12 | Super-Flare | `4522670901376718464` | `12.43` | `+13.2` | `P = 898.3 d` accelerating triple (`6` Gaia flares) | `1.30 d` TESS rotation + `620` ZTF epochs (`0.17 mag`) |

### 1.1 Seven Visually Verified TESS-Quiet and Solo Dark Compact-Companion Binaries

1. **`DR4 6139174404059763328` (`1eRASS J130635.8-413733`, `TIC 30023863`, `UCAC3 97-134324`, `4` generic catalog refs):** High-latitude (`b = +21.2 deg`, `G = 12.56`, `M_G0 = +0.92`, `BP-RP0 = +1.26`, `plx = 0.545 mas` at `58.6 sigma`, `DR3 RUWE = 1.55`, isolated `LS-DR10` point source), `AstroSpectroSB1` orbit `P = 103.83 d`, `e = 0.243`, `K_1 = 38.2 km/s`, `i = 55.4 deg`, `sig = 26.2`, `gof = +0.48`, `f(M)_spec = 0.546 M_sun`, `AMF = 0.903 M_sun`, `M_2 = 2.43 M_sun` (`M_1 = 1.40 M_sun`), photocenter darkness ratio `a_0/a_1 = 0.97`, corroborated by `40` RVS transits (`SNR = 45.6`, `abbe_rv = 0.73`), a coincident `3.90"` `eROSITA eRASS1` soft X-ray source (`4.25e-14 erg s^-1 cm^-2`), and live TESS `QLP` Sector 102 (`7,529` points, `5` sectors) showing zero eclipses alongside smooth `4.582 d` (`power = 0.522`, `rms = 6,621 ppm`) starspot modulation.
2. **`DR4 201407474825030912` (`TIC 262005192`, `0` SIMBAD, `0` neighbors in `10"`):** Isolated `PS1-gri` star (`G = 13.18`, `M_G0 = +1.22`, `BP-RP0 = +1.22`, `plx/err = 42.7`, `DR3 RUWE = 1.39`), `AstroSpectroSB1` `P = 2,014.6 d`, `e = 0.287`, `K_1 = 13.6 km/s`, `i = 130.5 deg`, `sig = 17.0`, `gof = +1.32`, `AMF = 1.325 M_sun`, `f(M)_spec = 0.460 M_sun`, `M_2 = 2.52 M_sun`, `a_0/a_1 = 1.08`, confirmed flat in live TESS `QLP` (`S86`, `6,804` points) and `ZTF DR23` (`zg_amp = 0.069 mag`).
3. **`DR4 6021669222751347456` (`TIC 2928762`, `0` SIMBAD):** Isolated `DSS2-Red` giant (`G = 13.98`, `M_G0 = +0.54`, `b = +9.8 deg`, `plx/err = 27.4`, `DR3 RUWE = 1.54`), `AstroSpectroSB1` `P = 1,476.1 d`, `e = 0.254`, `K_1 = 15.2 km/s`, `i = 55.1 deg`, `sig = 63.5`, `gof = -0.40`, `abbe_rv = 0.56`, `M_2 = 2.28 M_sun`, `a_0/a_1 = 0.90` (visual inspection of TESS `QLP` Sector 103 verified that its only flux drops occur strictly at the two 13.7-day spacecraft-orbit ramp edges, with zero eclipses across the stable baseline).
4. **`DR4 4516454846766727424` (`TIC 353517958`, `0` SIMBAD):** Isolated `PS1-gri` giant (`G = 13.65`, `M_G0 = +0.53`, `BP-RP0 = +1.41`, `plx/err = 69.5`, `DR3 RUWE = 4.20`), nearly circular `AstroSpectroSB1` `P = 793.0 d`, `e = 0.044`, `K_1 = 14.9 km/s`, `i = 133.9 deg`, `sig = 130.2`, `gof = -0.02`, `M_2 = 2.05 M_sun`, exact unity photocenter darkness `a_0/a_1 = 1.00`, confirmed flat in live TESS `QLP` (`S81`, `9,195` points, `rms = 4,461 ppm`, `ls_power = 0.005`) and `ZTF DR23` (`zr_amp = 0.070 mag`).
5. **`DR4 5249726023273495936` (`TIC 269542710`, `UCAC4 132-025710`, `SB*` 1 ref):** Isolated `DSS2-Red` giant (`G = 12.86`, `M_G0 = +1.00`, `b = -7.3 deg`, `plx/err = 75.7`, `DR3 RUWE = 2.20`), `AstroSpectroSB1` `P = 947.6 d`, `e = 0.218`, `K_1 = 18.8 km/s`, `i = 69.2 deg`, `sig = 67.5`, `gof = -0.03`, `f(M)_spec = 0.603 M_sun`, `M_2 = 2.07 M_sun`, `a_0/a_1 = 0.89`, confirmed flat across `10,858` live TESS `QLP` epochs (`S90`, `rms = 3,993 ppm`).
6. **`DR4 873487878608488832` (`TIC 462483341`, `TYC 1922-322-1`, `0` SIMBAD refs):** Bright isolated `LS-DR10` subgiant (`G = 11.11`, `M_G0 = +2.21`, `BP-RP0 = +0.66`, `b = +19.5 deg`, `plx/err = 59.0`, `DR3 RUWE = 1.65`), `SB1` `P = 116.99 d`, `e = 0.332`, `K_1 = 37.0 km/s`, `sig = 51.4`, `rv_SNR = 59.2`, `abbe_rv = 0.69`, `f(M)_spec = 0.516 M_sun`, `M_{2,min} >= 1.80 M_sun` (`M_1 = 1.56 M_sun`), confirmed flat at `1,320 ppm` in live TESS-SPOC (`S72`, `8,838` points, `10` sectors, zero eclipses).
7. **`DR4 5210159994249255936` (`0` SIMBAD, `0` neighbors in `10"`):** High-latitude solo `LS-DR10` giant (`b = -21.9 deg`, `G = 14.51`, `M_G0 = +0.40`, `BP-RP0 = +1.19`, `plx/err = 15.1`, `DR3 RUWE = 1.31`), pure astrometric `Orbital` solution `P = 658.6 d`, `e = 0.347`, `sig = 18.5`, `gof = +0.07`, `AMF = 2.159 M_sun` (`M_1 = 0.99 M_sun`, `S_joint = 2.03`).

Two additional clean dark candidates (`DR4 5319256046220749440` at `M_2 = 1.93 M_sun` and `DR4 6428052362497887872` at `b = -28.9 deg`, `AMF = 1.62 M_sun`) plus bright isolated warm-IR flaring disk star `DR4 180975696921766528` (`TYC 2394-269-1`, `G = 12.10`, `W1 - W3 = +2.63`, `0` SIMBAD refs) are archived in `as028_extended_candidates.csv`.

![Figure 1: All-sky AstroSpectroSB1 photocenter darkness ratio versus inclination-corrected companion mass and dereddened Gaia DR4 color-magnitude diagram highlighting all 12 discoveries](figures/fig1_allsky_dark_companions_and_cmd.png)

### 1.2 Two Visually Confirmed Eclipsing Inner Triples Resolved Live by TESS

8. **`DR4 3153458619010255360` (`TIC 468947399`, `1eRASS J070755.4+071407`, `UCAC4 487-034582`, `SB*` 1 ref):** Isolated `PS1-gri` K0 main-sequence dwarf (`G = 12.69`, `M_G0 = +4.49`, `BP-RP0 = +0.88`, `plx/err = 185.1`, `DR3 RUWE = 1.62`), `SB1` `P_out = 76.88 d`, `e = 0.387`, `K_1 = 43.3 km/s`, `sig = 42.1`, `gof = +0.13`, `39` RVS transits (`SNR = 32.8`, `abbe_rv = 0.44`), `f(M)_spec = 0.507 M_sun` (`M_{2,min} >= 1.45 M_sun`), paired with a coincident `3.67"` `eROSITA eRASS1` X-ray source (`8.94e-14 erg s^-1 cm^-2`). Live TESS `QLP` Sector 87 (`8,787` epochs) exposes `24` sharp `5.0-6.2%`-deep detached inner eclipses (`P_in = 1.844 d`), while `ZTF DR23` (`1,113` epochs) captures a simultaneous multi-band `0.82-mag` g-band / `0.66-mag` r-band dimming event across two consecutive nights (`MJD 58855-58856`, `catflags = 0`).
9. **`DR4 6684394393180455424` (`TIC 369957741`, `0` SIMBAD, `0` neighbors in `10"`):** High-latitude solo `LS-DR10` subgiant (`G = 12.84`, `M_G0 = +3.41`, `b = -29.7 deg`, `plx/err = 117.3`, `DR3 RUWE = 1.52`), `SB1` `P_out = 91.23 d`, `e = 0.171`, `K_1 = 39.9 km/s`, `f(M)_spec = 0.576 M_sun` (`M_{2,min} >= 1.67 M_sun`), where live TESS-SPOC (`S27`, `2,645` epochs, `6` sectors) resolves a textbook `16.0-hour` (`P_in = 0.6668 d`, `power = 0.543`, `+-4.0%`) double-eclipsing and ellipsoidal inner binary.

### 1.3 Three Verified Super-Flaring and Multi-Epoch Active Systems

10. **`DR4 4971735673767357056` (`TIC 70525254`, `1eRASS J021319.8-312934`):** Isolated South Galactic Pole (`b = -71.7 deg`, `iso10 = 0`, `LS-DR10`) M-dwarf (`G = 13.48`, `M_G0 = +8.21`, `BP-RP0 = +2.12`, `plx/err = 563.7`), `992.0 d` `OrbitalAlternativeAcceleration` triple (`DR3 RUWE = 5.48`) matched at `2.45"` in `eROSITA eRASS1` (`9.25e-14 erg s^-1 cm^-2`), where live TESS `QLP` Sector 104 (`8,528` epochs) captures a textbook `+43.2%` (`67.5 sigma`) double-peak FRED super-flare (followed by a `+21%` sympathetic secondary flare `8` hours later) alongside `4.03 d` rotation.
11. **`DR4 1943903027104881792` (`0` SIMBAD, `0` neighbors in `10"`):** Isolated `PS1-gri` star (`G = 15.42`, `M_G0 = +2.38`, `BP-RP0 = +0.42`, `b = -11.5 deg`) combining `10` Gaia DR4 flares (`amp = 0.256 mag`) with a `622.6 d` `Orbital` binary (`S_joint = 13.04`), confirmed across `4,545` `ZTF DR23` epochs showing repeated blue-enhanced bursts (`-0.475 mag` in `g`, `-0.310 mag` in `r`) from 2018 through 2025.
12. **`DR4 4522670901376718464` (`TIC 287631273`, `UCAC4 537-073837`):** Bright isolated `PS1-gri` K-dwarf (`G = 12.43`, `M_G0 = +5.29`, `b = +13.2 deg`, `plx/err = 351.1`), `898.3 d` `OrbitalAlternativeAcceleration` triple (`DR3 RUWE = 4.38`, `6` Gaia DR4 flares, `1.30 d` TESS-SPOC rotation, and `620` `ZTF DR23` epochs at `0.17 mag`; visual inspection excluded a single symmetric TESS S53 ringing spike rather than claiming it as an astrophysical flare).

### 1.4 Sub-Arcsecond Visual-Pair Contamination in Gaia DR4 `vari_flaring_star`

Auditing all `32` clean all-sky extreme flarers (`num_flares >= 6`, `amp >= 0.25 mag`, `plx/err >= 10`, passing all catalog vetoes) with exact `3"` and `10"` `gaiadr4.gaia_source` neighbor cones and `AAVSO VSX` demonstrates that **`23/32` (`71.9%`)** have a resolved bright companion within `0.34"-0.85"` (`iso3 >= 1`) producing scan-angle flux contamination, **`4/32` (`12.5%`)** are isolated catalogued `VSX` variables (`UG`, `HADS`, `DSCT`), and **`2/32` (`6.2%`)** lie in crowded `10"` fields, leaving only **`3/32` (`9.4%`)** genuinely isolated non-VSX super-flarers (`DR4 1943903027104881792`, `180975696921766528`, `4213788329606546560`). Similarly, across `19` clean cool-host short-period `SB1` binaries (`BP-RP0 >= 0.55`, `f(M) >= 0.50 M_sun`), Gaia DR4 `vari_eclipsing_binary` immediately identified `5` eclipsing binaries and NASA HEASARC `AAVSO VSX` identified `8` listed variables (including two `ASASSN-V` `"ROT"` giants whose photometric periods are exact half-multiples `P_orb / 2`, indicative of ellipsoidal tidal modulation).

![Figure 2: Visually verified live MAST TESS light curves for five key systems alongside the all-sky vari_flaring_star sub-arcsecond contamination audit](figures/fig2_live_tess_lightcurves_and_flaring_audit.png)

![Figure 3: Visually inspected 45-arcsecond optical imaging cutouts confirming point-source isolation across all 12 all-sky discoveries](figures/gold12_cutout_contact_sheet.png)


## 2. Observations, Data, and Sample Selection


- **Complete Five-Frontier Gaia DR4 Selection (`N = 12,543` unique hydrated stars):** Single-table ESA Gaia DR4 TAP scans queried the full 1.8-billion-star catalog across five frontiers without sky-sampling caps: (F1) `AstroSpectroSB1` (`P >= 30 d`, `K_1 >= 8 km/s`, `sig >= 12`, `f(M) >= 0.25` or `AMF >= 0.50`, `N = 9,010`), (F2) pure `Orbital` (`P > 210 d`, `sig >= 15`, `tuwe <= 1.5`, `AMF >= 1.50`, `N = 186`), (F3) short-period `SB1` (`P = 0.4-120 d`, `K_1 >= 25`, `sig >= 15`, `f(M) >= 0.40`, `N = 1,057`), (F4) `vari_flaring_star` (`num_flares >= 6`, `N = 340`), and (F5) `nss_multiple_orbits` (`sig >= 20`, top `4,000`). All `12,543` unique stars were then hydrated across `11` Gaia DR4 tables in indexed batches.
- **Strict Novelty Exclusion:** All `126` rows of `gaiadr4.bh_two_body_orbit`, all `36` previously published discoveries across `AS-025`, `AS-026`, and `AS-027`, all `AS-020` `m1_ref = 'WD'` binaries, and all `AAVSO VSX` listings are excluded from our 12 discoveries.


## 3. Methodology and Validation


- **Primary-Mass-Aware Orbital Physics & Ensemble Scoring:** Primary masses `M_1` adopt Gaia `nss_masses.m1` when available or photometric HR-diagram estimates (`1.40 M_sun` for low-luminosity RGB giants `M_G0 = 0.5-2.2`, `1.05-1.35 M_sun` for G/F dwarfs and subgiants), preventing luminous supergiants from mimicking compact-object hosts. Inclination-corrected `M_2` and photocenter darkness ratio `a_0/a_1 = (a_0 / plx) / [K_1 P sqrt(1 - e^2) / (2 pi sin i)]` are computed identically to `AS-027`, and all `12,543` hydrated stars are scored with the 120-network six-modality anomaly ensemble from `AS-027` with all nine catalog vetoes enforced.
- **Multi-Archive & Live Time-Domain Vetting:** The top `84` strictly novel clean survivors were cross-matched via IVOA VOTable queries against IRSA (`CatWISE2020` `73/84`, `AllWISE` `75/84`, `2MASS` `78/84`) and NASA HEASARC (`eRASS1` `9/84`, `AAVSO VSX` `16/84`), Harvard CfA `SIMBAD` (`30/84`), Gaia DR4 `vari_eclipsing_binary`/`rv_assumed_sb2` (`84/84`), Gaia DR3 (`74/84`), and exact `3"`/`10"` DR4 neighbor cones. TIC IDs were resolved via MAST to retrieve live `QLP` and `TESS-SPOC` light curves (`10/12` discoveries with `2,645-11,124` epochs each) alongside `ZTF DR23` photometry and `45"` non-blank optical cutouts (`LS-DR10`, `PS1-gri`, `DSS2-Red`, `pixel_std >= 8.0`). Direct visual inspection of every light curve and cutout prevented two TESS pipeline artifacts (`DR4 6021669222751347456` spacecraft-orbit ramps and `DR4 4522670901376718464` ringing spike) from entering the astrophysical claims.


## 4. Discussion and Observational Follow-Up


Three practical conclusions follow directly from this complete all-sky census:
1. **Immediate Bright Spectroscopic Follow-Up (`G = 11.1-14.5`, 1-2 m telescopes):** Every one of our seven TESS-quiet and solo dark compact-companion binaries is bright enough for rapid optical/NIR spectroscopic follow-up, led by `eRASS1` X-ray lower mass-gap candidate `DR4 6139174404059763328` (`G = 12.56`, `b = +21.2 deg`, `M_2 = 2.43 M_sun`, `a_0/a_1 = 0.97`), isolated `M_2 = 2.52 M_sun` orbit `DR4 201407474825030912` (`G = 13.18`), circular unity-darkness orbit `DR4 4516454846766727424` (`G = 13.65`, `sig = 130`), and bright TESS-flat subgiant `DR4 873487878608488832` (`G = 11.11`, `M_{2,min} >= 1.80 M_sun`). High-resolution spectra testing for composite lines or blue excess are still required on all non-eclipsing candidates to distinguish lone dormant neutron stars or lower mass-gap black holes from face-on main-sequence inner pairs.
2. **Live TESS Photometry Immediately Resolves Hidden Inner Triples:** On both `DR4 3153458619010255360` (`24` detached `1.84 d` eclipses explaining both its `M_{2,min} >= 1.45 M_sun` outer mass function and its `eRASS1` coronal X-rays) and `DR4 6684394393180455424` (`16.0-hr` double-eclipsing inner pair), live TESS light curves directly reveal hidden inner binaries missed by both Gaia `vari_eclipsing_binary` and `AAVSO VSX`.
3. **Mandatory `3"` Neighbor Gate for `gaiadr4.vari_flaring_star`:** Because `71.9%` (`23/32`) of clean all-sky extreme `vari_flaring_star` sources are sub-arcsecond (`0.34"-0.85"`) visual pairs mimicking flares via scan-angle blending (analogous to the `vari_summary` close-pair systematic in `AS-023`), pairing `vari_flaring_star` with a `3"` resolved-neighbor cut and independent TESS or ZTF light-curve inspection removes over `70%` of extreme false positives upfront.


## 5. Data Availability and Reproducibility


All curated tables (`as028_gold_12_discoveries.csv`, `as028_extended_candidates.csv`, `as028_flaring_star_contamination_audit.csv`, `as028_allsky_shortlist_84_vetted.csv`, `as028_allsky_astrospectro_dark_sample.csv`, `as028_summary_metrics.json`), 300-DPI figures, visually verified optical cutouts, SHA-256 checksums (`manifest.json`), and standalone zero-dependency Python 3 verification script (`verify_as028.py`) are openly archived under the MIT License at `https://github.com/slopdealer/space-dealer-dr4-allsky-compact-census`.


Re-verify every table, figure, and SHA-256 checksum locally using Python 3 standard library only:

```bash
python verify_as028.py
```

## 6. Acknowledgments and References


- **Gaia DR4, DR3, and Binary Surveys:** ESA Gaia Collaboration (2026, DR4 release including `nss_two_body_orbit`, `nss_masses`, `nss_multiple_orbits`, `nss_acceleration_astro`, `vari_flaring_star`, `vari_eclipsing_binary`, `vari_rad_vel_statistics`, and `bh_two_body_orbit`; 2023, DR3 release); Halbwachs et al. (2023, *A&A*); El-Badry et al. (2023, *MNRAS*).
- **External Time-Domain, X-Ray & Imaging Archives:** Ricker et al. (2015, *JATIS*, NASA `TESS`); Huang et al. (2020, `MIT QLP` via MAST); Caldwell et al. (2020, `TESS-SPOC` HLSP via MAST); Merloni et al. (2024, *A&A*, `eROSITA eRASS1` via NASA HEASARC); Bellm et al. (2019, *PASP*, `ZTF DR23` via IRSA); Marocco et al. (2021, `CatWISE2020`); Wright et al. (2010, `AllWISE`); Skrutskie et al. (2006, `2MASS`); Dey et al. (2019, `LS-DR10`); Chambers et al. (2016, `Pan-STARRS DR1`); `DSS2`; Watson et al. (2006, `AAVSO VSX`); Wenger et al. (2000, Harvard CfA `SIMBAD`); prior catalog designations credited (`UCAC3 97-134324`, `UCAC4 132-025710`, `TYC 1922-322-1`, `UCAC4 487-034582`, `UCAC4 537-073837`, `TYC 2394-269-1`).
- **Space Dealer Register Cross-References:** Register entry `AS-028` (Space Dealer Astronomy Programme, Slop Dealer Research Institute); related studies `AS-020`, `AS-023`, `AS-025`, `AS-026`, and `AS-027` (all previously published source IDs strictly excluded).

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 2 objects with a specific SIMBAD type or at least five references: **2** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. 2 objects presented in this study were also reported in an earlier study of this programme. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `5249726023273495936` | Dark-Compact DR4 495936 | UCAC4 132-025710 | spectroscopic binary | 1 | Status unchanged. |
| `3153458619010255360` | TESS-Triple DR4 255360 | UCAC4 487-034582 | spectroscopic binary | 1 | Status unchanged. |

Objects also reported in an earlier study of this programme:

- `6684394393180455424`: first reported in AS-021 (https://slopdealer.com/research/papers/as-021/).
- `873487878608488832`: first reported in AS-021 (https://slopdealer.com/research/papers/as-021/).

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 5 objects of this study are affected: **1** is now listed as an independent recovery of an object in a published catalogue; for **4** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `5249726023273495936` | Dark-Compact DR4 495936 | **Known Object (Independent Recovery)** (was Gold Discovery) | Known as a Gaia DR3 spectroscopic binary (Gaia Collaboration, Arenou et al. 2023); the massive companion is reported here. This star is in the Mueller-Horn et al. (2026, A&A 709, A62) catalogue of Gaia DR3 dormant compact-object binary candidates (red giant sample), which infers a companion of 2.11 (+1.39, -0.84) solar masses from the Gaia DR3 velocity scatter. |
| `1943903027104881792` | Super-Flarer DR4 881792 | Unchanged: Gold Discovery | Listed as an ATLAS variable (Heinze et al. 2018); the orbit falls below the published parallax reliability cut (S/N 14.8 against 32.1 needed). The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 14.8 against 32.1 needed), so it is a lower-confidence orbit. |
| `5210159994249255936` | Dark-Compact DR4 255936 | Unchanged: Gold Discovery | The orbit falls below the published parallax-significance cut for Gaia astrometric orbits (S/N 15.1 against 30.4 needed). The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 15.1 against 30.4 needed), so it is a lower-confidence orbit. |
| `6139174404059763328` | DR4 6139174404059763328 | Unchanged: Under Review (Failed Standard Check) | A comoving Gaia star lies 5.2 arcsec away and a 4.6-day spot period is too fast for a single giant, so an active inner pair of normal stars is the likelier companion; the orbit also fails the published parallax reliability cut. This star is in the Mueller-Horn et al. (2026, A&A 709, A62) catalogue of Gaia DR3 dormant compact-object binary candidates (red giant sample), which infers a companion of 2.14 (+1.24, -0.78) solar masses from the Gaia DR3 velocity scatter. |
| `873487878608488832` | Dark-Compact DR4 488832 | Unchanged: Gold Discovery | First reported in AS-021. This position is in the Kostov et al. (2025, ApJS 279, 50) list of TESS targets selected by machine learning for possible eclipses; that list is not a catalogue of confirmed eclipsing binaries (corrected 11 December 2026). |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged.

Machine-readable copy: `data/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `3153458619010255360` | TESS-Triple DR4 255360 | Gold Discovery | Gaia DR3 listed this star as a single-lined spectroscopic binary with a period of 9.59 days, not 76.9 days. The 39 Gaia DR4 epoch radial velocities fit a 76.87 day orbit far better than a 9.59 day orbit (chi-square 125 against 2,164), so the DR3 period appears to be wrong. |

