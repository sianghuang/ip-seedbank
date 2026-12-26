# View 3: GPU Microarchitecture & Chip Comparison (GPU 微架構與繪圖晶片對比)

## 3.1 GPU Architecture Templates (Per-SM / CU / Xe-Core / Shader Core)

| GPU uArch | Arch Name | Unit Type | FP32 ALUs/Unit | Warp/Wave | Schedulers/Unit | RegFile (KB/Unit) | L1+Shared (KB/Unit) | Matrix/Tensor/Unit | RT/Unit | Max Threads/Unit | Sources |
|-----------|-----------|-----------|---------------:|----------:|----------------:|------------------:|--------------------:|-------------------:|--------:|-----------------:|---------|
| `amd_rdna1` | AMD RDNA 1 (GFX10.1) | CU (2 CUs per WGP) | 64 | 32 (Wave64 compat) | 2 | 256 | 80 | 0 | 0 | 1280 | `amd_gpuopen_rdna_vega` |
| `amd_rdna2` | AMD RDNA 2 (GFX10.3) | CU (2 CUs per WGP) | 64 | 32 (Wave64 compat) | 2 | 256 | 80 | DP4a INT8 | 1 | 1024 | `amd_gpuopen_rdna_vega` |
| `amd_rdna3` | AMD RDNA 3 (GFX11) | CU (2 CUs per WGP) | 64 | 32 (Wave64 compat) | 2 | 256 | 96 | 2 WMMA (on VALU) | 1 | 1024 | `amd_gpuopen_rdna_vega` |
| `amd_rdna3_5` | AMD RDNA 3.5 (GFX11.5) | CU (2 CUs per WGP) | 64 | 32 (Wave64 compat) | 2 | 384 | 96 | 2 WMMA (on VALU) | 1 | 1024 | `amd_gpuopen_rdna_vega`, `chips_and_cheese_amd_rdna_strix` |
| `amd_vega_gcn5` | AMD Vega (GCN 5) | CU (Compute Unit) | 64 | 64 | 4 | 256 | 80 | 0 | 0 | 2560 | `amd_gpuopen_rdna_vega` |
| `apple_gpu_g13_g19` | Apple GPU TBDR Family (G11P–G19 / Dynamic Caching + Neural Accelerators) | Apple GPU Core | 128 | 32 | — | — | — | — | — | — | `apple_newsroom_a19_a20_c1_n1` |
| `arm_mali_immortalis` | Arm Mali / Immortalis / Mali-G1 & G2 Ultra (Bifrost→Valhall→5th Gen) | Shader Core (MP/MC) | — | 16 | — | — | — | — | — | — | `arm_lumex_c1_c2_official` |
| `intel_xe2_lpg` | Intel Xe2-LPG (Battlemage / Lunar Lake) | Xe2-Core | 128 | 16 (SIMD16 native) | 8 | 512 | 192 | 8 XMX (2048-bit) | 1 | 1024 | `chips_and_cheese_intel_xe2`, `intel_official_xe_hpg_xe2` |
| `intel_xe_hpg` | Intel Xe-HPG (Alchemist) | Xe-Core | 128 | 8 (SIMD8 XVE) | 16 | 1024 | 192 | 16 XMX | 1 | 1024 | `intel_official_xe_hpg_xe2` |
| `intel_xe_lpg` | Intel Xe-LPG (Meteor Lake / Arrow Lake-S) | Xe-Core | 128 | 8 (SIMD8 XVE) | 16 | 1024 | 192 | 0 (DP4a only) | 1 | 1024 | `intel_official_xe_hpg_xe2` |
| `nvidia_ada_lovelace` | NVIDIA Ada Lovelace (CC 8.9) | SM (Streaming Multiprocessor) | 128 | 32 | 4 | 256 | 128 | 4 Gen-4 Tensor Cores (FP8 + Transformer Engine) | 1 | 1536 | `nvidia_whitepaper_ada_lovelace` |
| `nvidia_ampere_ga100` | NVIDIA Ampere Compute (GA100 / CC 8.0) | SM (Streaming Multiprocessor) | 64 | 32 | 4 | 256 | 192 | 4 Gen-3 Tensor Cores (FP64/TF32/BF16/INT8 + 2:4) | 0 | 2048 | `nvidia_whitepaper_ampere_ga100` |
| `nvidia_ampere_ga102` | NVIDIA Ampere Graphics (GA102 / CC 8.6) | SM (Streaming Multiprocessor) | 128 | 32 | 4 | 256 | 128 | 4 Gen-3 Tensor Cores (TF32/BF16 + sparsity) | 1 | 1536 | `nvidia_whitepaper_ampere_ga102` |
| `nvidia_ampere_orin_ga10b` | NVIDIA Ampere Embedded (GA10B / CC 8.7) | SM (Streaming Multiprocessor) | 128 | 32 | 4 | 256 | 192 | 4 Gen-3 Tensor Cores | 1 | 2048 | `nvidia_jetson_orin_datasheet` |
| `nvidia_blackwell_client` | NVIDIA RTX Blackwell (GB202 / GB10; CC 12.0/12.1) | SM (Streaming Multiprocessor) | 128 | 32 | 4 | 256 | 128 | 4 Gen-5 Tensor Cores (FP4/FP6/FP8 + Neural Shaders) | 1 | 1536 | `nvidia_whitepaper_rtx_blackwell_gb202` |
| `nvidia_blackwell_thor_sm110` | NVIDIA Blackwell Automotive/Robotics (Thor / sm_110 / CC 11.0) | SM (Datacenter-lineage Blackwell SM) | 128 | 32 | 4 | 256 | 256 | Gen-5 Datacenter Tensor (tcgen05 + TMEM + TMA; FP4/FP8) | — | 1536 | `nvidia_jetson_thor_sm110_docs` |
| `nvidia_pascal_gp102` | NVIDIA Pascal (GP102 / CC 6.1) | SM (Streaming Multiprocessor) | 128 | 32 | 4 | 256 | 144 | 0 | 0 | 2048 | `nvidia_whitepaper_pascal_gp102` |
| `nvidia_turing_tu102` | NVIDIA Turing (TU102 / CC 7.5) | SM (Streaming Multiprocessor) | 64 | 32 | 4 | 256 | 96 | 8 Gen-2 Tensor Cores | 1 | 1024 | `nvidia_whitepaper_turing_tu102` |
| `qualcomm_adreno_6xx_7xx` | Qualcomm Adreno 600 / 700 Series (TBDR) | Adreno Shader Processor (SP) | — | — | — | — | — | — | — | — | `qualcomm_official_product_briefs` |
| `qualcomm_adreno_8xx_sliced` | Qualcomm Adreno 800 Series (Sliced Architecture) | Adreno Slice | — | — | — | — | — | — | — | — | `qualcomm_official_product_briefs` |

## 3.2 Discrete, Datacenter, Console & High-End Integrated GPU Chips

| Vendor | Chip | Node | Year | Die (mm²) | GPU uArch | Compute Units (Enabled / Full) | Total FP32 Cores | GPU L2 (MB) | Infinity/MALL (MB) | Memory Bus & Type | Measured SM/Core Area (mm²) |
|--------|------|------|-----:|----------:|-----------|-------------------------------:|-----------------:|------------:|-------------------:|-------------------|----------------------------:|
| AMD | **AMD Strix Halo Full Package (Ryzen AI Max+ 395)** | TSMC N4 | 2025 | — | `amd_rdna3_5` | 40 CUs | 2560 | 2 | 32 | 256-bit LPDDR5X-8000 | — |
| AMD | **AMD Strix Halo SoC / iGPU Die (Ryzen AI Max+ 395)** | TSMC N4 | 2025 | 307.58 | `amd_rdna3_5` | 40 CUs | 2560 | 2 | 32 | 256-bit LPDDR5X-8000 | — |
| AMD | **AMD Strix Point (Ryzen AI 300)** | TSMC N4 | 2024 | 225.64 | `amd_rdna3_5` | 16 CUs | 1024 | 2 | — | 128-bit DDR5 / LPDDR5X-8000 | — |
| AMD | **AMD Phoenix 1 (Zen4)** | TSMC N4 | 2023 | 176.76 | `amd_rdna3` | 12 CUs | 768 | 2 | — | 128-bit DDR5-5600 / LPDDR5X-7500 | — |
| AMD | **AMD Phoenix 2 (Zen4 + Zen4c)** | TSMC N4 | 2023 | 135.99 | `amd_rdna3` | 4 CUs | 256 | — | — | 128-bit DDR5-5600 / LPDDR5X-7500 | — |
| AMD | **AMD Rembrandt-R (Ryzen 6000 Mobile)** | TSMC N6 / N7 | 2022 | 208.65 | `amd_rdna2` | 12 CUs | 768 | 2 | — | 128-bit DDR5-4800 / LPDDR5-6400 | — |
| AMD | **AMD Cezanne (Ryzen 5000 Mobile)** | TSMC N6 / N7 | 2021 | 179.58 | `amd_vega_gcn5` | 8 CUs | 512 | — | — | 128-bit DDR4-3200 / LPDDR4X-4266 | — |
| AMD | **AMD GPU Navi21** | TSMC N6 / N7 | 2020 | 519.21 | `amd_rdna2` | 80 CUs | 5120 | 4 | 128 | 256-bit GDDR6 (16–18 Gbps) | — |
| AMD | **AMD-Xbox Series S ** | TSMC N6 / N7 | 2020 | 196.3 | `amd_rdna2` | 20 CUs | 1280 | 2 | — | 128-bit GDDR6 | — |
| AMD | **AMD-Xbox Series X** | TSMC N6 / N7 | 2020 | 359.36 | `amd_rdna2` | 52 / 56 CUs | 3328 | 5 | — | 320-bit GDDR6 | — |
| AMD | **AMD GPU Navi10** | TSMC N6 / N7 | 2019 | 249.61 | `amd_rdna1` | 40 CUs | 2560 | 4 | — | 256-bit GDDR6 (14 Gbps) | — |
| Apple | **Apple A20 Pro (APL1Y01)** | TSMC N2 | 2026 | 98.8 | `apple_gpu_g13_g19` | 7 GPU Cores | — | — | — | 96-bit LPDDR5X (WMCM side-by-side) | 2.48 |
| Apple | **Apple A19 Pro(APL1V12)** | TSMC N3 系列 | 2025 | 98.69 | `apple_gpu_g13_g19` | 6 GPU Cores | 768 | — | — | 64-bit LPDDR5X-9600 | 2.96 |
| Apple | **Apple A18 Pro(APL1V07)** | TSMC N3 系列 | 2024 | 109.72 | `apple_gpu_g13_g19` | 6 GPU Cores | 768 | — | — | 64-bit LPDDR5X-7500 | 2.77 |
| Apple | **Apple M4 (APL1206)** | TSMC N3 系列 | 2024 | 169.35 | `apple_gpu_g13_g19` | 10 GPU Cores | 1280 | — | — | 128-bit LPDDR5X-7500 | — |
| Apple | **Apple A17Pro (APL1V02)** | TSMC N3 系列 | 2023 | 113.99 | `apple_gpu_g13_g19` | 6 GPU Cores | 768 | — | — | 64-bit LPDDR5-6400 | — |
| Apple | **Apple M2Pro (APL1113)** | TSMC N5 | 2023 | 294.73 | `apple_gpu_g13_g19` | 19 GPU Cores | 2432 | — | — | 256-bit LPDDR5-6400 | — |
| Apple | **Apple M3 (APL1201)** | TSMC N3 系列 | 2023 | 152.53 | `apple_gpu_g13_g19` | 10 GPU Cores | 1280 | — | — | 128-bit LPDDR5-6400 | — |
| Apple | **Apple M3Pro (APL1203)** | TSMC N3 系列 | 2023 | 219.22 | `apple_gpu_g13_g19` | 18 GPU Cores | 2304 | — | — | 192-bit LPDDR5-6400 | — |
| Apple | **Apple M2 (APL1109)** | TSMC N5 | 2022 | 153.22 | `apple_gpu_g13_g19` | 10 GPU Cores | 1280 | — | — | 128-bit LPDDR5-6400 | — |
| Apple | **Apple M1Pro（APL1103)** | TSMC N5 | 2021 | 253.17 | `apple_gpu_g13_g19` | 16 GPU Cores | 2048 | — | — | 256-bit LPDDR5-6400 | — |
| Apple | **Apple M1 (APL1102)** | TSMC N5 | 2020 | 123.04 | `apple_gpu_g13_g19` | 8 GPU Cores | 1024 | — | — | 128-bit LPDDR4X-4266 | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi36A0V100 (Kirin 9000)** | TSMC N5 | 2020 | 107.64 | `arm_mali_immortalis` | 24 Cores | — | — | — | 64-bit LPDDR5 / LPDDR4X | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi6290(Kirin 985&Kirin 820)** | TSMC N6 / N7 | 2020 | 75.3 | `arm_mali_immortalis` | 8 Cores | — | — | — | 64-bit LPDDR4X-2133 | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi3690V100 (Kirin 990 4G)** | TSMC N6 / N7 | 2019 | 99.04 | `arm_mali_immortalis` | 16 Cores | — | — | — | 64-bit LPDDR4X-2133 | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi3690V200 (Kirin 990 5G)** | TSMC N6 / N7 | 2019 | 117.07 | `arm_mali_immortalis` | 16 Cores | — | — | — | 64-bit LPDDR4X-2133 | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi6280(Kirin 810)** | TSMC N6 / N7 | 2019 | 46.25 | `arm_mali_immortalis` | 6 Cores | — | — | — | 64-bit LPDDR4X-2133 | — |
| HUAWEI (HiSilicon) | **Hisilicon Hi3680 (Kirin 980)** | TSMC N6 / N7 | 2018 | 77.82 | `arm_mali_immortalis` | 10 Cores | — | — | — | 64-bit LPDDR4X-2133 | — |
| Intel | **Intel Arrow Lake-S GPU Tile** | TSMC N5 | 2024 | 23.14 | `intel_xe_lpg` | 4 Xe-Cores | 512 | — | — | — | — |
| Intel | **Intel Lunar Lake Compute Tile** | TSMC N3 系列 | 2024 | 139.6 | `intel_xe2_lpg` | 8 Xe2-Cores | 1024 | 8 | — | 128-bit MoP LPDDR5X-8533 (16/32 GB on-package) | — |
| Intel | **Intel Meteor Lake GPU Tile** | TSMC N5 | 2023 | 41.87 | `intel_xe_lpg` | 8 Xe-Cores | 1024 | 4 | — | — | — |
| Intel | **Intel Meteor Lake Full Package** | TSMC N5 | 2023 | — | `intel_xe_lpg` | 8 Xe-Cores | 1024 | 4 | — | 128-bit DDR5-5600 / LPDDR5X-7467 | — |
| Intel | **Intel Arc DG2-128 (ACM-G11)** | TSMC N6 / N7 | 2022 | 155.78 | `intel_xe_hpg` | 8 Xe-Cores | 1024 | 4 | — | 96-bit GDDR6 (15.5 Gbps) | — |
| MediaTek | **MediaTek Dimensity 9600 Pro (MT6995)** | TSMC N2P | 2026 | 134.02 | `arm_mali_immortalis` | 12 Cores | — | — | — | 96-bit LPDDR6 / LPDDR5X-10667 | 1.5 |
| MediaTek | **MediaTek Dimensity 9500 (MT6993)** | TSMC N3 系列 | 2025 | 140.57 | `arm_mali_immortalis` | 12 Cores | — | 2 | — | 64-bit LPDDR5X-10667 | 1.55 |
| MediaTek | **MediaTek Dimensity 9400 (MT6991)** | TSMC N3 系列 | 2024 | 126.26 | `arm_mali_immortalis` | 12 Cores | — | — | — | 64-bit LPDDR5X-10667 | 1.39 |
| MediaTek | **MediaTek Dimensity 9300 (MT6989)** | TSMC N4 | 2023 | 140.35 | `arm_mali_immortalis` | 12 Cores | — | — | — | 64-bit LPDDR5T-9600 | — |
| MediaTek | **MediaTek Dimensity 8200 (MT6896)** | TSMC N4 | 2022 | 84.93 | `arm_mali_immortalis` | 6 Cores | — | — | — | 64-bit LPDDR5-6400 | — |
| MediaTek | **MediaTek Dimensity 9200 (MT6985)** | TSMC N4 | 2022 | 123.19 | `arm_mali_immortalis` | 11 Cores | — | — | — | 64-bit LPDDR5X-8533 | — |
| MediaTek | **MediaTek Dimensity 9000 (MT6983)** | TSMC N4 | 2021 | 112.78 | `arm_mali_immortalis` | 10 Cores | — | — | — | 64-bit LPDDR5X-7500 | — |
| NVIDIA | **NVIDIA GB10** | TSMC N3 系列 | 2025 | — | `nvidia_blackwell_client` | 48 SMs | 6144 | 24 | — | 256-bit Unified LPDDR5X (128 GB) | 1.32 |
| NVIDIA | **NVIDIA GB202(5090)** | TSMC N4 | 2025 | 761.56 | `nvidia_blackwell_client` | 170 / 192 SMs | 21760 | 96 | — | 512-bit GDDR7 PAM3 (28 Gbps) | 1.16 |
| NVIDIA | **NVIDIA Thor** | TSMC N4 | 2025 | 402.18 | `nvidia_blackwell_thor_sm110` | 20 / 22 SMs | 2560 | 32 | — | 256-bit Unified LPDDR5X (128 GB) | 2.96 |
| NVIDIA | **NVIDIA AD107 (RTX 4060)** | TSMC N4 | 2023 | 162.68 | `nvidia_ada_lovelace` | 24 SMs | 3072 | 24 | — | 128-bit GDDR6 (17 Gbps) | — |
| NVIDIA | **NVIDIA AD102(4090)** | TSMC N4 | 2022 | 616.03 | `nvidia_ada_lovelace` | 128 / 144 SMs | 16384 | 72 | — | 384-bit GDDR6X (21 Gbps) | 1.19 |
| NVIDIA | **NVIDIA AD103 (RTX 4080)** | TSMC N4 | 2022 | 386.01 | `nvidia_ada_lovelace` | 76 / 80 SMs | 9728 | 64 | — | 256-bit GDDR6X (22.4 Gbps) | — |
| NVIDIA | **NVIDIA Orin X** | Samsung 8N | 2022 | 447.75 | `nvidia_ampere_orin_ga10b` | 16 SMs | 2048 | 4 | — | 256-bit LPDDR5 (up to 64 GB) | 3.45 |
| NVIDIA | **NVIDIA GA100 (A100)** | TSMC N6 / N7 | 2020 | 829.78 | `nvidia_ampere_ga100` | 108 / 128 SMs | 6912 | 40 | — | 5120-bit HBM2e (80 GB SXM4) / HBM2 (40 GB) | — |
| NVIDIA | **GA102 (RTX 3090)** | Samsung 8N | 2020 | 642.27 | `nvidia_ampere_ga102` | 82 / 84 SMs | 10496 | 6 | — | 384-bit GDDR6X PAM4 (19.5 Gbps) | 2.59 |
| NVIDIA | **TU102 (RTX 2080 Ti)** | TSMC 12FFN | 2018 | 764.34 | `nvidia_turing_tu102` | 68 / 72 SMs | 4352 | 5.5 | — | 352-bit GDDR6 (14 Gbps) | — |
| NVIDIA | **GP102 (GTX 1080 Ti)** | TSMC 16FF | 2017 | 481.28 | `nvidia_pascal_gp102` | 28 / 30 SMs | 3584 | 2.75 | — | 352-bit GDDR5X (11 Gbps) | — |
| Qualcomm | **Qualcomm QAM8797** | TSMC N3 系列 | 2025 | 394.36 | `qualcomm_adreno_8xx_sliced` | — | — | — | — | 256-bit LPDDR5X | — |
| Xiaomi | **Xiaomi Xring O3** | TSMC N3 系列 | 2026 | 138.35 | `arm_mali_immortalis` | 16 Cores | — | — | — | 96-bit LPDDR6-10667 | 1.61 |
| Xiaomi | **Xiaomi Xring O1** | TSMC N3 系列 | 2025 | 114.48 | `arm_mali_immortalis` | 16 Cores | — | 4 | — | 64-bit LPDDR5T-9600 | 1.34 |
