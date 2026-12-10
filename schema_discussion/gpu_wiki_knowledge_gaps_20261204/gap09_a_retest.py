"""Compare the corrected standalone export with the fixed H800/cuLA/MI355X tables."""
import csv, hashlib, re, subprocess, sys
from pathlib import Path
D=Path(__file__).resolve().parent;W=Path(sys.argv[1]);prev=Path('/var/tmp/gpu-wiki-gap08-release.ExJWR1cf/gpu_wiki')
mounts={r['mount']:r for r in csv.DictReader(open(D/'gap01_a_mounts.tsv'),delimiter='\t')}
def source(m,p,pin=None):
    r=mounts[m];return subprocess.check_output(['git','--no-optional-locks','-C',str(Path(r['read_from']).expanduser()),'show',(pin or r['pin'])+':'+p]).decode()
def body(e):return next(W.rglob(e+'-*.md'))
def read(e):return body(e).read_text()
out=[]
def add(k,old,where,new):
    out.append([k,old,where,new])
g=read('E21701')
for typ,path in [('FP16','benchmark/matmul/README.md'),('FP8','benchmark/matmul_fp8/README.md')]:
    t=source('reference-projects/tilelang',path)
    rows=re.findall(r'^\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|$',t,re.M)
    for k,lat,flops in rows:
        assert lat in g
        assert abs(2*8192**2*int(k)/float(lat)*1e-9-int(flops))<1
    add(typ+' GEMM seven K','R08 missing','E21701#h800-sxm-gemm',f'{len(rows)} fixed source pairs; endpoints {rows[0]} / {rows[-1]}; seconds/milliseconds preserve both readings')
m=read('E10009'); s=source('reference-projects/tilelang','benchmark/mamba2/README.md'); rows=re.findall(r'^\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|$',s,re.M)
for n,lat,f in rows:
    assert lat in m and f in m
assert 'H100' in m and 'H800' in m and 'CC0' in m; add('Mamba2, six lengths','R08 missing','E10009#h800-sxm-chunk-scan',f'8*1024*80*64*(256+2*128)={8*1024*80*64*512}; 127.070 vs 126.477. figure text H800, surrounding alt H100; no matched run id')
r=source('.','gpu-wiki/docs/amd/cdna4/ref-docs/cdna4-fp8-gemm-optimization.md','ebce3d754c46287d8008352c0a012b12f4f0651c'); amd=read('E21504').replace(',','')
rows=re.findall(r'^\|[^\n|]+\|\s*\**([\d.]+)\**\s*\|\s*\**([\d.]+)\**\s*\|\s*\**(4096|8192)\**\s*\|',r,re.M)
assert len(rows)==13
for lat,f,n in rows:assert lat in amd and f in amd,(lat,f)
add('MI355X four phases, 13 stages','R08 lacked service phases and this run','E21504',f'13 original pairs; lanes 0 and 4 touch bank0 in different phases; lanes 0 and 12 same phase read distinct word at 0/256. Direct 0.271 ms vs swizzle .276 ms +{(.276/.271-1)*100:.2f}%. No shared-counter claim.')
kp=body('E50010');kda=kp.read_text(); joined=kda+'\n'+'\n'.join(p.read_text() for p in kp.parent.glob('E50010*.tsv'))
for file,board in [('BENCHMARK_KDA_DECODE_H203E.md','H20-3e'),('BENCHMARK_KDA_DECODE_GB200.md','GB200')]:
    table=source('reference-projects/cuLA',file); rows=re.findall(r'^\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*\*\*([\d.]+)x\*\*\s*\|\s*\*\*([\d.]+)x\*\*\s*\|$',table,re.M)
    attachment=kp.with_name('E50010-kda-decode-layout-times.tsv')
    records=[a for a in csv.DictReader(attachment.open(),delimiter='\t') if a['device']==board]
    assert len(rows)==len(records)==24
    fields=['N','cula_v_last_ms','cula_k_last_ms','fla_v_last_ms','reported_fla_over_cula_v','reported_fla_over_cula_k']
    for i,(native,rec) in enumerate(zip(rows,records)):
        assert rec['H']==str([8,32,64][i//8]) and rec['T']=='1' and rec['HV']==rec['K']==rec['V']=='128'
        assert tuple(map(float,native))==tuple(float(rec[k]) for k in fields),(board,i)
    assert board in joined; add(board+' decode','R08 v/k cuLA only','E50010#kda-decode-fla-layouts',f'source rows {len(rows)}; v and k both divided into same FLA v time; source range shown {rows[0][-2:]}/{rows[-1][-2:]}')
assert all(a in read('E10001') for a in ['fp4-operand-peak','1.902','8,196.7','ss-ts-peak'])
add('FP4 model','ambiguous FP4 following INT8 heading','E10001#fp4-operand-peak',f'9164*64.4/72≈{9164*64.4/72:.2f} TFLOP/s; 148 SM and 1.902 GHz; SS/TS and HGX name separated')
assert 'layout-f' in read('E80007') and 'F8− 行标记' not in read('E80007')
add('M64 row tag','F8− ambiguous dtype','E80007#layout-f / E20006','m=37 maps to TMEM 69 or 85; tag belongs to D-row probe; no reported dtype for row tag')
assert '573.36' in read('E40019');add('B300 NCU normalizer','simultaneous-resident interpretation ambiguous','E40019#shared-stride-reference','stall accumulated over time, scaled by issuing; 573.36 cannot signify 573 simultaneously resident warps')
with (D/'gap09_a_retest.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['问题','原导出表现','修后落点','独立复测']);w.writerows(out)
for p in sorted(W.rglob('*')):
    if p.is_file() and (prev/p.relative_to(W)).is_file() and p.read_bytes()==(prev/p.relative_to(W)).read_bytes():continue
    if p.is_file():print(p.relative_to(W))
print(len(out),'substantive tests')
