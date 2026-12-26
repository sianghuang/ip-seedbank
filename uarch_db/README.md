# `uarch_db` — Auditable Microarchitecture Enrichment & Multi-View Comparison System

本目錄為 `ip-seedbank` 的**非破壞性微架構補全、來源獨立歸檔與多視角比較系統**。

## 逐晶片查 CPU

- [晶片 × 核心群組](views/09_cpu_clusters.md) 依角色、頻率組和 L2 配置分列。點核心看通用值，點「特例」看該顆晶片的差異。
- [全部 88 個欄位的 CSV](views/csv/cpu_clusters.csv) 可直接依 `chip_id`、`cluster_role` 篩選。[微架構 CSV](views/csv/cpu_uarchs.csv) 只放通用值。
- [逐欄證據](views/10_cpu_evidence.md) 可查來源、信心等級和適用範圍。[來源紀錄](views/csv/claims_ledger.csv) 收錄各家說法，包含未採用值。
- 下載 [dashboard.html](views/dashboard.html) 後用瀏覽器開啟「逐晶片 CPU / TLB」。可加選任一規格欄、隱藏推估、點核心查看缺項及原文。搜尋可用 `mt6993`、`A725`、`Zen 5c` 或 `Meteor Lake package`。

### 資料範圍與核對方式

2026-12-26 版本包含 77 筆有 CPU mapping 的晶片紀錄、165 個群組與 60 種通用核心。封裝和 tile 保留不同紀錄。原清單另有 29 筆無 CPU mapping，包含 GPU、週邊及核心配置未確認的 MT9802、Kirin 815 ES。未猜測其 CPU。分組採用既有 mapping，沒有重新認證每款 SKU 的核心數、頻率與快取。

1. 用 [mappings](mappings) 核對角色與實際 L2。相同 IP 可能有不同的私有 L2、共享方式或頻率。`core_variant` 標示 Zen 4c、Zen 5c 與 A78AE 這類沿用通用核心資料的變體。
2. [核心與晶片主張](build/step3_reconciled_uarchs.json) 中，先看 `reconciled.chip[chip_id]["cpu.<role>.<metric>"]`，缺少時再查 `reconciled.cpu_uarch[uarch_id][metric]`。可從 `winning_claim_uid` 查回來源檔的 `extracted_claims` 零起算索引。參照 `all_claims` 可檢視衝突。
3. [逐群組 JSON](build/step3_enriched_chips.json) 的 `cpu_clusters[].uarch_metrics` 已套用特例。CSV 的 `claim_uids` 對應該列所有採用值，可和 ledger 以 `claim_uid` 連接。CSV 的空白表示無值或不適用，數字 0 表示明確記錄為 0。
4. `estimated_metrics` 包含推估與傳聞，`conflict_metrics` 表示同範圍內數值不同。`confirmed` 是該來源的證據分級。舊資料仍有彙整來源和舊轉址，未逐項重新驗證。新來源包含原廠文件、鏡像、二手整理與量測，不應僅以來源筆數視為交叉驗證。
5. 既有總覽的 coverage 使用主核心子集。請以 [各欄覆蓋率](views/09_cpu_clusters.md#各欄覆蓋率) 判讀所有群組。缺項包括 Apple A19/A20、Oryon 2/4 及部分 Intel P 核的 TLB。沒有把未公開容量填成 0。

### 建模時要保留的口徑

- Zen 的 `l2i_tlb_entries` 與 `l2d_tlb_entries` 分開。舊版把資料側放在 unified 欄位，現在已移正。Arm 小頁預設、縮面積可選陣列和中頁陣列分列。A510/A520 的共享容量取決於單核或雙核配置。R5F 在 Versal 上用 MPU。
- A14 與 M1 共享 Firestorm 名稱，P 核 L1 DTLB 分別為 256 與 160。M4 E 核的 2,048 筆名目值與實測約 1,024 頁的轉折點分欄保留。不可把頁數直接換算成實體 entries。
- `dispatch_mops`、`dispatch_uops`、`decode_width` 分別記錄。原有 `rename_dispatch_width` 保留舊口徑。Apple 的 ROB filler 測值、可用暫存器數與實體 ROB/PRF 容量也分列。
- C2-Pro 依 Arm 公布的 C1-Pro 設計沿用關係提供參考值。Oryon 3 的部分指標來自 X2 Elite，不保證相同於手機或車用配置。ISARef 佇列值為模型推估。D9500 的 ROB 值來自社群實測估算，A20 Pro 的 L1 快取角色歸屬有衝突。這些值及由其衍生的面積效率都需連同來源判讀。

在 repo 根目錄可用以下指令核對天璣 9500 所有群組。

```bash
python3 - <<'PY'
import csv
with open('uarch_db/views/csv/cpu_clusters.csv', encoding='utf-8', newline='') as f:
    for r in csv.DictReader(f):
        if r['chip_id'] == 'mediatek-dimensity-9500-mt6993':
            print(*(r[k] for k in ['cluster_role', 'uarch_id', 'core_count',
                  'l1i_tlb_entries', 'l1d_tlb_entries', 'l2_tlb_entries', 'estimated_metrics']))
PY
```

## 核心設計原則

1. **原始資料 100% 不可更動（Immutability）**
   - 根目錄下的 `kurnal_tsmc_dieshots.json`、`kurnal_free_reports_breakdown.json`、`images/` 與 `reports/` 完全不修改。
   - `pipeline/step0_verify_originals.py` 對上述全部 177 個原始檔案計算 SHA-256 並透過 `git status` 驗證零更動，輸出至 [audit/step0_immutability_report.md](audit/step0_immutability_report.md)。
2. **每一個資料出處獨立放置（1 File = 1 Independent Source）**
   - 新增資料時，每一份官方文件（Arm TRM、AMD SOG、Intel Hot Chips / Opt Manual、NVIDIA Whitepaper、Qualcomm / MediaTek / Xilinx / Ampere 規格書）、微基準量測報告（Chips and Cheese、Dougall Johnson、AnandTech、Kurnal Insights PDF、Geekerwan）或技術參考站（WikiChip、TechPowerUp 等），都獨立存成單一檔案於 `sources/<tier_category>/<source_id>.json`。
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
