#!/usr/bin/env python3
"""Step 3: Reconcile multi-source atomic claims and assemble full chip uarch records.

Deterministic reconciliation rules (auditable in audit/step3_reconciliation_and_conflicts.md):
  1. Group atomic claims by (target_type, target_id, metric).
  2. Rank claims by source_tier precedence:
       tier1_official (1) < tier2_microbenchmark_re (2) < tier3_tech_reference (3) < tier4_prerelease_leak (4)
     Within the same tier, rank by confidence: confirmed (1) < measured (2) < estimated (3) < rumored (4).
     Tie-breaker: alphabetical source_id for 100% deterministic output.
  3. Preserve ALL supporting claims, ALL source_ids, and explicitly flag any conflict where
     distinct claims disagree on normalized value (without erasing dissenting sources!).
  4. Load all uarch_db/mappings/*.json, verify every chip in step1_inventory.json is mapped,
     verify every referenced uarch_id and source_id exists, and join reconciled CPU/GPU/Special
     uarch blocks onto each chip.

Emits:
  - uarch_db/build/step3_reconciled_uarchs.json
  - uarch_db/build/step3_enriched_chips.json
  - uarch_db/audit/step3_reconciliation_and_conflicts.md
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
INV_PATH = REPO_ROOT / "uarch_db" / "build" / "step1_inventory.json"
LEDGER_PATH = REPO_ROOT / "uarch_db" / "build" / "step2_claims_ledger.json"
METRIC_DICT_PATH = REPO_ROOT / "uarch_db" / "schemas" / "metric_dictionary.json"
MAPPINGS_DIR = REPO_ROOT / "uarch_db" / "mappings"
OUT_UARCHS = REPO_ROOT / "uarch_db" / "build" / "step3_reconciled_uarchs.json"
OUT_CHIPS = REPO_ROOT / "uarch_db" / "build" / "step3_enriched_chips.json"
OUT_AUDIT = REPO_ROOT / "uarch_db" / "audit" / "step3_reconciliation_and_conflicts.md"

TIER_RANK = {
    "tier1_official": 1,
    "tier2_microbenchmark_re": 2,
    "tier3_tech_reference": 3,
    "tier4_prerelease_leak": 4,
}
CONF_RANK = {
    "confirmed": 1,
    "measured": 2,
    "estimated": 3,
    "rumored": 4,
}


def norm_val(v):
    if isinstance(v, float) and v.is_integer():
        return int(v)
    if isinstance(v, str):
        return v.strip().lower()
    return v


def reconcile_group(claims: list[dict], metric: str, microbench_preferred: set[str]) -> dict:
    def rank_key(c: dict):
        tier = TIER_RANK[c["source_tier"]]
        conf = CONF_RANK[c["confidence"]]
        # For OoO buffer / latency metrics in metric_dictionary.microbenchmark_preferred_metrics:
        # exact Tier 1 official ('confirmed') remains rank 1,
        # exact Tier 2 microbenchmark ('measured'/'confirmed') outranks Tier 1 approximate bounds ('estimated', e.g. '>650').
        if metric in microbench_preferred:
            if tier == 1 and conf == 1:
                eff_prio = 10
            elif tier == 2 and conf <= 2:
                eff_prio = 20
            elif tier == 1 and conf == 2:
                eff_prio = 25
            elif tier == 1 and conf == 3:
                eff_prio = 30
            else:
                eff_prio = tier * 10 + conf
            return (eff_prio, tier, conf, c["source_id"], c["claim_uid"])
        return (tier * 10 + conf, tier, conf, c["source_id"], c["claim_uid"])

    ranked = sorted(claims, key=rank_key)
    winner = ranked[0]
    distinct_vals = []
    seen_norm = set()
    for c in ranked:
        nv = norm_val(c["value"])
        if nv not in seen_norm:
            seen_norm.add(nv)
            distinct_vals.append(c["value"])

    has_conflict = len(distinct_vals) > 1
    agreeing_sources = sorted({c["source_id"] for c in ranked if norm_val(c["value"]) == norm_val(winner["value"])})
    all_sources = sorted({c["source_id"] for c in ranked})

    return {
        "value": winner["value"],
        "unit": winner.get("unit"),
        "winning_source_id": winner["source_id"],
        "winning_claim_uid": winner["claim_uid"],
        "winning_tier": winner["source_tier"],
        "confidence": winner["confidence"],
        "qualifier": winner.get("qualifier"),
        "agreeing_source_ids": agreeing_sources,
        "all_source_ids": all_sources,
        "has_conflict": has_conflict,
        "all_claims": [
            {
                "claim_uid": c["claim_uid"],
                "source_id": c["source_id"],
                "source_tier": c["source_tier"],
                "confidence": c["confidence"],
                "value": c["value"],
                "unit": c.get("unit"),
                "qualifier": c.get("qualifier"),
                "evidence": c["evidence"],
            }
            for c in ranked
        ],
    }


def main() -> int:
    inv = json.loads(INV_PATH.read_text(encoding="utf-8"))
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    metric_dict = json.loads(METRIC_DICT_PATH.read_text(encoding="utf-8"))
    microbench_preferred = set(metric_dict.get("reconciliation_policy", {}).get("microbenchmark_preferred_metrics", []))
    valid_sources = set(ledger["sources"].keys())

    # Group claims
    grouped: dict[tuple[str, str, str], list[dict]] = defaultdict(list)
    for c in ledger["claims"]:
        grouped[(c["target_type"], c["target_id"], c["metric"])].append(c)

    reconciled: dict[str, dict[str, dict]] = {
        "cpu_uarch": defaultdict(dict),
        "gpu_uarch": defaultdict(dict),
        "special_uarch": defaultdict(dict),
        "chip": defaultdict(dict),
    }
    conflicts: list[dict] = []

    for (tt, tid, metric), grp in sorted(grouped.items()):
        rec = reconcile_group(grp, metric, microbench_preferred)
        reconciled[tt][tid][metric] = rec
        if rec["has_conflict"]:
            conflicts.append(
                {
                    "target_type": tt,
                    "target_id": tid,
                    "metric": metric,
                    "selected_value": rec["value"],
                    "winning_source_id": rec["winning_source_id"],
                    "winning_tier": rec["winning_tier"],
                    "all_claims": rec["all_claims"],
                }
            )

    # Convert defaultdicts to normal sorted dicts
    reconciled_clean = {
        tt: {tid: dict(sorted(metrics.items())) for tid, metrics in sorted(targets.items())}
        for tt, targets in reconciled.items()
    }

    # Load chip mappings
    mapping_files = sorted(MAPPINGS_DIR.glob("*.json"))
    if not mapping_files:
        print("[STEP 3 FAIL] No mapping files found under uarch_db/mappings/", file=sys.stderr)
        return 1

    chip_mappings: dict[str, dict] = {}
    errors: list[str] = []
    for mf in mapping_files:
        rel = mf.relative_to(REPO_ROOT).as_posix()
        data = json.loads(mf.read_text(encoding="utf-8"))
        for entry in data.get("chips", []):
            cid = entry["chip_id"]
            if cid in chip_mappings:
                errors.append(f"{rel}: duplicate chip_id '{cid}'")
            for sid in entry.get("source_ids", []):
                if sid not in valid_sources:
                    errors.append(f"{rel} ({cid}): unknown source_id '{sid}'")
            for cl in entry.get("cpu_clusters", []):
                uid = cl["uarch_id"]
                if uid not in reconciled_clean["cpu_uarch"]:
                    errors.append(f"{rel} ({cid}): unknown cpu uarch_id '{uid}'")
            gpu = entry.get("gpu")
            if gpu and gpu.get("uarch_id"):
                guid = gpu["uarch_id"]
                if guid not in reconciled_clean["gpu_uarch"]:
                    errors.append(f"{rel} ({cid}): unknown gpu uarch_id '{guid}'")
            entry["_mapping_file"] = rel
            chip_mappings[cid] = entry

    all_inv_chips = inv["dieshot_chips"] + inv["report_only_chips"]
    inv_ids = {c["chip_id"] for c in all_inv_chips}
    missing = sorted(inv_ids - set(chip_mappings.keys()))
    extra = sorted(set(chip_mappings.keys()) - inv_ids)
    if missing:
        errors.append(f"Unmapped inventory chips ({len(missing)}): {missing[:20]}")
    if extra:
        errors.append(f"Mapping references unknown chips not in inventory ({len(extra)}): {extra[:20]}")

    # A chip claim cpu.<cluster_role>.<metric> shadows that metric only.
    for cid, claims_for_chip in reconciled_clean["chip"].items():
        roles = [cl["cluster_role"] for cl in chip_mappings.get(cid, {}).get("cpu_clusters", [])]
        for name in claims_for_chip:
            if name.startswith("cpu."):
                parts = name.split(".")
                if (len(parts) != 3 or roles.count(parts[1]) != 1
                        or parts[2] not in metric_dict["cpu_uarch_metrics"]):
                    errors.append(f"Ambiguous or unknown CPU override: {cid} {name}")

    if errors:
        print(f"[STEP 3 FAIL] {len(errors)} reconciliation/mapping error(s):", file=sys.stderr)
        for e in errors[:50]:
            print(f"  - {e}", file=sys.stderr)
        return 1

    # Assemble enriched chip records
    enriched_chips: list[dict] = []
    for base in all_inv_chips:
        cid = base["chip_id"]
        m = chip_mappings[cid]
        chip_claims = reconciled_clean["chip"].get(cid, {})

        # Attach full reconciled uarch snapshot to each cluster & GPU for effortless querying
        clusters_enriched = []
        total_cores = 0
        total_threads = 0
        provenance_ids = set(m.get("source_ids", []))
        for cl in m.get("cpu_clusters", []):
            uid = cl["uarch_id"]
            prefix = "cpu." + cl["cluster_role"] + "."
            overrides = {k[len(prefix):]: v for k, v in chip_claims.items() if k.startswith(prefix)}
            u_metrics = {**reconciled_clean["cpu_uarch"][uid], **overrides}
            for mv in u_metrics.values():
                provenance_ids.update(mv["all_source_ids"])
            tpc = cl.get("threads_per_core", 1)
            total_cores += cl["core_count"]
            total_threads += cl["core_count"] * tpc
            clusters_enriched.append(
                {
                    **cl,
                    "threads_per_core": tpc,
                    "uarch_metrics": {k: v["value"] for k, v in u_metrics.items()},
                    "chip_override_metrics": sorted(overrides),
                    "uarch_metric_tiers": {k: v["winning_tier"] for k, v in u_metrics.items()},
                    "uarch_source_ids": sorted({s for v in u_metrics.values() for s in v["all_source_ids"]}),
                }
            )

        gpu_enriched = None
        if m.get("gpu"):
            g = dict(m["gpu"])
            guid = g.get("uarch_id")
            if guid and guid in reconciled_clean["gpu_uarch"]:
                gm = reconciled_clean["gpu_uarch"][guid]
                for mv in gm.values():
                    provenance_ids.update(mv["all_source_ids"])
                g["uarch_metrics"] = {k: v["value"] for k, v in gm.items()}
                g["uarch_source_ids"] = sorted({s for v in gm.values() for s in v["all_source_ids"]})
            gpu_enriched = g

        for mv in chip_claims.values():
            provenance_ids.update(mv["all_source_ids"])

        enriched_chips.append(
            {
                **base,
                "lineage": m["lineage"],
                "chip_role": m["chip_role"],
                "parent_package_chip_id": m.get("parent_package_chip_id"),
                "component_tile_chip_ids": m.get("component_tile_chip_ids") or [],
                "cpu_total_cores": total_cores if clusters_enriched else None,
                "cpu_total_threads": total_threads if clusters_enriched else None,
                "cpu_clusters": clusters_enriched,
                "cache_hierarchy": m.get("cache_hierarchy") or {},
                "gpu": gpu_enriched,
                "npu_ai": m.get("npu_ai"),
                "memory": m.get("memory"),
                "special_specs": m.get("special_specs"),
                "transistors_billion": m.get("transistors_billion"),
                "mapping_notes": m.get("notes"),
                "mapping_file": m["_mapping_file"],
                "mapping_source_ids": m.get("source_ids", []),
                "chip_level_claims": chip_claims,
                "all_provenance_source_ids": sorted(provenance_ids),
            }
        )

    now = datetime.now(timezone.utc).isoformat()
    OUT_UARCHS.write_text(
        json.dumps(
            {
                "generated_at": now,
                "counts": {
                    "cpu_uarchs": len(reconciled_clean["cpu_uarch"]),
                    "gpu_uarchs": len(reconciled_clean["gpu_uarch"]),
                    "special_uarchs": len(reconciled_clean["special_uarch"]),
                    "chip_claim_targets": len(reconciled_clean["chip"]),
                    "total_conflicts": len(conflicts),
                },
                "reconciled": reconciled_clean,
                "conflicts": conflicts,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    OUT_CHIPS.write_text(
        json.dumps(
            {
                "generated_at": now,
                "total_chips": len(enriched_chips),
                "chips": enriched_chips,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    # Audit report
    lines = [
        "# Step 3 Audit: Multi-Source Claim Reconciliation & Conflict Log",
        "",
        f"- **Generated at (UTC)**: `{now}`",
        f"- **Reconciled CPU uArchs**: `{len(reconciled_clean['cpu_uarch'])}`",
        f"- **Reconciled GPU uArchs**: `{len(reconciled_clean['gpu_uarch'])}`",
        f"- **Reconciled Special uArchs**: `{len(reconciled_clean['special_uarch'])}`",
        f"- **Enriched Chips Mapped**: `{len(enriched_chips)}` / `{len(all_inv_chips)}` (100% coverage)",
        f"- **Multi-Source Conflicts Detected & Preserved**: `{len(conflicts)}`",
        "",
        "## Precedence Policy",
        "1. Default: `tier1_official` > `tier2_microbenchmark_re` > `tier3_tech_reference` > `tier4_prerelease_leak`",
        "2. OoO buffer & latency metrics (`microbenchmark_preferred_metrics` in `metric_dictionary.json`): exact `tier1_official` (`confirmed`) still wins, while exact `tier2_microbenchmark_re` (`measured`) outranks approximate `tier1_official` lower bounds (`estimated`, e.g. marketing `>650 ROB` vs empirically measured `680 ROB`).",
        "3. Within same precedence tier: `confirmed` > `measured` > `estimated` > `rumored` (tie-break: alphabetical `source_id`).",
        "4. Every dissenting source claim is retained in `step3_reconciled_uarchs.json` and listed below.",
        "",
        "## Detected Source Conflicts & Variant Differences",
        "",
    ]
    if not conflicts:
        lines.append("_No conflicts detected across independent sources._")
    else:
        lines += [
            "| Target Type | Target ID | Metric | Selected Value | Winning Source (Tier) | All Reported Values & Sources |",
            "|-------------|-----------|--------|----------------|-----------------------|-------------------------------|",
        ]
        for cf in conflicts:
            details = "; ".join(
                f"`{c['value']}` via `{c['source_id']}` ({c['source_tier']}"
                + (f", {c['qualifier']}" if c.get("qualifier") else "")
                + ")"
                for c in cf["all_claims"]
            )
            lines.append(
                f"| `{cf['target_type']}` | `{cf['target_id']}` | `{cf['metric']}` | `{cf['selected_value']}` | `{cf['winning_source_id']}` (`{cf['winning_tier']}`) | {details} |"
            )

    OUT_AUDIT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(
        f"[STEP 3 OK] Reconciled {len(reconciled_clean['cpu_uarch'])} CPU uarchs, "
        f"{len(reconciled_clean['gpu_uarch'])} GPU uarchs, {len(enriched_chips)} chips "
        f"({len(conflicts)} conflicts logged)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
