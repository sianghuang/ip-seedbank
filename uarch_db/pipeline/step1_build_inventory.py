#!/usr/bin/env python3
"""Step 1: Read-only ingestion of original Kurnal JSONs into canonical chip inventory.

Produces:
  - uarch_db/build/step1_inventory.json
  - uarch_db/audit/step1_inventory_report.md
"""

from __future__ import annotations

import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DIESHOTS_PATH = REPO_ROOT / "kurnal_tsmc_dieshots.json"
REPORTS_PATH = REPO_ROOT / "kurnal_free_reports_breakdown.json"
OUT_JSON = REPO_ROOT / "uarch_db" / "build" / "step1_inventory.json"
OUT_AUDIT = REPO_ROOT / "uarch_db" / "audit" / "step1_inventory_report.md"


def classify_domain(chip: dict) -> str:
    cid = chip["id"]
    title = (chip.get("title") or "").lower()
    tags = {t.get("id", "") for t in chip.get("tags", [])}

    if "modem" in cid or "modem" in title:
        return "modem"
    if "nvlink" in cid:
        return "interconnect_switch"
    if "xilinx" in cid or "versal" in cid:
        return "fpga_ai_soc"
    if "xbox" in cid:
        return "console_soc"
    if "liauto" in cid or "thor" in cid or "qam8797" in cid:
        return "automotive_ai_soc"
    if "ampere-altra" in cid:
        return "server_cpu"
    if "ga100" in cid:
        return "datacenter_gpu"
    if "gb10" in cid:
        return "ai_workstation_superchip"
    if any(k in cid for k in ("navi", "ad102", "ad103", "ad107", "gb202", "dg2-128")):
        return "discrete_gpu"
    if any(k in cid for k in ("-package", "full-package")):
        return "client_cpu_package"
    if any(k in cid for k in ("base-tile", "io-tile", "platform-tile", "soc-tile", "gpu-tile", "igpu-die")):
        return "client_cpu_tile"
    if any(k in cid for k in ("compute-tile", "cpu-die", "cezanne", "rembrandt", "phoenix", "strix-point")):
        return "client_cpu_apu"
    if any(k in cid for k in ("apple-m1", "apple-m2", "apple-m3", "apple-m4", "8cx", "x-elite", "sdm1000")):
        return "client_arm_soc"
    if "wear" in cid:
        return "wearable_soc"
    if "xr2" in cid:
        return "xr_soc"
    if "mt9802" in cid:
        return "smart_tv_soc"
    if "mobile-soc" in tags or any(m in cid for m in ("apple-a", "qualcomm-", "mediatek-", "hisilicon-", "eshisilicon-", "xiaomi-")):
        return "mobile_soc"
    return "other"


def extract_die_analysis_summary(chip: dict) -> dict | None:
    da = chip.get("die_analysis")
    if not da:
        return None
    cores = []
    for c in da.get("cores", []):
        cores.append(
            {
                "kind": c.get("kind"),
                "label": c.get("label"),
                "area_mm2": c.get("area_mm2"),
                "width_mm": c.get("width_mm"),
                "height_mm": c.get("height_mm"),
                "includes_l2": c.get("includes_l2"),
            }
        )
    blocks = []
    for b in da.get("blocks", []):
        blocks.append(
            {
                "key": b.get("key"),
                "label": b.get("label"),
                "area_mm2": b.get("area_mm2"),
            }
        )
    return {
        "chip_short_name": da.get("chip_short_name"),
        "cores": cores,
        "blocks": blocks,
    }


def main() -> int:
    dieshots = json.loads(DIESHOTS_PATH.read_text(encoding="utf-8"))
    reports = json.loads(REPORTS_PATH.read_text(encoding="utf-8"))

    chips_inv: list[dict] = []
    for chip in dieshots["chips"]:
        dims = chip.get("dimensions") or {}
        chips_inv.append(
            {
                "chip_id": chip["id"],
                "inventory_origin": "kurnal_tsmc_dieshots",
                "title": chip["title"],
                "codename": chip.get("codename"),
                "maker": chip.get("maker_label") or chip.get("maker"),
                "foundry": chip.get("foundry"),
                "process_node": chip.get("process_node"),
                "release_year": chip.get("release_year"),
                "domain": classify_domain(chip),
                "die_width_mm": dims.get("width_mm"),
                "die_height_mm": dims.get("height_mm"),
                "die_area_mm2": dims.get("area_mm2"),
                "local_main_image": (chip.get("main_image") or {}).get("local_path"),
                "has_die_analysis": bool(chip.get("die_analysis")),
                "die_analysis_summary": extract_die_analysis_summary(chip),
                "linked_free_reports": chip.get("free_reports") or [],
                "original_notes": chip.get("notes"),
                "original_description": chip.get("description"),
                "page_url": chip.get("page_url"),
            }
        )

    # Also catalog report-only chips (present in reports/ & kurnal_free_reports_breakdown.json but not in 98 dieshots)
    report_only: list[dict] = []
    c1n1 = reports["reports"]["apple_c1_n1"]
    c1n1_id_map = {
        "Apple C1 RF (APL1088)": ("apple-c1-rf-apl1088", "modem_rf"),
        "Apple C1 Modem (APL1114)": ("apple-c1-modem-apl1114", "modem"),
        "Apple N1 (338S01212)": ("apple-n1-338s01212", "wireless_connectivity"),
        "Apple N1 PMIC (Renesas D3217B)": ("apple-n1-pmic-d3217b", "pmic"),
    }
    for die in c1n1["dies"]:
        cid, dom = c1n1_id_map[die["name"]]
        report_only.append(
            {
                "chip_id": cid,
                "inventory_origin": "kurnal_free_reports_only",
                "title": die["name"],
                "codename": None,
                "maker": "Apple" if "Apple" in die["name"] else "Renesas",
                "foundry": "TSMC" if "TSMC" in die.get("identified_process", "") else "Renesas",
                "process_node": die.get("identified_process"),
                "release_year": 2025,
                "domain": dom,
                "die_width_mm": die.get("width_mm"),
                "die_height_mm": die.get("height_mm"),
                "die_area_mm2": die.get("gross_area_mm2"),
                "local_main_image": None,
                "has_die_analysis": False,
                "die_analysis_summary": None,
                "linked_free_reports": ["reports/AppleC1+N1.pdf"],
                "original_notes": c1n1.get("notes"),
                "original_description": "Report-only chip from Apple C1+N1 free analysis report",
                "page_url": c1n1["meta"]["report_url"],
            }
        )

    nv_sm = reports["reports"]["nvidia_gpu_sm_data"]
    nv_extra_ids = {
        "GP102 (GTX 1080 Ti)": ("nvidia-gp102", 2017, "discrete_gpu"),
        "TU102 (RTX 2080 Ti)": ("nvidia-tu102", 2018, "discrete_gpu"),
        "GA102 (RTX 3090)": ("nvidia-ga102", 2020, "discrete_gpu"),
        "NVIDIA Orin X": ("nvidia-orin-x", 2022, "automotive_ai_soc"),
    }
    for gpu in nv_sm["gpus"]:
        if gpu.get("chip_id") is None and gpu["name"] in nv_extra_ids:
            cid, yr, dom = nv_extra_ids[gpu["name"]]
            report_only.append(
                {
                    "chip_id": cid,
                    "inventory_origin": "kurnal_free_reports_only",
                    "title": gpu["name"],
                    "codename": None,
                    "maker": "NVIDIA",
                    "foundry": gpu.get("foundry"),
                    "process_node": gpu.get("process_node"),
                    "release_year": yr,
                    "domain": dom,
                    "die_width_mm": gpu.get("die_width_mm"),
                    "die_height_mm": gpu.get("die_height_mm"),
                    "die_area_mm2": gpu.get("die_area_mm2"),
                    "local_main_image": None,
                    "has_die_analysis": False,
                    "die_analysis_summary": None,
                    "linked_free_reports": ["reports/NVIDIAGPUSM.pdf"],
                    "original_notes": nv_sm.get("notes"),
                    "original_description": "Report-only GPU/SoC from NVIDIA GPU SM DATA report",
                    "page_url": nv_sm["meta"]["report_url"],
                }
            )

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "counts": {
            "dieshot_chips": len(chips_inv),
            "report_only_chips": len(report_only),
            "total_chips": len(chips_inv) + len(report_only),
            "by_domain": dict(Counter(c["domain"] for c in chips_inv + report_only)),
            "by_maker_dieshot": dict(Counter(c["maker"] for c in chips_inv)),
        },
        "dieshot_chips": chips_inv,
        "report_only_chips": report_only,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Human-readable audit report
    OUT_AUDIT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Step 1 Audit: Canonical Chip Inventory",
        "",
        f"- **Generated at (UTC)**: `{payload['generated_at']}`",
        f"- **TSMC Die-Shot Gallery Chips**: `{len(chips_inv)}`",
        f"- **Report-Only Additional Chips**: `{len(report_only)}`",
        f"- **Total Tracked Chips**: `{len(chips_inv) + len(report_only)}`",
        "",
        "## Breakdown by Domain",
        "",
        "| Domain | Count |",
        "|--------|------:|",
    ]
    for dom, cnt in sorted(payload["counts"]["by_domain"].items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"| `{dom}` | {cnt} |")

    lines += [
        "",
        "## Breakdown by Vendor (98 Die-Shot Chips)",
        "",
        "| Vendor | Count |",
        "|--------|------:|",
    ]
    for maker, cnt in sorted(payload["counts"]["by_maker_dieshot"].items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"| {maker} | {cnt} |")

    OUT_AUDIT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[STEP 1 OK] Inventory built: {len(chips_inv)} dieshot + {len(report_only)} report-only chips")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
