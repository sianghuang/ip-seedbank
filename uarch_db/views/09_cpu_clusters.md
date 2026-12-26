# 逐晶片 CPU 規格

**77 筆含 CPU 的晶片紀錄 · 165 個群組 · 60 種微架構 · 88 個規格欄位**

[完整 CSV](csv/cpu_clusters.csv) · [欄位來源](10_cpu_evidence.md) · [衝突紀錄](../audit/step3_reconciliation_and_conflicts.md) · [離線查詢](dashboard.html)

點晶片查 mapping，點核心查 IP，點「特例」查該群組優先採用值。同一 IP 可有多個頻率群組。封裝、晶粒與工程樣本保留原始粒度，請勿直接加總。

「—」缺資料，N/A 不適用，≈ 推估，⚠ 來源有歧異。快取為 KiB，TLB 為 entries。L2 TLB 預設為 I/D 共用，分離式另標 I、D。M 是額外中頁或次級陣列。小核 2C 為雙核複合體配置。晶片 L2 欄位的共享容量只計一次。

本表含核心 IP 參考值與既有映射，不代表每款晶片都已量測。尤其 C2-Pro 借用 C1-Pro 設計，Oryon 3 部分數據來自 X2 Elite。A20 Pro P 核 L1 歸屬有爭議。

| 晶片 | 角色 | 核數 | 微架構 | GHz | Decode | ROB | L1 I / D | L2 | ITLB | DTLB | L2 TLB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [amd-cezanne](../../uarch_db/mappings/amd.json) | uniform | 8 | [amd_zen3](10_cpu_evidence.md#amd_zen3) | — | 4 | 256 | 32 / 32 | 512 / 核 | 64 | 64 | I 512 / D 2048 |
| [amd-phoenix1](../../uarch_db/mappings/amd.json) | uniform | 8 | [amd_zen4](10_cpu_evidence.md#amd_zen4) | — | 4 | 320 | 32 / 32 | 1024 / 核 | 64 | 72 | I 512 / D 3072 |
| [amd-phoenix2](../../uarch_db/mappings/amd.json) | big | 2 | [amd_zen4](10_cpu_evidence.md#amd_zen4) | — | 4 | 320 | 32 / 32 | 1024 / 核 | 64 | 72 | I 512 / D 3072 |
| [amd-phoenix2](../../uarch_db/mappings/amd.json) | mid | 4 | [amd_zen4](10_cpu_evidence.md#amd_zen4) · Zen 4c | — | 4 | 320 | 32 / 32 | 1024 / 核 | 64 | 72 | I 512 / D 3072 |
| [amd-rembrandt-r](../../uarch_db/mappings/amd.json) | uniform | 8 | [amd_zen3](10_cpu_evidence.md#amd_zen3) | — | 4 | 256 | 32 / 32 | 512 / 核 | 64 | 64 | I 512 / D 2048 |
| [amd-strix-halo-full-package](../../uarch_db/mappings/amd.json) | uniform | 16 | [amd_zen5](10_cpu_evidence.md#amd_zen5) | — | 8 | 448 | 32 / 48 | 1024 / 核 | 64 | 96 | I 2048 / D 4096 |
| [amd-strix-halo-zen5-cpu-die](../../uarch_db/mappings/amd.json) | uniform | 8 | [amd_zen5](10_cpu_evidence.md#amd_zen5) | — | 8 | 448 | 32 / 48 | 1024 / 核 | 64 | 96 | I 2048 / D 4096 |
| [amd-strix-point](../../uarch_db/mappings/amd.json) | big | 4 | [amd_zen5_mobile](10_cpu_evidence.md#amd_zen5_mobile) | — | 8 | 448 | 32 / 48 | 1024 / 核 | 64 | 96 | I 2048 / D 4096 |
| [amd-strix-point](../../uarch_db/mappings/amd.json) | mid | 8 | [amd_zen5_mobile](10_cpu_evidence.md#amd_zen5_mobile) · Zen 5c | — | 8 | 448 | 32 / 48 | 1024 / 核 | 64 | 96 | I 2048 / D 4096 |
| [amd-xbox-series-s-](../../uarch_db/mappings/amd.json) | uniform | 8 | [amd_zen2](10_cpu_evidence.md#amd_zen2) | 3.6 | 4 | 224 | 32 / 32 | 512 / 核 | 64 | 64 | I 512 / D 2048 |
| [amd-xbox-series-x](../../uarch_db/mappings/amd.json) | uniform | 8 | [amd_zen2](10_cpu_evidence.md#amd_zen2) | 3.8 | 4 | 224 | 32 / 32 | 512 / 核 | 64 | 64 | I 512 / D 2048 |
| [amd-zen4-cpu-die](../../uarch_db/mappings/amd.json) | uniform | 8 | [amd_zen4](10_cpu_evidence.md#amd_zen4) | — | 4 | 320 | 32 / 32 | 1024 / 核 | 64 | 72 | I 512 / D 3072 |
| [amd-zen5-cpu-die](../../uarch_db/mappings/amd.json) | uniform | 8 | [amd_zen5](10_cpu_evidence.md#amd_zen5) | — | 8 | 448 | 32 / 48 | 1024 / 核 | 64 | 96 | I 2048 / D 4096 |
| [ampere-altra-80c](../../uarch_db/mappings/others.json) | uniform | 80 | [arm_neoverse_n1](10_cpu_evidence.md#arm_neoverse_n1) | 3.3 | 4 | 128 | 64 / 64 | 1024 / 核 | 48 | 48 | 1280 |
| [apple-a12-apl1w81](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_vortex_p](10_cpu_evidence.md#apple_vortex_p) | 2.49 | 7 | ≈352⚠ | 128 / 128 | 8192 / 群 | — | — | — |
| [apple-a12-apl1w81](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_tempest_e](10_cpu_evidence.md#apple_tempest_e) | 1.59 | 3 | ≈140 | 32 / 32 | 2048 / 群 | — | — | — |
| [apple-a13-apl1w85](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_lightning_p](10_cpu_evidence.md#apple_lightning_p) | 2.65 | 7 | 560⚠ | 128 / 128 | 8192 / 群 | — | — | — |
| [apple-a13-apl1w85](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_thunder_e](10_cpu_evidence.md#apple_thunder_e) | 1.73 | 3⚠ | ≈140⚠ | 96 / 48 | 4096 / 群 | — | — | — |
| [apple-a14-apl1w01](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_firestorm_p](10_cpu_evidence.md#apple_firestorm_p) · [特例](10_cpu_evidence.md#apple-a14-apl1w01-p_core) | 3.0 | 8 | 630⚠ | 192 / 128 | 8192 / 群 | ≈192 | ≈256 | ≈3072 |
| [apple-a14-apl1w01](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_icestorm_e](10_cpu_evidence.md#apple_icestorm_e) | 1.82 | 4 | 111 | 128 / 64 | 4096 / 群 | ≈128 | 128 | ≈1024 |
| [apple-a15-apl1w07](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_avalanche_p](10_cpu_evidence.md#apple_avalanche_p) | 3.24 | 8 | 650 | 192 / 128 | 12288 / 群 | ≈192 | 256 | ≈3072 |
| [apple-a15-apl1w07](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_blizzard_e](10_cpu_evidence.md#apple_blizzard_e) | 2.01 | 5 | — | 128 / 64 | 4096 / 群 | ≈192 | 192 | ≈2048 |
| [apple-a16-apl1w10](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_everest_p](10_cpu_evidence.md#apple_everest_p) · [特例](10_cpu_evidence.md#apple-a16-apl1w10-p_core) | 3.46 | 8 | ≈630 | 192 / 128 | 16384 / 群 | ≈192 | 160 | ≈3072 |
| [apple-a16-apl1w10](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_sawtooth_e](10_cpu_evidence.md#apple_sawtooth_e) · [特例](10_cpu_evidence.md#apple-a16-apl1w10-e_core) | 2.02 | 5 | — | 128 / 64 | 4096 / 群 | ≈192 | 192 | ≈2048 |
| [apple-a17pro-apl1v02](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_m3_a17_p](10_cpu_evidence.md#apple_m3_a17_p) · [特例](10_cpu_evidence.md#apple-a17pro-apl1v02-p_core) | 3.78 | 9 | ≈680 | 192 / 128 | 16384 / 群 | ≈192 | 160 | ≈3072 |
| [apple-a17pro-apl1v02](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_m3_a17_e](10_cpu_evidence.md#apple_m3_a17_e) · [特例](10_cpu_evidence.md#apple-a17pro-apl1v02-e_core) | 2.11 | 5 | — | 128 / 64 | 4096 / 群 | ≈192 | 192 | ≈2048 |
| [apple-a18-apl1v08](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_m4_a18_p](10_cpu_evidence.md#apple_m4_a18_p) · [特例](10_cpu_evidence.md#apple-a18-apl1v08-p_core) | 4.04 | 10 | ≈700 | 192 / 128 | 8192 / 群 | ≈192 | 160 | ≈3072 |
| [apple-a18-apl1v08](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_m4_a18_e](10_cpu_evidence.md#apple_m4_a18_e) · [特例](10_cpu_evidence.md#apple-a18-apl1v08-e_core) | 2.42 | 5 | — | 128 / 64 | 4096 / 群 | ≈192 | 192 | ≈2048 |
| [apple-a18-proapl1v07](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_m4_a18_p](10_cpu_evidence.md#apple_m4_a18_p) · [特例](10_cpu_evidence.md#apple-a18-proapl1v07-p_core) | 4.04 | 10 | ≈700 | 192 / 128 | 16384 / 群 | ≈192 | 160 | ≈3072 |
| [apple-a18-proapl1v07](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_m4_a18_e](10_cpu_evidence.md#apple_m4_a18_e) · [特例](10_cpu_evidence.md#apple-a18-proapl1v07-e_core) | 2.42 | 5 | — | 128 / 64 | 4096 / 群 | ≈192 | 192 | ≈2048 |
| [apple-a19-proapl1v12](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_a19_p](10_cpu_evidence.md#apple_a19_p) | 4.26 | — | — | 192 / 128 | 16384 / 群 | — | — | — |
| [apple-a19-proapl1v12](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_a19_e](10_cpu_evidence.md#apple_a19_e) | 2.6 | — | — | 128 / 64 | 6144 / 群 | — | — | — |
| [apple-a20-pro](../../uarch_db/mappings/apple.json) | p_core | 2 | [apple_a20_p](10_cpu_evidence.md#apple_a20_p) | 4.93 | — | — | ≈192⚠ / ≈128⚠ | 16384 / 群 | — | — | — |
| [apple-a20-pro](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_a20_e](10_cpu_evidence.md#apple_a20_e) | — | — | — | ≈160 / ≈96 | 8192 / 群 | — | — | — |
| [apple-m1-apl1102](../../uarch_db/mappings/apple.json) | p_core | 4 | [apple_firestorm_p](10_cpu_evidence.md#apple_firestorm_p) · [特例](10_cpu_evidence.md#apple-m1-apl1102-p_core) | 3.2 | 8 | 630⚠ | 192 / 128 | 12288 / 群 | 192 | 160 | 3072 |
| [apple-m1-apl1102](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_icestorm_e](10_cpu_evidence.md#apple_icestorm_e) · [特例](10_cpu_evidence.md#apple-m1-apl1102-e_core) | 2.06 | 4 | 111 | 128 / 64 | 4096 / 群 | 128 | 128 | 1024 |
| [apple-m1proapl1103](../../uarch_db/mappings/apple.json) | p_core | 8 | [apple_firestorm_p](10_cpu_evidence.md#apple_firestorm_p) · [特例](10_cpu_evidence.md#apple-m1proapl1103-p_core) | 3.23 | 8 | 630⚠ | 192 / 128 | 24576 / 群 | ≈192 | 160 | ≈3072 |
| [apple-m1proapl1103](../../uarch_db/mappings/apple.json) | e_core | 2 | [apple_icestorm_e](10_cpu_evidence.md#apple_icestorm_e) · [特例](10_cpu_evidence.md#apple-m1proapl1103-e_core) | 2.06 | 4 | 111 | 128 / 64 | 4096 / 群 | ≈128 | 128 | ≈1024 |
| [apple-m2-apl1109](../../uarch_db/mappings/apple.json) | p_core | 4 | [apple_avalanche_p](10_cpu_evidence.md#apple_avalanche_p) · [特例](10_cpu_evidence.md#apple-m2-apl1109-p_core) | 3.49 | 8 | 650 | 192 / 128 | 16384 / 群 | 192 | 256 | ≈3072 |
| [apple-m2-apl1109](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_blizzard_e](10_cpu_evidence.md#apple_blizzard_e) · [特例](10_cpu_evidence.md#apple-m2-apl1109-e_core) | 2.42 | 5 | — | 128 / 64 | 4096 / 群 | 192 | 192 | ≈2048 |
| [apple-m2pro-apl1113](../../uarch_db/mappings/apple.json) | p_core | 8 | [apple_avalanche_p](10_cpu_evidence.md#apple_avalanche_p) · [特例](10_cpu_evidence.md#apple-m2pro-apl1113-p_core) | 3.68 | 8 | 650 | 192 / 128 | 32768 / 群 | ≈192 | 256 | ≈3072 |
| [apple-m2pro-apl1113](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_blizzard_e](10_cpu_evidence.md#apple_blizzard_e) · [特例](10_cpu_evidence.md#apple-m2pro-apl1113-e_core) | 2.42 | 5 | — | 128 / 64 | 4096 / 群 | ≈192 | 192 | ≈2048 |
| [apple-m3-apl1201](../../uarch_db/mappings/apple.json) | p_core | 4 | [apple_m3_a17_p](10_cpu_evidence.md#apple_m3_a17_p) · [特例](10_cpu_evidence.md#apple-m3-apl1201-p_core) | 4.05 | 9 | ≈680 | 192 / 128 | 16384 / 群 | ≈192 | 160 | ≈3072 |
| [apple-m3-apl1201](../../uarch_db/mappings/apple.json) | e_core | 4 | [apple_m3_a17_e](10_cpu_evidence.md#apple_m3_a17_e) · [特例](10_cpu_evidence.md#apple-m3-apl1201-e_core) | 2.75 | 5 | — | 128 / 64 | 4096 / 群 | ≈192 | 192 | ≈2048 |
| [apple-m3pro-apl1203](../../uarch_db/mappings/apple.json) | p_core | 6 | [apple_m3_a17_p](10_cpu_evidence.md#apple_m3_a17_p) · [特例](10_cpu_evidence.md#apple-m3pro-apl1203-p_core) | 4.05 | 9 | ≈680 | 192 / 128 | 16384 / 群 | ≈192 | 160 | ≈3072 |
| [apple-m3pro-apl1203](../../uarch_db/mappings/apple.json) | e_core | 6 | [apple_m3_a17_e](10_cpu_evidence.md#apple_m3_a17_e) · [特例](10_cpu_evidence.md#apple-m3pro-apl1203-e_core) | 2.75 | 5 | — | 128 / 64 | 4096 / 群 | ≈192 | 192 | ≈2048 |
| [apple-m4-apl1206](../../uarch_db/mappings/apple.json) | p_core | 4 | [apple_m4_a18_p](10_cpu_evidence.md#apple_m4_a18_p) · [特例](10_cpu_evidence.md#apple-m4-apl1206-p_core) | 4.41 | 10 | ≈700 | 192 / 128 | 16384 / 群 | 192 | 160 | ≈3072 |
| [apple-m4-apl1206](../../uarch_db/mappings/apple.json) | e_core | 6 | [apple_m4_a18_e](10_cpu_evidence.md#apple_m4_a18_e) · [特例](10_cpu_evidence.md#apple-m4-apl1206-e_core) | 2.85 | 5 | — | 128 / 64 | 4096 / 群 | 192 | 192 | ≈2048 |
| [eshisilicon-hi36a0v010-kirin-9000-x1](../../uarch_db/mappings/hisilicon.json) | prime | 1 | [arm_cortex_x1](10_cpu_evidence.md#arm_cortex_x1) | — | 5 | 224 | 64 / 64 | — | 48 | 40 | 2048 |
| [eshisilicon-hi36a0v010-kirin-9000-x1](../../uarch_db/mappings/hisilicon.json) | big | 3 | [arm_cortex_a77](10_cpu_evidence.md#arm_cortex_a77) | — | 4 | 160 | 64 / 64 | — | 48 | 48⚠ | 1280⚠ |
| [eshisilicon-hi36a0v010-kirin-9000-x1](../../uarch_db/mappings/hisilicon.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | — | 2 | — | 32 / 32 | — | 15 | 16 | 1024 |
| [hisilicon-hi3680-kirin-980](../../uarch_db/mappings/hisilicon.json) | prime | 2 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.6 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [hisilicon-hi3680-kirin-980](../../uarch_db/mappings/hisilicon.json) | big | 2 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 1.92 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [hisilicon-hi3680-kirin-980](../../uarch_db/mappings/hisilicon.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 1.8 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [hisilicon-hi3690v100-kirin-990-4g](../../uarch_db/mappings/hisilicon.json) | prime | 2 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.86 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [hisilicon-hi3690v100-kirin-990-4g](../../uarch_db/mappings/hisilicon.json) | big | 2 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.09 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [hisilicon-hi3690v100-kirin-990-4g](../../uarch_db/mappings/hisilicon.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 1.86 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [hisilicon-hi3690v200-kirin-990-5g](../../uarch_db/mappings/hisilicon.json) | prime | 2 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.86 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [hisilicon-hi3690v200-kirin-990-5g](../../uarch_db/mappings/hisilicon.json) | big | 2 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.36 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [hisilicon-hi3690v200-kirin-990-5g](../../uarch_db/mappings/hisilicon.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 1.95 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [hisilicon-hi36a0v100-kirin-9000](../../uarch_db/mappings/hisilicon.json) | prime | 1 | [arm_cortex_a77](10_cpu_evidence.md#arm_cortex_a77) | 3.13 | 4 | 160 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280⚠ |
| [hisilicon-hi36a0v100-kirin-9000](../../uarch_db/mappings/hisilicon.json) | big | 3 | [arm_cortex_a77](10_cpu_evidence.md#arm_cortex_a77) | 2.54 | 4 | 160 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280⚠ |
| [hisilicon-hi36a0v100-kirin-9000](../../uarch_db/mappings/hisilicon.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 2.05 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [hisilicon-hi6280kirin-810](../../uarch_db/mappings/hisilicon.json) | big | 2 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.27 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [hisilicon-hi6280kirin-810](../../uarch_db/mappings/hisilicon.json) | little | 6 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 1.88 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [hisilicon-hi6290kirin-985kirin-820](../../uarch_db/mappings/hisilicon.json) | prime | 1 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.58 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [hisilicon-hi6290kirin-985kirin-820](../../uarch_db/mappings/hisilicon.json) | big | 3 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.4 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [hisilicon-hi6290kirin-985kirin-820](../../uarch_db/mappings/hisilicon.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 1.84 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [intel-arrow-lake-compute-tile](../../uarch_db/mappings/intel.json) | p_core | 8 | [intel_lion_cove](10_cpu_evidence.md#intel_lion_cove) | — | 8 | 576 | 64 / 48 | 3072 / 核 | — | 128 | 2048 |
| [intel-arrow-lake-compute-tile](../../uarch_db/mappings/intel.json) | e_core | 16 | [intel_skymont](10_cpu_evidence.md#intel_skymont) | — | 9 | 416 | 64 / 32 | 16384 / 群 | ≈128 | 48 | 4096 |
| [intel-arrow-lake-package](../../uarch_db/mappings/intel.json) | p_core | 8 | [intel_lion_cove](10_cpu_evidence.md#intel_lion_cove) | — | 8 | 576 | 64 / 48 | 3072 / 核 | — | 128 | 2048 |
| [intel-arrow-lake-package](../../uarch_db/mappings/intel.json) | e_core | 16 | [intel_skymont](10_cpu_evidence.md#intel_skymont) | — | 9 | 416 | 64 / 32 | 16384 / 群 | ≈128 | 48 | 4096 |
| [intel-lunar-lake-compute-tile](../../uarch_db/mappings/intel.json) | p_core | 4 | [intel_lion_cove](10_cpu_evidence.md#intel_lion_cove) | — | 8 | 576 | 64 / 48 | 2560 / 核 | — | 128 | 2048 |
| [intel-lunar-lake-compute-tile](../../uarch_db/mappings/intel.json) | e_core | 4 | [intel_skymont](10_cpu_evidence.md#intel_skymont) | — | 9 | 416 | 64 / 32 | 4096 / 群 | ≈128 | 48 | 4096 |
| [intel-meteor-lake-compute-tile](../../uarch_db/mappings/intel.json) | p_core | 6 | [intel_redwood_cove](10_cpu_evidence.md#intel_redwood_cove) | — | 6 | 512 | 64 / 48 | 2048 / 核 | — | 96 | 2048 |
| [intel-meteor-lake-compute-tile](../../uarch_db/mappings/intel.json) | e_core | 8 | [intel_crestmont](10_cpu_evidence.md#intel_crestmont) | — | 6 | 256 | 64 / 32 | 4096 / 群 | ≈64 | 48 | 3072 |
| [intel-meteor-lake-package](../../uarch_db/mappings/intel.json) | p_core | 6 | [intel_redwood_cove](10_cpu_evidence.md#intel_redwood_cove) | — | 6 | 512 | 64 / 48 | 2048 / 核 | — | 96 | 2048 |
| [intel-meteor-lake-package](../../uarch_db/mappings/intel.json) | e_core | 8 | [intel_crestmont](10_cpu_evidence.md#intel_crestmont) | — | 6 | 256 | 64 / 32 | 4096 / 群 | ≈64 | 48 | 3072 |
| [intel-meteor-lake-package](../../uarch_db/mappings/intel.json) | lp_e | 2 | [intel_crestmont](10_cpu_evidence.md#intel_crestmont) | — | 6 | 256 | 64 / 32 | 2048 / 群 | ≈64 | 48 | 3072 |
| [intel-meteor-lake-soc-tile](../../uarch_db/mappings/intel.json) | lp_e | 2 | [intel_crestmont](10_cpu_evidence.md#intel_crestmont) | — | 6 | 256 | 64 / 32 | 2048 / 群 | ≈64 | 48 | 3072 |
| [liauto-m100-ultra](../../uarch_db/mappings/others.json) | uniform | 24 | [arm_cortex_a78](10_cpu_evidence.md#arm_cortex_a78) · Cortex-A78AE | 2.3 | 4 | 160 | 64 / 64 | 256 / 核 | 32 | 32 | 1024 |
| [liauto-m100-ultra](../../uarch_db/mappings/others.json) | control | 4 | [sifive_x280](10_cpu_evidence.md#sifive_x280) | — | 2 | — | 32 / 32 | 6144 / 整顆 | — | — | — |
| [mediatek-dimensity-8200-mt6896](../../uarch_db/mappings/mediatek.json) | prime | 1 | [arm_cortex_a78](10_cpu_evidence.md#arm_cortex_a78) | 3.1 | 4 | 160 | 64 / 64 | 512 / 核 | 32 | 32 | 1024 |
| [mediatek-dimensity-8200-mt6896](../../uarch_db/mappings/mediatek.json) | big | 3 | [arm_cortex_a78](10_cpu_evidence.md#arm_cortex_a78) | 3.0 | 4 | 160 | 64 / 64 | 512 / 核 | 32 | 32 | 1024 |
| [mediatek-dimensity-8200-mt6896](../../uarch_db/mappings/mediatek.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 2.0 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [mediatek-dimensity-9000-mt6983](../../uarch_db/mappings/mediatek.json) | prime | 1 | [arm_cortex_x2](10_cpu_evidence.md#arm_cortex_x2) | 3.05 | 5 | 288 | 64 / 64 | 1024 / 核 | 48 | 48 | 2048 |
| [mediatek-dimensity-9000-mt6983](../../uarch_db/mappings/mediatek.json) | big | 3 | [arm_cortex_a710](10_cpu_evidence.md#arm_cortex_a710) | 2.85 | 4 | 160 | 64 / 64 | 512 / 核 | ≈48 | 32 | 1024 |
| [mediatek-dimensity-9000-mt6983](../../uarch_db/mappings/mediatek.json) | little | 4 | [arm_cortex_a510](10_cpu_evidence.md#arm_cortex_a510) | 1.8 | 3 | — | 32 / 32 | 512 / 群 | 16 | 16 | ≈2048 (2C) |
| [mediatek-dimensity-9200-mt6985](../../uarch_db/mappings/mediatek.json) | prime | 1 | [arm_cortex_x3](10_cpu_evidence.md#arm_cortex_x3) | 3.05 | 6 | 320 | 64 / 64 | 1024 / 核 | 48 | 48 | 2048 |
| [mediatek-dimensity-9200-mt6985](../../uarch_db/mappings/mediatek.json) | big | 3 | [arm_cortex_a715](10_cpu_evidence.md#arm_cortex_a715) | 2.85 | 5 | ≈192 | 64 / 64 | 512 / 核 | ≈32 | 48 | 1536 + M ≈256 |
| [mediatek-dimensity-9200-mt6985](../../uarch_db/mappings/mediatek.json) | little | 4 | [arm_cortex_a510](10_cpu_evidence.md#arm_cortex_a510) | 1.8 | 3 | — | 32 / 32 | 512 / 群 | 16 | 16 | ≈2048 (2C) |
| [mediatek-dimensity-9300-mt6989](../../uarch_db/mappings/mediatek.json) | prime | 1 | [arm_cortex_x4](10_cpu_evidence.md#arm_cortex_x4) | 3.25 | 10 | 384 | 64 / 64 | 1024 / 核 | 48⚠ | 96 | 2048 |
| [mediatek-dimensity-9300-mt6989](../../uarch_db/mappings/mediatek.json) | big | 3 | [arm_cortex_x4](10_cpu_evidence.md#arm_cortex_x4) | 2.85 | 10 | 384 | 64 / 64 | 512 / 核 | 48⚠ | 96 | 2048 |
| [mediatek-dimensity-9300-mt6989](../../uarch_db/mappings/mediatek.json) | mid | 4 | [arm_cortex_a720](10_cpu_evidence.md#arm_cortex_a720) | 2.0 | 5 | ≈192 | 64 / 64 | 256 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [mediatek-dimensity-9400-mt6991](../../uarch_db/mappings/mediatek.json) | prime | 1 | [arm_cortex_x925](10_cpu_evidence.md#arm_cortex_x925) | 3.62 | 10 | 768⚠ | 64 / 64 | 2048 / 核 | 128 | 96 | 2048 |
| [mediatek-dimensity-9400-mt6991](../../uarch_db/mappings/mediatek.json) | big | 3 | [arm_cortex_x4](10_cpu_evidence.md#arm_cortex_x4) | 3.3 | 10 | 384 | 64 / 64 | 1024 / 核 | 48⚠ | 96 | 2048 |
| [mediatek-dimensity-9400-mt6991](../../uarch_db/mappings/mediatek.json) | mid | 4 | [arm_cortex_a720](10_cpu_evidence.md#arm_cortex_a720) | 2.4 | 5 | ≈192 | 64 / 64 | 512 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [mediatek-dimensity-9500-mt6993](../../uarch_db/mappings/mediatek.json) | prime | 1 | [arm_c1_ultra](10_cpu_evidence.md#arm_c1_ultra) · [特例](10_cpu_evidence.md#mediatek-dimensity-9500-mt6993-prime) | 4.21 | 10 | ≈608 | 64 / 128 | 2048 / 核 | ≈128 | 96 | 2048 |
| [mediatek-dimensity-9500-mt6993](../../uarch_db/mappings/mediatek.json) | big | 3 | [arm_c1_premium](10_cpu_evidence.md#arm_c1_premium) · [特例](10_cpu_evidence.md#mediatek-dimensity-9500-mt6993-big) | 3.5 | 10 | ≈608 | 64 / 64 | 1024 / 核 | ≈128 | 96 | 2048 |
| [mediatek-dimensity-9500-mt6993](../../uarch_db/mappings/mediatek.json) | mid | 4 | [arm_c1_pro](10_cpu_evidence.md#arm_c1_pro) · [特例](10_cpu_evidence.md#mediatek-dimensity-9500-mt6993-mid) | 2.7 | ≈5 | ≈216 | 64 / 64 | 512 / 核 | 48 | 48 | 1536 或 1024 + M 256 |
| [mediatek-dimensity-9600-pro-mt6995](../../uarch_db/mappings/mediatek.json) | prime | 2 | [arm_c2_ultra](10_cpu_evidence.md#arm_c2_ultra) · [特例](10_cpu_evidence.md#mediatek-dimensity-9600-pro-mt6995-prime) | 4.55 | 10 | — | 64 / 128 | 2048 / 核 | 128 | 96 | 2048 |
| [mediatek-dimensity-9600-pro-mt6995](../../uarch_db/mappings/mediatek.json) | big | 3 | [arm_c2_pro](10_cpu_evidence.md#arm_c2_pro) · [特例](10_cpu_evidence.md#mediatek-dimensity-9600-pro-mt6995-big) | 4.35 | — | — | — / — | 1024 / 核 | ≈48 | ≈48 | ≈1536 或 ≈1024 + M ≈256 |
| [mediatek-dimensity-9600-pro-mt6995](../../uarch_db/mappings/mediatek.json) | mid | 3 | [arm_c2_pro](10_cpu_evidence.md#arm_c2_pro) · [特例](10_cpu_evidence.md#mediatek-dimensity-9600-pro-mt6995-mid) | 3.1 | — | — | — / — | 512 / 核 | ≈48 | ≈48 | ≈1536 或 ≈1024 + M ≈256 |
| [nvidia-gb10](../../uarch_db/mappings/nvidia.json) | prime | 10 | [arm_cortex_x925](10_cpu_evidence.md#arm_cortex_x925) | 4.0 | 10 | 768⚠ | 64 / 64 | 2048 / 核 | 128 | 96 | 2048 |
| [nvidia-gb10](../../uarch_db/mappings/nvidia.json) | big | 10 | [arm_cortex_a725](10_cpu_evidence.md#arm_cortex_a725) · [特例](10_cpu_evidence.md#nvidia-gb10-big) | 2.8 | 5 | 224 | 64 / 64 | 512 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [nvidia-orin-x](../../uarch_db/mappings/report_only_chips.json) | uniform | 12 | [arm_cortex_a78](10_cpu_evidence.md#arm_cortex_a78) · Cortex-A78AE | 2.2 | 4 | 160 | 64 / 64 | 256 / 核 | 32 | 32 | 1024 |
| [nvidia-thor](../../uarch_db/mappings/nvidia.json) | uniform | 14 | [arm_neoverse_v3ae](10_cpu_evidence.md#arm_neoverse_v3ae) | 2.6 | 10 | 384 | 64 / 64 | 1024 / 核 | 128 | 96 | 2048 |
| [dieshotqualcomm-snapdragon-855sm8150](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.84 | 4 | 128 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280 |
| [dieshotqualcomm-snapdragon-855sm8150](../../uarch_db/mappings/qualcomm.json) | big | 3 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.42 | 4 | 128 | 64 / 64 | 256 / 核 | 48 | 48⚠ | 1280 |
| [dieshotqualcomm-snapdragon-855sm8150](../../uarch_db/mappings/qualcomm.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 1.8 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [esqualcomm-snapdragon-sdm1000](../../uarch_db/mappings/qualcomm.json) | big | 4 | [arm_cortex_a75](10_cpu_evidence.md#arm_cortex_a75) | — | 3 | ≈128 | 64 / 64 | 256 / 核 | 32 | 48 | 1024 + M 256 |
| [esqualcomm-snapdragon-sdm1000](../../uarch_db/mappings/qualcomm.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | — | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [esqualcomm-snapdragon-x-elitesc8380](../../uarch_db/mappings/qualcomm.json) | uniform | 12 | [qualcomm_oryon_gen1](10_cpu_evidence.md#qualcomm_oryon_gen1) | 3.8 | 8 | 680⚠ | 192 / 96 | 36864 / 群 | 256 | 224 | ≈8192 |
| [qualcomm-7gen4](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_a720](10_cpu_evidence.md#arm_cortex_a720) | 2.8 | 5 | ≈192 | 64 / 64 | 512 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [qualcomm-7gen4](../../uarch_db/mappings/qualcomm.json) | big | 4 | [arm_cortex_a720](10_cpu_evidence.md#arm_cortex_a720) | 2.4 | 5 | ≈192 | 64 / 64 | 256 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [qualcomm-7gen4](../../uarch_db/mappings/qualcomm.json) | little | 3 | [arm_cortex_a520](10_cpu_evidence.md#arm_cortex_a520) | 1.8 | 3 | — | 32 / 32 | 256 / 群 | 16 | 16 | ≈2048 (2C) |
| [qualcomm-8elite-extreme-gen6sm8975](../../uarch_db/mappings/qualcomm.json) | prime | 2 | [qualcomm_oryon_gen4](10_cpu_evidence.md#qualcomm_oryon_gen4) · [特例](10_cpu_evidence.md#qualcomm-8elite-extreme-gen6sm8975-prime) | 5.01 | ≈9 | — | — / — | 16384 / 整顆 | — | — | — |
| [qualcomm-8elite-extreme-gen6sm8975](../../uarch_db/mappings/qualcomm.json) | big | 3 | [qualcomm_oryon_gen4](10_cpu_evidence.md#qualcomm_oryon_gen4) · [特例](10_cpu_evidence.md#qualcomm-8elite-extreme-gen6sm8975-big) | 4.03 | ≈5 | — | — / — | 16384 / 整顆 | — | — | — |
| [qualcomm-8elite-extreme-gen6sm8975](../../uarch_db/mappings/qualcomm.json) | mid | 3 | [qualcomm_oryon_gen4](10_cpu_evidence.md#qualcomm_oryon_gen4) · [特例](10_cpu_evidence.md#qualcomm-8elite-extreme-gen6sm8975-mid) | 3.74 | ≈5 | — | — / — | 16384 / 整顆 | — | — | — |
| [qualcomm-8elite-gen5sm8850](../../uarch_db/mappings/qualcomm.json) | prime | 2 | [qualcomm_oryon_gen3_prime](10_cpu_evidence.md#qualcomm_oryon_gen3_prime) | 4.6 | 9 | 650 | 192 / 96 | 12288 / 群 | ≈256 | ≈256 | ≈8192 |
| [qualcomm-8elite-gen5sm8850](../../uarch_db/mappings/qualcomm.json) | big | 6 | [qualcomm_oryon_gen3_perf](10_cpu_evidence.md#qualcomm_oryon_gen3_perf) · [特例](10_cpu_evidence.md#qualcomm-8elite-gen5sm8850-big) | 3.62 | ≈4 | — | ≈128 / ≈64 | 12288 / 群 | — | ≈192 | ≈8192 |
| [qualcomm-auto-qam8797](../../uarch_db/mappings/qualcomm.json) | uniform | 18 | [qualcomm_oryon_gen3_prime](10_cpu_evidence.md#qualcomm_oryon_gen3_prime) | — | 9 | 650 | 192 / 96 | — | ≈256 | ≈256 | ≈8192 |
| [qualcomm-snapdragon-778gsm7325](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_a78](10_cpu_evidence.md#arm_cortex_a78) | 2.4 | 4 | 160 | 64 / 64 | 512 / 核 | 32 | 32 | 1024 |
| [qualcomm-snapdragon-778gsm7325](../../uarch_db/mappings/qualcomm.json) | big | 3 | [arm_cortex_a78](10_cpu_evidence.md#arm_cortex_a78) | 2.2 | 4 | 160 | 64 / 64 | 256 / 核 | 32 | 32 | 1024 |
| [qualcomm-snapdragon-778gsm7325](../../uarch_db/mappings/qualcomm.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 1.9 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [qualcomm-snapdragon-7gen38sgen3sm7675sm8635](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_x4](10_cpu_evidence.md#arm_cortex_x4) | 3.0 | 10 | 384 | 64 / 64 | 1024 / 核 | 48⚠ | 96 | 2048 |
| [qualcomm-snapdragon-7gen38sgen3sm7675sm8635](../../uarch_db/mappings/qualcomm.json) | big | 4 | [arm_cortex_a720](10_cpu_evidence.md#arm_cortex_a720) | 2.8 | 5 | ≈192 | 64 / 64 | 512 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [qualcomm-snapdragon-7gen38sgen3sm7675sm8635](../../uarch_db/mappings/qualcomm.json) | little | 3 | [arm_cortex_a520](10_cpu_evidence.md#arm_cortex_a520) | 2.0 | 3 | — | 32 / 32 | 256 / 群 | 16 | 16 | ≈2048 (2C) |
| [qualcomm-snapdragon-7gen3sm7550](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_a715](10_cpu_evidence.md#arm_cortex_a715) | 2.63 | 5 | ≈192 | 64 / 64 | 512 / 核 | ≈32 | 48 | 1536 + M ≈256 |
| [qualcomm-snapdragon-7gen3sm7550](../../uarch_db/mappings/qualcomm.json) | big | 3 | [arm_cortex_a715](10_cpu_evidence.md#arm_cortex_a715) | 2.4 | 5 | ≈192 | 64 / 64 | 256 / 核 | ≈32 | 48 | 1536 + M ≈256 |
| [qualcomm-snapdragon-7gen3sm7550](../../uarch_db/mappings/qualcomm.json) | little | 4 | [arm_cortex_a510](10_cpu_evidence.md#arm_cortex_a510) | 1.8 | 3 | — | 32 / 32 | 256 / 群 | 16 | 16 | ≈2048 (2C) |
| [qualcomm-snapdragon-865](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_a77](10_cpu_evidence.md#arm_cortex_a77) | 2.84 | 4 | 160 | 64 / 64 | 512 / 核 | 48 | 48⚠ | 1280⚠ |
| [qualcomm-snapdragon-865](../../uarch_db/mappings/qualcomm.json) | big | 3 | [arm_cortex_a77](10_cpu_evidence.md#arm_cortex_a77) | 2.42 | 4 | 160 | 64 / 64 | 256 / 核 | 48 | 48⚠ | 1280⚠ |
| [qualcomm-snapdragon-865](../../uarch_db/mappings/qualcomm.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 1.8 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [qualcomm-snapdragon-8cxgen1sc8180](../../uarch_db/mappings/qualcomm.json) | big | 4 | [arm_cortex_a76](10_cpu_evidence.md#arm_cortex_a76) | 2.84 | 4 | 128 | 64 / 64 | 256 / 核 | 48 | 48⚠ | 1280 |
| [qualcomm-snapdragon-8cxgen1sc8180](../../uarch_db/mappings/qualcomm.json) | little | 4 | [arm_cortex_a55](10_cpu_evidence.md#arm_cortex_a55) | 1.9 | 2 | — | 32 / 32 | 128 / 核 | 15 | 16 | 1024 |
| [qualcomm-snapdragon-8elitesm8750](../../uarch_db/mappings/qualcomm.json) | prime | 2 | [qualcomm_oryon_gen2_prime](10_cpu_evidence.md#qualcomm_oryon_gen2_prime) | 4.32 | 8 | 680 | 192 / 96 | 12288 / 群 | — | — | — |
| [qualcomm-snapdragon-8elitesm8750](../../uarch_db/mappings/qualcomm.json) | big | 6 | [qualcomm_oryon_gen2_perf](10_cpu_evidence.md#qualcomm_oryon_gen2_perf) | 3.53 | — | — | 128 / 64 | 12288 / 群 | — | — | — |
| [qualcomm-snapdragon-8gen1sm8475](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_x2](10_cpu_evidence.md#arm_cortex_x2) | 3.2 | 5 | 288 | 64 / 64 | 1024 / 核 | 48 | 48 | 2048 |
| [qualcomm-snapdragon-8gen1sm8475](../../uarch_db/mappings/qualcomm.json) | big | 3 | [arm_cortex_a710](10_cpu_evidence.md#arm_cortex_a710) | 2.75 | 4 | 160 | 64 / 64 | 512 / 核 | ≈48 | 32 | 1024 |
| [qualcomm-snapdragon-8gen1sm8475](../../uarch_db/mappings/qualcomm.json) | little | 4 | [arm_cortex_a510](10_cpu_evidence.md#arm_cortex_a510) | 2.0 | 3 | — | 32 / 32 | 512 / 群 | 16 | 16 | ≈2048 (2C) |
| [qualcomm-snapdragon-8gen2sm8550](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_x3](10_cpu_evidence.md#arm_cortex_x3) | 3.2 | 6 | 320 | 64 / 64 | 1024 / 核 | 48 | 48 | 2048 |
| [qualcomm-snapdragon-8gen2sm8550](../../uarch_db/mappings/qualcomm.json) | big | 2 | [arm_cortex_a715](10_cpu_evidence.md#arm_cortex_a715) | 2.8 | 5 | ≈192 | 64 / 64 | 512 / 核 | ≈32 | 48 | 1536 + M ≈256 |
| [qualcomm-snapdragon-8gen2sm8550](../../uarch_db/mappings/qualcomm.json) | mid | 2 | [arm_cortex_a710](10_cpu_evidence.md#arm_cortex_a710) | 2.8 | 4 | 160 | 64 / 64 | 512 / 核 | ≈48 | 32 | 1024 |
| [qualcomm-snapdragon-8gen2sm8550](../../uarch_db/mappings/qualcomm.json) | little | 3 | [arm_cortex_a510](10_cpu_evidence.md#arm_cortex_a510) | 2.0 | 3 | — | 32 / 32 | 512 / 群 | 16 | 16 | ≈2048 (2C) |
| [qualcomm-snapdragon-8gen3](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_x4](10_cpu_evidence.md#arm_cortex_x4) | 3.3 | 10 | 384 | 64 / 64 | 1024 / 核 | 48⚠ | 96 | 2048 |
| [qualcomm-snapdragon-8gen3](../../uarch_db/mappings/qualcomm.json) | big | 5 | [arm_cortex_a720](10_cpu_evidence.md#arm_cortex_a720) | 3.2 | 5 | ≈192 | 64 / 64 | 512 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [qualcomm-snapdragon-8gen3](../../uarch_db/mappings/qualcomm.json) | little | 2 | [arm_cortex_a520](10_cpu_evidence.md#arm_cortex_a520) | 2.3 | 3 | — | 32 / 32 | 256 / 群 | 16 | 16 | ≈2048 (2C) |
| [qualcomm-snapdragon-8gen5sm8845](../../uarch_db/mappings/qualcomm.json) | prime | 2 | [qualcomm_oryon_gen3_prime](10_cpu_evidence.md#qualcomm_oryon_gen3_prime) | 3.8 | 9 | 650 | 192 / 96 | — | ≈256 | ≈256 | ≈8192 |
| [qualcomm-snapdragon-8gen5sm8845](../../uarch_db/mappings/qualcomm.json) | big | 6 | [qualcomm_oryon_gen3_perf](10_cpu_evidence.md#qualcomm_oryon_gen3_perf) | 3.32 | — | — | ≈128 / ≈64 | — | — | ≈192 | ≈8192 |
| [qualcomm-snapdragon-8sgen4sm8735](../../uarch_db/mappings/qualcomm.json) | prime | 1 | [arm_cortex_x4](10_cpu_evidence.md#arm_cortex_x4) | 3.21 | 10 | 384 | 64 / 64 | 1024 / 核 | 48⚠ | 96 | 2048 |
| [qualcomm-snapdragon-8sgen4sm8735](../../uarch_db/mappings/qualcomm.json) | big | 7 | [arm_cortex_a720](10_cpu_evidence.md#arm_cortex_a720) | 3.0 | 5 | ≈192 | 64 / 64 | 512 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [qualcomm-snapdragon-wear-w5gen1-w5100](../../uarch_db/mappings/qualcomm.json) | little | 4 | [arm_cortex_a53](10_cpu_evidence.md#arm_cortex_a53) | 1.7 | 2 | — | 32 / 32 | — | 10 | 10 | 512 |
| [qualcomm-snapdragon-x-elitex-plusx1e](../../uarch_db/mappings/qualcomm.json) | uniform | 12 | [qualcomm_oryon_gen1](10_cpu_evidence.md#qualcomm_oryon_gen1) | 4.3 | 8 | 680⚠ | 192 / 96 | 36864 / 群 | 256 | 224 | ≈8192 |
| [qualcomm-snapdragon-xr2-gen2-sxr2230p](../../uarch_db/mappings/qualcomm.json) | big | 4 | [arm_cortex_a78](10_cpu_evidence.md#arm_cortex_a78) | 2.4 | 4 | 160 | 64 / 64 | — | 32 | 32 | 1024 |
| [qualcomm-snapdragon-xr2-gen2-sxr2230p](../../uarch_db/mappings/qualcomm.json) | mid | 2 | [arm_cortex_a78](10_cpu_evidence.md#arm_cortex_a78) | 2.05 | 4 | 160 | 64 / 64 | — | 32 | 32 | 1024 |
| [xiaomi-xring-o1](../../uarch_db/mappings/xiaomi.json) | prime | 2 | [arm_cortex_x925](10_cpu_evidence.md#arm_cortex_x925) | 3.9 | 10 | 768⚠ | 64 / 64 | 2048 / 核 | 128 | 96 | 2048 |
| [xiaomi-xring-o1](../../uarch_db/mappings/xiaomi.json) | big | 4 | [arm_cortex_a725](10_cpu_evidence.md#arm_cortex_a725) | 3.4 | 5 | 224 | 64 / 64 | 1024 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [xiaomi-xring-o1](../../uarch_db/mappings/xiaomi.json) | mid | 2 | [arm_cortex_a725](10_cpu_evidence.md#arm_cortex_a725) | 1.9 | 5 | 224 | 64 / 64 | 1024 / 核 | 32 | 48 | 1536 或 1024 + M 256 |
| [xiaomi-xring-o1](../../uarch_db/mappings/xiaomi.json) | little | 2 | [arm_cortex_a520](10_cpu_evidence.md#arm_cortex_a520) | 1.8 | 3 | — | 32 / 32 | 512 / 群 | 16 | 16 | ≈2048 (2C) |
| [xiaomi-xring-o3](../../uarch_db/mappings/xiaomi.json) | prime | 2 | [arm_c1_ultra](10_cpu_evidence.md#arm_c1_ultra) | 4.35 | 10 | — | 64 / 128 | 2048 / 核 | ≈128 | 96 | 2048 |
| [xiaomi-xring-o3](../../uarch_db/mappings/xiaomi.json) | big | 4 | [arm_c1_premium](10_cpu_evidence.md#arm_c1_premium) | 3.68 | 10 | — | 64 / 64 | 1024 / 核 | ≈128 | 96 | 2048 |
| [xiaomi-xring-o3](../../uarch_db/mappings/xiaomi.json) | mid | 4 | [arm_c1_pro](10_cpu_evidence.md#arm_c1_pro) | 3.15 | ≈5 | — | 64 / 64 | 1024 / 核 | 48 | 48 | 1536 或 1024 + M 256 |
| [xilinx-versal-ai-core](../../uarch_db/mappings/others.json) | big | 2 | [arm_cortex_a72](10_cpu_evidence.md#arm_cortex_a72) | — | 3 | 128 | 48 / 32 | 1024 / 群 | 48 | 32 | 1024 |
| [xilinx-versal-ai-core](../../uarch_db/mappings/others.json) | realtime | 2 | [arm_cortex_r5f](10_cpu_evidence.md#arm_cortex_r5f) | — | 2 | — | 32 / 32 | 0 / 核 | N/A | N/A | N/A |

## 各欄覆蓋率

分母為全部群組，含不適用的核心。計入推估及沿用的資料。

| 欄位 | 有值 | 空白 | 推估或傳聞 | 衝突 |
| --- | --- | --- | --- | --- |
| isa | 165 | 0 | 0 | 0 |
| execution_model | 165 | 0 | 0 | 0 |
| fetch_width | 47 | 118 | 13 | 0 |
| decode_width | 157 | 8 | 6 | 1 |
| decode_topology | 12 | 153 | 0 | 0 |
| uop_cache_entries | 128 | 37 | 0 | 0 |
| rename_dispatch_width | 124 | 41 | 3 | 0 |
| rob_entries | 114 | 51 | 25 | 11 |
| retire_width | 101 | 64 | 24 | 0 |
| scheduler_int_entries | 29 | 136 | 0 | 0 |
| scheduler_fp_entries | 25 | 140 | 0 | 0 |
| prf_int_entries | 79 | 86 | 23 | 0 |
| prf_fp_vec_entries | 72 | 93 | 22 | 0 |
| ldq_entries | 70 | 95 | 18 | 15 |
| stq_entries | 70 | 95 | 18 | 12 |
| int_alu_ports | 149 | 16 | 10 | 0 |
| fp_vec_pipes | 149 | 16 | 11 | 3 |
| simd_width_bits | 142 | 23 | 3 | 0 |
| load_store_ports | 109 | 56 | 7 | 3 |
| l1i_cache_kb | 160 | 5 | 4 | 1 |
| l1i_ways | 139 | 26 | 64 | 0 |
| l1d_cache_kb | 160 | 5 | 4 | 1 |
| l1d_ways | 138 | 27 | 54 | 0 |
| l1d_latency_cycles | 62 | 103 | 19 | 0 |
| l2_cache_typical_kb | 157 | 8 | 0 | 0 |
| l2_sharing | 164 | 1 | 3 | 0 |
| l1i_tlb_entries | 143 | 22 | 43 | 6 |
| l1i_tlb_ways | 110 | 55 | 16 | 0 |
| l1d_tlb_ways | 113 | 52 | 13 | 0 |
| l2i_tlb_entries | 13 | 152 | 0 | 0 |
| l2i_tlb_ways | 13 | 152 | 0 | 0 |
| l2d_tlb_entries | 13 | 152 | 0 | 0 |
| l2d_tlb_ways | 13 | 152 | 0 | 0 |
| l2_tlb_ways | 98 | 67 | 13 | 0 |
| l2_tlb_medium_entries | 19 | 146 | 6 | 0 |
| l2_tlb_reduced_entries | 14 | 151 | 2 | 0 |
| l2d_tlb_1g_entries | 5 | 160 | 0 | 0 |
| walk_cache_entries | 14 | 151 | 0 | 0 |
| ipa_cache_entries | 14 | 151 | 0 | 0 |
| pdc_entries | 13 | 152 | 0 | 0 |
| ras_entries | 59 | 106 | 41 | 0 |
| btb_l1_entries | 54 | 111 | 42 | 0 |
| btb_last_entries | 34 | 131 | 27 | 0 |
| fetch_queue_entries | 1 | 164 | 1 | 0 |
| tlb_layout | 56 | 109 | 6 | 0 |
| l2_options | 48 | 117 | 47 | 0 |
| l1_options | 46 | 119 | 44 | 0 |
| l1i_policy | 29 | 136 | 29 | 0 |
| l1d_policy | 32 | 133 | 29 | 0 |
| memory_protection | 1 | 164 | 0 | 0 |
| lsu_topology | 51 | 114 | 46 | 0 |
| branch_penalty | 15 | 150 | 13 | 0 |
| prefetch | 2 | 163 | 0 | 0 |
| l2_tlb_medium_ways | 19 | 146 | 6 | 0 |
| l2_tlb_reduced_ways | 14 | 151 | 2 | 0 |
| l2d_tlb_1g_ways | 5 | 160 | 0 | 0 |
| l2_tlb_hit_penalty | 17 | 148 | 0 | 5 |
| page_table_walkers | 13 | 152 | 0 | 0 |
| l1i_line_bytes | 122 | 43 | 73 | 0 |
| l1d_line_bytes | 129 | 36 | 75 | 0 |
| l2_ways | 80 | 85 | 69 | 0 |
| l2_banks | 44 | 121 | 41 | 0 |
| l1d_banks | 12 | 153 | 9 | 0 |
| l2_latency_cycles | 32 | 133 | 22 | 0 |
| issue_pipelines | 41 | 124 | 36 | 0 |
| branch_pipes | 89 | 76 | 89 | 0 |
| dispatch_mops | 28 | 137 | 28 | 0 |
| dispatch_uops | 28 | 137 | 28 | 0 |
| l1d_read_peak | 12 | 153 | 3 | 0 |
| l1d_write_peak | 6 | 159 | 0 | 0 |
| rob_ls_knee | 6 | 159 | 0 | 0 |
| rob_nop_knee | 5 | 160 | 0 | 0 |
| spec_gpr64 | 5 | 160 | 0 | 0 |
| spec_fp32 | 4 | 161 | 0 | 0 |
| spec_flags | 5 | 160 | 0 | 0 |
| tcm_kib | 1 | 164 | 0 | 0 |
| vlen_bits | 1 | 164 | 0 | 0 |
| dlen_bits | 1 | 164 | 0 | 0 |
| l1i_refills | 1 | 164 | 1 | 0 |
| l2_tlb_measured_pages | 2 | 163 | 0 | 0 |
| core_class | 9 | 156 | 2 | 0 |
| l1_5d_cache_kb | 3 | 162 | 3 | 0 |
| l1_5d_latency_cycles | 3 | 162 | 3 | 0 |
| icache_stream_ipc | 3 | 162 | 3 | 0 |
| l2_line_bytes | 18 | 147 | 18 | 0 |
| l1d_tlb_entries | 150 | 15 | 8 | 17 |
| l2_tlb_entries | 137 | 28 | 42 | 5 |
| pipeline_depth | 19 | 146 | 0 | 0 |
