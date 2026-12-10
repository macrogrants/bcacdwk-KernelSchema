"""Compare the corrected pages to fixed Git source, source-owned JSON, runner, and raw reference rows."""
import csv, hashlib,json,re,subprocess
from pathlib import Path
from collections import Counter
D=Path(__file__).resolve().parent;H=Path.home();W=H/'KernelSchema/gpu_wiki'
def text(p):return (W/p).read_text()
def row(p,a):return next(line for line in text(p).splitlines() if 'id="'+a+'"' in line)
def show(repo,rev,p):return subprocess.check_output(['git','-C',repo,'show',rev+':'+p],text=True)
p='programming/cute-cpp/b300-blockscaled-gemm-layout.md';new=text(p)
r='e8ecfad75b44d1ad56264f5001d877e9e47fe080';src=show(H/'atrex-kernel-agent/reference-projects/cutlass',r,'examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu')
assert all(x in new for x in ('(128,256,768)','(256,256,768)','Shape<int,int,_1>','(2,1,1)'))
assert all(x in row(p,'source-nv-cpp-p23') for x in ['59b61c60','2×4×1','128×128×768'])
assert len(re.findall(r'cluster_shape(?:_fallback)? = dim3\(2,1,1\);',src))==2
print('Q2','old fixed 128x128x768/2x4x1; e8ec 2 tiles mutable X,Y, default 2x1x1 both',sep='\t')
p='programming/cute-cpp/hopper-mma-operands.md';t=text(p)
for anchor in ('select-35756e71b2aa','select-c431719c86b6'):
 assert '| 32 | A、B |' in row(p,anchor)
assert len(re.findall(r'id="select-[^"]+"',t))==70 and 'MajorB' in t
print('Q5','2 separately labeled source rows; full A/B K-major predicates; cf. independent old/new 8 compiles',sep='\t')
p='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md';s=text(p).split('id="other-captures"')[1]
q=next((H/'gpu_wiki_collect_20261203/h3/junyimei').rglob('cfbi-decode-decision-record.json'))
j=json.loads(q.read_bytes());src=j['budget_table']['api_instances']['b300'];assert len(src)==2
for x in src:
 assert x['name'] in s and str(x['registers'])+' regs/thread' in s and str(x['ctas_per_sm'])+' CTA/SM' in s and 65536//(x['threads']*x['registers'])== x['ctas_per_sm']
assert 'device-query.md#' in s and 'ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json' in s and '六' in s
assert len([x for x in j['inputs']['ncu'] if x['name'].startswith('ncu-b300-19f6937')])==6
assert 'other-captures' in text('microbench/nvidia/B300/device-query.md')
print('FlashKDA','2/6 CTA/SM, two actual kernels, six missing names/sha, fixed public JSON and reciprocal links',sep='\t')
suites=W/'profile/nsight-compute/nvidia-sm103/2026.1.1.0';lines={};groups={}
for f in suites.glob('*-active-cycles.md'):
 for l in f.read_text().splitlines():
  if m:=re.search(r'<a id="[^"]+"></a> \[([A-Z0-9-]+)\]',l):
   assert m[1] not in lines;lines[m[1]]=l;groups[m[1]]=f.name
csv0=next((H/'gpu_wiki_collect_20261203/h3/CycleScope-project').rglob('reference.tsv'))
rr=list(csv.DictReader(csv0.open(),delimiter='\t'))
assert set(lines)=={r['case'] for r in rr} and len(lines)==500
def num(v):return f'{int(v):,}'
for i,r in enumerate(rr,2):
 l=lines[r['case']]
 assert '#L'+str(i)+')' in l
 assert r['launch_ordinal']+' · `'+'/'.join(r[x] for x in ('grid','block','cluster'))+'`' in l,(r['case'],l)
 assert num(r['cycles_median'])+'（'+num(r['cycles_min'])+'–'+num(r['cycles_max'])+'）' in l and num(r['sm_clock_khz']) in l
print('CycleScope reference',str(Counter(groups.values())),len(rr),sep='\t')
root=Path('/tmp/r18a_raw');tr=json.loads((root/'cycletree.json').read_bytes())['tree']
for f,p in [('flashmla.json','suites/blackwell/full_gpu/cases_flashmla.json'),('flashmla-run.py','suites/blackwell/runners/flashmla/run.py')]:
 b=(root/f).read_bytes();assert next(e['sha'] for e in tr if e['path']==p)==hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
runner=(root/'flashmla-run.py').read_text();assert 'B, S, Hq, Hkv, D = s' in runner and 'Sk = int(c.get("seqlen_k") or S)' in runner and 'B * Sk' in runner
cases=json.loads((root/'flashmla.json').read_text())['cases']
for c in cases:
 if c['kind'] not in ['dense_fwd','dense_bwd'] or c['id'] not in lines:continue
 b,s,q,k,d=c['shape'];sk=c.get('seqlen_k') or s;l=lines[c['id']]
 assert all(v in l for v in [f'B={b},',f'SQ={s},',f'SK={sk},',f'Hq={q},',f'Hkv={k},',f'D={d}'])
 if c['id']=='MLF-MLDENSE-FWD-C10':
  assert (b*s,b*sk,q,k,d,c['params']['causal'])==(15592,2048,16,4,128,False)
  print('A15',b,s,sk,b*s,b*sk,q,k,d,sep='\t')
