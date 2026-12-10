"""Reconcile the selected R16 physical rows to original R3, R11 and formal page anchors."""
import collections
import csv
import re
from r16_scope_max1_select import *

ms=list(rows('r16_scope_max1_members.tsv.gz'))
m_byid={int(m['member']):m for m in ms}
assert len(ms)==len(m_byid)
r3=defaultdict(lambda:defaultdict(list));r11=defaultdict(lambda:defaultdict(list))
for m in ms:
    r3[m['R3_table']][int(m['R3_physical'])].append(m)
    for d in m['exact_R11_dependencies'].split(','):
        if d:
            n,k=d.split(':')
            r11[n][int(k)].append(m)
def physical_rows(name):
    p=D/name
    with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as f:
        reader=csv.DictReader(f,delimiter='\t')
        fields=reader.fieldnames
        while True:
            start=reader.line_num+1
            try:r=next(reader)
            except StopIteration:return
            yield start,r

checks=[];positions=[]
for t,indices in r3.items():
    done=set()
    for k,q in physical_rows(t):
        if k not in indices:continue
        done.add(k)
        for m in indices[k]:
            ok=(q['blob']==m['blob'] and q['line']==m['start'] and q['end']==m['end'])
            assert ok,(t,k,q,m)
            if t=='r03_b_contracts.tsv.gz':
                assert q['canonical_path']==m['path']
            else:
                assert q['path']==m['path']
    assert done==set(indices)
    checks.append(('R3 blob+路径/规范文件+start+end',t,len(done),sum(map(len,indices.values()))))
for t,indices in r11.items():
    done=set();counts=Counter()
    for k,q in physical_rows(t):
        if k not in indices:continue
        done.add(k)
        points=set()
        for tok in re.split(r'[,;|\s]+',q['line_intervals']):
            if not tok: continue
            z=tok.split('-');points.update(range(int(z[0]),int(z[-1])+1))
        for m in indices[k]:
            ok=q['blob']==m['blob'] and q['path']==m['path'] and int(m['start']) in points
            # Some R11 entries canonicalize across parents. The actual table's canonical repo is retained.
            counts[(ok,q['fixed_repo']==m['repo'])]+=1
            positions.append((m['member'],t,k,q['id'],q['fixed_repo'],q['path'],q['blob'],q['line_intervals'],q['technical_subject'],int(ok),int(q['fixed_repo']==m['repo'])))
    assert done==set(indices)
    for (ok,same),num in counts.items():
        checks.append(('R11 原行匹配='+str(ok)+' 同仓位='+str(same),t,len(indices),num))
    assert all(ok for ok,same in counts)
dump('R11.tsv.gz','member table physical selector_id R11_fixed_repo path blob source_intervals R11_subject same_blob_path_line same_parent',positions)
for f in rows('r16_scope_max1_facts.tsv'):
    path=f['existing_page_or_source_role']
    if not path.startswith('programming/'):continue
    want,*anchor=path.split('#')
    text=(D.parent.parent/'gpu_wiki'/want).read_text()
    assert not anchor or 'id="'+anchor[0]+'"' in text
checks.append(('正文定位，可达文件与既有具名锚','r16_scope_max1_facts.tsv',sum(f['existing_page_or_source_role'].startswith('programming/') for f in rows('r16_scope_max1_facts.tsv')),0))
fp=defaultdict(dict)
for m in ms:
    if m['fact']!='fp-class':continue
    ss=source(m['repo'],m['blob']).splitlines(); l=int(m['start']);family=next(re.search(r'void test_(\w+)\(',s)[1] for s in ss[:l][::-1] if re.search(r'void test_(\w+)\(',s))
    g=re.search(r'static_assert\((!?)(?:cuda::std::)__is_(\w+)_v<([\w ]+)>\);',ss[l-1])
    assert g;fp[family][(g[3],g[2])]=int(g[1]!='!')
header=['std_fp','ext_nv_fp','ext_compiler_fp','ext_cccl_fp','ext_fp','fp']
fpout=[]
for family,grid in fp.items():
    assert len(grid)==24
    for cv in ('T','const T','volatile T','const volatile T'):
        flags=[grid[cv,tag] for tag in header]
        assert flags==[grid['T',tag] for tag in header]
        fpout.append((family,cv,*flags))
assert len(fpout)==16
dump('fp_matrix.tsv','function cv '+' '.join(header),fpout)
checks.append(('四类 × 四 cv × 六 predicates','r16_scope_max1_fp_matrix.tsv',16,96))
c=list(rows('r16_scope_max1_conv_cases.tsv.gz'));assert len({x['case'] for x in c})==len(c)
for x in c:
    if x['closed']!='1':continue
    assert all(x[y] for y in ('guard','operator','main_A_B_acc','epilogue_C_D','tile_cluster_stage_schedule','TestAllConv_calls','testbed_blob','ConvProblemShape_blob'))
for x in ms:
    if not x['proposed_role'].startswith('② 无消费者'):continue
    assert x['detail']=='ElementOut'
    # A direct independent single-token occurrence count within the entire raw test body
    # gives the stronger certificate for each of the 308 here.
    this=next(q for q in c if q['case']==x['case_or_scope'])
    s=strip_comments('\n'.join(source(x['repo'],x['blob']).splitlines()[int(this['start'])-1:int(this['end'])]))
    assert len(re.findall(r'\bElementOut\b',s))==1
checks.append(('ElementOut 在完整单测体中恰出现一次','r16_scope_max1_conv_cases.tsv.gz',sum(x['proposed_role'].startswith('② 无消费者') for x in ms),0))
summary=Counter();ids=set()
for r in rows('r16_b_h1.tsv.gz'):
    summary[r['status']]+=1
    i=int(r['member'])
    if i in m_byid:
        x=m_byid[i];ids.add(i)
        assert (r['repo'],r['path'],r['blob'],r['line'])==(x['repo'],x['path'],x['blob'],x['start'])
        assert r['status'].startswith('③')
assert ids==set(m_byid)
checks.extend((state,'r16_b_h1.tsv.gz',n,0) for state,n in summary.items())
dump('checks.tsv','check table independent_rows member_links',checks)
print('verified',len(ms),'R3 links,',len(positions),'R11 exact selected-member edges,',len({r[2] for r in positions}),'distinct R11 records,',len(c),'conv test bodies')
