#!/usr/bin/env python3
"""Automated integrity & auditability test suite for uarch_db."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
UARCH_DB = REPO_ROOT / "uarch_db"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def test_originals_untouched() -> None:
    manifest = json.loads((UARCH_DB / "build" / "step0_original_manifest.json").read_text(encoding="utf-8"))
    for rel, meta in manifest["files"].items():
        p = REPO_ROOT / rel
        assert p.exists(), f"Original file missing: {rel}"
        assert p.stat().st_size == meta["size_bytes"], f"Original file size changed: {rel}"
        if rel.endswith(".json") or rel.endswith(".pdf"):
            assert sha256_file(p) == meta["sha256"], f"Original file checksum changed: {rel}"
    res = subprocess.run(
        ["git", "status", "--porcelain", "--", "kurnal_tsmc_dieshots.json", "kurnal_free_reports_breakdown.json", "reports", "images"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert res.stdout.strip() == "", f"Git reports modified original files:\n{res.stdout}"


def test_independent_sources_one_per_file() -> None:
    ledger = json.loads((UARCH_DB / "build" / "step2_claims_ledger.json").read_text(encoding="utf-8"))
    source_files = sorted((UARCH_DB / "sources").rglob("*.json"))
    assert len(source_files) == len(ledger["sources"]), "Source file count must match ledger source count"
    for sf in source_files:
        data = json.loads(sf.read_text(encoding="utf-8"))
        assert data["source_id"] == sf.stem, f"Filename stem mismatch: {sf}"
        assert len(data["extracted_claims"]) >= 1, f"Empty source file: {sf}"
        pub = data["publisher"]
        assert " / " not in pub and " & " not in pub, f"Mixed multi-publisher source file detected: {sf} ({pub})"


def test_full_chip_coverage_and_provenance() -> None:
    inv = json.loads((UARCH_DB / "build" / "step1_inventory.json").read_text(encoding="utf-8"))
    enriched = json.loads((UARCH_DB / "build" / "step3_enriched_chips.json").read_text(encoding="utf-8"))
    ledger = json.loads((UARCH_DB / "build" / "step2_claims_ledger.json").read_text(encoding="utf-8"))
    valid_sids = set(ledger["sources"].keys())

    assert inv["counts"]["dieshot_chips"] == 98
    assert enriched["total_chips"] == inv["counts"]["total_chips"]

    for chip in enriched["chips"]:
        assert chip["all_provenance_source_ids"], f"No provenance on {chip['chip_id']}"
        for sid in chip["all_provenance_source_ids"]:
            assert sid in valid_sids, f"Dangling source_id {sid} on {chip['chip_id']}"


def test_reconciliation_policy_and_conflicts_preserved() -> None:
    uarchs = json.loads((UARCH_DB / "build" / "step3_reconciled_uarchs.json").read_text(encoding="utf-8"))
    oryon1_rob = uarchs["reconciled"]["cpu_uarch"]["qualcomm_oryon_gen1"]["rob_entries"]
    assert oryon1_rob["value"] == 680, f"Expected measured 680 ROB for Oryon Gen 1, got {oryon1_rob['value']}"
    assert oryon1_rob["has_conflict"] is True, "Hot Chips >650 vs C&C 680 conflict must be preserved"
    assert len(oryon1_rob["all_claims"]) >= 2

    firestorm_fp = uarchs["reconciled"]["cpu_uarch"]["apple_firestorm_p"]["fp_vec_pipes"]
    assert firestorm_fp["value"] == 4, "Official Tier 1 confirmed 4 FP pipes must win on Firestorm"
    assert firestorm_fp["has_conflict"] is True, "DougallJ 6-slot conflict must be preserved"


def test_physical_core_area_role_alignment() -> None:
    analysis = json.loads((UARCH_DB / "build" / "step4_analysis.json").read_text(encoding="utf-8"))
    by_id = {d["chip_id"]: d for d in analysis["derived_chips"]}
    sm8850 = by_id["qualcomm-8elite-gen5sm8850"]
    assert sm8850["measured_primary_core_area_mm2"] is None, (
        f"Regression: SM8850 M-Core area must NEVER be paired with Prime core ROB ({sm8850['measured_primary_core_area_mm2']})"
    )
    assert sm8850["rob_per_mm2_core"] is None
    sec = [s for s in analysis["secondary_core_areas"] if s["chip_id"] == "qualcomm-8elite-gen5sm8850"]
    assert len(sec) == 1 and sec[0]["area_mm2"] == 1.0, "SM8850 M-Core 1.0 mm2 must appear in secondary_core_areas"


def test_view2_classification_and_formatting() -> None:
    v2 = (UARCH_DB / "views" / "02_cpu_uarch_comparison.md").read_text(encoding="utf-8")
    sec1, sec2 = v2.split("## 2.2 ")
    assert "`apple_everest_p`" in sec1, "Regression: apple_everest_p must be in Section 2.1 (P-Cores), not 2.2"
    assert "—c" not in v2, "Formatting glitch: '—c' found in View 2"
    assert "—×—b" not in v2, "Formatting glitch: '—×—b' found in View 2"
    assert "— (—)" not in v2, "Formatting glitch: '— (—)' found in View 2"


def test_all_views_audits_and_csv_counts() -> None:
    required_audits = [
        "step0_immutability_report.md",
        "step1_inventory_report.md",
        "step2_source_registry.md",
        "step3_reconciliation_and_conflicts.md",
        "step4_validation_and_derived_math.md",
    ]
    for a in required_audits:
        p = UARCH_DB / "audit" / a
        assert p.exists() and p.stat().st_size > 200, f"Missing/empty audit: {a}"

    required_views = [
        "01_master_chip_matrix.md",
        "02_cpu_uarch_comparison.md",
        "03_gpu_uarch_comparison.md",
        "04_generational_evolution.md",
        "05_process_node_and_area_efficiency.md",
        "06_domain_comparisons.md",
        "07_cache_and_memory_hierarchy.md",
        "08_coverage_confidence_and_provenance.md",
        "dashboard.html",
        "csv/master_chips.csv",
        "csv/cpu_uarchs.csv",
        "csv/gpu_uarchs.csv",
        "csv/claims_ledger.csv",
    ]
    for v in required_views:
        p = UARCH_DB / "views" / v
        assert p.exists() and p.stat().st_size > 200, f"Missing/empty view: {v}"

    analysis = json.loads((UARCH_DB / "build" / "step4_analysis.json").read_text(encoding="utf-8"))
    uarchs = json.loads((UARCH_DB / "build" / "step3_reconciled_uarchs.json").read_text(encoding="utf-8"))
    ledger = json.loads((UARCH_DB / "build" / "step2_claims_ledger.json").read_text(encoding="utf-8"))

    def csv_rows(rel: str) -> int:
        with (UARCH_DB / "views" / rel).open(encoding="utf-8") as f:
            return sum(1 for _ in csv.DictReader(f))

    assert csv_rows("csv/master_chips.csv") == len(analysis["derived_chips"])
    assert csv_rows("csv/cpu_uarchs.csv") == len(uarchs["reconciled"]["cpu_uarch"])
    assert csv_rows("csv/gpu_uarchs.csv") == len(uarchs["reconciled"]["gpu_uarch"])
    assert csv_rows("csv/claims_ledger.csv") == len(ledger["claims"])


def test_dashboard_html_valid_embedded_json() -> None:
    html = (UARCH_DB / "views" / "dashboard.html").read_text(encoding="utf-8")
    m = re.search(r"const DATA = (\{.*?\});\nconst TAB_DEFS", html, re.S)
    assert m is not None, "Could not locate embedded DATA JSON in dashboard.html"
    blob = m.group(1).replace("<\\/", "</")
    data = json.loads(blob)
    assert data["summary"]["total_chips_analyzed"] == 106
    assert len(data["derived_chips"]) == 106
    assert len(data["sources"]) == data["summary"]["total_sources"]
    assert "secondary_core_areas" in data


def test_cpu_cluster_exports() -> None:
    def read(rel):
        return json.loads((UARCH_DB / rel).read_text(encoding="utf-8"))

    dictionary = read("schemas/metric_dictionary.json")["cpu_uarch_metrics"]
    ledger = read("build/step2_claims_ledger.json")
    claims = {c["claim_uid"]: c for c in ledger["claims"]}
    arches = read("build/step3_reconciled_uarchs.json")["reconciled"]["cpu_uarch"]
    chips = read("build/step3_enriched_chips.json")["chips"]
    with (UARCH_DB / "views/csv/cpu_clusters.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    by_role = {(r["chip_id"], r["cluster_role"]): r for r in rows}
    mapped = {(c["chip_id"], cl["cluster_role"]): cl
              for path in (UARCH_DB / "mappings").glob("*.json")
              for c in read(path)["chips"] for cl in c.get("cpu_clusters", [])}
    assert len(by_role) == len(rows) and by_role.keys() == mapped.keys()
    index = (UARCH_DB / "views/09_cpu_clusters.md").read_text(encoding="utf-8")
    evidence = (UARCH_DB / "views/10_cpu_evidence.md").read_text(encoding="utf-8")
    assert index.count("](../../uarch_db/mappings/") == len(rows)
    assert all(f"## {anchor}\n" in evidence
               for anchor in re.findall(r"10_cpu_evidence.md#([^)]+)", index))
    for chip in chips:
        cid = chip["chip_id"]
        for cl in chip["cpu_clusters"]:
            role, uid = cl["cluster_role"], cl["uarch_id"]
            row = by_role[cid, role]
            assert uid == row["uarch_id"] == mapped[cid, role]["uarch_id"]
            assert int(row["core_count"]) == mapped[cid, role]["core_count"]
            active = dict(arches[uid])
            for key in cl["chip_override_metrics"]:
                active[key] = chip["chip_level_claims"][f"cpu.{role}.{key}"]
            assert active.keys() <= dictionary.keys()
            assert {k: v["value"] for k, v in active.items()} == cl["uarch_metrics"]
            assert set(row["claim_uids"].split(";")) == {v["winning_claim_uid"] for v in active.values()}
            for k in dictionary:
                if k not in active:
                    assert row[k] == ""
                    continue
                mv = active[k]
                claim = claims[mv["winning_claim_uid"]]
                assert row[k] == str(claim["value"]) == str(mv["value"])
                assert claim["source_id"] in cl["uarch_source_ids"]
                if k in cl["chip_override_metrics"]:
                    assert (claim["target_type"], claim["target_id"], claim["metric"]) == ("chip",cid,f"cpu.{role}.{k}")
                else:
                    assert (claim["target_type"], claim["target_id"], claim["metric"]) == ("cpu_uarch",uid,k)
            if uid.startswith("amd_zen"):
                assert row["l2i_tlb_entries"] and row["l2d_tlb_entries"] and not row["l2_tlb_entries"]
            if uid == "arm_cortex_r5f":
                assert not row["l1i_tlb_entries"] and not row["l1d_tlb_entries"]

    assert by_role["apple-a14-apl1w01","p_core"]["l1d_tlb_entries"] == "256"
    assert by_role["apple-m1-apl1102","p_core"]["l1d_tlb_entries"] == "160"
    assert by_role["apple-m4-apl1206","e_core"]["l2_tlb_measured_pages"] == "1024"
    assert by_role["apple-m4-apl1206","e_core"]["l2_tlb_entries"] == "2048"
    assert [by_role["qualcomm-8elite-extreme-gen6sm8975",r]["decode_width"]
            for r in ("prime","big","mid")] == ["9","5","5"]
    for role in ("p_core","e_core","lp_e"):
        assert ("intel-meteor-lake-package",role) in by_role
    assert [by_role["mediatek-dimensity-9600-pro-mt6995",r]["l2_cache_kb_per_core"]
            for r in ("big","mid")] == ["1024","512"]


def main() -> int:
    tests = [
        test_originals_untouched,
        test_independent_sources_one_per_file,
        test_full_chip_coverage_and_provenance,
        test_reconciliation_policy_and_conflicts_preserved,
        test_physical_core_area_role_alignment,
        test_view2_classification_and_formatting,
        test_all_views_audits_and_csv_counts,
        test_dashboard_html_valid_embedded_json,
        test_cpu_cluster_exports,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"[TESTS OK] All {len(tests)} integrity checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
