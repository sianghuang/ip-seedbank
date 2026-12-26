# CPU 欄位與證據

[逐晶片索引](09_cpu_clusters.md) · [全部主張與異議](csv/claims_ledger.csv) · [欄位定義](../schemas/metric_dictionary.json)

先看晶片特例，再查通用值。每列連到原始紀錄，完整口徑與衝突保留於 JSON。 estimated 為推估，含借用同系列樣本、模型及次級報導。舊版轉址尚未逐一重驗。

## apple-a14-apl1w01-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l1d_tlb_entries | 256 | entries | estimated | [jia_apple_m2_guide#090](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | A14 P only |

## apple-a16-apl1w10-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#123](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#124](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-a16-apl1w10-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#125](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#126](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-a17pro-apl1v02-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#127](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#128](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-a17pro-apl1v02-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#129](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#130](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-a18-apl1v08-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#131](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#132](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-a18-apl1v08-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#133](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#134](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-a18-proapl1v07-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#135](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#136](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-a18-proapl1v07-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#137](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#138](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-m1-apl1102-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l1d_read_peak | 48 | B/cycle | measured | [jia_m1_sweeps#004](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1d_tlb_entries | 160 | entries | measured | [jia_m1_sweeps#014](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l1d_tlb_ways | 5 | ways | measured | [jia_m1_sweeps#015](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l1d_write_peak | 32 | B/cycle | measured | [jia_m1_sweeps#005](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1i_tlb_entries | 192 | entries | measured | [jia_m1_sweeps#013](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_line_bytes | 128 | bytes | estimated | [jia_m1_sweeps#019](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Family guide via secondary source, per cluster |
| l2_tlb_entries | 3072 | entries | measured | [jia_m1_sweeps#016](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_tlb_hit_penalty | 6 | cycles | measured | [jia_m1_sweeps#018](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_tlb_ways | 12 | ways | measured | [jia_m1_sweeps#017](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_ways | 12 | ways | estimated | [jia_m1_sweeps#020](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Family guide via secondary source, per cluster |
| rob_ls_knee | 325 | instructions | measured | [jia_m1_sweeps#000](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_flags | 123 | registers | measured | [jia_m1_sweeps#003](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_fp32 | 382 | registers | measured | [jia_m1_sweeps#002](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_gpr64 | 362 | registers | measured | [jia_m1_sweeps#001](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |

## apple-m1-apl1102-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l1d_read_peak | 32 | B/cycle | measured | [jia_m1_sweeps#011](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1d_tlb_entries | 128 | entries | measured | [jia_m1_sweeps#024](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l1d_tlb_ways | 4 | ways | measured | [jia_m1_sweeps#025](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l1d_write_peak | 16 | B/cycle | measured | [jia_m1_sweeps#012](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1i_tlb_entries | 128 | entries | measured | [jia_m1_sweeps#023](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_line_bytes | 128 | bytes | estimated | [jia_m1_sweeps#028](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Family guide via secondary source, per cluster |
| l2_tlb_entries | 1024 | entries | measured | [jia_m1_sweeps#026](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_tlb_hit_penalty | 7 | cycles | measured | [jia_m1_sweeps#027](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_ways | 16 | ways | estimated | [jia_m1_sweeps#029](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Family guide via secondary source, per cluster |
| rob_ls_knee | 57 | instructions | measured | [jia_m1_sweeps#006](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| rob_nop_knee | 413 | instructions | measured | [jia_m1_sweeps#007](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_flags | 38 | registers | measured | [jia_m1_sweeps#010](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_fp32 | 74 | registers | measured | [jia_m1_sweeps#009](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_gpr64 | 77 | registers | measured | [jia_m1_sweeps#008](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |

## apple-m1proapl1103-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_m1_sweeps#021](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Family guide via secondary source, per cluster |
| l2_ways | 12 | ways | estimated | [jia_m1_sweeps#022](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Family guide via secondary source, per cluster |

## apple-m1proapl1103-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_m1_sweeps#030](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_m1_sweeps#031](../../uarch_db/sources/microbenchmark_re/jia_m1_sweeps.json) · [原文](https://jia.je/hardware/2024/12/26/apple-m1/) | Family guide via secondary source, per cluster |

## apple-m2-apl1109-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| fetch_width | 16 inst/cycle | bytes/cycle or inst/cycle | measured | [jia_apple_m2_guide#100](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| fp_vec_pipes | 4 | pipes | measured | [jia_apple_m2_guide#099](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| int_alu_ports | 6 | ports | measured | [jia_apple_m2_guide#098](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1d_read_peak | 48 | B/cycle | measured | [jia_apple_m2_guide#096](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1d_tlb_entries | 256 | entries | measured | [jia_apple_m2_guide#112](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l1d_write_peak | 32 | B/cycle | measured | [jia_apple_m2_guide#097](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1i_tlb_entries | 192 | entries | measured | [jia_apple_m2_guide#111](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#113](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#114](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| rob_ls_knee | 292 | instructions | measured | [jia_apple_m2_guide#091](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| rob_nop_knee | 2022 | instructions | measured | [jia_apple_m2_guide#092](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_flags | 123 | registers | measured | [jia_apple_m2_guide#095](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_fp32 | 356 | registers | measured | [jia_apple_m2_guide#094](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_gpr64 | 362 | registers | measured | [jia_apple_m2_guide#093](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |

## apple-m2-apl1109-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| fetch_width | 8 inst/cycle | bytes/cycle or inst/cycle | measured | [jia_apple_m2_guide#110](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| fp_vec_pipes | 2 | pipes | measured | [jia_apple_m2_guide#109](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| int_alu_ports | 4 | ports | measured | [jia_apple_m2_guide#108](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1d_read_peak | 32 | B/cycle | measured | [jia_apple_m2_guide#106](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1d_tlb_entries | 192 | entries | measured | [jia_apple_m2_guide#118](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l1d_write_peak | 16 | B/cycle | measured | [jia_apple_m2_guide#107](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| l1i_tlb_entries | 192 | entries | measured | [jia_apple_m2_guide#117](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#119](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#120](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| rob_ls_knee | 74 | instructions | measured | [jia_apple_m2_guide#101](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| rob_nop_knee | 486 | instructions | measured | [jia_apple_m2_guide#102](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_flags | 46 | registers | measured | [jia_apple_m2_guide#105](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_fp32 | 80 | registers | measured | [jia_apple_m2_guide#104](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |
| spec_gpr64 | 86 | registers | measured | [jia_apple_m2_guide#103](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. |

## apple-m2pro-apl1113-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#115](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#116](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-m2pro-apl1113-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_line_bytes | 128 | bytes | estimated | [jia_apple_m2_guide#121](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |
| l2_ways | 16 | ways | estimated | [jia_apple_m2_guide#122](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | Family guide via secondary source, per cluster |

## apple-m3-apl1201-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| fp_vec_pipes | 4 | pipes | estimated | [jia_m4_sweeps#017](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | M3 Max E differs. Do not transfer to A17. |
| int_alu_ports | 8 | ports | estimated | [jia_m4_sweeps#016](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | M3 Max E differs. Do not transfer to A17. |

## apple-m3-apl1201-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| fp_vec_pipes | 2 | pipes | estimated | [jia_m4_sweeps#019](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | M3 Max E differs. Do not transfer to A17. |
| int_alu_ports | 4 | ports | estimated | [jia_m4_sweeps#018](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | M3 Max E differs. Do not transfer to A17. |

## apple-m3pro-apl1203-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| fp_vec_pipes | 4 | pipes | estimated | [jia_m4_sweeps#021](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | M3 Max E differs. Do not transfer to A17. |
| int_alu_ports | 8 | ports | estimated | [jia_m4_sweeps#020](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | M3 Max E differs. Do not transfer to A17. |

## apple-m3pro-apl1203-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| fp_vec_pipes | 2 | pipes | estimated | [jia_m4_sweeps#023](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | M3 Max E differs. Do not transfer to A17. |
| int_alu_ports | 4 | ports | estimated | [jia_m4_sweeps#022](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | M3 Max E differs. Do not transfer to A17. |

## apple-m4-apl1206-p_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| fp_vec_pipes | 4 | pipes | measured | [jia_m4_sweeps#008](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| int_alu_ports | 8 | ports | measured | [jia_m4_sweeps#007](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| l1d_read_peak | 48 | B/cycle | measured | [jia_m4_sweeps#004](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| l1d_tlb_entries | 160 | entries | measured | [jia_m4_sweeps#025](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l1d_write_peak | 32 | B/cycle | measured | [jia_m4_sweeps#005](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| l1i_tlb_entries | 192 | entries | measured | [jia_m4_sweeps#024](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_line_bytes | 128 | bytes | estimated | [jia_m4_sweeps#026](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Family guide via secondary source, per cluster |
| l2_tlb_measured_pages | 3072 | pages | measured | [jia_m4_sweeps#006](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| l2_ways | 16 | ways | estimated | [jia_m4_sweeps#027](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Family guide via secondary source, per cluster |
| rob_ls_knee | 313 | instructions | measured | [jia_m4_sweeps#000](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| rob_nop_knee | 3184 | instructions | measured | [jia_m4_sweeps#001](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| spec_flags | 175 | registers | measured | [jia_m4_sweeps#003](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| spec_gpr64 | 360 | registers | measured | [jia_m4_sweeps#002](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |

## apple-m4-apl1206-e_core

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| fp_vec_pipes | 3 | pipes | measured | [jia_m4_sweeps#015](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| int_alu_ports | 4 | ports | measured | [jia_m4_sweeps#014](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| l1d_read_peak | 32 | B/cycle | measured | [jia_m4_sweeps#011](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| l1d_tlb_entries | 192 | entries | measured | [jia_m4_sweeps#029](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l1d_write_peak | 16 | B/cycle | measured | [jia_m4_sweeps#012](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| l1i_tlb_entries | 192 | entries | measured | [jia_m4_sweeps#028](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | 16 KiB pages. Capacity by observed knee. Associativity inferred by stride where supplied. |
| l2_line_bytes | 128 | bytes | estimated | [jia_m4_sweeps#030](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Family guide via secondary source, per cluster |
| l2_tlb_measured_pages | 1024 | pages | measured | [jia_m4_sweeps#013](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| l2_ways | 16 | ways | estimated | [jia_m4_sweeps#031](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Family guide via secondary source, per cluster |
| rob_ls_knee | 121 | instructions | measured | [jia_m4_sweeps#009](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |
| rob_nop_knee | 513 | instructions | measured | [jia_m4_sweeps#010](../../uarch_db/sources/microbenchmark_re/jia_m4_sweeps.json) · [原文](https://jia.je/hardware/2025/05/21/apple-m4/) | Chip-specific. Filler thresholds approximate, not physical entries. Isolated R/W peaks. 16 KiB pages. E knee 1024 vs nominal 2048. |

## mediatek-dimensity-9500-mt6993-prime

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| icache_stream_ipc | 8 | inst/cycle | estimated | [d9500_c1_experiments#003](../../uarch_db/sources/microbenchmark_re/d9500_c1_experiments.json) · [原文](https://www.zhihu.com/question/1961028837484769453/answer/1961151535380690303) | D9500 pressure-test estimate. Allocation granularity uncertain. Premium FP result inconclusive. |
| prf_fp_vec_entries | 568 | entries | estimated | [d9500_c1_experiments#002](../../uarch_db/sources/microbenchmark_re/d9500_c1_experiments.json) · [原文](https://www.zhihu.com/question/1961028837484769453/answer/1961151535380690303) | D9500 pressure-test estimate. Allocation granularity uncertain. Premium FP result inconclusive. |
| prf_int_entries | 248 | entries | estimated | [d9500_c1_experiments#001](../../uarch_db/sources/microbenchmark_re/d9500_c1_experiments.json) · [原文](https://www.zhihu.com/question/1961028837484769453/answer/1961151535380690303) | D9500 pressure-test estimate. Allocation granularity uncertain. Premium FP result inconclusive. |
| rob_entries | 608 | entries | estimated | [d9500_c1_experiments#000](../../uarch_db/sources/microbenchmark_re/d9500_c1_experiments.json) · [原文](https://www.zhihu.com/question/1961028837484769453/answer/1961151535380690303) | D9500 pressure-test estimate. Allocation granularity uncertain. Premium FP result inconclusive. |

## mediatek-dimensity-9500-mt6993-big

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| icache_stream_ipc | 8 | inst/cycle | estimated | [d9500_c1_experiments#006](../../uarch_db/sources/microbenchmark_re/d9500_c1_experiments.json) · [原文](https://www.zhihu.com/question/1961028837484769453/answer/1961151535380690303) | D9500 pressure-test estimate. Allocation granularity uncertain. Premium FP result inconclusive. |
| prf_int_entries | 248 | entries | estimated | [d9500_c1_experiments#005](../../uarch_db/sources/microbenchmark_re/d9500_c1_experiments.json) · [原文](https://www.zhihu.com/question/1961028837484769453/answer/1961151535380690303) | D9500 pressure-test estimate. Allocation granularity uncertain. Premium FP result inconclusive. |
| rob_entries | 608 | entries | estimated | [d9500_c1_experiments#004](../../uarch_db/sources/microbenchmark_re/d9500_c1_experiments.json) · [原文](https://www.zhihu.com/question/1961028837484769453/answer/1961151535380690303) | D9500 pressure-test estimate. Allocation granularity uncertain. Premium FP result inconclusive. |

## mediatek-dimensity-9500-mt6993-mid

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| icache_stream_ipc | 4 | inst/cycle | estimated | [d9500_c1_experiments#008](../../uarch_db/sources/microbenchmark_re/d9500_c1_experiments.json) · [原文](https://www.zhihu.com/question/1961028837484769453/answer/1961151535380690303) | D9500 pressure-test estimate. Allocation granularity uncertain. Premium FP result inconclusive. |
| rob_entries | 216 | entries | estimated | [d9500_c1_experiments#007](../../uarch_db/sources/microbenchmark_re/d9500_c1_experiments.json) · [原文](https://www.zhihu.com/question/1961028837484769453/answer/1961151535380690303) | D9500 pressure-test estimate. Allocation granularity uncertain. Premium FP result inconclusive. |

## mediatek-dimensity-9600-pro-mt6995-prime

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| core_class | 2 × C2-Ultra |  | confirmed | [mediatek_d9600_cpu#000](../../uarch_db/sources/vendor_official/mediatek_d9600_cpu.json) · [原文](https://www.mediatek.com/products/smartphones/mediatek-dimensity-9600-pro) |  |

## mediatek-dimensity-9600-pro-mt6995-big

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| core_class | 3 × C2-Pro (1 MiB L2) |  | confirmed | [mediatek_d9600_cpu#001](../../uarch_db/sources/vendor_official/mediatek_d9600_cpu.json) · [原文](https://www.mediatek.com/products/smartphones/mediatek-dimensity-9600-pro) |  |

## mediatek-dimensity-9600-pro-mt6995-mid

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| core_class | 3 × C2-Pro (512 KiB L2) |  | confirmed | [mediatek_d9600_cpu#002](../../uarch_db/sources/vendor_official/mediatek_d9600_cpu.json) · [原文](https://www.mediatek.com/products/smartphones/mediatek-dimensity-9600-pro) |  |

## nvidia-gb10-big

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| l2_latency_cycles | 9 | cycles | measured | [cc_gb10_a725#011](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10, 512 KiB only |

## qualcomm-8elite-extreme-gen6sm8975-prime

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 9 | inst/cycle | estimated | [kocpc_8elite_extreme#000](../../uarch_db/sources/tech_reference/kocpc_8elite_extreme.json) · [原文](https://en.kocpc.com.tw/archives/25697) | SM8975 only, secondary report. One L2 pool, do not multiply by cluster count. |
| l2_sharing | shared across all 8 cores (16 MiB FlexCache) |  | estimated | [kocpc_8elite_extreme#001](../../uarch_db/sources/tech_reference/kocpc_8elite_extreme.json) · [原文](https://en.kocpc.com.tw/archives/25697) | SM8975 only, secondary report. One L2 pool, do not multiply by cluster count. |

## qualcomm-8elite-extreme-gen6sm8975-big

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 5 | inst/cycle | estimated | [kocpc_8elite_extreme#002](../../uarch_db/sources/tech_reference/kocpc_8elite_extreme.json) · [原文](https://en.kocpc.com.tw/archives/25697) | SM8975 only, secondary report. One L2 pool, do not multiply by cluster count. |
| l2_sharing | shared across all 8 cores (16 MiB FlexCache) |  | estimated | [kocpc_8elite_extreme#003](../../uarch_db/sources/tech_reference/kocpc_8elite_extreme.json) · [原文](https://en.kocpc.com.tw/archives/25697) | SM8975 only, secondary report. One L2 pool, do not multiply by cluster count. |

## qualcomm-8elite-extreme-gen6sm8975-mid

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 5 | inst/cycle | estimated | [kocpc_8elite_extreme#004](../../uarch_db/sources/tech_reference/kocpc_8elite_extreme.json) · [原文](https://en.kocpc.com.tw/archives/25697) | SM8975 only, secondary report. One L2 pool, do not multiply by cluster count. |
| l2_sharing | shared across all 8 cores (16 MiB FlexCache) |  | estimated | [kocpc_8elite_extreme#005](../../uarch_db/sources/tech_reference/kocpc_8elite_extreme.json) · [原文](https://en.kocpc.com.tw/archives/25697) | SM8975 only, secondary report. One L2 pool, do not multiply by cluster count. |

## qualcomm-8elite-gen5sm8850-big

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 4 | inst/cycle | estimated | [kocpc_8elite_extreme#006](../../uarch_db/sources/tech_reference/kocpc_8elite_extreme.json) · [原文](https://en.kocpc.com.tw/archives/25697) | SM8850 Performance, inferred from predecessor comparison |

## amd_zen2

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#018](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| btb_l1_entries | 16 | entries | estimated | [jia_cpu_comparison#016](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| btb_last_entries | 7168 | entries | estimated | [jia_cpu_comparison#017](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| decode_width | 4 | inst/cycle | confirmed | [seven_cpu_amd_zen2#003](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (2-way SMT) |  | confirmed | [seven_cpu_amd_zen2#001](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| fetch_width | 32 B/cycle | bytes/cycle or inst/cycle | confirmed | [amd_sog_zen2#017](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) |  |
| fp_vec_pipes | 4 | pipes | confirmed | [seven_cpu_amd_zen2#015](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [seven_cpu_amd_zen2#014](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| isa | x86-64 AVX2, FMA3 |  | confirmed | [seven_cpu_amd_zen2#000](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [amd_sog_zen2#016](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) |  |
| l1d_latency_cycles | 4 | cycles | measured | [seven_cpu_amd_zen2#020](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | confirmed | [amd_sog_zen2#014](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) |  |
| l1d_tlb_entries | 64 | entries | confirmed | [amd_sog_zen2#002](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1d_tlb_ways | FA | ways | confirmed | [amd_sog_zen2#003](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1d_ways | 8 | ways | confirmed | [amd_sog_zen2#012](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) |  |
| l1i_cache_kb | 32 | KB | confirmed | [amd_sog_zen2#015](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) |  |
| l1i_line_bytes | 64 | bytes | confirmed | [amd_sog_zen2#013](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) |  |
| l1i_tlb_entries | 64 | entries | confirmed | [amd_sog_zen2#000](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_tlb_ways | FA | ways | confirmed | [amd_sog_zen2#001](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_ways | 8 | ways | confirmed | [amd_sog_zen2#011](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) |  |
| l2_cache_typical_kb | 512 | KB | confirmed | [seven_cpu_amd_zen2#021](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| l2_sharing | private |  | confirmed | [seven_cpu_amd_zen2#022](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| l2d_tlb_entries | 2048 | entries | confirmed | [amd_sog_zen2#006](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2d_tlb_ways | 16 | ways | confirmed | [amd_sog_zen2#007](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_entries | 512 | entries | confirmed | [amd_sog_zen2#004](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_ways | 8 | ways | confirmed | [amd_sog_zen2#005](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| ldq_entries | 44 | entries | confirmed | [seven_cpu_amd_zen2#012](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| load_store_ports | 3 AGU (2x256b Ld + 1x256b St) | ports | confirmed | [seven_cpu_amd_zen2#017](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| page_table_walkers | 2 | walkers | confirmed | [amd_sog_zen2#008](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| pdc_entries | 64 | entries | confirmed | [amd_sog_zen2#009](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| prf_fp_vec_entries | 160 | entries | confirmed | [seven_cpu_amd_zen2#011](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 180 | entries | confirmed | [seven_cpu_amd_zen2#010](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| ras_entries | 32 | entries | estimated | [jia_cpu_comparison#015](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| rename_dispatch_width | 6 | uops/cycle | confirmed | [seven_cpu_amd_zen2#005](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| retire_width | 8 | uops/cycle | confirmed | [seven_cpu_amd_zen2#007](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| rob_entries | 224 | entries | confirmed | [seven_cpu_amd_zen2#006](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| scheduler_fp_entries | 36 | entries | confirmed | [seven_cpu_amd_zen2#009](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| scheduler_int_entries | 92 | entries | confirmed | [seven_cpu_amd_zen2#008](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 | 4x16 ALU + 28 AGU |
| simd_width_bits | 256 | bits | confirmed | [seven_cpu_amd_zen2#016](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| stq_entries | 48 | entries | measured | [seven_cpu_amd_zen2#013](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |
| tlb_layout | Split I/D. L1 I+D: 4 KiB, 2 MiB, 1 GiB. L2 I: 4 KiB, 2 MiB. |  | confirmed | [amd_sog_zen2#010](../../uarch_db/sources/vendor_official/amd_sog_zen2.json) · [原文](https://lsferreira.net/public/knowledge-base/x86/upos/amd_zen2.pdf#page=19) | Core family reference. Capacity is not per thread. L2D is the main array. |
| uop_cache_entries | 4096 | entries | confirmed | [seven_cpu_amd_zen2#004](../../uarch_db/sources/microbenchmark_re/seven_cpu_amd_zen2.json) · 舊轉址或本機檔 |  |

## amd_zen3

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#022](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| btb_l1_entries | 1024 | entries | estimated | [jia_cpu_comparison#020](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| btb_last_entries | 6656 | entries | estimated | [jia_cpu_comparison#021](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| decode_width | 4 | inst/cycle | confirmed | [chips_and_cheese_amd_zen3#003](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (2-way SMT) |  | confirmed | [chips_and_cheese_amd_zen3#001](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| fetch_width | 32 B/cycle | bytes/cycle or inst/cycle | confirmed | [amd_sog_zen3#017](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) |  |
| fp_vec_pipes | 4 | pipes | confirmed | [chips_and_cheese_amd_zen3#015](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [chips_and_cheese_amd_zen3#014](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| isa | x86-64 AVX2, FMA3 |  | confirmed | [chips_and_cheese_amd_zen3#000](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [amd_sog_zen3#016](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) |  |
| l1d_latency_cycles | 4 | cycles | measured | [chips_and_cheese_amd_zen3#020](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | confirmed | [amd_sog_zen3#014](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) |  |
| l1d_tlb_entries | 64 | entries | confirmed | [amd_sog_zen3#002](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1d_tlb_ways | FA | ways | confirmed | [amd_sog_zen3#003](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1d_ways | 8 | ways | confirmed | [amd_sog_zen3#012](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) |  |
| l1i_cache_kb | 32 | KB | confirmed | [amd_sog_zen3#015](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) |  |
| l1i_line_bytes | 64 | bytes | confirmed | [amd_sog_zen3#013](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) |  |
| l1i_tlb_entries | 64 | entries | confirmed | [amd_sog_zen3#000](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_tlb_ways | FA | ways | confirmed | [amd_sog_zen3#001](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_ways | 8 | ways | confirmed | [amd_sog_zen3#011](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) |  |
| l2_cache_typical_kb | 512 | KB | confirmed | [chips_and_cheese_amd_zen3#021](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| l2_sharing | private |  | confirmed | [chips_and_cheese_amd_zen3#022](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| l2d_tlb_entries | 2048 | entries | confirmed | [amd_sog_zen3#006](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2d_tlb_ways | 16 | ways | confirmed | [amd_sog_zen3#007](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_entries | 512 | entries | confirmed | [amd_sog_zen3#004](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_ways | 8 | ways | confirmed | [amd_sog_zen3#005](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| ldq_entries | 72 | entries | confirmed | [chips_and_cheese_amd_zen3#012](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| load_store_ports | 3 AGU (up to 3 mem ops/cy) | ports | confirmed | [chips_and_cheese_amd_zen3#017](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| page_table_walkers | 6 | walkers | confirmed | [amd_sog_zen3#008](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| pdc_entries | 64 | entries | confirmed | [amd_sog_zen3#009](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| prf_fp_vec_entries | 160 | entries | confirmed | [chips_and_cheese_amd_zen3#011](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 192 | entries | confirmed | [chips_and_cheese_amd_zen3#010](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| ras_entries | 32 | entries | estimated | [jia_cpu_comparison#019](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| rename_dispatch_width | 6 | uops/cycle | confirmed | [chips_and_cheese_amd_zen3#005](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| retire_width | 8 | uops/cycle | confirmed | [chips_and_cheese_amd_zen3#007](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| rob_entries | 256 | entries | confirmed | [chips_and_cheese_amd_zen3#006](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 | 256 (128/thread SMT) |
| scheduler_fp_entries | 64 | entries | confirmed | [chips_and_cheese_amd_zen3#009](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| scheduler_int_entries | 96 | entries | confirmed | [chips_and_cheese_amd_zen3#008](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 256 | bits | confirmed | [chips_and_cheese_amd_zen3#016](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| stq_entries | 64 | entries | confirmed | [chips_and_cheese_amd_zen3#013](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |
| tlb_layout | Split I/D. L1 I+D: 4 KiB, 2 MiB, 1 GiB. L2 I: 4 KiB, 2 MiB. |  | confirmed | [amd_sog_zen3#010](../../uarch_db/sources/vendor_official/amd_sog_zen3.json) · [原文](https://www.lsferreira.net/public/knowledge-base/x86/upos/amd_zen3.pdf#page=23) | Core family reference. Capacity is not per thread. L2D is the main array. |
| uop_cache_entries | 4096 | entries | confirmed | [chips_and_cheese_amd_zen3#004](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen3.json) · 舊轉址或本機檔 |  |

## amd_zen4

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#025](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| btb_l1_entries | 1536 | entries | estimated | [jia_cpu_comparison#024](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| decode_width | 4 | inst/cycle | confirmed | [chips_and_cheese_amd_zen4#003](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (2-way SMT) |  | confirmed | [chips_and_cheese_amd_zen4#001](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| fetch_width | 32 B/cycle | bytes/cycle or inst/cycle | confirmed | [amd_sog_zen4#017](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) |  |
| fp_vec_pipes | 4 | pipes | confirmed | [chips_and_cheese_amd_zen4#015](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [chips_and_cheese_amd_zen4#014](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| isa | x86-64 AVX-512 (256-bit double-pumped), BF16, VNNI, GFNI |  | confirmed | [chips_and_cheese_amd_zen4#000](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [amd_sog_zen4#016](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) |  |
| l1d_latency_cycles | 4 | cycles | measured | [chips_and_cheese_amd_zen4#020](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | confirmed | [amd_sog_zen4#014](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) |  |
| l1d_tlb_entries | 72 | entries | confirmed | [amd_sog_zen4#002](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1d_tlb_ways | FA | ways | confirmed | [amd_sog_zen4#003](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1d_ways | 8 | ways | confirmed | [amd_sog_zen4#012](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) |  |
| l1i_cache_kb | 32 | KB | confirmed | [amd_sog_zen4#015](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) |  |
| l1i_line_bytes | 64 | bytes | confirmed | [amd_sog_zen4#013](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) |  |
| l1i_tlb_entries | 64 | entries | confirmed | [amd_sog_zen4#000](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_tlb_ways | FA | ways | confirmed | [amd_sog_zen4#001](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_ways | 8 | ways | confirmed | [amd_sog_zen4#011](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) |  |
| l2_cache_typical_kb | 1024 | KB | confirmed | [chips_and_cheese_amd_zen4#021](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| l2_sharing | private |  | confirmed | [chips_and_cheese_amd_zen4#022](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| l2d_tlb_entries | 3072 | entries | confirmed | [amd_sog_zen4#006](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2d_tlb_ways | 24 | ways | confirmed | [amd_sog_zen4#007](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_entries | 512 | entries | confirmed | [amd_sog_zen4#004](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_ways | 8 | ways | confirmed | [amd_sog_zen4#005](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| ldq_entries | 88 | entries | measured | [chips_and_cheese_amd_zen4#012](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 | 88 documented (~136 measured in-flight loads) |
| load_store_ports | 3 AGU (up to 3 mem ops/cy) | ports | confirmed | [chips_and_cheese_amd_zen4#017](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| page_table_walkers | 6 | walkers | confirmed | [amd_sog_zen4#008](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| pdc_entries | 64 | entries | confirmed | [amd_sog_zen4#009](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| prf_fp_vec_entries | 192 | entries | measured | [chips_and_cheese_amd_zen4#011](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 224 | entries | measured | [chips_and_cheese_amd_zen4#010](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| ras_entries | 32 | entries | estimated | [jia_cpu_comparison#023](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| rename_dispatch_width | 6 | uops/cycle | confirmed | [chips_and_cheese_amd_zen4#005](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 | 6-wide Int / 4-wide FP |
| retire_width | 8 | uops/cycle | confirmed | [chips_and_cheese_amd_zen4#007](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| rob_entries | 320 | entries | measured | [chips_and_cheese_amd_zen4#006](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| scheduler_fp_entries | 64 | entries | measured | [chips_and_cheese_amd_zen4#009](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 | 64 (+ NSQ) |
| scheduler_int_entries | 96 | entries | measured | [chips_and_cheese_amd_zen4#008](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 | Shared ALU+AGU scheduler |
| simd_width_bits | 256 | bits | confirmed | [amd_hotchips_zen4_avx512#000](../../uarch_db/sources/vendor_official/amd_hotchips_zen4_avx512.json) · 舊轉址或本機檔 | 256-bit wide datapath double-pumping 512-bit AVX-512 over 2 cycles |
| stq_entries | 64 | entries | measured | [chips_and_cheese_amd_zen4#013](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 |  |
| tlb_layout | Split I/D. L1 I+D: 4 KiB, 2 MiB, 1 GiB. L2 I: 4 KiB, 2 MiB. D also coalesces 4 × 4 KiB. |  | confirmed | [amd_sog_zen4#010](../../uarch_db/sources/vendor_official/amd_sog_zen4.json) · [原文](https://www.numberworld.org/blogs/2024_8_7_zen5_avx512_teardown/57647_zen4_sog.pdf#page=20) | Core family reference. Capacity is not per thread. L2D is the main array. |
| uop_cache_entries | 6912 | entries | measured | [chips_and_cheese_amd_zen4#004](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen4.json) · 舊轉址或本機檔 | 6.75K Op Cache |

## amd_zen5

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 3 | pipes | estimated | [jia_cpu_comparison#029](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| btb_l1_entries | 16384 | entries | estimated | [jia_cpu_comparison#027](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| btb_last_entries | 8192 | entries | estimated | [jia_cpu_comparison#028](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| decode_topology | 2x4-wide dual-pipe |  | confirmed | [amd_hotchips2024_zen5#004](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| decode_width | 8 | inst/cycle | confirmed | [amd_hotchips2024_zen5#003](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (2-way SMT) |  | confirmed | [amd_hotchips2024_zen5#001](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| fetch_width | 64 B/cycle (dual 32 B/cycle) | bytes/cycle | confirmed | [amd_hotchips2024_zen5#002](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | confirmed | [amd_hotchips2024_zen5#012](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 6 | ports | confirmed | [amd_hotchips2024_zen5#011](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| isa | x86-64 AVX-512 (512-bit native desktop/Strix Halo), BF16, AVX-VNNI |  | confirmed | [amd_hotchips2024_zen5#000](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 48 | KB | confirmed | [amd_hotchips2024_zen5#017](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | confirmed | [amd_hotchips2024_zen5#019](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | estimated | [fog_zen5_memory#003](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l1d_tlb_entries | 96 | entries | confirmed | [amd_hotchips2024_zen5#022](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1d_tlb_ways | FA | ways | confirmed | [amd_sog_zen5#003](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1d_ways | 12 | ways | confirmed | [amd_hotchips2024_zen5#018](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1i_cache_kb | 32 | KB | confirmed | [amd_hotchips2024_zen5#015](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [fog_zen5_memory#002](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l1i_tlb_entries | 64 | entries | confirmed | [amd_sog_zen5#000](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_tlb_ways | FA | ways | confirmed | [amd_sog_zen5#001](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_ways | 8 | ways | confirmed | [amd_hotchips2024_zen5#016](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 1024 | KB | confirmed | [amd_hotchips2024_zen5#020](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l2_latency_cycles | 14 | cycles | estimated | [fog_zen5_memory#005](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l2_sharing | private |  | confirmed | [amd_hotchips2024_zen5#021](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l2_ways | 16 | ways | estimated | [fog_zen5_memory#004](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l2d_tlb_1g_entries | 1024 | entries | confirmed | [amd_sog_zen5#011](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2d_tlb_1g_ways | 4 | ways | confirmed | [amd_sog_zen5#012](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2d_tlb_entries | 4096 | entries | confirmed | [amd_hotchips2024_zen5#023](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 | 4,096 L2 DTLB + 2,048 L2 ITLB |
| l2d_tlb_ways | 16 | ways | confirmed | [amd_sog_zen5#007](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_entries | 2048 | entries | confirmed | [amd_sog_zen5#004](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_ways | 8 | ways | confirmed | [amd_sog_zen5#005](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| ldq_entries | 64 | entries | confirmed ⚠ | [servethehome_zen5_ldq_stq#000](../../uarch_db/sources/microbenchmark_re/servethehome_zen5_ldq_stq.json) · 舊轉址或本機檔 | Documented 64-entry LDQ (cf. 124 outstanding L1 misses in C&C) |
| load_store_ports | 4 AGU (up to 4 Ld / 2 St per cy; 2x512b Ld + 1x512b St) | ports | confirmed | [amd_hotchips2024_zen5#014](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| page_table_walkers | 6 | walkers | confirmed | [amd_sog_zen5#008](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| pdc_entries | 64 | entries | confirmed | [amd_sog_zen5#009](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| prf_fp_vec_entries | 384 | entries | confirmed | [amd_hotchips2024_zen5#010](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 | 384 x 512-bit FP/Vec PRF |
| prf_int_entries | 240 | entries | confirmed | [amd_hotchips2024_zen5#009](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| ras_entries | 52 | entries | estimated | [jia_cpu_comparison#026](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [amd_hotchips2024_zen5#006](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 | 8-wide Int rename / 6-wide Vec rename |
| retire_width | 8 | uops/cycle | confirmed | [amd_hotchips2024_zen5#008](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| rob_entries | 448 | entries | confirmed | [amd_hotchips2024_zen5#007](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 | 448 in 1T mode (224/thread SMT) |
| scheduler_fp_entries | 76 | entries | measured | [chips_and_cheese_amd_zen5#001](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen5.json) · 舊轉址或本機檔 |  |
| scheduler_int_entries | 88 Int + 58 Mem | entries | measured | [chips_and_cheese_amd_zen5#000](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen5.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 512 | bits | confirmed | [amd_hotchips2024_zen5#013](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 | 512-bit native on desktop/Strix Halo (256-bit double-pumped on Strix Point) |
| stq_entries | 104 | entries | confirmed | [servethehome_zen5_ldq_stq#001](../../uarch_db/sources/microbenchmark_re/servethehome_zen5_ldq_stq.json) · 舊轉址或本機檔 |  |
| tlb_layout | Split I/D. L1 I+D: 4 KiB, 2 MiB, 1 GiB. L2 I: 4 KiB, 2 MiB. D also coalesces 4 × 4 KiB. |  | confirmed | [amd_sog_zen5#010](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| uop_cache_entries | 6144 | entries | confirmed | [amd_hotchips2024_zen5#005](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 | ~6K Op Cache delivering up to 2x6-wide macro-ops |

## amd_zen5_mobile

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 3 | pipes | estimated | [jia_cpu_comparison#033](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| btb_l1_entries | 16384 | entries | estimated | [jia_cpu_comparison#031](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| btb_last_entries | 8192 | entries | estimated | [jia_cpu_comparison#032](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| decode_topology | 2x4-wide dual-pipe |  | confirmed | [amd_hotchips2024_zen5#028](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| decode_width | 8 | inst/cycle | confirmed | [amd_hotchips2024_zen5#027](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (2-way SMT) |  | confirmed | [amd_hotchips2024_zen5#025](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| fetch_width | 64 B/cycle (dual 32 B/cycle) | bytes/cycle | confirmed | [amd_hotchips2024_zen5#026](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | confirmed | [amd_hotchips2024_zen5#035](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 6 | ports | confirmed | [amd_hotchips2024_zen5#034](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| isa | x86-64 AVX-512 (256-bit double-pumped), BF16, AVX-VNNI |  | confirmed | [amd_hotchips2024_zen5#024](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 48 | KB | confirmed | [amd_hotchips2024_zen5#038](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | confirmed | [amd_hotchips2024_zen5#039](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | estimated | [fog_zen5_memory#009](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l1d_tlb_entries | 96 | entries | confirmed | [amd_sog_zen5#015](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1d_tlb_ways | FA | ways | confirmed | [amd_sog_zen5#016](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1d_ways | 12 | ways | estimated | [fog_zen5_memory#007](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l1i_cache_kb | 32 | KB | confirmed | [amd_hotchips2024_zen5#037](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [fog_zen5_memory#008](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l1i_tlb_entries | 64 | entries | confirmed | [amd_sog_zen5#013](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_tlb_ways | FA | ways | confirmed | [amd_sog_zen5#014](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l1i_ways | 8 | ways | estimated | [fog_zen5_memory#006](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l2_cache_typical_kb | 1024 | KB | confirmed | [amd_hotchips2024_zen5#040](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l2_latency_cycles | 14 | cycles | estimated | [fog_zen5_memory#011](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l2_sharing | private |  | confirmed | [amd_hotchips2024_zen5#041](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| l2_ways | 16 | ways | estimated | [fog_zen5_memory#010](../../uarch_db/sources/tech_reference/fog_zen5_memory.json) · [原文](https://www.agner.org/optimize/microarchitecture.pdf#page=257) | Zen 5 family reference. Latency not measured separately on each SKU. |
| l2d_tlb_1g_entries | 1024 | entries | confirmed | [amd_sog_zen5#024](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2d_tlb_1g_ways | 4 | ways | confirmed | [amd_sog_zen5#025](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2d_tlb_entries | 4096 | entries | confirmed | [amd_sog_zen5#019](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2d_tlb_ways | 16 | ways | confirmed | [amd_sog_zen5#020](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_entries | 2048 | entries | confirmed | [amd_sog_zen5#017](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| l2i_tlb_ways | 8 | ways | confirmed | [amd_sog_zen5#018](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| ldq_entries | 64 | entries | confirmed | [servethehome_zen5_ldq_stq#002](../../uarch_db/sources/microbenchmark_re/servethehome_zen5_ldq_stq.json) · 舊轉址或本機檔 |  |
| load_store_ports | 4 AGU (up to 4 Ld / 2 St) | ports | confirmed | [amd_hotchips2024_zen5#036](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| page_table_walkers | 6 | walkers | confirmed | [amd_sog_zen5#021](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| pdc_entries | 64 | entries | confirmed | [amd_sog_zen5#022](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| prf_int_entries | 240 | entries | confirmed | [amd_hotchips2024_zen5#033](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| ras_entries | 52 | entries | estimated | [jia_cpu_comparison#030](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | RAS per stack. Zen 3–5 list two stacks. BTB level names follow this source, not additive. |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [amd_hotchips2024_zen5#030](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| retire_width | 8 | uops/cycle | confirmed | [amd_hotchips2024_zen5#032](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| rob_entries | 448 | entries | confirmed | [amd_hotchips2024_zen5#031](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |
| scheduler_fp_entries | 76 | entries | measured | [chips_and_cheese_amd_zen5#005](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen5.json) · 舊轉址或本機檔 |  |
| scheduler_int_entries | 88 Int + 58 Mem | entries | measured | [chips_and_cheese_amd_zen5#004](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen5.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 256 | bits | measured | [numberworld_amd_zen5_mobile_avx512#000](../../uarch_db/sources/microbenchmark_re/numberworld_amd_zen5_mobile_avx512.json) · 舊轉址或本機檔 | Strix Point mobile Zen 5/5c double-pumps AVX-512 on 256-bit datapath (vs native 512-bit on Granite Ridge/Strix Halo) |
| stq_entries | 104 | entries | measured | [chips_and_cheese_amd_zen5#006](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_amd_zen5.json) · 舊轉址或本機檔 |  |
| tlb_layout | Split I/D. L1 I+D: 4 KiB, 2 MiB, 1 GiB. L2 I: 4 KiB, 2 MiB. D also coalesces 4 × 4 KiB. |  | confirmed | [amd_sog_zen5#023](../../uarch_db/sources/vendor_official/amd_sog_zen5.json) · [原文](https://www.scribd.com/document/830344700/58455-1-00) | Core family reference. Capacity is not per thread. L2D is the main array. |
| uop_cache_entries | 6144 | entries | confirmed | [amd_hotchips2024_zen5#029](../../uarch_db/sources/vendor_official/amd_hotchips2024_zen5.json) · 舊轉址或本機檔 |  |

## apple_a19_e

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| core_class | Efficiency |  | confirmed | [apple_iphone_17_spec#001](../../uarch_db/sources/vendor_official/apple_iphone_17_spec.json) · [原文](https://support.apple.com/en-us/125090) |  |
| execution_model | Out-of-Order |  | confirmed | [apple_newsroom_a19_a20_c1_n1#003](../../uarch_db/sources/vendor_official/apple_newsroom_a19_a20_c1_n1.json) · 舊轉址或本機檔 |  |
| isa | ARMv9.2-A + SME/SME2 + AMX |  | confirmed | [apple_newsroom_a19_a20_c1_n1#002](../../uarch_db/sources/vendor_official/apple_newsroom_a19_a20_c1_n1.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 64 | KB | confirmed | [wikipedia_apple_silicon#013](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1i_cache_kb | 128 | KB | confirmed | [wikipedia_apple_silicon#012](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l2_cache_typical_kb | 6144 | KB | confirmed | [wikipedia_apple_silicon#014](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l2_sharing | shared_cluster |  | confirmed | [wikipedia_apple_silicon#015](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |

## apple_a19_p

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| core_class | Performance |  | confirmed | [apple_iphone_17_spec#000](../../uarch_db/sources/vendor_official/apple_iphone_17_spec.json) · [原文](https://support.apple.com/en-us/125090) |  |
| execution_model | Out-of-Order |  | confirmed | [apple_newsroom_a19_a20_c1_n1#001](../../uarch_db/sources/vendor_official/apple_newsroom_a19_a20_c1_n1.json) · 舊轉址或本機檔 |  |
| isa | ARMv9.2-A + SME/SME2 + AMX |  | confirmed | [apple_newsroom_a19_a20_c1_n1#000](../../uarch_db/sources/vendor_official/apple_newsroom_a19_a20_c1_n1.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 128 | KB | confirmed | [wikipedia_apple_silicon#009](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1i_cache_kb | 192 | KB | confirmed | [wikipedia_apple_silicon#008](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l2_cache_typical_kb | 16384 | KB | confirmed | [wikipedia_apple_silicon#010](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l2_sharing | shared_cluster |  | confirmed | [wikipedia_apple_silicon#011](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |

## apple_a20_e

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| core_class | Efficiency |  | confirmed | [apple_iphone_18_spec#001](../../uarch_db/sources/vendor_official/apple_iphone_18_spec.json) · [原文](https://www.apple.com/iphone-18-pro/specs/) |  |
| execution_model | Out-of-Order |  | confirmed | [apple_newsroom_a19_a20_c1_n1#007](../../uarch_db/sources/vendor_official/apple_newsroom_a19_a20_c1_n1.json) · 舊轉址或本機檔 |  |
| isa | ARMv9.2-A+ |  | confirmed | [apple_newsroom_a19_a20_c1_n1#006](../../uarch_db/sources/vendor_official/apple_newsroom_a19_a20_c1_n1.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 96 | KB | estimated | [lowendmac_a20#005](../../uarch_db/sources/tech_reference/lowendmac_a20.json) · [原文](https://lowendmac.com/2026/apple-a20-pro-tech-specs/) | Role-specific reference. Check conflicting P attribution for A20 Pro. |
| l1i_cache_kb | 160 | KB | estimated | [lowendmac_a20#004](../../uarch_db/sources/tech_reference/lowendmac_a20.json) · [原文](https://lowendmac.com/2026/apple-a20-pro-tech-specs/) | Role-specific reference. Check conflicting P attribution for A20 Pro. |
| l2_cache_typical_kb | 8192 | KB | confirmed | [wikipedia_apple_silicon#018](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l2_sharing | shared_cluster |  | confirmed | [wikipedia_apple_silicon#019](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |

## apple_a20_p

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| core_class | Super |  | confirmed | [apple_iphone_18_spec#000](../../uarch_db/sources/vendor_official/apple_iphone_18_spec.json) · [原文](https://www.apple.com/iphone-18-pro/specs/) |  |
| execution_model | Out-of-Order |  | confirmed | [apple_newsroom_a19_a20_c1_n1#005](../../uarch_db/sources/vendor_official/apple_newsroom_a19_a20_c1_n1.json) · 舊轉址或本機檔 |  |
| isa | ARMv9.2-A+ + SME2 |  | confirmed | [apple_newsroom_a19_a20_c1_n1#004](../../uarch_db/sources/vendor_official/apple_newsroom_a19_a20_c1_n1.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 128 | KB | estimated ⚠ | [lowendmac_a20#001](../../uarch_db/sources/tech_reference/lowendmac_a20.json) · [原文](https://lowendmac.com/2026/apple-a20-pro-tech-specs/) | Role-specific reference. Check conflicting P attribution for A20 Pro. |
| l1i_cache_kb | 192 | KB | estimated ⚠ | [lowendmac_a20#000](../../uarch_db/sources/tech_reference/lowendmac_a20.json) · [原文](https://lowendmac.com/2026/apple-a20-pro-tech-specs/) | Role-specific reference. Check conflicting P attribution for A20 Pro. |
| l2_cache_typical_kb | 16384 | KB | confirmed | [wikipedia_apple_silicon#016](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l2_sharing | shared_cluster |  | confirmed | [wikipedia_apple_silicon#017](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |

## apple_avalanche_p

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#043](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| btb_l1_entries | 1024 | entries | estimated | [jia_cpu_comparison#042](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| decode_width | 8 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#023](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [jiaje_apple_m1_m4_microbenchmarks#002](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| fetch_width | 16 | inst/cycle | measured | [jiaje_apple_m1_m4_microbenchmarks#001](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| fp_vec_pipes | 4 | pipes | confirmed | [apple_silicon_cpu_optimization_guide#027](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| int_alu_ports | 6 | ports | measured | [anandtech_apple_a12_a16#040](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.5/8.6-A + AMX |  | confirmed | [wikipedia_apple_silicon#002](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1d_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#031](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#021](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 256 | entries | confirmed | [apple_silicon_cpu_optimization_guide#035](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_ways | 8 | ways | confirmed | [apple_silicon_cpu_optimization_guide#032](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_cache_kb | 192 | KB | confirmed | [apple_silicon_cpu_optimization_guide#029](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#020](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 192 | entries | estimated | [jia_apple_m2_guide#022](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 6 | ways | confirmed | [apple_silicon_cpu_optimization_guide#030](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_cache_typical_kb | 16384 | KB | confirmed | [apple_silicon_cpu_optimization_guide#033](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) | 16 MiB on M2/M2 Pro; 12 MiB on A15 |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#034](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 3072 | entries | estimated | [jia_apple_m2_guide#024](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| ras_entries | 50 | entries | estimated | [jia_cpu_comparison#041](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#024](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| retire_width | 8 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#025](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| rob_entries | 650 | entries | measured | [jiaje_apple_m1_m4_microbenchmarks#003](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) | ~650 trad. equivalent; ~289–292 coalesced groups x 7 = ~2,022 uops total |
| simd_width_bits | 128 | bits | confirmed | [apple_silicon_cpu_optimization_guide#028](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| uop_cache_entries | 0 | entries | confirmed | [apple_silicon_cpu_optimization_guide#026](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |

## apple_blizzard_e

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 5 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#036](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [jiaje_apple_m1_m4_microbenchmarks#012](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| isa | ARMv8.5/8.6-A + AMX |  | confirmed | [wikipedia_apple_silicon#003](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1d_cache_kb | 64 | KB | confirmed | [apple_silicon_cpu_optimization_guide#041](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#030](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 192 | entries | confirmed | [apple_silicon_cpu_optimization_guide#044](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_ways | 8 | ways | estimated | [jia_apple_m2_guide#028](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#039](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#029](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 192 | entries | estimated | [jia_apple_m2_guide#031](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 4 | ways | confirmed | [apple_silicon_cpu_optimization_guide#040](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_cache_typical_kb | 4096 | KB | confirmed | [apple_silicon_cpu_optimization_guide#042](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#043](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 2048 | entries | estimated | [jia_apple_m2_guide#033](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| rename_dispatch_width | 5 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#037](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| retire_width | 5 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#038](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |

## apple_everest_p

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 8 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#045](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [jiaje_apple_m1_m4_microbenchmarks#005](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| fetch_width | 16 | inst/cycle | measured | [jiaje_apple_m1_m4_microbenchmarks#004](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| fp_vec_pipes | 4 | pipes | confirmed | [apple_silicon_cpu_optimization_guide#048](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| int_alu_ports | 6 | ports | measured | [anandtech_apple_a12_a16#041](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.6-A + AMX |  | confirmed | [wikipedia_apple_silicon#004](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1d_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#051](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#039](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 160 | entries | confirmed | [apple_silicon_cpu_optimization_guide#054](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_ways | 8 | ways | estimated | [jia_apple_m2_guide#037](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_cache_kb | 192 | KB | confirmed | [apple_silicon_cpu_optimization_guide#050](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#038](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 192 | entries | estimated | [jia_apple_m2_guide#040](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 6 | ways | estimated | [jia_apple_m2_guide#036](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l2_cache_typical_kb | 16384 | KB | confirmed | [apple_silicon_cpu_optimization_guide#052](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#053](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 3072 | entries | estimated | [jia_apple_m2_guide#042](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#046](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| retire_width | 8 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#047](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| rob_entries | 630 | entries | estimated | [anandtech_apple_a12_a16#042](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 | 630+ trad. estimate |
| simd_width_bits | 128 | bits | confirmed | [apple_silicon_cpu_optimization_guide#049](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |

## apple_firestorm_p

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#046](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| btb_l1_entries | 1024 | entries | estimated | [jia_cpu_comparison#045](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| decode_width | 8 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#000](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [dougallj_apple_m1_applecpu#000](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| fetch_width | 16 | inst/cycle | measured | [jiaje_apple_m1_m4_microbenchmarks#000](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| fp_vec_pipes | 4 | pipes | confirmed ⚠ | [apple_silicon_cpu_optimization_guide#004](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| int_alu_ports | 6 | ports | measured | [dougallj_apple_m1_applecpu#007](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| isa | ARMv8.5-A + AMX |  | confirmed | [wikipedia_apple_silicon#000](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1d_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#008](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_latency_cycles | 3 | cycles | confirmed | [apple_silicon_cpu_optimization_guide#010](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) | 3–4 cycles depending on addressing mode |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#003](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 160 | entries | confirmed | [apple_silicon_cpu_optimization_guide#013](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) | 160 on M1; 256 on A14 |
| l1d_ways | 8 | ways | confirmed | [apple_silicon_cpu_optimization_guide#009](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_cache_kb | 192 | KB | confirmed | [apple_silicon_cpu_optimization_guide#006](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#002](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 192 | entries | estimated | [jia_apple_m2_guide#004](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 6 | ways | confirmed | [apple_silicon_cpu_optimization_guide#007](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_cache_typical_kb | 12288 | KB | confirmed | [apple_silicon_cpu_optimization_guide#011](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) | 12 MiB on M1/M1 Pro cluster, 8 MiB on A14 |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#012](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 3072 | entries | estimated | [jia_apple_m2_guide#006](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| ldq_entries | 130 | entries | measured | [dougallj_apple_m1_applecpu#005](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| load_store_ports | 4 LSU (2 Load + 1 Load/Store+AMX + 1 Store+AMX, 128b) | ports | measured | [dougallj_apple_m1_applecpu#008](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| prf_fp_vec_entries | 432 | entries | measured | [dougallj_apple_m1_applecpu#004](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| prf_int_entries | 394 | entries | measured | [dougallj_apple_m1_applecpu#003](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) | ~380–394 Int PRF (+128 Flags) |
| ras_entries | 50 | entries | estimated | [jia_cpu_comparison#044](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#001](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| retire_width | 8 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#002](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| rob_entries | 630 | entries | measured ⚠ | [anandtech_apple_a12_a16#039](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 | AnandTech/Veedrac rename window ~630 (cf. DougallJ 623 PRRT / 330 coalesced groups) |
| simd_width_bits | 128 | bits | confirmed | [apple_silicon_cpu_optimization_guide#005](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| stq_entries | 60 | entries | measured | [dougallj_apple_m1_applecpu#006](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) | Allocated at issue, freed when non-speculative; L/S sched 48 + 10 dispatch Q |
| uop_cache_entries | 0 | entries | confirmed | [apple_silicon_cpu_optimization_guide#003](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |

## apple_icestorm_e

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#048](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| decode_width | 4 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#014](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [dougallj_apple_m1_applecpu#010](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| fp_vec_pipes | 2 | pipes | measured | [dougallj_apple_m1_applecpu#016](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| int_alu_ports | 3 | ports | measured | [dougallj_apple_m1_applecpu#014](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| isa | ARMv8.5-A + AMX |  | confirmed | [wikipedia_apple_silicon#001](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1d_cache_kb | 64 | KB | confirmed | [apple_silicon_cpu_optimization_guide#019](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#012](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 128 | entries | confirmed | [apple_silicon_cpu_optimization_guide#022](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_ways | 8 | ways | estimated | [jia_apple_m2_guide#010](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#017](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#011](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 128 | entries | estimated | [jia_apple_m2_guide#013](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 8 | ways | confirmed | [apple_silicon_cpu_optimization_guide#018](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_cache_typical_kb | 4096 | KB | confirmed | [apple_silicon_cpu_optimization_guide#020](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#021](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 1024 | entries | estimated | [jia_apple_m2_guide#015](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| load_store_ports | 2 LSU (1 Load/Store+AMX + 1 Load) | ports | measured | [dougallj_apple_m1_applecpu#015](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| prf_fp_vec_entries | 87 | entries | measured | [dougallj_apple_m1_applecpu#013](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| prf_int_entries | 79 | entries | measured | [dougallj_apple_m1_applecpu#012](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |
| ras_entries | 32 | entries | estimated | [jia_cpu_comparison#047](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| rename_dispatch_width | 4 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#015](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| retire_width | 4 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#016](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| rob_entries | 111 | entries | measured | [dougallj_apple_m1_applecpu#011](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) | ~111 in-flight renames / ~60 coalesced retire groups |
| simd_width_bits | 128 | bits | measured | [dougallj_apple_m1_applecpu#017](../../uarch_db/sources/microbenchmark_re/dougallj_apple_m1_applecpu.json) · [原文](https://github.com/dougallj/applecpu) |  |

## apple_lightning_p

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 7 | inst/cycle | measured | [anandtech_apple_a12_a16#023](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [anandtech_apple_a12_a16#022](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 5 | pipes | estimated | [isaref_apple_lightning_p#001](../../uarch_db/sources/tech_reference/isaref_apple_lightning_p.json) · [原文](https://isaref.com/chip/apple-lightning) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| int_alu_ports | 6 | ports | measured | [anandtech_apple_a12_a16#025](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.4-A + AMX |  | confirmed | [anandtech_apple_a12_a16#021](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 128 | KB | measured | [anandtech_apple_a12_a16#028](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | estimated | [isaref_apple_lightning_p#003](../../uarch_db/sources/tech_reference/isaref_apple_lightning_p.json) · [原文](https://isaref.com/chip/apple-lightning) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| l1i_cache_kb | 128 | KB | measured | [anandtech_apple_a12_a16#027](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 8192 | KB | measured | [anandtech_apple_a12_a16#029](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l2_sharing | shared_cluster |  | confirmed | [anandtech_apple_a12_a16#030](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| load_store_ports | 3 LSU | ports | estimated | [isaref_apple_lightning_p#002](../../uarch_db/sources/tech_reference/isaref_apple_lightning_p.json) · [原文](https://isaref.com/chip/apple-lightning) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rename_dispatch_width | 7 | uops/cycle | estimated | [isaref_apple_lightning_p#000](../../uarch_db/sources/tech_reference/isaref_apple_lightning_p.json) · [原文](https://isaref.com/chip/apple-lightning) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rob_entries | 560 | entries | measured ⚠ | [anandtech_apple_a12_a16#024](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 | AnandTech/Veedrac rename window (~560; alternate ROB count 352–400) |
| simd_width_bits | 128 | bits | confirmed | [anandtech_apple_a12_a16#026](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |

## apple_m3_a17_e

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 5 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#072](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [jiaje_apple_m1_m4_microbenchmarks#014](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| isa | ARMv8.6-A + AMX |  | confirmed | [wikipedia_apple_silicon#007](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1d_cache_kb | 64 | KB | confirmed | [apple_silicon_cpu_optimization_guide#076](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#066](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 192 | entries | confirmed | [apple_silicon_cpu_optimization_guide#079](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_ways | 8 | ways | estimated | [jia_apple_m2_guide#064](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#075](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#065](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 192 | entries | estimated | [jia_apple_m2_guide#067](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 4 | ways | estimated | [jia_apple_m2_guide#063](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l2_cache_typical_kb | 4096 | KB | confirmed | [apple_silicon_cpu_optimization_guide#077](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#078](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 2048 | entries | estimated | [jia_apple_m2_guide#069](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| rename_dispatch_width | 5 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#073](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| retire_width | 5 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#074](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |

## apple_m3_a17_p

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 9 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#061](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [jiaje_apple_m1_m4_microbenchmarks#007](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| fetch_width | 16 | inst/cycle | measured | [jiaje_apple_m1_m4_microbenchmarks#006](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| fp_vec_pipes | 4 | pipes | confirmed | [apple_silicon_cpu_optimization_guide#065](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| int_alu_ports | 6 | ports | measured | [geekerwan_apple_m3_m4_microbenchmarks#002](../../uarch_db/sources/microbenchmark_re/geekerwan_apple_m3_m4_microbenchmarks.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.6-A + AMX |  | confirmed | [wikipedia_apple_silicon#006](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1d_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#068](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#057](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 160 | entries | confirmed | [apple_silicon_cpu_optimization_guide#071](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_ways | 8 | ways | estimated | [jia_apple_m2_guide#055](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_cache_kb | 192 | KB | confirmed | [apple_silicon_cpu_optimization_guide#067](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#056](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 192 | entries | estimated | [jia_apple_m2_guide#058](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 6 | ways | estimated | [jia_apple_m2_guide#054](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l2_cache_typical_kb | 16384 | KB | confirmed | [apple_silicon_cpu_optimization_guide#069](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#070](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 3072 | entries | estimated | [jia_apple_m2_guide#060](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| rename_dispatch_width | 9 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#062](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| retire_width | 9 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#063](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| rob_entries | 680 | entries | estimated | [geekerwan_apple_m3_m4_microbenchmarks#001](../../uarch_db/sources/microbenchmark_re/geekerwan_apple_m3_m4_microbenchmarks.json) · 舊轉址或本機檔 | ~680+ traditional equivalent estimate |
| simd_width_bits | 128 | bits | confirmed | [apple_silicon_cpu_optimization_guide#066](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| uop_cache_entries | 0 | entries | confirmed | [apple_silicon_cpu_optimization_guide#064](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |

## apple_m4_a18_e

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 5 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#093](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [jiaje_apple_m1_m4_microbenchmarks#015](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| isa | ARMv9.2-A + SME/SME2 |  | confirmed | [phoronix_apple_m4_armv9_sme#001](../../uarch_db/sources/tech_reference/phoronix_apple_m4_armv9_sme.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 64 | KB | confirmed | [apple_silicon_cpu_optimization_guide#097](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#084](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 192 | entries | confirmed | [apple_silicon_cpu_optimization_guide#100](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_ways | 8 | ways | estimated | [jia_apple_m2_guide#082](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#096](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#083](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 192 | entries | estimated | [jia_apple_m2_guide#085](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 4 | ways | estimated | [jia_apple_m2_guide#081](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l2_cache_typical_kb | 4096 | KB | confirmed | [apple_silicon_cpu_optimization_guide#098](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#099](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 2048 | entries | estimated | [jia_apple_m2_guide#087](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| rename_dispatch_width | 5 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#094](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| retire_width | 5 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#095](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |

## apple_m4_a18_p

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 10 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#080](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [jiaje_apple_m1_m4_microbenchmarks#009](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| fetch_width | 16 | inst/cycle | measured | [jiaje_apple_m1_m4_microbenchmarks#008](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| fp_vec_pipes | 4 | pipes | confirmed | [apple_silicon_cpu_optimization_guide#084](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| int_alu_ports | 6 | ports | measured | [geekerwan_apple_m3_m4_microbenchmarks#004](../../uarch_db/sources/microbenchmark_re/geekerwan_apple_m3_m4_microbenchmarks.json) · 舊轉址或本機檔 | Expanded ALU/FPU cluster (6+ Int ALUs) |
| isa | ARMv9.2-A + SME/SME2 + AMX (no SVE) |  | confirmed | [phoronix_apple_m4_armv9_sme#000](../../uarch_db/sources/tech_reference/phoronix_apple_m4_armv9_sme.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#088](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#075](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 160 | entries | confirmed | [apple_silicon_cpu_optimization_guide#092](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_ways | 8 | ways | confirmed | [apple_silicon_cpu_optimization_guide#089](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_cache_kb | 192 | KB | confirmed | [apple_silicon_cpu_optimization_guide#086](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#074](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 192 | entries | estimated | [jia_apple_m2_guide#076](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 6 | ways | confirmed | [apple_silicon_cpu_optimization_guide#087](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_cache_typical_kb | 16384 | KB | confirmed | [apple_silicon_cpu_optimization_guide#090](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) | 16 MiB on M4/A18 Pro; 8 MiB on base A18 |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#091](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 3072 | entries | estimated | [jia_apple_m2_guide#078](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| prf_int_entries | 480 | entries | measured | [jiaje_apple_m1_m4_microbenchmarks#011](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) | ~21% Int PRF expansion (~360–720 split 32b/64b speculative views) |
| rename_dispatch_width | 10 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#081](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| retire_width | 10 | uops/cycle | confirmed | [apple_silicon_cpu_optimization_guide#082](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| rob_entries | 700 | entries | estimated | [jiaje_apple_m1_m4_microbenchmarks#010](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) | ~313 coalesced groups x 10 = ~3,184 total uops in flight (fsqrt+fill); ~700+ PRRT-equivalent |
| simd_width_bits | 128 | bits | confirmed | [apple_silicon_cpu_optimization_guide#085](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) | 128-bit NEON + 512-bit SME matrix engine |
| uop_cache_entries | 0 | entries | confirmed | [apple_silicon_cpu_optimization_guide#083](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |

## apple_sawtooth_e

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 5 | inst/cycle | confirmed | [apple_silicon_cpu_optimization_guide#055](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| execution_model | Out-of-Order (Coalesced Retire Queue) |  | measured | [jiaje_apple_m1_m4_microbenchmarks#013](../../uarch_db/sources/microbenchmark_re/jiaje_apple_m1_m4_microbenchmarks.json) · [原文](https://jia.je/cpu/) |  |
| isa | ARMv8.6-A + AMX |  | confirmed | [wikipedia_apple_silicon#005](../../uarch_db/sources/tech_reference/wikipedia_apple_silicon.json) · [原文](https://en.wikipedia.org/wiki/Apple_silicon) |  |
| l1d_cache_kb | 64 | KB | confirmed | [apple_silicon_cpu_optimization_guide#057](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#048](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1d_tlb_entries | 192 | entries | confirmed | [apple_silicon_cpu_optimization_guide#060](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1d_ways | 8 | ways | estimated | [jia_apple_m2_guide#046](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_cache_kb | 128 | KB | confirmed | [apple_silicon_cpu_optimization_guide#056](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_apple_m2_guide#047](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_tlb_entries | 192 | entries | estimated | [jia_apple_m2_guide#049](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l1i_ways | 4 | ways | estimated | [jia_apple_m2_guide#045](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |
| l2_cache_typical_kb | 4096 | KB | confirmed | [apple_silicon_cpu_optimization_guide#058](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_sharing | shared_cluster |  | confirmed | [apple_silicon_cpu_optimization_guide#059](../../uarch_db/sources/vendor_official/apple_silicon_cpu_optimization_guide.json) · [原文](https://developer.apple.com/documentation/apple-silicon/cpu-optimization-guide) |  |
| l2_tlb_entries | 2048 | entries | estimated | [jia_apple_m2_guide#051](../../uarch_db/sources/tech_reference/jia_apple_m2_guide.json) · [原文](https://jia.je/hardware/2026/07/06/apple-m2/) | M1/A14 through M4/A18. A14 P DTLB has a chip override. Nominal capacity, not effective reach. |

## apple_tempest_e

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 3 | inst/cycle | measured | [anandtech_apple_a12_a16#015](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [anandtech_apple_a12_a16#014](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.3-A |  | confirmed | [anandtech_apple_a12_a16#013](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | measured | [anandtech_apple_a12_a16#018](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l1i_cache_kb | 32 | KB | measured | [anandtech_apple_a12_a16#017](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 2048 | KB | measured | [anandtech_apple_a12_a16#019](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l2_sharing | shared_cluster |  | confirmed | [anandtech_apple_a12_a16#020](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| rob_entries | 140 | entries | estimated | [anandtech_apple_a12_a16#016](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |

## apple_thunder_e

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 3 | inst/cycle | measured ⚠ | [anandtech_apple_a12_a16#033](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [anandtech_apple_a12_a16#032](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | estimated | [isaref_apple_thunder_e#003](../../uarch_db/sources/tech_reference/isaref_apple_thunder_e.json) · [原文](https://isaref.com/chip/apple-thunder) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| int_alu_ports | 3 | ports | estimated | [isaref_apple_thunder_e#002](../../uarch_db/sources/tech_reference/isaref_apple_thunder_e.json) · [原文](https://isaref.com/chip/apple-thunder) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| isa | ARMv8.4-A |  | confirmed | [anandtech_apple_a12_a16#031](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 48 | KB | measured | [anandtech_apple_a12_a16#036](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 3 | cycles | estimated | [isaref_apple_thunder_e#005](../../uarch_db/sources/tech_reference/isaref_apple_thunder_e.json) · [原文](https://isaref.com/chip/apple-thunder) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| l1i_cache_kb | 96 | KB | measured | [anandtech_apple_a12_a16#035](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 4096 | KB | measured | [anandtech_apple_a12_a16#037](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l2_sharing | shared_cluster |  | confirmed | [anandtech_apple_a12_a16#038](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| load_store_ports | 2 LSU | ports | estimated | [isaref_apple_thunder_e#004](../../uarch_db/sources/tech_reference/isaref_apple_thunder_e.json) · [原文](https://isaref.com/chip/apple-thunder) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rename_dispatch_width | 4 | uops/cycle | estimated | [isaref_apple_thunder_e#001](../../uarch_db/sources/tech_reference/isaref_apple_thunder_e.json) · [原文](https://isaref.com/chip/apple-thunder) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rob_entries | 140 | entries | estimated ⚠ | [anandtech_apple_a12_a16#034](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |

## apple_vortex_p

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 7 | inst/cycle | measured | [anandtech_apple_a12_a16#002](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [anandtech_apple_a12_a16#001](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 3 | pipes | measured | [anandtech_apple_a12_a16#007](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 6 | ports | measured | [anandtech_apple_a12_a16#005](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.3-A |  | confirmed | [anandtech_apple_a12_a16#000](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 128 | KB | measured | [anandtech_apple_a12_a16#010](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | estimated | [isaref_apple_vortex_p#001](../../uarch_db/sources/tech_reference/isaref_apple_vortex_p.json) · [原文](https://isaref.com/chip/apple-vortex) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| l1i_cache_kb | 128 | KB | measured | [anandtech_apple_a12_a16#009](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 8192 | KB | measured | [anandtech_apple_a12_a16#011](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| l2_sharing | shared_cluster |  | confirmed | [anandtech_apple_a12_a16#012](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| load_store_ports | 2 LSU | ports | measured | [anandtech_apple_a12_a16#006](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| rename_dispatch_width | 7 | uops/cycle | estimated | [isaref_apple_vortex_p#000](../../uarch_db/sources/tech_reference/isaref_apple_vortex_p.json) · [原文](https://isaref.com/chip/apple-vortex) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rob_entries | 352 | entries | estimated ⚠ | [anandtech_apple_a12_a16#004](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 | Community/AnandTech estimate |
| simd_width_bits | 128 | bits | confirmed | [anandtech_apple_a12_a16#008](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 0 | entries | confirmed | [anandtech_apple_a12_a16#003](../../uarch_db/sources/microbenchmark_re/anandtech_apple_a12_a16.json) · 舊轉址或本機檔 |  |

## arm_c1_premium

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 3 | pipes | estimated | [jia_arm_core_evolution#185](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 10 | inst/cycle | confirmed | [arm_lumex_c1_c2_official#016](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 10 MOPs / 20 uops dispatch |
| dispatch_mops | 10 | MOP/cycle | estimated | [jia_arm_core_evolution#187](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 20 | uop/cycle | estimated | [jia_arm_core_evolution#188](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_lumex_c1_c2_official#015](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_lumex_c1_c2_official#019](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 8 | ports | confirmed | [arm_lumex_c1_c2_official#018](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| isa | Armv9.3-A + SVE2 (128-bit) + SME2 |  | confirmed | [arm_lumex_c1_c2_official#014](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 19 | pipelines | estimated | [jia_arm_core_evolution#186](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1_options | 64 KiB I / 64 KiB D |  | estimated | [jia_arm_core_evolution#182](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_lumex_c1_c2_official#023](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 64 KB 4-way (one overview snippet cites 128 KB) |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#178](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_policy | VIPT (PIPT behavior), RRIP |  | estimated | [jia_arm_core_evolution#184](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 96 | entries | confirmed | [arm_lumex_c1_c2_official#026](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l1d_tlb_ways | FA | ways | estimated | [jia_arm_core_evolution#025](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#176](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [arm_lumex_c1_c2_official#022](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#177](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_policy | VIPT (PIPT behavior), PLRU |  | estimated | [jia_arm_core_evolution#183](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 128 | entries | estimated | [jia_arm_core_evolution#021](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1i_tlb_ways | FA | ways | estimated | [jia_arm_core_evolution#024](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#175](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_banks | 4 | banks | estimated | [jia_arm_core_evolution#181](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 1024 | KB | confirmed | [arm_lumex_c1_c2_official#024](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 1–2 MB 8-way private L2 |
| l2_options | 1024/2048 KiB |  | estimated | [jia_arm_core_evolution#179](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_lumex_c1_c2_official#025](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [arm_lumex_c1_c2_official#027](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l2_tlb_ways | 8 | ways | estimated | [jia_arm_core_evolution#026](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l2_ways | 8 | ways | estimated | [jia_arm_core_evolution#180](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| load_store_ports | 6 LS ports (2 LS + 2 LD + 2 SD) | ports | confirmed | [arm_lumex_c1_c2_official#021](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 2 LD + 2 SD |  | estimated | [jia_arm_core_evolution#189](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| rename_dispatch_width | 10 | uops/cycle | confirmed | [arm_lumex_c1_c2_official#017](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [arm_lumex_c1_c2_official#020](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |

## arm_c1_pro

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_arm_core_evolution#089](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 5 | inst/cycle | estimated | [isaref_arm_c1_pro#000](../../uarch_db/sources/tech_reference/isaref_arm_c1_pro.json) · [原文](https://isaref.com/chip/arm-c1-pro) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| dispatch_mops | 5 | MOP/cycle | estimated | [jia_arm_core_evolution#091](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 10 | uop/cycle | estimated | [jia_arm_core_evolution#092](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_c1_pro_sog#001](../../uarch_db/sources/vendor_official/arm_c1_pro_sog.json) · [原文](https://documentation-service.arm.com/static/68c2ee168a337a2bc6645d3e) |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_lumex_c1_c2_official#031](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [arm_lumex_c1_c2_official#030](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| isa | Armv9.3-A (+sel. v9.4-A) + SVE2 + SME2 |  | confirmed | [arm_lumex_c1_c2_official#028](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 13 | pipelines | confirmed | [arm_c1_pro_sog#000](../../uarch_db/sources/vendor_official/arm_c1_pro_sog.json) · [原文](https://documentation-service.arm.com/static/68c2ee168a337a2bc6645d3e) |  |
| l1_options | 32 or 64 KiB each |  | confirmed | [arm_c1_pro_design#004](../../uarch_db/sources/vendor_official/arm_c1_pro_design.json) · [原文](https://support.arm.com/documentation/107771/0103/Technical-overview/Core-components) |  |
| l1d_banks | 16 | banks | estimated | [jia_arm_core_evolution#085](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_lumex_c1_c2_official#034](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_c1_pro_design#003](../../uarch_db/sources/vendor_official/arm_c1_pro_design.json) · [原文](https://support.arm.com/documentation/107771/0103/Technical-overview/Core-components) |  |
| l1d_policy | VIPT (PIPT behavior), PLRU |  | estimated | [jia_arm_core_evolution#088](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 48 | entries | confirmed | [arm_c1_pro_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1d_tlb_ways | FA | ways | confirmed | [arm_c1_pro_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1d_ways | 4 | ways | confirmed | [arm_c1_pro_design#001](../../uarch_db/sources/vendor_official/arm_c1_pro_design.json) · [原文](https://support.arm.com/documentation/107771/0103/Technical-overview/Core-components) |  |
| l1i_cache_kb | 64 | KB | confirmed | [arm_lumex_c1_c2_official#033](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1i_line_bytes | 64 | bytes | confirmed | [arm_c1_pro_design#002](../../uarch_db/sources/vendor_official/arm_c1_pro_design.json) · [原文](https://support.arm.com/documentation/107771/0103/Technical-overview/Core-components) |  |
| l1i_policy | PIPT, PLRU |  | estimated | [jia_arm_core_evolution#087](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 48 | entries | confirmed | [arm_c1_pro_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1i_tlb_ways | FA | ways | confirmed | [arm_c1_pro_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1i_ways | 4 | ways | confirmed | [arm_c1_pro_design#000](../../uarch_db/sources/vendor_official/arm_c1_pro_design.json) · [原文](https://support.arm.com/documentation/107771/0103/Technical-overview/Core-components) |  |
| l2_banks | 2 | banks | estimated | [jia_arm_core_evolution#084](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 512 | KB | confirmed | [arm_lumex_c1_c2_official#035](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 128 KB–1 MB private L2 (512 KB D9500 / 1 MB Xring O3) |
| l2_options | 128–1024 KiB |  | estimated | [jia_arm_core_evolution#082](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_lumex_c1_c2_official#036](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1536 | entries | confirmed | [arm_c1_pro_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_medium_entries | 256 | entries | confirmed | [arm_c1_pro_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_medium_ways | 4 | ways | confirmed | [arm_c1_pro_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_reduced_entries | 1024 | entries | confirmed | [arm_c1_pro_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_reduced_ways | 4 | ways | confirmed | [arm_c1_pro_mmu_trm#009](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_ways | 6 | ways | confirmed | [arm_c1_pro_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_ways | 8 | ways | confirmed | [arm_c1_pro_design#005](../../uarch_db/sources/vendor_official/arm_c1_pro_design.json) · [原文](https://support.arm.com/documentation/107771/0103/Technical-overview/Core-components) |  |
| load_store_ports | 3 LSU | ports | estimated | [isaref_arm_c1_pro#002](../../uarch_db/sources/tech_reference/isaref_arm_c1_pro.json) · [原文](https://isaref.com/chip/arm-c1-pro) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| lsu_topology | 2 LS + 1 LD + 2 SD |  | estimated | [jia_arm_core_evolution#093](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| retire_width | 5 | uops/cycle | estimated | [isaref_arm_c1_pro#001](../../uarch_db/sources/tech_reference/isaref_arm_c1_pro.json) · [原文](https://isaref.com/chip/arm-c1-pro) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| simd_width_bits | 128 | bits | confirmed | [arm_lumex_c1_c2_official#032](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| tlb_layout | Small pages 1536/6-way or reduced area 1024/4-way + medium pages 256/4-way |  | confirmed | [arm_c1_pro_mmu_trm#010](../../uarch_db/sources/vendor_official/arm_c1_pro_mmu_trm.json) · [原文](https://support.arm.com/documentation/107771/0102/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |

## arm_c1_ultra

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 3 | pipes | estimated | [jia_arm_core_evolution#170](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 10 | inst/cycle | confirmed | [arm_lumex_c1_c2_official#002](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 10-wide class (+33% L1I BW vs X925) |
| dispatch_mops | 10 | MOP/cycle | estimated | [jia_arm_core_evolution#172](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 20 | uop/cycle | estimated | [jia_arm_core_evolution#173](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_lumex_c1_c2_official#001](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 6 | pipes | confirmed | [arm_lumex_c1_c2_official#005](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 8 | ports | confirmed | [arm_lumex_c1_c2_official#004](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| isa | Armv9.3-A + SVE2 (128-bit) + SME2 (512-bit) |  | confirmed | [arm_lumex_c1_c2_official#000](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 23 | pipelines | estimated | [jia_arm_core_evolution#171](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1_options | 64 KiB I / 128 KiB D |  | estimated | [jia_arm_core_evolution#167](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 128 | KB | confirmed | [arm_lumex_c1_c2_official#009](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#164](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_policy | VIPT (PIPT behavior), RRIP |  | estimated | [jia_arm_core_evolution#169](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 96 | entries | confirmed | [arm_lumex_c1_c2_official#012](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l1d_tlb_ways | FA | ways | estimated | [jia_arm_core_evolution#019](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#162](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [arm_lumex_c1_c2_official#008](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#163](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_policy | VIPT (PIPT behavior), PLRU |  | estimated | [jia_arm_core_evolution#168](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 128 | entries | estimated | [jia_arm_core_evolution#015](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1i_tlb_ways | FA | ways | estimated | [jia_arm_core_evolution#018](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#161](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_banks | 4 | banks | estimated | [jia_arm_core_evolution#166](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 2048 | KB | confirmed | [arm_lumex_c1_c2_official#010](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 2 MB (8w) or 3 MB (12w) private L2 |
| l2_options | 2048/3072 KiB (8/12-way respectively) |  | estimated | [jia_arm_core_evolution#165](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_lumex_c1_c2_official#011](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [arm_lumex_c1_c2_official#013](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l2_tlb_ways | 8 | ways | estimated | [jia_arm_core_evolution#020](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| load_store_ports | 6 LS ports (2 LS + 2 LD + 2 SD) | ports | confirmed | [arm_lumex_c1_c2_official#007](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 2 LD + 2 SD |  | estimated | [jia_arm_core_evolution#174](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| rename_dispatch_width | 10 | uops/cycle | confirmed | [arm_lumex_c1_c2_official#003](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 10 MOPs / 20 uops |
| simd_width_bits | 128 | bits | confirmed | [arm_lumex_c1_c2_official#006](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 128-bit SVE2 + 512-bit SME2 |

## arm_c2_pro

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [arm_c2_pro_lineage#016](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| dispatch_mops | 5 | MOP/cycle | estimated | [arm_c2_pro_lineage#020](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| dispatch_uops | 10 | uop/cycle | estimated | [arm_c2_pro_lineage#021](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| execution_model | Out-of-Order |  | confirmed | [arm_lumex_c1_c2_official#046](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | estimated | [arm_c2_pro_lineage#019](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| int_alu_ports | 4 | ports | estimated | [arm_c2_pro_lineage#018](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| isa | Armv9.3-A / Armv9.4-A + SVE2 + SME2 |  | confirmed | [arm_lumex_c1_c2_official#045](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 13 | pipelines | estimated | [arm_c2_pro_lineage#017](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l1_options | 32 or 64 KiB each |  | estimated | [arm_c2_pro_lineage#015](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l1d_line_bytes | 64 | bytes | estimated | [arm_c2_pro_lineage#014](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l1d_tlb_entries | 48 | entries | estimated | [arm_c2_pro_lineage#001](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l1d_tlb_ways | FA | ways | estimated | [arm_c2_pro_lineage#004](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l1d_ways | 4 | ways | estimated | [arm_c2_pro_lineage#012](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l1i_line_bytes | 64 | bytes | estimated | [arm_c2_pro_lineage#013](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l1i_tlb_entries | 48 | entries | estimated | [arm_c2_pro_lineage#000](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l1i_tlb_ways | FA | ways | estimated | [arm_c2_pro_lineage#003](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l1i_ways | 4 | ways | estimated | [arm_c2_pro_lineage#011](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l2_sharing | private |  | confirmed | [arm_lumex_c1_c2_official#047](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1536 | entries | estimated | [arm_c2_pro_lineage#002](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l2_tlb_medium_entries | 256 | entries | estimated | [arm_c2_pro_lineage#006](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l2_tlb_medium_ways | 4 | ways | estimated | [arm_c2_pro_lineage#007](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l2_tlb_reduced_entries | 1024 | entries | estimated | [arm_c2_pro_lineage#008](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l2_tlb_reduced_ways | 4 | ways | estimated | [arm_c2_pro_lineage#009](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| l2_tlb_ways | 6 | ways | estimated | [arm_c2_pro_lineage#005](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| lsu_topology | 2 LS + 1 LD + 2 SD |  | estimated | [arm_c2_pro_lineage#022](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |
| tlb_layout | Small pages 1536/6-way or reduced area 1024/4-way + medium pages 256/4-way |  | estimated | [arm_c2_pro_lineage#010](../../uarch_db/sources/tech_reference/arm_c2_pro_lineage.json) · [原文](https://www.arm.com/products/silicon-ip-cpu/c2-cpu-cluster) | Proxy only: C1-Pro design reuse. Inference via arm_c1_pro_mmu_trm, arm_c1_pro_sog and jia_arm_core_evolution. No MT6995 configuration confirmation. |

## arm_c2_ultra

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 3 | pipes | estimated | [jia_arm_core_evolution#199](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 10 | inst/cycle | confirmed | [hwcooling_arm_c2_ultra_a715#001](../../uarch_db/sources/tech_reference/hwcooling_arm_c2_ultra_a715.json) · 舊轉址或本機檔 |  |
| dispatch_mops | 10 | MOP/cycle | estimated | [jia_arm_core_evolution#200](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 20 | uop/cycle | estimated | [jia_arm_core_evolution#201](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_lumex_c1_c2_official#040](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| fetch_width | 40 B/cycle (10 inst/cycle) | bytes/cycle | confirmed | [hwcooling_arm_c2_ultra_a715#000](../../uarch_db/sources/tech_reference/hwcooling_arm_c2_ultra_a715.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 6 | pipes | estimated | [jia_arm_core_evolution#204](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| int_alu_ports | 8 | ports | estimated | [jia_arm_core_evolution#203](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| isa | Armv9.3-A / Armv9.4-A + SVE2 + SME2 |  | confirmed | [arm_lumex_c1_c2_official#039](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l1_options | 64 KiB I / 128 KiB D |  | estimated | [jia_arm_core_evolution#196](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 128 | KB | confirmed | [arm_lumex_c1_c2_official#042](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#193](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_policy | VIPT (PIPT behavior), RRIP |  | estimated | [jia_arm_core_evolution#198](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 96 | entries | confirmed | [arm_c2_ultra_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_c2_ultra_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/6a9f647e7db68163f22cf733?token=#page=52) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_c2_ultra_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_c2_ultra_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/6a9f647e7db68163f22cf733?token=#page=52) | IP reference configuration |
| l1d_ways | 4 | ways | confirmed | [arm_c2_ultra_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_c2_ultra_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/6a9f647e7db68163f22cf733?token=#page=52) |  |
| l1i_cache_kb | 64 | KB | confirmed | [arm_lumex_c1_c2_official#041](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#192](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_policy | VIPT (PIPT behavior), PLRU |  | estimated | [jia_arm_core_evolution#197](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 128 | entries | confirmed | [arm_c2_ultra_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_c2_ultra_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/6a9f647e7db68163f22cf733?token=#page=52) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_c2_ultra_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_c2_ultra_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/6a9f647e7db68163f22cf733?token=#page=52) | IP reference configuration |
| l1i_ways | 4 | ways | confirmed | [arm_c2_ultra_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_c2_ultra_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/6a9f647e7db68163f22cf733?token=#page=52) |  |
| l2_banks | 4 | banks | estimated | [jia_arm_core_evolution#195](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 2048 | KB | confirmed | [arm_lumex_c1_c2_official#043](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 | 2–3 MB private L2 |
| l2_options | 2048/3072 KiB (8/12-way respectively) |  | estimated | [jia_arm_core_evolution#194](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_lumex_c1_c2_official#044](../../uarch_db/sources/vendor_official/arm_lumex_c1_c2_official.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [arm_c2_ultra_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_c2_ultra_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/6a9f647e7db68163f22cf733?token=#page=52) | IP reference configuration |
| l2_tlb_ways | 8 | ways | confirmed | [arm_c2_ultra_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_c2_ultra_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/6a9f647e7db68163f22cf733?token=#page=52) | IP reference configuration |
| load_store_ports | 2 LS + 2 LD + 2 SD | ports | estimated | [jia_arm_core_evolution#207](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| lsu_topology | 2 LS + 2 LD + 2 SD |  | estimated | [jia_arm_core_evolution#202](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| simd_width_bits | 128 | bits | estimated | [jia_arm_core_evolution#205](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| tlb_layout | I: 4/16/64 KiB, 2 MiB. D also 512 MiB. Unified I+D L2. |  | confirmed | [arm_c2_ultra_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_c2_ultra_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/6a9f647e7db68163f22cf733?token=#page=52) | IP reference configuration |

## arm_cortex_a510

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| btb_l1_entries | 64 | entries | measured | [cc_a510_latency#001](../../uarch_db/sources/microbenchmark_re/cc_a510_latency.json) · [原文](https://old.chipsandcheese.com/2023/10/01/arms-cortex-a510-two-kids-in-a-trench-coat/comment-page-1/) | Simple addressing, indexed adds one. Measured TLB penalty vs manual minimum. |
| decode_width | 3 | inst/cycle | confirmed | [arm_trm_cortex_a53_a55_a510_a520#030](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| execution_model | In-Order (3-Wide Merged-Core Complex) |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#029](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_cortex_a53_a55_a510_a520#033](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | Shared per 2-core complex (2x64b or 2x128b) |
| int_alu_ports | 3 | ports | confirmed | [arm_trm_cortex_a53_a55_a510_a520#032](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| isa | Armv9.0-A + SVE2 (128-bit) |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#028](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#036](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 32 or 64 KB 4-way |
| l1d_latency_cycles | 3 | cycles | measured | [cc_a510_latency#002](../../uarch_db/sources/microbenchmark_re/cc_a510_latency.json) · [原文](https://old.chipsandcheese.com/2023/10/01/arms-cortex-a510-two-kids-in-a-trench-coat/comment-page-1/) | Simple addressing, indexed adds one. Measured TLB penalty vs manual minimum. |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_cortex_a510_mmu_trm#010](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) |  |
| l1d_tlb_entries | 16 | entries | confirmed | [arm_cortex_a510_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a510_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) | IP reference configuration |
| l1d_ways | 4 | ways | confirmed | [arm_cortex_a510_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) |  |
| l1i_cache_kb | 32 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#035](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 32 or 64 KB 4-way |
| l1i_line_bytes | 64 | bytes | confirmed | [arm_cortex_a510_mmu_trm#009](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) |  |
| l1i_tlb_entries | 16 | entries | confirmed | [arm_cortex_a510_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a510_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) | IP reference configuration |
| l1i_ways | 4 | ways | confirmed | [arm_cortex_a510_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) |  |
| l2_cache_typical_kb | 256 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#037](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | Optional 0–512 KB shared per 2-core complex |
| l2_sharing | shared_cluster |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#038](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | estimated | [arm_trm_cortex_a53_a55_a510_a520#040](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 1,024 single-core / 2,048 dual-core complex (IMP_CDBGL2TR1) |
| l2_tlb_hit_penalty | 3 | cycles | confirmed ⚠ | [arm_cortex_a510_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) | IP reference configuration |
| l2_tlb_ways | 8 | ways | confirmed | [arm_cortex_a510_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) | IP reference configuration |
| lsu_topology | 1 LS + 1 LD |  | measured | [cc_a510_latency#003](../../uarch_db/sources/microbenchmark_re/cc_a510_latency.json) · [原文](https://old.chipsandcheese.com/2023/10/01/arms-cortex-a510-two-kids-in-a-trench-coat/comment-page-1/) | Simple addressing, indexed adds one. Measured TLB penalty vs manual minimum. |
| ras_entries | 8 | entries | measured | [cc_a510_latency#000](../../uarch_db/sources/microbenchmark_re/cc_a510_latency.json) · [原文](https://old.chipsandcheese.com/2023/10/01/arms-cortex-a510-two-kids-in-a-trench-coat/comment-page-1/) | Simple addressing, indexed adds one. Measured TLB penalty vs manual minimum. |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a53_a55_a510_a520#034](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 128-bit SVE2 shared across 2-core complex |
| tlb_layout | L2 shared within dual-core complex. 1024 (1C) / 2048 (2C) per existing mapping; exact configuration unverified. |  | confirmed | [arm_cortex_a510_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a510_mmu_trm.json) · [原文](https://en.wikichip.org/w/images/2/28/arm_cortex_a510_trm.pdf#page=55) | IP reference configuration |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a53_a55_a510_a520#031](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |

## arm_cortex_a520

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 3 | inst/cycle | confirmed | [arm_trm_cortex_a53_a55_a510_a520#043](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| execution_model | In-Order (3-Wide Frontend / 2-ALU Merged-Core) |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#042](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_cortex_a53_a55_a510_a520#046](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | Shared per 2-core complex |
| int_alu_ports | 2 | ports | confirmed | [arm_trm_cortex_a53_a55_a510_a520#045](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| isa | Armv9.2-A (AArch64-only) + SVE2 (128-bit) |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#041](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#049](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 32 or 64 KB 4-way |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_cortex_a520_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_cortex_a520_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65802333b52744113be5e005#page=63) |  |
| l1d_tlb_entries | 16 | entries | confirmed | [arm_cortex_a520_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a520_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65802333b52744113be5e005#page=63) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a520_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a520_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65802333b52744113be5e005#page=63) | IP reference configuration |
| l1d_ways | 4 | ways | confirmed | [arm_cortex_a520_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a520_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65802333b52744113be5e005#page=63) |  |
| l1i_cache_kb | 32 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#048](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 32 or 64 KB 4-way |
| l1i_tlb_entries | 16 | entries | confirmed | [arm_cortex_a520_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a520_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65802333b52744113be5e005#page=63) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a520_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a520_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65802333b52744113be5e005#page=63) | IP reference configuration |
| l1i_ways | 4 | ways | confirmed | [arm_cortex_a520_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a520_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65802333b52744113be5e005#page=63) |  |
| l2_cache_typical_kb | 256 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#050](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | Optional 0–512 KB 8-way complex L2 |
| l2_sharing | shared_cluster |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#051](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | estimated | [arm_trm_cortex_a53_a55_a510_a520#053](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 1,024 1C / 2,048 2C 8-way |
| l2_tlb_ways | 8 | ways | confirmed | [arm_cortex_a520_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a520_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65802333b52744113be5e005#page=63) | IP reference configuration |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a53_a55_a510_a520#047](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| tlb_layout | L2 shared within dual-core complex. 1024 (1C) / 2048 (2C) per existing mapping; exact configuration unverified. |  | confirmed | [arm_cortex_a520_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a520_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65802333b52744113be5e005#page=63) | IP reference configuration |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a53_a55_a510_a520#044](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |

## arm_cortex_a53

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 2 | inst/cycle | confirmed | [arm_trm_cortex_a53_a55_a510_a520#002](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| execution_model | In-Order (Dual-Issue) |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#001](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 1 | pipes | confirmed | [arm_trm_cortex_a53_a55_a510_a520#005](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 2 | ports | confirmed | [arm_trm_cortex_a53_a55_a510_a520#004](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| ipa_cache_entries | 64 | entries | confirmed | [arm_cortex_a53_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a53_mmu_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/memory-management-unit/about-the-mmu) | IP reference configuration |
| isa | ARMv8.0-A (64/32-bit) |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#000](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#008](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | Configurable 8–64 KB (typ. 32 KB), 4-way |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_cortex_a53_l1_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a53_l1_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/BABCFDAH) |  |
| l1d_tlb_entries | 10 | entries | confirmed | [arm_cortex_a53_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a53_mmu_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/memory-management-unit/about-the-mmu) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a53_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a53_mmu_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/memory-management-unit/about-the-mmu) | IP reference configuration |
| l1d_ways | 4 | ways | confirmed | [arm_cortex_a53_l1_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a53_l1_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/BABCFDAH) |  |
| l1i_cache_kb | 32 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#007](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | Configurable 8–64 KB (typ. 32 KB), 2-way |
| l1i_line_bytes | 64 | bytes | confirmed | [arm_cortex_a53_l1_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a53_l1_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/BABCFDAH) |  |
| l1i_tlb_entries | 10 | entries | confirmed | [arm_cortex_a53_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a53_mmu_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/memory-management-unit/about-the-mmu) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a53_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a53_mmu_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/memory-management-unit/about-the-mmu) | IP reference configuration |
| l1i_ways | 2 | ways | confirmed | [arm_cortex_a53_l1_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a53_l1_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/BABCFDAH) |  |
| l2_cache_typical_kb | 512 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#009](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | Shared cluster L2 128 KB–2 MB |
| l2_sharing | shared_cluster |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#010](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 512 | entries | confirmed | [arm_cortex_a53_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a53_mmu_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/memory-management-unit/about-the-mmu) | IP reference configuration |
| l2_tlb_ways | 4 | ways | confirmed | [arm_cortex_a53_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a53_mmu_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/memory-management-unit/about-the-mmu) | IP reference configuration |
| pipeline_depth | 8 | stages | confirmed | [arm_trm_cortex_a53_a55_a510_a520#013](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 64 | bits | confirmed | [arm_trm_cortex_a53_a55_a510_a520#006](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a53_a55_a510_a520#003](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| walk_cache_entries | 64 | entries | confirmed | [arm_cortex_a53_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a53_mmu_trm.json) · [原文](https://support.arm.com/documentation/ddi0500/e/memory-management-unit/about-the-mmu) | IP reference configuration |

## arm_cortex_a55

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| btb_l1_entries | 32 | entries | estimated | [cc_a510_latency#006](../../uarch_db/sources/microbenchmark_re/cc_a510_latency.json) · [原文](https://old.chipsandcheese.com/2023/10/01/arms-cortex-a510-two-kids-in-a-trench-coat/comment-page-1/) | 64 / 2 inferred |
| decode_width | 2 | inst/cycle | confirmed | [arm_trm_cortex_a53_a55_a510_a520#016](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| execution_model | In-Order (Dual-Issue) |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#015](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 1 | pipes | confirmed | [arm_trm_cortex_a53_a55_a510_a520#019](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 2 | ports | confirmed | [arm_trm_cortex_a53_a55_a510_a520#018](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| ipa_cache_entries | 64 | entries | confirmed | [arm_cortex_a55_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a55_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/649ac6d4df6cd61d528c2bf1#page=45) | IP reference configuration |
| isa | ARMv8.2-A (FP16, DotProd) |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#014](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#022](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 16–64 KB (typ. 32 KB), 4-way |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_cortex_a55_l1_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a55_l1_trm.json) · [原文](https://support.arm.com/documentation/100442/0200/Functional-description/L1-memory-system/About-the-L1-memory-system) |  |
| l1d_tlb_entries | 16 | entries | confirmed | [arm_cortex_a55_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a55_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/649ac6d4df6cd61d528c2bf1#page=45) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a55_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a55_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/649ac6d4df6cd61d528c2bf1#page=45) | IP reference configuration |
| l1d_ways | 4 | ways | confirmed | [arm_cortex_a55_l1_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a55_l1_trm.json) · [原文](https://support.arm.com/documentation/100442/0200/Functional-description/L1-memory-system/About-the-L1-memory-system) |  |
| l1i_cache_kb | 32 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#021](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 16–64 KB (typ. 32 KB), 2/4-way |
| l1i_line_bytes | 64 | bytes | confirmed | [arm_cortex_a55_l1_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a55_l1_trm.json) · [原文](https://support.arm.com/documentation/100442/0200/Functional-description/L1-memory-system/About-the-L1-memory-system) |  |
| l1i_tlb_entries | 15 | entries | confirmed | [arm_cortex_a55_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a55_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/649ac6d4df6cd61d528c2bf1#page=45) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a55_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a55_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/649ac6d4df6cd61d528c2bf1#page=45) | IP reference configuration |
| l1i_ways | 4 | ways | confirmed | [arm_cortex_a55_l1_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a55_l1_trm.json) · [原文](https://support.arm.com/documentation/100442/0200/Functional-description/L1-memory-system/About-the-L1-memory-system) |  |
| l2_cache_typical_kb | 128 | KB | confirmed | [arm_trm_cortex_a53_a55_a510_a520#023](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | DynamIQ private 0/64–256 KB |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a53_a55_a510_a520#024](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1024 | entries | confirmed | [arm_cortex_a55_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a55_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/649ac6d4df6cd61d528c2bf1#page=45) | IP reference configuration |
| l2_tlb_ways | 4 | ways | confirmed | [arm_cortex_a55_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a55_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/649ac6d4df6cd61d528c2bf1#page=45) | IP reference configuration |
| pipeline_depth | 8 | stages | confirmed | [arm_trm_cortex_a53_a55_a510_a520#027](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 64 | bits | confirmed | [arm_trm_cortex_a53_a55_a510_a520#020](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 | 64/128-bit NEON + DotProd |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a53_a55_a510_a520#017](../../uarch_db/sources/vendor_official/arm_trm_cortex_a53_a55_a510_a520.json) · 舊轉址或本機檔 |  |
| walk_cache_entries | 64 | entries | confirmed | [arm_cortex_a55_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a55_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/649ac6d4df6cd61d528c2bf1#page=45) | IP reference configuration |

## arm_cortex_a710

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_arm_core_evolution#044](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 4 | inst/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#002](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 4-wide I$ / 5-wide MOP$ |
| dispatch_mops | 5 | MOP/cycle | estimated | [jia_arm_core_evolution#046](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 10 | uop/cycle | estimated | [jia_arm_core_evolution#047](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_cortex_a710_sog#001](../../uarch_db/sources/vendor_official/arm_cortex_a710_sog.json) · [原文](https://documentation-service.arm.com/static/61ba21e676bb7f0e683c2d42) |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_cortex_a710_a725_x1_x925#006](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#005](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| isa | Armv9.0-A + SVE2 (128-bit) + MTE |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#000](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 13 | pipelines | confirmed | [arm_cortex_a710_sog#000](../../uarch_db/sources/vendor_official/arm_cortex_a710_sog.json) · [原文](https://documentation-service.arm.com/static/61ba21e676bb7f0e683c2d42) |  |
| l1_options | 32 or 64 KiB each |  | estimated | [jia_arm_core_evolution#043](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#010](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#040](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 32 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#021](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| l1d_tlb_ways | FA | ways | estimated | [jia_arm_core_evolution#004](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#038](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#009](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#039](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 48 | entries | estimated | [jia_arm_core_evolution#000](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1i_tlb_ways | FA | ways | estimated | [jia_arm_core_evolution#003](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#037](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 512 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#011](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 256–512 KB private L2 |
| l2_options | 256/512 KiB |  | estimated | [jia_arm_core_evolution#041](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#012](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1024 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#022](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| l2_tlb_ways | 4 | ways | estimated | [jia_arm_core_evolution#005](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l2_ways | 8 | ways | estimated | [jia_arm_core_evolution#042](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| ldq_entries | 64 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#019](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| load_store_ports | 3 AGU (2 LS + 1 LD) | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#008](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 1 LD + 2 SD |  | estimated | [jia_arm_core_evolution#048](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| prf_fp_vec_entries | 124 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#018](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 147 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#017](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | ~147 Int PRF (~116 spec) |
| rename_dispatch_width | 5 | uops/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#004](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| rob_entries | 160 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#016](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a710_a725_x1_x925#007](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| stq_entries | 36 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#020](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 1536 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#003](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |

## arm_cortex_a715

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_penalty | 10 |  | estimated | [isaref_arm_cortex_a715#002](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a715.json) · [原文](https://isaref.com/chip/arm-cortex-a715) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| branch_pipes | 2 | pipes | estimated | [jia_arm_core_evolution#059](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 5 | inst/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#015](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| dispatch_mops | 5 | MOP/cycle | estimated | [jia_arm_core_evolution#061](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 10 | uop/cycle | estimated | [jia_arm_core_evolution#062](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#014](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_cortex_a710_a725_x1_x925#019](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#018](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| isa | Armv9.0-A (AArch64-only) + SVE2 (128-bit) |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#013](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 13 | pipelines | estimated | [jia_arm_core_evolution#060](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1_options | 32 or 64 KiB each |  | estimated | [jia_arm_core_evolution#056](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#023](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#052](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_policy | VIPT (PIPT behavior), LRU |  | estimated | [jia_arm_core_evolution#058](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 48 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#026](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1d_tlb_ways | FA | ways | estimated | [jia_arm_core_evolution#010](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#050](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#022](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#051](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_policy | PIPT, PLRU |  | estimated | [jia_arm_core_evolution#057](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 32 | entries | estimated | [jia_arm_core_evolution#006](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1i_tlb_ways | FA | ways | estimated | [jia_arm_core_evolution#009](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#049](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_banks | 2 | banks | estimated | [jia_arm_core_evolution#055](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 512 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#024](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 128–512 KB private L2 (10-cyc) |
| l2_options | 128–512 KiB |  | estimated | [jia_arm_core_evolution#053](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#025](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1536 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#027](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_tlb_medium_entries | 256 | entries | estimated | [jia_arm_core_evolution#012](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l2_tlb_medium_ways | 4 | ways | estimated | [jia_arm_core_evolution#013](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l2_tlb_ways | 6 | ways | estimated | [jia_arm_core_evolution#011](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| l2_ways | 8 | ways | estimated | [jia_arm_core_evolution#054](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| load_store_ports | 3 AGU (2 LS + 1 LD) + 2 SD | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#021](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 1 LD + 2 SD |  | estimated | [jia_arm_core_evolution#063](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| rename_dispatch_width | 5 | uops/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#017](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 5 MOPs / 10 uops |
| retire_width | 5 | uops/cycle | estimated | [isaref_arm_cortex_a715#000](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a715.json) · [原文](https://isaref.com/chip/arm-cortex-a715) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rob_entries | 192 | entries | estimated | [isaref_arm_cortex_a715#001](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a715.json) · [原文](https://isaref.com/chip/arm-cortex-a715) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a710_a725_x1_x925#020](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| tlb_layout | Small pages 1536/6-way + medium pages 256/4-way |  | estimated | [jia_arm_core_evolution#014](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) |  |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#016](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |

## arm_cortex_a72

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 3 | inst/cycle | confirmed | [arm_trm_cortex_a72_a78ae#002](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a72_a78ae#001](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | measured | [chips_and_cheese_arm_cores_deep_dives#007](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 3 | ports | measured | [chips_and_cheese_arm_cores_deep_dives#006](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.0-A |  | confirmed | [arm_trm_cortex_a72_a78ae#000](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [arm_trm_cortex_a72_a78ae#007](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_cortex_a72_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a72_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/60368ce38f952d2e4134dc2e?token=#page=17) |  |
| l1d_tlb_entries | 32 | entries | confirmed | [arm_cortex_a72_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a72_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/60368ce38f952d2e4134dc2e?token=#page=17) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a72_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a72_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/60368ce38f952d2e4134dc2e?token=#page=17) | IP reference configuration |
| l1d_ways | 2 | ways | confirmed | [arm_trm_cortex_a72_a78ae#008](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1i_cache_kb | 48 | KB | confirmed | [arm_trm_cortex_a72_a78ae#005](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1i_tlb_entries | 48 | entries | confirmed | [arm_cortex_a72_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a72_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/60368ce38f952d2e4134dc2e?token=#page=17) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a72_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a72_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/60368ce38f952d2e4134dc2e?token=#page=17) | IP reference configuration |
| l1i_ways | 3 | ways | confirmed | [arm_trm_cortex_a72_a78ae#006](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 1024 | KB | confirmed | [arm_trm_cortex_a72_a78ae#009](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 512 KB–4 MB 16-way shared L2 |
| l2_sharing | shared_cluster |  | confirmed | [arm_trm_cortex_a72_a78ae#010](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1024 | entries | confirmed | [arm_cortex_a72_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a72_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/60368ce38f952d2e4134dc2e?token=#page=17) | IP reference configuration |
| l2_tlb_ways | 4 | ways | confirmed | [arm_cortex_a72_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a72_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/60368ce38f952d2e4134dc2e?token=#page=17) | IP reference configuration |
| l2_ways | 16 | ways | confirmed | [arm_cortex_a72_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a72_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/60368ce38f952d2e4134dc2e?token=#page=17) |  |
| ldq_entries | 32 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#004](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| load_store_ports | 1 Load + 1 Store | ports | measured | [chips_and_cheese_arm_cores_deep_dives#009](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| prf_fp_vec_entries | 158 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#003](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | >=126 spec 64-bit + 32 arch |
| prf_int_entries | 96 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#002](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 64 speculative + 32 architectural |
| rename_dispatch_width | 3 | uops/cycle | confirmed | [arm_trm_cortex_a72_a78ae#003](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 3-wide (5-wide burst w/ fusion) |
| rob_entries | 128 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#000](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| scheduler_int_entries | 66 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#001](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 66 total distributed IQ across 8 pipes (2x8 Int, 8 MC, 2x8 FP, 8 LD, 8 ST, 10 Br) |
| simd_width_bits | 128 | bits | confirmed | [chips_and_cheese_arm_cores_deep_dives#008](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| stq_entries | 15 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#005](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a72_a78ae#004](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |

## arm_cortex_a720

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_arm_core_evolution#075](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 5 | inst/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#030](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#029](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_cortex_a710_a725_x1_x925#034](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#033](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| isa | Armv9.2-A (AArch64-only) + SVE2 (128-bit) |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#028](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 13 | pipelines | estimated | [jia_arm_core_evolution#076](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1_options | 32 or 64 KiB each |  | estimated | [jia_arm_core_evolution#072](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_banks | 16 | banks | estimated | [jia_arm_core_evolution#071](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#038](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 32/64 KB 4-way 16-bank |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#067](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_policy | VIPT (PIPT behavior), LRU |  | estimated | [jia_arm_core_evolution#074](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 48 | entries | confirmed | [arm_cortex_a720_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a720_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#065](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#037](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#066](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_policy | PIPT, PLRU |  | estimated | [jia_arm_core_evolution#073](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 32 | entries | confirmed | [arm_cortex_a720_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a720_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#064](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_banks | 2 | banks | estimated | [jia_arm_core_evolution#070](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 512 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#039](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 128–512 KB 8-way private L2 (9-cyc) |
| l2_options | 128–512 KiB |  | estimated | [jia_arm_core_evolution#068](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#040](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1536 | entries | confirmed | [arm_cortex_a720_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_medium_entries | 256 | entries | confirmed | [arm_cortex_a720_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_medium_ways | 4 | ways | confirmed | [arm_cortex_a720_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_reduced_entries | 1024 | entries | confirmed | [arm_cortex_a720_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_reduced_ways | 4 | ways | confirmed | [arm_cortex_a720_mmu_trm#009](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_ways | 6 | ways | confirmed | [arm_cortex_a720_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_ways | 8 | ways | estimated | [jia_arm_core_evolution#069](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| ldq_entries | 80 | entries | estimated | [isaref_arm_cortex_a720#004](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a720.json) · [原文](https://isaref.com/chip/arm-cortex-a720) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| load_store_ports | 3 AGU (2 LS + 1 LD) + 2 SD | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#036](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 1 LD + 2 SD |  | estimated | [jia_arm_core_evolution#077](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| prf_fp_vec_entries | 160 | entries | estimated | [isaref_arm_cortex_a720#003](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a720.json) · [原文](https://isaref.com/chip/arm-cortex-a720) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| prf_int_entries | 160 | entries | estimated | [isaref_arm_cortex_a720#002](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a720.json) · [原文](https://isaref.com/chip/arm-cortex-a720) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rename_dispatch_width | 5 | uops/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#032](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 5 MOPs / 10 uops |
| retire_width | 5 | uops/cycle | estimated | [isaref_arm_cortex_a720#000](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a720.json) · [原文](https://isaref.com/chip/arm-cortex-a720) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rob_entries | 192 | entries | estimated | [isaref_arm_cortex_a720#001](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a720.json) · [原文](https://isaref.com/chip/arm-cortex-a720) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a710_a725_x1_x925#035](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| stq_entries | 56 | entries | estimated | [isaref_arm_cortex_a720#005](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a720.json) · [原文](https://isaref.com/chip/arm-cortex-a720) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| tlb_layout | Small pages 1536/6-way or reduced area 1024/4-way + medium pages 256/4-way |  | confirmed | [arm_cortex_a720_mmu_trm#010](../../uarch_db/sources/vendor_official/arm_cortex_a720_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/65f169aaa1811e3f64baa2e5#page=56) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#031](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |

## arm_cortex_a725

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 5 | inst/cycle | measured | [chips_and_cheese_arm_cores_deep_dives#024](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 5 MOPs/cy (up to 6 fused), no MOP$ |
| execution_model | Out-of-Order |  | measured | [chips_and_cheese_arm_cores_deep_dives#023](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | measured | [chips_and_cheese_arm_cores_deep_dives#031](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | measured | [chips_and_cheese_arm_cores_deep_dives#030](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| isa | Armv9.2-A (AArch64-only) + SVE2 (128-bit) |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#043](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1d_banks | 16 | banks | measured | [cc_gb10_a725#004](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10 sample. 3 × 128-bit loads per cycle. |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#045](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1d_latency_cycles | 4 | cycles | measured | [cc_gb10_a725#008](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10 sample. 3 × 128-bit loads per cycle. |
| l1d_policy | VIPT, pseudo-LRU |  | measured | [cc_gb10_a725#010](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10 sample. 3 × 128-bit loads per cycle. |
| l1d_read_peak | 48 | B/cycle | measured | [cc_gb10_a725#007](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10 sample. 3 × 128-bit loads per cycle. |
| l1d_tlb_entries | 48 | entries | confirmed | [arm_cortex_a725_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a725_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1d_ways | 4 | ways | measured | [cc_gb10_a725#003](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10 sample. 3 × 128-bit loads per cycle. |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#044](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1i_tlb_entries | 32 | entries | confirmed | [arm_cortex_a725_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a725_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_banks | 2 | banks | measured | [cc_gb10_a725#006](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10 sample. 3 × 128-bit loads per cycle. |
| l2_cache_typical_kb | 1024 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#046](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 128 KB–1 MB private L2 (doubled max vs A720) |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#047](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1536 | entries | confirmed | [arm_cortex_a725_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_hit_penalty | 5 | cycles | measured | [cc_gb10_a725#009](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10 sample. 3 × 128-bit loads per cycle. |
| l2_tlb_medium_entries | 256 | entries | confirmed | [arm_cortex_a725_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_medium_ways | 4 | ways | confirmed | [arm_cortex_a725_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_reduced_entries | 1024 | entries | confirmed | [arm_cortex_a725_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_reduced_ways | 4 | ways | confirmed | [arm_cortex_a725_mmu_trm#009](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_tlb_ways | 6 | ways | confirmed | [arm_cortex_a725_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| l2_ways | 8 | ways | measured | [cc_gb10_a725#005](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10 sample. 3 × 128-bit loads per cycle. |
| ldq_entries | 96 | entries | estimated | [isaref_arm_cortex_a725#004](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a725.json) · [原文](https://isaref.com/chip/arm-cortex-a725) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| load_store_ports | 3 AGU (3x128b LD / 2 ST) + 2 SD | ports | measured | [chips_and_cheese_arm_cores_deep_dives#033](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| prf_fp_vec_entries | 192 | entries | estimated | [isaref_arm_cortex_a725#003](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a725.json) · [原文](https://isaref.com/chip/arm-cortex-a725) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| prf_int_entries | 192 | entries | estimated | [isaref_arm_cortex_a725#002](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a725.json) · [原文](https://isaref.com/chip/arm-cortex-a725) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| ras_entries | 16 | entries | measured | [cc_gb10_a725#000](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | GB10 sample. 3 × 128-bit loads per cycle. |
| rename_dispatch_width | 5 | uops/cycle | measured | [chips_and_cheese_arm_cores_deep_dives#026](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| retire_width | 5 | uops/cycle | estimated | [isaref_arm_cortex_a725#000](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a725.json) · [原文](https://isaref.com/chip/arm-cortex-a725) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rob_entries | 224 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#027](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| scheduler_fp_entries | 32 (2x16) + 23 NSQ | entries | measured | [chips_and_cheese_arm_cores_deep_dives#029](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| scheduler_int_entries | 80 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#028](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 4x20 Int IQ (+ 3x16 AGU IQ) |
| simd_width_bits | 128 | bits | confirmed | [chips_and_cheese_arm_cores_deep_dives#032](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| stq_entries | 64 | entries | estimated | [isaref_arm_cortex_a725#005](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a725.json) · [原文](https://isaref.com/chip/arm-cortex-a725) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| tlb_layout | Small pages 1536/6-way or reduced area 1024/4-way + medium pages 256/4-way |  | confirmed | [arm_cortex_a725_mmu_trm#010](../../uarch_db/sources/vendor_official/arm_cortex_a725_mmu_trm.json) · [原文](https://support.arm.com/documentation/107652/0002/Memory-management/Memory-Management-Unit-components) | L2 count refers to standard small-page array only. Reduced-area and medium arrays listed separately. |
| uop_cache_entries | 0 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#025](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |

## arm_cortex_a75

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 3 | inst/cycle | confirmed | [arm_trm_cortex_a72_a78ae#015](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a72_a78ae#014](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_cortex_a72_a78ae#020](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 2 | ports | confirmed | [arm_trm_cortex_a72_a78ae#019](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.2-A (FP16, DotProd) |  | confirmed | [arm_trm_cortex_a72_a78ae#013](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a72_a78ae#024](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_cortex_a75_mmu_trm#010](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) |  |
| l1d_tlb_entries | 48 | entries | confirmed | [arm_cortex_a75_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a75_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) | IP reference configuration |
| l1d_ways | 16 | ways | confirmed | [arm_cortex_a75_mmu_trm#009](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) |  |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a72_a78ae#023](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | confirmed | [arm_a75_ifetch#001](../../uarch_db/sources/vendor_official/arm_a75_ifetch.json) · [原文](https://support.arm.com/documentation/100403/0200/functional-description/technical-overview/components/instruction-fetch) |  |
| l1i_tlb_entries | 32 | entries | confirmed | [arm_cortex_a75_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a75_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) | IP reference configuration |
| l1i_ways | 4 | ways | confirmed | [arm_a75_ifetch#000](../../uarch_db/sources/vendor_official/arm_a75_ifetch.json) · [原文](https://support.arm.com/documentation/100403/0200/functional-description/technical-overview/components/instruction-fetch) |  |
| l2_cache_typical_kb | 256 | KB | confirmed | [arm_trm_cortex_a72_a78ae#025](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 256–512 KB 8-way private L2 |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a72_a78ae#026](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1024 | entries | confirmed | [arm_cortex_a75_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) | IP reference configuration |
| l2_tlb_medium_entries | 256 | entries | confirmed | [arm_cortex_a75_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) | IP reference configuration |
| l2_tlb_medium_ways | 2 | ways | confirmed | [arm_cortex_a75_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) | IP reference configuration |
| l2_tlb_ways | 4 | ways | confirmed | [arm_cortex_a75_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) | IP reference configuration |
| l2_ways | 8 | ways | confirmed | [arm_cortex_a75_mmu_trm#011](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) |  |
| load_store_ports | 2 Load/Store AGU | ports | confirmed | [arm_trm_cortex_a72_a78ae#022](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| rename_dispatch_width | 6 | uops/cycle | confirmed | [arm_trm_cortex_a72_a78ae#016](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| rob_entries | 128 | entries | estimated | [arm_trm_cortex_a72_a78ae#017](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a72_a78ae#021](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| tlb_layout | Main small-page array + secondary array for larger mappings and walks |  | confirmed | [arm_cortex_a75_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_cortex_a75_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e7de445a3736a0d2e8620a3?token=#page=62) | IP reference configuration |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a72_a78ae#018](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |

## arm_cortex_a76

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| btb_last_entries | 6144 | entries | estimated | [wikichip_a76#006](../../uarch_db/sources/tech_reference/wikichip_a76.json) · [原文](https://chipswiki.org/Enyo) | Fastest reference configuration |
| decode_width | 4 | inst/cycle | confirmed | [arm_trm_cortex_a72_a78ae#031](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a72_a78ae#030](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| fetch_width | 16 B/cycle | bytes/cycle or inst/cycle | estimated | [wikichip_a76#007](../../uarch_db/sources/tech_reference/wikichip_a76.json) · [原文](https://chipswiki.org/Enyo) | Fastest reference configuration |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_cortex_a72_a78ae#036](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 3 | ports | confirmed | [arm_trm_cortex_a72_a78ae#035](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.2-A (DotProd, LRCPC) |  | confirmed | [arm_trm_cortex_a72_a78ae#029](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a72_a78ae#040](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | estimated | [wikichip_a76#004](../../uarch_db/sources/tech_reference/wikichip_a76.json) · [原文](https://chipswiki.org/Enyo) | Fastest reference configuration |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_cortex_a76_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_cortex_a76_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e81c5e8c07f701203ad0a9d#page=62) |  |
| l1d_tlb_entries | 48 | entries | confirmed ⚠ | [arm_cortex_a76_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a76_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e81c5e8c07f701203ad0a9d#page=62) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a76_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a76_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e81c5e8c07f701203ad0a9d#page=62) | IP reference configuration |
| l1d_ways | 4 | ways | confirmed | [arm_cortex_a76_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a76_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e81c5e8c07f701203ad0a9d#page=62) |  |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a72_a78ae#039](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | confirmed | [arm_cortex_a76_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a76_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e81c5e8c07f701203ad0a9d#page=62) |  |
| l1i_tlb_entries | 48 | entries | confirmed | [arm_cortex_a76_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a76_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e81c5e8c07f701203ad0a9d#page=62) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a76_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a76_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e81c5e8c07f701203ad0a9d#page=62) | IP reference configuration |
| l1i_ways | 4 | ways | estimated | [wikichip_a76#000](../../uarch_db/sources/tech_reference/wikichip_a76.json) · [原文](https://chipswiki.org/Enyo) | Fastest reference configuration |
| l2_banks | 2 | banks | estimated | [wikichip_a76#003](../../uarch_db/sources/tech_reference/wikichip_a76.json) · [原文](https://chipswiki.org/Enyo) | Fastest reference configuration |
| l2_cache_typical_kb | 512 | KB | confirmed | [arm_trm_cortex_a72_a78ae#041](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 128–512 KB private L2 |
| l2_latency_cycles | 9 | cycles | estimated | [wikichip_a76#005](../../uarch_db/sources/tech_reference/wikichip_a76.json) · [原文](https://chipswiki.org/Enyo) | Fastest reference configuration |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a72_a78ae#042](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1280 | entries | confirmed | [arm_cortex_a76_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a76_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e81c5e8c07f701203ad0a9d#page=62) | IP reference configuration |
| l2_tlb_ways | 5 | ways | confirmed | [arm_cortex_a76_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a76_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5e81c5e8c07f701203ad0a9d#page=62) | IP reference configuration |
| l2_ways | 8 | ways | estimated | [wikichip_a76#002](../../uarch_db/sources/tech_reference/wikichip_a76.json) · [原文](https://chipswiki.org/Enyo) | Fastest reference configuration |
| ldq_entries | 64 | entries | measured ⚠ | [chips_and_cheese_arm_cores_deep_dives#013](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| load_store_ports | 2 Load/Store AGU | ports | confirmed | [arm_trm_cortex_a72_a78ae#038](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| prf_fp_vec_entries | 128 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#012](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 160 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#011](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [arm_trm_cortex_a72_a78ae#032](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 4 MOPs / 8 uops |
| retire_width | 8 | uops/cycle | confirmed | [arm_trm_cortex_a72_a78ae#033](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| rob_entries | 128 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#010](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a72_a78ae#037](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| stq_entries | 36 | entries | measured ⚠ | [chips_and_cheese_arm_cores_deep_dives#014](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a72_a78ae#034](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |

## arm_cortex_a77

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#002](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| btb_l1_entries | 64 | entries | estimated | [jia_cpu_comparison#000](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| btb_last_entries | 8192 | entries | estimated | [jia_cpu_comparison#001](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| decode_width | 4 | inst/cycle | confirmed | [arm_trm_cortex_a72_a78ae#047](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 4-wide I$ decode / 6-wide MOP$ fetch |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a72_a78ae#046](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_cortex_a72_a78ae#052](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [arm_trm_cortex_a72_a78ae#051](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.2-A |  | confirmed | [arm_trm_cortex_a72_a78ae#045](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a72_a78ae#056](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_cortex_a77_mmu_trm#009](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) |  |
| l1d_tlb_entries | 48 | entries | confirmed ⚠ | [arm_cortex_a77_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a77_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) | IP reference configuration |
| l1d_ways | 4 | ways | confirmed | [arm_cortex_a77_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) |  |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a72_a78ae#055](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | confirmed | [arm_cortex_a77_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) |  |
| l1i_tlb_entries | 48 | entries | confirmed | [arm_cortex_a77_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a77_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) | IP reference configuration |
| l1i_ways | 4 | ways | confirmed | [arm_cortex_a77_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) |  |
| l2_cache_typical_kb | 512 | KB | confirmed | [arm_trm_cortex_a72_a78ae#057](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 128–512 KB 8-way inclusive private L2 |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a72_a78ae#058](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1280 | entries | confirmed ⚠ | [arm_cortex_a77_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) | IP reference configuration |
| l2_tlb_ways | 5 | ways | confirmed | [arm_cortex_a77_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a77_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64ac62b4df6cd61d528c60a0#page=46) | IP reference configuration |
| load_store_ports | 2 Load/Store AGU | ports | confirmed | [arm_trm_cortex_a72_a78ae#054](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| rename_dispatch_width | 6 | uops/cycle | confirmed | [arm_trm_cortex_a72_a78ae#049](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 6 MOPs / up to 12 uops |
| rob_entries | 160 | entries | confirmed | [arm_trm_cortex_a72_a78ae#050](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a72_a78ae#053](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 1536 | entries | confirmed | [arm_trm_cortex_a72_a78ae#048](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |

## arm_cortex_a78

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_arm_core_evolution#034](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 4 | inst/cycle | confirmed | [arm_trm_cortex_a72_a78ae#063](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 4-wide I$ decode / 6-wide MOP$ |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a72_a78ae#062](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_cortex_a72_a78ae#068](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [arm_trm_cortex_a72_a78ae#067](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.2-A (A78AE: ASIL D Split-Lock + SEC-DED ECC) |  | confirmed | [arm_trm_cortex_a72_a78ae#061](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 13 | pipelines | estimated | [jia_arm_core_evolution#035](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1_options | 32 or 64 KiB each |  | estimated | [jia_arm_core_evolution#033](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a72_a78ae#072](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#030](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 32 | entries | confirmed | [arm_cortex_a78_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_a78_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f159b6720b7cf4bc5247448#page=66) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_a78_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_a78_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f159b6720b7cf4bc5247448#page=66) | IP reference configuration |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#028](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a72_a78ae#071](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 32/64 KB 4-way |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#029](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 32 | entries | confirmed | [arm_cortex_a78_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_a78_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f159b6720b7cf4bc5247448#page=66) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_a78_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_a78_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f159b6720b7cf4bc5247448#page=66) | IP reference configuration |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#027](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 512 | KB | confirmed | [arm_trm_cortex_a72_a78ae#073](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 256–512 KB 8-way private L2 |
| l2_options | 256/512 KiB |  | estimated | [jia_arm_core_evolution#031](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a72_a78ae#074](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1024 | entries | confirmed | [arm_cortex_a78_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_a78_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f159b6720b7cf4bc5247448#page=66) | IP reference configuration |
| l2_tlb_ways | 4 | ways | confirmed | [arm_cortex_a78_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_a78_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f159b6720b7cf4bc5247448#page=66) | IP reference configuration |
| l2_ways | 8 | ways | estimated | [jia_arm_core_evolution#032](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| ldq_entries | 68 | entries | estimated | [isaref_arm_cortex_a78#003](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a78.json) · [原文](https://isaref.com/chip/arm-cortex-a78) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| load_store_ports | 3 AGU (2 LS + 1 LD) + 2 SD | ports | confirmed | [arm_trm_cortex_a72_a78ae#070](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 1 LD + 2 SD |  | estimated | [jia_arm_core_evolution#036](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| prf_fp_vec_entries | 128 | entries | estimated | [isaref_arm_cortex_a78#002](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a78.json) · [原文](https://isaref.com/chip/arm-cortex-a78) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| prf_int_entries | 128 | entries | estimated | [isaref_arm_cortex_a78#001](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a78.json) · [原文](https://isaref.com/chip/arm-cortex-a78) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rename_dispatch_width | 6 | uops/cycle | confirmed | [arm_trm_cortex_a72_a78ae#065](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 | 6 MOPs / 12 uops |
| retire_width | 6 | uops/cycle | estimated | [isaref_arm_cortex_a78#000](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a78.json) · [原文](https://isaref.com/chip/arm-cortex-a78) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| rob_entries | 160 | entries | confirmed | [arm_trm_cortex_a72_a78ae#066](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a72_a78ae#069](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |
| stq_entries | 48 | entries | estimated | [isaref_arm_cortex_a78#004](../../uarch_db/sources/tech_reference/isaref_arm_cortex_a78.json) · [原文](https://isaref.com/chip/arm-cortex-a78) | Model estimate only. No independent capacity test. May include sibling-core assumptions. Do not equate queue or ROB counting conventions. |
| uop_cache_entries | 1536 | entries | confirmed | [arm_trm_cortex_a72_a78ae#064](../../uarch_db/sources/vendor_official/arm_trm_cortex_a72_a78ae.json) · 舊轉址或本機檔 |  |

## arm_cortex_r5f

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 2 | inst/cycle | confirmed | [xilinx_versal_ds950_am009#002](../../uarch_db/sources/vendor_official/xilinx_versal_ds950_am009.json) · 舊轉址或本機檔 |  |
| execution_model | In-Order (Dual-Issue Real-Time) |  | confirmed | [xilinx_versal_ds950_am009#001](../../uarch_db/sources/vendor_official/xilinx_versal_ds950_am009.json) · 舊轉址或本機檔 |  |
| isa | ARMv7-R (Real-Time + VFPv3-D16) |  | confirmed | [xilinx_versal_ds950_am009#000](../../uarch_db/sources/vendor_official/xilinx_versal_ds950_am009.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [versal_am011_rpu#003](../../uarch_db/sources/vendor_official/versal_am011_rpu.json) · [原文](https://docs.amd.com/r/en-US/am011-versal-acap-trm/Features?contentId=CoWugVKy_tHj2t~xwSnJBQ) | Versal AI Core implementation |
| l1i_cache_kb | 32 | KB | confirmed | [versal_am011_rpu#002](../../uarch_db/sources/vendor_official/versal_am011_rpu.json) · [原文](https://docs.amd.com/r/en-US/am011-versal-acap-trm/Features?contentId=CoWugVKy_tHj2t~xwSnJBQ) | Versal AI Core implementation |
| memory_protection | Armv7-R MPU (no translation TLB) |  | confirmed | [versal_am011_rpu#000](../../uarch_db/sources/vendor_official/versal_am011_rpu.json) · [原文](https://docs.amd.com/r/en-US/am011-versal-acap-trm/Features?contentId=CoWugVKy_tHj2t~xwSnJBQ) | Versal AI Core implementation |
| pipeline_depth | 8 | stages | confirmed | [xilinx_versal_ds950_am009#005](../../uarch_db/sources/vendor_official/xilinx_versal_ds950_am009.json) · 舊轉址或本機檔 |  |
| tcm_kib | 128 | KiB | confirmed | [versal_am011_rpu#001](../../uarch_db/sources/vendor_official/versal_am011_rpu.json) · [原文](https://docs.amd.com/r/en-US/am011-versal-acap-trm/Features?contentId=CoWugVKy_tHj2t~xwSnJBQ) | Versal AI Core implementation |

## arm_cortex_x1

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_arm_core_evolution#101](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| btb_l1_entries | 96 | entries | estimated | [jia_cpu_comparison#004](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| btb_last_entries | 8192 | entries | estimated | [jia_cpu_comparison#005](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| decode_width | 5 | inst/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#050](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 5-wide I$ / 8-wide MOP$ |
| dispatch_mops | 8 | MOP/cycle | estimated | [jia_arm_core_evolution#103](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 16 | uop/cycle | estimated | [jia_arm_core_evolution#104](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#049](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | confirmed | [arm_trm_cortex_a710_a725_x1_x925#055](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#054](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.2-A |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#048](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 15 | pipelines | estimated | [jia_arm_core_evolution#102](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1_options | 64 KiB I / 64 KiB D |  | estimated | [jia_arm_core_evolution#100](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#059](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#097](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 40 | entries | confirmed | [arm_cortex_x1_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_x1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f15a3b220b7cf4bc524795b#page=64) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_x1_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_x1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f15a3b220b7cf4bc524795b#page=64) | IP reference configuration |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#095](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#058](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#096](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 48 | entries | confirmed | [arm_cortex_x1_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_x1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f15a3b220b7cf4bc524795b#page=64) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_x1_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_x1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f15a3b220b7cf4bc524795b#page=64) | IP reference configuration |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#094](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 1024 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#060](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_options | 512/1024 KiB |  | estimated | [jia_arm_core_evolution#098](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#061](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [arm_cortex_x1_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_x1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f15a3b220b7cf4bc524795b#page=64) | IP reference configuration |
| l2_tlb_ways | 8 | ways | confirmed | [arm_cortex_x1_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_x1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/5f15a3b220b7cf4bc524795b#page=64) | IP reference configuration |
| l2_ways | 8 | ways | estimated | [jia_arm_core_evolution#099](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| load_store_ports | 3 AGU (2 LS + 1 LD) + 2 SD | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#057](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 1 LD + 2 SD |  | estimated | [jia_arm_core_evolution#105](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| ras_entries | 16 | entries | estimated | [jia_cpu_comparison#003](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#052](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 8 MOPs / 16 uops |
| rob_entries | 224 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#053](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a710_a725_x1_x925#056](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 3072 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#051](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |

## arm_cortex_x2

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_arm_core_evolution#113](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 5 | inst/cycle | measured | [chips_and_cheese_arm_cores_deep_dives#038](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 5-wide I$ / 8-wide MOP$ |
| dispatch_mops | 8 | MOP/cycle | estimated | [jia_arm_core_evolution#115](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 16 | uop/cycle | estimated | [jia_arm_core_evolution#116](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [chips_and_cheese_arm_cores_deep_dives#037](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | measured | [chips_and_cheese_arm_cores_deep_dives#048](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | measured | [chips_and_cheese_arm_cores_deep_dives#047](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| isa | Armv9.0-A (AArch64-only) + SVE2 (128-bit) |  | confirmed | [chips_and_cheese_arm_cores_deep_dives#036](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 15 | pipelines | estimated | [jia_arm_core_evolution#114](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1_options | 64 KiB I / 64 KiB D |  | estimated | [jia_arm_core_evolution#112](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [chips_and_cheese_arm_cores_deep_dives#052](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | measured | [chips_and_cheese_arm_cores_deep_dives#053](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#109](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 48 | entries | confirmed | [arm_cortex_x2_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_x2_mmu_trm.json) · [原文](https://www.scribd.com/document/804978531/arm-cortex-x2-trm-101803-0200-06-en) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_x2_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_x2_mmu_trm.json) · [原文](https://www.scribd.com/document/804978531/arm-cortex-x2-trm-101803-0200-06-en) | IP reference configuration |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#107](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [chips_and_cheese_arm_cores_deep_dives#051](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#108](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 48 | entries | confirmed | [arm_cortex_x2_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_x2_mmu_trm.json) · [原文](https://www.scribd.com/document/804978531/arm-cortex-x2-trm-101803-0200-06-en) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_x2_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_x2_mmu_trm.json) · [原文](https://www.scribd.com/document/804978531/arm-cortex-x2-trm-101803-0200-06-en) | IP reference configuration |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#106](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 1024 | KB | confirmed | [chips_and_cheese_arm_cores_deep_dives#054](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 512 KB–1 MB inclusive private L2 |
| l2_options | 512/1024 KiB |  | estimated | [jia_arm_core_evolution#110](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [chips_and_cheese_arm_cores_deep_dives#055](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [arm_cortex_x2_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_x2_mmu_trm.json) · [原文](https://www.scribd.com/document/804978531/arm-cortex-x2-trm-101803-0200-06-en) | IP reference configuration |
| l2_tlb_ways | 8 | ways | confirmed | [arm_cortex_x2_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_x2_mmu_trm.json) · [原文](https://www.scribd.com/document/804978531/arm-cortex-x2-trm-101803-0200-06-en) | IP reference configuration |
| l2_ways | 8 | ways | estimated | [jia_arm_core_evolution#111](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| ldq_entries | 136 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#045](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 136–174 LDQ |
| load_store_ports | 3 AGU (3 LD / 2 ST) + 2 SD | ports | measured | [chips_and_cheese_arm_cores_deep_dives#050](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 1 LD + 2 SD |  | estimated | [jia_arm_core_evolution#117](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| prf_fp_vec_entries | 156 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#044](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 213 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#043](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| ras_entries | 16 | entries | estimated | [jia_cpu_comparison#007](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| rename_dispatch_width | 8 | uops/cycle | measured | [chips_and_cheese_arm_cores_deep_dives#040](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 8 MOPs / 16 uops |
| rob_entries | 288 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#041](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| scheduler_int_entries | 96 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#042](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 4x24 Int IQ |
| simd_width_bits | 128 | bits | confirmed | [chips_and_cheese_arm_cores_deep_dives#049](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |
| stq_entries | 64 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#046](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 64–72 STQ |
| uop_cache_entries | 3072 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#039](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 |  |

## arm_cortex_x3

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_penalty | 11 I-cache / 9 MOP cache |  | estimated | [jia_arm_core_evolution#133](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| branch_pipes | 2 | pipes | estimated | [jia_arm_core_evolution#128](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 6 | inst/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#064](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 6-wide I$ / 8-wide MOP$ |
| dispatch_mops | 8 | MOP/cycle | estimated | [jia_arm_core_evolution#130](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 16 | uop/cycle | estimated | [jia_arm_core_evolution#131](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#063](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | confirmed | [arm_trm_cortex_a710_a725_x1_x925#069](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 6 | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#068](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| isa | Armv9.0-A (AArch64-only) + SVE2 (128-bit) |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#062](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 17 | pipelines | estimated | [jia_arm_core_evolution#129](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1_options | 64 KiB I / 64 KiB D |  | estimated | [jia_arm_core_evolution#125](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#073](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | confirmed | [arm_cortex_x3_mmu_trm#010](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) |  |
| l1d_policy | VIPT (PIPT behavior), RRIP |  | estimated | [jia_arm_core_evolution#127](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 48 | entries | confirmed | [arm_cortex_x3_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_x3_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) | IP reference configuration |
| l1d_ways | 4 | ways | confirmed | [arm_cortex_x3_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) |  |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#072](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | confirmed | [arm_cortex_x3_mmu_trm#009](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) |  |
| l1i_policy | VIPT (PIPT behavior), PLRU |  | estimated | [jia_arm_core_evolution#126](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 48 | entries | confirmed | [arm_cortex_x3_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_x3_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) | IP reference configuration |
| l1i_ways | 4 | ways | confirmed | [arm_cortex_x3_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) |  |
| l2_banks | 4 | banks | estimated | [jia_arm_core_evolution#124](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 1024 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#074](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_options | 512/1024 KiB |  | estimated | [jia_arm_core_evolution#122](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#075](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [arm_cortex_x3_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) | IP reference configuration |
| l2_tlb_ways | 8 | ways | confirmed | [arm_cortex_x3_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) | IP reference configuration |
| l2_ways | 8 | ways | confirmed | [arm_cortex_x3_mmu_trm#011](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) |  |
| load_store_ports | 3 AGU (2 LS + 1 LD) + 2 SD | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#071](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 1 LD + 2 SD |  | estimated | [jia_arm_core_evolution#132](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| ras_entries | 32 | entries | estimated | [jia_cpu_comparison#009](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#066](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 8 MOPs / 16 uops |
| rob_entries | 320 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#067](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a710_a725_x1_x925#070](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| tlb_layout | I: 4/16/64 KiB, 2 MiB. D also 512 MiB. Unified I+D L2. |  | confirmed | [arm_cortex_x3_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_x3_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/62bb289431ea212bb6625392#page=52) | IP reference configuration |
| uop_cache_entries | 1536 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#065](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |

## arm_cortex_x4

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_penalty | 10 |  | estimated | [jia_arm_core_evolution#149](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| branch_pipes | 3 | pipes | estimated | [jia_arm_core_evolution#144](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 10 | inst/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#080](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| dispatch_mops | 10 | MOP/cycle | estimated | [jia_arm_core_evolution#146](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 20 | uop/cycle | estimated | [jia_arm_core_evolution#147](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#079](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | confirmed | [arm_trm_cortex_a710_a725_x1_x925#086](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 8 | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#085](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| isa | Armv9.2-A (AArch64-only) + SVE2 (128-bit) |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#078](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| issue_pipelines | 21 | pipelines | estimated | [jia_arm_core_evolution#145](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1_options | 64 KiB I / 64 KiB D |  | estimated | [jia_arm_core_evolution#141](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#090](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#137](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_policy | VIPT (PIPT behavior), RRIP |  | estimated | [jia_arm_core_evolution#143](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 96 | entries | confirmed | [arm_cortex_x4_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_x4_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/67804d2f3f2a9a07789e1cf0#page=55) | TRM Issue 06, p.55. Issue 04 lists a different ITLB size. |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_x4_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_x4_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/67804d2f3f2a9a07789e1cf0#page=55) | TRM Issue 06, p.55. Issue 04 lists a different ITLB size. |
| l1d_ways | 4 | ways | confirmed | [arm_cortex_x4_mmu_trm#008](../../uarch_db/sources/vendor_official/arm_cortex_x4_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/67804d2f3f2a9a07789e1cf0#page=55) |  |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#089](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#136](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_policy | VIPT (PIPT behavior), PLRU |  | estimated | [jia_arm_core_evolution#142](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 48 | entries | confirmed ⚠ | [arm_cortex_x4_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_x4_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/67804d2f3f2a9a07789e1cf0#page=55) | TRM Issue 06, p.55. Issue 04 lists a different ITLB size. |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_x4_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_x4_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/67804d2f3f2a9a07789e1cf0#page=55) | TRM Issue 06, p.55. Issue 04 lists a different ITLB size. |
| l1i_ways | 4 | ways | confirmed | [arm_cortex_x4_mmu_trm#007](../../uarch_db/sources/vendor_official/arm_cortex_x4_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/67804d2f3f2a9a07789e1cf0#page=55) |  |
| l2_banks | 4 | banks | estimated | [jia_arm_core_evolution#140](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 1024 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#091](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 512 KB–2 MB 8-way private L2 |
| l2_options | 512–2048 KiB |  | estimated | [jia_arm_core_evolution#138](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#092](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [arm_cortex_x4_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_x4_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/67804d2f3f2a9a07789e1cf0#page=55) | TRM Issue 06, p.55. Issue 04 lists a different ITLB size. |
| l2_tlb_ways | 8 | ways | confirmed | [arm_cortex_x4_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_x4_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/67804d2f3f2a9a07789e1cf0#page=55) | TRM Issue 06, p.55. Issue 04 lists a different ITLB size. |
| l2_ways | 8 | ways | estimated | [jia_arm_core_evolution#139](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| load_store_ports | 6 LS ports (1 LS + 1 STa + 2 LD + 2 SD) | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#088](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| lsu_topology | 1 LS + 2 LD + 1 STA + 2 SD |  | estimated | [jia_arm_core_evolution#148](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| ras_entries | 32 | entries | estimated | [jia_cpu_comparison#011](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| rename_dispatch_width | 10 | uops/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#082](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 10 MOPs / 20 uops |
| retire_width | 8 | uops/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#084](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| rob_entries | 384 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#083](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 384 ROB entries (384x2 = 768 fused-uop window in SOG) |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a710_a725_x1_x925#087](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| tlb_layout | I: 4/16/64 KiB, 2 MiB. D also 512 MiB. Unified I+D L2. |  | confirmed | [arm_cortex_x4_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_x4_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/67804d2f3f2a9a07789e1cf0#page=55) | TRM Issue 06, p.55. Issue 04 lists a different ITLB size. |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#081](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |

## arm_cortex_x925

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 3 | pipes | estimated | [jia_arm_core_evolution#159](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 10 | inst/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#097](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#096](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 6 | pipes | confirmed | [arm_trm_cortex_a710_a725_x1_x925#102](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 8 | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#101](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| isa | Armv9.2-A (AArch64-only) + SVE2 (128-bit) |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#095](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1_options | 64 KiB I / 64 KiB D |  | estimated | [jia_arm_core_evolution#156](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#106](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | confirmed | [arm_trm_cortex_a710_a725_x1_x925#107](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#153](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_policy | VIPT (PIPT behavior), RRIP |  | estimated | [jia_arm_core_evolution#158](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_tlb_entries | 96 | entries | confirmed | [arm_cortex_x925_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_cortex_x925_mmu_trm.json) · [原文](https://support.arm.com/documentation/102807/0001/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_cortex_x925_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_cortex_x925_mmu_trm.json) · [原文](https://support.arm.com/documentation/102807/0001/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#151](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#105](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#152](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_policy | VIPT (PIPT behavior), PLRU |  | estimated | [jia_arm_core_evolution#157](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_tlb_entries | 128 | entries | confirmed | [arm_cortex_x925_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_cortex_x925_mmu_trm.json) · [原文](https://support.arm.com/documentation/102807/0001/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_cortex_x925_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_cortex_x925_mmu_trm.json) · [原文](https://support.arm.com/documentation/102807/0001/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#150](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_banks | 4 | banks | estimated | [jia_arm_core_evolution#155](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 2048 | KB | confirmed | [arm_trm_cortex_a710_a725_x1_x925#108](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 2 MB (8w) or 3 MB (12w) private L2 |
| l2_options | 2048/3072 KiB (8/12-way respectively) |  | estimated | [jia_arm_core_evolution#154](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_trm_cortex_a710_a725_x1_x925#109](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [arm_cortex_x925_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_cortex_x925_mmu_trm.json) · [原文](https://support.arm.com/documentation/102807/0001/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l2_tlb_ways | 8 | ways | confirmed | [arm_cortex_x925_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_cortex_x925_mmu_trm.json) · [原文](https://support.arm.com/documentation/102807/0001/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| load_store_ports | 4 Load pipes (6 LS total) | ports | confirmed | [arm_trm_cortex_a710_a725_x1_x925#104](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS + 2 LD + 2 SD |  | estimated | [jia_arm_core_evolution#160](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| ras_entries | 32 | entries | estimated | [jia_cpu_comparison#013](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| rename_dispatch_width | 10 | uops/cycle | confirmed | [arm_trm_cortex_a710_a725_x1_x925#099](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 10 MOPs / 20 uops |
| rob_entries | 768 | entries | confirmed ⚠ | [arm_trm_cortex_a710_a725_x1_x925#100](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 | 2x X4 (~756–768 ROB window per Arm TCS24; ~525 practical active est.) |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_cortex_a710_a725_x1_x925#103](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |
| tlb_layout | I: 4/16/64 KiB, 2 MiB. D also 512 MiB. Unified I+D L2. |  | confirmed | [arm_cortex_x925_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_cortex_x925_mmu_trm.json) · [原文](https://support.arm.com/documentation/102807/0001/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_cortex_a710_a725_x1_x925#098](../../uarch_db/sources/vendor_official/arm_trm_cortex_a710_a725_x1_x925.json) · 舊轉址或本機檔 |  |

## arm_neoverse_n1

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_penalty | 11 minimum |  | estimated | [jia_arm_core_evolution#219](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| branch_pipes | 1 | pipes | estimated | [jia_arm_core_evolution#215](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| decode_width | 4 | inst/cycle | confirmed | [arm_trm_neoverse_n1_v3ae#002](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| dispatch_mops | 4 | MOP/cycle | estimated | [jia_arm_core_evolution#216](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| dispatch_uops | 8 | uop/cycle | estimated | [jia_arm_core_evolution#217](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_neoverse_n1_v3ae#001](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| fetch_queue_entries | 12 | entries | estimated | [jia_arm_core_evolution#220](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| fetch_width | 4 inst/cycle | bytes/cycle or inst/cycle | estimated | [jia_arm_core_evolution#221](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| fp_vec_pipes | 2 | pipes | confirmed | [arm_trm_neoverse_n1_v3ae#008](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 3 | ports | confirmed | [arm_trm_neoverse_n1_v3ae#007](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.2-A (48-bit PA, coherent I$) |  | confirmed | [arm_trm_neoverse_n1_v3ae#000](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l1_options | 64 KiB I / 64 KiB D |  | estimated | [jia_arm_core_evolution#214](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_neoverse_n1_v3ae#012](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | confirmed | [arm_trm_neoverse_n1_v3ae#013](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l1d_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#211](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1d_read_peak | 32 | B/cycle | estimated | [jia_arm_core_evolution#223](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1d_tlb_entries | 48 | entries | confirmed | [arm_neoverse_n1_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_neoverse_n1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64b1250ddf6cd61d528c6c65#page=46) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_neoverse_n1_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_neoverse_n1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64b1250ddf6cd61d528c6c65#page=46) | IP reference configuration |
| l1d_ways | 4 | ways | estimated | [jia_arm_core_evolution#209](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_neoverse_n1_v3ae#011](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l1i_line_bytes | 64 | bytes | estimated | [jia_arm_core_evolution#210](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l1i_refills | 8 | requests | estimated | [jia_arm_core_evolution#222](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| l1i_tlb_entries | 48 | entries | confirmed | [arm_neoverse_n1_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_neoverse_n1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64b1250ddf6cd61d528c6c65#page=46) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_neoverse_n1_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_neoverse_n1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64b1250ddf6cd61d528c6c65#page=46) | IP reference configuration |
| l1i_ways | 4 | ways | estimated | [jia_arm_core_evolution#208](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_cache_typical_kb | 1024 | KB | confirmed | [arm_trm_neoverse_n1_v3ae#014](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 | 256 KB–1 MB 8-way private L2 (9/11 cyc) |
| l2_options | 256/512/1024 KiB |  | estimated | [jia_arm_core_evolution#212](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| l2_sharing | private |  | confirmed | [arm_trm_neoverse_n1_v3ae#015](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 1280 | entries | confirmed | [arm_neoverse_n1_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_neoverse_n1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64b1250ddf6cd61d528c6c65#page=46) | IP reference configuration |
| l2_tlb_ways | 5 | ways | confirmed | [arm_neoverse_n1_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_neoverse_n1_mmu_trm.json) · [原文](https://documentation-service.arm.com/static/64b1250ddf6cd61d528c6c65#page=46) | IP reference configuration |
| l2_ways | 8 | ways | estimated | [jia_arm_core_evolution#213](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | IP options, not confirmation of SoC implementation |
| load_store_ports | 2 Load/Store AGU (128b) | ports | confirmed | [arm_trm_neoverse_n1_v3ae#010](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| lsu_topology | 2 LS |  | estimated | [jia_arm_core_evolution#218](../../uarch_db/sources/tech_reference/jia_arm_core_evolution.json) · [原文](https://jia.je/hardware/2025/09/10/arm-core-development/) | MOP and uop limits are independent upper bounds |
| pipeline_depth | 11–13 | stages | confirmed | [arm_trm_neoverse_n1_v3ae#018](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 120 | entries | measured | [chips_and_cheese_arm_cores_deep_dives#015](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_arm_cores_deep_dives.json) · 舊轉址或本機檔 | 120 write-tracked speculative Int PRF |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [arm_trm_neoverse_n1_v3ae#004](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 | 4 MOPs / 8 uops |
| retire_width | 8 | uops/cycle | confirmed | [arm_trm_neoverse_n1_v3ae#006](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| rob_entries | 128 | entries | confirmed | [arm_trm_neoverse_n1_v3ae#005](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_neoverse_n1_v3ae#009](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_neoverse_n1_v3ae#003](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |

## arm_neoverse_v3ae

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 10 | inst/cycle | confirmed | [arm_trm_neoverse_n1_v3ae#021](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [arm_trm_neoverse_n1_v3ae#020](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | confirmed | [arm_trm_neoverse_n1_v3ae#027](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 8 | ports | confirmed | [arm_trm_neoverse_n1_v3ae#026](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| isa | Armv9.2-A + CCA + SVE2 (128-bit) + ISO 26262 Safety |  | confirmed | [arm_trm_neoverse_n1_v3ae#019](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 64 | KB | confirmed | [arm_trm_neoverse_n1_v3ae#031](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | confirmed | [arm_trm_neoverse_n1_v3ae#032](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l1d_tlb_entries | 96 | entries | confirmed | [arm_neoverse_v3ae_mmu_trm#001](../../uarch_db/sources/vendor_official/arm_neoverse_v3ae_mmu_trm.json) · [原文](https://support.arm.com/documentation/101595/latest/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l1d_tlb_ways | FA | ways | confirmed | [arm_neoverse_v3ae_mmu_trm#004](../../uarch_db/sources/vendor_official/arm_neoverse_v3ae_mmu_trm.json) · [原文](https://support.arm.com/documentation/101595/latest/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l1i_cache_kb | 64 | KB | confirmed | [arm_trm_neoverse_n1_v3ae#030](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l1i_tlb_entries | 128 | entries | confirmed | [arm_neoverse_v3ae_mmu_trm#000](../../uarch_db/sources/vendor_official/arm_neoverse_v3ae_mmu_trm.json) · [原文](https://support.arm.com/documentation/101595/latest/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l1i_tlb_ways | FA | ways | confirmed | [arm_neoverse_v3ae_mmu_trm#003](../../uarch_db/sources/vendor_official/arm_neoverse_v3ae_mmu_trm.json) · [原文](https://support.arm.com/documentation/101595/latest/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l2_cache_typical_kb | 1024 | KB | confirmed | [arm_trm_neoverse_n1_v3ae#033](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 | 1 MB on NVIDIA Thor; 2–3 MB standard server V3 (10/12 cyc) |
| l2_sharing | private |  | confirmed | [arm_trm_neoverse_n1_v3ae#034](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [arm_neoverse_v3ae_mmu_trm#002](../../uarch_db/sources/vendor_official/arm_neoverse_v3ae_mmu_trm.json) · [原文](https://support.arm.com/documentation/101595/latest/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| l2_tlb_ways | 8 | ways | confirmed | [arm_neoverse_v3ae_mmu_trm#005](../../uarch_db/sources/vendor_official/arm_neoverse_v3ae_mmu_trm.json) · [原文](https://support.arm.com/documentation/101595/latest/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| load_store_ports | 6 LS ports (1 LS + 1 STa + 2 LD + 2 SD) | ports | confirmed | [arm_trm_neoverse_n1_v3ae#029](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| rename_dispatch_width | 10 | uops/cycle | confirmed | [arm_trm_neoverse_n1_v3ae#023](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 | 10 MOPs / 20 uops |
| retire_width | 8 | uops/cycle | confirmed | [arm_trm_neoverse_n1_v3ae#025](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| rob_entries | 384 | entries | confirmed | [arm_trm_neoverse_n1_v3ae#024](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 | 384+ entries (X4 lineage) |
| simd_width_bits | 128 | bits | confirmed | [arm_trm_neoverse_n1_v3ae#028](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |
| tlb_layout | I: 4/16/64 KiB, 2 MiB. D also 512 MiB. Unified I+D L2. |  | confirmed | [arm_neoverse_v3ae_mmu_trm#006](../../uarch_db/sources/vendor_official/arm_neoverse_v3ae_mmu_trm.json) · [原文](https://support.arm.com/documentation/101595/latest/Memory-management/Memory-Management-Unit-components) | IP reference configuration |
| uop_cache_entries | 0 | entries | confirmed | [arm_trm_neoverse_n1_v3ae#022](../../uarch_db/sources/vendor_official/arm_trm_neoverse_n1_v3ae.json) · 舊轉址或本機檔 |  |

## intel_crestmont

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#036](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | Page-size coverage not specified. Do not sum CPUID subleaves. |
| btb_l1_entries | 1024 | entries | measured | [cc_skymont_memory#009](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| btb_last_entries | 6144 | entries | measured | [cc_skymont_memory#010](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| decode_topology | 2x3-wide clustered |  | confirmed | [chips_and_cheese_intel_crestmont#003](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| decode_width | 6 | inst/cycle | measured | [chips_and_cheese_intel_crestmont#002](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (No SMT) |  | confirmed | [chips_and_cheese_intel_crestmont#001](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | confirmed | [chips_and_cheese_intel_crestmont#014](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 4 | ports | confirmed | [chips_and_cheese_intel_crestmont#013](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| isa | x86-64 AVX2, AVX-VNNI |  | confirmed | [chips_and_cheese_intel_crestmont#000](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [chips_and_cheese_intel_crestmont#018](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 3 | cycles | measured | [cc_skymont_memory#015](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| l1d_tlb_entries | 48 | entries | measured | [cc_crestmont_memory#000](../../uarch_db/sources/microbenchmark_re/cc_crestmont_memory.json) · [原文](https://chipsandcheese.com/p/meteor-lakes-e-cores-crestmont-makes-incremental-progress) | Meteor Lake compute-tile sample. LP-E not independently measured. |
| l1d_tlb_ways | FA | ways | measured | [cc_crestmont_memory#001](../../uarch_db/sources/microbenchmark_re/cc_crestmont_memory.json) · [原文](https://chipsandcheese.com/p/meteor-lakes-e-cores-crestmont-makes-incremental-progress) | Meteor Lake compute-tile sample. LP-E not independently measured. |
| l1i_cache_kb | 64 | KB | confirmed | [chips_and_cheese_intel_crestmont#017](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| l1i_tlb_entries | 64 | entries | estimated | [jia_cpu_comparison#034](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | Page-size coverage not specified. Do not sum CPUID subleaves. |
| l1i_ways | 8 | ways | estimated | [jia_cpu_comparison#035](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | Page-size coverage not specified. Do not sum CPUID subleaves. |
| l2_cache_typical_kb | 2048 | KB | confirmed | [chips_and_cheese_intel_crestmont#019](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| l2_latency_cycles | 20 | cycles | measured | [cc_skymont_memory#016](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| l2_sharing | shared_cluster |  | confirmed | [chips_and_cheese_intel_crestmont#020](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 3072 | entries | measured | [cc_crestmont_memory#002](../../uarch_db/sources/microbenchmark_re/cc_crestmont_memory.json) · [原文](https://chipsandcheese.com/p/meteor-lakes-e-cores-crestmont-makes-incremental-progress) | Meteor Lake compute-tile sample. LP-E not independently measured. |
| l2_tlb_hit_penalty | 9 | cycles | measured | [cc_skymont_memory#014](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| ldq_entries | 80 | entries | measured | [chips_and_cheese_intel_crestmont#011](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| load_store_ports | 2 Load + 2 Store (128b) | ports | measured | [chips_and_cheese_intel_crestmont#016](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| prf_fp_vec_entries | 207 | entries | measured | [chips_and_cheese_intel_crestmont#010](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 214 | entries | measured | [chips_and_cheese_intel_crestmont#009](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| ras_entries | 128 | entries | measured | [cc_skymont_memory#011](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| rename_dispatch_width | 6 | uops/cycle | measured | [chips_and_cheese_intel_crestmont#005](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| retire_width | 8 | uops/cycle | confirmed | [chips_and_cheese_intel_crestmont#007](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| rob_entries | 256 | entries | measured | [chips_and_cheese_intel_crestmont#006](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| scheduler_fp_entries | 38 | entries | measured | [chips_and_cheese_intel_crestmont#008](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 | 38 FP math (+22 FP store) |
| simd_width_bits | 128 | bits | confirmed | [chips_and_cheese_intel_crestmont#015](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 | 128-bit native (256b AVX2 splits into 2x128b uops) |
| stq_entries | 48 | entries | measured | [chips_and_cheese_intel_crestmont#012](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 0 | entries | confirmed | [chips_and_cheese_intel_crestmont#004](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_crestmont.json) · 舊轉址或本機檔 |  |

## intel_lion_cove

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 3 | pipes | estimated | [jia_cpu_comparison#040](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | Page-size coverage not specified. Do not sum CPUID subleaves. |
| decode_width | 8 | inst/cycle | confirmed | [chips_and_cheese_intel_lion_cove#002](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (No SMT) |  | confirmed | [chips_and_cheese_intel_lion_cove#001](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | confirmed | [chips_and_cheese_intel_lion_cove#013](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 6 | ports | confirmed | [chips_and_cheese_intel_lion_cove#012](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | 18 total execution ports (6 Int ALU, 3 Branch, 3 Shift, 3 Mul) |
| isa | x86-64 AVX2, AVX-VNNI-INT8/16, AVX-IFMA, AVX-NE-CONVERT, SHA512 (client AVX-512 disabled) |  | confirmed | [chips_and_cheese_intel_lion_cove#000](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| l1_5d_cache_kb | 192 | KB | estimated | [x86_lion_cove_memory#002](../../uarch_db/sources/tech_reference/x86_lion_cove_memory.json) · [原文](https://x86-64.net/optimize/lion-cove/) | Closest 48 KiB is L0D in Intel terminology, 192 KiB is L1D. Existing dataset labels closest level L1D. |
| l1_5d_latency_cycles | 9 | cycles | estimated | [x86_lion_cove_memory#003](../../uarch_db/sources/tech_reference/x86_lion_cove_memory.json) · [原文](https://x86-64.net/optimize/lion-cove/) | Closest 48 KiB is L0D in Intel terminology, 192 KiB is L1D. Existing dataset labels closest level L1D. |
| l1d_cache_kb | 48 | KB | measured | [chips_and_cheese_intel_lion_cove#017](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | 48 KB L0D (4c) + 192 KB 12-way L1D mid-level (9c) |
| l1d_latency_cycles | 4 | cycles | measured | [chips_and_cheese_intel_lion_cove#018](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | 4 cycles L0D; 9 cycles 192 KB L1D |
| l1d_tlb_entries | 128 | entries | measured | [chips_and_cheese_intel_lion_cove#021](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| l1i_cache_kb | 64 | KB | confirmed | [chips_and_cheese_intel_lion_cove#016](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 3072 | KB | confirmed | [chips_and_cheese_intel_lion_cove#019](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | 3 MB Arrow Lake-S / 2.5 MB Lunar Lake (~17 cyc) |
| l2_latency_cycles | 17 | cycles | estimated | [x86_lion_cove_memory#004](../../uarch_db/sources/tech_reference/x86_lion_cove_memory.json) · [原文](https://x86-64.net/optimize/lion-cove/) | Closest 48 KiB is L0D in Intel terminology, 192 KiB is L1D. Existing dataset labels closest level L1D. |
| l2_options | 2560 or 3072 KiB |  | estimated | [x86_lion_cove_memory#005](../../uarch_db/sources/tech_reference/x86_lion_cove_memory.json) · [原文](https://x86-64.net/optimize/lion-cove/) | Closest 48 KiB is L0D in Intel terminology, 192 KiB is L1D. Existing dataset labels closest level L1D. |
| l2_sharing | private |  | confirmed | [chips_and_cheese_intel_lion_cove#020](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | measured | [cc_skymont_memory#018](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake reference |
| ldq_entries | 196 | entries | measured | [chips_and_cheese_intel_lion_cove#010](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | ~189–202 Load Queue |
| load_store_ports | 3 Load + 3 Store Addr AGU | ports | measured | [chips_and_cheese_intel_lion_cove#015](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| prf_fp_vec_entries | 406 | entries | measured | [chips_and_cheese_intel_lion_cove#009](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | ~406 FP/Vec PRF + ~166 Mask PRF |
| prf_int_entries | 290 | entries | measured | [chips_and_cheese_intel_lion_cove#008](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| ras_entries | 24 | entries | measured | [cc_skymont_memory#017](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake reference |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [chips_and_cheese_intel_lion_cove#004](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | 8-wide allocate with split Int & Vec renamers |
| retire_width | 12 | uops/cycle | confirmed | [chips_and_cheese_intel_lion_cove#006](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| rob_entries | 576 | entries | measured | [chips_and_cheese_intel_lion_cove#005](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| scheduler_int_entries | >200 combined Int+Vec (+NSQ) | entries | measured | [chips_and_cheese_intel_lion_cove#007](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 256 | bits | confirmed | [chips_and_cheese_intel_lion_cove#014](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | 256-bit active client (512-bit silicon disabled) |
| stq_entries | 120 | entries | measured | [chips_and_cheese_intel_lion_cove#011](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | 120 STQ + 180-entry BOB |
| uop_cache_entries | 5250 | entries | measured | [chips_and_cheese_intel_lion_cove#003](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_lion_cove.json) · 舊轉址或本機檔 | 5,250-entry uop cache delivering 12 uops/cy |

## intel_redwood_cove

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#039](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | Page-size coverage not specified. Do not sum CPUID subleaves. |
| decode_width | 6 | inst/cycle | measured | [chips_and_cheese_intel_redwood_cove#002](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (2-way SMT) |  | confirmed | [chips_and_cheese_intel_redwood_cove#001](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 3 | pipes | confirmed | [chips_and_cheese_intel_redwood_cove#013](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 5 | ports | measured | [chips_and_cheese_intel_redwood_cove#012](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 | 6 Int execution ports (5 ALU / 2 Branch lineage) |
| isa | x86-64 AVX2, AVX-VNNI (client AVX-512 disabled) |  | confirmed | [chips_and_cheese_intel_redwood_cove#000](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 48 | KB | confirmed | [chips_and_cheese_intel_redwood_cove#018](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 5 | cycles | estimated | [x86_lion_cove_memory#006](../../uarch_db/sources/tech_reference/x86_lion_cove_memory.json) · [原文](https://x86-64.net/optimize/lion-cove/) |  |
| l1d_tlb_entries | 96 | entries | measured | [chips_and_cheese_intel_redwood_cove#022](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| l1d_ways | 12 | ways | confirmed | [chips_and_cheese_intel_redwood_cove#019](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| l1i_cache_kb | 64 | KB | confirmed | [chips_and_cheese_intel_redwood_cove#016](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| l1i_ways | 16 | ways | confirmed | [chips_and_cheese_intel_redwood_cove#017](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 2048 | KB | measured | [chips_and_cheese_intel_redwood_cove#020](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| l2_sharing | private |  | confirmed | [chips_and_cheese_intel_redwood_cove#021](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 2048 | entries | confirmed | [chips_and_cheese_intel_redwood_cove#023](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| ldq_entries | 192 | entries | measured | [chips_and_cheese_intel_redwood_cove#010](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| load_store_ports | 3x 256b Load + 2 Store | ports | measured | [chips_and_cheese_intel_redwood_cove#015](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| prf_fp_vec_entries | 332 | entries | measured | [chips_and_cheese_intel_redwood_cove#009](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 280 | entries | measured | [chips_and_cheese_intel_redwood_cove#008](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| rename_dispatch_width | 6 | uops/cycle | confirmed | [chips_and_cheese_intel_redwood_cove#004](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| retire_width | 8 | uops/cycle | confirmed | [chips_and_cheese_intel_redwood_cove#006](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| rob_entries | 512 | entries | measured | [chips_and_cheese_intel_redwood_cove#005](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| scheduler_int_entries | 97 | entries | measured | [chips_and_cheese_intel_redwood_cove#007](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 | ~93–97 unified ALU/math scheduler |
| simd_width_bits | 256 | bits | confirmed | [chips_and_cheese_intel_redwood_cove#014](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| stq_entries | 114 | entries | measured | [chips_and_cheese_intel_redwood_cove#011](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 4096 | entries | measured | [chips_and_cheese_intel_redwood_cove#003](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_redwood_cove.json) · 舊轉址或本機檔 |  |

## intel_skymont

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 3 | pipes | estimated | [jia_cpu_comparison#038](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) | Page-size coverage not specified. Do not sum CPUID subleaves. |
| btb_l1_entries | 1024 | entries | measured | [cc_skymont_memory#000](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| btb_last_entries | 8192 | entries | measured | [cc_skymont_memory#001](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| decode_topology | 3x3-wide clustered |  | confirmed | [chips_and_cheese_intel_skymont#003](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| decode_width | 9 | inst/cycle | confirmed | [chips_and_cheese_intel_skymont#002](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (No SMT) |  | confirmed | [chips_and_cheese_intel_skymont#001](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | confirmed | [chips_and_cheese_intel_skymont#013](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 8 | ports | confirmed | [chips_and_cheese_intel_skymont#012](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 | 26 total ports (8 Int ALU, 3 Jump/Branch) |
| isa | x86-64 AVX2, AVX-VNNI-INT8/16, AVX-IFMA, AVX-NE-CONVERT, SHA512 |  | confirmed | [chips_and_cheese_intel_skymont#000](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [chips_and_cheese_intel_skymont#017](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 4 | cycles | measured | [cc_skymont_memory#007](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| l1d_tlb_entries | 48 | entries | measured | [cc_skymont_memory#003](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| l1i_cache_kb | 64 | KB | confirmed | [chips_and_cheese_intel_skymont#016](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| l1i_tlb_entries | 128 | entries | estimated | [cc_gb10_a725#012](../../uarch_db/sources/microbenchmark_re/cc_gb10_a725.json) · [原文](https://chipsandcheese.com/p/arms-cortex-a725-ft-dells-pro-max) | Reported comparison, page sizes unspecified |
| l2_cache_typical_kb | 4096 | KB | confirmed | [chips_and_cheese_intel_skymont#019](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| l2_latency_cycles | 19 | cycles | measured | [cc_skymont_memory#008](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| l2_sharing | shared_cluster |  | confirmed | [chips_and_cheese_intel_skymont#020](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 4096 | entries | measured | [cc_skymont_memory#004](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| l2_tlb_hit_penalty | 9 | cycles | measured | [cc_skymont_memory#006](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| l2_tlb_ways | 4 | ways | measured | [cc_skymont_memory#005](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| ldq_entries | 114 | entries | measured | [chips_and_cheese_intel_skymont#010](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| load_store_ports | 3 Load AGU + 4 Store ports | ports | measured | [chips_and_cheese_intel_skymont#015](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| prf_fp_vec_entries | 282 | entries | measured | [chips_and_cheese_intel_skymont#009](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| prf_int_entries | 272 | entries | measured | [chips_and_cheese_intel_skymont#008](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| ras_entries | 128 | entries | measured | [cc_skymont_memory#002](../../uarch_db/sources/microbenchmark_re/cc_skymont_memory.json) · [原文](https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky) | Lunar Lake vs Meteor Lake. Compute-tile reference, LP-E and Arrow Lake latencies unverified. |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [chips_and_cheese_intel_skymont#005](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| retire_width | 16 | uops/cycle | confirmed | [chips_and_cheese_intel_skymont#007](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| rob_entries | 416 | entries | measured | [chips_and_cheese_intel_skymont#006](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 128 | bits | confirmed | [chips_and_cheese_intel_skymont#014](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 | 4x 128-bit native (256b AVX2 splits into 2x128b) |
| stq_entries | 56 | entries | measured | [chips_and_cheese_intel_skymont#011](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 0 | entries | confirmed | [chips_and_cheese_intel_skymont#004](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_intel_skymont.json) · 舊轉址或本機檔 |  |

## qualcomm_oryon_gen1

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_penalty | 13 |  | measured | [jia_oryon_x_elite#008](../../uarch_db/sources/microbenchmark_re/jia_oryon_x_elite.json) · [原文](https://jia.je/hardware/2024/09/01/qualcomm-oryon/) | 4 KiB sweep. L2 reach is not an exact entry count. |
| branch_pipes | 2 | pipes | estimated | [jia_cpu_comparison#051](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| btb_l1_entries | 2048 | entries | estimated | [jia_cpu_comparison#050](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| decode_width | 8 | inst/cycle | confirmed | [qualcomm_hotchips2024_oryon#002](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order (Non-Coalesced ROB) |  | confirmed | [qualcomm_hotchips2024_oryon#001](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| fetch_width | 16 | inst/cycle | measured | [jiaje_qualcomm_oryon_microbenchmarks#000](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | confirmed | [qualcomm_hotchips2024_oryon#008](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 6 | ports | confirmed | [qualcomm_hotchips2024_oryon#007](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.7-A (128-bit NEON, no SVE/SME) |  | confirmed | [qualcomm_hotchips2024_oryon#000](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 96 | KB | confirmed | [qualcomm_hotchips2024_oryon#015](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| l1d_latency_cycles | 3 | cycles | measured | [jiaje_qualcomm_oryon_microbenchmarks#001](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| l1d_tlb_entries | 224 | entries | confirmed | [qualcomm_hotchips2024_oryon#019](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| l1d_tlb_ways | 7 | ways | measured | [jia_oryon_x_elite#003](../../uarch_db/sources/microbenchmark_re/jia_oryon_x_elite.json) · [原文](https://jia.je/hardware/2024/09/01/qualcomm-oryon/) | 4 KiB sweep. L2 reach is not an exact entry count. |
| l1d_ways | 6 | ways | confirmed | [qualcomm_hotchips2024_oryon#016](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| l1i_cache_kb | 192 | KB | confirmed | [qualcomm_hotchips2024_oryon#013](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| l1i_tlb_entries | 256 | entries | measured | [jia_oryon_x_elite#000](../../uarch_db/sources/microbenchmark_re/jia_oryon_x_elite.json) · [原文](https://jia.je/hardware/2024/09/01/qualcomm-oryon/) | 4 KiB sweep. L2 reach is not an exact entry count. |
| l1i_tlb_ways | 8 | ways | measured | [jia_oryon_x_elite#001](../../uarch_db/sources/microbenchmark_re/jia_oryon_x_elite.json) · [原文](https://jia.je/hardware/2024/09/01/qualcomm-oryon/) | 4 KiB sweep. L2 reach is not an exact entry count. |
| l1i_ways | 6 | ways | confirmed | [qualcomm_hotchips2024_oryon#014](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 12288 | KB | confirmed | [qualcomm_hotchips2024_oryon#017](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| l2_latency_cycles | 20 | cycles | measured | [jia_oryon_x_elite#010](../../uarch_db/sources/microbenchmark_re/jia_oryon_x_elite.json) · [原文](https://jia.je/hardware/2024/09/01/qualcomm-oryon/) | Pointer chase, ~3 cycles L1 + 17 incremental L2. |
| l2_sharing | shared_cluster |  | confirmed | [qualcomm_hotchips2024_oryon#018](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 8192 | entries | estimated | [jiaje_qualcomm_oryon_microbenchmarks#002](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 | Hypothesis only: 32,768 pages of reach, possible coalescing. Vendor reports >8K. |
| l2_tlb_ways | 8 | ways | measured | [jia_oryon_x_elite#004](../../uarch_db/sources/microbenchmark_re/jia_oryon_x_elite.json) · [原文](https://jia.je/hardware/2024/09/01/qualcomm-oryon/) | 4 KiB sweep. L2 reach is not an exact entry count. |
| l2_ways | 12 | ways | measured | [jia_oryon_x_elite#007](../../uarch_db/sources/microbenchmark_re/jia_oryon_x_elite.json) · [原文](https://jia.je/hardware/2024/09/01/qualcomm-oryon/) | 4 KiB sweep. L2 reach is not an exact entry count. |
| ldq_entries | 192 | entries | confirmed | [qualcomm_hotchips2024_oryon#011](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| load_store_ports | 4 flexible Load/Store pipes (up to 4 ops/cy) | ports | confirmed | [qualcomm_hotchips2024_oryon#010](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| pipeline_depth | 13 | stages | confirmed | [qualcomm_hotchips2024_oryon#020](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 | ~13-cycle branch mispredict penalty |
| prefetch | Stride, region/spatial |  | measured | [jia_oryon_x_elite#011](../../uarch_db/sources/microbenchmark_re/jia_oryon_x_elite.json) · [原文](https://jia.je/hardware/2024/09/01/qualcomm-oryon/) | Pointer chase, ~3 cycles L1 + 17 incremental L2. |
| prf_fp_vec_entries | 416 | entries | measured | [chips_and_cheese_qualcomm_oryon#002](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 384 speculative + 32 architectural |
| prf_int_entries | 416 | entries | measured | [chips_and_cheese_qualcomm_oryon#001](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 384 speculative + 32 architectural |
| ras_entries | 50 | entries | estimated | [jia_cpu_comparison#049](../../uarch_db/sources/tech_reference/jia_cpu_comparison.json) · [原文](https://jia.je/cpu/comparison.html) |  |
| rename_dispatch_width | 8 | uops/cycle | confirmed | [qualcomm_hotchips2024_oryon#003](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| retire_width | 8 | uops/cycle | confirmed | [qualcomm_hotchips2024_oryon#004](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| rob_entries | 680 | entries | measured ⚠ | [chips_and_cheese_qualcomm_oryon#000](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | Empirically measured 680 non-coalesced ROB entries (Hot Chips quotes >650) |
| scheduler_fp_entries | 192 | entries | measured | [chips_and_cheese_qualcomm_oryon#004](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 4 x 48-entry Vec/FP RS |
| scheduler_int_entries | 120 | entries | measured | [chips_and_cheese_qualcomm_oryon#003](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 6 x 20-entry per-pipe distributed RS |
| simd_width_bits | 128 | bits | confirmed | [qualcomm_hotchips2024_oryon#009](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| stq_entries | 56 | entries | confirmed | [qualcomm_hotchips2024_oryon#012](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |
| tlb_layout | 4/64 KiB. L2 vendor >8K, apparent reach up to 32768 × 4 KiB. Coalescing possible. |  | measured | [jia_oryon_x_elite#009](../../uarch_db/sources/microbenchmark_re/jia_oryon_x_elite.json) · [原文](https://jia.je/hardware/2024/09/01/qualcomm-oryon/) | 4 KiB sweep. L2 reach is not an exact entry count. |
| uop_cache_entries | 0 | entries | confirmed | [qualcomm_hotchips2024_oryon#005](../../uarch_db/sources/vendor_official/qualcomm_hotchips2024_oryon.json) · 舊轉址或本機檔 |  |

## qualcomm_oryon_gen2_perf

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| core_class | Phoenix M |  | estimated | [ithome_sm8750#003](../../uarch_db/sources/tech_reference/ithome_sm8750.json) · [原文](https://www.ithome.com/0/804/077.htm) | Each group shares its own L2. The article does not separate L1 I/D. |
| execution_model | Out-of-Order |  | confirmed | [geekerwan_sm8750_oryon_l1#003](../../uarch_db/sources/microbenchmark_re/geekerwan_sm8750_oryon_l1.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.7-A / ARMv9 baseline (128-bit NEON) |  | confirmed | [geekerwan_sm8750_oryon_l1#002](../../uarch_db/sources/microbenchmark_re/geekerwan_sm8750_oryon_l1.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 64 | KB | measured | [geekerwan_sm8750_oryon_l1#005](../../uarch_db/sources/microbenchmark_re/geekerwan_sm8750_oryon_l1.json) · 舊轉址或本機檔 |  |
| l1i_cache_kb | 128 | KB | measured | [geekerwan_sm8750_oryon_l1#004](../../uarch_db/sources/microbenchmark_re/geekerwan_sm8750_oryon_l1.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 12288 | KB | confirmed | [geekerwan_sm8750_oryon_l1#006](../../uarch_db/sources/microbenchmark_re/geekerwan_sm8750_oryon_l1.json) · 舊轉址或本機檔 |  |
| l2_sharing | shared_cluster |  | confirmed | [geekerwan_sm8750_oryon_l1#007](../../uarch_db/sources/microbenchmark_re/geekerwan_sm8750_oryon_l1.json) · 舊轉址或本機檔 |  |

## qualcomm_oryon_gen2_prime

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| core_class | Phoenix L |  | estimated | [ithome_sm8750#000](../../uarch_db/sources/tech_reference/ithome_sm8750.json) · [原文](https://www.ithome.com/0/804/077.htm) | Each group shares its own L2. The article does not separate L1 I/D. |
| decode_width | 8 | inst/cycle | measured | [jiaje_qualcomm_oryon_microbenchmarks#006](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [jiaje_qualcomm_oryon_microbenchmarks#004](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| fetch_width | 16 | inst/cycle | measured | [jiaje_qualcomm_oryon_microbenchmarks#005](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 4 | pipes | measured | [jiaje_qualcomm_oryon_microbenchmarks#016](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 6 | ports | measured | [jiaje_qualcomm_oryon_microbenchmarks#015](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| isa | ARMv8.7-A / ARMv9 baseline (128-bit NEON) |  | confirmed | [jiaje_qualcomm_oryon_microbenchmarks#003](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 96 | KB | measured | [geekerwan_sm8750_oryon_l1#001](../../uarch_db/sources/microbenchmark_re/geekerwan_sm8750_oryon_l1.json) · 舊轉址或本機檔 | Matches Gen 1 & Gen 3 (secondary site lists 128 KB) |
| l1i_cache_kb | 192 | KB | measured | [geekerwan_sm8750_oryon_l1#000](../../uarch_db/sources/microbenchmark_re/geekerwan_sm8750_oryon_l1.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 12288 | KB | confirmed | [jiaje_qualcomm_oryon_microbenchmarks#019](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| l2_sharing | shared_cluster |  | confirmed | [jiaje_qualcomm_oryon_microbenchmarks#020](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| ldq_entries | 192 | entries | measured | [jiaje_qualcomm_oryon_microbenchmarks#013](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| load_store_ports | 4 Load/Store pipes (128b) | ports | measured | [jiaje_qualcomm_oryon_microbenchmarks#018](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| prf_fp_vec_entries | 416 | entries | measured | [jiaje_qualcomm_oryon_microbenchmarks#012](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 | >400 (~360+ spec) |
| prf_int_entries | 416 | entries | measured | [jiaje_qualcomm_oryon_microbenchmarks#011](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 | >400 (~360+ spec) |
| rename_dispatch_width | 8 | uops/cycle | measured | [jiaje_qualcomm_oryon_microbenchmarks#007](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| retire_width | 8 | uops/cycle | measured | [jiaje_qualcomm_oryon_microbenchmarks#008](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| rob_entries | 680 | entries | measured | [jiaje_qualcomm_oryon_microbenchmarks#010](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 | ~676–680 entries (650+) |
| simd_width_bits | 128 | bits | confirmed | [jiaje_qualcomm_oryon_microbenchmarks#017](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| stq_entries | 56 | entries | measured | [jiaje_qualcomm_oryon_microbenchmarks#014](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 0 | entries | confirmed | [jiaje_qualcomm_oryon_microbenchmarks#009](../../uarch_db/sources/microbenchmark_re/jiaje_qualcomm_oryon_microbenchmarks.json) · 舊轉址或本機檔 |  |

## qualcomm_oryon_gen3_perf

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| branch_pipes | 2 | pipes | estimated | [cc_oryon3_perf#008](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| btb_l1_entries | 1024 | entries | estimated | [cc_oryon3_perf#006](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| execution_model | Out-of-Order |  | confirmed | [chips_and_cheese_qualcomm_oryon#030](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 2 | pipes | estimated | [cc_oryon3_perf#009](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| int_alu_ports | 4 | ports | estimated | [cc_oryon3_perf#007](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| isa | ARMv9.2-A + SME (Qualcomm Matrix Engine) |  | confirmed | [chips_and_cheese_qualcomm_oryon#029](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 64 | KB | estimated | [cc_oryon3_perf#001](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l1d_latency_cycles | 3 | cycles | estimated | [cc_oryon3_perf#004](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l1d_line_bytes | 64 | bytes | estimated | [cc_oryon3_perf#012](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l1d_read_peak | 32 | B/cycle | estimated | [cc_oryon3_perf#013](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l1d_tlb_entries | 192 | entries | estimated | [cc_oryon3_perf#002](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l1i_cache_kb | 128 | KB | estimated | [cc_oryon3_perf#000](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l2_latency_cycles | 21 | cycles | estimated | [cc_oryon3_perf#005](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l2_sharing | shared_cluster |  | confirmed | [chips_and_cheese_qualcomm_oryon#031](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 8192 | entries | estimated | [cc_oryon3_perf#003](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| load_store_ports | 2 LS | ports | estimated | [cc_oryon3_perf#011](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| simd_width_bits | 128 | bits | estimated | [cc_oryon3_perf#010](../../uarch_db/sources/microbenchmark_re/cc_oryon3_perf.json) · [原文](https://chipsandcheese.com/p/performance-oryon-qualcomms-little) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |

## qualcomm_oryon_gen3_prime

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 9 | inst/cycle | confirmed | [chips_and_cheese_qualcomm_oryon#008](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| execution_model | Out-of-Order |  | confirmed | [chips_and_cheese_qualcomm_oryon#006](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| fetch_width | 16 | inst/cycle | measured | [chips_and_cheese_qualcomm_oryon#007](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 64B/cycle fetch |
| fp_vec_pipes | 4 | pipes | confirmed | [chips_and_cheese_qualcomm_oryon#020](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| int_alu_ports | 6 | ports | confirmed | [chips_and_cheese_qualcomm_oryon#019](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 6 Int ALU with 4 branch units (up from 2) |
| isa | ARMv9.2-A + SME/SME2 (Qualcomm Matrix Engine) |  | confirmed | [chips_and_cheese_qualcomm_oryon#005](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 96 | KB | confirmed | [chips_and_cheese_qualcomm_oryon#025](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| l1d_tlb_entries | 256 | entries | estimated | [cc_oryon3_prime#003](../../uarch_db/sources/microbenchmark_re/cc_oryon3_prime.json) · [原文](https://chipsandcheese.com/p/qualcomms-oryon-3-reaches-the-top) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l1d_ways | 6 | ways | confirmed | [chips_and_cheese_qualcomm_oryon#026](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| l1i_cache_kb | 192 | KB | confirmed | [chips_and_cheese_qualcomm_oryon#023](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| l1i_tlb_entries | 256 | entries | estimated | [cc_oryon3_prime#001](../../uarch_db/sources/microbenchmark_re/cc_oryon3_prime.json) · [原文](https://chipsandcheese.com/p/qualcomms-oryon-3-reaches-the-top) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l1i_tlb_ways | 8 | ways | estimated | [cc_oryon3_prime#002](../../uarch_db/sources/microbenchmark_re/cc_oryon3_prime.json) · [原文](https://chipsandcheese.com/p/qualcomms-oryon-3-reaches-the-top) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| l1i_ways | 6 | ways | confirmed | [chips_and_cheese_qualcomm_oryon#024](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| l2_cache_typical_kb | 12288 | KB | confirmed | [chips_and_cheese_qualcomm_oryon#027](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 12 MB mobile cluster (SM8850) / 16 MB PC cluster (X2) |
| l2_sharing | shared_cluster |  | confirmed | [chips_and_cheese_qualcomm_oryon#028](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| l2_tlb_entries | 8192 | entries | estimated | [cc_oryon3_prime#004](../../uarch_db/sources/microbenchmark_re/cc_oryon3_prime.json) · [原文](https://chipsandcheese.com/p/qualcomms-oryon-3-reaches-the-top) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| ldq_entries | 192 | entries | confirmed | [chips_and_cheese_qualcomm_oryon#017](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| load_store_ports | 4 Load/Store pipes | ports | confirmed ⚠ | [chips_and_cheese_qualcomm_oryon#022](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| prf_fp_vec_entries | 416 | entries | estimated | [chips_and_cheese_qualcomm_oryon#014](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | >400 entries |
| prf_int_entries | 416 | entries | estimated | [chips_and_cheese_qualcomm_oryon#013](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | >400 entries |
| ras_entries | 50 | entries | estimated | [cc_oryon3_prime#005](../../uarch_db/sources/microbenchmark_re/cc_oryon3_prime.json) · [原文](https://chipsandcheese.com/p/qualcomms-oryon-3-reaches-the-top) | Proxy only: measured on X2 Elite Extreme, 4 KiB. Mobile and automotive variants not verified. |
| rename_dispatch_width | 9 | uops/cycle | confirmed | [chips_and_cheese_qualcomm_oryon#009](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| retire_width | 9 | uops/cycle | confirmed | [chips_and_cheese_qualcomm_oryon#010](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| rob_entries | 650 | entries | confirmed | [chips_and_cheese_qualcomm_oryon#012](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 650+ entries |
| scheduler_fp_entries | 192 | entries | confirmed | [chips_and_cheese_qualcomm_oryon#016](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 4 x 48 RS |
| scheduler_int_entries | 120 | entries | confirmed | [chips_and_cheese_qualcomm_oryon#015](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 | 6 x 20 RS |
| simd_width_bits | 128 | bits | confirmed | [chips_and_cheese_qualcomm_oryon#021](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| stq_entries | 56 | entries | confirmed | [chips_and_cheese_qualcomm_oryon#018](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |
| uop_cache_entries | 0 | entries | confirmed | [chips_and_cheese_qualcomm_oryon#011](../../uarch_db/sources/microbenchmark_re/chips_and_cheese_qualcomm_oryon.json) · 舊轉址或本機檔 |  |

## qualcomm_oryon_gen4

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| execution_model | Out-of-Order |  | confirmed | [qualcomm_official_product_briefs#001](../../uarch_db/sources/vendor_official/qualcomm_official_product_briefs.json) · 舊轉址或本機檔 |  |
| isa | ARMv9.2-A+ + SME (exact rev undisclosed) |  | confirmed | [qualcomm_official_product_briefs#000](../../uarch_db/sources/vendor_official/qualcomm_official_product_briefs.json) · 舊轉址或本機檔 |  |
| l2_sharing | shared across all 8 cores (16 MiB FlexCache) |  | estimated | [computerbase_sm8975#000](../../uarch_db/sources/tech_reference/computerbase_sm8975.json) · [原文](https://www.computerbase.de/news/prozessoren/snapdragon-8-elite-extreme-gen-6-im-benchmark-5-ghz-sind-die-neue-brechstange.99516/) | SM8975 only |

## sifive_x280

| 欄位 | 採用值 | 單位 | 證據 | 來源 | 適用範圍 |
| --- | --- | --- | --- | --- | --- |
| decode_width | 2 | inst/cycle | confirmed | [sifive_x280_product_brief#002](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| dlen_bits | 256 | bits | confirmed | [sifive_x280_vector#001](../../uarch_db/sources/vendor_official/sifive_x280_vector.json) · [原文](https://www.sifive.cn/api/document-file?uid=x280-datasheet#page=1) | VLEN is architectural. DLEN is datapath width. LMUL=8 is not a 4096-bit datapath. |
| execution_model | In-Order (Dual-Issue Scalar + Decoupled Vector) |  | confirmed | [sifive_x280_product_brief#001](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| fp_vec_pipes | 1 | pipes | confirmed | [sifive_x280_product_brief#007](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 | Decoupled VLEN=512 / DLEN=256 vector engine + VCIX |
| int_alu_ports | 2 | ports | confirmed | [sifive_x280_product_brief#006](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| isa | RV64GCV (RVV v1.0 + SiFive Intelligence Extensions, RVA22, Sv48) |  | confirmed | [sifive_x280_product_brief#000](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| l1d_cache_kb | 32 | KB | confirmed | [sifive_x280_product_brief#010](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| l1d_ways | 4 | ways | confirmed | [sifive_x280_vector#004](../../uarch_db/sources/vendor_official/sifive_x280_vector.json) · [原文](https://www.sifive.cn/api/document-file?uid=x280-datasheet#page=1) | Reference design, not a Li Auto cache measurement |
| l1i_cache_kb | 32 | KB | confirmed | [sifive_x280_product_brief#009](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| l1i_ways | 4 | ways | confirmed | [sifive_x280_vector#003](../../uarch_db/sources/vendor_official/sifive_x280_vector.json) · [原文](https://www.sifive.cn/api/document-file?uid=x280-datasheet#page=1) | Reference design, not a Li Auto cache measurement |
| l2_cache_typical_kb | 512 | KB | confirmed | [sifive_x280_product_brief#011](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 | Configurable 256 KB–1 MB+ private L2 |
| l2_options | 256 KiB private in reference configuration |  | confirmed | [sifive_x280_vector#005](../../uarch_db/sources/vendor_official/sifive_x280_vector.json) · [原文](https://www.sifive.cn/api/document-file?uid=x280-datasheet#page=1) | Reference design, not a Li Auto cache measurement |
| l2_sharing | private |  | confirmed | [sifive_x280_product_brief#012](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| pipeline_depth | 8 | stages | confirmed | [sifive_x280_product_brief#013](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| rename_dispatch_width | 2 | uops/cycle | confirmed | [sifive_x280_product_brief#003](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| retire_width | 2 | uops/cycle | confirmed | [sifive_x280_product_brief#004](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| simd_width_bits | 256 | bits | confirmed | [sifive_x280_product_brief#008](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 | DLEN=256-bit datapath, VLEN=512-bit registers (LMUL=8 up to 4096-bit) |
| uop_cache_entries | 0 | entries | confirmed | [sifive_x280_product_brief#005](../../uarch_db/sources/vendor_official/sifive_x280_product_brief.json) · 舊轉址或本機檔 |  |
| vlen_bits | 512 | bits | confirmed | [sifive_x280_vector#000](../../uarch_db/sources/vendor_official/sifive_x280_vector.json) · [原文](https://www.sifive.cn/api/document-file?uid=x280-datasheet#page=1) | VLEN is architectural. DLEN is datapath width. LMUL=8 is not a 4096-bit datapath. |
