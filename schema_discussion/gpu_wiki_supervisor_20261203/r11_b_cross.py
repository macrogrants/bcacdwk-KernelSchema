"""Resolve H2/H3 handoff rows without repeating private tables or the public report field dumps."""
import csv,re
from collections import Counter,defaultdict
from r09_b_common import rows,dump
from r09_a_reference import LOCAL,FRONT
from r11_b_reports import DIR
PRO='profile/nsight-compute/nvidia-sm103/'
BF=PRO+'2025.4.0.0/b300-bf16-gemm.md'
AS=PRO+'2025.4.0.0/b300-async-copy.md'
MX=PRO+'2025.4.1.0/b300-mxfp4-gemm.md'
CY=PRO+'2026.1.1.0/b300-reference.md'
def H2():
    by={r['atom']:(i,r) for i,r in rows('r06_a_routes.tsv')}
    cnt=defaultdict(list)
    for i,r in rows('r05_b_counters.tsv'):
        cnt[r['id']].append((i,r))
    out=[]
    for uid,vals in cnt.items():
        j,atom=by[uid]
        for i,x in vals:
            field=x['field']; measurement=x['measure']
            if field.endswith('expected') or 'expected_if' in field:level='条件预期/对照项；读原 cell 的验证分母'
            elif field.endswith('loop_instr_total') or field.endswith('target_opcode_in_backedge'):level='静态循环或回边结构；不作运行次数'
            else:level='原探针的 measured_* 计数字段；须按原 cell 的窗口与实际指标解释'
            out.append([uid,atom['native_topic'],field,measurement,level,x['citation'],atom['main_atom'],atom['target_page_anchor'],f'r05_b_counters.tsv:{i}',f'r06_a_routes.tsv:{j}','相应微测为主，工具解释作交叉引文；原值和受限表留原获准位置'])
    names=[(i,r) for i,r in by.values() if r['target_page_anchor'].startswith('profile/')]
    assert len(names)==1
    i,r=names[0]
    for j,s in rows('r06_a_page_sections.tsv'):
        if s['atom']==r['atom']:
            out.append([s['atom'],r['native_topic'],s['section_locator'],'author naming note','按名字拆候选 tile、dtype、cluster，必须对 raw geometry 与列；GB200 峰值原节依原卡，命名页无动态 measurement',r['citation'],r['main_atom'],r['target_page_anchor'],f'r06_a_page_sections.tsv:{j}',f'r06_a_routes.tsv:{i}','按授权入口重述，源页留原处'])
    dump('r11_b_h2.tsv.gz','atom native_topic original_field_or_section count_class interpretation citation main_atom main_anchor own_row atom_route rights_and_merge',out)
    print('H2',len(by),len(cnt),len(out))
def H3():
    groups=[]
    def add(tbl,i,key,case,anchor,read,lim):
        groups.append([tbl,i,key,case,anchor,read,lim])
    for i,r in rows('r09_b_h3_facts.tsv'):
        if 'profile/' in r['proposed_anchor']:
            add('r09_b_h3_facts.tsv',i,r['evidence_key'],r['source'],r['proposed_anchor'],r['evidence'],'H3 原有字段/版本，合并对应实读或定义')
    for i,r in rows('r09_b_h3_sources.tsv'):
        if 'profile/' in r['proposed_anchor'] or r['id'] in ('E04','NV.occ_py','NV.occ_so'):
            add('r09_b_h3_sources.tsv',i,r['id'],r['source'],r['proposed_anchor'],r['acquisition'],r['limitation'])
    for i,r in rows('r08_b_official.tsv'):
        add('r08_b_official.tsv',i,r['section_title'],r['manual'],BF+'#replay-controls' if 'replay' in r['versioned_anchor'] or 'control' in r['versioned_anchor'] else BF+'#metrics',r['versioned_anchor'],'版本化定义或 CLI 入口；实测回原报告')
    for i,r in rows('r09_a_capture.tsv'):
        add('r09_a_capture.tsv',i,r['case'],r['device'],CY+'#active-cycles',r['reference_record'],f"同名={r['literal_kernel_equal']}，同几何={r['literal_grid_block_cluster_equal']}；独立 instrumentation / reference")
    original=list(csv.DictReader((LOCAL/FRONT/'reference.tsv').open(),delimiter='\t'))
    refs={r['case']:(i,r) for i,r in rows('r09_a_reference.tsv')}
    for i,r in rows('r10_b_reference.tsv.gz'):
        key=r['key'];prev,a=refs[key];orig=original[prev-2];assert orig['case']==key and str(int(orig['cycles_median']))==a['sm__cycles_active.max_median'] and int(orig['cycles_min'])<=int(orig['cycles_median'])<=int(orig['cycles_max'])
        add('r10_b_reference.tsv.gz',i,r['id'],key,CY+'#active-cycles',f'r09_a_reference.tsv:{prev}','重查原作者 reference.tsv。唯一 case/ordinal/几何/三次 active.max 中位数；无原 rep 与每次 Session；版本为 suite 登记')
    for i,r in rows('r10_b_h3_observations.tsv.gz'):
        if r['view']=='moral_ncu':
            key=r['key']; report=next((q for _,q in rows('r11_b_reports.tsv') if q['report']==key),None)
            assert report
            anchor=(BF+'#one-launch' if report['family']=='BF16 GEMM' else BF+'#tma-byte-calibration' if report['family']=='TMA calibration' else AS+'#traffic-window')
            add('r10_b_h3_observations.tsv.gz',i,r['id'],key,anchor,report['previous_launch'],'R10 原字段与派生值回同一 launch，按 family 分到 BF16/校准/LDGSTS 或 UMMA')
    for i,r in rows('r08_b_flash_missing.tsv'):
        add('r08_b_flash_missing.tsv',i,r['pointer'],r['publisher_filename'],MX+'#missing-metrics',r['record'],'三处固定树未见相应原件；作者资源决策可另引，实际数字回原授权版本')
    dump('r11_b_h3.tsv.gz','earlier_table logical_line source_key original_case_or_source proposed_anchor readback disposition_and_limit',groups)
    print('H3 handoff',Counter(r[0] for r in groups))
def main():H2();H3()
if __name__=='__main__':main()
