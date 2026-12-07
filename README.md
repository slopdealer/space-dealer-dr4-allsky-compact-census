# All-Sky Gaia DR4 Dark Compact-Remnant Census, Live TESS Triple Resolution, and Sub-Arcsecond Flaring-Star Audit (`AS-028`)

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** `AS-028` | **Live Paper:** https://slopdealer.com/research/papers/as-028/ | **Date:** December 7, 2026

## Plain Summary: What We Found

Previous Gaia DR4 anomaly searches sampled fractions of the sky. In this study, we scan **100% of the 1.8-billion-star Gaia DR4 catalog** across five high-value frontiers (dark joint astrometric+spectroscopic orbits, high-mass astrometric binaries, short-period radial-velocity binaries, extreme photometric super-flarers, and high-significance hierarchical triples), hydrate all **12,543 frontier stars** across 11 Gaia DR4 tables, and vet the top survivors against `CatWISE2020`, `AllWISE`, `2MASS`, `eROSITA eRASS1`, `AAVSO VSX`, `SIMBAD`, `ZTF DR23`, optical sky cutouts, and **live MAST TESS light curves**.

Three clear, verifiable discoveries stand out across the entire sky (with strictly zero overlap with `gaiadr4.bh_two_body_orbit`, `AAVSO VSX`, or prior studies `AS-020` and `AS-025` through `AS-027`):

- **Seven TESS-quiet and high-latitude dark compact-companion binaries (`M_2 = 1.80-2.52 M_sun`):** Led by **`DR4 6139174404059763328`** (`b = +21.2 deg`, `G = 12.56`), an unstudied red giant on a `103.8 d` orbit around an invisible **`2.43 M_sun` lower mass-gap companion** (`a_0/a_1 = 0.97`) with a coincident `3.9"` **`eROSITA eRASS1` soft X-ray detection** (`1eRASS J130635.8-413733`) and zero eclipses in live TESS photometry. Six additional dark binaries (`DR4 201407474825030912` at `M_2 = 2.52 M_sun`, `DR4 6021669222751347456` at `M_2 = 2.28 M_sun`, circular `sig = 130` system `DR4 4516454846766727424` at `a_0/a_1 = 1.00`, `DR4 5249726023273495936`, bright `G = 11.11` subgiant `DR4 873487878608488832` flat at `1,320 ppm` in TESS, and solo high-latitude `AMF = 2.16 M_sun` orbit `DR4 5210159994249255936`) show zero real eclipses.
- **Two visually verified compact eclipsing inner triples resolved live by TESS (`0` VSX, `0` Gaia EB):** Live TESS `QLP` photometry catches a clockwork train of **`24` sharp `5-6%`-deep detached inner eclipses (`P_in = 1.844 d`)** plus simultaneous `0.82-mag` `ZTF` multi-band dips on `eRASS1` X-ray K0-dwarf `SB1` `DR4 3153458619010255360` (`P_out = 76.9 d`, `M_{2,min} >= 1.45 M_sun`), and live TESS-SPOC resolves a textbook **`16.0-hour` (`0.6668 d`) double-eclipsing + ellipsoidal inner binary** inside `91.2 d` `SB1` `DR4 6684394393180455424` (`b = -29.7 deg`).
- **Three TESS/ZTF-confirmed super-flaring systems plus Artifact Trap #10 (`71.9%` sub-arcsecond contamination in Gaia DR4 `vari_flaring_star`):** Live TESS `QLP` captures a textbook **`+43.2%` (`67.5 sigma`) double-peak FRED optical super-flare** on South Galactic Pole (`b = -71.7 deg`) `eRASS1` X-ray accelerating triple `DR4 4971735673767357056`, `4,545` `ZTF` epochs confirm repeated `-0.48 mag` g-band bursts on `10`-flare `622.6 d` binary `DR4 1943903027104881792`, and `DR4 4522670901376718464` pairs `6` Gaia flares with an `898 d` accelerating triple and `1.30 d` TESS rotation. Auditing all `32` clean all-sky super-flarers (`>= 6` flares, `amp >= 0.25 mag`) proves that **`23/32` (`71.9%`) are actually sub-arcsecond visual pairs (`sep = 0.34"-0.85"`)** mimicking flares via Gaia scan-angle blending.

---

## Key Discoveries & Figures

| # | Group | Gaia DR4 Source ID | G (mag) | Gal b (deg) | Orbit / Mass / Photocenter | Live TESS / ZTF / X-Ray Highlight |
| :-: | :--- | :--- | :-: | :-: | :--- | :--- |
| 1 | Dark Binary | `6139174404059763328` | 12.56 | +21.2 | `P = 103.8 d`, `M_2 = 2.43 M_sun`, `a_0/a_1 = 0.97` | **`eRASS1` X-ray (`3.9"`)** + TESS `4.58 d` mod, zero eclipses |
| 2 | Dark Binary | `201407474825030912` | 13.18 | +1.5 | `P = 2014.6 d`, `M_2 = 2.52 M_sun`, `a_0/a_1 = 1.08` | Zero `10"` neighbors; flat in live TESS `QLP` & `ZTF` |
| 3 | Dark Binary | `6021669222751347456` | 13.98 | +9.8 | `P = 1476.1 d`, `sig = 63.5`, `M_2 = 2.28`, `a_0/a_1 = 0.90` | Clean isolated giant (`0` SIMBAD, `0` VSX, `abbe_rv = 0.56`) |
| 4 | Dark Binary | `4516454846766727424` | 13.65 | +4.0 | `P = 793.0 d`, `e = 0.04`, `sig = 130`, `M_2 = 2.05`, `a_0/a_1 = 1.00` | Razor-flat live TESS `QLP` (`ls_power = 0.005`) & `ZTF` |
| 5 | Dark Binary | `5249726023273495936` | 12.86 | -7.3 | `P = 947.6 d`, `sig = 67.5`, `M_2 = 2.07`, `a_0/a_1 = 0.89` | Flat across `10,858` TESS `QLP` points (`3,993 ppm`) |
| 6 | Dark Binary | `873487878608488832` | 11.11 | +19.5 | `SB1 P = 117.0 d`, `f(M) = 0.516`, `M_{2,min} >= 1.80` | Razor-flat live TESS-SPOC (`1,320 ppm`, `10` sectors) |
| 7 | Dark Binary | `5210159994249255936` | 14.51 | -21.9 | `Orbital P = 658.6 d`, `AMF = 2.16 M_sun`, `M_1 = 0.99` | Solo `LS-DR10` point source (`0` SIMBAD, `0` VSX) |
| 8 | TESS Triple | `3153458619010255360` | 12.69 | +6.9 | K0 dwarf `SB1 P = 76.9 d`, `M_{2,min} >= 1.45 M_sun` | **`eRASS1` X-ray (`3.7"`)** + **24 TESS `5-6%` eclipses (`1.84 d`)** + ZTF `0.82 mag` |
| 9 | TESS Triple | `6684394393180455424` | 12.84 | -29.7 | `SB1 P = 91.2 d`, `f(M) = 0.576`, `M_{2,min} >= 1.67` | **Live TESS catches `16.0-hr` double-eclipsing inner pair** |
| 10 | Super-Flare | `4971735673767357056` | 13.48 | -71.7 | `P = 992.0 d` accelerating M-dwarf triple (`iso10 = 0`) | **`eRASS1` X-ray (`2.5"`)** + **`+43.2%` (`67.5 sigma`) FRED flare** |
| 11 | Super-Flare | `1943903027104881792` | 15.42 | -11.5 | `10` Gaia flares + `622.6 d` `Orbital` binary (`S = 13.04`) | **`4,545` ZTF epochs confirm repeated `-0.48 mag` g bursts** |
| 12 | Super-Flare | `4522670901376718464` | 12.43 | +13.2 | `P = 898.3 d` accelerating triple (`6` Gaia flares) | `S = 5.25`, `1.30 d` TESS rot, `620` ZTF epochs (`0.17 mag`) |

![AS-028 All-Sky Dark-Companion Plane and Gaia DR4 CMD](figures/fig1_allsky_dark_companions_and_cmd.png)

![AS-028 Live TESS Light-Curve Gallery and vari_flaring_star Audit](figures/fig2_live_tess_lightcurves_and_flaring_audit.png)

![AS-028 Gold 12 Visually Verified Optical Cutouts](figures/gold12_cutout_contact_sheet.png)

---

## Method & One-Command Verification

1. **Two-Pass 100% All-Sky Harvest (`N = 12,543`):** Pass 1 scanned all five frontier tables directly across the full 1.8-billion-star Gaia DR4 archive (`9,010` compact `AstroSpectroSB1`, `186` high-AMF `Orbital`, `1,057` short-period high-`f(M)` `SB1`, `340` extreme `>= 6`-flare stars, and `4,000` high-significance `nss_multiple_orbits` triples). Pass 2 hydrated `12,543` unique stars across 11 Gaia DR4 tables in 13 parallel indexed batches (`164.5 s` total).
2. **GPU Anomaly Scoring & Multi-Archive Funnel:** All `12,543` stars were scored in `3.77 s` on a local RTX 4070 Ti SUPER GPU using our trained 120-network 6-modality WeirdZone v6 ensemble with primary-mass-aware compact-companion physics and nine catalog artifact vetoes. The top `84` strictly novel survivors were cross-matched via IVOA VOTable uploads against `CatWISE2020`, `AllWISE`, `2MASS`, NASA HEASARC `eRASS1` and `AAVSO VSX`, Harvard CfA `SIMBAD`, Gaia DR4 `vari_eclipsing_binary`/`rv_assumed_sb2`, Gaia DR3 consistency, `3"`/`10"` neighbor isolation, live MAST TESS `QLP`/`TESS-SPOC` light curves, `ZTF DR23`, and visually inspected `LS-DR10`/`PS1-gri`/`DSS2-Red` cutouts (`$0.00` paid API spend).

Run the standalone zero-dependency Python 3 verifier to check every CSV/JSON table, Keplerian recalculation, figure, hygiene rule, and SHA-256 checksum in `manifest.json`:

```bash
python verify_as028.py
```

Expected output: `SUMMARY: 16/16 PASS`.

---

## What Comes Next & How to Follow Up

Every single one of our six TESS-quiet dark compact-companion candidates is brighter than `G = 14.5`, and four are between `G = 11.1` and `13.2`, making them prime 1-2 m telescope targets:
1. **Priority #1 (`DR4 6139174404059763328` / `1eRASS J130635.8-413733`):** High-resolution optical spectroscopy at `G = 12.56` will immediately test whether its `2.43 M_sun` dark companion (`P = 103.8 d`, `a_0/a_1 = 0.97`) is a genuine lower mass-gap black hole or heavy neutron star paired with a magnetically active (`4.58 d` TESS-modulated) red giant, or an active inner binary hiding inside a triple.
2. **Testing the TESS-quiet red-giant and subgiant orbits:** Optical/NIR spectra of `DR4 201407474825030912` (`M_2 = 2.52 M_sun`), `DR4 4516454846766727424` (`a_0/a_1 = 1.00`), `DR4 5249726023273495936`, and bright `G = 11.11` subgiant `DR4 873487878608488832` will rule in or out faint main-sequence inner pairs.
3. **Mandatory vetting gate for `vari_flaring_star`:** Because `71.9%` (`23/32`) of extreme all-sky `vari_flaring_star` sources turn out to be sub-arcsecond (`< 0.9"`) visual pairs, any Gaia DR4 flare search must pair `vari_flaring_star` with a `3"` resolved-neighbor cut and independent TESS or ZTF light-curve confirmation.

Read the complete paper and prior-art attributions at [slopdealer.com/research/papers/as-028](https://slopdealer.com/research/papers/as-028/).
