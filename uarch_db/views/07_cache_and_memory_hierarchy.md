# View 7: Cache & Memory Hierarchy Comparison (快取與記憶體階層專題對比)

專注對比各晶片的 L1I / L1D、L2（Private vs Shared Cluster）、L3、SLC / Infinity / MALL Cache 以及外部記憶體匯流排與頻寬。

| Vendor | Chip | Year | Primary L1I/L1D (KB) | Total L1 (KB) | Per-Cluster L2 Topology | Total L2 (MB) | L3 (MB) | SLC / MALL (MB) | Memory Type | Bus (bit) | Bandwidth (GB/s) |
|--------|------|-----:|----------------------|--------------:|-------------------------|--------------:|--------:|----------------:|-------------|----------:|-----------------:|
| Ampere | **Ampere Altra 80C** | 2020 | 64/64 | 10240 | 80×1MB | 80 | — | SLC 32 | 8-ch DDR4-3200 ECC (up to 4 TB/socket) | 512 | 204.8 |
| AMD | **AMD Strix Halo Full Package (Ryzen AI Max+ 395)** | 2025 | 32/48 | 1280 | 16×1MB | 16 | 64 | IC/MALL 32 | LPDDR5X-8000 | 256 | 256 |
| Intel | **Intel Arrow Lake-S Compute Tile** | 2024 | 64/48 | 2432 | 8×3MB; e_core: 16MB shared | 40 | 36 | — | — | — | — |
| Intel | **Intel Arrow Lake-S Full Package** | 2024 | 64/48 | 2432 | 8×3MB; e_core: 16MB shared | 40 | 36 | — | DDR5 | 128 | — |
| NVIDIA | **NVIDIA GB10** | 2025 | 64/64 | 2560 | 10×2MB; 10×512KB | 25 | 24 | SLC 16 | Unified LPDDR5X (128 GB) | 256 | 273 |
| Apple | **Apple M2Pro (APL1113)** | 2023 | 192/128 | 3328 | p_core: 32MB shared; e_core: 4MB shared | 36 | — | SLC 24 | LPDDR5-6400 | 256 | 204.8 |
| Apple | **Apple A20 Pro (APL1Y01)** | 2026 | 192/128 | 1664 | p_core: 16MB shared; e_core: 8MB shared | 24 | — | SLC 36 | LPDDR5X (WMCM side-by-side) | 96 | 115 |
| Apple | **Apple A19 Pro(APL1V12)** | 2025 | 192/128 | 1408 | p_core: 16MB shared; e_core: 6MB shared | 22 | — | SLC 32 | LPDDR5X-9600 | 64 | 76.8 |
| Apple | **Apple M1Pro（APL1103)** | 2021 | 192/128 | 2944 | p_core: 24MB shared; e_core: 4MB shared | 28 | — | SLC 24 | LPDDR5-6400 | 256 | 204.8 |
| Apple | **Apple A15 (APL1W07)** | 2021 | 192/128 | 1408 | p_core: 12MB shared; e_core: 4MB shared | 16 | — | SLC 32 | LPDDR4X | 64 | — |
| Apple | **Apple A16 (APL1W10)** | 2022 | 192/128 | 1408 | p_core: 16MB shared; e_core: 4MB shared | 20 | — | SLC 24 | LPDDR5 | 64 | 51.2 |
| Apple | **Apple A17Pro (APL1V02)** | 2023 | 192/128 | 1408 | p_core: 16MB shared; e_core: 4MB shared | 20 | — | SLC 24 | LPDDR5-6400 | 64 | 51.2 |
| Apple | **Apple A18 Pro(APL1V07)** | 2024 | 192/128 | 1408 | p_core: 16MB shared; e_core: 4MB shared | 20 | — | SLC 24 | LPDDR5X-7500 | 64 | 60 |
| Qualcomm | **<ES>Qualcomm Snapdragon X-Elite(SC8380)** | 2024 | 192/96 | 3456 | uniform: 36MB shared | 36 | — | SLC 6 | LPDDR5X | 128 | — |
| Qualcomm | **Qualcomm Snapdragon X-Elite&X-Plus(X1E)** | 2024 | 192/96 | 3456 | uniform: 36MB shared | 36 | — | SLC 6 | LPDDR5X-8448 | 128 | 135 |
| Xiaomi | **Xiaomi Xring O3** | 2026 | 64/128 | 1408 | 2×2MB; 4×1MB; 4×1MB | 12 | 16 | SLC 16 | LPDDR6-10667 | 96 | 114 |
| Intel | **Intel Meteor Lake Full Package** | 2023 | 64/48 | 1632 | 6×2MB; e_core: 4MB shared; lp_e: 2MB shared | 18 | 24 | — | DDR5-5600 / LPDDR5X-7467 | 128 | — |
| Intel | **Intel Meteor Lake Compute Tile (6P+8E)** | 2023 | 64/48 | 1440 | 6×2MB; e_core: 4MB shared | 16 | 24 | — | — | — | — |
| AMD | **AMD Strix Halo Zen5 CPU-Die** | 2025 | 32/48 | 640 | 8×1MB | 8 | 32 | — | — | — | — |
| AMD | **AMD Zen5 CPU-Die** | 2024 | 32/48 | 640 | 8×1MB | 8 | 32 | — | DDR5 (via separate TSMC N6 cIOD) | 128 | — |
| AMD | **AMD Zen4 CPU-Die** | 2022 | 32/32 | 512 | 8×1MB | 8 | 32 | — | DDR5 (via separate TSMC N6 cIOD) | 128 | — |
| AMD | **AMD Strix Point (Ryzen AI 300)** | 2024 | 32/48 | 960 | 4×1MB; 8×1MB | 12 | 24 | — | DDR5 / LPDDR5X-8000 | 128 | — |
| Apple | **Apple M3Pro (APL1203)** | 2023 | 192/128 | 3072 | p_core: 16MB shared; e_core: 4MB shared | 20 | — | SLC 12 | LPDDR5-6400 | 192 | 153.6 |
| Intel | **Intel Lunar Lake Compute Tile** | 2024 | 64/48 | 832 | 4×2.5MB; e_core: 4MB shared | 14 | 12 | SLC 8 | MoP LPDDR5X-8533 (16/32 GB on-package) | 128 | 136.5 |
| MediaTek | **MediaTek Dimensity 9600 Pro (MT6995)** | 2026 | 64/128 | — | 2×2MB; 3×1MB; 3×512KB | 8.5 | 16 | SLC 10 | LPDDR6 / LPDDR5X-10667 | 96 | 128 |
| MediaTek | **MediaTek Dimensity 9500 (MT6993)** | 2025 | 64/128 | 1088 | 1×2MB; 3×1MB; 4×512KB | 7 | 16 | SLC 10 | LPDDR5X-10667 | 64 | 85.3 |
| Qualcomm | **Qualcomm Snapdragon 8Elite Gen5（SM8850)** | 2025 | 192/96 | 1728 | prime: 12MB shared; big: 12MB shared | 24 | — | SLC 8 | LPDDR5X-10667 | 64 | 85.3 |
| Qualcomm | **Qualcomm Snapdragon 8Elite（SM8750)** | 2024 | 192/96 | 1728 | prime: 12MB shared; big: 12MB shared | 24 | — | SLC 8 | LPDDR5X-10600 | 64 | 84.8 |
| NVIDIA | **NVIDIA Thor** | 2025 | 64/64 | 1792 | 14×1MB | 14 | 16 | — | Unified LPDDR5X (128 GB) | 256 | 273 |
| Apple | **Apple M4 (APL1206)** | 2024 | 192/128 | 2432 | p_core: 16MB shared; e_core: 4MB shared | 20 | — | SLC 8 | LPDDR5X-7500 | 128 | 120 |
| Apple | **Apple M2 (APL1109)** | 2022 | 192/128 | 2048 | p_core: 16MB shared; e_core: 4MB shared | 20 | — | SLC 8 | LPDDR5-6400 | 128 | 102.4 |
| Apple | **Apple M3 (APL1201)** | 2023 | 192/128 | 2048 | p_core: 16MB shared; e_core: 4MB shared | 20 | — | SLC 8 | LPDDR5-6400 | 128 | 102.4 |
| MediaTek | **MediaTek Dimensity 9400 (MT6991)** | 2024 | 64/64 | 1024 | 1×2MB; 3×1MB; 4×512KB | 7 | 12 | SLC 10 | LPDDR5X-10667 | 64 | 85.3 |
| Apple | **Apple A14 (APL1W01)** | 2020 | 192/128 | 1408 | p_core: 8MB shared; e_core: 4MB shared | 12 | — | SLC 16 | LPDDR4X | 64 | — |
| Apple | **Apple A13 (APL1W85)** | 2019 | 128/128 | 1088 | p_core: 8MB shared; e_core: 4MB shared | 12 | — | SLC 16 | LPDDR4X | 64 | — |
| Xiaomi | **Xiaomi Xring O1** | 2025 | 64/64 | 1152 | 2×2MB; 4×1MB; 2×1MB; little: 0.5MB shared | 10.5 | 16 | — | LPDDR5T-9600 | 64 | 76.8 |
| Apple | **Apple M1 (APL1102)** | 2020 | 192/128 | 2048 | p_core: 12MB shared; e_core: 4MB shared | 16 | — | SLC 8 | LPDDR4X-4266 | 128 | 68.25 |
| Apple | **Apple A18 (APL1V08)** | 2024 | 192/128 | 1408 | p_core: 8MB shared; e_core: 4MB shared | 12 | — | SLC 12 | LPDDR5X-7500 | 64 | 60 |
| AMD | **AMD Phoenix 1 (Zen4)** | 2023 | 32/32 | 512 | 8×1MB | 8 | 16 | — | DDR5-5600 / LPDDR5X-7500 | 128 | — |
| Qualcomm | **Qualcomm Snapdragon 8 Elite Extreme Gen6(SM8975)** | 2026 | — | — | — | 16 | — | SLC 8 | LPDDR6 / LPDDR5X-10600 | 96 | 127.2 |
| MediaTek | **MediaTek Dimensity 9300 (MT6989)** | 2023 | 64/64 | 1024 | 1×1MB; 3×512KB; 4×256KB | 3.5 | 8 | SLC 10 | LPDDR5T-9600 | 64 | 76.8 |
| AMD | **AMD Phoenix 2 (Zen4 + Zen4c)** | 2023 | 32/32 | 384 | 2×1MB; 4×1MB | 6 | 16 | — | DDR5-5600 / LPDDR5X-7500 | 128 | — |
| Li Auto | **Li Auto M100-Ultra** | 2025 | 64/64 | 3328 | 24×256KB | 6 | 12 | — | LPDDR5X / LPDDR5 (8x 32-bit, up to 64 GB) | 256 | 273 |
| Qualcomm | **Qualcomm Snapdragon 8sGen4(SM8735)** | 2025 | 64/64 | 1024 | 1×1MB; 7×512KB | 6 | 8 | SLC 6 | LPDDR5X-4800 | 64 | 76.8 |
| AMD | **AMD Cezanne (Ryzen 5000 Mobile)** | 2021 | 32/32 | 512 | 8×512KB | 4 | 16 | — | DDR4-3200 / LPDDR4X-4266 | 128 | — |
| AMD | **AMD Rembrandt-R (Ryzen 6000 Mobile)** | 2022 | 32/32 | 512 | 8×512KB | 4 | 16 | — | DDR5-4800 / LPDDR5-6400 | 128 | — |
| Apple | **Apple A12 (APL1W81)** | 2018 | 128/128 | 768 | p_core: 8MB shared; e_core: 2MB shared | 10 | — | SLC 8 | LPDDR4X | 64 | — |
| MediaTek | **MediaTek Dimensity 9000 (MT6983)** | 2021 | 64/64 | 768 | 1×1MB; 3×512KB; little: 0.5MB shared | 3 | 8 | SLC 6 | LPDDR5X-7500 | 64 | 60 |
| MediaTek | **MediaTek Dimensity 9200 (MT6985)** | 2022 | 64/64 | 768 | 1×1MB; 3×512KB; little: 0.5MB shared | 3 | 8 | SLC 6 | LPDDR5X-8533 | 64 | 68.3 |
| Qualcomm | **Qualcomm Snapdragon 8Gen3（SM8650)** | 2023 | 64/64 | 896 | 1×1MB; 5×512KB; little: 0.25MB shared | 3.75 | 12 | — | LPDDR5X-4800 | 64 | 76.8 |
| Qualcomm | **Qualcomm Snapdragon 8+Gen1（SM8475)** | 2022 | 64/64 | 768 | 1×1MB; 3×512KB; little: 0.5MB shared | 3 | 6 | SLC 4 | LPDDR5-3200 | 64 | 51.2 |
| AMD | **AMD-Xbox Series S ** | 2020 | 32/32 | 512 | 8×512KB | 4 | 8 | — | GDDR6 | 128 | 224 |
| AMD | **AMD-Xbox Series X** | 2020 | 32/32 | 512 | 8×512KB | 4 | 8 | — | GDDR6 | 320 | 560 |
| Qualcomm | **Qualcomm Snapdragon 8Gen2（SM8550)** | 2022 | 64/64 | 832 | 1×1MB; 2×512KB; 2×512KB; little: 0.5MB shared | 3.5 | 8 | — | LPDDR5X-4200 | 64 | 67.2 |
| Qualcomm | **Qualcomm Snapdragon 7+Gen3&8sGen3（SM7675/SM8635)** | 2024 | 64/64 | 832 | 1×1MB; 4×512KB; little: 0.25MB shared | 3.25 | 8 | — | LPDDR5X-4200 | 64 | 67.2 |
| HUAWEI (HiSilicon) | **Hisilicon Hi36A0V100 (Kirin 9000)** | 2020 | 64/64 | 768 | 1×512KB; 3×512KB; 4×128KB | 2.5 | — | SLC 8 | LPDDR5 / LPDDR4X | 64 | — |
| NVIDIA | **NVIDIA Orin X** | 2022 | 64/64 | 1536 | 12×256KB | 3 | 6 | — | LPDDR5 (up to 64 GB) | 256 | 204.8 |
| Qualcomm | **Qualcomm Snapdragon 865（SM8250)** | 2020 | 64/64 | 768 | 1×512KB; 3×256KB; 4×128KB | 1.75 | 4 | SLC 3 | LPDDR5-2750 / LPDDR4X | 64 | 44 |
| Qualcomm | **Qualcomm Snapdragon XR2 Gen2 （SXR2230P）** | 2023 | 64/64 | 768 | — | — | — | SLC 8 | LPDDR5X / LPDDR5-6400 | 64 | — |
| Qualcomm | **Qualcomm Snapdragon 855 (SM8150)** | 2019 | 64/64 | 768 | 1×512KB; 3×256KB; 4×128KB | 1.75 | 2 | SLC 3 | LPDDR4X-2133 | 64 | 34.1 |
| HUAWEI (HiSilicon) | **Hisilicon Hi3680 (Kirin 980)** | 2018 | 64/64 | 768 | 2×512KB; 2×512KB; 4×128KB | 2.5 | 4 | — | LPDDR4X-2133 | 64 | 34.1 |
| HUAWEI (HiSilicon) | **Hisilicon Hi3690V100 (Kirin 990 4G)** | 2019 | 64/64 | 768 | 2×512KB; 2×512KB; 4×128KB | 2.5 | 4 | — | LPDDR4X-2133 | 64 | 34.1 |
| HUAWEI (HiSilicon) | **Hisilicon Hi3690V200 (Kirin 990 5G)** | 2019 | 64/64 | 768 | 2×512KB; 2×512KB; 4×128KB | 2.5 | 4 | — | LPDDR4X-2133 | 64 | 34.1 |
| MediaTek | **MediaTek Dimensity 8200 (MT6896)** | 2022 | 64/64 | 768 | 1×512KB; 3×512KB; 4×128KB | 2.5 | 4 | — | LPDDR5-6400 | 64 | 51.2 |
| Qualcomm | **Qualcomm Snapdragon 8cxGen1(SC8180)** | 2019 | 64/64 | 768 | 4×256KB; 4×128KB | 1.5 | 2 | SLC 3 | LPDDR4X-2133 | 128 | 68.2 |
| Qualcomm | **Qualcomm 7Gen4** | — | 64/64 | 832 | 1×512KB; 4×256KB; little: 0.25MB shared | 2.3 | 3 | — | LPDDR5X-4200 | 64 | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi6290(Kirin 985&Kirin 820)** | 2020 | 64/64 | 768 | 1×512KB; 3×512KB; 4×128KB | 2.5 | 2 | — | LPDDR4X-2133 | 64 | 34.1 |
| Qualcomm | **Qualcomm Snapdragon 7Gen3（SM7550)** | 2024 | 64/64 | 768 | 1×512KB; 3×256KB; little: 0.25MB shared | 1.5 | 3 | — | LPDDR5-3200 / LPDDR4X | 64 | — |
| Qualcomm | **Qualcomm Snapdragon 778G（SM7325）** | 2021 | 64/64 | 768 | 1×512KB; 3×256KB; 4×128KB | 1.75 | — | — | LPDDR5 / LPDDR4X-3200 | 64 | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi6280(Kirin 810)** | 2019 | 64/64 | 640 | 2×512KB; 6×128KB | 1.75 | — | — | LPDDR4X-2133 | 64 | 34.1 |
| Qualcomm | **<ES>Qualcomm snapdragon SDM1000** | 2018 | 64/64 | 768 | 4×256KB; 4×128KB | 1.5 | — | — | LPDDR4X | 128 | — |
| Intel | **Intel Meteor Lake SoC Tile** | 2023 | 64/32 | 192 | lp_e: 2MB shared | 2 | — | — | DDR5-5600 / LPDDR5X-7467 | 128 | — |
| Xilinx (AMD) | **Xilinx Versal AI Core** | 2020 | 48/32 | 288 | big: 1MB shared; 2×0KB | 1 | — | — | Integrated DDRMCs (DDR4 / LPDDR4) | — | — |
| AMD | **AMD GPU Navi10** | 2019 | — | — | — | — | — | GPU L2 4 | GDDR6 (14 Gbps) | 256 | 448 |
| AMD | **AMD GPU Navi21** | 2020 | — | — | — | — | — | IC/MALL 128 | GDDR6 (16–18 Gbps) | 256 | 576 |
| AMD | **AMD Strix Halo SoC / iGPU Die (Ryzen AI Max+ 395)** | 2025 | — | — | — | — | — | IC/MALL 32 | LPDDR5X-8000 | 256 | 256 |
| HUAWEI (HiSilicon) | **<ES>Hisilicon Hi36A0V010 (Kirin 9000 X1)** | 2020 | 64/64 | 768 | — | — | — | — | — | — | — |
| Intel | **Intel Arrow Lake-S SoC Tile** | 2024 | — | — | — | — | — | — | DDR5 (LGA 1851; DDR4 dropped) | 128 | — |
| Intel | **Intel Arc DG2-128 (ACM-G11)** | 2022 | — | — | — | — | — | GPU L2 4 | GDDR6 (15.5 Gbps) | 96 | 186 |
| Intel | **Intel Meteor Lake GPU Tile** | 2023 | — | — | — | — | — | GPU L2 4 | — | — | — |
| NVIDIA | **NVIDIA AD102(4090)** | 2022 | — | — | — | — | — | GPU L2 72 | GDDR6X (21 Gbps) | 384 | 1008 |
| NVIDIA | **NVIDIA AD103 (RTX 4080)** | 2022 | — | — | — | — | — | GPU L2 64 | GDDR6X (22.4 Gbps) | 256 | 716.8 |
| NVIDIA | **NVIDIA AD107 (RTX 4060)** | 2023 | — | — | — | — | — | GPU L2 24 | GDDR6 (17 Gbps) | 128 | 272 |
| NVIDIA | **NVIDIA GA100 (A100)** | 2020 | — | — | — | — | — | GPU L2 40 | HBM2e (80 GB SXM4) / HBM2 (40 GB) | 5120 | 2039 |
| NVIDIA | **GA102 (RTX 3090)** | 2020 | — | — | — | — | — | GPU L2 6 | GDDR6X PAM4 (19.5 Gbps) | 384 | 936.2 |
| NVIDIA | **NVIDIA GB202(5090)** | 2025 | — | — | — | — | — | GPU L2 96 | GDDR7 PAM3 (28 Gbps) | 512 | 1792 |
| NVIDIA | **GP102 (GTX 1080 Ti)** | 2017 | — | — | — | — | — | GPU L2 2.75 | GDDR5X (11 Gbps) | 352 | 484 |
| NVIDIA | **TU102 (RTX 2080 Ti)** | 2018 | — | — | — | — | — | GPU L2 5.5 | GDDR6 (14 Gbps) | 352 | 616 |
| Qualcomm | **Qualcomm QAM8797** | 2025 | 192/96 | 5184 | — | — | — | — | LPDDR5X | 256 | — |
| Qualcomm | **Qualcomm Snapdragon 8Gen5(SM8845)** | 2024 | 192/96 | 1728 | — | — | — | — | LPDDR5X-9600 | 64 | 76.8 |
| Qualcomm | **Qualcomm Snapdragon Wear W5+Gen1( W5100)** | 2022 | 32/32 | 256 | — | — | — | — | LPDDR4X-2133 | 16 | 8.53 |
