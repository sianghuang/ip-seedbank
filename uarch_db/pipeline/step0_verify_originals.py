#!/usr/bin/env python3
"""Step 0: Record and verify SHA-256 checksums of ALL original repository files.

Guarantees that the enrichment pipeline NEVER modifies any original data
(kurnal_tsmc_dieshots.json, kurnal_free_reports_breakdown.json, images/*, reports/*).
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = REPO_ROOT / "uarch_db" / "build" / "step0_original_manifest.json"
AUDIT_PATH = REPO_ROOT / "uarch_db" / "audit" / "step0_immutability_report.md"

ORIGINAL_TARGETS = [
    "kurnal_tsmc_dieshots.json",
    "kurnal_free_reports_breakdown.json",
    "reports",
    "images",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_original_files() -> list[Path]:
    files: list[Path] = []
    for target in ORIGINAL_TARGETS:
        p = REPO_ROOT / target
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if child.is_file():
                    files.append(child)
    return sorted(files, key=lambda x: x.relative_to(REPO_ROOT).as_posix())


def git_check_originals() -> tuple[bool, str]:
    """Verify via git diff against initial commit that no original file changed."""
    try:
        res = subprocess.run(
            ["git", "status", "--porcelain", "--"] + ORIGINAL_TARGETS,
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        dirty = res.stdout.strip()
        return (dirty == ""), dirty
    except Exception as exc:
        return False, f"git check failed: {exc}"


def main() -> int:
    files = collect_original_files()
    current_entries: dict[str, dict] = {}
    total_bytes = 0
    for f in files:
        rel = f.relative_to(REPO_ROOT).as_posix()
        size = f.stat().st_size
        total_bytes += size
        current_entries[rel] = {
            "size_bytes": size,
            "sha256": sha256_file(f),
        }

    git_clean, git_dirty_output = git_check_originals()

    baseline_status = "created_baseline"
    diffs: list[str] = []
    if MANIFEST_PATH.exists():
        old = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        old_files = old.get("files", {})
        if old_files == current_entries:
            baseline_status = "verified_identical"
        else:
            baseline_status = "MISMATCH_DETECTED"
            old_keys = set(old_files)
            new_keys = set(current_entries)
            for k in sorted(old_keys - new_keys):
                diffs.append(f"DELETED: {k}")
            for k in sorted(new_keys - old_keys):
                diffs.append(f"ADDED_IN_ORIGINAL_SCOPE: {k}")
            for k in sorted(old_keys & new_keys):
                if old_files[k] != current_entries[k]:
                    diffs.append(f"MODIFIED: {k}")
    else:
        MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "original_scope": ORIGINAL_TARGETS,
            "total_files": len(current_entries),
            "total_bytes": total_bytes,
            "files": current_entries,
        }
        MANIFEST_PATH.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )

    AUDIT_PATH.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Step 0 Audit: Original Data Immutability Report",
        "",
        f"- **Checked at (UTC)**: `{datetime.now(timezone.utc).isoformat()}`",
        f"- **Protected scope**: `{', '.join(ORIGINAL_TARGETS)}`",
        f"- **Original files hashed**: `{len(current_entries)}` (`{total_bytes / (1024 * 1024):.2f} MiB`)",
        f"- **SHA-256 manifest status**: `{baseline_status}`",
        f"- **Git working-tree clean on originals**: `{'PASS' if git_clean else 'FAIL'}`",
        "",
        "## Key Original Files Checksums",
        "",
        "| File | Size (bytes) | SHA-256 |",
        "|------|-------------:|---------|",
    ]
    for key in [
        "kurnal_tsmc_dieshots.json",
        "kurnal_free_reports_breakdown.json",
        "reports/A19Pro-Report-analyzeV1.pdf",
        "reports/AppleC1+N1.pdf",
        "reports/D9500-V1.pdf",
        "reports/Li-auto-M100Ultra-OnChip.pdf",
        "reports/NVIDIAGPUSM.pdf",
    ]:
        if key in current_entries:
            e = current_entries[key]
            lines.append(f"| `{key}` | {e['size_bytes']:,} | `{e['sha256']}` |")

    if diffs:
        lines += ["", "## Detected Discrepancies", ""] + [f"- {d}" for d in diffs]
    if not git_clean:
        lines += ["", "## Git Dirty Output", "```", git_dirty_output, "```"]

    AUDIT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")

    if baseline_status == "MISMATCH_DETECTED" or not git_clean:
        print(f"[STEP 0 FAIL] baseline={baseline_status} git_clean={git_clean}", file=sys.stderr)
        return 1

    print(
        f"[STEP 0 OK] {len(current_entries)} original files verified untouched "
        f"(manifest={baseline_status}, git_clean={git_clean})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
