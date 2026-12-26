# `uarch_db` — Auditable Microarchitecture Enrichment & Multi-View Comparison System

本目錄為 `ip-seedbank` 的**非破壞性微架構補全、來源獨立歸檔與多視角比較系統**。

## 核心設計原則

1. **原始資料 100% 不可更動（Immutability）**
   - 根目錄下的 `kurnal_tsmc_dieshots.json`、`kurnal_free_reports_breakdown.json`、`images/` 與 `reports/` 完全不修改。
   - `pipeline/step0_verify_originals.py` 對上述全部 177 個原始檔案計算 SHA-256 並透過 `git status` 驗證零更動，輸出至 [audit/step0_immutability_report.md](audit/step0_immutability_report.md)。
2. **每一個資料出處獨立放置（1 File = 1 Independent Source）**
   - 每一份官方文件（Arm TRM、AMD SOG、Intel Hot Chips / Opt Manual、NVIDIA Whitepaper、Qualcomm / MediaTek / Xilinx / Ampere 規格書）、微基準量測報告（Chips and Cheese、Dougall Johnson、AnandTech、Kurnal Insights PDF、Geekerwan）或技術參考站（WikiChip、TechPowerUp 等），都獨立存成單一檔案於 `sources/<tier_category>/<source_id>.json`。
   - 檔名即 `source_id`，禁止混放多筆來源。每條資料（atomic claim）均附 `target_id`、`metric`、`value`、`unit`、`confidence` 與 `evidence`（出處頁碼／摘要／依據）。
3. **每一步放置與分析都可供人工與程式檢查（Full Step-by-Step Auditability）**
   - `step0_verify_originals.py` → 原始資料 SHA-256 鎖定 → [audit/step0_immutability_report.md](audit/step0_immutability_report.md)
   - `step1_build_inventory.py` → 唯讀抽取 98 顆 Die Shot + 8 顆報告內額外晶片（共 106 顆）→ [audit/step1_inventory_report.md](audit/step1_inventory_report.md)
   - `step2_validate_sources.py` → 逐檔驗證所有獨立來源 Schema → [audit/step2_source_registry.md](audit/step2_source_registry.md)
   - `step3_reconcile.py` → 依明確優先權（`Tier 1 > Tier 2 > Tier 3 > Tier 4`）仲裁多來源數值，並**完整保留所有衝突／口徑差異** → [audit/step3_reconciliation_and_conflicts.md](audit/step3_reconciliation_and_conflicts.md)
   - `step4_analyze.py` → 結合 Kurnal 實測物理面積與微架構參數，計算衍生指標（如 `ROB/mm²`、`ROB/Decode`、世代增幅）並執行數值合理性驗證 → [audit/step4_validation_and_derived_math.md](audit/step4_validation_and_derived_math.md)
   - `step5_generate_views.py` → 由 `build/` 中繼資料 100% 自動產出所有比較視角（無人工手填數字）
   - `tests/test_audit_integrity.py` → 自動化完整性、不可變性與出處參照測試
4. **多視角比較（Multiple Views）**
   - [views/01_master_chip_matrix.md](views/01_master_chip_matrix.md) — 全 106 顆晶片總覽矩陣
   - [views/02_cpu_uarch_comparison.md](views/02_cpu_uarch_comparison.md) — 全 CPU 核心微架構橫向對比（Decode / ROB / Dispatch / PRF / IQ / LDQ-STQ / L1 / L2）
   - [views/03_gpu_uarch_comparison.md](views/03_gpu_uarch_comparison.md) — GPU 微架構（SM / CU / Xe-Core）與繪圖晶片對比
   - [views/04_generational_evolution.md](views/04_generational_evolution.md) — 各產品線世代演進與增幅（Apple A/M、Snapdragon、Dimensity、Kirin、Xring、AMD Zen/RDNA、Intel Tiles、NVIDIA）
   - [views/05_process_node_and_area_efficiency.md](views/05_process_node_and_area_efficiency.md) — 製程節點（N7→N2P）× 物理核心面積效率（`ROB/mm²`、`Cache/100mm²`）
   - [views/06_domain_comparisons.md](views/06_domain_comparisons.md) — 依應用領域分類（手機、筆電/桌機、GPU、車用 AI、Modem / Switch / FPGA / Console）
   - [views/07_cache_and_memory_hierarchy.md](views/07_cache_and_memory_hierarchy.md) — 快取階層（L1/L2/L3/SLC/MALL）與記憶體匯流排專題
   - [views/08_coverage_confidence_and_provenance.md](views/08_coverage_confidence_and_provenance.md) — 覆蓋率、可信度層級與尚未公開欄位透明揭露
   - [views/dashboard.html](views/dashboard.html) — 離線可開互動式多視角探索面板（含搜尋、篩選、排序、散佈圖與點擊單一晶片/核心追查每筆出處）
   - `views/csv/` — `master_chips.csv`、`cpu_uarchs.csv`、`gpu_uarchs.csv`、`claims_ledger.csv`

## 一鍵重現與驗證

```bash
python3 uarch_db/pipeline/run_all.py
```
