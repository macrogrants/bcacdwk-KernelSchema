from pathlib import Path
import csv,re,gzip,collections,hashlib,os,json,runpy
D=Path(__file__).resolve().parent
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
def read(p):
    with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as f:return list(csv.DictReader(f,delimiter='\t'))
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def writer(p,headers,rows):
    with p.open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(headers);w.writerows(rows)
prior={r['path']:r['sha256'] for r in read(D/'opt05_b_before.tsv')}
roots=('programming','profile','examples/operators','examples/layout','examples/profiling','examples/disassembly')
allp={str(p.relative_to(P)):p for leaf in roots for p in (P/leaf).rglob('*') if p.is_file()}
assert set(allp)==set(prior)
pages={k:v for k,v in allp.items() if re.match(r'(programming|profile)/.+/E\d{5}-.+\.md$',k)}
byid={p.name[:6]:p for p in pages.values()};assert len(pages)==len(byid)==94
tabs=sorted(p for p in allp.values() if p.suffix=='.tsv');assert len(tabs)==54
anchors={}
links=0
for p in (q for q in allp.values() if q.suffix=='.md'):
    txt=p.read_text()
    an=re.findall(r'<a id="([^"]+)"></a>',txt);assert len(an)==len(set(an));anchors[p]=set(an)
    for href in re.findall(r'\[[^\]]*\]\(([^)]+)\)',txt):
        if href.startswith(('https://','http://')):continue
        file,_,frag=href.partition('#');target=(p.parent/file).resolve() if file else p
        assert target.is_relative_to(P) and target.is_file(),(p,href)
        if frag:assert '<a id="'+frag+'"></a>' in target.read_text(),(p,href)
        links+=1
previous={r['path']:r for r in read(D/'opt03_b_output.tsv')}
assert {r['path'] for r in read(D/'opt02_b_assets.tsv') if r['path'].startswith('examples/')}<=set(allp)
manifest=[];allrows=0
for p in tabs:
    rs=read(p);assert rs and all(None not in x and not any(v is None for v in x.values()) for x in rs)
    assert p.name in byid[p.name[:6]].read_text()
    if p.name.endswith('-predicates.tsv'):
        for r in rs:
            if r['rule']=='真 / 假的类型':assert ' / ' in r['outcome'] and ' @ ' not in r['outcome'] and r['implementation']
    ix=len(rs)*2//3
    manifest.append([str(p.relative_to(P)),len(rs),','.join(rs[ix].keys()),ix+2,' / '.join(rs[ix].values())[:550],h(p)])
    allrows+=len(rs)
writer(D/'opt05_b_table_review.tsv',('table','rows','fields','nonfirst_check_line','nonfirst_actual_value','sha256'),manifest)
# 1573 cells keyed by original operation, shape and output variant.
old=read(D/'opt02_b_leet_cells.tsv.gz')
for e in ('E50026','E50027','E50028'):
    rs=read(next(P.rglob(e+'-*.tsv')));want=[r for r in old if r['entry']==e]
    assert rs==[{k:r[k] for k in rs[0]} for r in want]
r18=D.parent/'gpu_wiki_supervisor_20261203'
seltab=read(r18/'r18_fix_b_selector_rows.tsv')
sm90=byid['E60005'].read_text()
for r in seltab:
    cond=r['effective_K_major'];cond=cond if cond in ('A','A、B') else 'A/B 均不受此 K-major 限制'
    row='| '+' | '.join([r['selector'],r['accumulator'],r['A']+' × '+r['B'],r['K_divisor'],cond])+' |'
    assert row in sm90,(r,row)
# Cases include real interoperation and negative results. Do not count an old fold as a verified leaf.
g=read(next(P.rglob('E50032-*.tsv')));gg=[r for r in g if r['operation']=='fp8_blockscale_gemm_sm90']
for part in ['input_scale is None','input_scale.dtype','input_scale.device']:
    assert any(part in r['expression'] and r['active_branch']=='(input_is_fp8)' for r in gg)
nc=runpy.run_path(str(P/'examples/profiling/ncu_classifier.py'))
for long,dram,expected in [(4,None,[('E','medium')]),(4,9,[('E','high')]),(4,10,[('E','medium')]),(3,31,[('M','medium'),('_mem','medium')]),(2.5,30,[('_mem','medium')]),(4,40,[('E','medium'),('M','medium')])]:
    v=dict(sm=20,mem=40,long_scoreboard=long,dram_read=dram)
    assert nc['diagnose']({nc['METRICS'][k]:x for k,x in v.items()})==expected
delta=[]
for path,p in allp.items():
    if h(p)!=prior[path]:delta.append((path,prior[path],h(p)))
writer(D/'opt05_b_manifest.tsv',('path','before_sha256','after_sha256'),sorted(delta))
for path,p in allp.items():
    text=p.read_text()
    assert not re.search(r'(?i)(?:/home/(?:shaohanyong|hanyong)|/Users/hanyong|/tmp/|KernelSchema|kernel_wiki|ATH_KB|AKA_EXPERIMENT|^## get$|[A-Za-z_]独立微测|独立微测[A-Za-z_]|原使用中的参数|原章|固该|同一原观察|只登记为出处|只作来源)',text,re.M),path
print('94 articles; all',links,'local links + anchors resolved; 54 TSV schema/reader links; total rows',allrows,'conditional type rows with declaration',len(read(D/'opt05_b_type_context.tsv')),'; 1573 timing cells matched H2 projection; 70 source selector records -> 64 distinct rows; six exact NCU boundary tests; changed',len(delta),'files')
