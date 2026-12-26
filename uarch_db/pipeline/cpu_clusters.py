"""Generate role-specific exports from reconciled claims, without re-ranking data."""
from collections import Counter
from pathlib import Path
import json

DB = Path(__file__).resolve().parents[1]
METRICS = json.loads((DB / 'schemas/metric_dictionary.json').read_text())['cpu_uarch_metrics']


def profile(chip, cluster, arches):
    prefix = 'cpu.' + cluster['cluster_role'] + '.'
    return {**arches[cluster['uarch_id']],
            **{k[len(prefix):]: v for k, v in chip['chip_level_claims'].items()
               if k.startswith(prefix)}}


def cell(x):
    return '—' if x is None else str(x).replace('|', '&#124;').replace('\n', ' ')


def table(header, rows):
    return ['| ' + ' | '.join(map(cell, row)) + ' |'
            for row in [header, ['---'] * len(header), *rows]] + ['']


def build_clusters(chips, arches, sources, write_csv):
    views = DB / 'views'
    rows, matrix, counts, special = [], [], Counter(), []
    guide = ['# CPU 欄位與證據', '',
             '[逐晶片索引](09_cpu_clusters.md) · [全部主張與異議](csv/claims_ledger.csv) · [欄位定義](../schemas/metric_dictionary.json)', '',
             '先看晶片特例，再查通用值。每列連到原始紀錄，完整口徑與衝突保留於 JSON。'
             ' estimated 為推估，含借用同系列樣本、模型及次級報導。舊版轉址尚未逐一重驗。', '']

    def evidence(title, items):
        if not items:
            return
        guide.extend(['## ' + title, ''])
        data = []
        for key, mv in sorted(items.items()):
            source = sources[mv['winning_source_id']]
            path = '../../' + source['file_path']
            url = source['url']
            link = f"[原文]({url})" if url and 'grounding-api-redirect' not in url else '舊轉址或本機檔'
            status = mv['confidence'] + (' ⚠' if mv['has_conflict'] else '')
            data.append([key, mv['value'], mv['unit'] or '', status,
                         f"[{mv['winning_claim_uid']}]({path}) · {link}", mv['qualifier'] or ''])
        guide.extend(table(['欄位','採用值','單位','證據','來源','適用範圍'], data))

    for c in sorted(chips, key=lambda x: (x['maker'], x['chip_id'])):
        cid = c['chip_id']
        for cl in c['cpu_clusters']:
            uid, role = cl['uarch_id'], cl['cluster_role']
            key = cid + '-' + role
            metrics = profile(c, cl, arches)
            counts.update(metrics.keys())
            overrides = {k: metrics[k] for k in cl['chip_override_metrics']}
            if overrides:
                special.append((key, overrides))
            row = {k: c[k] for k in ['chip_id','title','maker','chip_role','release_year','process_node']}
            row.update({k: cl.get(k) for k in ['cluster_role','uarch_id','core_variant','core_count','threads_per_core',
                        'max_clock_ghz','l2_cache_kb_per_core','l2_cache_kb_shared_cluster','l2_note']})
            row.update({k: c['cache_hierarchy'].get(k) for k in ['total_l2_mb_override','l3_cache_mb','slc_cache_mb']})
            row.update({k: cl['uarch_metrics'].get(k) for k in METRICS})
            row.update(mapping_file=c['mapping_file'], mapping_source_ids=';'.join(c['mapping_source_ids']),
                       override_metrics=';'.join(overrides),
                       estimated_metrics=';'.join(k for k,v in metrics.items() if v['confidence'] in ('estimated','rumored')),
                       conflict_metrics=';'.join(k for k,v in metrics.items() if v['has_conflict']),
                       claim_uids=';'.join(v['winning_claim_uid'] for k,v in sorted(metrics.items())))
            rows.append(row)

            def val(k):
                if k not in metrics:
                    return 'N/A' if uid == 'arm_cortex_r5f' and 'tlb' in k else '—'
                mv = metrics[k]
                return (('≈' if mv['confidence'] in ('estimated','rumored') else '') + str(mv['value'])
                        + ('⚠' if mv['has_conflict'] else ''))

            link = f'[{uid}](10_cpu_evidence.md#{uid})'
            if cl.get('core_variant'):
                link += ' · ' + cl['core_variant']
            if overrides:
                link += f' · [特例](10_cpu_evidence.md#{key})'
            if row['l2_cache_kb_per_core'] is not None:
                l2 = str(row['l2_cache_kb_per_core']) + ' / 核'
            elif row['l2_cache_kb_shared_cluster']:
                l2 = str(row['l2_cache_kb_shared_cluster']) + ' / 群'
            elif row['total_l2_mb_override']:
                l2 = str(row['total_l2_mb_override'] * 1024) + ' / 整顆'
            else:
                l2 = None
            tlb = val('l2_tlb_entries')
            if 'l2i_tlb_entries' in metrics or 'l2d_tlb_entries' in metrics:
                tlb = 'I ' + val('l2i_tlb_entries') + ' / D ' + val('l2d_tlb_entries')
            if 'l2_tlb_reduced_entries' in metrics:
                tlb += ' 或 ' + val('l2_tlb_reduced_entries')
            if 'l2_tlb_medium_entries' in metrics:
                tlb += ' + M ' + val('l2_tlb_medium_entries')
            if uid in ('arm_cortex_a510','arm_cortex_a520'):
                tlb += ' (2C)'
            matrix.append([f"[{cid}](../../{c['mapping_file']})",role,cl['core_count'],link,
                           row['max_clock_ghz'],val('decode_width'),val('rob_entries'),
                           val('l1i_cache_kb')+' / '+val('l1d_cache_kb'),l2,
                           val('l1i_tlb_entries'),val('l1d_tlb_entries'),tlb])
    for title, items in special + sorted(arches.items()):
        evidence(title, items)
    (views / '10_cpu_evidence.md').write_text('\n'.join(guide), encoding='utf-8')
    write_csv(views/'csv/cpu_clusters.csv', list(rows[0]), rows)
    summary = ['# 逐晶片 CPU 規格', '',
               f"**{len(set(r['chip_id'] for r in rows))} 筆含 CPU 的晶片紀錄 · {len(rows)} 個群組 · {len(arches)} 種微架構 · {len(METRICS)} 個規格欄位**", '',
               '[完整 CSV](csv/cpu_clusters.csv) · [欄位來源](10_cpu_evidence.md) · [衝突紀錄](../audit/step3_reconciliation_and_conflicts.md) · [離線查詢](dashboard.html)', '',
               '點晶片查 mapping，點核心查 IP，點「特例」查該群組優先採用值。'
               '同一 IP 可有多個頻率群組。封裝、晶粒與工程樣本保留原始粒度，請勿直接加總。', '',
               '「—」缺資料，N/A 不適用，≈ 推估，⚠ 來源有歧異。快取為 KiB，TLB 為 entries。'
               'L2 TLB 預設為 I/D 共用，分離式另標 I、D。M 是額外中頁或次級陣列。'
               '小核 2C 為雙核複合體配置。晶片 L2 欄位的共享容量只計一次。', '',
               '本表含核心 IP 參考值與既有映射，不代表每款晶片都已量測。'
               '尤其 C2-Pro 借用 C1-Pro 設計，Oryon 3 部分數據來自 X2 Elite。A20 Pro P 核 L1 歸屬有爭議。', '']
    summary += table(['晶片','角色','核數','微架構','GHz','Decode','ROB','L1 I / D','L2','ITLB','DTLB','L2 TLB'],matrix)
    summary += ['## 各欄覆蓋率','','分母為全部群組，含不適用的核心。計入推估及沿用的資料。','']
    summary += table(['欄位','有值','空白','推估或傳聞','衝突'],[
        [k,counts[k],len(rows)-counts[k],
         sum(k in r['estimated_metrics'].split(';') for r in rows),
         sum(k in r['conflict_metrics'].split(';') for r in rows)] for k in METRICS])
    return '\n'.join(summary)
