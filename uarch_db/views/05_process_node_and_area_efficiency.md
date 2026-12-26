# View 5: Process Node Scaling & Physical Area Efficiency (製程節點 × 面積 × 微架構密度)

結合原始 Kurnal 物理量測（裸片面積、核心面積、SM 面積、SRAM 密度參考）與補全後的微架構參數，檢視 TSMC N7 → N5 → N4 → N3 → N2/N2P 的結構密度演進。

## 5.1 TSMC Node Aggregate Scaling (98 Die-Shot Chips)

| Process Node | Chips | Median Die Area (mm²) | Mean Die Area (mm²) | Median Decode | Max Decode | Median ROB | Max ROB | Median Total CPU Cache (MB) |
|--------------|------:|----------------------:|--------------------:|--------------:|-----------:|-----------:|--------:|----------------------------:|
| **TSMC N6 / N7** | 32 | 101.06 | 186.05 | 4 | 7 | 128 | 560 | 7.25 |
| **TSMC N5** | 13 | 108.86 | 148.73 | 8 | 8 | 630 | 650 | 35.25 |
| **TSMC N4** | 31 | 123.19 | 193.85 | 8 | 10 | 384 | 680 | 21.69 |
| **TSMC N3 系列** | 19 | 126.21 | 143.84 | 9 | 10 | 680 | 768 | 34.91 |
| **TSMC N2** | 1 | 98.8 | 98.8 | — | — | — | — | 61.62 |
| **TSMC N2P** | 2 | 133.61 | 133.61 | 9.5 | 10 | — | — | 29.25 |

## 5.2 Physical Core Microarchitecture Density (`ROB / mm²` & `Decode / mm²`)

僅針對具備 Kurnal 實測單核面積（Die Analysis 或免費 PDF 報告）的晶片計算物理效率指標，並標明該面積是否含 L2。

| Chip | Node | Primary Core | ROB | Decode | Measured Core Area (mm²) | ROB / mm² | Decode / mm² | Area Measurement Basis |
|------|------|--------------|----:|-------:|-------------------------:|----------:|-------------:|------------------------|
| **Xiaomi Xring O1** | TSMC N3 系列 | `arm_cortex_x925` | 768 | 10 | 2.76 | **278.06** | 3.62 | Kurnal die_analysis (Cortex-X925, incl. L2) |
| **MediaTek Dimensity 9400 (MT6991)** | TSMC N3 系列 | `arm_cortex_x925` | 768 | 10 | 3.33 | **230.28** | 3 | Kurnal D9500 PDF report p.25 (D9400 X925 incl. 2MiB L2) |
| **Apple A18 Pro(APL1V07)** | TSMC N3 系列 | `apple_m4_a18_p` | 700 | 10 | 3.33 | **209.9** | 3 | Kurnal A19 Pro PDF report p.33 (A18 Pro P-core excl. L2) |
| **MediaTek Dimensity 9500 (MT6993)** | TSMC N3 系列 | `arm_c1_ultra` | 608 | 10 | 3.23 | **188.53** | 3.1 | Kurnal die_analysis (C1 Ultra, incl. L2) |
| **Li Auto M100-Ultra** | TSMC N5 | `arm_cortex_a78` | 160 | 4 | 0.9 | **177.78** | 4.44 | Kurnal Li Auto M100-Ultra PDF report p.16 (Cortex-A78AE) |
| **Qualcomm Snapdragon 8 Elite Extreme Gen6(SM8975)** | TSMC N2P | `qualcomm_oryon_gen4` | — | 9 | 2.05 | **—** | 4.39 | Kurnal die_analysis (Oryon L-Core (5.01GHz), excl. L2) |
| **Apple A20 Pro (APL1Y01)** | TSMC N2 | `apple_a20_p` | — | — | 2.5 | **—** | — | Kurnal die_analysis (P-Core, excl. L2) |
| **MediaTek Dimensity 9600 Pro (MT6995)** | TSMC N2P | `arm_c2_ultra` | — | 10 | 3.02 | **—** | 3.31 | Kurnal die_analysis (C2 Ultra, incl. L2) |
| **Xiaomi Xring O3** | TSMC N3 系列 | `arm_c1_ultra` | — | 10 | 3.05 | **—** | 3.27 | Kurnal die_analysis (C1 Ultra, incl. L2) |
| **Apple A19 Pro(APL1V12)** | TSMC N3 系列 | `apple_a19_p` | — | — | 3.26 | **—** | — | Kurnal A19 Pro PDF report p.33 (P-core excl. L2) |

## 5.2b Secondary / Mid / Efficiency Core Physical Area Measurements (strict role-aligned)

中核 / 效率核的實測面積獨立列示，**絕不與大核/超大核 ROB 混算**（例如 SM8850 的 Kurnal die_analysis 僅標註 Oryon M-Core 1.00 mm²，因此列於本表而非 Prime Core 表）。

| Chip | Node | Core Label | Matched uArch | ROB | Decode | Measured Area (mm²) | ROB / mm² | Decode / mm² | Area Measurement Basis |
|------|------|------------|---------------|----:|-------:|--------------------:|----------:|-------------:|------------------------|
| **MediaTek Dimensity 9500 (MT6993)** | TSMC N3 系列 | C1 Premium | `arm_c1_premium` | 608 | 10 | 1.97 | **308** | 5.07 | Kurnal die_analysis (C1 Premium, incl. L2) |
| **MediaTek Dimensity 9400 (MT6991)** | TSMC N3 系列 | Cortex-X4 (D9400) | `arm_cortex_x4` | 384 | 10 | 1.69 | **227.62** | 5.93 | Kurnal D9500 PDF report p.29 (D9400 X4 incl. 1MiB L2) |
| **MediaTek Dimensity 9500 (MT6993)** | TSMC N3 系列 | C1 Pro | `arm_c1_pro` | 216 | 5 | 1.11 | **194.07** | 4.49 | Kurnal die_analysis (C1 Pro, incl. L2) |
| **Xiaomi Xring O1** | TSMC N3 系列 | Cortex-A725 | `arm_cortex_a725` | 224 | 5 | 1.2 | **186.98** | 4.17 | Kurnal die_analysis (Cortex-A725, incl. L2) |
| **Apple A18 Pro(APL1V07)** | TSMC N3 系列 | A18 Pro E-Core | `apple_m4_a18_e` | — | 5 | 0.72 | **—** | 6.92 | Kurnal A19 Pro PDF report p.39 (A18 Pro E-core excl. L2) |
| **Apple A19 Pro(APL1V12)** | TSMC N3 系列 | A19 Pro E-Core | `apple_a19_e` | — | — | 0.79 | **—** | — | Kurnal A19 Pro PDF report p.39 (E-core excl. L2) |
| **Apple A20 Pro (APL1Y01)** | TSMC N2 | E-Core | `apple_a20_e` | — | — | 0.79 | **—** | — | Kurnal die_analysis (E-Core, excl. L2) |
| **Qualcomm Snapdragon 8 Elite Extreme Gen6(SM8975)** | TSMC N2P | Oryon M-Core (3.74GHz) | `qualcomm_oryon_gen4` | — | 5 | 0.92 | **—** | 5.42 | Kurnal die_analysis (Oryon M-Core (3.74GHz), excl. L2) |
| **MediaTek Dimensity 9400 (MT6991)** | TSMC N3 系列 | Cortex-A720 (D9400) | `arm_cortex_a720` | — | 5 | 0.98 | **—** | 5.12 | Kurnal D9500 PDF report p.32 (D9400 A720 incl. 512KiB L2) |
| **Qualcomm Snapdragon 8Elite Gen5（SM8850)** | TSMC N3 系列 | Oryon M-Core | `qualcomm_oryon_gen3_perf` | — | 4 | 1 | **—** | 4 | Kurnal die_analysis (Oryon M-Core, excl. L2) |
| **MediaTek Dimensity 9600 Pro (MT6995)** | TSMC N2P | C2 Pro (3.1GHz) | `arm_c2_pro` | — | — | 1 | **—** | — | Kurnal die_analysis (C2 Pro (3.1GHz), incl. L2) |
| **Qualcomm Snapdragon 8 Elite Extreme Gen6(SM8975)** | TSMC N2P | Oryon M-Core (4.03GHz) | `qualcomm_oryon_gen4` | — | 5 | 1 | **—** | 4.97 | Kurnal die_analysis (Oryon M-Core (4.03GHz), excl. L2) |
| **Xiaomi Xring O3** | TSMC N3 系列 | C1 Pro | `arm_c1_pro` | — | 5 | 1.1 | **—** | 4.54 | Kurnal die_analysis (C1 Pro, incl. L2) |
| **MediaTek Dimensity 9600 Pro (MT6995)** | TSMC N2P | C2 Pro (4.35GHz) | `arm_c2_pro` | — | — | 1.15 | **—** | — | Kurnal die_analysis (C2 Pro (4.35GHz), incl. L2) |
| **Xiaomi Xring O3** | TSMC N3 系列 | C1 Premium | `arm_c1_premium` | — | 10 | 1.93 | **—** | 5.19 | Kurnal die_analysis (C1 Premium, incl. L2) |

## 5.3 On-Die CPU Cache Density Ranking (MB per 100 mm² Gross Die Area)

| Rank | Chip | Node | Die (mm²) | Total CPU Cache (MB) | Cache / 100 mm² | L2 (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|---------------------:|----------------:|--------:|--------:|---------:|
| 1 | **Intel Arrow Lake-S Compute Tile** | TSMC N3 系列 | 117.38 | 78.38 | **66.77** | 40 | 36 | — |
| 2 | **Apple A20 Pro (APL1Y01)** | TSMC N2 | 98.8 | 61.62 | **62.37** | 24 | — | 36 |
| 3 | **Intel Meteor Lake Compute Tile (6P+8E)** | TSMC N3 系列 | 68.12 | 41.41 | **60.78** | 16 | 24 | — |
| 4 | **AMD Strix Halo Zen5 CPU-Die** | TSMC N4 | 67.08 | 40.62 | **60.56** | 8 | 32 | — |
| 5 | **AMD Zen4 CPU-Die** | TSMC N5 | 69.52 | 40.5 | **58.26** | 8 | 32 | — |
| 6 | **AMD Zen5 CPU-Die** | TSMC N4 | 70.23 | 40.62 | **57.85** | 8 | 32 | — |
| 7 | **Apple A19 Pro(APL1V12)** | TSMC N3 系列 | 98.69 | 55.38 | **56.11** | 22 | — | 32 |
| 8 | **Apple A15 (APL1W07)** | TSMC N5 | 110.08 | 49.38 | **44.85** | 16 | — | 32 |
| 9 | **Apple A18 Pro(APL1V07)** | TSMC N3 系列 | 109.72 | 45.38 | **41.36** | 20 | — | 24 |
| 10 | **Apple A17Pro (APL1V02)** | TSMC N3 系列 | 113.99 | 45.38 | **39.81** | 20 | — | 24 |
| 11 | **Apple A16 (APL1W10)** | TSMC N4 | 115.36 | 45.38 | **39.33** | 20 | — | 24 |
| 12 | **Xiaomi Xring O3** | TSMC N3 系列 | 138.35 | 45.38 | **32.8** | 12 | 16 | 16 |
| 13 | **Apple A14 (APL1W01)** | TSMC N5 | 89.75 | 29.38 | **32.73** | 12 | — | 16 |
| 14 | **Apple A13 (APL1W85)** | TSMC N6 / N7 | 101.06 | 29.06 | **28.76** | 12 | — | 16 |
| 15 | **Apple A18 (APL1V08)** | TSMC N3 系列 | 92.43 | 25.38 | **27.45** | 12 | — | 12 |
| 16 | **Qualcomm Snapdragon 8Elite（SM8750)** | TSMC N3 系列 | 124.07 | 33.69 | **27.15** | 24 | — | 8 |
| 17 | **Qualcomm Snapdragon 8Elite Gen5（SM8850)** | TSMC N3 系列 | 126.21 | 33.69 | **26.69** | 24 | — | 8 |
| 18 | **Qualcomm Snapdragon X-Elite&X-Plus(X1E)** | TSMC N4 | 172.73 | 45.38 | **26.27** | 36 | — | 6 |
| 19 | **MediaTek Dimensity 9600 Pro (MT6995)** | TSMC N2P | 134.02 | 34.5 | **25.74** | 8.5 | 16 | 10 |
| 20 | **Intel Lunar Lake Compute Tile** | TSMC N3 系列 | 139.6 | 34.81 | **24.94** | 14 | 12 | 8 |
| 21 | **MediaTek Dimensity 9500 (MT6993)** | TSMC N3 系列 | 140.57 | 34.06 | **24.23** | 7 | 16 | 10 |
| 22 | **Xiaomi Xring O1** | TSMC N3 系列 | 114.48 | 27.62 | **24.13** | 10.5 | 16 | — |
| 23 | **MediaTek Dimensity 9400 (MT6991)** | TSMC N3 系列 | 126.26 | 30 | **23.76** | 7 | 12 | 10 |
| 24 | **Apple A12 (APL1W81)** | TSMC N6 / N7 | 85.24 | 18.75 | **22** | 10 | — | 8 |
| 25 | **Apple M1Pro（APL1103)** | TSMC N5 | 253.17 | 54.88 | **21.68** | 28 | — | 24 |
| 26 | **Apple M2Pro (APL1113)** | TSMC N5 | 294.73 | 63.25 | **21.46** | 36 | — | 24 |
| 27 | **Ampere Altra 80C** | TSMC N6 / N7 | 574 | 122 | **21.25** | 80 | — | 32 |
| 28 | **Apple M1 (APL1102)** | TSMC N5 | 123.04 | 26 | **21.13** | 16 | — | 8 |
| 29 | **Qualcomm Snapdragon 8sGen4(SM8735)** | TSMC N4 | 105.56 | 21 | **19.89** | 6 | 8 | 6 |
| 30 | **Apple M3 (APL1201)** | TSMC N3 系列 | 152.53 | 30 | **19.67** | 20 | — | 8 |

## 5.4 Reference TSMC SRAM Density Benchmarks (from untouched Kurnal Reference Data)

| Process | Provider | Library | Macro Density (Mbit/mm²) | Bitcell (µm²/bit) | Source |
|---------|----------|---------|-------------------------:|------------------:|--------|
| `TSMC-N2-HDC` | TSMC | HDC | 38.1 | 0.021 | ISSCC2025-29.1 |
| `TSMC-N3E/P-HDC` | TSMC | HDC | 34.1 | 0.021 | User Data |
| `TSMC-N3E/P-HDC` | Synopsys | HDC | 38.0 | 0.021 | ISSCC2025-29.4 |
| `TSMC-N3B-HDC` | TSMC | HDC | 34.68 | 0.0199 | User Data |
| `TSMC-N5-HDC` | TSMC | HDC | 32.2 | 0.021 | User Data |
| `TSMC-N7-HDC` | TSMC | HDC | 25.0 | 0.0274 | User Data |
