#!/usr/bin/env python3
"""Step 4: Cross-analyze original Kurnal physical data with reconciled uarch parameters.

Computes auditable derived metrics, generational deltas, process-node aggregations,
and runs numerical consistency checks.

Emits:
  - uarch_db/build/step4_analysis.json
  - uarch_db/audit/step4_validation_and_derived_math.md
"""

from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CHIPS_PATH = REPO_ROOT / "uarch_db" / "build" / "step3_enriched_chips.json"
UARCHS_PATH = REPO_ROOT / "uarch_db" / "build" / "step3_reconciled_uarchs.json"
LEDGER_PATH = REPO_ROOT / "uarch_db" / "build" / "step2_claims_ledger.json"
REPORTS_PATH = REPO_ROOT / "kurnal_free_reports_breakdown.json"
OUT_JSON = REPO_ROOT / "uarch_db" / "build" / "step4_analysis.json"
OUT_AUDIT = REPO_ROOT / "uarch_db" / "audit" / "step4_validation_and_derived_math.md"

ROLE_PRIORITY = {
    "prime": 1,
    "p_core": 2,
    "big": 3,
    "uniform": 4,
    "mid": 5,
    "e_core": 6,
    "little": 7,
    "lp_e": 8,
    "control": 9,
    "realtime": 10,
}

TIER_ORDER = [
    "tier1_official",
    "tier2_microbenchmark_re",
    "tier3_tech_reference",
    "tier4_prerelease_leak",
]

KEY_CPU_METRICS = [
    "isa",
    "decode_width",
    "rob_entries",
    "rename_dispatch_width",
    "retire_width",
    "int_alu_ports",
    "fp_vec_pipes",
    "simd_width_bits",
    "l1i_cache_kb",
    "l1d_cache_kb",
]

KEY_GPU_METRICS = [
    "gpu_arch_name",
    "compute_unit_type",
    "simd_width_per_cu",
    "warp_wave_size",
    "l1_shared_kb_per_cu",
]

NODE_ORDER = [
    "TSMC 16FF",
    "TSMC 12FFN",
    "Samsung 8N",
    "TSMC N6 / N7",
    "TSMC N7 Family",
    "TSMC N7 HP",
    "TSMC N5",
    "TSMC N5 Family",
    "TSMC N4",
    "TSMC N3 系列",
    "TSMC N2",
    "TSMC N2P",
]


def extract_measured_core_area(chip: dict, reports: dict) -> tuple[float | None, str | None]:
    """Pull physically measured PRIMARY CPU core area from Kurnal die_analysis or free PDF reports.

    Strict role alignment: ONLY match `CPU-big` (never fall back to `CPU-mid`, which would
    falsely divide a Prime/L-core's ROB by a smaller Mid/M-core's silicon area, e.g. SM8850).
    """
    cid = chip["chip_id"]
    da = chip.get("die_analysis_summary")
    if da and da.get("cores"):
        for c in da["cores"]:
            if c.get("kind") == "CPU-big" and c.get("area_mm2"):
                excl = "incl. L2" if c.get("includes_l2") else "excl. L2"
                return float(c["area_mm2"]), f"Kurnal die_analysis ({c.get('label')}, {excl})"

    # Check Kurnal free reports
    if cid == "apple-a19-proapl1v12":
        a = reports["reports"]["apple_a19_pro"]["ip_breakdown"]["cpu_p_cluster"]["subblocks"]["p_core"]["single_area_mm2"]
        return float(a), "Kurnal A19 Pro PDF report p.33 (P-core excl. L2)"
    if cid == "apple-a18-proapl1v07":
        a = reports["reports"]["apple_a19_pro"]["ip_breakdown"]["cpu_p_cluster"]["subblocks"]["p_core"]["comparison_a18_pro_single_area_mm2"]
        return float(a), "Kurnal A19 Pro PDF report p.33 (A18 Pro P-core excl. L2)"
    if cid == "mediatek-dimensity-9500-mt6993":
        a = reports["reports"]["mediatek_dimensity_9500"]["ip_breakdown"]["cpu_cluster"]["cores"]["c1_ultra"]["area_mm2"]
        return float(a), "Kurnal D9500 PDF report p.25 (C1-Ultra incl. 2MiB L2)"
    if cid == "mediatek-dimensity-9400-mt6991":
        a = reports["reports"]["mediatek_dimensity_9500"]["ip_breakdown"]["cpu_cluster"]["cores"]["c1_ultra"]["comparison_d9400_x925"]["area_mm2"]
        return float(a), "Kurnal D9500 PDF report p.25 (D9400 X925 incl. 2MiB L2)"
    if cid == "liauto-m100-ultra":
        a = reports["reports"]["li_auto_m100_ultra"]["ip_breakdown"]["cpu_subsystem"]["single_core_area_mm2"]
        return float(a), "Kurnal Li Auto M100-Ultra PDF report p.16 (Cortex-A78AE)"
    return None, None


def extract_measured_secondary_cores(chip: dict, reports: dict) -> list[dict]:
    """Pull physically measured Mid/E/Little CPU core areas with strict cluster-to-uarch alignment."""
    cid = chip["chip_id"]
    clusters = chip.get("cpu_clusters") or []

    def find_cluster(roles: tuple[str, ...]) -> dict | None:
        for role in roles:
            for cl in clusters:
                if cl["cluster_role"] == role:
                    return cl
        return None

    out: list[dict] = []
    da = chip.get("die_analysis_summary")
    if da and da.get("cores"):
        for c in da["cores"]:
            kind = c.get("kind")
            if kind in ("CPU-mid", "CPU-little") and c.get("area_mm2"):
                excl = "incl. L2" if c.get("includes_l2") else "excl. L2"
                if kind == "CPU-mid":
                    cl = find_cluster(("big", "mid"))
                else:
                    cl = find_cluster(("e_core", "little", "mid"))
                um = (cl or {}).get("uarch_metrics") or {}
                area = float(c["area_mm2"])
                rob = um.get("rob_entries") if isinstance(um.get("rob_entries"), (int, float)) else None
                dec = um.get("decode_width") if isinstance(um.get("decode_width"), (int, float)) else None
                out.append(
                    {
                        "chip_id": cid,
                        "title": chip["title"],
                        "process_node": chip["process_node"],
                        "kind": kind,
                        "label": c.get("label"),
                        "uarch_id": (cl or {}).get("uarch_id"),
                        "rob_entries": rob,
                        "decode_width": dec,
                        "area_mm2": area,
                        "rob_per_mm2": round(rob / area, 2) if rob else None,
                        "decode_per_mm2": round(dec / area, 3) if dec else None,
                        "source": f"Kurnal die_analysis ({c.get('label')}, {excl})",
                    }
                )

    # Supplement from Kurnal free PDF reports (E-cores / mid cores not in die_analysis)
    if cid == "apple-a19-proapl1v12":
        cl = find_cluster(("e_core",))
        um = (cl or {}).get("uarch_metrics") or {}
        a = float(reports["reports"]["apple_a19_pro"]["ip_breakdown"]["cpu_e_cluster"]["subblocks"]["e_core"]["single_area_mm2"])
        out.append({"chip_id": cid, "title": chip["title"], "process_node": chip["process_node"], "kind": "CPU-little", "label": "A19 Pro E-Core", "uarch_id": (cl or {}).get("uarch_id"), "rob_entries": um.get("rob_entries"), "decode_width": um.get("decode_width"), "area_mm2": a, "rob_per_mm2": None, "decode_per_mm2": None, "source": "Kurnal A19 Pro PDF report p.39 (E-core excl. L2)"})
    elif cid == "apple-a18-proapl1v07":
        cl = find_cluster(("e_core",))
        um = (cl or {}).get("uarch_metrics") or {}
        a = float(reports["reports"]["apple_a19_pro"]["ip_breakdown"]["cpu_e_cluster"]["subblocks"]["e_core"]["comparison_a18_pro_single_area_mm2"])
        dec = um.get("decode_width") if isinstance(um.get("decode_width"), (int, float)) else None
        out.append({"chip_id": cid, "title": chip["title"], "process_node": chip["process_node"], "kind": "CPU-little", "label": "A18 Pro E-Core", "uarch_id": (cl or {}).get("uarch_id"), "rob_entries": None, "decode_width": dec, "area_mm2": a, "rob_per_mm2": None, "decode_per_mm2": round(dec / a, 3) if dec else None, "source": "Kurnal A19 Pro PDF report p.39 (A18 Pro E-core excl. L2)"})
    elif cid == "mediatek-dimensity-9400-mt6991":
        d95 = reports["reports"]["mediatek_dimensity_9500"]["ip_breakdown"]["cpu_cluster"]["cores"]
        cl_big = find_cluster(("big",))
        um_big = (cl_big or {}).get("uarch_metrics") or {}
        a_x4 = float(d95["c1_prem"]["comparison_d9400_x4m"]["area_mm2"])
        rob_x4 = um_big.get("rob_entries")
        dec_x4 = um_big.get("decode_width")
        out.append({"chip_id": cid, "title": chip["title"], "process_node": chip["process_node"], "kind": "CPU-mid", "label": "Cortex-X4 (D9400)", "uarch_id": (cl_big or {}).get("uarch_id"), "rob_entries": rob_x4, "decode_width": dec_x4, "area_mm2": a_x4, "rob_per_mm2": round(rob_x4 / a_x4, 2) if rob_x4 else None, "decode_per_mm2": round(dec_x4 / a_x4, 3) if dec_x4 else None, "source": "Kurnal D9500 PDF report p.29 (D9400 X4 incl. 1MiB L2)"})
        cl_mid = find_cluster(("mid",))
        um_mid = (cl_mid or {}).get("uarch_metrics") or {}
        a_a720 = float(d95["c1_pro"]["comparison_d9400_a720"]["area_mm2"])
        dec_a720 = um_mid.get("decode_width")
        out.append({"chip_id": cid, "title": chip["title"], "process_node": chip["process_node"], "kind": "CPU-little", "label": "Cortex-A720 (D9400)", "uarch_id": (cl_mid or {}).get("uarch_id"), "rob_entries": None, "decode_width": dec_a720, "area_mm2": a_a720, "rob_per_mm2": None, "decode_per_mm2": round(dec_a720 / a_a720, 3) if dec_a720 else None, "source": "Kurnal D9500 PDF report p.32 (D9400 A720 incl. 512KiB L2)"})
    return out


def extract_measured_sm_area(chip: dict, reports: dict) -> tuple[float | None, str | None]:
    cid = chip["chip_id"]
    nv = reports["reports"]["nvidia_gpu_sm_data"]["gpus"]
    name_map = {
        "nvidia-ad1024090": "AD102 (RTX 4090)",
        "nvidia-gb2025090": "GB202 (RTX 5090)",
        "nvidia-thor": "NVIDIA Thor",
        "nvidia-gb10": "NVIDIA GB10",
        "nvidia-ga102": "GA102 (RTX 3090)",
        "nvidia-orin-x": "NVIDIA Orin X",
    }
    target_name = name_map.get(cid)
    if target_name:
        for g in nv:
            if g["name"] == target_name:
                val = g.get("sm_area_mm2") or g.get("sm_area_mm2_derived_from_subblocks")
                if val:
                    return float(val), f"Kurnal NVIDIA GPU SM PDF report ({target_name})"
    da = chip.get("die_analysis_summary")
    if da and da.get("cores"):
        for c in da["cores"]:
            if c.get("kind") == "GPU-core" and c.get("area_mm2"):
                return float(c["area_mm2"]), f"Kurnal die_analysis ({c.get('label')})"
    if cid == "apple-a19-proapl1v12":
        return float(reports["reports"]["apple_a19_pro"]["ip_breakdown"]["gpu"]["single_core_area_mm2"]), "Kurnal A19 Pro PDF report p.48"
    if cid == "apple-a18-proapl1v07":
        return float(reports["reports"]["apple_a19_pro"]["ip_breakdown"]["gpu"]["comparison_a18_pro_single_core_area_mm2"]), "Kurnal A19 Pro PDF report p.48"
    if cid == "mediatek-dimensity-9500-mt6993":
        return float(reports["reports"]["mediatek_dimensity_9500"]["ip_breakdown"]["gpu"]["single_core_area_mm2"]), "Kurnal D9500 PDF report p.45"
    if cid == "mediatek-dimensity-9400-mt6991":
        return float(reports["reports"]["mediatek_dimensity_9500"]["ip_breakdown"]["gpu"]["comparison_d9400_g925"]["single_core_area_mm2"]), "Kurnal D9500 PDF report p.45"
    return None, None


def compute_chip_metrics(chip: dict, ledger_sources: dict, reports: dict) -> dict:
    clusters = chip.get("cpu_clusters") or []
    primary = None
    if clusters:
        primary = sorted(clusters, key=lambda c: ROLE_PRIORITY.get(c["cluster_role"], 99))[0]

    # Cache totals
    total_l1_kb = 0.0
    l1_known = bool(clusters)
    total_l2_kb = 0.0
    l2_known = bool(clusters)
    for cl in clusters:
        um = cl.get("uarch_metrics") or {}
        l1i = um.get("l1i_cache_kb")
        l1d = um.get("l1d_cache_kb")
        if isinstance(l1i, (int, float)) and isinstance(l1d, (int, float)):
            total_l1_kb += cl["core_count"] * (l1i + l1d)
        else:
            l1_known = False
        if cl.get("l2_cache_kb_shared_cluster") is not None:
            total_l2_kb += cl["l2_cache_kb_shared_cluster"]
        elif cl.get("l2_cache_kb_per_core") is not None:
            total_l2_kb += cl["core_count"] * cl["l2_cache_kb_per_core"]
        else:
            l2_known = False

    ch = chip.get("cache_hierarchy") or {}
    if ch.get("total_l2_mb_override") is not None:
        total_l2_mb = float(ch["total_l2_mb_override"])
        l2_known = True
    else:
        total_l2_mb = round(total_l2_kb / 1024.0, 3) if l2_known else None

    l3_mb = ch.get("l3_cache_mb")
    slc_mb = ch.get("slc_cache_mb")
    mall_mb = ch.get("mall_or_infinity_cache_mb")

    total_cpu_cache_mb = None
    if l2_known or l3_mb is not None or slc_mb is not None:
        parts = [
            (total_l1_kb / 1024.0) if l1_known else 0.0,
            total_l2_mb or 0.0,
            l3_mb or 0.0,
            slc_mb or 0.0,
        ]
        total_cpu_cache_mb = round(sum(parts), 3)

    p_decode = None
    p_rob = None
    p_rename = None
    p_retire = None
    p_l1i = None
    p_l1d = None
    p_simd = None
    p_uarch_id = None
    if primary:
        p_uarch_id = primary["uarch_id"]
        pm = primary.get("uarch_metrics") or {}
        p_decode = pm.get("decode_width") if isinstance(pm.get("decode_width"), (int, float)) else None
        p_rob = pm.get("rob_entries") if isinstance(pm.get("rob_entries"), (int, float)) else None
        p_rename = pm.get("rename_dispatch_width") if isinstance(pm.get("rename_dispatch_width"), (int, float)) else None
        p_retire = pm.get("retire_width") if isinstance(pm.get("retire_width"), (int, float)) else None
        p_l1i = pm.get("l1i_cache_kb") if isinstance(pm.get("l1i_cache_kb"), (int, float)) else None
        p_l1d = pm.get("l1d_cache_kb") if isinstance(pm.get("l1d_cache_kb"), (int, float)) else None
        p_simd = pm.get("simd_width_bits") if isinstance(pm.get("simd_width_bits"), (int, float)) else None

    rob_to_decode = round(p_rob / p_decode, 2) if (p_rob and p_decode) else None

    core_area_mm2, core_area_src = extract_measured_core_area(chip, reports)
    rob_per_mm2 = round(p_rob / core_area_mm2, 2) if (p_rob and core_area_mm2) else None
    decode_per_mm2 = round(p_decode / core_area_mm2, 3) if (p_decode and core_area_mm2) else None

    sm_area_mm2, sm_area_src = extract_measured_sm_area(chip, reports)

    die_area = chip.get("die_area_mm2")
    cache_density_mb_per_100mm2 = (
        round((total_cpu_cache_mb / die_area) * 100.0, 2)
        if (total_cpu_cache_mb and die_area and die_area > 0)
        else None
    )

    # Completeness scoring by applicable role
    if clusters:
        pm = primary["uarch_metrics"]
        filled = sum(1 for k in KEY_CPU_METRICS if pm.get(k) is not None)
        completeness_pct = round(100.0 * filled / len(KEY_CPU_METRICS), 1)
        completeness_basis = f"CPU primary core ({filled}/{len(KEY_CPU_METRICS)} key metrics)"
    elif chip.get("gpu") and (chip["gpu"].get("uarch_metrics")):
        gm = chip["gpu"]["uarch_metrics"]
        filled = sum(1 for k in KEY_GPU_METRICS if gm.get(k) is not None)
        completeness_pct = round(100.0 * filled / len(KEY_GPU_METRICS), 1)
        completeness_basis = f"GPU uarch ({filled}/{len(KEY_GPU_METRICS)} key metrics)"
    elif chip.get("special_specs"):
        completeness_pct = 100.0
        completeness_basis = f"Specialized/Tile specs ({len(chip['special_specs'])} fields)"
    else:
        completeness_pct = 0.0
        completeness_basis = "No specs"

    # Best source tier
    tiers = [ledger_sources[sid]["source_tier"] for sid in chip["all_provenance_source_ids"] if sid in ledger_sources]
    best_tier = min(tiers, key=lambda t: TIER_ORDER.index(t)) if tiers else None

    return {
        "chip_id": chip["chip_id"],
        "title": chip["title"],
        "maker": chip["maker"],
        "process_node": chip["process_node"],
        "release_year": chip["release_year"],
        "domain": chip["domain"],
        "chip_role": chip["chip_role"],
        "lineage": chip["lineage"],
        "inventory_origin": chip["inventory_origin"],
        "die_area_mm2": die_area,
        "cpu_total_cores": chip.get("cpu_total_cores"),
        "primary_cpu_uarch": p_uarch_id,
        "primary_decode_width": p_decode,
        "primary_rob_entries": p_rob,
        "primary_rename_width": p_rename,
        "primary_retire_width": p_retire,
        "primary_l1i_kb": p_l1i,
        "primary_l1d_kb": p_l1d,
        "primary_simd_bits": p_simd,
        "rob_to_decode_ratio": rob_to_decode,
        "total_l1_kb": round(total_l1_kb, 1) if l1_known else None,
        "total_l2_mb": total_l2_mb,
        "l3_cache_mb": l3_mb,
        "slc_cache_mb": slc_mb,
        "mall_or_infinity_cache_mb": mall_mb,
        "total_on_die_cpu_cache_mb": total_cpu_cache_mb,
        "cache_density_mb_per_100mm2": cache_density_mb_per_100mm2,
        "measured_primary_core_area_mm2": core_area_mm2,
        "measured_core_area_source": core_area_src,
        "rob_per_mm2_core": rob_per_mm2,
        "decode_per_mm2_core": decode_per_mm2,
        "measured_gpu_unit_area_mm2": sm_area_mm2,
        "measured_gpu_unit_area_source": sm_area_src,
        "gpu_uarch_id": (chip.get("gpu") or {}).get("uarch_id"),
        "gpu_compute_units": (chip.get("gpu") or {}).get("compute_units"),
        "gpu_l2_mb": (chip.get("gpu") or {}).get("l2_cache_mb"),
        "provenance_source_count": len(chip["all_provenance_source_ids"]),
        "highest_source_tier": best_tier,
        "completeness_pct": completeness_pct,
        "completeness_basis": completeness_basis,
    }


def main() -> int:
    chips_doc = json.loads(CHIPS_PATH.read_text(encoding="utf-8"))
    uarchs_doc = json.loads(UARCHS_PATH.read_text(encoding="utf-8"))
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    reports = json.loads(REPORTS_PATH.read_text(encoding="utf-8"))

    derived_chips = [compute_chip_metrics(c, ledger["sources"], reports) for c in chips_doc["chips"]]
    secondary_core_areas: list[dict] = []
    for c in chips_doc["chips"]:
        secondary_core_areas.extend(extract_measured_secondary_cores(c, reports))

    # Numerical sanity validation checks
    sanity_issues: list[str] = []
    for d, raw in zip(derived_chips, chips_doc["chips"]):
        cid = d["chip_id"]
        if d["primary_rob_entries"] is not None and not (16 <= d["primary_rob_entries"] <= 2000):
            sanity_issues.append(f"{cid}: implausible ROB entries={d['primary_rob_entries']}")
        if d["primary_decode_width"] is not None and not (1 <= d["primary_decode_width"] <= 16):
            sanity_issues.append(f"{cid}: implausible decode_width={d['primary_decode_width']}")
        if d["primary_l1i_kb"] is not None and not (8 <= d["primary_l1i_kb"] <= 512):
            sanity_issues.append(f"{cid}: implausible L1I={d['primary_l1i_kb']} KB")
        if d["primary_l1d_kb"] is not None and not (8 <= d["primary_l1d_kb"] <= 512):
            sanity_issues.append(f"{cid}: implausible L1D={d['primary_l1d_kb']} KB")
        if d["die_area_mm2"] is not None and d["die_area_mm2"] <= 0:
            sanity_issues.append(f"{cid}: non-positive die area={d['die_area_mm2']}")
        if raw["cpu_clusters"]:
            calc = sum(cl["core_count"] for cl in raw["cpu_clusters"])
            if calc != raw["cpu_total_cores"]:
                sanity_issues.append(f"{cid}: core sum mismatch {calc} != {raw['cpu_total_cores']}")
        if d["provenance_source_count"] < 1:
            sanity_issues.append(f"{cid}: zero provenance sources")

    # Process-node aggregation (98 TSMC dieshots)
    by_node: dict[str, list[dict]] = defaultdict(list)
    for d in derived_chips:
        if d["inventory_origin"] == "kurnal_tsmc_dieshots":
            by_node[d["process_node"] or "Unknown"].append(d)

    node_stats = []
    for node in sorted(by_node.keys(), key=lambda n: NODE_ORDER.index(n) if n in NODE_ORDER else 999):
        rows = by_node[node]
        areas = [r["die_area_mm2"] for r in rows if r["die_area_mm2"]]
        decs = [r["primary_decode_width"] for r in rows if r["primary_decode_width"]]
        robs = [r["primary_rob_entries"] for r in rows if r["primary_rob_entries"]]
        caches = [r["total_on_die_cpu_cache_mb"] for r in rows if r["total_on_die_cpu_cache_mb"]]
        node_stats.append(
            {
                "process_node": node,
                "chip_count": len(rows),
                "median_die_area_mm2": round(statistics.median(areas), 2) if areas else None,
                "mean_die_area_mm2": round(statistics.mean(areas), 2) if areas else None,
                "median_decode_width": round(statistics.median(decs), 2) if decs else None,
                "max_decode_width": max(decs) if decs else None,
                "median_rob_entries": round(statistics.median(robs), 1) if robs else None,
                "max_rob_entries": max(robs) if robs else None,
                "median_cpu_cache_mb": round(statistics.median(caches), 2) if caches else None,
            }
        )

    # Lineage evolution tables with generation-over-generation deltas
    by_lineage: dict[str, list[dict]] = defaultdict(list)
    for d in derived_chips:
        by_lineage[d["lineage"]].append(d)

    lineage_evolution = {}
    for lin, rows in sorted(by_lineage.items()):
        ordered = sorted(rows, key=lambda r: (r["release_year"] or 9999, r["chip_id"]))
        enriched_seq = []
        prev_rob = None
        prev_dec = None
        for r in ordered:
            rob_delta_pct = (
                round(100.0 * (r["primary_rob_entries"] - prev_rob) / prev_rob, 1)
                if (r["primary_rob_entries"] and prev_rob)
                else None
            )
            dec_delta_pct = (
                round(100.0 * (r["primary_decode_width"] - prev_dec) / prev_dec, 1)
                if (r["primary_decode_width"] and prev_dec)
                else None
            )
            enriched_seq.append(
                {
                    **r,
                    "rob_delta_vs_prev_pct": rob_delta_pct,
                    "decode_delta_vs_prev_pct": dec_delta_pct,
                }
            )
            if r["primary_rob_entries"]:
                prev_rob = r["primary_rob_entries"]
            if r["primary_decode_width"]:
                prev_dec = r["primary_decode_width"]
        lineage_evolution[lin] = enriched_seq

    now = datetime.now(timezone.utc).isoformat()
    dieshot_derived = [d for d in derived_chips if d["inventory_origin"] == "kurnal_tsmc_dieshots"]
    cpu_chips = [d for d in derived_chips if d["primary_cpu_uarch"]]
    rob_populated = [d for d in cpu_chips if d["primary_rob_entries"] is not None]
    dec_populated = [d for d in cpu_chips if d["primary_decode_width"] is not None]
    phys_eff_chips = [d for d in derived_chips if d["measured_primary_core_area_mm2"] is not None]

    summary = {
        "total_chips_analyzed": len(derived_chips),
        "dieshot_chips": len(dieshot_derived),
        "report_only_chips": len(derived_chips) - len(dieshot_derived),
        "chips_with_cpu_uarch": len(cpu_chips),
        "cpu_chips_with_decode_width": len(dec_populated),
        "cpu_chips_with_rob_entries": len(rob_populated),
        "chips_with_physical_core_area_efficiency": len(phys_eff_chips),
        "mean_completeness_pct": round(statistics.mean(d["completeness_pct"] for d in derived_chips), 1),
        "sanity_issues_count": len(sanity_issues),
    }

    OUT_JSON.write_text(
        json.dumps(
            {
                "generated_at": now,
                "summary": summary,
                "sanity_issues": sanity_issues,
                "derived_chips": derived_chips,
                "secondary_core_areas": secondary_core_areas,
                "process_node_stats": node_stats,
                "lineage_evolution": lineage_evolution,
                "uarch_counts": uarchs_doc["counts"],
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    # Audit markdown
    lines = [
        "# Step 4 Audit: Derived Metrics Formulas & Numerical Validation",
        "",
        f"- **Generated at (UTC)**: `{now}`",
        f"- **Total Chips Analyzed**: `{summary['total_chips_analyzed']}` (`{summary['dieshot_chips']}` TSMC dieshots + `{summary['report_only_chips']}` report-only)",
        f"- **CPU Chips with Decode Width**: `{summary['cpu_chips_with_decode_width']}` / `{summary['chips_with_cpu_uarch']}`",
        f"- **CPU Chips with ROB Entries**: `{summary['cpu_chips_with_rob_entries']}` / `{summary['chips_with_cpu_uarch']}`",
        f"- **Chips with Physical Core Area Efficiency (`ROB/mm²`)**: `{summary['chips_with_physical_core_area_efficiency']}`",
        f"- **Mean Applicable Completeness Score**: `{summary['mean_completeness_pct']}%`",
        f"- **Numerical Sanity Failures**: `{len(sanity_issues)}`",
        "",
        "## Auditable Derived Formulas",
        "",
        "1. `rob_to_decode_ratio = primary_rob_entries / primary_decode_width` (OoO window depth in peak decode cycles)",
        "2. `total_l1_kb = sum(cluster.core_count * (uarch.l1i_cache_kb + uarch.l1d_cache_kb))`",
        "3. `total_l2_mb = sum(cluster.core_count * cluster.l2_cache_kb_per_core + cluster.l2_cache_kb_shared_cluster) / 1024`",
        "4. `total_on_die_cpu_cache_mb = total_l1_kb/1024 + total_l2_mb + l3_cache_mb + slc_cache_mb`",
        "5. `rob_per_mm2_core = primary_rob_entries / measured_primary_core_area_mm2` (joined directly from Kurnal die_analysis / free PDF reports)",
        "6. `cache_density_mb_per_100mm2 = (total_on_die_cpu_cache_mb / die_area_mm2) * 100`",
        "",
        "## Physical Core Efficiency Join Audit",
        "",
        "| Chip | Primary Core | ROB | Decode | Core Area (mm²) | ROB / mm² | Area Source |",
        "|------|--------------|----:|-------:|----------------:|----------:|-------------|",
    ]
    for d in sorted(phys_eff_chips, key=lambda x: -(x["rob_per_mm2_core"] or 0)):
        lines.append(
            f"| `{d['chip_id']}` | `{d['primary_cpu_uarch']}` | {d['primary_rob_entries'] or '—'} | {d['primary_decode_width'] or '—'} | {d['measured_primary_core_area_mm2']} | {d['rob_per_mm2_core'] or '—'} | {d['measured_core_area_source']} |"
        )

    if sanity_issues:
        lines += ["", "## Sanity Check Failures", ""] + [f"- {s}" for s in sanity_issues]
    else:
        lines += ["", "## Sanity Check Result", "", "All automated range, topology-sum, and provenance checks **PASSED (0 issues)**."]

    OUT_AUDIT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    if sanity_issues:
        print(f"[STEP 4 FAIL] {len(sanity_issues)} numerical sanity issues", file=sys.stderr)
        for s in sanity_issues:
            print(f"  - {s}", file=sys.stderr)
        return 1

    print(
        f"[STEP 4 OK] Analyzed {len(derived_chips)} chips "
        f"(decode={len(dec_populated)}/{len(cpu_chips)}, rob={len(rob_populated)}/{len(cpu_chips)}, sanity=0 issues)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
