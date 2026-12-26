# View 4: Generational Evolution by Architecture Lineage (各廠世代演進視角)

按時間軸追蹤各產品線在製程微縮、Decode Width、ROB 深度與快取容量上的世代演進與增幅。

## Apple A-Series Mobile SoCs (A12 → A20 Pro) (`apple_a_series`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2018 | **Apple A12 (APL1W81)** | TSMC N6 / N7 | 85.24 | `apple_vortex_p` | 7 | 352 | 50.29 | 10 | — | 8 |
| 2019 | **Apple A13 (APL1W85)** | TSMC N6 / N7 | 101.06 | `apple_lightning_p` | 7 (0.0%) | 560 (+59.1%) | 80 | 12 | — | 16 |
| 2020 | **Apple A14 (APL1W01)** | TSMC N5 | 89.75 | `apple_firestorm_p` | 8 (+14.3%) | 630 (+12.5%) | 78.75 | 12 | — | 16 |
| 2021 | **Apple A15 (APL1W07)** | TSMC N5 | 110.08 | `apple_avalanche_p` | 8 (0.0%) | 650 (+3.2%) | 81.25 | 16 | — | 32 |
| 2022 | **Apple A16 (APL1W10)** | TSMC N4 | 115.36 | `apple_everest_p` | 8 (0.0%) | 630 (-3.1%) | 78.75 | 20 | — | 24 |
| 2023 | **Apple A17Pro (APL1V02)** | TSMC N3 系列 | 113.99 | `apple_m3_a17_p` | 9 (+12.5%) | 680 (+7.9%) | 75.56 | 20 | — | 24 |
| 2024 | **Apple A18 (APL1V08)** | TSMC N3 系列 | 92.43 | `apple_m4_a18_p` | 10 (+11.1%) | 700 (+2.9%) | 70 | 12 | — | 12 |
| 2024 | **Apple A18 Pro(APL1V07)** | TSMC N3 系列 | 109.72 | `apple_m4_a18_p` | 10 (0.0%) | 700 (0.0%) | 70 | 20 | — | 24 |
| 2025 | **Apple A19 Pro(APL1V12)** | TSMC N3 系列 | 98.69 | `apple_a19_p` | — | — | — | 22 | — | 32 |
| 2026 | **Apple A20 Pro (APL1Y01)** | TSMC N2 | 98.8 | `apple_a20_p` | — | — | — | 24 | — | 36 |

## Apple M-Series Client SoCs (M1 → M4) (`apple_m_series`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2020 | **Apple M1 (APL1102)** | TSMC N5 | 123.04 | `apple_firestorm_p` | 8 | 630 | 78.75 | 16 | — | 8 |
| 2021 | **Apple M1Pro（APL1103)** | TSMC N5 | 253.17 | `apple_firestorm_p` | 8 (0.0%) | 630 (0.0%) | 78.75 | 28 | — | 24 |
| 2022 | **Apple M2 (APL1109)** | TSMC N5 | 153.22 | `apple_avalanche_p` | 8 (0.0%) | 650 (+3.2%) | 81.25 | 20 | — | 8 |
| 2023 | **Apple M2Pro (APL1113)** | TSMC N5 | 294.73 | `apple_avalanche_p` | 8 (0.0%) | 650 (0.0%) | 81.25 | 36 | — | 24 |
| 2023 | **Apple M3 (APL1201)** | TSMC N3 系列 | 152.53 | `apple_m3_a17_p` | 9 (+12.5%) | 680 (+4.6%) | 75.56 | 20 | — | 8 |
| 2023 | **Apple M3Pro (APL1203)** | TSMC N3 系列 | 219.22 | `apple_m3_a17_p` | 9 (0.0%) | 680 (0.0%) | 75.56 | 20 | — | 12 |
| 2024 | **Apple M4 (APL1206)** | TSMC N3 系列 | 169.35 | `apple_m4_a18_p` | 10 (+11.1%) | 700 (+2.9%) | 70 | 20 | — | 8 |

## Qualcomm Snapdragon 8 Flagship Series (855 → 8 Elite Extreme Gen 6) (`qualcomm_sd8_flagship`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2019 | **Qualcomm Snapdragon 855 (SM8150)** | TSMC N6 / N7 | 76.53 | `arm_cortex_a76` | 4 | 128 | 32 | 1.75 | 2 | 3 |
| 2020 | **Qualcomm Snapdragon 865（SM8250)** | TSMC N6 / N7 | 86.9 | `arm_cortex_a77` | 4 (0.0%) | 160 (+25.0%) | 40 | 1.75 | 4 | 3 |
| 2022 | **Qualcomm Snapdragon 8+Gen1（SM8475)** | TSMC N4 | 102.76 | `arm_cortex_x2` | 5 (+25.0%) | 288 (+80.0%) | 57.6 | 3 | 6 | 4 |
| 2022 | **Qualcomm Snapdragon 8Gen2（SM8550)** | TSMC N4 | 120.9 | `arm_cortex_x3` | 6 (+20.0%) | 320 (+11.1%) | 53.33 | 3.5 | 8 | — |
| 2023 | **Qualcomm Snapdragon 8Gen3（SM8650)** | TSMC N4 | 137.32 | `arm_cortex_x4` | 10 (+66.7%) | 384 (+20.0%) | 38.4 | 3.75 | 12 | — |
| 2024 | **Qualcomm Snapdragon 8Elite（SM8750)** | TSMC N3 系列 | 124.07 | `qualcomm_oryon_gen2_prime` | 8 (-20.0%) | 680 (+77.1%) | 85 | 24 | — | 8 |
| 2024 | **Qualcomm Snapdragon 8Gen5(SM8845)** | TSMC N4 | 103.55 | `qualcomm_oryon_gen3_prime` | 9 (+12.5%) | 650 (-4.4%) | 72.22 | — | — | — |
| 2025 | **Qualcomm Snapdragon 8Elite Gen5（SM8850)** | TSMC N3 系列 | 126.21 | `qualcomm_oryon_gen3_prime` | 9 (0.0%) | 650 (0.0%) | 72.22 | 24 | — | 8 |
| 2026 | **Qualcomm Snapdragon 8 Elite Extreme Gen6(SM8975)** | TSMC N2P | 133.19 | `qualcomm_oryon_gen4` | 9 (0.0%) | — | — | 16 | — | 8 |

## Qualcomm Snapdragon 7 / 8s Mid-High Series (`qualcomm_sd7_midrange`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2021 | **Qualcomm Snapdragon 778G（SM7325）** | TSMC N6 / N7 | — | `arm_cortex_a78` | 4 | 160 | 40 | 1.75 | — | — |
| 2024 | **Qualcomm Snapdragon 7+Gen3&8sGen3（SM7675/SM8635)** | TSMC N4 | 89.54 | `arm_cortex_x4` | 10 (+150.0%) | 384 (+140.0%) | 38.4 | 3.25 | 8 | — |
| 2024 | **Qualcomm Snapdragon 7Gen3（SM7550)** | TSMC N4 | 55.17 | `arm_cortex_a715` | 5 (-50.0%) | 192 (-50.0%) | 38.4 | 1.5 | 3 | — |
| 2025 | **Qualcomm Snapdragon 8sGen4(SM8735)** | TSMC N4 | 105.56 | `arm_cortex_x4` | 10 (+100.0%) | 384 (+100.0%) | 38.4 | 6 | 8 | 6 |
| — | **Qualcomm 7Gen4** | TSMC N4 | 70.35 | `arm_cortex_a720` | 5 (-50.0%) | 192 (-50.0%) | 38.4 | 2.3 | 3 | — |

## Qualcomm Arm PC Series (SDM1000 → 8cx → X Elite) (`qualcomm_pc_arm`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2018 | **<ES>Qualcomm snapdragon SDM1000** | TSMC N6 / N7 | — | `arm_cortex_a75` | 3 | 128 | 42.67 | 1.5 | — | — |
| 2019 | **Qualcomm Snapdragon 8cxGen1(SC8180)** | TSMC N6 / N7 | 105.46 | `arm_cortex_a76` | 4 (+33.3%) | 128 (0.0%) | 32 | 1.5 | 2 | 3 |
| 2024 | **<ES>Qualcomm Snapdragon X-Elite(SC8380)** | TSMC N4 | — | `qualcomm_oryon_gen1` | 8 (+100.0%) | 680 (+431.2%) | 85 | 36 | — | 6 |
| 2024 | **Qualcomm Snapdragon X-Elite&X-Plus(X1E)** | TSMC N4 | 172.73 | `qualcomm_oryon_gen1` | 8 (0.0%) | 680 (0.0%) | 85 | 36 | — | 6 |

## MediaTek Dimensity Flagship Series (9000 → 9600 Pro) (`mediatek_dimensity_flagship`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2021 | **MediaTek Dimensity 9000 (MT6983)** | TSMC N4 | 112.78 | `arm_cortex_x2` | 5 | 288 | 57.6 | 3 | 8 | 6 |
| 2022 | **MediaTek Dimensity 9200 (MT6985)** | TSMC N4 | 123.19 | `arm_cortex_x3` | 6 (+20.0%) | 320 (+11.1%) | 53.33 | 3 | 8 | 6 |
| 2023 | **MediaTek Dimensity 9300 (MT6989)** | TSMC N4 | 140.35 | `arm_cortex_x4` | 10 (+66.7%) | 384 (+20.0%) | 38.4 | 3.5 | 8 | 10 |
| 2024 | **MediaTek Dimensity 9400 (MT6991)** | TSMC N3 系列 | 126.26 | `arm_cortex_x925` | 10 (0.0%) | 768 (+100.0%) | 76.8 | 7 | 12 | 10 |
| 2025 | **MediaTek Dimensity 9500 (MT6993)** | TSMC N3 系列 | 140.57 | `arm_c1_ultra` | 10 (0.0%) | 608 (-20.8%) | 60.8 | 7 | 16 | 10 |
| 2026 | **MediaTek Dimensity 9600 Pro (MT6995)** | TSMC N2P | 134.02 | `arm_c2_ultra` | 10 (0.0%) | — | — | 8.5 | 16 | 10 |

## HiSilicon Kirin Series (980 → 9000) (`hisilicon_kirin`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2018 | **Hisilicon Hi3680 (Kirin 980)** | TSMC N6 / N7 | 77.82 | `arm_cortex_a76` | 4 | 128 | 32 | 2.5 | 4 | — |
| 2019 | **Hisilicon Hi3690V100 (Kirin 990 4G)** | TSMC N6 / N7 | 99.04 | `arm_cortex_a76` | 4 (0.0%) | 128 (0.0%) | 32 | 2.5 | 4 | — |
| 2019 | **Hisilicon Hi3690V200 (Kirin 990 5G)** | TSMC N6 / N7 | 117.07 | `arm_cortex_a76` | 4 (0.0%) | 128 (0.0%) | 32 | 2.5 | 4 | — |
| 2020 | **<ES>Hisilicon Hi36A0V010 (Kirin 9000 X1)** | TSMC N5 | 107.64 | `arm_cortex_x1` | 5 (+25.0%) | 224 (+75.0%) | 44.8 | — | — | — |
| 2020 | **Hisilicon Hi36A0V100 (Kirin 9000)** | TSMC N5 | 107.64 | `arm_cortex_a77` | 4 (-20.0%) | 160 (-28.6%) | 40 | 2.5 | — | 8 |

## Xiaomi Xring Flagship Series (O1 → O3) (`xiaomi_xring`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2025 | **Xiaomi Xring O1** | TSMC N3 系列 | 114.48 | `arm_cortex_x925` | 10 | 768 | 76.8 | 10.5 | 16 | — |
| 2026 | **Xiaomi Xring O3** | TSMC N3 系列 | 138.35 | `arm_c1_ultra` | 10 (0.0%) | — | — | 12 | 16 | 16 |

## AMD Desktop / Workstation Zen CCDs (Zen 4 → Zen 5) (`amd_zen_ccd`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2022 | **AMD Zen4 CPU-Die** | TSMC N5 | 69.52 | `amd_zen4` | 4 | 320 | 80 | 8 | 32 | — |
| 2024 | **AMD Zen5 CPU-Die** | TSMC N4 | 70.23 | `amd_zen5` | 8 (+100.0%) | 448 (+40.0%) | 56 | 8 | 32 | — |
| 2025 | **AMD Strix Halo Zen5 CPU-Die** | TSMC N4 | 67.08 | `amd_zen5` | 8 (0.0%) | 448 (0.0%) | 56 | 8 | 32 | — |

## AMD Mobile APUs (Cezanne → Rembrandt-R → Phoenix → Strix Point / Halo) (`amd_mobile_apu`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2021 | **AMD Cezanne (Ryzen 5000 Mobile)** | TSMC N6 / N7 | 179.58 | `amd_zen3` | 4 | 256 | 64 | 4 | 16 | — |
| 2022 | **AMD Rembrandt-R (Ryzen 6000 Mobile)** | TSMC N6 / N7 | 208.65 | `amd_zen3` | 4 (0.0%) | 256 (0.0%) | 64 | 4 | 16 | — |
| 2023 | **AMD Phoenix 1 (Zen4)** | TSMC N4 | 176.76 | `amd_zen4` | 4 (0.0%) | 320 (+25.0%) | 80 | 8 | 16 | — |
| 2023 | **AMD Phoenix 2 (Zen4 + Zen4c)** | TSMC N4 | 135.99 | `amd_zen4` | 4 (0.0%) | 320 (0.0%) | 80 | 6 | 16 | — |
| 2024 | **AMD Strix Point (Ryzen AI 300)** | TSMC N4 | 225.64 | `amd_zen5_mobile` | 8 (+100.0%) | 448 (+40.0%) | 56 | 12 | 24 | — |
| 2025 | **AMD Strix Halo Full Package (Ryzen AI Max+ 395)** | TSMC N4 | — | `amd_zen5` | 8 (0.0%) | 448 (0.0%) | 56 | 16 | 64 | — |
| 2025 | **AMD Strix Halo SoC / iGPU Die (Ryzen AI Max+ 395)** | TSMC N4 | 307.58 | `amd_rdna3_5` | — | — | — | — | — | — |

## AMD Custom Console SoCs (Xbox Series S / X) (`amd_console_soc`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2020 | **AMD-Xbox Series S ** | TSMC N6 / N7 | 196.3 | `amd_zen2` | 4 | 224 | 56 | 4 | 8 | — |
| 2020 | **AMD-Xbox Series X** | TSMC N6 / N7 | 359.36 | `amd_zen2` | 4 (0.0%) | 224 (0.0%) | 56 | 4 | 8 | — |

## AMD Discrete RDNA GPUs (Navi10 → Navi21) (`amd_rdna_gpu`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2019 | **AMD GPU Navi10** | TSMC N6 / N7 | 249.61 | `amd_rdna1` | — | — | — | — | — | — |
| 2020 | **AMD GPU Navi21** | TSMC N6 / N7 | 519.21 | `amd_rdna2` | — | — | — | — | — | — |

## Intel Client Compute Tiles (Meteor Lake → Lunar Lake → Arrow Lake-S) (`intel_client_compute_tile`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2023 | **Intel Meteor Lake Compute Tile (6P+8E)** | TSMC N3 系列 | 68.12 | `intel_redwood_cove` | 6 | 512 | 85.33 | 16 | 24 | — |
| 2023 | **Intel Meteor Lake Full Package** | TSMC N5 | — | `intel_redwood_cove` | 6 (0.0%) | 512 (0.0%) | 85.33 | 18 | 24 | — |
| 2024 | **Intel Arrow Lake-S Compute Tile** | TSMC N3 系列 | 117.38 | `intel_lion_cove` | 8 (+33.3%) | 576 (+12.5%) | 72 | 40 | 36 | — |
| 2024 | **Intel Arrow Lake-S Full Package** | TSMC N3 系列 | — | `intel_lion_cove` | 8 (0.0%) | 576 (0.0%) | 72 | 40 | 36 | — |
| 2024 | **Intel Lunar Lake Compute Tile** | TSMC N3 系列 | 139.6 | `intel_lion_cove` | 8 (0.0%) | 576 (0.0%) | 72 | 14 | 12 | 8 |

## Intel Xe GPUs (Arc DG2-128 → Meteor/Arrow GPU Tile) (`intel_client_gpu_and_discrete`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2022 | **Intel Arc DG2-128 (ACM-G11)** | TSMC N6 / N7 | 155.78 | `intel_xe_hpg` | — | — | — | — | — | — |
| 2023 | **Intel Meteor Lake GPU Tile** | TSMC N5 | 41.87 | `intel_xe_lpg` | — | — | — | — | — | — |
| 2024 | **Intel Arrow Lake-S GPU Tile** | TSMC N5 | 23.14 | `intel_xe_lpg` | — | — | — | — | — | — |

## NVIDIA Gaming / Consumer GPUs (GP102 → TU102 → GA102 → AD10x → GB202) (`nvidia_gaming_gpu`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2017 | **GP102 (GTX 1080 Ti)** | TSMC 16FF | 481.28 | `nvidia_pascal_gp102` | — | — | — | — | — | — |
| 2018 | **TU102 (RTX 2080 Ti)** | TSMC 12FFN | 764.34 | `nvidia_turing_tu102` | — | — | — | — | — | — |
| 2020 | **GA102 (RTX 3090)** | Samsung 8N | 642.27 | `nvidia_ampere_ga102` | — | — | — | — | — | — |
| 2022 | **NVIDIA AD102(4090)** | TSMC N4 | 616.03 | `nvidia_ada_lovelace` | — | — | — | — | — | — |
| 2022 | **NVIDIA AD103 (RTX 4080)** | TSMC N4 | 386.01 | `nvidia_ada_lovelace` | — | — | — | — | — | — |
| 2023 | **NVIDIA AD107 (RTX 4060)** | TSMC N4 | 162.68 | `nvidia_ada_lovelace` | — | — | — | — | — | — |
| 2025 | **NVIDIA GB202(5090)** | TSMC N4 | 761.56 | `nvidia_blackwell_client` | — | — | — | — | — | — |

## NVIDIA Datacenter, AI Workstation & Auto SoCs (GA100 / Orin X / Thor / GB10) (`nvidia_datacenter_ai`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2020 | **NVIDIA GA100 (A100)** | TSMC N6 / N7 | 829.78 | `nvidia_ampere_ga100` | — | — | — | — | — | — |
| 2022 | **NVIDIA Orin X** | Samsung 8N | 447.75 | `arm_cortex_a78` | 4 | 160 | 40 | 3 | 6 | — |
| 2025 | **NVIDIA GB10** | TSMC N3 系列 | — | `arm_cortex_x925` | 10 (+150.0%) | 768 (+380.0%) | 76.8 | 25 | 24 | 16 |
| 2025 | **NVIDIA Thor** | TSMC N4 | 402.18 | `arm_neoverse_v3ae` | 10 (0.0%) | 384 (-50.0%) | 38.4 | 14 | 16 | — |

## NVIDIA NVSwitch Interconnect Fabrics (LR10) (`nvidia_interconnect`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2020 | **NVIDIA NVLink 3.0 LR10 (891-A1)** | TSMC N6 / N7 | 157.33 | `—` | — | — | — | — | — | — |

## Ampere Cloud-Native Arm Server CPUs (Altra 80C) (`ampere_server`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2020 | **Ampere Altra 80C** | TSMC N6 / N7 | 574 | `arm_neoverse_n1` | 4 | 128 | 32 | 80 | — | 32 |

## Custom Automotive AI SoCs (Li Auto M100-Ultra) (`automotive_ai_custom`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2025 | **Li Auto M100-Ultra** | TSMC N5 | 410.97 | `arm_cortex_a78` | 4 | 160 | 40 | 6 | 12 | — |

## Qualcomm Automotive Ride/Cockpit Elite SoCs (QAM8797) (`qualcomm_automotive`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2025 | **Qualcomm QAM8797** | TSMC N3 系列 | 394.36 | `qualcomm_oryon_gen3_prime` | 9 | 650 | 72.22 | — | — | — |

## Qualcomm XR & Wearable SoCs (XR2 Gen 2 / W5+ Gen 1) (`qualcomm_xr_wearable`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2022 | **Qualcomm Snapdragon Wear W5+Gen1( W5100)** | TSMC N4 | — | `arm_cortex_a53` | 2 | — | — | — | — | — |
| 2023 | **Qualcomm Snapdragon XR2 Gen2 （SXR2230P）** | TSMC N4 | — | `arm_cortex_a78` | 4 (+100.0%) | 160 | 40 | — | — | 8 |

## Qualcomm Discrete 5G Baseband Modems (SDX55M → SDX65M → SDX70M) (`qualcomm_5g_modems`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2019 | **Qualcomm modem SDX55M** | TSMC N6 / N7 | — | `—` | — | — | — | — | — | — |
| 2020 | **Qualcomm modem SDX65M** | TSMC N4 | — | `—` | — | — | — | — | — | — |
| 2022 | **Qualcomm modem SDX70M** | TSMC N4 | — | `—` | — | — | — | — | — | — |

## Apple Custom Modem, RF & Wireless Connectivity Dies (C1 / C1 RF / N1 / PMIC) (`apple_connectivity`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2025 | **Apple C1 Modem (APL1114)** | TSMC N5 Family | 39.8 | `—` | — | — | — | — | — | — |
| 2025 | **Apple C1 RF (APL1088)** | TSMC N7 Family | 40.74 | `—` | — | — | — | — | — | — |
| 2025 | **Apple N1 (338S01212)** | TSMC N7 HP | 27.8 | `—` | — | — | — | — | — | — |
| 2025 | **Apple N1 PMIC (Renesas D3217B)** | Renesas | 6.73 | `—` | — | — | — | — | — | — |

## HiSilicon Kirin Midrange Series (810 / 815 ES / 820 / 985) (`hisilicon_kirin_midrange`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2019 | **<ES>Hisilicon Hi6285(Kirin 815 ES)** | TSMC N6 / N7 | 52.7 | `—` | — | — | — | — | — | — |
| 2019 | **Hisilicon Hi6280(Kirin 810)** | TSMC N6 / N7 | 46.25 | `arm_cortex_a76` | 4 | 128 | 32 | 1.75 | — | — |
| 2020 | **Hisilicon Hi6290(Kirin 985&Kirin 820)** | TSMC N6 / N7 | 75.3 | `arm_cortex_a76` | 4 (0.0%) | 128 (0.0%) | 32 | 2.5 | 2 | — |

## MediaTek Dimensity Midrange Series (8200) (`mediatek_dimensity_midrange`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2022 | **MediaTek Dimensity 8200 (MT6896)** | TSMC N4 | 84.93 | `arm_cortex_a78` | 4 | 160 | 40 | 2.5 | 4 | — |

## MediaTek B2B Smart TV & Display Scaler SoCs (MT9802) (`mediatek_smart_tv`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2022 | **MediaTek MT9802** | TSMC N6 / N7 | 93.96 | `—` | — | — | — | — | — | — |

## Intel Client Foveros Support Tiles (SoC / IO / Platform / Base Tiles) (`intel_client_support_tiles`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2023 | **Intel Meteor Lake IO Tile** | TSMC N6 / N7 | 24.68 | `—` | — | — | — | — | — | — |
| 2023 | **Intel Meteor Lake SoC Tile** | TSMC N6 / N7 | 96.78 | `intel_crestmont` | 6 | 256 | 42.67 | 2 | — | — |
| 2024 | **Intel Arrow Lake-S IO Tile** | TSMC N6 / N7 | 24.68 | `—` | — | — | — | — | — | — |
| 2024 | **Intel Arrow Lake-S SoC Tile** | TSMC N6 / N7 | 86.58 | `—` | — | — | — | — | — | — |
| 2024 | **Intel Lunar Lake Base Tile** | TSMC N6 / N7 | 219.69 | `—` | — | — | — | — | — | — |
| 2024 | **Intel Lunar Lake Platform Controller Tile** | TSMC N6 / N7 | 45.69 | `—` | — | — | — | — | — | — |

## AMD/Xilinx Versal Adaptive SoC / AI Engine FPGA (VC1902) (`xilinx_versal_fpga`)

| Year | Chip | Node | Die (mm²) | Primary Core / GPU | Decode (Δ%) | ROB (Δ%) | ROB/Decode | L2 Total (MB) | L3 (MB) | SLC (MB) |
|-----:|------|------|----------:|--------------------|------------:|---------:|-----------:|--------------:|--------:|---------:|
| 2020 | **Xilinx Versal AI Core** | TSMC N6 / N7 | 450.44 | `arm_cortex_a72` | 3 | 128 | 42.67 | 1 | — | — |

