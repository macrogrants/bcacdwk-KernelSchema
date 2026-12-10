"""Offline crosschecks against fixed sources, no GPU or ATH backing files."""
import csv, hashlib, io, json, os, re, subprocess, sys, tempfile
from collections import Counter
from decimal import Decimal
from pathlib import Path

H=Path.home()
K=H/'KernelSchema'
W=K/'gpu_wiki'
D=Path(__file__).resolve().parent
C=H/'gpu_wiki_collect_20261203'
P='kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/'
H1='448ab852500e244b07dff024418c27e6d097f320'
old=H/'atrex-kernel-agent/reference-projects/cute-gemm'
cut=H/'atrex-kernel-agent/reference-projects/cutlass'
ex='examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu'
hdr='include/cute/arch/mma_sm90.hpp'
abi='e8ecfad75b44d1ad56264f5001d877e9e47fe080'
r14=Path('/tmp/gpu-r14-b-check.5CGjym')
h3=C/'h3'
ds=next((h3/'nvidia/cutlass').rglob('sm103_dense_blockscaled_gemm_persistent.py'))
sb=(h3/'local/r8-sm103/dsl')
study=next((h3/'Antoniomv7').rglob('study-20261021T202311Z'))
def run(*args,**kw):return subprocess.check_output(list(map(str,args)),**kw)
def git(repo,rev,path):return run('git','-C',repo,'show',f'{rev}:{path}')
def op(path):return git(K,H1,P+path)
def sha(b):return hashlib.sha256(b).hexdigest()
def log(i,msg):print(i,msg,sep='\t',flush=True)
# Compare a generated tail-pattern against the original CPU model, through normal Model.forward.
with tempfile.TemporaryDirectory() as tmp:
    pr=Path(tmp)/'reference.py'
    pr.write_bytes(op('problem/reference.py'))
    oracle="""import sys,runpy,torch
model=runpy.run_path(sys.argv[1])['Model']()
def operand(n,x,y):
    q=torch.tensor([x]*16+[y]+[0]*111,dtype=torch.uint8).repeat(n,1).view(torch.int8)
    s=torch.tensor([1.,2.]+[1.]*6).repeat(n,1)
    return q,s
a=operand(129,0xA2,0x42);b=operand(128,0x22,0x52);a[0][128,16]=0x62
d=torch.full((129,128),2.,dtype=torch.bfloat16)
ret=model(a,b,d,alpha=0.25,c=d)
assert ret is None and torch.all(d[:-1]==9) and torch.all(d[-1]==15)
print('all',d.numel(),'body=9 tail=15')
"""
    answer=run('/opt/venv/python3.13.12/bin/python','-c',oracle,pr,text=True).strip()
src=op('candidate/kernel.cu').decode()
assert all(t in src for t in ['K % 64 == 0','K2 % 16 == 0','N % 128 == 0','cc_major >= 10','(K % 256) == 0'])
cert=op('performance/CERTIFIED_BEST.json');selection=json.loads(op('performance/SELECTION.json'))
res=json.loads(op('performance/ncu/result.json'),parse_float=Decimal)
assert sha(cert)==selection['certificate_sha256'];j=json.loads(cert)
assert j['tree']==selection['candidate_tree']==res['formal_candidate_tree'] and j['fixed']['full_pass'] and j['domain']['full_pass']
log(1,answer+'; fixed heap/ABI guards/tree match')
main=git(cut,abi,ex).decode()
alt=next((h3/'nvidia/cutlass/59b61c606fe7aa4d33e60d3e6352cbfde98361c3').rglob('89_sm103_fp4_ultra_gemm.cu')).read_text()
assert 'Shape<cute::_256, cute::_256, Int<768>>' in main and 'Shape<int, int, cute::_1>' in main
assert 'Shape<cute::_128, cute::_128, Int<768>>' in alt and 'Shape<cute::_2, cute::_4, cute::_1>' in alt
log(2,run(r14/'scale',text=True).strip()+'; '+run(r14/'scale-roundtrip',text=True).strip().replace('\n',' / ')+'; distinct commits confirmed')
gate=next(b for b in (W/'programming/cute-dsl/b300-blockscaled-gemm.md').read_text().split('```python\n')[1:]).split('\n```')[0]
assert run(r14/'dsl-venv/bin/python','-c',gate,cwd=ds.parent,text=True).splitlines()[-1]=='True False False False'
for name,pc,suffix,cta,expected_scale in [('vs32-m128','2370','UTCOMMA',1,'2X'),('vs16-m128','2670','UTCOMMA.BLOCK16',1,'4X'),('vs32-m256','28d0','UTCOMMA.2CTA',2,'2X')]:
    path=sb/'sm_103a'/name
    cub=next(path.glob('*.cubin'));ptx=next(path.glob('*.ptx')).read_text()
    sa=run('cuobjdump','--dump-sass',cub,text=True)
    loc=re.search(r'/\*([0-9a-f]+)\*/\s+(?:@!?\w+\s+)?(UTCOMMA(?:\.\w+)*)\s',sa)
    assert (int(loc[1],16),loc[2])==(int(pc,16),suffix) and f'cta_group::{cta}.kind::mxf4nvf4.block_scale.scale_vec::{expected_scale}' in ptx
    if name=='vs32-m128':assert sha(cub.read_bytes())=='92620c7cb14259330327fe69289f4c53c8995cb3bebf2d12f9aa94627c423218'
for t in ['sm_103','sm_103f']:
    path=sb/t/'vs32-m128';assert 'OpError' in (path/'build.log').read_text() and not list(path.glob('*.cubin'))
log(3,'4 real CPU predicates + 3 cubin/PTX re-disassemblies + 2 frontend failure logs')
cpp=(W/'programming/sass/b300-blockscaled-mma.md').read_text().split('```python\n')[1].split('\n```')[0]
assert sha((r14/'103a.ptx').read_bytes())=='23f58b9dddfd83f2f3e847489bfa9eadb4cc73a0efa6524911f3ca59a33c6808'
assert sha((r14/'103a.cubin').read_bytes())=='013a901c9d00e8717112707155e0b1ede2b3a9788f71b4d16c1c64e5ce71f9f9'
assert sha((r14/'103f.cubin').read_bytes())=='5bedcfb5dc16cec5e69afd4851d79d8f08eb56a44bcfdd9c4fa889091c9f783c'
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp);(t/'103a.ptx').write_bytes((r14/'103a.ptx').read_bytes());(t/'103a.sass').write_bytes(run('cuobjdump','--dump-sass',r14/'103a.cubin'))
    v=run(sys.executable,'-c',cpp,cwd=t,text=True).splitlines();assert set(v)=={'d8ee41e53128 1 8 8 0xc080','bbdc42f373f6 2 8 8 0xf380'}
assert (r14/'103.log').read_text().count("Instruction 'tcgen05.mma' not supported")==16
log(4,'same name: '+', '.join(v)+'; generic 16 rejected; two pinned cubins checked')
rs_old=git(old,'37f3a01eeef7ac7f404343b2cc67e8f0c21018f2','3rd/cutlass/'+hdr).decode().splitlines()
rs_new=git(cut,abi,hdr).decode().splitlines()
assert 'MajorA ==' in rs_old[815] and any('MajorB ==' in s for s in rs_old[1107:1114]) and not any('Major' in l for l in rs_old[1147:1153])
assert all(any(a+' ==' in s for s in rs_new[6818:6826]) for a in ['MajorA','MajorB'])
log(5,'old RS ancestor MajorB=K + function MajorA=K; new RS inner A/B=K; both reject MN B')
sys.path.insert(0,'/opt/nvidia/nsight-compute/2025.4.1/extras/python')
import ncu_report
def rep(p):
    obj=ncu_report.load_report(str(p)); r=obj.range_by_idx(0);assert r.num_actions()==1
    return obj,r,r.action_by_idx(0)
keys=('dram__bytes_read.sum','dram__bytes_write.sum','gpu__time_duration.sum')
grows=list(csv.DictReader((study/'analysis/gemm_profile.csv').open()))
ha=[];rr=[]
for n,ns,gb in [('06',193408,5944.184),('07',121792,5041.932)]:
    p=next((study/'gemm-profile-hot').glob(n+'_*.ncu-rep'))
    obj,rg,act=rep(p);ms=[act[k] for k in keys];vals=[m.value() for m in ms]
    assert [m.unit() for m in ms]==['byte','byte','ns'] and vals[-1]==ns
    assert abs((vals[0]+vals[1])/ns-gb)<.00051
    worker=json.loads(p.with_suffix('.worker.json').read_text());ha.append(worker['operands_sha256'])
    assert set(worker['validation'][k] for k in ['first_launch','after_profiled_launch'])=={'PASS'}
    gr=grows[int(n)];assert abs(float(gr['graph_mean_kernel_time_us'])-({'06':183.684,'07':115.253}[n]))<.00051
    rr.append((n,tuple(map(int,vals)),round((vals[0]+vals[1])/ns,3)))
assert all(ha[0][k]==ha[1][k] for k in ['a','b'])
log(6,repr(rr)+' independently imported; graph and same AB verified')
pc=0x100055e3830;p=next((study/'campaign-1/ncu').glob('01_umma_2sm_n256_d256.ncu-rep'))
obj,rg,act=rep(p);info=act.source_info(pc)
assert info.file_name().endswith('umma_2sm.cu') and info.line()==83 and 'UTCBAR.2CTA.MULTICAST' in act.sass_by_pc(pc) and 'tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64' in act.ptx_by_pc(pc)
assert not any(k in act.metric_names() for k in keys[:2]) and not act[keys[2]].has_correlation_ids()
lob,lrg,la=rep(next((study/'campaign-1/ncu').glob('00_ldgsts_s2_bif16.ncu-rep')))
assert not any(la[k].has_correlation_ids() for k in keys)
p=next((study/'gemm-profile-hot').glob('00_*.ncu-rep'));ob,r,a=rep(p);b=0x10012b44b20
assert 'UTCHMMA.2CTA' in a.sass_by_pc(b) and not a.ptx_by_pc(b) and not a.source_info(b)
log(7,'2CTA commit PC 0x100055e3830 to source:83; UMMA no DRAM counters; LDGSTS all 3 metric correlations false; one BF16 missing source independently queried')
for case,want in [('0',1),('2',2)]:
    itr=csv.reader(io.StringIO(op(f'performance/ncu/{case}.csv').decode()))
    hdr0=next(r for r in itr if 'Kernel Name' in r);units=next(itr);assert 'dram__bytes_read.sum' not in hdr0 and 'dram__bytes_write.sum' not in hdr0 and 'sm__throughput.avg.pct_of_peak_sustained_elapsed' not in hdr0 and units[hdr0.index(keys[-1])]=='ns'
    data=[dict(zip(hdr0,r)) for r in itr];nv=next(k for k in hdr0 if 'Push/Pop_Range' in k)
    for i,x in enumerate(res['shapes'][case]['kernels']):
        rec=[r for r in data if re.search(r'\baka_capture_'+str(i)+r'\b',r[nv])]
        assert [r['Kernel Name'] for r in rec]==[r['name'] for r in x] and len(rec)==want
        u=[Decimal(r[keys[-1]].replace(',',''))/1000 for r in rec]
        assert all(abs(z-y['duration_us'])<Decimal('1e-9') for z,y in zip(u,x)) and abs(sum(u)-res['shapes'][case]['samples_us'][i])<Decimal('1e-9')
    assert len(res['shapes'][case]['kernels'])==5
assert not any(p.endswith(('.cubin','.ncu-rep','.sass')) for p in run('git','-C',K,'ls-tree','-r','--name-only',H1,'--',P,text=True).splitlines())
log(8,'case0/2: 5×1 and 5×2; ns to us per kernel, sum and missing keys/files verified; raw case values omitted')
text=git(H/'atrex-kernel-agent','ebce3d754c46287d8008352c0a012b12f4f0651c','gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md').decode().splitlines()
assert '412' in text[119] and '5.3' in text[119] and '206' in text[118]
log(9,f'FP8 {412/5.3:.1f}; BF16 {206/5.3:.1f} (FLOP/byte)')
from bs4 import BeautifulSoup
def part(k,tag):
    path=C/'h1/arxiv'/k/(k+'.html')
    return ' '.join(BeautifulSoup(path.read_bytes(),'html.parser').find(id=tag).stripped_strings)
ins=part('2512.02189v3','S6.T5');mem=part('2507.10789v2','S6.SS3.p3');glob=part('2507.10789v2','S6.SS4.p1')
assert all(n in ins for n in ['m64n128k16 Warp-group 64.0','m64n256k16 Warp-group 128.0']) and 'dependency-chain' in part('2512.02189v3','S6.SS1.p4')
assert all(n in mem for n in ['358 cycles','273 cycles','508 cycles','31 MB to 45 MB']) and all(n in glob for n in ['876.7','71 MB','658.7'])
log(10,'three exact paper locations + dependency-chain method; per-card values confirmed')
cs=next((h3/'CycleScope-project').rglob('reference.tsv'));x=list(csv.DictReader(cs.open(),delimiter='\t'));f=next(r for r in x if r['case']=='CUF-DSL-BS-SM103-C04')
assert len(x)==500 and len({r['case'] for r in x})==500 and [f[k] for k in ['cycles_min','cycles_median','cycles_max','launch_ordinal','grid','block','cluster','sm_clock_khz']]==['32772','33190','33219','17','2x4x15','224x1x1','2x4x1','1923304']
log(11,'500 unique; selected ordinal 17, min/med/max 32772/33190/33219, 1923304 kHz')
ath=H/'athanor';assert run('git','-C',ath,'rev-parse','HEAD',text=True).strip()=='4b36474c3b9525e96d13427d5a241792c306bb60'
for form,want in [('ss',2290.0),('ts',2048.3)]:
    j=json.loads(run('bash',ath/'b300kb/tools/query.sh','derive','peak_tflops','--precision','bf16','--operand-form',form))
    assert str(want) in str(j['gemm_peak_by_operand_form']) and j['inputs']['sm_count']['value']==148 and j['inputs']['tensor_ghz']['value']==1.902
ver=json.loads(run('bash',ath/'b300kb/tools/query.sh','verify','--group','anchors',env={**os.environ,'PATH':'/opt/venv/python3.13.12/bin:'+os.environ['PATH']}));assert ver['ok'] and ver['atoms']==6219 and ver['atoms_pending_review']==42
log(12,'2 permitted derive results and verify --group anchors: 6177 probe + 42 pending')
