#!/usr/bin/env python3
"""Run the complete auditable uarch enrichment pipeline end-to-end (Steps 0..5 + Tests)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PIPELINE_DIR = Path(__file__).resolve().parent
TESTS_DIR = PIPELINE_DIR.parent / "tests"

STEPS = [
    PIPELINE_DIR / "step0_verify_originals.py",
    PIPELINE_DIR / "step1_build_inventory.py",
    PIPELINE_DIR / "step2_validate_sources.py",
    PIPELINE_DIR / "step3_reconcile.py",
    PIPELINE_DIR / "step4_analyze.py",
    PIPELINE_DIR / "step5_generate_views.py",
    TESTS_DIR / "test_audit_integrity.py",
]


def main() -> int:
    for script in STEPS:
        print(f"\n=== Running {script.relative_to(PIPELINE_DIR.parents[1])} ===")
        res = subprocess.run([sys.executable, str(script)], check=False)
        if res.returncode != 0:
            print(f"[PIPELINE ABORTED] {script.name} exited with code {res.returncode}", file=sys.stderr)
            return res.returncode
    print("\n=== ALL PIPELINE STEPS & INTEGRITY TESTS PASSED ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
