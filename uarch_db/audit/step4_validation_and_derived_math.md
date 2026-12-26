# Step 4 Audit: Derived Metrics Formulas & Numerical Validation

- **Generated at (UTC)**: `2026-12-26T14:49:19.262061+00:00`
- **Total Chips Analyzed**: `106` (`98` TSMC dieshots + `8` report-only)
- **CPU Chips with Decode Width**: `75` / `77`
- **CPU Chips with ROB Entries**: `71` / `77`
- **Chips with Physical Core Area Efficiency (`ROB/mm²`)**: `10`
- **Mean Applicable Completeness Score**: `95.8%`
- **Numerical Sanity Failures**: `0`

## Auditable Derived Formulas

1. `rob_to_decode_ratio = primary_rob_entries / primary_decode_width` (OoO window depth in peak decode cycles)
2. `total_l1_kb = sum(cluster.core_count * (uarch.l1i_cache_kb + uarch.l1d_cache_kb))`
3. `total_l2_mb = sum(cluster.core_count * cluster.l2_cache_kb_per_core + cluster.l2_cache_kb_shared_cluster) / 1024`
4. `total_on_die_cpu_cache_mb = total_l1_kb/1024 + total_l2_mb + l3_cache_mb + slc_cache_mb`
5. `rob_per_mm2_core = primary_rob_entries / measured_primary_core_area_mm2` (joined directly from Kurnal die_analysis / free PDF reports)
6. `cache_density_mb_per_100mm2 = (total_on_die_cpu_cache_mb / die_area_mm2) * 100`

## Physical Core Efficiency Join Audit

| Chip | Primary Core | ROB | Decode | Core Area (mm²) | ROB / mm² | Area Source |
|------|--------------|----:|-------:|----------------:|----------:|-------------|
| `xiaomi-xring-o1` | `arm_cortex_x925` | 768 | 10 | 2.762 | 278.06 | Kurnal die_analysis (Cortex-X925, incl. L2) |
| `mediatek-dimensity-9400-mt6991` | `arm_cortex_x925` | 768 | 10 | 3.335 | 230.28 | Kurnal D9500 PDF report p.25 (D9400 X925 incl. 2MiB L2) |
| `apple-a18-proapl1v07` | `apple_m4_a18_p` | 700 | 10 | 3.335 | 209.9 | Kurnal A19 Pro PDF report p.33 (A18 Pro P-core excl. L2) |
| `mediatek-dimensity-9500-mt6993` | `arm_c1_ultra` | 608 | 10 | 3.225 | 188.53 | Kurnal die_analysis (C1 Ultra, incl. L2) |
| `liauto-m100-ultra` | `arm_cortex_a78` | 160 | 4 | 0.9 | 177.78 | Kurnal Li Auto M100-Ultra PDF report p.16 (Cortex-A78AE) |
| `qualcomm-8elite-extreme-gen6sm8975` | `qualcomm_oryon_gen4` | — | 9 | 2.052 | — | Kurnal die_analysis (Oryon L-Core (5.01GHz), excl. L2) |
| `apple-a20-pro` | `apple_a20_p` | — | — | 2.497 | — | Kurnal die_analysis (P-Core, excl. L2) |
| `mediatek-dimensity-9600-pro-mt6995` | `arm_c2_ultra` | — | 10 | 3.02 | — | Kurnal die_analysis (C2 Ultra, incl. L2) |
| `xiaomi-xring-o3` | `arm_c1_ultra` | — | 10 | 3.054 | — | Kurnal die_analysis (C1 Ultra, incl. L2) |
| `apple-a19-proapl1v12` | `apple_a19_p` | — | — | 3.259 | — | Kurnal A19 Pro PDF report p.33 (P-core excl. L2) |

## Sanity Check Result

All automated range, topology-sum, and provenance checks **PASSED (0 issues)**.
