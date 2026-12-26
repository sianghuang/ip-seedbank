# View 6: Domain & Workload Category Comparisons (依應用領域分類對比)

將同類應用場景的晶片放在同一視角比較，並完整呈現非 CPU/GPU 專用晶片（Modem、NVSwitch、FPGA、IO/Base Tile、車用 AI SoC）的專屬微架構參數。

## Mobile Flagship & Midrange SoCs (41 顆)

| Vendor | Chip | Node | Year | Die (mm²) | Cores / Topology | Decode | ROB | L2+L3+SLC (MB) | GPU / NPU | Memory |
|--------|------|------|-----:|----------:|------------------|-------:|----:|---------------:|-----------|--------|
| Apple | **Apple A20 Pro (APL1Y01)** | TSMC N2 | 2026 | 98.8 | 2×`apple_a20_p`@4.93G + 4×`apple_a20_e` | — | — | 61.62 | Apple A20 Pro 7-core GPU (+FP8 Neural Accel/core) / Apple Dual 16-core (32-core) Neural Engine | LPDDR5X (WMCM side-by-side) 96b |
| MediaTek | **MediaTek Dimensity 9600 Pro (MT6995)** | TSMC N2P | 2026 | 134.02 | 2×`arm_c2_ultra`@4.55G + 3×`arm_c2_pro`@4.35G + 3×`arm_c2_pro`@3.1G | 10 | — | 34.5 | Arm Mali-G2 Ultra NX MP12 / MediaTek NPU 1090 + Super Efficient NPU 2.0 | LPDDR6 / LPDDR5X-10667 96b |
| Qualcomm | **Qualcomm Snapdragon 8 Elite Extreme Gen6(SM8975)** | TSMC N2P | 2026 | 133.19 | 2×`qualcomm_oryon_gen4`@5.01G + 3×`qualcomm_oryon_gen4`@4.03G + 3×`qualcomm_oryon_gen4`@3.74G | 9 | — | 24 | Adreno Gen 6 (Neural Fusion + matrix cores, 18 MB HPM) | LPDDR6 / LPDDR5X-10600 96b |
| Xiaomi | **Xiaomi Xring O3** | TSMC N3 系列 | 2026 | 138.35 | 2×`arm_c1_ultra`@4.35G + 4×`arm_c1_premium`@3.68G + 4×`arm_c1_pro`@3.15G | 10 | — | 45.38 | Arm Mali-G2 Ultra NX MP16 / Xiaomi Custom 4-Core NPU (200 TOPS) | LPDDR6-10667 96b |
| Apple | **Apple A19 Pro(APL1V12)** | TSMC N3 系列 | 2025 | 98.69 | 2×`apple_a19_p`@4.26G + 4×`apple_a19_e`@2.6G | — | — | 55.38 | Apple A19 Pro GPU (+2 Neural Accel/core) / Apple Neural Engine (16-core) | LPDDR5X-9600 64b |
| MediaTek | **MediaTek Dimensity 9500 (MT6993)** | TSMC N3 系列 | 2025 | 140.57 | 1×`arm_c1_ultra`@4.21G + 3×`arm_c1_premium`@3.5G + 4×`arm_c1_pro`@2.7G | 10 | 608 | 34.06 | Arm Mali-G1 Ultra MP12 / MediaTek NPU 990 (4x MDLA + 2x MVPU) (100 TOPS) | LPDDR5X-10667 64b |
| Qualcomm | **Qualcomm Snapdragon 8Elite Gen5（SM8850)** | TSMC N3 系列 | 2025 | 126.21 | 2×`qualcomm_oryon_gen3_prime`@4.6G + 6×`qualcomm_oryon_gen3_perf`@3.62G | 9 | 650 | 33.69 | Adreno 840 (sliced, 18 MB HPM) | LPDDR5X-10667 64b |
| Qualcomm | **Qualcomm Snapdragon 8sGen4(SM8735)** | TSMC N4 | 2025 | 105.56 | 1×`arm_cortex_x4`@3.21G + 7×`arm_cortex_a720`@3.0G | 10 | 384 | 21 | Adreno 825 (HW RT) | LPDDR5X-4800 64b |
| Xiaomi | **Xiaomi Xring O1** | TSMC N3 系列 | 2025 | 114.48 | 2×`arm_cortex_x925`@3.9G + 4×`arm_cortex_a725`@3.4G + 2×`arm_cortex_a725`@1.9G + 2×`arm_cortex_a520`@1.8G | 10 | 768 | 27.62 | Arm Immortalis-G925 MP16 / Xiaomi Custom 6-Core NPU (44 TOPS) | LPDDR5T-9600 64b |
| Apple | **Apple A18 (APL1V08)** | TSMC N3 系列 | 2024 | 92.43 | 2×`apple_m4_a18_p`@4.04G + 4×`apple_m4_a18_e`@2.42G | 10 | 700 | 25.38 | Apple G17P (5-core) / Apple Neural Engine (16-core) (35 TOPS) | LPDDR5X-7500 64b |
| Apple | **Apple A18 Pro(APL1V07)** | TSMC N3 系列 | 2024 | 109.72 | 2×`apple_m4_a18_p`@4.04G + 4×`apple_m4_a18_e`@2.42G | 10 | 700 | 45.38 | Apple G17P (6-core) / Apple Neural Engine (16-core) (35 TOPS) | LPDDR5X-7500 64b |
| MediaTek | **MediaTek Dimensity 9400 (MT6991)** | TSMC N3 系列 | 2024 | 126.26 | 1×`arm_cortex_x925`@3.62G + 3×`arm_cortex_x4`@3.3G + 4×`arm_cortex_a720`@2.4G | 10 | 768 | 30 | Arm Immortalis-G925 MP12 / MediaTek NPU 890 (50 TOPS) | LPDDR5X-10667 64b |
| Qualcomm | **Qualcomm Snapdragon 7+Gen3&8sGen3（SM7675/SM8635)** | TSMC N4 | 2024 | 89.54 | 1×`arm_cortex_x4`@3.0G + 4×`arm_cortex_a720`@2.8G + 3×`arm_cortex_a520`@2.0G | 10 | 384 | 12.06 | Adreno 735 (8s Gen 3) / Adreno 732 (7+ Gen 3) | LPDDR5X-4200 64b |
| Qualcomm | **Qualcomm Snapdragon 7Gen3（SM7550)** | TSMC N4 | 2024 | 55.17 | 1×`arm_cortex_a715`@2.63G + 3×`arm_cortex_a715`@2.4G + 4×`arm_cortex_a510`@1.8G | 5 | 192 | 5.25 | Adreno 720 | LPDDR5-3200 / LPDDR4X 64b |
| Qualcomm | **Qualcomm Snapdragon 8Elite（SM8750)** | TSMC N3 系列 | 2024 | 124.07 | 2×`qualcomm_oryon_gen2_prime`@4.32G + 6×`qualcomm_oryon_gen2_perf`@3.53G | 8 | 680 | 33.69 | Adreno 830 (3-slice, 12 MB HPM) | LPDDR5X-10600 64b |
| Qualcomm | **Qualcomm Snapdragon 8Gen5(SM8845)** | TSMC N4 | 2024 | 103.55 | 2×`qualcomm_oryon_gen3_prime`@3.8G + 6×`qualcomm_oryon_gen3_perf`@3.32G | 9 | 650 | — | Adreno 829 (sliced) | LPDDR5X-9600 64b |
| Apple | **Apple A17Pro (APL1V02)** | TSMC N3 系列 | 2023 | 113.99 | 2×`apple_m3_a17_p`@3.78G + 4×`apple_m3_a17_e`@2.11G | 9 | 680 | 45.38 | Apple G16P (HW RT, Mesh, Dyn Caching) / Apple Neural Engine (16-core) (35 TOPS) | LPDDR5-6400 64b |
| MediaTek | **MediaTek Dimensity 9300 (MT6989)** | TSMC N4 | 2023 | 140.35 | 1×`arm_cortex_x4`@3.25G + 3×`arm_cortex_x4`@2.85G + 4×`arm_cortex_a720`@2.0G | 10 | 384 | 22.5 | Arm Immortalis-G720 MP12 / MediaTek APU 790 | LPDDR5T-9600 64b |
| Qualcomm | **Qualcomm Snapdragon 8Gen3（SM8650)** | TSMC N4 | 2023 | 137.32 | 1×`arm_cortex_x4`@3.3G + 5×`arm_cortex_a720`@3.2G + 2×`arm_cortex_a520`@2.3G | 10 | 384 | 16.62 | Adreno 750 (HW RT, GI) | LPDDR5X-4800 64b |
| Apple | **Apple A16 (APL1W10)** | TSMC N4 | 2022 | 115.36 | 2×`apple_everest_p`@3.46G + 4×`apple_sawtooth_e`@2.02G | 8 | 630 | 45.38 | Apple G15P / Apple Neural Engine (16-core) (17 TOPS) | LPDDR5 64b |
| MediaTek | **MediaTek Dimensity 8200 (MT6896)** | TSMC N4 | 2022 | 84.93 | 1×`arm_cortex_a78`@3.1G + 3×`arm_cortex_a78`@3.0G + 4×`arm_cortex_a55`@2.0G | 4 | 160 | 7.25 | Arm Mali-G610 MC6 / MediaTek APU 580 | LPDDR5-6400 64b |
| MediaTek | **MediaTek Dimensity 9200 (MT6985)** | TSMC N4 | 2022 | 123.19 | 1×`arm_cortex_x3`@3.05G + 3×`arm_cortex_a715`@2.85G + 4×`arm_cortex_a510`@1.8G | 6 | 320 | 17.75 | Arm Immortalis-G715 MP11 (HW RT) / MediaTek APU 690 | LPDDR5X-8533 64b |
| Qualcomm | **Qualcomm Snapdragon 8+Gen1（SM8475)** | TSMC N4 | 2022 | 102.76 | 1×`arm_cortex_x2`@3.2G + 3×`arm_cortex_a710`@2.75G + 4×`arm_cortex_a510`@2.0G | 5 | 288 | 13.75 | Adreno 730 (~900 MHz) | LPDDR5-3200 64b |
| Qualcomm | **Qualcomm Snapdragon 8Gen2（SM8550)** | TSMC N4 | 2022 | 120.9 | 1×`arm_cortex_x3`@3.2G + 2×`arm_cortex_a715`@2.8G + 2×`arm_cortex_a710`@2.8G + 3×`arm_cortex_a510`@2.0G | 6 | 320 | 12.31 | Adreno 740 (HW RT) | LPDDR5X-4200 64b |
| Apple | **Apple A15 (APL1W07)** | TSMC N5 | 2021 | 110.08 | 2×`apple_avalanche_p`@3.24G + 4×`apple_blizzard_e`@2.01G | 8 | 650 | 49.38 | Apple G14P / Apple Neural Engine (16-core) (15.8 TOPS) | LPDDR4X 64b |
| MediaTek | **MediaTek Dimensity 9000 (MT6983)** | TSMC N4 | 2021 | 112.78 | 1×`arm_cortex_x2`@3.05G + 3×`arm_cortex_a710`@2.85G + 4×`arm_cortex_a510`@1.8G | 5 | 288 | 17.75 | Arm Mali-G710 MC10 / MediaTek APU 590 | LPDDR5X-7500 64b |
| Qualcomm | **Qualcomm Snapdragon 778G（SM7325）** | TSMC N6 / N7 | 2021 | — | 1×`arm_cortex_a78`@2.4G + 3×`arm_cortex_a78`@2.2G + 4×`arm_cortex_a55`@1.9G | 4 | 160 | 2.5 | Adreno 642L | LPDDR5 / LPDDR4X-3200 64b |
| Apple | **Apple A14 (APL1W01)** | TSMC N5 | 2020 | 89.75 | 2×`apple_firestorm_p`@3.0G + 4×`apple_icestorm_e`@1.82G | 8 | 630 | 29.38 | Apple G13P / Apple Neural Engine (16-core) (11 TOPS) | LPDDR4X 64b |
| HUAWEI (HiSilicon) | **<ES>Hisilicon Hi36A0V010 (Kirin 9000 X1)** | TSMC N5 | 2020 | 107.64 | 1×`arm_cortex_x1` + 3×`arm_cortex_a77` + 4×`arm_cortex_a55` | 5 | 224 | — | Mali-G78 class (ES) | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi36A0V100 (Kirin 9000)** | TSMC N5 | 2020 | 107.64 | 1×`arm_cortex_a77`@3.13G + 3×`arm_cortex_a77`@2.54G + 4×`arm_cortex_a55`@2.05G | 4 | 160 | 11.25 | Arm Mali-G78 MP24 / Huawei Da Vinci 2.0 (2 Big + 1 Tiny) | LPDDR5 / LPDDR4X 64b |
| HUAWEI (HiSilicon) | **Hisilicon Hi6290(Kirin 985&Kirin 820)** | TSMC N6 / N7 | 2020 | 75.3 | 1×`arm_cortex_a76`@2.58G + 3×`arm_cortex_a76`@2.4G + 4×`arm_cortex_a55`@1.84G | 4 | 128 | 5.25 | Mali-G77 MP8 (Kirin 985) / Mali-G57 MP6 (Kirin 820) / Huawei Da Vinci (1+1 on 985 / 1-core on 820) | LPDDR4X-2133 64b |
| Qualcomm | **Qualcomm Snapdragon 865（SM8250)** | TSMC N6 / N7 | 2020 | 86.9 | 1×`arm_cortex_a77`@2.84G + 3×`arm_cortex_a77`@2.42G + 4×`arm_cortex_a55`@1.8G | 4 | 160 | 9.5 | Adreno 650 | LPDDR5-2750 / LPDDR4X 64b |
| Apple | **Apple A13 (APL1W85)** | TSMC N6 / N7 | 2019 | 101.06 | 2×`apple_lightning_p`@2.65G + 4×`apple_thunder_e`@1.73G | 7 | 560 | 29.06 | Apple G12P / Apple Neural Engine (8-core) + AMX (6 TOPS) | LPDDR4X 64b |
| HUAWEI (HiSilicon) | **<ES>Hisilicon Hi6285(Kirin 815 ES)** | TSMC N6 / N7 | 2019 | 52.7 | — | — | — | — | — | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi3690V100 (Kirin 990 4G)** | TSMC N6 / N7 | 2019 | 99.04 | 2×`arm_cortex_a76`@2.86G + 2×`arm_cortex_a76`@2.09G + 4×`arm_cortex_a55`@1.86G | 4 | 128 | 7.25 | Arm Mali-G76 MP16 / Huawei Da Vinci NPU (1 Big + 1 Tiny) | LPDDR4X-2133 64b |
| HUAWEI (HiSilicon) | **Hisilicon Hi3690V200 (Kirin 990 5G)** | TSMC N6 / N7 | 2019 | 117.07 | 2×`arm_cortex_a76`@2.86G + 2×`arm_cortex_a76`@2.36G + 4×`arm_cortex_a55`@1.95G | 4 | 128 | 7.25 | Arm Mali-G76 MP16 / Huawei Da Vinci NPU (2 Big + 1 Tiny) | LPDDR4X-2133 64b |
| HUAWEI (HiSilicon) | **Hisilicon Hi6280(Kirin 810)** | TSMC N6 / N7 | 2019 | 46.25 | 2×`arm_cortex_a76`@2.27G + 6×`arm_cortex_a55`@1.88G | 4 | 128 | 2.38 | Arm Mali-G52 MP6 / Huawei Da Vinci NPU (Ascend D100 Lite) | LPDDR4X-2133 64b |
| Qualcomm | **Qualcomm Snapdragon 855 (SM8150)** | TSMC N6 / N7 | 2019 | 76.53 | 1×`arm_cortex_a76`@2.84G + 3×`arm_cortex_a76`@2.42G + 4×`arm_cortex_a55`@1.8G | 4 | 128 | 7.5 | Adreno 640 | LPDDR4X-2133 64b |
| Apple | **Apple A12 (APL1W81)** | TSMC N6 / N7 | 2018 | 85.24 | 2×`apple_vortex_p`@2.49G + 4×`apple_tempest_e`@1.59G | 7 | 352 | 18.75 | Apple G11P / Apple Neural Engine (8-core) (5 TOPS) | LPDDR4X 64b |
| HUAWEI (HiSilicon) | **Hisilicon Hi3680 (Kirin 980)** | TSMC N6 / N7 | 2018 | 77.82 | 2×`arm_cortex_a76`@2.6G + 2×`arm_cortex_a76`@1.92G + 4×`arm_cortex_a55`@1.8G | 4 | 128 | 7.25 | Arm Mali-G76 MP10 / Dual-Core NPU (Cambricon 1H) | LPDDR4X-2133 64b |
| Qualcomm | **Qualcomm 7Gen4** | TSMC N4 | — | 70.35 | 1×`arm_cortex_a720`@2.8G + 4×`arm_cortex_a720`@2.4G + 3×`arm_cortex_a520`@1.8G | 5 | 192 | 6.11 | Adreno 722 | LPDDR5X-4200 64b |

## Client Arm SoCs, Desktop CCDs & Mobile APUs (25 顆)

| Vendor | Chip | Node | Year | Die (mm²) | Cores / Topology | Decode | ROB | L2+L3+SLC (MB) | GPU / NPU | Memory |
|--------|------|------|-----:|----------:|------------------|-------:|----:|---------------:|-----------|--------|
| AMD | **AMD Strix Halo Full Package (Ryzen AI Max+ 395)** | TSMC N4 | 2025 | — | 16×`amd_zen5` | 8 | 448 | 81.25 | Radeon 8060S (RDNA 3.5, 20 WGP) / AMD XDNA 2 (50 TOPS) | LPDDR5X-8000 256b |
| AMD | **AMD Strix Halo Zen5 CPU-Die** | TSMC N4 | 2025 | 67.08 | 8×`amd_zen5` | 8 | 448 | 40.62 | — | — |
| AMD | **AMD Strix Point (Ryzen AI 300)** | TSMC N4 | 2024 | 225.64 | 4×`amd_zen5_mobile` + 8×`amd_zen5_mobile` | 8 | 448 | 36.94 | Radeon 890M (RDNA 3.5) / AMD XDNA 2 (50 TOPS) | DDR5 / LPDDR5X-8000 128b |
| AMD | **AMD Zen5 CPU-Die** | TSMC N4 | 2024 | 70.23 | 8×`amd_zen5` | 8 | 448 | 40.62 | — | DDR5 (via separate TSMC N6 cIOD) 128b |
| Apple | **Apple M4 (APL1206)** | TSMC N3 系列 | 2024 | 169.35 | 4×`apple_m4_a18_p`@4.41G + 6×`apple_m4_a18_e`@2.85G | 10 | 700 | 30.38 | Apple G17G (10-core) / Apple Neural Engine (16-core) (38 TOPS) | LPDDR5X-7500 128b |
| Intel | **Intel Arrow Lake-S Compute Tile** | TSMC N3 系列 | 2024 | 117.38 | 8×`intel_lion_cove` + 16×`intel_skymont` | 8 | 576 | 78.38 | — | — |
| Intel | **Intel Arrow Lake-S Full Package** | TSMC N3 系列 | 2024 | — | 8×`intel_lion_cove` + 16×`intel_skymont` | 8 | 576 | 78.38 | Intel Xe-LPG (4 Xe-Cores) / Intel NPU 3 (13 TOPS) | DDR5 128b |
| Intel | **Intel Lunar Lake Compute Tile** | TSMC N3 系列 | 2024 | 139.6 | 4×`intel_lion_cove` + 4×`intel_skymont` | 8 | 576 | 34.81 | Intel Arc 140V (8 Xe2-Cores, 64 XMX) / Intel NPU 4 (48 TOPS) | MoP LPDDR5X-8533 (16/32 GB on-package) 128b |
| Qualcomm | **<ES>Qualcomm Snapdragon X-Elite(SC8380)** | TSMC N4 | 2024 | — | 12×`qualcomm_oryon_gen1`@3.8G | 8 | 680 | 45.38 | Adreno X1-85 (ES) | LPDDR5X 128b |
| Qualcomm | **Qualcomm Snapdragon X-Elite&X-Plus(X1E)** | TSMC N4 | 2024 | 172.73 | 12×`qualcomm_oryon_gen1`@4.3G | 8 | 680 | 45.38 | Adreno X1-85 (up to 4.6 TFLOPS, 1.5 GHz) / Hexagon NPU (45 TOPS) | LPDDR5X-8448 128b |
| AMD | **AMD Phoenix 1 (Zen4)** | TSMC N4 | 2023 | 176.76 | 8×`amd_zen4` | 4 | 320 | 24.5 | Radeon 780M (RDNA 3) / AMD Ryzen AI XDNA (10 TOPS) | DDR5-5600 / LPDDR5X-7500 128b |
| AMD | **AMD Phoenix 2 (Zen4 + Zen4c)** | TSMC N4 | 2023 | 135.99 | 2×`amd_zen4` + 4×`amd_zen4` | 4 | 320 | 22.38 | Radeon 740M (RDNA 3) | DDR5-5600 / LPDDR5X-7500 128b |
| Apple | **Apple M2Pro (APL1113)** | TSMC N5 | 2023 | 294.73 | 8×`apple_avalanche_p`@3.68G + 4×`apple_blizzard_e`@2.42G | 8 | 650 | 63.25 | Apple G14S (19-core) / Apple Neural Engine (16-core) (15.8 TOPS) | LPDDR5-6400 256b |
| Apple | **Apple M3 (APL1201)** | TSMC N3 系列 | 2023 | 152.53 | 4×`apple_m3_a17_p`@4.05G + 4×`apple_m3_a17_e`@2.75G | 9 | 680 | 30 | Apple G16G (10-core, Dyn Cache + HW RT) / Apple Neural Engine (16-core) (18 TOPS) | LPDDR5-6400 128b |
| Apple | **Apple M3Pro (APL1203)** | TSMC N3 系列 | 2023 | 219.22 | 6×`apple_m3_a17_p`@4.05G + 6×`apple_m3_a17_e`@2.75G | 9 | 680 | 35 | Apple G16S (18-core) / Apple Neural Engine (16-core) (18 TOPS) | LPDDR5-6400 192b |
| Intel | **Intel Meteor Lake Compute Tile (6P+8E)** | TSMC N3 系列 | 2023 | 68.12 | 6×`intel_redwood_cove` + 8×`intel_crestmont` | 6 | 512 | 41.41 | — | — |
| Intel | **Intel Meteor Lake Full Package** | TSMC N5 | 2023 | — | 6×`intel_redwood_cove` + 8×`intel_crestmont` + 2×`intel_crestmont` | 6 | 512 | 43.59 | Intel Arc Xe-LPG (8 Xe-Cores) / Intel AI Boost (NPU 3) (11.5 TOPS) | DDR5-5600 / LPDDR5X-7467 128b |
| AMD | **AMD Rembrandt-R (Ryzen 6000 Mobile)** | TSMC N6 / N7 | 2022 | 208.65 | 8×`amd_zen3` | 4 | 256 | 20.5 | Radeon 680M (RDNA 2) | DDR5-4800 / LPDDR5-6400 128b |
| AMD | **AMD Zen4 CPU-Die** | TSMC N5 | 2022 | 69.52 | 8×`amd_zen4` | 4 | 320 | 40.5 | — | DDR5 (via separate TSMC N6 cIOD) 128b |
| Apple | **Apple M2 (APL1109)** | TSMC N5 | 2022 | 153.22 | 4×`apple_avalanche_p`@3.49G + 4×`apple_blizzard_e`@2.42G | 8 | 650 | 30 | Apple G14G (10-core) / Apple Neural Engine (16-core) (15.8 TOPS) | LPDDR5-6400 128b |
| AMD | **AMD Cezanne (Ryzen 5000 Mobile)** | TSMC N6 / N7 | 2021 | 179.58 | 8×`amd_zen3` | 4 | 256 | 20.5 | Radeon Vega 8 iGPU | DDR4-3200 / LPDDR4X-4266 128b |
| Apple | **Apple M1Pro（APL1103)** | TSMC N5 | 2021 | 253.17 | 8×`apple_firestorm_p`@3.23G + 2×`apple_icestorm_e`@2.06G | 8 | 630 | 54.88 | Apple G13S (16-core) / Apple Neural Engine (16-core) (11 TOPS) | LPDDR5-6400 256b |
| Apple | **Apple M1 (APL1102)** | TSMC N5 | 2020 | 123.04 | 4×`apple_firestorm_p`@3.2G + 4×`apple_icestorm_e`@2.06G | 8 | 630 | 26 | Apple G13G (8-core) / Apple Neural Engine (16-core) (11 TOPS) | LPDDR4X-4266 128b |
| Qualcomm | **Qualcomm Snapdragon 8cxGen1(SC8180)** | TSMC N6 / N7 | 2019 | 105.46 | 4×`arm_cortex_a76`@2.84G + 4×`arm_cortex_a55`@1.9G | 4 | 128 | 7.25 | Adreno 680 | LPDDR4X-2133 128b |
| Qualcomm | **<ES>Qualcomm snapdragon SDM1000** | TSMC N6 / N7 | 2018 | — | 4×`arm_cortex_a75` + 4×`arm_cortex_a55` | 3 | 128 | 2.25 | Pre-Adreno 680 ES | LPDDR4X 128b |

## Client Multi-Tile Breakdown (Intel & AMD Tiles) (9 顆)

| Vendor | Chip | Domain | Node | Year | Die (mm²) | Primary CPU / GPU | Specialized Architecture Highlights |
|--------|------|--------|------|-----:|----------:|-------------------|-------------------------------------|
| AMD | **AMD Strix Halo SoC / iGPU Die (Ryzen AI Max+ 395)** | `client_cpu_tile` | TSMC N4 | 2025 | 307.58 | `amd_rdna3_5` | **interconnect**: Parallel fan-out IFOP w/ TSV to 1–2 Zen 5 CCDs; **io**: PCIe 4.0 x16, USB4 PHY, Dual Media Engine, Display Engine; **bus_audit_note**: 256-bit LPDDR5X (corrects Kurnal note '4x 32-bit') |
| Intel | **Intel Arrow Lake-S GPU Tile** | `client_cpu_tile` | TSMC N5 | 2024 | 23.14 | `intel_xe_lpg` | **foundry**: TSMC N5P; **interconnect**: Foveros 3D (25 um pitch) |
| Intel | **Intel Arrow Lake-S IO Tile** | `client_cpu_tile` | TSMC N6 / N7 | 2024 | 24.68 | — | **foundry**: TSMC N6; **role**: I/O Extender Tile; **interfaces**: PCIe 5.0/4.0 & Thunderbolt 4 |
| Intel | **Intel Arrow Lake-S SoC Tile** | `client_cpu_tile` | TSMC N6 / N7 | 2024 | 86.58 | — | **foundry**: TSMC N6; **blocks**: Dual-ch DDR5 MC, NPU 3 (~13 TOPS), Media & Display Engines (LP-E cores omitted on desktop ARL-S) |
| Intel | **Intel Lunar Lake Base Tile** | `client_cpu_tile` | TSMC N6 / N7 | 2024 | 219.69 | — | **foundry**: Intel 22FFL / 1227.1 (disagrees w/ Kurnal TSMC N6/N7 tag); **role**: Active/Passive Foveros 3D Interposer Base Tile (36 um pitch); **function**: Interconnects Compute & Platform tiles + routes MoP LPDDR5X & power delivery |
| Intel | **Intel Lunar Lake Platform Controller Tile** | `client_cpu_tile` | TSMC N6 / N7 | 2024 | 45.69 | — | **foundry**: TSMC N6; **role**: Platform Controller Tile; **interfaces**: PCIe 5.0/4.0, Thunderbolt 4 / USB4, Wi-Fi 7, Security Engine; **interconnect**: Foveros 3D (36 um pitch) |
| Intel | **Intel Meteor Lake GPU Tile** | `client_cpu_tile` | TSMC N5 | 2023 | 41.87 | `intel_xe_lpg` | **foundry**: TSMC N5; **interconnect**: Foveros 3D (36 um pitch) to Base/SoC Tile |
| Intel | **Intel Meteor Lake IO Tile** | `client_cpu_tile` | TSMC N6 / N7 | 2023 | 24.68 | — | **foundry**: TSMC N6; **role**: I/O Extender Tile; **interfaces**: PCIe Gen4/Gen5 lanes, Thunderbolt 4; **interconnect**: Foveros 3D (36 um pitch) |
| Intel | **Intel Meteor Lake SoC Tile** | `client_cpu_tile` | TSMC N6 / N7 | 2023 | 96.78 | 2×`intel_crestmont` | **foundry**: TSMC N6; **blocks**: 2x LP-E Crestmont, NPU 3 (~11.5 TOPS), Media Engine (AV1), Display Engine, Dual-ch Memory Controller |

## Discrete, Datacenter & Workstation GPUs / Superchips (12 顆)

| Vendor | Chip | Node | Year | Die (mm²) | Cores / Topology | Decode | ROB | L2+L3+SLC (MB) | GPU / NPU | Memory |
|--------|------|------|-----:|----------:|------------------|-------:|----:|---------------:|-----------|--------|
| NVIDIA | **NVIDIA GB10** | TSMC N3 系列 | 2025 | — | 10×`arm_cortex_x925`@4.0G + 10×`arm_cortex_a725`@2.8G | 10 | 768 | 67.5 | NVIDIA Blackwell GB10 (48 SMs, CC 12.1) / Blackwell 5th-Gen Tensor Cores (1000 TOPS) | Unified LPDDR5X (128 GB) 256b |
| NVIDIA | **NVIDIA GB202(5090)** | TSMC N4 | 2025 | 761.56 | — | — | — | — | GeForce RTX 5090 (GB202) | GDDR7 PAM3 (28 Gbps) 512b |
| NVIDIA | **NVIDIA AD107 (RTX 4060)** | TSMC N4 | 2023 | 162.68 | — | — | — | — | GeForce RTX 4060 (AD107) | GDDR6 (17 Gbps) 128b |
| Intel | **Intel Arc DG2-128 (ACM-G11)** | TSMC N6 / N7 | 2022 | 155.78 | — | — | — | — | Intel Arc A380 / A370M (ACM-G11) | GDDR6 (15.5 Gbps) 96b |
| NVIDIA | **NVIDIA AD102(4090)** | TSMC N4 | 2022 | 616.03 | — | — | — | — | GeForce RTX 4090 (AD102) | GDDR6X (21 Gbps) 384b |
| NVIDIA | **NVIDIA AD103 (RTX 4080)** | TSMC N4 | 2022 | 386.01 | — | — | — | — | GeForce RTX 4080 (AD103) | GDDR6X (22.4 Gbps) 256b |
| AMD | **AMD GPU Navi21** | TSMC N6 / N7 | 2020 | 519.21 | — | — | — | — | Radeon RX 6900/6950 XT (Navi 21) | GDDR6 (16–18 Gbps) 256b |
| NVIDIA | **NVIDIA GA100 (A100)** | TSMC N6 / N7 | 2020 | 829.78 | — | — | — | — | NVIDIA A100 SXM4 (GA100) | HBM2e (80 GB SXM4) / HBM2 (40 GB) 5120b |
| NVIDIA | **GA102 (RTX 3090)** | Samsung 8N | 2020 | 642.27 | — | — | — | — | GeForce RTX 3090 (GA102) | GDDR6X PAM4 (19.5 Gbps) 384b |
| AMD | **AMD GPU Navi10** | TSMC N6 / N7 | 2019 | 249.61 | — | — | — | — | Radeon RX 5700 XT (Navi 10) | GDDR6 (14 Gbps) 256b |
| NVIDIA | **TU102 (RTX 2080 Ti)** | TSMC 12FFN | 2018 | 764.34 | — | — | — | — | GeForce RTX 2080 Ti (TU102) | GDDR6 (14 Gbps) 352b |
| NVIDIA | **GP102 (GTX 1080 Ti)** | TSMC 16FF | 2017 | 481.28 | — | — | — | — | GeForce GTX 1080 Ti (GP102) | GDDR5X (11 Gbps) 352b |

## Automotive & Edge AI SoCs (4 顆)

| Vendor | Chip | Node | Year | Die (mm²) | Cores / Topology | Decode | ROB | L2+L3+SLC (MB) | GPU / NPU | Memory |
|--------|------|------|-----:|----------:|------------------|-------:|----:|---------------:|-----------|--------|
| Li Auto | **Li Auto M100-Ultra** | TSMC N5 | 2025 | 410.97 | 24×`arm_cortex_a78`@2.3G + 4×`sifive_x280` | 4 | 160 | 21.25 | Li Auto Orchestrated Dataflow NPU (14 TPB clusters / 56 TPBs) (1280 TOPS) | LPDDR5X / LPDDR5 (8x 32-bit, up to 64 GB) 256b |
| NVIDIA | **NVIDIA Thor** | TSMC N4 | 2025 | 402.18 | 14×`arm_neoverse_v3ae`@2.6G | 10 | 384 | 31.75 | NVIDIA Blackwell Thor (sm_110, MIG) / Blackwell sm_110 Datacenter-Class Tensor Cores (TMEM+TMA) (2070 TOPS) | Unified LPDDR5X (128 GB) 256b |
| Qualcomm | **Qualcomm QAM8797** | TSMC N3 系列 | 2025 | 394.36 | 18×`qualcomm_oryon_gen3_prime` | 9 | 650 | — | Automotive Adreno (HW RT, up to 16 displays) | LPDDR5X 256b |
| NVIDIA | **NVIDIA Orin X** | Samsung 8N | 2022 | 447.75 | 12×`arm_cortex_a78`@2.2G | 4 | 160 | 10.5 | NVIDIA Ampere GA10B (Orin, CC 8.7) / 2x NVDLA v2.0 + PVA v2.0 + Ampere Tensor Cores (275 TOPS) | LPDDR5 (up to 64 GB) 256b |

## Server CPU, FPGA/AI SoC, Console SoCs & Specialized Chips (Modems, Switches, Wireless, XR, Wearable, TV) (15 顆)

| Vendor | Chip | Domain | Node | Year | Die (mm²) | Primary CPU / GPU | Specialized Architecture Highlights |
|--------|------|--------|------|-----:|----------:|-------------------|-------------------------------------|
| Apple | **Apple C1 Modem (APL1114)** | `modem` | TSMC N5 Family | 2025 | 39.8 | — | **foundry**: TSMC 4nm (N4 / N5 Family, 16 metal layers, 39.80 mm2); **3gpp_release**: Release 15 (+ select Rel 16 elements); **spectrum**: Sub-6 GHz 5G only (NO mmWave), <=160 MHz BW, 4x4 MIMO, 3x–4x DL CA; **peak_dl_est**: ~4 Gbps est. (official undisclosed); **sram_measured**: 64 KiB SRAM macro @ 27.47 Mbit/mm2 (0.02403 um2 bitcell) |
| Apple | **Apple C1 RF (APL1088)** | `modem_rf` | TSMC N7 Family | 2025 | 40.74 | — | **foundry**: TSMC N7 Family (40.74 mm2, tapeout 2022/2023); **role**: Sub-6 GHz 5G/4G RF Transceiver paired with C1 Baseband APL1114; **sram_measured**: 64 KiB SRAM macros @ 19.6–23.8 Mbit/mm2 (0.027465 um2 bitcell) |
| Apple | **Apple N1 (338S01212)** | `wireless_connectivity` | TSMC N7 HP | 2025 | 27.8 | — | **foundry**: TSMC N7 HP (27.80 mm2, tapeout 2024); **standards**: Wi-Fi 7 (802.11be, 2x2 MIMO), Bluetooth 6.0, Thread; **role**: Apple custom wireless combo SoC replacing Broadcom; **sram_measured**: 64 KiB SRAM macro @ 20.215 Mbit/mm2 (0.029327 um2 bitcell) |
| Apple | **Apple N1 PMIC (Renesas D3217B)** | `pmic` | Renesas | 2025 | 6.73 | — | **vendor**: Renesas D3217B; **die_area**: 6.73 mm2 (2.02 x 3.33 mm); **role**: Companion Power Management IC for Apple N1 |
| Qualcomm | **Qualcomm Snapdragon XR2 Gen2 （SXR2230P）** | `xr_soc` | TSMC N4 | 2023 | — | 4×`arm_cortex_a78`@2.4G + 2×`arm_cortex_a78`@2.05G | TSMC N4 confirmed by TechInsights & Kurnal (Meta Quest 3). |
| MediaTek | **MediaTek MT9802** | `smart_tv_soc` | TSMC N6 / N7 | 2022 | 93.96 | — | **category**: B2B Smart TV & Mini-LED 4K/320Hz Monitor Scaler SoC; **foundry**: TSMC N6 / N7 (93.96 mm2); **cpu_gpu_status**: Multi-core Arm Cortex + Mali + MiraVision AI-PQ (exact core models/counts NDA / undisclosed) |
| Qualcomm | **Qualcomm modem SDX70M** | `modem` | TSMC N4 | 2022 | — | — | **3gpp_release**: Release 16 / 17; **peak_dl_gbps**: 10.0; **peak_ul_gbps**: 3.5; **mmwave_bw**: 800–1,000 MHz (8–10CC); **sub6_bw**: 300 MHz (4x Sub-6 CA + mmWave-Sub6 CA) |
| Qualcomm | **Qualcomm Snapdragon Wear W5+Gen1( W5100)** | `wearable_soc` | TSMC N4 | 2022 | — | 4×`arm_cortex_a53`@1.7G | In-order quad Cortex-A53 wearable SoC (ROB N/A for in-order). |
| AMD | **AMD-Xbox Series S ** | `console_soc` | TSMC N6 / N7 | 2020 | 196.3 | 8×`amd_zen2`@3.6G | — |
| AMD | **AMD-Xbox Series X** | `console_soc` | TSMC N6 / N7 | 2020 | 359.36 | 8×`amd_zen2`@3.8G | — |
| Ampere | **Ampere Altra 80C** | `server_cpu` | TSMC N6 / N7 | 2020 | 574 | 80×`arm_neoverse_n1`@3.3G | **interconnect**: Arm CMN-600 Coherent Mesh w/ distributed snoop filters; **io**: 128 lanes PCIe Gen4 (CCIX capable); **tdp_w**: 210W (Q80-30 @ 3.0G) / 250W (Q80-33 @ 3.3G) |
| NVIDIA | **NVIDIA NVLink 3.0 LR10 (891-A1)** | `interconnect_switch` | TSMC N6 / N7 | 2020 | 157.33 | — | **codename**: LR10 (Limerock) — NVSwitch Gen 2; **ports**: 36x NVLink 3.0 ports @ 50 GB/s bidir (25 GB/s unidir); **aggregate_bandwidth**: 1.8 TB/s bidirectional (2x Gen-1 SV10); **architecture**: Non-blocking crossbar w/ hardware multicast & SHARP in-network reductions; **deployment**: 6x LR10 per DGX/HGX A100 (600 GB/s bidir per GPU, 4.8 TB/s 8-GPU fabric) |
| Qualcomm | **Qualcomm modem SDX65M** | `modem` | TSMC N4 | 2020 | — | — | **3gpp_release**: Release 16 (upgradable); **peak_dl_gbps**: 10.0; **peak_ul_gbps**: 3.5; **mmwave_bw**: 1,000 MHz (10CC); **sub6_bw**: 300 MHz (5CC) + mmWave-Sub6 CA |
| Xilinx (AMD) | **Xilinx Versal AI Core** | `fpga_ai_soc` | TSMC N6 / N7 | 2020 | 450.44 | 2×`arm_cortex_a72` + 2×`arm_cortex_r5f` | **device_part**: XCVC1902 (TSMC N7, 450.44 mm2); **fpga_fabric**: 899,840 LUTs (~1,968K System Logic Cells), 1,968 DSP58 engines, 967 BRAM (34 Mb), 463 URAM (130 Mb); **aie_vliw**: 7-way VLIW (1 scalar + 2 moves + 2x256b vec load + 1x256b vec store + 1 vec ALU/MAC) + 512b SIMD (1024b regs) |
| Qualcomm | **Qualcomm modem SDX55M** | `modem` | TSMC N6 / N7 | 2019 | — | — | **3gpp_release**: Release 15; **peak_dl_gbps**: 7.5; **peak_ul_gbps**: 3.0; **mmwave_bw**: 800 MHz (8CC, 2x2 MIMO); **sub6_bw**: 200 MHz (4x4 MIMO) |

