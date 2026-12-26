# View 8: Data Coverage, Confidence & Provenance Audit (資料覆蓋率、可信度與來源稽核)

本視角提供完整透明的資料可信度檢查：哪些參數來自官方手冊、哪些來自微基準量測、哪些新晶片（如 2026 年剛發表晶片）的內部 ROB 尚未公開（誠實標註為未公開而非臆測），以及每份獨立來源的檔案位置。

## 8.1 Overall Pipeline Metrics

- **Independent Source Files (1 file = 1 source)**: `71`
- **Atomic Claims Extracted & Validated**: `1197`
- **Total Chips Covered**: `106` (`98` TSMC dieshots + `8` report-only chips)
- **CPU Chips with Decode Width**: `74 / 77`
- **CPU Chips with ROB Entries**: `68 / 77`
- **Mean Applicable Completeness**: `94.0%`
- **Multi-Source Conflicts Preserved & Logged**: `11`

## 8.2 Source Trust Tier Distribution

| Tier | Description | Independent Source Files |
|------|-------------|-------------------------:|
| `tier1_official` | Official vendor specs, Arm TRMs, AMD SOG, Intel Opt Manual / Hot Chips, NVIDIA Whitepapers | 31 |
| `tier2_microbenchmark_re` | Rigorous microbenchmarks & physical die teardowns (Chips and Cheese, Dougall Johnson, AnandTech, Kurnal Insights, Geekerwan) | 30 |
| `tier3_tech_reference` | Technical references (WikiChip, TechPowerUp, Notebookcheck, Wikipedia verified summaries) | 10 |
| `tier4_prerelease_leak` | Pre-release / early architectural disclosures where official deep-dives are not yet published | 0 |

## 8.3 Explicitly Undisclosed / Pending Internal OoO Parameters (Transparent Gap List)

以下 CPU 晶片或核心由於屬最新世代（如 2026 晶片）或廠商未公開且尚無公開微基準量測，我們刻意保留 `ROB` 或 `Decode Width` 為未公開 (`—`)，絕不捏造數值：

| Chip | Year | Primary CPU uArch | Decode Width | ROB | Highest Source Tier | Notes |
|------|-----:|-------------------|-------------:|----:|---------------------|-------|
| **Apple A20 Pro (APL1Y01)** | 2026 | `apple_a20_p` | — | — | `tier1_official` | TSMC N2 GAA (launched 2026-09-13). P-core 2.497 mm2 excl L2, E-core 0.789 mm2 excl L2 per Kurnal. Internal decode/ROB undisclosed as of Dec 2026. |
| **MediaTek Dimensity 9600 Pro (MT6995)** | 2026 | `arm_c2_ultra` | 10 | — | `tier1_official` | TSMC N2P (launched 2026-09-15). Kurnal measures C2-Ultra+L2 = 3.02 mm2. Public Arm C2-Ultra/C2-Pro TRMs & ROB not yet published as of Dec 2026. |
| **Qualcomm Snapdragon 8 Elite Extreme Gen6(SM8975)** | 2026 | `qualcomm_oryon_gen4` | — | — | `tier1_official` | TSMC N2P (Sep 2026). Kurnal measures L-core 2.052 mm2, M-cores 1.005/0.922 mm2 excl L2. Internal Oryon Gen 4 decode/ROB undisclosed as of Dec 2026. |
| **Xiaomi Xring O3** | 2026 | `arm_c1_ultra` | 10 | — | `tier1_official` | TSMC N3P/N3E (2026); Kurnal physical die 138.35 mm2 (press reports ~133 mm2). C1-Ultra+L2 = 3.054 mm2. Exact Arm C1-Ultra ROB undisclosed by Arm. |
| **Apple A19 Pro(APL1V12)** | 2025 | `apple_a19_p` | — | — | `tier1_official` | TSMC N3P (2025). Exact P/E internal decode width & ROB not independently microbenchmarked yet (rejected low-quality blog rumors). |
| **MediaTek Dimensity 9500 (MT6993)** | 2025 | `arm_c1_ultra` | 10 | — | `tier1_official` | TSMC N3P (2025). Kurnal die_analysis measures C1-Ultra+L2 = 3.225 mm2 (PDF report p.25 measures 3.259 mm2 incl. 2MiB L2). Exact Arm C1-Ultra ROB count undisclosed by Arm (+25% OoO window vs X925, ~2,000 in-flight). |
| **Qualcomm Snapdragon 7Gen3（SM7550)** | 2024 | `arm_cortex_a715` | 5 | — | `tier1_official` | Arm Cortex-A715 internal ROB is not disclosed by Arm TRM. |
| **Qualcomm Snapdragon Wear W5+Gen1( W5100)** | 2022 | `arm_cortex_a53` | 2 | — | `tier1_official` | In-order quad Cortex-A53 wearable SoC (ROB N/A for in-order). |
| **Qualcomm 7Gen4** | — | `arm_cortex_a720` | 5 | — | `tier1_official` | SM7750; Arm Cortex-A720 exact ROB is not disclosed by Arm TRM. |

## 8.4 How to Audit Every Step Yourself

1. **Step 0 (Immutability)**: [step0_immutability_report.md](../audit/step0_immutability_report.md) — SHA-256 verification of all 177 untouched original files.
2. **Step 1 (Inventory)**: [step1_inventory_report.md](../audit/step1_inventory_report.md) — Read-only extraction of 98 dieshot + 8 report-only chips.
3. **Step 2 (Independent Sources)**: [step2_source_registry.md](../audit/step2_source_registry.md) — Every standalone source JSON file under `uarch_db/sources/`.
4. **Step 3 (Reconciliation & Conflicts)**: [step3_reconciliation_and_conflicts.md](../audit/step3_reconciliation_and_conflicts.md) — Deterministic arbitration rules and every dissenting claim.
5. **Step 4 (Derived Math & Validation)**: [step4_validation_and_derived_math.md](../audit/step4_validation_and_derived_math.md) — Exact formulas and automated numerical sanity checks.
6. **Re-run Everything**: `python3 uarch_db/pipeline/run_all.py`
