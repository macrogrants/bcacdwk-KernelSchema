"""Verify formal coverage in the rendered reader tree, hash its A pages, and derive source deltas."""
from r16_a_measurements import *
import datetime,html
from urllib.parse import urlsplit,unquote
from collections import deque
from r15_a_check import MarkdownIt,Page
from r15_a_check import check as original_check
import r15_a_check
extras={'hardware/nvidia/RTX-3080-Laptop_hardware_datasheet.md','microbench/nvidia/B200/flashinfer-operator-windows.md','microbench/nvidia/H200/ffpa-attention.md','microbench/nvidia/L20/attention.md','microbench/nvidia/L20/sgemm-windows.md','microbench/nvidia/RTX-3080-Laptop/attention.md','microbench/nvidia/RTX-4090/attention.md'}
def run():
    baseline={r['page']:r for r in rows('r15_a_pages.tsv')}
    actual={p.relative_to(W).as_posix() for top in ('hardware','microbench') for p in (W/top).rglob('*') if p.is_file()}
    assert set(baseline)|extras==actual
    parser=MarkdownIt('commonmark',{'html':True}).enable('table')
    graph={};ids={};links={};states=[];scope={}
    for p in W.rglob('*.md'):
        adr=p.relative_to(W).as_posix();pg=Page();raw=p.read_bytes();pg.feed(parser.render(raw.decode()))
        if adr in actual:assert len(pg.ids)==len(set(pg.ids)),adr
        ids[adr]=set(pg.ids);href=[];graph[adr]=set();links[adr]=[]
        for u in pg.links:
            a=urlsplit(u)
            if a.scheme or a.netloc:continue
            path=os.path.normpath(os.path.join(os.path.dirname(adr),unquote(a.path))) if a.path else adr
            href.append((path,a.fragment));graph[adr].add(path)
        links[adr]=href
        if adr in actual:
            sha=hashlib.sha256(raw).hexdigest();orig=baseline.get(adr,{}).get('sha256','')
            states.append((adr,len(raw),len(ids[adr]),sha,orig,'新增原卡专题' if not orig else '原页相同' if sha==orig else '原页补正文或更正回源'))
    def target(a):
        p,sep,i=a.partition('#')
        assert p in ids and (not sep or i in ids[p]),a
    for adr in actual:
        for path,frag in links[adr]:target(path+('#'+frag if frag else ''))
    visited={'README.md'};q=deque(visited)
    while q:
        for dep in graph[q.popleft()]:
            if dep not in visited and dep in graph:q.append(dep);visited.add(dep)
    assert actual<=visited,actual-visited
    out('r16_a_pages.tsv','page bytes rendered_anchors sha256 r15_sha256 change',sorted(states))
    oldrows=r15_a_check.rows
    r15_a_check.rows=lambda f:list(rows('r16_a_pages.tsv')) if f=='r15_a_pages.tsv' else oldrows(f)
    original_check(W,True)
    pk={(z['input_table'],z['physical']):z for z in rows('r16_a_measured_positions.tsv.gz')};stud={}
    for f in ('r16_a_research_members.tsv','r16_a_more_study_members.tsv','r16_a_cula_members.tsv','r16_a_card_case_members.tsv'):
        for z in rows(f):
            assert z['member'] not in stud;stud[z['member']]=z
    delta=[]
    for r in rows('r15_b_release_members.tsv.gz'):
        prior=r['editorial_state'];key=(r['underlying_table'],r['physical']);z=pk.get(key)
        if z:primary=z['reader_primary'];ev=z['path']+':'+z['source_line'];dig=z['line_sha256']
        elif r['member'] in stud:
            z=stud[r['member']];primary=z['reader_primary'];ev=z['path']+':'+z['original_line'];dig=z['sha256']
        else:continue
        for a in primary.split(' | '):target(a);assert a.partition('#')[0] in visited,a
        delta.append((r['member'],*key,prior,z['repo'],z['revision'],ev,z['blob'],dig,z['rights'],primary))
    counts=Counter(r[3] for r in delta);assert counts['① 已确认可写未写']==109
    out('r16_a_h1_delta.tsv.gz','member source_table table_row prior_status repo revision physical_origin blob line_sha256 rights formal_primary',delta)
    for f,k in [('r16_a_acceptance.tsv','formal_answer'),('r16_a_old_intervals.tsv','reader_primary')]:
        for r in rows(f):
            for a in r[k].split(' | '):target(a);assert a.partition('#')[0] in visited
    union=list(rows('r15_a_ath_union.tsv.gz'));assert len(union)==len({r['uid'] for r in union})==4902
    for r in union:
        for k in ('A_route','B_route'):
            if r[k]:target(r[k]);assert r[k].partition('#')[0] in visited
    named=sum(bool(r['A_route'] or r['B_route']) for r in union)
    out('r16_a_ath_final.tsv.gz','uid A_route B_route grade original_citation reason',[(r['uid'],r['A_route'],r['B_route'],r['grade'],r['citation'],r['reason_if_no_body']) for r in union])
    print('H1 decisions',counts,'H2 identities',len(union),'H2 with reader destinations',named)
    print('formal text',len(states),'pages',sum(r[1] for r in states),'bytes',sum(r[2] for r in states),'anchors',Counter(r[5] for r in states))
if __name__=='__main__':run()
