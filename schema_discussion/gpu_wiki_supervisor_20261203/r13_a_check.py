"""Audit a discussion handoff. With --wiki, test actual published Markdown and report omissions."""
import argparse
import csv
import gzip
import re
from collections import Counter,defaultdict
from pathlib import Path
from r13_a_plan import A_INPUTS,B_INPUTS,rows,ROOT,CARD,INS,MEM,WARP,H100MIX

A_PATH=re.compile(r'(?:hardware/[a-z0-9-]+/[A-Za-z0-9-]+_hardware_datasheet|microbench/[a-z0-9-]+/[A-Za-z0-9-]+/[a-z0-9-]+)\.md#[a-z0-9]+(?:-[a-z0-9]+)*$')
DOC_ANCHOR=re.compile(r'<(?:a|span)\b[^>]*\b(?:id|name)=["\']([^"\']+)["\'][^>]*>(?:</(?:a|span)>)?',re.I)
SOURCES=[f'r10_a_{s}.tsv' for s in A_INPUTS]+[f'r10_b_{s}.tsv.gz' for s in B_INPUTS]

def audit():
    rs=list(rows('r13_a_records.tsv.gz'));ids={r['row_id']:r for r in rs};ps={r['source_line']:r for r in rs};assert len(ids)==len(ps)==len(rs)==58628
    for file in SOURCES:
        with (gzip.open if file.endswith('gz') else open)(ROOT/file,'rt') as h:
            rd=csv.DictReader(h,delimiter='\t');_=rd.fieldnames
            while True:
                i=rd.line_num+1
                try:r=next(rd)
                except StopIteration:break
                assert ps[f'{file}:{i}']['row_id']==r['id'], (file,i)
    secs={r['formal_anchor']:r for r in rows('r13_a_sections.tsv.gz')}
    for r in rs:
        a=r['formal_anchor']
        assert all(r[x] for x in ('row_id','source_line','paragraph_or_table_row','supported_statement_or_reason','short_evidence','role','rights')),r['row_id']
        if a.startswith(('hardware/','microbench/')):assert A_PATH.fullmatch(a) and a in secs,a
        if r['role'].startswith('合并') or r['role']=='重复样本归组':
            assert r['primary_id'] in ids or r['primary_id']==r['row_id']
            assert a==ids[r['primary_id']]['formal_anchor'],r['row_id']
        assert not a or (a.startswith(('hardware/','microbench/','programming/','profile/')) and '#' in a),a
    for a,r in secs.items():assert A_PATH.fullmatch(a) and all(r[x] for x in ('reader_question','placement','worked_answer_or_field','short_example_proof')),a
    for i in range(9,13):
        r=ps[f'r10_b_h1.tsv.gz:{i}'];assert r['formal_anchor']==H100MIX and r['original_label'].startswith('H100') and 'QUACK-H100' in r['r12_decisions']
    ww=[ps[f'r10_b_h1.tsv.gz:{n}'] for n in range(220,235)]
    assert Counter(r['role'] for r in ww)=={'原表未给':3,'表头合并':5,'收录':7}
    assert all(' W' in r['supported_statement_or_reason'] and ('5080' in r['original_label'] or 'PCIe' in r['original_label']) for r in ww if r['role']=='收录')
    assert all(x in ids['PCI-CASE']['supported_statement_or_reason'] for x in ('NVIDIA L20','ext','无完整匹配','SXM6 AC'))
    assert len([r for r in rs if r['role']=='模型坐标'])==12344
    moral=[r for r in rs if r['role']=='重复样本归组'];assert len(moral)==15660 and len({r['primary_id'] for r in moral})==42
    assert all('r12_a_moral_groups.tsv:' in r['short_evidence'] and ids[r['primary_id']]['role']=='工况统计列' for r in moral)
    vv=list(rows('r13_a_variants.tsv'));assert len({r['variant'] for r in vv})==len({r['anchor'] for r in vv})==144 and all(r['anchor'] in secs for r in vv)
    assert sum('measured' in r['evidence'] for r in vv)==108 and sum('blocked' in r['evidence'] for r in vv)==2 and sum(bool(r['independent_operands']) for r in vv)==34
    tt=list(rows('r13_a_transfers.tsv.gz'));assert len({r['case_key'] for r in tt})==367 and all(r['anchor'] in secs for r in tt)
    assert all(r['short_link'] and r['method'] and r['operand_pattern_alignment'] and r['operation'] for r in tt)
    assert {r['case_key'] for r in tt}=={r['id'] for r in rows('r10_b_transfer.tsv')}
    native=list(rows('r13_a_upstream.tsv.gz'));rr=[r for r in native if r['source_line'].startswith('r10_b_h2_coverage.tsv.gz:')]
    assert len(rr)==len({r['key'] for r in rr})==4842 and {r['key'] for r in rr}=={r['atom'] for r in rows('r10_b_h2_coverage.tsv.gz')}
    assert all(not r['formal_anchors'] for r in rr if r['key'].startswith('pr:'))
    assert sum(int(re.search(r'差 (\d+)',r['usable_statement_or_disposition'])[1]) for r in native if r['source_line'].startswith('r06_a_topic_coverage.tsv:'))==1377
    assert [len([r for r in native if r['source_line'].startswith(f+':')]) for f in ['r09_b_h1_knowledge.tsv.gz','r09_b_h1_board_cells.tsv','r09_b_h3_facts.tsv','r09_a_candidates.tsv']]==[5550,735,200,19]
    for r in native:
        for a in r['formal_anchors'].split(' | '):
            if a.startswith(('hardware/','microbench/')):assert a in secs,(r['source_line'],a)
    cc=list(rows('r13_a_corrections.tsv.gz'));assert len({r['binding'] for r in cc})==2887
    issue_ids={r['decision'] for r in cc}|{d for r in rs for d in r['r12_decisions'].split('|') if d}
    assert issue_ids=={r['id'] for r in rows('r12_a_decisions.tsv')}
    assert len({(r['binding'],r['decision']) for r in cc})==len(cc)
    for r in cc:
        assert r['primary_proof'] and r['applies_to'] and r['field_statement']
        a=r['relevant_anchor']
        if a.startswith(('hardware/','microbench/')):assert a in secs,(r['original'],a)
    pages=list(rows('r13_a_pages.tsv'));assert set(r['page'] for r in pages)=={a.split('#')[0] for a in secs}
    print('R10 physical IDs',len(rs),'variants',len(vv),'transfer cells',len(tt),'ATH native IDs',len(rr),'R12 binding pairs',len(cc),'planned pages',len(pages),'paragraph/table-row anchors',len(secs))
    print('Destinations',dict(Counter((r['formal_anchor'].split('/')[0] or 'explicit reason') for r in rs)))
    return secs

def actual(root,secs):
    problems=[]
    for file in sorted({a.split('#')[0] for a in secs}):
        p=root/file
        if not p.is_file():problems.append('缺页 '+file);continue
        content=p.read_text(); name_to_positions=defaultdict(list)
        for m in DOC_ANCHOR.finditer(content):name_to_positions[m[1]].append(m.end())
        for m in re.finditer(r'^#{1,6}\s+([a-z0-9]+(?:-[a-z0-9]+)*)\s*$',content,re.M):name_to_positions[m[1]].append(m.end())
        for a in sorted(k for k in secs if k.split('#')[0]==file):
            matches=name_to_positions[a.split('#')[1]]
            if len(matches)!=1:problems.append(('缺锚 ' if not matches else '重复锚 ')+a);continue
            pos=matches[0];next_anchor=DOC_ANCHOR.search(content,pos)
            segment=content[pos:next_anchor.start() if next_anchor else None]
            payload=re.sub(r'^\s*(?:#{1,6}\s+.*|---+|<[^>]+>)\s*$','',segment,flags=re.M)
            if not re.search(r'[\u4e00-\u9fffA-Za-z0-9]',payload):problems.append('锚后无可读正文 '+a)
    if problems:
        for problem in problems:print(problem)
        raise SystemExit(1)
    print('已在实际 Wiki 找到全部规划页和锚，锚后均有文字。事实及适用性的核对仍须按逐行原件完成。')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--wiki',type=Path);options=parser.parse_args()
    sections=audit()
    if options.wiki:actual(options.wiki,sections)
