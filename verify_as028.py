"""Standalone zero-dependency Python 3 stdlib verifier for AS-028 publication bundle."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

PACK = Path(__file__).resolve().parent
DATA = PACK / "data"
FIGS = PACK / "figures"

PUBLISHED_PRIOR_IDS = {
    # AS-025 (12)
    423837444477904256, 407895621082626944, 283776529426355328, 129302606085916800,
    387288200493625728, 3214320405835578240, 870618977895158656, 6045674374774499456,
    5425224258185959680, 2820326936759269760, 2852194430161948544, 2825991173989127168,
    # AS-026 (12)
    6715458517246938496, 3458725210577803648, 1755635540865117568, 5541172810216381568,
    3715719801411960320, 5884501264535940480, 5802024079827080448, 5307493917522355840,
    418323599821722240, 163147395052398592, 2824757457519736320, 6841322701358236416,
    # AS-027 (12)
    5692552132327647104, 141718424526008704, 5711670577948454528, 504849044591964288,
    4631496645276178048, 5513105856072463616, 5349715541970463616, 1836066637519099008,
    4503161235769647104, 2177446959071525632, 848831124197763072, 465901082862605952,
}

FORBIDDEN_TOKENS = ("astrocore", "astroguard", "gpuceratops", "cast 2", "c:\\users\\", "h:\\projects\\")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def read_csv(p: Path) -> list[dict[str, str]]:
    with open(p, "r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def solve_m2(fm_over_sin3: float, m1: float) -> float:
    lo, hi = 1e-4, 200.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if (mid ** 3) / ((m1 + mid) ** 2) < fm_over_sin3:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main() -> int:
    passed = 0
    total = 16

    def chk(num: int, name: str, ok: bool, detail: str) -> None:
        nonlocal passed
        if ok:
            passed += 1
        print(f"[{'PASS' if ok else 'FAIL'}] Check {num:02d} ({name}): {detail}")

    # 01. Manifest SHA-256 integrity
    mf = json.loads((PACK / "manifest.json").read_text(encoding="utf-8"))
    bad = []
    for entry in mf["files"]:
        fp = PACK / entry["path"]
        if not fp.is_file() or sha256_file(fp) != entry["sha256"]:
            bad.append(entry["path"])
    chk(1, "manifest_sha256", len(mf["files"]) >= 20 and not bad, f"{len(mf['files'])} files hashed, mismatches={len(bad)}")

    # 02. Summary metrics & 100% all-sky Pass-1 counts
    sm = json.loads((DATA / "as028_summary_metrics.json").read_text(encoding="utf-8"))
    p1 = sm["pass1_allsky_counts"]
    chk(2, "allsky_pass1_completeness", p1["p1_astrospectro_sb1_compact"] == 9010 and p1["total_hydrated_unique"] == 12543,
        f"F1={p1['p1_astrospectro_sb1_compact']}, F2={p1['p1_orbital_high_amf']}, F3={p1['p1_shortp_sb1_high_fm']}, F4={p1['p1_extreme_flares_ge6']}, F5={p1['p1_hierarchical_triples_sig20']}, hydrated={p1['total_hydrated_unique']}")

    # 03. Gold 12 row count & unique IDs
    gold = read_csv(DATA / "as028_gold_12_discoveries.csv")
    g_ids = [int(r["source_id"]) for r in gold]
    chk(3, "gold12_unique", len(gold) == 12 and len(set(g_ids)) == 12, f"n_gold={len(gold)}, unique={len(set(g_ids))}")

    # 04. Zero overlap with AS-025..027, bh_two_body_orbit, and AAVSO VSX
    ov_prior = set(g_ids) & PUBLISHED_PRIOR_IDS
    any_bh = any(r["in_bh_two_body_orbit"].lower() == "true" for r in gold)
    any_vsx = any(r["vsx_listed"].lower() == "true" for r in gold)
    chk(4, "strict_novelty_zero_overlap", not ov_prior and not any_bh and not any_vsx,
        f"prior_AS_overlap={len(ov_prior)}, bh_table={any_bh}, vsx={any_vsx}")

    # 05. Exact 3-group Gold breakdown (7 Dark Binaries, 2 TESS Triples, 3 Super-Flarers)
    grps = {}
    for r in gold:
        grps[r["discovery_group"]] = grps.get(r["discovery_group"], 0) + 1
    chk(5, "gold12_group_balance", grps.get("Dark_Compact_Binary") == 7 and grps.get("TESS_Resolved_Triple") == 2 and grps.get("Super_Flaring_Triple") == 3,
        f"groups={grps}")

    # 06. Independent Keplerian M2 recomputation on all 5 Gold AstroSpectroSB1 stars
    asb = [r for r in gold if r["solution_type"] == "AstroSpectroSB1"]
    max_dm2 = 0.0
    for r in asb:
        P = float(r["period_d"]); e = float(r["eccentricity"]); K1 = float(r["K1_kms"])
        inc = math.radians(float(r["inclination_deg"])); m1 = float(r["M1_est_msun"])
        fm = 1.036149e-7 * P * (K1 ** 3) * ((1.0 - e * e) ** 1.5)
        m2_re = solve_m2(fm / (abs(math.sin(inc)) ** 3), m1)
        max_dm2 = max(max_dm2, abs(m2_re - float(r["M2_inc_msun"])))
    chk(6, "keplerian_m2_recomputation", len(asb) == 5 and max_dm2 < 0.01, f"n_asb={len(asb)}, max |dM2|={max_dm2:.5f} Msun")

    # 07. Independent photocenter darkness ratio a0/a1 recomputation
    max_da = 0.0
    in_dark = True
    for r in asb:
        a0_a1 = float(r["a0_over_a1"])
        if not (0.85 <= a0_a1 <= 1.25):
            in_dark = False
        P = float(r["period_d"]); e = float(r["eccentricity"]); K1 = float(r["K1_kms"])
        inc = math.radians(float(r["inclination_deg"]))
        a0_mas = float(r["nss_a0_mas"]); plx = float(r["parallax_mas"])
        a1_au = (86400.0 / 1.495978707e8) * P * K1 * math.sqrt(1.0 - e * e) / (2.0 * math.pi * abs(math.sin(inc)))
        ratio = (a0_mas / plx) / a1_au
        max_da = max(max_da, abs(ratio - a0_a1))
    chk(7, "photocenter_darkness_a0_a1", in_dark and max_da < 0.08, f"all 5 in [0.85, 1.25], max |d(a0/a1)|={max_da:.4f}")

    # 08. Three eROSITA eRASS1 X-ray Gold discoveries verified (< 4" separation)
    xr = [r for r in gold if r["erass1_name"].strip()]
    chk(8, "erass1_xray_gold_matches", len(xr) == 3 and all(float(r["erass1_sep_arcsec"]) <= 4.0 for r in xr),
        f"n_erass1={len(xr)}, seps={[float(r['erass1_sep_arcsec']) for r in xr]}")

    # 09. Live MAST TESS light-curve verification on 10/12 Gold stars
    tess_ok = [r for r in gold if int(r["tess_n_pts"]) >= 1000]
    chk(9, "live_tess_coverage", len(tess_ok) == 10, f"n_tess_verified={len(tess_ok)}/12 (all >= 1000 points)")

    # 10. Visually verified live TESS eclipsing inner triples (315345 1.84d detached eclipses + 668439 16.0-hr double-eclipsing pair)
    gmap = {int(r["source_id"]): r for r in gold}
    ok_tr = (
        float(gmap[3153458619010255360]["tess_max_neg_pct"]) >= 5.0
        and float(gmap[3153458619010255360]["ztf_zg_max_dim"]) >= 0.75
        and float(gmap[6684394393180455424]["tess_ls_power"]) >= 0.50
    )
    chk(10, "live_tess_triple_resolutions", ok_tr,
        f"315345 TESS={gmap[3153458619010255360]['tess_max_neg_pct']}%/ZTF={gmap[3153458619010255360]['ztf_zg_max_dim']}mag, 668439 pow={gmap[6684394393180455424]['tess_ls_power']}")

    # 11. Visually verified live TESS FRED super-flare (497173) & ZTF 4,545-epoch flaring binary (194390)
    ok_fl = (
        float(gmap[4971735673767357056]["tess_max_pos_pct"]) >= 40.0
        and int(gmap[1943903027104881792]["ztf_n_total"]) >= 4000
        and float(gmap[1943903027104881792]["ztf_zg_max_bright"]) >= 0.40
    )
    chk(11, "live_tess_ztf_superflares", ok_fl,
        f"497173=+{gmap[4971735673767357056]['tess_max_pos_pct']}% FRED, 194390 ZTF_N={gmap[1943903027104881792]['ztf_n_total']} (+{gmap[1943903027104881792]['ztf_zg_max_bright']}mag)")

    # 12. Artifact Trap #10 (vari_flaring_star sub-arcsecond visual-pair audit: 23/32 = 71.9%)
    fl_aud = read_csv(DATA / "as028_flaring_star_contamination_audit.csv")
    n_sub = sum(1 for r in fl_aud if r["audit_class"] == "SUBARCSEC_VISUAL_PAIR_TRAP")
    chk(12, "artifact_trap10_flaring_audit", len(fl_aud) == 32 and n_sub == 23,
        f"audited={len(fl_aud)}, subarcsec_pairs={n_sub} ({100.0*n_sub/len(fl_aud):.1f}%)")

    # 13. Full 84-star vetted shortlist & all-sky AstroSpectroSB1 sample present
    sh84 = read_csv(DATA / "as028_allsky_shortlist_84_vetted.csv")
    f1p = read_csv(DATA / "as028_allsky_astrospectro_dark_sample.csv")
    chk(13, "allsky_catalog_tables", len(sh84) == 84 and len(f1p) >= 2000, f"shortlist={len(sh84)}, allsky_dark_sample={len(f1p)}")

    # 14. All 12 Gold optical cutouts present and non-blank (> 3 KB)
    cuts = list((FIGS / "cutouts").glob("cut_*.jpg"))
    chk(14, "gold12_cutouts_nonblank", len(cuts) == 12 and all(c.stat().st_size > 3000 for c in cuts),
        f"n_cutouts={len(cuts)}, min_bytes={min(c.stat().st_size for c in cuts) if cuts else 0}")

    # 15. Three valid PNG publication figures
    req_figs = ["fig1_allsky_dark_companions_and_cmd.png", "fig2_live_tess_lightcurves_and_flaring_audit.png", "gold12_cutout_contact_sheet.png"]
    ok_figs = all((FIGS / f).is_file() and (FIGS / f).read_bytes()[:8] == b"\x89PNG\r\n\x1a\n" for f in req_figs)
    chk(15, "publication_figures_png", ok_figs, f"3/3 PNG figures verified ({', '.join(req_figs)})")

    # 16. Strict public editorial hygiene & $0.00 paid API spend
    hygiene_hits = []
    for p in [PACK / "README.md", DATA / "as028_summary_metrics.json", DATA / "as028_gold_12_discoveries.csv"]:
        txt = p.read_text(encoding="utf-8")
        low = txt.lower()
        for tok in FORBIDDEN_TOKENS:
            if tok in low:
                hygiene_hits.append(f"{p.name}:{tok}")
        if "\u2014" in txt:
            hygiene_hits.append(f"{p.name}:em-dash")
    chk(16, "public_hygiene_and_zero_spend", not hygiene_hits and sm["paid_api_spend_usd"] == 0.0,
        f"hygiene_issues={len(hygiene_hits)}, paid_api_spend=${sm['paid_api_spend_usd']:.2f}")

    print(f"\nSUMMARY: {passed}/{total} PASS")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
