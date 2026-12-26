#!/usr/bin/env python3
"""Step 5: Deterministically generate all comparison views (Markdown, CSV, interactive HTML).

Zero hand-edited numbers — every view is compiled directly from build/step2..step4 JSON artifacts.

Emits:
  - uarch_db/views/01_master_chip_matrix.md
  - uarch_db/views/02_cpu_uarch_comparison.md
  - uarch_db/views/03_gpu_uarch_comparison.md
  - uarch_db/views/04_generational_evolution.md
  - uarch_db/views/05_process_node_and_area_efficiency.md
  - uarch_db/views/06_domain_comparisons.md
  - uarch_db/views/07_cache_and_memory_hierarchy.md
  - uarch_db/views/08_coverage_confidence_and_provenance.md
  - uarch_db/views/09_cpu_clusters.md and 10_cpu_evidence.md
  - uarch_db/views/dashboard.html
  - uarch_db/views/csv/{master_chips,cpu_uarchs,cpu_clusters,gpu_uarchs,claims_ledger}.csv
"""

from __future__ import annotations

from cpu_clusters import METRICS, build_clusters
import csv
import html
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
BUILD_DIR = REPO_ROOT / "uarch_db" / "build"
VIEWS_DIR = REPO_ROOT / "uarch_db" / "views"
CSV_DIR = VIEWS_DIR / "csv"
REPORTS_PATH = REPO_ROOT / "kurnal_free_reports_breakdown.json"


def fmt(v, suffix: str = "") -> str:
    if v is None or v == "":
        return "—"
    if isinstance(v, float):
        s = f"{v:.2f}".rstrip("0").rstrip(".")
        return f"{s}{suffix}"
    return f"{v}{suffix}"


def fmt_delta(v) -> str:
    if v is None:
        return "—"
    sign = "+" if v > 0 else ""
    return f"{sign}{v:.1f}%"


def cluster_summary(chip: dict) -> str:
    clusters = chip.get("cpu_clusters") or []
    if not clusters:
        return "—"
    parts = []
    for cl in clusters:
        clk = f"@{cl['max_clock_ghz']}G" if cl.get("max_clock_ghz") else ""
        parts.append(f"{cl['core_count']}×`{cl['uarch_id']}`{clk}")
    return " + ".join(parts)


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def build_view_01(chips: list[dict], derived_map: dict[str, dict]) -> str:
    lines = [
        "# View 1: Master Chip Matrix (全晶片微架構總覽矩陣)",
        "",
        "此視角彙整本倉庫 **98 顆 TSMC Die Shot 晶片** 與 **8 顆免費報告額外晶片**（共 106 顆），列出每顆晶片的製程、面積、核心拓撲、主要核心微架構（Decode Width / ROB）、快取階層、GPU 與來源覆蓋率。",
        "",
        "## 1.1 TSMC Die-Shot Gallery Chips (98 顆)",
        "",
        "| Vendor | Chip | Node | Year | Die (mm²) | Domain | CPU Clusters | Primary Decode | Primary ROB | L1I/L1D (KB) | L2 Total (MB) | L3 (MB) | SLC (MB) | GPU | Sources | Completeness |",
        "|--------|------|------|-----:|----------:|--------|--------------|---------------:|------------:|--------------|--------------:|--------:|---------:|-----|--------:|-------------:|",
    ]
    for origin, heading in [
        ("kurnal_tsmc_dieshots", None),
        ("kurnal_free_reports_only", "## 1.2 Additional Chips from Local Free PDF Reports (8 顆)"),
    ]:
        if heading:
            lines += [
                "",
                heading,
                "",
                "| Vendor | Chip | Node | Year | Die (mm²) | Domain | CPU Clusters | Primary Decode | Primary ROB | L1I/L1D (KB) | L2 Total (MB) | L3 (MB) | SLC (MB) | GPU | Sources | Completeness |",
                "|--------|------|------|-----:|----------:|--------|--------------|---------------:|------------:|--------------|--------------:|--------:|---------:|-----|--------:|-------------:|",
            ]
        subset = [c for c in chips if c["inventory_origin"] == origin]
        subset.sort(key=lambda c: (c["maker"], -(c["release_year"] or 0), c["chip_id"]))
        for c in subset:
            d = derived_map[c["chip_id"]]
            l1 = f"{fmt(d['primary_l1i_kb'])}/{fmt(d['primary_l1d_kb'])}" if (d["primary_l1i_kb"] or d["primary_l1d_kb"]) else "—"
            gpu_s = "—"
            if c.get("gpu"):
                g = c["gpu"]
                cu = f" ({fmt(g.get('compute_units'))} {g.get('compute_unit_label') or ''})".strip() if g.get("compute_units") else ""
                gpu_s = f"{g.get('marketing_name') or g.get('uarch_id') or 'GPU'} {cu}".strip()
            lines.append(
                f"| {c['maker']} | **{c['title']}** (`{c['chip_id']}`) | {fmt(c['process_node'])} | {fmt(c['release_year'])} | {fmt(c['die_area_mm2'])} | `{c['domain']}` | {cluster_summary(c)} | {fmt(d['primary_decode_width'])} | {fmt(d['primary_rob_entries'])} | {l1} | {fmt(d['total_l2_mb'])} | {fmt(d['l3_cache_mb'])} | {fmt(d['slc_cache_mb'])} | {gpu_s} | {d['provenance_source_count']} | {d['completeness_pct']}% |"
            )
    return "\n".join(lines) + "\n"


def build_view_02(reconciled_cpu: dict[str, dict], chips: list[dict]) -> str:
    used_by: dict[str, list[str]] = defaultdict(list)
    for c in chips:
        for cl in c.get("cpu_clusters") or []:
            used_by[cl["uarch_id"]].append(c["chip_id"])

    def row_for(uid: str, m: dict) -> str:
        val = lambda k: m[k]["value"] if k in m else None
        srcs = sorted({s for mv in m.values() for s in mv["all_source_ids"]})
        conflicts = sum(1 for mv in m.values() if mv.get("has_conflict"))
        conf_tag = f" ⚠️{conflicts}" if conflicts else ""
        used_n = len(set(used_by[uid]))
        fp_p = val("fp_vec_pipes")
        simd_b = val("simd_width_bits")
        if fp_p is None and simd_b is None:
            fp_vec_str = "—"
        elif fp_p is None:
            fp_vec_str = f"—×{fmt(simd_b, 'b')}"
        elif simd_b is None:
            fp_vec_str = f"{fmt(fp_p)}"
        else:
            fp_vec_str = f"{fmt(fp_p)}×{fmt(simd_b, 'b')}"

        l2_kb = val("l2_cache_typical_kb")
        l2_sh = val("l2_sharing")
        if l2_kb is None and l2_sh is None:
            l2_str = "—"
        elif l2_sh is None:
            l2_str = fmt(l2_kb)
        elif l2_kb is None:
            l2_str = f"— ({l2_sh})"
        else:
            l2_str = f"{fmt(l2_kb)} ({l2_sh})"

        return (
            f"| `{uid}`{conf_tag} | {fmt(val('isa'))} | {fmt(val('execution_model'))} | "
            f"{fmt(val('decode_width'))} | {fmt(val('uop_cache_entries'))} | {fmt(val('rename_dispatch_width'))} | "
            f"**{fmt(val('rob_entries'))}** | {fmt(val('retire_width'))} | "
            f"{fmt(val('scheduler_int_entries'))} / {fmt(val('scheduler_fp_entries'))} | "
            f"{fmt(val('prf_int_entries'))} / {fmt(val('prf_fp_vec_entries'))} | "
            f"{fmt(val('ldq_entries'))} / {fmt(val('stq_entries'))} | "
            f"{fmt(val('int_alu_ports'))} | {fp_vec_str} | "
            f"{fmt(val('l1i_cache_kb'))} / {fmt(val('l1d_cache_kb'))} | {fmt(val('l1d_latency_cycles'), 'c')} | "
            f"{l2_str} | "
            f"{used_n} | {', '.join(f'`{s}`' for s in srcs[:4])}{'…' if len(srcs) > 4 else ''} |"
        )

    header = [
        "| CPU uArch | ISA | Model | Decode | uop/MOP Cache | Dispatch | ROB | Retire | IQ (Int/FP) | PRF (Int/FP) | LDQ/STQ | Int ALU | FP/Vec | L1I/L1D (KB) | L1D Lat | Typical L2 (KB) | Chips | Key Sources |",
        "|-----------|-----|-------|-------:|--------------:|---------:|----:|-------:|-------------|--------------|---------|--------:|--------|--------------|--------:|-----------------|------:|-------------|",
    ]

    # Classify into Flagship Big/P-cores vs Mid/Little/E/Embedded cores
    big_keys, other_keys = [], []
    for uid, m in sorted(reconciled_cpu.items()):
        dec = m.get("decode_width", {}).get("value")
        rob = m.get("rob_entries", {}).get("value")
        is_big = (
            any(tok in uid for tok in ("vortex", "lightning", "firestorm", "avalanche", "everest", "a17pro_p", "m3_p", "m4_p", "a18_p", "a19_p", "a20_p", "oryon", "zen", "redwood", "lion", "cortex_x", "c1_ultra", "c1_premium", "c2_ultra", "neoverse"))
            or (isinstance(dec, (int, float)) and dec >= 6)
            or (isinstance(rob, (int, float)) and rob >= 250)
        )
        if is_big and "little" not in uid and not uid.endswith("_e") and "skymont" not in uid and "crestmont" not in uid:
            big_keys.append(uid)
        else:
            other_keys.append(uid)

    big_keys.sort(key=lambda u: (-(reconciled_cpu[u].get("rob_entries", {}).get("value") or 0), -(reconciled_cpu[u].get("decode_width", {}).get("value") or 0), u))
    other_keys.sort(key=lambda u: (-(reconciled_cpu[u].get("rob_entries", {}).get("value") or 0), -(reconciled_cpu[u].get("decode_width", {}).get("value") or 0), u))

    lines = [
        "# View 2: CPU Microarchitecture Side-by-Side Comparison (CPU 核心微架構橫向對比)",
        "",
        "[逐晶片與核心群組](09_cpu_clusters.md) · [欄位證據與晶片特例](10_cpu_evidence.md) · [完整 CSV](csv/cpu_clusters.csv)", "",
        f"共收錄 **{len(reconciled_cpu)} 種獨立 CPU 核心微架構**。欄位標記 `⚠️N` 代表該核心有 N 項參數在不同來源間存在口徑或數值差異（詳見 [step3_reconciliation_and_conflicts.md](../audit/step3_reconciliation_and_conflicts.md)）。",
        "",
        "## 2.1 High-Performance / Prime / P-Cores (大核 / 效能核，依 ROB 降冪排列)",
        "",
        *header,
        *[row_for(u, reconciled_cpu[u]) for u in big_keys],
        "",
        "## 2.2 Mid-Tier, Efficiency (E-Core), Little & Control Cores (中核 / 效能效率核 / 小核 / 控制核)",
        "",
        *header,
        *[row_for(u, reconciled_cpu[u]) for u in other_keys],
    ]
    return "\n".join(lines) + "\n"


def build_view_03(reconciled_gpu: dict[str, dict], chips: list[dict], derived_map: dict[str, dict]) -> str:
    lines = [
        "# View 3: GPU Microarchitecture & Chip Comparison (GPU 微架構與繪圖晶片對比)",
        "",
        "## 3.1 GPU Architecture Templates (Per-SM / CU / Xe-Core / Shader Core)",
        "",
        "| GPU uArch | Arch Name | Unit Type | FP32 ALUs/Unit | Warp/Wave | Schedulers/Unit | RegFile (KB/Unit) | L1+Shared (KB/Unit) | Matrix/Tensor/Unit | RT/Unit | Max Threads/Unit | Sources |",
        "|-----------|-----------|-----------|---------------:|----------:|----------------:|------------------:|--------------------:|-------------------:|--------:|-----------------:|---------|",
    ]
    for guid, m in sorted(reconciled_gpu.items()):
        v = lambda k: m[k]["value"] if k in m else None
        srcs = sorted({s for mv in m.values() for s in mv["all_source_ids"]})
        lines.append(
            f"| `{guid}` | {fmt(v('gpu_arch_name'))} | {fmt(v('compute_unit_type'))} | {fmt(v('simd_width_per_cu'))} | {fmt(v('warp_wave_size'))} | {fmt(v('schedulers_per_cu'))} | {fmt(v('register_file_kb_per_cu'))} | {fmt(v('l1_shared_kb_per_cu'))} | {fmt(v('tensor_matrix_units_per_cu'))} | {fmt(v('rt_units_per_cu'))} | {fmt(v('max_threads_per_cu'))} | {', '.join(f'`{s}`' for s in srcs[:3])} |"
        )

    lines += [
        "",
        "## 3.2 Discrete, Datacenter, Console & High-End Integrated GPU Chips",
        "",
        "| Vendor | Chip | Node | Year | Die (mm²) | GPU uArch | Compute Units (Enabled / Full) | Total FP32 Cores | GPU L2 (MB) | Infinity/MALL (MB) | Memory Bus & Type | Measured SM/Core Area (mm²) |",
        "|--------|------|------|-----:|----------:|-----------|-------------------------------:|-----------------:|------------:|-------------------:|-------------------|----------------------------:|",
    ]
    gpu_chips = [c for c in chips if c.get("gpu") and (c["chip_role"] in ("discrete_gpu", "datacenter_gpu", "gpu_tile", "console_soc", "ai_superchip", "automotive_ai_soc", "mobile_apu") or (c["gpu"].get("compute_units") and c["gpu"]["compute_units"] >= 6))]
    gpu_chips.sort(key=lambda c: (c["maker"], -(c["release_year"] or 0), c["chip_id"]))
    for c in gpu_chips:
        g = c["gpu"]
        d = derived_map[c["chip_id"]]
        cu_s = fmt(g.get("compute_units"))
        if g.get("full_die_compute_units") and g.get("full_die_compute_units") != g.get("compute_units"):
            cu_s = f"{cu_s} / {g['full_die_compute_units']}"
        if g.get("compute_unit_label"):
            cu_s = f"{cu_s} {g['compute_unit_label']}"
        mem = c.get("memory") or {}
        mem_s = f"{fmt(mem.get('bus_width_bits'), '-bit')} {fmt(mem.get('type'))}".strip() if (mem.get("bus_width_bits") or mem.get("type")) else "—"
        lines.append(
            f"| {c['maker']} | **{c['title']}** | {fmt(c['process_node'])} | {fmt(c['release_year'])} | {fmt(c['die_area_mm2'])} | `{fmt(g.get('uarch_id'))}` | {cu_s} | {fmt(g.get('fp32_cores_total'))} | {fmt(g.get('l2_cache_mb'))} | {fmt(d['mall_or_infinity_cache_mb'])} | {mem_s} | {fmt(d['measured_gpu_unit_area_mm2'])} |"
        )
    return "\n".join(lines) + "\n"


def build_view_04(analysis: dict) -> str:
    lineage_titles = {
        "apple_a_series": "Apple A-Series Mobile SoCs (A12 → A20 Pro)",
        "apple_m_series": "Apple M-Series Client SoCs (M1 → M4)",
        "qualcomm_sd8_flagship": "Qualcomm Snapdragon 8 Flagship Series (855 → 8 Elite Extreme Gen 6)",
        "qualcomm_sd7_midrange": "Qualcomm Snapdragon 7 / 8s Mid-High Series",
        "qualcomm_pc_arm": "Qualcomm Arm PC Series (SDM1000 → 8cx → X Elite)",
        "mediatek_dimensity_flagship": "MediaTek Dimensity Flagship Series (9000 → 9600 Pro)",
        "hisilicon_kirin": "HiSilicon Kirin Series (980 → 9000)",
        "xiaomi_xring": "Xiaomi Xring Flagship Series (O1 → O3)",
        "amd_zen_ccd": "AMD Desktop / Workstation Zen CCDs (Zen 4 → Zen 5)",
        "amd_mobile_apu": "AMD Mobile APUs (Cezanne → Rembrandt-R → Phoenix → Strix Point / Halo)",
        "amd_console_soc": "AMD Custom Console SoCs (Xbox Series S / X)",
        "amd_rdna_gpu": "AMD Discrete RDNA GPUs (Navi10 → Navi21)",
        "intel_client_compute_tile": "Intel Client Compute Tiles (Meteor Lake → Lunar Lake → Arrow Lake-S)",
        "intel_client_gpu_and_discrete": "Intel Xe GPUs (Arc DG2-128 → Meteor/Arrow GPU Tile)",
        "nvidia_gaming_gpu": "NVIDIA Gaming / Consumer GPUs (GP102 → TU102 → GA102 → AD10x → GB202)",
        "nvidia_datacenter_ai": "NVIDIA Datacenter, AI Workstation & Auto SoCs (GA100 / Orin X / Thor / GB10)",
        "nvidia_interconnect": "NVIDIA NVSwitch Interconnect Fabrics (LR10)",
        "ampere_server": "Ampere Cloud-Native Arm Server CPUs (Altra 80C)",
        "automotive_ai_custom": "Custom Automotive AI SoCs (Li Auto M100-Ultra)",
        "qualcomm_automotive": "Qualcomm Automotive Ride/Cockpit Elite SoCs (QAM8797)",
        "qualcomm_xr_wearable": "Qualcomm XR & Wearable SoCs (XR2 Gen 2 / W5+ Gen 1)",
        "qualcomm_5g_modems": "Qualcomm Discrete 5G Baseband Modems (SDX55M → SDX65M → SDX70M)",
        "apple_connectivity": "Apple Custom Modem, RF & Wireless Connectivity Dies (C1 / C1 RF / N1 / PMIC)",
        "hisilicon_kirin_midrange": "HiSilicon Kirin Midrange Series (810 / 815 ES / 820 / 985)",
        "mediatek_dimensity_midrange": "MediaTek Dimensity Midrange Series (8200)",
        "mediatek_smart_tv": "MediaTek B2B Smart TV & Display Scaler SoCs (MT9802)",
        "intel_client_support_tiles": "Intel Client Foveros Support Tiles (SoC / IO / Platform / Base Tiles)",
        "xilinx_versal_fpga": "AMD/Xilinx Versal Adaptive SoC / AI Engine FPGA (VC1902)",
    }

    lines = [
        "# View 4: Generational Evolution by Architecture Lineage (各廠世代演進視角)",
        "",
        "按時間軸追蹤各產品線在製程微縮、Decode Width、ROB 深度與快取容量上的世代演進與增幅。",
        "",
    ]
    lin_map = analysis["lineage_evolution"]
    ordered_lineages = list(lineage_titles.keys()) + [k for k in sorted(lin_map.keys()) if k not in lineage_titles]
    for lin in ordered_lineages:
        if lin not in lin_map:
            continue
        rows = lin_map[lin]
        title = lineage_titles.get(lin, lin)
        lines += [
            f"## {title} (`{lin}`)",
            "",
            "| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |",
            "|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|",
        ]
        for r in rows:
            arch = f"`{r['primary_cpu_uarch']}`" if r["primary_cpu_uarch"] else f"`{fmt(r['gpu_uarch_id'])}`"
            dec_s = f"{fmt(r['primary_decode_width'])}" + (f" ({fmt_delta(r['decode_delta_vs_prev_pct'])})" if r["decode_delta_vs_prev_pct"] is not None else "")
            rob_s = f"{fmt(r['primary_rob_entries'])}" + (f" ({fmt_delta(r['rob_delta_vs_prev_pct'])})" if r["rob_delta_vs_prev_pct"] is not None else "")
            lines.append(
                f"| {fmt(r['release_year'])} | **{r['title']}** | {fmt(r['process_node'])} | {fmt(r['die_area_mm2'])} | {arch} | {dec_s} | {rob_s} | {fmt(r['rob_to_decode_ratio'])} | {fmt(r['total_l2_mb'])} | {fmt(r['l3_cache_mb'])} | {fmt(r['slc_cache_mb'])} |"
            )
        lines.append("")
    return "\n".join(lines) + "\n"


def build_view_05(analysis: dict, reports: dict) -> str:
    lines = [
        "# View 5: Process Node Scaling & Physical Area Efficiency (製程節點 × 面積 × 微架構密度)",
        "",
        "結合原始 Kurnal 物理量測（裸片面積、核心面積、SM 面積、SRAM 密度參考）與補全後的微架構參數，檢視 TSMC N7 → N5 → N4 → N3 → N2/N2P 的結構密度演進。",
        "",
        "## 5.1 TSMC Node Aggregate Scaling (98 Die-Shot Chips)",
        "",
        "| Process Node | Chips | Median Die Area (mm²) | Mean Die Area (mm²) | Median Decode | Max Decode | Median ROB | Max ROB | Median Total CPU Cache (MB) |",
        "|--------------|------:|----------------------:|--------------------:|--------------:|-----------:|-----------:|--------:|----------------------------:|",
    ]
    for ns in analysis["process_node_stats"]:
        lines.append(
            f"| **{ns['process_node']}** | {ns['chip_count']} | {fmt(ns['median_die_area_mm2'])} | {fmt(ns['mean_die_area_mm2'])} | {fmt(ns['median_decode_width'])} | {fmt(ns['max_decode_width'])} | {fmt(ns['median_rob_entries'])} | {fmt(ns['max_rob_entries'])} | {fmt(ns['median_cpu_cache_mb'])} |"
        )

    lines += [
        "",
        "## 5.2 Physical Core Microarchitecture Density (`ROB / mm²` & `Decode / mm²`)",
        "",
        "僅針對具備 Kurnal 實測單核面積（Die Analysis 或免費 PDF 報告）的晶片計算物理效率指標，並標明該面積是否含 L2。",
        "",
        "| Chip | Node | Primary Core | ROB | Decode | Measured Core Area (mm²) | ROB / mm² | Decode / mm² | Area Measurement Basis |",
        "|------|------|--------------|----:|-------:|-------------------------:|----------:|-------------:|------------------------|",
    ]
    eff = [d for d in analysis["derived_chips"] if d["measured_primary_core_area_mm2"] is not None]
    eff.sort(key=lambda x: (-(x["rob_per_mm2_core"] or 0), x["measured_primary_core_area_mm2"]))
    for d in eff:
        lines.append(
            f"| **{d['title']}** | {fmt(d['process_node'])} | `{fmt(d['primary_cpu_uarch'])}` | {fmt(d['primary_rob_entries'])} | {fmt(d['primary_decode_width'])} | {fmt(d['measured_primary_core_area_mm2'])} | **{fmt(d['rob_per_mm2_core'])}** | {fmt(d['decode_per_mm2_core'])} | {d['measured_core_area_source']} |"
        )

    sec_cores = analysis.get("secondary_core_areas") or []
    if sec_cores:
        lines += [
            "",
            "## 5.2b Secondary / Mid / Efficiency Core Physical Area Measurements (strict role-aligned)",
            "",
            "中核 / 效率核的實測面積獨立列示，**絕不與大核/超大核 ROB 混算**（例如 SM8850 的 Kurnal die_analysis 僅標註 Oryon M-Core 1.00 mm²，因此列於本表而非 Prime Core 表）。",
            "",
            "| Chip | Node | Core Label | Matched uArch | ROB | Decode | Measured Area (mm²) | ROB / mm² | Decode / mm² | Area Measurement Basis |",
            "|------|------|------------|---------------|----:|-------:|--------------------:|----------:|-------------:|------------------------|",
        ]
        sec_sorted = sorted(sec_cores, key=lambda x: (-(x["rob_per_mm2"] or 0), x["area_mm2"]))
        for sc in sec_sorted:
            lines.append(
                f"| **{sc['title']}** | {fmt(sc['process_node'])} | {fmt(sc['label'])} | `{fmt(sc['uarch_id'])}` | {fmt(sc['rob_entries'])} | {fmt(sc['decode_width'])} | {fmt(sc['area_mm2'])} | **{fmt(sc['rob_per_mm2'])}** | {fmt(sc['decode_per_mm2'])} | {sc['source']} |"
            )

    lines += [
        "",
        "## 5.3 On-Die CPU Cache Density Ranking (MB per 100 mm² Gross Die Area)",
        "",
        "| Rank | Chip | Node | Die (mm²) | Total CPU Cache (MB) | Cache / 100 mm² | L2 (MB) | L3 (MB) | SLC (MB) |",
        "|-----:|------|------|----------:|---------------------:|----------------:|--------:|--------:|---------:|",
    ]
    ranked_cache = [d for d in analysis["derived_chips"] if d["cache_density_mb_per_100mm2"] is not None]
    ranked_cache.sort(key=lambda x: -x["cache_density_mb_per_100mm2"])
    for idx, d in enumerate(ranked_cache[:30], 1):
        lines.append(
            f"| {idx} | **{d['title']}** | {fmt(d['process_node'])} | {fmt(d['die_area_mm2'])} | {fmt(d['total_on_die_cpu_cache_mb'])} | **{fmt(d['cache_density_mb_per_100mm2'])}** | {fmt(d['total_l2_mb'])} | {fmt(d['l3_cache_mb'])} | {fmt(d['slc_cache_mb'])} |"
        )

    lines += [
        "",
        "## 5.4 Reference TSMC SRAM Density Benchmarks (from untouched Kurnal Reference Data)",
        "",
        "| Process | Provider | Library | Macro Density (Mbit/mm²) | Bitcell (µm²/bit) | Source |",
        "|---------|----------|---------|-------------------------:|------------------:|--------|",
    ]
    for s in reports["process_reference_densities"]["tsmc_sram_nodes"]:
        if s.get("density"):
            lines.append(
                f"| `{s['process']}` | {s['ipProvider']} | {s['libType']} | {s['density']} | {s['bitcell']} | {s['source']} |"
            )

    return "\n".join(lines) + "\n"


def build_view_06(chips: list[dict], derived_map: dict[str, dict]) -> str:
    groups = [
        ("Mobile Flagship & Midrange SoCs", {"mobile_soc"}),
        ("Client Arm SoCs, Desktop CCDs & Mobile APUs", {"client_arm_soc", "client_cpu_apu", "client_cpu_package"}),
        ("Client Multi-Tile Breakdown (Intel & AMD Tiles)", {"client_cpu_tile"}),
        ("Discrete, Datacenter & Workstation GPUs / Superchips", {"discrete_gpu", "datacenter_gpu", "ai_workstation_superchip"}),
        ("Automotive & Edge AI SoCs", {"automotive_ai_soc"}),
        ("Server CPU, FPGA/AI SoC, Console SoCs & Specialized Chips (Modems, Switches, Wireless, XR, Wearable, TV)", {
            "server_cpu", "fpga_ai_soc", "console_soc", "modem", "modem_rf", "wireless_connectivity",
            "interconnect_switch", "xr_soc", "wearable_soc", "smart_tv_soc", "pmic",
        }),
    ]
    lines = [
        "# View 6: Domain & Workload Category Comparisons (依應用領域分類對比)",
        "",
        "將同類應用場景的晶片放在同一視角比較，並完整呈現非 CPU/GPU 專用晶片（Modem、NVSwitch、FPGA、IO/Base Tile、車用 AI SoC）的專屬微架構參數。",
        "",
    ]
    for gtitle, doms in groups:
        sub = [c for c in chips if c["domain"] in doms]
        sub.sort(key=lambda c: (-(c["release_year"] or 0), c["maker"], c["chip_id"]))
        lines += [f"## {gtitle} ({len(sub)} 顆)", ""]
        if doms & {"modem", "modem_rf", "wireless_connectivity", "interconnect_switch", "fpga_ai_soc", "client_cpu_tile", "pmic"}:
            lines += [
                "| Vendor | Chip | Domain | Node | Year | Die (mm²) | Primary CPU / GPU | Specialized Architecture Highlights |",
                "|--------|------|--------|------|-----:|----------:|-------------------|-------------------------------------|",
            ]
            for c in sub:
                d = derived_map[c["chip_id"]]
                arch = cluster_summary(c) if c.get("cpu_clusters") else (f"`{c['gpu']['uarch_id']}`" if (c.get("gpu") and c["gpu"].get("uarch_id")) else "—")
                sp = c.get("special_specs") or {}
                sp_s = "; ".join(f"**{k}**: {v}" for k, v in list(sp.items())[:5]) if sp else (c.get("mapping_notes") or "—")
                lines.append(
                    f"| {c['maker']} | **{c['title']}** | `{c['domain']}` | {fmt(c['process_node'])} | {fmt(c['release_year'])} | {fmt(c['die_area_mm2'])} | {arch} | {sp_s} |"
                )
        else:
            lines += [
                "| Vendor | Chip | Node | Year | Die (mm²) | Cores / Topology | Decode | ROB | L2+L3+SLC (MB) | GPU / NPU | Memory |",
                "|--------|------|------|-----:|----------:|------------------|-------:|----:|---------------:|-----------|--------|",
            ]
            for c in sub:
                d = derived_map[c["chip_id"]]
                gpu_npu = []
                if c.get("gpu") and c["gpu"].get("marketing_name"):
                    gpu_npu.append(c["gpu"]["marketing_name"])
                if c.get("npu_ai") and c["npu_ai"].get("name"):
                    tops = f" ({c['npu_ai']['tops_peak']} TOPS)" if c["npu_ai"].get("tops_peak") else ""
                    gpu_npu.append(f"{c['npu_ai']['name']}{tops}")
                mem = c.get("memory") or {}
                mem_s = f"{fmt(mem.get('type'))} {fmt(mem.get('bus_width_bits'), 'b')}".strip() if (mem.get("type") or mem.get("bus_width_bits")) else "—"
                lines.append(
                    f"| {c['maker']} | **{c['title']}** | {fmt(c['process_node'])} | {fmt(c['release_year'])} | {fmt(c['die_area_mm2'])} | {cluster_summary(c)} | {fmt(d['primary_decode_width'])} | {fmt(d['primary_rob_entries'])} | {fmt(d['total_on_die_cpu_cache_mb'])} | {' / '.join(gpu_npu) or '—'} | {mem_s} |"
                )
        lines.append("")
    return "\n".join(lines) + "\n"


def build_view_07(chips: list[dict], derived_map: dict[str, dict]) -> str:
    lines = [
        "# View 7: Cache & Memory Hierarchy Comparison (快取與記憶體階層專題對比)",
        "",
        "專注對比各晶片的 L1I / L1D、L2（Private vs Shared Cluster）、L3、SLC / Infinity / MALL Cache 以及外部記憶體匯流排與頻寬。",
        "",
        "| Vendor | Chip | Year | Primary L1I/L1D (KB) | Total L1 (KB) | Per-Cluster L2 Topology | Total L2 (MB) | L3 (MB) | SLC / MALL (MB) | Memory Type | Bus (bit) | Bandwidth (GB/s) |",
        "|--------|------|-----:|----------------------|--------------:|-------------------------|--------------:|--------:|----------------:|-------------|----------:|-----------------:|",
    ]
    ordered = sorted(chips, key=lambda c: (-(derived_map[c["chip_id"]]["total_on_die_cpu_cache_mb"] or 0), c["maker"], c["chip_id"]))
    for c in ordered:
        d = derived_map[c["chip_id"]]
        if not c.get("cpu_clusters") and not (c.get("gpu") and c["gpu"].get("l2_cache_mb")) and not c.get("memory"):
            continue
        l1 = f"{fmt(d['primary_l1i_kb'])}/{fmt(d['primary_l1d_kb'])}" if (d["primary_l1i_kb"] or d["primary_l1d_kb"]) else "—"
        l2_parts = []
        for cl in c.get("cpu_clusters") or []:
            if cl.get("l2_cache_kb_shared_cluster") is not None:
                l2_parts.append(f"{cl['cluster_role']}: {cl['l2_cache_kb_shared_cluster']/1024:.2g}MB shared")
            elif cl.get("l2_cache_kb_per_core") is not None:
                v = cl["l2_cache_kb_per_core"]
                vs = f"{v/1024:.2g}MB" if v >= 1024 else f"{int(v)}KB"
                l2_parts.append(f"{cl['core_count']}×{vs}")
        slc_mall = []
        if d["slc_cache_mb"]:
            slc_mall.append(f"SLC {fmt(d['slc_cache_mb'])}")
        if d["mall_or_infinity_cache_mb"]:
            slc_mall.append(f"IC/MALL {fmt(d['mall_or_infinity_cache_mb'])}")
        if not slc_mall and d["gpu_l2_mb"] and not c.get("cpu_clusters"):
            slc_mall.append(f"GPU L2 {fmt(d['gpu_l2_mb'])}")
        mem = c.get("memory") or {}
        lines.append(
            f"| {c['maker']} | **{c['title']}** | {fmt(c['release_year'])} | {l1} | {fmt(d['total_l1_kb'])} | {'; '.join(l2_parts) or '—'} | {fmt(d['total_l2_mb'])} | {fmt(d['l3_cache_mb'])} | {', '.join(slc_mall) or '—'} | {fmt(mem.get('type'))} | {fmt(mem.get('bus_width_bits'))} | {fmt(mem.get('bandwidth_gb_s'))} |"
        )
    return "\n".join(lines) + "\n"


def build_view_08(ledger: dict, uarchs: dict, analysis: dict, chips: list[dict], derived_map: dict[str, dict]) -> str:
    s = ledger["summary"]
    a = analysis["summary"]
    lines = [
        "# View 8: Data Coverage, Confidence & Provenance Audit (資料覆蓋率、可信度與來源稽核)",
        "",
        "本視角提供完整透明的資料可信度檢查：哪些參數來自官方手冊、哪些來自微基準量測、哪些新晶片（如 2026 年剛發表晶片）的內部 ROB 尚未公開（誠實標註為未公開而非臆測），以及每份獨立來源的檔案位置。",
        "",
        "## 8.1 Overall Pipeline Metrics",
        "",
        f"- **Independent Source Files (1 file = 1 source)**: `{s['total_independent_sources']}`",
        f"- **Atomic Claims Extracted & Validated**: `{s['total_atomic_claims']}`",
        f"- **Total Chips Covered**: `{a['total_chips_analyzed']}` (`{a['dieshot_chips']}` TSMC dieshots + `{a['report_only_chips']}` report-only chips)",
        f"- **CPU Chips with Decode Width**: `{a['cpu_chips_with_decode_width']} / {a['chips_with_cpu_uarch']}`",
        f"- **CPU Chips with ROB Entries**: `{a['cpu_chips_with_rob_entries']} / {a['chips_with_cpu_uarch']}`",
        f"- **Mean Applicable Completeness**: `{a['mean_completeness_pct']}%`",
        f"- **Multi-Source Conflicts Preserved & Logged**: `{uarchs['counts']['total_conflicts']}`",
        "",
        "## 8.2 Source Trust Tier Distribution",
        "",
        "| Tier | Description | Independent Source Files |",
        "|------|-------------|-------------------------:|",
        f"| `tier1_official` | Official vendor specs, Arm TRMs, AMD SOG, Intel Opt Manual / Hot Chips, NVIDIA Whitepapers | {s['sources_by_tier'].get('tier1_official', 0)} |",
        f"| `tier2_microbenchmark_re` | Rigorous microbenchmarks & physical die teardowns (Chips and Cheese, Dougall Johnson, AnandTech, Kurnal Insights, Geekerwan) | {s['sources_by_tier'].get('tier2_microbenchmark_re', 0)} |",
        f"| `tier3_tech_reference` | Technical references (WikiChip, TechPowerUp, Notebookcheck, Wikipedia verified summaries) | {s['sources_by_tier'].get('tier3_tech_reference', 0)} |",
        f"| `tier4_prerelease_leak` | Pre-release / early architectural disclosures where official deep-dives are not yet published | {s['sources_by_tier'].get('tier4_prerelease_leak', 0)} |",
        "",
        "## 8.3 Explicitly Undisclosed / Pending Internal OoO Parameters (Transparent Gap List)",
        "",
        "以下 CPU 晶片或核心由於屬最新世代（如 2026 晶片）或廠商未公開且尚無公開微基準量測，我們刻意保留 `ROB` 或 `Decode Width` 為未公開 (`—`)，絕不捏造數值：",
        "",
        "| Chip | Year | Primary CPU uArch | Decode Width | ROB | Highest Source Tier | Notes |",
        "|------|-----:|-------------------|-------------:|----:|---------------------|-------|",
    ]
    gaps = [d for d in analysis["derived_chips"] if d["primary_cpu_uarch"] and (d["primary_rob_entries"] is None or d["primary_decode_width"] is None)]
    if not gaps:
        lines.append("| _None — all CPU chips have both Decode Width and ROB populated._ | | | | | | |")
    else:
        for d in sorted(gaps, key=lambda x: (-(x["release_year"] or 0), x["chip_id"])):
            c = next(x for x in chips if x["chip_id"] == d["chip_id"])
            lines.append(
                f"| **{d['title']}** | {fmt(d['release_year'])} | `{d['primary_cpu_uarch']}` | {fmt(d['primary_decode_width'])} | {fmt(d['primary_rob_entries'])} | `{fmt(d['highest_source_tier'])}` | {c.get('mapping_notes') or 'Internal OoO size not publicly disclosed/measured yet'} |"
            )

    lines += [
        "",
        "## 8.4 How to Audit Every Step Yourself",
        "",
        "1. **Step 0 (Immutability)**: [step0_immutability_report.md](../audit/step0_immutability_report.md) — SHA-256 verification of all 177 untouched original files.",
        "2. **Step 1 (Inventory)**: [step1_inventory_report.md](../audit/step1_inventory_report.md) — Read-only extraction of 98 dieshot + 8 report-only chips.",
        "3. **Step 2 (Independent Sources)**: [step2_source_registry.md](../audit/step2_source_registry.md) — Every standalone source JSON file under `uarch_db/sources/`.",
        "4. **Step 3 (Reconciliation & Conflicts)**: [step3_reconciliation_and_conflicts.md](../audit/step3_reconciliation_and_conflicts.md) — Deterministic arbitration rules and every dissenting claim.",
        "5. **Step 4 (Derived Math & Validation)**: [step4_validation_and_derived_math.md](../audit/step4_validation_and_derived_math.md) — Exact formulas and automated numerical sanity checks.",
        "6. **Re-run Everything**: `python3 uarch_db/pipeline/run_all.py`",
    ]
    return "\n".join(lines) + "\n"


def build_dashboard_html(ledger: dict, uarchs: dict, chips: list[dict], analysis: dict) -> str:
    # Embed compact JSON bundle for 100% offline interactive exploration
    bundle = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {
            **analysis["summary"],
            "total_sources": ledger["summary"]["total_independent_sources"],
            "total_claims": ledger["summary"]["total_atomic_claims"],
            "total_conflicts": uarchs["counts"]["total_conflicts"],
            "cpu_uarch_count": uarchs["counts"]["cpu_uarchs"],
            "gpu_uarch_count": uarchs["counts"]["gpu_uarchs"],
        },
        "derived_chips": analysis["derived_chips"],
        "chips_detail": {
            c["chip_id"]: {
                "cpu_clusters": c["cpu_clusters"],
                "cache_hierarchy": c["cache_hierarchy"],
                "gpu": c["gpu"],
                "npu_ai": c["npu_ai"],
                "memory": c["memory"],
                "special_specs": c["special_specs"],
                "mapping_notes": c["mapping_notes"],
                "mapping_file": c["mapping_file"],
                "all_provenance_source_ids": c["all_provenance_source_ids"],
                "chip_level_claims": c["chip_level_claims"],
            }
            for c in chips
        },
        "cpu_dictionary": METRICS,
        "cpu_uarchs": uarchs["reconciled"]["cpu_uarch"],
        "gpu_uarchs": uarchs["reconciled"]["gpu_uarch"],
        "conflicts": uarchs["conflicts"],
        "sources": ledger["sources"],
        "process_node_stats": analysis["process_node_stats"],
        "secondary_core_areas": analysis.get("secondary_core_areas", []),
        "lineage_evolution": analysis["lineage_evolution"],
    }
    json_blob = json.dumps(bundle, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>IP-Seedbank Microarchitecture Multi-View Explorer</title>
<style>
  :root {{
    --bg: #0b1020; --panel: #131a2e; --panel2: #1a2340; --border: #2a365c;
    --text: #e6ecff; --muted: #9aa8cc; --accent: #60a5fa; --accent2: #34d399;
    --warn: #fbbf24; --danger: #f87171;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--text); line-height: 1.45; }}
  header {{ padding: 20px 28px; border-bottom: 1px solid var(--border); background: linear-gradient(135deg, #0f172a, #172038); }}
  header h1 {{ margin: 0 0 6px; font-size: 22px; }}
  header p {{ margin: 0; color: var(--muted); font-size: 13px; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(155px, 1fr)); gap: 12px; padding: 16px 28px; }}
  .kpi {{ background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 12px 14px; }}
  .kpi .v {{ font-size: 22px; font-weight: 700; color: var(--accent); }}
  .kpi .l {{ font-size: 12px; color: var(--muted); margin-top: 2px; }}
  nav.tabs {{ display: flex; flex-wrap: wrap; gap: 6px; padding: 0 28px 14px; border-bottom: 1px solid var(--border); }}
  nav.tabs button {{ background: var(--panel); color: var(--text); border: 1px solid var(--border); border-radius: 8px; padding: 8px 14px; cursor: pointer; font-size: 13px; font-weight: 600; }}
  nav.tabs button.active {{ background: var(--accent); color: #071126; border-color: var(--accent); }}
  main {{ padding: 18px 28px 60px; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 14px; align-items: center; }}
  #clusterTable button {{ background:transparent; border:0; font:inherit; }}
  .controls input, .controls select {{ background: var(--panel); color: var(--text); border: 1px solid var(--border); border-radius: 6px; padding: 7px 10px; font-size: 13px; }}
  .table-wrap {{ overflow-x: auto; border: 1px solid var(--border); border-radius: 10px; background: var(--panel); }}
  table {{ width: 100%; border-collapse: collapse; font-size: 12.5px; }}
  th, td {{ padding: 8px 10px; border-bottom: 1px solid #1f2a4a; text-align: left; white-space: nowrap; }}
  th {{ background: var(--panel2); position: sticky; top: 0; cursor: pointer; user-select: none; color: #cbd5f5; }}
  th:hover {{ color: var(--accent); }}
  tr:hover td {{ background: #182240; }}
  .clickable {{ cursor: pointer; color: var(--accent); text-decoration: underline dotted; }}
  .badge {{ display: inline-block; padding: 2px 7px; border-radius: 999px; font-size: 11px; font-weight: 600; }}
  .t1 {{ background: rgba(52,211,153,0.18); color: #6ee7b7; }}
  .t2 {{ background: rgba(96,165,250,0.18); color: #93c5fd; }}
  .t3 {{ background: rgba(251,191,36,0.18); color: #fcd34d; }}
  .t4 {{ background: rgba(248,113,113,0.18); color: #fca5a5; }}
  .chart-card {{ background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 16px; margin-bottom: 18px; }}
  .chart-card h3 {{ margin: 0 0 10px; font-size: 15px; }}
  .modal-bg {{ display: none; position: fixed; inset: 0; background: rgba(3,7,18,0.78); z-index: 99; align-items: center; justify-content: center; padding: 20px; }}
  .modal-bg.open {{ display: flex; }}
  .modal {{ background: var(--panel); border: 1px solid var(--border); border-radius: 12px; max-width: 960px; width: 100%; max-height: 86vh; overflow-y: auto; padding: 20px 24px; }}
  .modal h2 {{ margin: 0 0 10px; font-size: 18px; }}
  .close-btn {{ float: right; background: var(--panel2); color: var(--text); border: 1px solid var(--border); border-radius: 6px; padding: 4px 10px; cursor: pointer; }}
  .claim-card {{ background: var(--panel2); border-left: 3px solid var(--accent); padding: 8px 12px; margin: 6px 0; border-radius: 6px; font-size: 12px; }}
  .claim-card.conflict {{ border-left-color: var(--warn); }}
  a {{ color: var(--accent); }}
  code {{ background: rgba(255,255,255,0.06); padding: 1px 5px; border-radius: 4px; font-size: 11.5px; }}
</style>
</head>
<body>
<header>
  <h1>IP-Seedbank — Auditable Microarchitecture Multi-View Explorer</h1>
  <p>Original Kurnal data untouched (SHA-256 verified) · Every source stored independently · Click any Chip or uArch row to inspect exact provenance &amp; conflicts</p>
</header>
<div class="kpi-grid" id="kpis"></div>
<nav class="tabs" id="tabs"></nav>
<main id="app"></main>
<div class="modal-bg" id="modalBg" onclick="if(event.target===this) closeModal()">
  <div class="modal" id="modalContent"></div>
</div>
<script>
const DATA = {json_blob};
const TAB_DEFS = [
  ["master", "1. Master Matrix (106 Chips)"],
  ["clusters", "逐晶片 CPU / TLB"],
  ["cpu", "2. CPU uArch Compare"],
  ["gpu", "3. GPU uArch Compare"],
  ["lineage", "4. Generational Evolution"],
  ["node", "5. Node & Area Efficiency"],
  ["cache", "6. Cache & Memory"],
  ["audit", "7. Sources & Conflicts Audit"]
];
let currentTab = "master";
let sortCol = "release_year", sortAsc = false;

function tierBadge(t) {{
  if (!t) return "—";
  const cls = t.startsWith("tier1") ? "t1" : t.startsWith("tier2") ? "t2" : t.startsWith("tier3") ? "t3" : "t4";
  return `<span class="badge ${{cls}}">${{t.replace("tier","T").replace("_"," ")}}</span>`;
}}
function esc(s) {{ return String(s ?? "—").replace(/[&<>"]/g, m => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[m])); }}

function renderKPIs() {{
  const s = DATA.summary;
  const items = [
    [s.total_chips_analyzed, `Tracked Chips (${{s.dieshot_chips}} dieshots + ${{s.report_only_chips}} reports)`],
    [s.cpu_uarch_count, "Distinct CPU Core uArchs"],
    [s.gpu_uarch_count, "Distinct GPU uArchs"],
    [s.total_sources, "Independent Source Files"],
    [s.total_claims, "Validated Atomic Claims"],
    [`${{s.cpu_chips_with_rob_entries}}/${{s.chips_with_cpu_uarch}}`, "CPU Chips w/ ROB (incl. estimates)"],
    [s.total_conflicts, "Logged Source Conflicts"],
    [`${{s.mean_completeness_pct}}%`, "Mean Applicable Coverage"]
  ];
  document.getElementById("kpis").innerHTML = items.map(([v,l]) => `<div class="kpi"><div class="v">${{v}}</div><div class="l">${{l}}</div></div>`).join("");
}}

function renderTabs() {{
  document.getElementById("tabs").innerHTML = TAB_DEFS.map(([id, label]) =>
    `<button class="${{id===currentTab?'active':''}}" onclick="switchTab('${{id}}')">${{label}}</button>`
  ).join("");
}}
function switchTab(id) {{ currentTab = id; renderTabs(); renderApp(); }}
function closeModal() {{ document.getElementById("modalBg").classList.remove("open"); }}

function openChipModal(cid) {{
  const d = DATA.derived_chips.find(x => x.chip_id === cid);
  const det = DATA.chips_detail[cid];
  let html = `<button class="close-btn" onclick="closeModal()">✕ Close</button>`;
  html += `<h2>${{esc(d.title)}} <code>${{esc(cid)}}</code></h2>`;
  html += `<p style="color:var(--muted);font-size:13px">${{esc(d.maker)}} · ${{esc(d.process_node)}} · ${{esc(d.release_year)}} · Die: ${{d.die_area_mm2 ?? '—'}} mm² · Mapping: <code>${{esc(det.mapping_file)}}</code></p>`;
  if (det.cpu_clusters && det.cpu_clusters.length) {{
    html += `<h3>CPU Clusters</h3><div class="table-wrap"><table><tr><th>Role</th><th>uArch</th><th>Cores</th><th>Clock</th><th>Decode</th><th>ROB</th><th>L1I/L1D</th><th>L2</th></tr>`;
    for (const cl of det.cpu_clusters) {{
      const u = cl.uarch_metrics || {{}};
      const l2 = cl.l2_cache_kb_shared_cluster ? (cl.l2_cache_kb_shared_cluster/1024)+"MB shared" : cl.l2_cache_kb_per_core ? cl.l2_cache_kb_per_core+"KB/core" : "—";
      html += `<tr><td>${{cl.cluster_role}}</td><td class="clickable" onclick="showCluster(${{clusterRows.findIndex(row=>row.cl===cl)}})">${{cl.uarch_id}}</td><td>${{cl.core_count}}</td><td>${{cl.max_clock_ghz ?? '—'}} GHz</td><td>${{u.decode_width ?? '—'}}</td><td><b>${{u.rob_entries ?? '—'}}</b></td><td>${{u.l1i_cache_kb ?? '—'}}/${{u.l1d_cache_kb ?? '—'}} KB</td><td>${{l2}}</td></tr>`;
    }}
    html += `</table></div>`;
  }}
  if (det.gpu) {{
    html += `<h3>GPU</h3><p><code>${{esc(det.gpu.uarch_id)}}</code> — ${{esc(det.gpu.marketing_name)}} · ${{det.gpu.compute_units ?? '—'}} ${{esc(det.gpu.compute_unit_label || '')}} · L2: ${{det.gpu.l2_cache_mb ?? '—'}} MB</p>`;
  }}
  if (det.special_specs) {{
    html += `<h3>Specialized Specs</h3><pre style="background:var(--panel2);padding:10px;border-radius:8px;overflow:auto;font-size:12px">${{esc(JSON.stringify(det.special_specs, null, 2))}}</pre>`;
  }}
  html += `<h3>Independent Provenance Sources (${{det.all_provenance_source_ids.length}})</h3>`;
  for (const sid of det.all_provenance_source_ids) {{
    const s = DATA.sources[sid];
    if (!s) continue;
    const link = s.url ? `<a href="${{esc(s.url)}}" target="_blank">${{esc(s.url)}}</a>` : `<code>${{esc(s.local_path)}}</code>`;
    html += `<div class="claim-card">${{tierBadge(s.source_tier)}} <b><code>${{sid}}</code></b> — ${{esc(s.title)}} (${{esc(s.publisher)}})<br/>File: <code>${{esc(s.file_path)}}</code> · Ref: ${{link}}</div>`;
  }}
  document.getElementById("modalContent").innerHTML = html;
  document.getElementById("modalBg").classList.add("open");
}}

function openUarchModal(kind, uid, cid, cl) {{
  const metrics = cl ? clusterMetrics(cid,cl) : kind === "cpu" ? DATA.cpu_uarchs[uid] : DATA.gpu_uarchs[uid];
  let html = `<button class="close-btn" onclick="closeModal()">✕ Close</button>`;
  html += `<h2>${{kind.toUpperCase()}} uArch: <code>${{esc(uid)}}</code></h2>`;
  if(cl){{
    const missing=Object.keys(DATA.cpu_dictionary).filter(k=>!(k in metrics));
    html+='<p>'+esc(cid)+' · '+esc(cl.cluster_role)+' × '+cl.core_count+' · '+esc(cl.l2_note||'')+'</p>';
    html+='<p>晶片特例 '+esc(cl.chip_override_metrics.join(', ')||'無')+'</p>';
    html+='<details><summary>未填或不適用 ('+missing.length+')</summary>'+esc(missing.join(', '))+'</details>';
  }}
  for (const [mname, m] of Object.entries(metrics || {{}})) {{
    const desc=kind==="cpu"?DATA.cpu_dictionary[mname]?.desc:"";
    if(desc) html+='<small>'+esc(desc)+'</small>';
    html += `<div class="claim-card ${{m.has_conflict ? 'conflict' : ''}}"><b>${{esc(mname)}}</b>: <span style="color:var(--accent2);font-weight:700">${{esc(m.value)}}</span> ${{esc(m.unit || '')}} ${{tierBadge(m.winning_tier)}} ${{m.has_conflict ? '<span class="badge t3">CONFLICT LOGGED</span>' : ''}}<ul style="margin:6px 0 0 18px;padding:0">`;
    for (const c of m.all_claims) {{
      const url=DATA.sources[c.source_id]?.url;
      const link=url && /^https?:/.test(url)?`<a target="_blank" rel="noopener noreferrer" href="${{esc(url)}}">${{url.includes("grounding-api-redirect")?"舊轉址":"原文"}}</a>`:"";
      html += `<li>${{link}} <code>${{esc(c.claim_uid)}}</code> ${{esc(c.confidence)}} (${{esc(c.source_tier)}}): <b>${{esc(c.value)}}</b> ${{c.qualifier ? '['+esc(c.qualifier)+']' : ''}} — <i>${{esc(c.evidence)}}</i></li>`;
    }}
    html += `</ul></div>`;
  }}
  document.getElementById("modalContent").innerHTML = html;
  document.getElementById("modalBg").classList.add("open");
}}

function renderScatterSVG(points, title, xLabel, yLabel) {{
  if (!points.length) return "";
  const W = 860, H = 310, padL = 58, padR = 24, padT = 20, padB = 42;
  const maxX = Math.max(...points.map(p => p.x)) * 1.1;
  const maxY = Math.max(...points.map(p => p.y)) * 1.1;
  const sx = x => padL + (x / maxX) * (W - padL - padR);
  const sy = y => H - padB - (y / maxY) * (H - padT - padB);
  const colors = {{"Apple":"#60a5fa","Qualcomm":"#34d399","AMD":"#f87171","Intel":"#818cf8","MediaTek":"#fbbf24","HUAWEI (HiSilicon)":"#f472b6","Xiaomi":"#2dd4bf","NVIDIA":"#a3e635"}};
  let dots = points.map(p => {{
    const col = colors[p.group] || "#cbd5e1";
    return `<g><circle cx="${{sx(p.x).toFixed(1)}}" cy="${{sy(p.y).toFixed(1)}}" r="5" fill="${{col}}" fill-opacity="0.85"><title>${{esc(p.label)}} (${{xLabel}}=${{p.x}}, ${{yLabel}}=${{p.y}})</title></circle><text x="${{(sx(p.x)+7).toFixed(1)}}" y="${{(sy(p.y)+3).toFixed(1)}}" fill="#9aa8cc" font-size="9.5">${{esc(p.short)}}</text></g>`;
  }}).join("");
  return `<div class="chart-card"><h3>${{title}}</h3><svg viewBox="0 0 ${{W}} ${{H}}" style="width:100%;max-height:320px"><line x1="${{padL}}" y1="${{H-padB}}" x2="${{W-padR}}" y2="${{H-padB}}" stroke="#334155"/><line x1="${{padL}}" y1="${{padT}}" x2="${{padL}}" y2="${{H-padB}}" stroke="#334155"/><text x="${{W/2}}" y="${{H-8}}" fill="#9aa8cc" font-size="11" text-anchor="middle">${{xLabel}}</text><text x="16" y="${{H/2}}" fill="#9aa8cc" font-size="11" text-anchor="middle" transform="rotate(-90 16 ${{H/2}})">${{yLabel}}</text>${{dots}}</svg></div>`;
}}

function renderMaster() {{
  const makers = [...new Set(DATA.derived_chips.map(d => d.maker))].sort();
  const nodes = [...new Set(DATA.derived_chips.map(d => d.process_node))].sort();
  const domains = [...new Set(DATA.derived_chips.map(d => d.domain))].sort();
  document.getElementById("app").innerHTML = `
    <div class="controls">
      <input id="q" placeholder="Search chip, uArch, vendor..." oninput="drawMasterRows()" style="min-width:220px" />
      <select id="fMaker" onchange="drawMasterRows()"><option value="">All Vendors</option>${{makers.map(m=>`<option>${{esc(m)}}</option>`).join("")}}</select>
      <select id="fNode" onchange="drawMasterRows()"><option value="">All Process Nodes</option>${{nodes.map(n=>`<option>${{esc(n)}}</option>`).join("")}}</select>
      <select id="fDom" onchange="drawMasterRows()"><option value="">All Domains</option>${{domains.map(d=>`<option>${{esc(d)}}</option>`).join("")}}</select>
      <span id="rowCount" style="color:var(--muted);font-size:12px"></span>
    </div>
    <div class="table-wrap"><table id="masterTbl"></table></div>`;
  drawMasterRows();
}}

function sortMaster(col) {{
  if (sortCol === col) sortAsc = !sortAsc; else {{ sortCol = col; sortAsc = false; }}
  drawMasterRows();
}}

function drawMasterRows() {{
  const q = (document.getElementById("q").value || "").toLowerCase();
  const fm = document.getElementById("fMaker").value;
  const fn = document.getElementById("fNode").value;
  const fd = document.getElementById("fDom").value;
  let rows = DATA.derived_chips.filter(d =>
    (!fm || d.maker === fm) && (!fn || d.process_node === fn) && (!fd || d.domain === fd) &&
    (!q || JSON.stringify(d).toLowerCase().includes(q))
  );
  rows.sort((a,b) => {{
    let va = a[sortCol], vb = b[sortCol];
    if (va == null) return 1; if (vb == null) return -1;
    if (typeof va === "string") return sortAsc ? va.localeCompare(vb) : vb.localeCompare(va);
    return sortAsc ? va - vb : vb - va;
  }});
  document.getElementById("rowCount").textContent = `Showing ${{rows.length}} / ${{DATA.derived_chips.length}} chips`;
  const cols = [
    ["maker","Vendor"],["title","Chip (click to inspect)"],["process_node","Node"],["release_year","Year"],
    ["die_area_mm2","Die mm²"],["domain","Domain"],["primary_cpu_uarch","Primary CPU uArch"],
    ["primary_decode_width","Decode"],["primary_rob_entries","ROB"],["total_l2_mb","L2 MB"],
    ["l3_cache_mb","L3 MB"],["slc_cache_mb","SLC MB"],["provenance_source_count","Sources"],["highest_source_tier","Best Tier"]
  ];
  let html = `<thead><tr>${{cols.map(([k,l])=>`<th onclick="sortMaster('${{k}}')">${{l}} ${{sortCol===k?(sortAsc?'▲':'▼'):''}}</th>`).join("")}}</tr></thead><tbody>`;
  for (const d of rows) {{
    html += `<tr>
      <td>${{esc(d.maker)}}</td>
      <td class="clickable" onclick="openChipModal('${{d.chip_id}}')">${{esc(d.title)}}</td>
      <td>${{esc(d.process_node)}}</td><td>${{d.release_year ?? '—'}}</td>
      <td>${{d.die_area_mm2 ?? '—'}}</td><td><code>${{d.domain}}</code></td>
      <td>${{d.primary_cpu_uarch ? `<span class="clickable" onclick="openUarchModal('cpu','${{d.primary_cpu_uarch}}')">${{d.primary_cpu_uarch}}</span>` : '—'}}</td>
      <td>${{d.primary_decode_width ?? '—'}}</td><td><b>${{d.primary_rob_entries ?? '—'}}</b></td>
      <td>${{d.total_l2_mb ?? '—'}}</td><td>${{d.l3_cache_mb ?? '—'}}</td><td>${{d.slc_cache_mb ?? '—'}}</td>
      <td>${{d.provenance_source_count}}</td><td>${{tierBadge(d.highest_source_tier)}}</td>
    </tr>`;
  }}
  document.getElementById("masterTbl").innerHTML = html + "</tbody>";
}}

const clusterRows = DATA.derived_chips.flatMap(c => DATA.chips_detail[c.chip_id].cpu_clusters.map(cl => ({{c,cl}})));
function clusterMetrics(cid, cl) {{
  const base = {{...DATA.cpu_uarchs[cl.uarch_id]}};
  for (const k of cl.chip_override_metrics)
    base[k] = DATA.chips_detail[cid].chip_level_claims['cpu.'+cl.cluster_role+'.'+k];
  return base;
}}
function renderClusters(){{
  const roles = [...new Set(clusterRows.map(x => x.cl.cluster_role))].sort();
  document.getElementById("app").innerHTML = `
    <div class="controls">
    <input aria-label="晶片或微架構" id="chipQuery" placeholder="晶片、廠牌或核心，如 A725" oninput="drawClusters()">
    <select aria-label="核心角色" id="roleFilter" onchange="drawClusters()"><option value="">全部核心</option>${{roles.map(x=>'<option>'+esc(x)+'</option>').join('')}}</select>
    <select aria-label="比較欄位" id="pickMetric" onchange="drawClusters()"><option value="">加選比較欄位</option>${{Object.keys(DATA.cpu_dictionary).sort().map(x=>'<option>'+esc(x)+'</option>').join('')}}</select>
    <label><input type="checkbox" id="noEstimate" onchange="drawClusters()"> 隱藏推估與傳聞</label>
    <span id="matchCount"></span></div>
    <p>點核心查看來源與缺項。~ 推估或傳聞　⚠ 來源歧異　* 晶片特例　— 缺值或已篩除。IP 參考值不等於逐顆實測。</p>
    <div class="table-wrap" style="max-height:70vh"><table id="clusterTable"></table></div>`;
  drawClusters();
}}
function drawClusters(){{
  const el = id => document.getElementById(id);
  const query = el('chipQuery').value.toLowerCase().trim().split(/\\s+/);
  const role = el('roleFilter').value, extra = el('pickMetric').value;
  let count=0;
  let html='<thead><tr><th>晶片</th><th>角色</th><th>核心 × 數量</th>'+(extra?'<th>'+esc(extra)+'</th>':'')+
    '<th>GHz</th><th>ITLB</th><th>DTLB</th><th>L2 TLB</th><th>L1 I/D KiB</th><th>L2 KiB</th><th>Decode</th><th>ROB</th><th>LDQ/STQ</th></tr></thead><tbody>';
  clusterRows.forEach(({{c,cl}},i)=>{{
    const text=[c.title,c.chip_id,c.maker,cl.cluster_role,cl.uarch_id,cl.l2_note,cl.core_variant,cl.uarch_metrics.core_class].join(' ').toLowerCase();
    if ((role && cl.cluster_role!==role)||!query.every(x=>text.includes(x))) return;
    count++;
    const m=clusterMetrics(c.chip_id, cl);
    function g(k){{
      const v=m[k];
      if(!v) return cl.uarch_id==='arm_cortex_r5f' && k.includes('tlb')?'N/A':'—';
      const approx=['estimated','rumored'].includes(v.confidence);
      if(approx && el('noEstimate').checked) return '—';
      return '<span title="'+esc(v.qualifier||v.winning_source_id)+'">'+(approx?'~':'')+esc(v.value)+(v.has_conflict?'⚠':'')+(cl.chip_override_metrics.includes(k)?'*':'')+'</span>';
    }}
    let tlb=m.l2i_tlb_entries?'I '+g('l2i_tlb_entries')+' / D '+g('l2d_tlb_entries'):g('l2_tlb_entries');
    if (m.l2_tlb_reduced_entries) tlb+=' or '+g('l2_tlb_reduced_entries');
    if (m.l2_tlb_medium_entries) tlb+=' + M '+g('l2_tlb_medium_entries');
    if (['arm_cortex_a510','arm_cortex_a520'].includes(cl.uarch_id)) tlb+=' (2C)';
    const total=DATA.chips_detail[c.chip_id].cache_hierarchy.total_l2_mb_override;
    const l2=cl.l2_cache_kb_per_core!=null?cl.l2_cache_kb_per_core+'/核':cl.l2_cache_kb_shared_cluster?cl.l2_cache_kb_shared_cluster+'/群':total?total*1024+'/晶片':'—';
    const cells=['<span class="clickable" onclick="openChipModal(\\''+c.chip_id+'\\')">'+esc(c.title)+'</span>',esc(cl.cluster_role),
      '<button class="clickable" onclick="showCluster('+i+')">'+esc(cl.core_variant||cl.uarch_id)+' × '+cl.core_count+'</button>'];
    if(extra) cells.push(g(extra));
    cells.push(cl.max_clock_ghz??'—',g('l1i_tlb_entries'),g('l1d_tlb_entries'),tlb,g('l1i_cache_kb')+' / '+g('l1d_cache_kb'),l2,g('decode_width'),g('rob_entries'),g('ldq_entries')+' / '+g('stq_entries'));
    html+='<tr>'+cells.map(x=>'<td>'+x+'</td>').join('')+'</tr>';
  }});
  el('matchCount').textContent=count+' / '+clusterRows.length+' 群組';
  el('clusterTable').innerHTML=html+'</tbody>';
}}
function showCluster(i){{
  const {{c,cl}}=clusterRows[i];
  openUarchModal('cpu',cl.uarch_id,c.chip_id,cl);
}}

function renderCPU() {{
  const entries = Object.entries(DATA.cpu_uarchs).sort((a,b) => ((b[1].rob_entries?.value||0)-(a[1].rob_entries?.value||0)));
  const pts = entries.filter(([,m]) => m.decode_width?.value && m.rob_entries?.value).map(([uid,m]) => ({{
    x: m.decode_width.value, y: m.rob_entries.value, label: uid, short: uid.length>14?uid.slice(0,14):uid,
    group: uid.startsWith("apple")?"Apple":uid.startsWith("qualcomm")?"Qualcomm":uid.startsWith("amd")?"AMD":uid.startsWith("intel")?"Intel":"MediaTek"
  }}));
  let html = renderScatterSVG(pts, "CPU Microarchitecture Landscape: Decode Width vs. ROB Entries", "Decode Width (inst/cycle)", "ROB Entries");
  html += `<div class="table-wrap"><table><thead><tr><th>CPU uArch (click for claims)</th><th>ISA</th><th>Decode</th><th>uop/MOP</th><th>Dispatch</th><th>ROB</th><th>Retire</th><th>Int/FP IQ</th><th>Int/FP PRF</th><th>LDQ/STQ</th><th>Int ALU</th><th>FP/SIMD</th><th>L1I/L1D (KB)</th><th>L2 Typical</th></tr></thead><tbody>`;
  for (const [uid, m] of entries) {{
    const g = k => m[k]?.value ?? "—";
    html += `<tr><td class="clickable" onclick="openUarchModal('cpu','${{uid}}')"><code>${{uid}}</code></td><td>${{esc(g("isa"))}}</td><td>${{g("decode_width")}}</td><td>${{esc(g("uop_cache_entries"))}}</td><td>${{g("rename_dispatch_width")}}</td><td><b>${{g("rob_entries")}}</b></td><td>${{g("retire_width")}}</td><td>${{esc(g("scheduler_int_entries"))}} / ${{esc(g("scheduler_fp_entries"))}}</td><td>${{esc(g("prf_int_entries"))}} / ${{esc(g("prf_fp_vec_entries"))}}</td><td>${{esc(g("ldq_entries"))}} / ${{esc(g("stq_entries"))}}</td><td>${{g("int_alu_ports")}}</td><td>${{g("fp_vec_pipes")}}×${{g("simd_width_bits")}}b</td><td>${{g("l1i_cache_kb")}} / ${{g("l1d_cache_kb")}}</td><td>${{esc(g("l2_cache_typical_kb"))}}</td></tr>`;
  }}
  document.getElementById("app").innerHTML = html + "</tbody></table></div>";
}}

function renderGPU() {{
  let html = `<div class="table-wrap"><table><thead><tr><th>GPU uArch (click for claims)</th><th>Architecture</th><th>Unit</th><th>FP32/Unit</th><th>Warp/Wave</th><th>Schedulers</th><th>RegFile KB</th><th>L1+Shared KB</th><th>Tensor/Matrix</th><th>RT</th><th>Max Threads</th></tr></thead><tbody>`;
  for (const [uid, m] of Object.entries(DATA.gpu_uarchs)) {{
    const g = k => m[k]?.value ?? "—";
    html += `<tr><td class="clickable" onclick="openUarchModal('gpu','${{uid}}')"><code>${{uid}}</code></td><td>${{esc(g("gpu_arch_name"))}}</td><td>${{esc(g("compute_unit_type"))}}</td><td>${{g("simd_width_per_cu")}}</td><td>${{esc(g("warp_wave_size"))}}</td><td>${{g("schedulers_per_cu")}}</td><td>${{g("register_file_kb_per_cu")}}</td><td>${{g("l1_shared_kb_per_cu")}}</td><td>${{esc(g("tensor_matrix_units_per_cu"))}}</td><td>${{g("rt_units_per_cu")}}</td><td>${{g("max_threads_per_cu")}}</td></tr>`;
  }}
  document.getElementById("app").innerHTML = html + "</tbody></table></div>";
}}

function renderLineage() {{
  const keys = Object.keys(DATA.lineage_evolution).sort();
  let html = `<div class="controls"><label>Select Lineage: <select id="linSel" onchange="drawLin()">${{keys.map(k=>`<option value="${{k}}">${{k}} (${{DATA.lineage_evolution[k].length}})</option>`).join("")}}</select></label></div><div id="linBody"></div>`;
  document.getElementById("app").innerHTML = html;
  drawLin();
}}
function drawLin() {{
  const k = document.getElementById("linSel").value;
  const rows = DATA.lineage_evolution[k];
  let html = `<div class="table-wrap"><table><thead><tr><th>Year</th><th>Chip</th><th>Node</th><th>Die mm²</th><th>Primary Core/GPU</th><th>Decode (Δ%)</th><th>ROB (Δ%)</th><th>ROB/Decode</th><th>L2 MB</th><th>L3 MB</th><th>SLC MB</th></tr></thead><tbody>`;
  for (const r of rows) {{
    html += `<tr><td>${{r.release_year ?? '—'}}</td><td class="clickable" onclick="openChipModal('${{r.chip_id}}')">${{esc(r.title)}}</td><td>${{esc(r.process_node)}}</td><td>${{r.die_area_mm2 ?? '—'}}</td><td><code>${{r.primary_cpu_uarch || r.gpu_uarch_id || '—'}}</code></td><td>${{r.primary_decode_width ?? '—'}} ${{r.decode_delta_vs_prev_pct!=null?'('+r.decode_delta_vs_prev_pct+'%)':''}}</td><td><b>${{r.primary_rob_entries ?? '—'}}</b> ${{r.rob_delta_vs_prev_pct!=null?'('+r.rob_delta_vs_prev_pct+'%)':''}}</td><td>${{r.rob_to_decode_ratio ?? '—'}}</td><td>${{r.total_l2_mb ?? '—'}}</td><td>${{r.l3_cache_mb ?? '—'}}</td><td>${{r.slc_cache_mb ?? '—'}}</td></tr>`;
  }}
  document.getElementById("linBody").innerHTML = html + "</tbody></table></div>";
}}

function renderNode() {{
  let html = `<h3>Process Node Aggregate Scaling (98 TSMC Die-Shot Chips)</h3><div class="table-wrap" style="margin-bottom:18px"><table><thead><tr><th>Node</th><th>Chips</th><th>Median Die mm²</th><th>Median Decode</th><th>Max Decode</th><th>Median ROB</th><th>Max ROB</th><th>Median CPU Cache MB</th></tr></thead><tbody>`;
  for (const n of DATA.process_node_stats) {{
    html += `<tr><td><b>${{esc(n.process_node)}}</b></td><td>${{n.chip_count}}</td><td>${{n.median_die_area_mm2 ?? '—'}}</td><td>${{n.median_decode_width ?? '—'}}</td><td>${{n.max_decode_width ?? '—'}}</td><td>${{n.median_rob_entries ?? '—'}}</td><td>${{n.max_rob_entries ?? '—'}}</td><td>${{n.median_cpu_cache_mb ?? '—'}}</td></tr>`;
  }}
  html += `</tbody></table></div><h3>Physical Core Area Efficiency (Kurnal Measured Core Area × Reconciled ROB)</h3><div class="table-wrap"><table><thead><tr><th>Chip</th><th>Node</th><th>Primary Core</th><th>ROB</th><th>Decode</th><th>Core Area mm²</th><th>ROB / mm²</th><th>Area Source</th></tr></thead><tbody>`;
  const eff = DATA.derived_chips.filter(d => d.measured_primary_core_area_mm2 != null).sort((a,b)=>(b.rob_per_mm2_core||0)-(a.rob_per_mm2_core||0));
  for (const d of eff) {{
    html += `<tr><td class="clickable" onclick="openChipModal('${{d.chip_id}}')">${{esc(d.title)}}</td><td>${{esc(d.process_node)}}</td><td><code>${{d.primary_cpu_uarch}}</code></td><td>${{d.primary_rob_entries ?? '—'}}</td><td>${{d.primary_decode_width ?? '—'}}</td><td>${{d.measured_primary_core_area_mm2}}</td><td><b>${{d.rob_per_mm2_core ?? '—'}}</b></td><td>${{esc(d.measured_core_area_source)}}</td></tr>`;
  }}
  html += `</tbody></table></div><h3>Secondary / Mid / Efficiency Core Physical Areas (Role-Aligned)</h3><div class="table-wrap"><table><thead><tr><th>Chip</th><th>Node</th><th>Label</th><th>Matched uArch</th><th>ROB</th><th>Decode</th><th>Area mm²</th><th>ROB / mm²</th><th>Source</th></tr></thead><tbody>`;
  const sec = [...(DATA.secondary_core_areas || [])].sort((a,b)=>(b.rob_per_mm2||0)-(a.rob_per_mm2||0));
  for (const s of sec) {{
    html += `<tr><td class="clickable" onclick="openChipModal('${{s.chip_id}}')">${{esc(s.title)}}</td><td>${{esc(s.process_node)}}</td><td>${{esc(s.label)}}</td><td><code>${{s.uarch_id ?? '—'}}</code></td><td>${{s.rob_entries ?? '—'}}</td><td>${{s.decode_width ?? '—'}}</td><td>${{s.area_mm2}}</td><td><b>${{s.rob_per_mm2 ?? '—'}}</b></td><td>${{esc(s.source)}}</td></tr>`;
  }}
  document.getElementById("app").innerHTML = html + "</tbody></table></div>";
}}

function renderCache() {{
  const rows = [...DATA.derived_chips].sort((a,b)=>(b.total_on_die_cpu_cache_mb||0)-(a.total_on_die_cpu_cache_mb||0));
  let html = `<div class="table-wrap"><table><thead><tr><th>Chip</th><th>Vendor</th><th>Year</th><th>L1I/L1D KB</th><th>Total L1 KB</th><th>Total L2 MB</th><th>L3 MB</th><th>SLC MB</th><th>MALL/IC MB</th><th>Total CPU Cache MB</th><th>Cache / 100mm²</th></tr></thead><tbody>`;
  for (const d of rows) {{
    html += `<tr><td class="clickable" onclick="openChipModal('${{d.chip_id}}')">${{esc(d.title)}}</td><td>${{esc(d.maker)}}</td><td>${{d.release_year ?? '—'}}</td><td>${{d.primary_l1i_kb ?? '—'}}/${{d.primary_l1d_kb ?? '—'}}</td><td>${{d.total_l1_kb ?? '—'}}</td><td>${{d.total_l2_mb ?? '—'}}</td><td>${{d.l3_cache_mb ?? '—'}}</td><td>${{d.slc_cache_mb ?? '—'}}</td><td>${{d.mall_or_infinity_cache_mb ?? '—'}}</td><td><b>${{d.total_on_die_cpu_cache_mb ?? '—'}}</b></td><td>${{d.cache_density_mb_per_100mm2 ?? '—'}}</td></tr>`;
  }}
  document.getElementById("app").innerHTML = html + "</tbody></table></div>";
}}

function renderAudit() {{
  let html = `<h3>Multi-Source Conflicts Preserved (${{DATA.conflicts.length}})</h3>`;
  if (!DATA.conflicts.length) html += `<p style="color:var(--muted)">No conflicts.</p>`;
  else {{
    html += `<div class="table-wrap" style="margin-bottom:20px"><table><thead><tr><th>Target</th><th>Metric</th><th>Selected</th><th>Winning Source</th><th>All Claims</th></tr></thead><tbody>`;
    for (const c of DATA.conflicts) {{
      const all = c.all_claims.map(x => `<b>${{esc(x.value)}}</b> via <code>${{x.source_id}}</code> (${{x.source_tier}})`).join(" ; ");
      html += `<tr><td><code>${{c.target_id}}</code></td><td><code>${{c.metric}}</code></td><td><b>${{esc(c.selected_value)}}</b></td><td><code>${{c.winning_source_id}}</code></td><td style="white-space:normal">${{all}}</td></tr>`;
    }}
    html += `</tbody></table></div>`;
  }}
  html += `<h3>Independent Source Registry (${{Object.keys(DATA.sources).length}} Standalone Files)</h3><div class="table-wrap"><table><thead><tr><th>source_id</th><th>Tier</th><th>Publisher</th><th>Claims</th><th>Standalone File</th><th>URL / Local Path</th></tr></thead><tbody>`;
  for (const s of Object.values(DATA.sources).sort((a,b)=>a.source_id.localeCompare(b.source_id))) {{
    const ref = s.url ? `<a href="${{esc(s.url)}}" target="_blank">link</a>` : `<code>${{esc(s.local_path)}}</code>`;
    html += `<tr><td><code>${{s.source_id}}</code></td><td>${{tierBadge(s.source_tier)}}</td><td>${{esc(s.publisher)}}</td><td>${{s.claim_count}}</td><td><code>${{esc(s.file_path)}}</code></td><td>${{ref}}</td></tr>`;
  }}
  document.getElementById("app").innerHTML = html + "</tbody></table></div>";
}}

function renderApp() {{
  if (currentTab==="master") renderMaster();
  else if (currentTab==="clusters") renderClusters();
  else if (currentTab==="cpu") renderCPU();
  else if (currentTab==="gpu") renderGPU();
  else if (currentTab==="lineage") renderLineage();
  else if (currentTab==="node") renderNode();
  else if (currentTab==="cache") renderCache();
  else renderAudit();
}}
renderKPIs(); renderTabs(); renderApp();
</script>
</body>
</html>
"""


def main() -> int:
    ledger = json.loads((BUILD_DIR / "step2_claims_ledger.json").read_text(encoding="utf-8"))
    uarchs = json.loads((BUILD_DIR / "step3_reconciled_uarchs.json").read_text(encoding="utf-8"))
    chips_doc = json.loads((BUILD_DIR / "step3_enriched_chips.json").read_text(encoding="utf-8"))
    analysis = json.loads((BUILD_DIR / "step4_analysis.json").read_text(encoding="utf-8"))
    reports = json.loads(REPORTS_PATH.read_text(encoding="utf-8"))

    chips = chips_doc["chips"]
    derived_map = {d["chip_id"]: d for d in analysis["derived_chips"]}

    VIEWS_DIR.mkdir(parents=True, exist_ok=True)
    CSV_DIR.mkdir(parents=True, exist_ok=True)

    views = {
        "01_master_chip_matrix.md": build_view_01(chips, derived_map),
        "02_cpu_uarch_comparison.md": build_view_02(uarchs["reconciled"]["cpu_uarch"], chips),
        "03_gpu_uarch_comparison.md": build_view_03(uarchs["reconciled"]["gpu_uarch"], chips, derived_map),
        "04_generational_evolution.md": build_view_04(analysis),
        "05_process_node_and_area_efficiency.md": build_view_05(analysis, reports),
        "06_domain_comparisons.md": build_view_06(chips, derived_map),
        "07_cache_and_memory_hierarchy.md": build_view_07(chips, derived_map),
        "08_coverage_confidence_and_provenance.md": build_view_08(ledger, uarchs, analysis, chips, derived_map),
        "09_cpu_clusters.md": build_clusters(chips, uarchs["reconciled"]["cpu_uarch"], ledger["sources"], write_csv),
        "dashboard.html": build_dashboard_html(ledger, uarchs, chips, analysis),
    }
    for fname, content in views.items():
        (VIEWS_DIR / fname).write_text(content, encoding="utf-8")

    # CSV exports
    write_csv(
        CSV_DIR / "master_chips.csv",
        list(analysis["derived_chips"][0].keys()),
        analysis["derived_chips"],
    )

    cpu_rows = []
    cpu_keys = ["uarch_id", *METRICS, "source_ids"]
    for uid, m in sorted(uarchs["reconciled"]["cpu_uarch"].items()):
        row = {"uarch_id": uid}
        for k in cpu_keys[1:-1]:
            row[k] = m[k]["value"] if k in m else ""
        row["source_ids"] = ";".join(sorted({s for mv in m.values() for s in mv["all_source_ids"]}))
        cpu_rows.append(row)
    write_csv(CSV_DIR / "cpu_uarchs.csv", cpu_keys, cpu_rows)

    gpu_rows = []
    gpu_keys = [
        "uarch_id", "gpu_arch_name", "compute_unit_type", "simd_width_per_cu", "warp_wave_size",
        "schedulers_per_cu", "register_file_kb_per_cu", "l1_shared_kb_per_cu",
        "tensor_matrix_units_per_cu", "rt_units_per_cu", "max_threads_per_cu", "source_ids",
    ]
    for uid, m in sorted(uarchs["reconciled"]["gpu_uarch"].items()):
        row = {"uarch_id": uid}
        for k in gpu_keys[1:-1]:
            row[k] = m[k]["value"] if k in m else ""
        row["source_ids"] = ";".join(sorted({s for mv in m.values() for s in mv["all_source_ids"]}))
        gpu_rows.append(row)
    write_csv(CSV_DIR / "gpu_uarchs.csv", gpu_keys, gpu_rows)

    write_csv(
        CSV_DIR / "claims_ledger.csv",
        ["claim_uid", "source_id", "source_file", "source_tier", "methodology", "target_type", "target_id", "metric", "value", "unit", "qualifier", "confidence", "evidence"],
        ledger["claims"],
    )

    print(f"[STEP 5 OK] Generated {len(views)+1} views (10 Markdown + dashboard.html) and 5 CSV exports in uarch_db/views/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
