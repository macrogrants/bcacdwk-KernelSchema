"""离线校核三批分母、分片和报告键；当前 H2 使用既有派生表，无需访问底层文件。"""
import re
from collections import Counter,defaultdict
from decimal import Decimal
from r09_b_common import D,rows

def read(n):return [r for _,r in rows(n)]
def main():
    locks=read('r09_b_h1_locks.tsv')
    assert len(locks)==72 and len({r['rev'] for r in locks})==65
    grouped=Counter();files=Counter()
    for _,r in rows('r09_b_h1_paths.tsv.gz'):
        files[r['repo'],r['kind']]+=1; grouped[r['repo'],r['R3_stage']]+=1
    for r in locks:assert files[r['repo'],'blob']==int(r['verified_blobs']) and files[r['repo'],'commit']==int(r['verified_gitlinks'])
    assert len(grouped)==492 and grouped=={(r['repo'],r['R3_stage']):int(r['paths']) for r in read('r09_b_h1_work.tsv')}
    assert sum(n for (_,k),n in files.items() if k=='blob')==187661
    boards=read('r09_b_h1_board_cells.tsv');assert len(boards)==735 and sum(bool(x['proposed_anchor']) for x in boards)==425
    tasks=read('r09_b_h2_work.tsv')
    assert sum(int(r['keys']) for r in tasks)==4842 and len(tasks)==251
    h2=read('r09_b_h2_denominators.tsv');sub=[r for r in h2 if r['unit']=='原生主题×种类']
    assert len(sub)==35 and sum(int(r['native_or_enumerated']) for r in sub)==6219 and sum(int(r['missing_or_partial']) for r in sub)==1377
    assert all(r['source'] in {s['id'] for s in read('r09_b_h3_sources.tsv')} for r in read('r09_b_h3_facts.tsv'))
    assert len(read('r09_b_h3_facts.tsv'))==200 and len(read('r09_b_h3_sources.tsv'))==65 and len(read('r09_b_gaps.tsv'))==14
    reports=read('r09_b_report_source.tsv');debug=read('r09_b_debug.tsv');launch=read('r08_b_launches.tsv')
    assert len(reports)==len(debug)==len(launch)==34 and all(int(r['static_SASS_PCs'])>0 for r in reports)
    assert [(r['report'],r['report_sha256']) for r in reports]==[(r['report'],r['sha256']) for r in launch]
    assert sum(bool(r['PTX_entry_line']) for r in debug)==25
    assert len({r['report'] for r in read('r09_b_debug_coordinates.tsv')})==15
    assert len({r['report'] for r in read('r09_b_debug_header_coordinates.tsv')})==10
    assert len({r['report'] for r in read('r09_b_debug_coordinates.tsv')} & {r['report'] for r in read('r09_b_debug_header_coordinates.tsv')})==0
    sample=launch[0]
    assert abs((Decimal(sample['dram_read_byte'])+Decimal(sample['dram_write_byte']))/Decimal(sample['gpu_ns'])-Decimal('3113.710060'))<Decimal('1e-6')
    assert debug[0]['PTX_entry_line']=='834' and 'x12 @ 938..1136' in debug[0]['selected_PTX_within_entry']
    assert read('r09_b_debug_coordinates.tsv')[0]['first_PC']=='0x100055df970'
    source=read('r09_b_storage.tsv.gz');assert len(source)==len({r['h3_relative_path'] for r in source})==1914 and sum(int(r['bytes']) for r in source)==36998361
    assert len(read('r09_b_dynamic.tsv'))==7 and all(r['reproducibility']=='相同' for r in read('r09_b_dynamic.tsv'))
    assert len(read('r09_b_rights.tsv'))==16 and len(read('r09_b_external_recheck.tsv'))==19
    sizes={r['table']:int(r['data_records']) for r in read('r09_b_shards.tsv')};edges=defaultdict(list)
    for _,r in rows('r09_b_read_batches.tsv.gz'):edges[r['table']].append((int(r['first_data_record']),int(r['last_data_record'])))
    for n,ct in sizes.items():
        groups=edges[n];assert (ct==0 and not groups) or (groups[0][0]==1 and groups[-1][-1]==ct and all(a[1]+1==b[0] for a,b in zip(groups,groups[1:])))
    for href in re.findall(r'\[[^\]]+?\]\(([^)]+)\)',(D/'r09_b.md').read_text()):assert (D/href).is_file(),href
    print('H1/H2/H3 and 34 report joins verified;',len(sizes),'prior tables')
if __name__=='__main__':main()
