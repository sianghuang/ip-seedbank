#!/usr/bin/env python3
"""Step 2: Validate every independent source file and build the atomic claims ledger.

Checks:
  1. Every file under uarch_db/sources/**/*.json conforms to required schema fields.
  2. filename stem == source_id (1-to-1 bijection between source_id and standalone file).
  3. Globally unique source_ids.
  4. Non-local sources have a URL; local sources have an existing local_path.
  5. Every extracted claim has valid target_type, non-empty target_id, metric, value, evidence.
  6. Emits:
     - uarch_db/build/step2_claims_ledger.json
     - uarch_db/audit/step2_source_registry.md
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SOURCES_DIR = REPO_ROOT / "uarch_db" / "sources"
DICT_PATH = REPO_ROOT / "uarch_db" / "schemas" / "metric_dictionary.json"
OUT_JSON = REPO_ROOT / "uarch_db" / "build" / "step2_claims_ledger.json"
OUT_AUDIT = REPO_ROOT / "uarch_db" / "audit" / "step2_source_registry.md"

VALID_TIERS = {
    "tier1_official",
    "tier2_microbenchmark_re",
    "tier3_tech_reference",
    "tier4_prerelease_leak",
}
VALID_METHODS = {
    "official_vendor_spec",
    "official_trm_opt_manual",
    "official_whitepaper_hotchips",
    "microbenchmark_measurement",
    "die_shot_physical_analysis",
    "technical_encyclopedia",
    "press_analysis",
    "prerelease_report",
}
VALID_TARGET_TYPES = {"cpu_uarch", "gpu_uarch", "special_uarch", "chip"}
VALID_CONFIDENCES = {"confirmed", "measured", "estimated", "rumored"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{1,80}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def main() -> int:
    metric_dict = json.loads(DICT_PATH.read_text(encoding="utf-8"))
    known_cpu_metrics = set(metric_dict["cpu_uarch_metrics"].keys())
    known_gpu_metrics = set(metric_dict["gpu_uarch_metrics"].keys())

    source_files = sorted(SOURCES_DIR.rglob("*.json"))
    if not source_files:
        print("[STEP 2 FAIL] No source files found under uarch_db/sources/", file=sys.stderr)
        return 1

    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: dict[str, str] = {}
    sources_index: dict[str, dict] = {}
    claims: list[dict] = []

    for sf in source_files:
        rel = sf.relative_to(REPO_ROOT).as_posix()
        try:
            data = json.loads(sf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{rel}: invalid JSON: {exc}")
            continue

        req = ["source_id", "title", "publisher", "source_tier", "methodology", "accessed_date", "extracted_claims"]
        for k in req:
            if k not in data:
                errors.append(f"{rel}: missing required key '{k}'")
        if any(k not in data for k in req):
            continue

        sid = data["source_id"]
        if sid != sf.stem:
            errors.append(f"{rel}: source_id '{sid}' does not match filename stem '{sf.stem}'")
        if not ID_RE.match(sid):
            errors.append(f"{rel}: invalid source_id format '{sid}'")
        if sid in seen_ids:
            errors.append(f"{rel}: duplicate source_id '{sid}' (already in {seen_ids[sid]})")
        seen_ids[sid] = rel

        if data["source_tier"] not in VALID_TIERS:
            errors.append(f"{rel}: invalid source_tier '{data['source_tier']}'")
        if data["methodology"] not in VALID_METHODS:
            errors.append(f"{rel}: invalid methodology '{data['methodology']}'")
        if not DATE_RE.match(str(data["accessed_date"])):
            errors.append(f"{rel}: accessed_date must be YYYY-MM-DD, got '{data['accessed_date']}'")

        is_local = sf.parent.name == "local"
        if is_local:
            lp = data.get("local_path")
            if not lp or not (REPO_ROOT / lp).exists():
                errors.append(f"{rel}: local source missing valid local_path '{lp}'")
        else:
            if not data.get("url"):
                errors.append(f"{rel}: external source missing url")

        raw_claims = data.get("extracted_claims") or []
        if not raw_claims:
            errors.append(f"{rel}: extracted_claims is empty")

        sources_index[sid] = {
            "source_id": sid,
            "file_path": rel,
            "category": sf.parent.name,
            "title": data["title"],
            "publisher": data["publisher"],
            "authors": data.get("authors") or [],
            "url": data.get("url"),
            "local_path": data.get("local_path"),
            "published_date": data.get("published_date"),
            "accessed_date": data["accessed_date"],
            "source_tier": data["source_tier"],
            "methodology": data["methodology"],
            "notes": data.get("notes"),
            "claim_count": len(raw_claims),
        }

        for idx, c in enumerate(raw_claims):
            for ck in ("target_type", "target_id", "metric", "value", "evidence"):
                if ck not in c:
                    errors.append(f"{rel} claim[{idx}]: missing '{ck}'")
            if any(ck not in c for ck in ("target_type", "target_id", "metric", "value", "evidence")):
                continue
            tt = c["target_type"]
            tid = c["target_id"]
            metric = c["metric"]
            conf = c.get("confidence", "confirmed")
            if tt not in VALID_TARGET_TYPES:
                errors.append(f"{rel} claim[{idx}]: invalid target_type '{tt}'")
            if not ID_RE.match(tid):
                errors.append(f"{rel} claim[{idx}]: invalid target_id '{tid}'")
            if conf not in VALID_CONFIDENCES:
                errors.append(f"{rel} claim[{idx}]: invalid confidence '{conf}'")
            if tt == "cpu_uarch" and metric not in known_cpu_metrics:
                warnings.append(f"{rel} claim[{idx}]: non-standard cpu_uarch metric '{metric}'")
            if tt == "gpu_uarch" and metric not in known_gpu_metrics:
                warnings.append(f"{rel} claim[{idx}]: non-standard gpu_uarch metric '{metric}'")

            claims.append(
                {
                    "claim_uid": f"{sid}#{idx:03d}",
                    "source_id": sid,
                    "source_file": rel,
                    "source_tier": data["source_tier"],
                    "methodology": data["methodology"],
                    "target_type": tt,
                    "target_id": tid,
                    "metric": metric,
                    "value": c["value"],
                    "unit": c.get("unit"),
                    "qualifier": c.get("qualifier"),
                    "confidence": conf,
                    "evidence": c["evidence"],
                }
            )

    if errors:
        print(f"[STEP 2 FAIL] {len(errors)} schema/provenance error(s):", file=sys.stderr)
        for e in errors[:50]:
            print(f"  - {e}", file=sys.stderr)
        return 1

    tier_counts = Counter(s["source_tier"] for s in sources_index.values())
    cat_counts = Counter(s["category"] for s in sources_index.values())
    target_type_counts = Counter(c["target_type"] for c in claims)

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total_independent_sources": len(sources_index),
            "total_atomic_claims": len(claims),
            "sources_by_tier": dict(tier_counts),
            "sources_by_category": dict(cat_counts),
            "claims_by_target_type": dict(target_type_counts),
            "warnings_count": len(warnings),
        },
        "warnings": warnings,
        "sources": sources_index,
        "claims": claims,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Audit markdown
    OUT_AUDIT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Step 2 Audit: Independent Source Registry & Claims Validation",
        "",
        f"- **Generated at (UTC)**: `{payload['generated_at']}`",
        f"- **Independent Source Files Validated**: `{len(sources_index)}` (1 file = 1 distinct source)",
        f"- **Total Atomic Claims Extracted**: `{len(claims)}`",
        f"- **Schema Errors**: `0` | **Warnings**: `{len(warnings)}`",
        "",
        "## Sources by Trust Tier",
        "",
        "| Tier | Sources |",
        "|------|--------:|",
    ]
    for tier in ["tier1_official", "tier2_microbenchmark_re", "tier3_tech_reference", "tier4_prerelease_leak"]:
        lines.append(f"| `{tier}` | {tier_counts.get(tier, 0)} |")

    lines += [
        "",
        "## Complete Independent Source Registry",
        "",
        "| `source_id` | Tier | Category | Publisher | Claims | Source File | Reference URL / Local Path |",
        "|-------------|------|----------|-----------|-------:|-------------|----------------------------|",
    ]
    for sid in sorted(sources_index.keys()):
        s = sources_index[sid]
        ref = s["url"] or f"`{s['local_path']}`"
        if s["url"]:
            ref_md = f"[link]({s['url']})"
        else:
            ref_md = f"`{s['local_path']}`"
        lines.append(
            f"| `{sid}` | `{s['source_tier']}` | `{s['category']}` | {s['publisher']} | {s['claim_count']} | `{s['file_path']}` | {ref_md} |"
        )

    if warnings:
        lines += ["", "## Metric Dictionary Warnings", ""] + [f"- {w}" for w in warnings[:100]]

    OUT_AUDIT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[STEP 2 OK] Validated {len(sources_index)} independent sources and {len(claims)} atomic claims ({len(warnings)} warnings)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
