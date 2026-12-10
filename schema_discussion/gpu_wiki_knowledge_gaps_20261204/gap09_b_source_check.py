"""R09 B independent source measurements. Usage: python3 -B gap09_b_source_check.py <wiki-root>."""
from pathlib import Path
from collections import Counter
import sys, subprocess, json, csv, ast, hashlib, io, re, tempfile, dataclasses
W=Path(sys.argv[1]); D=Path(__file__).resolve().parent; H=Path.home(); C=H/'gpu_wiki_gap_collect_20261204'
A=H/'atrex-kernel-agent'; SDK=Path('/opt/nvidia/nsight-compute/2025.4.1'); CUDA=Path('/usr/local/cuda-13.1/bin')
ncu=SDK/'ncu'
sys.path.insert(0,str(SDK/'extras/python'))
import ncu_report

def h(b):return hashlib.sha256(b).hexdigest()
def run(cmd):return subprocess.check_output(cmd)
def tab(file):return list(csv.DictReader(file.open(),delimiter='\t'))
def wiki(glob):return next(W.rglob(glob))
def out(k,s,e):print(k,s,str(e).replace('\n',' | '),sep='\t',flush=True)
def getfile(k,p):
 r=mount[k];return run(['git','-C',Path(r['read_from']).expanduser(),'show',r['pin']+':'+p])
mount={r['mount']:r for r in tab(D/'gap01_a_mounts.tsv')}
print('source_question\tidentity\tresult',flush=True)
old=mapping=H/'athanor/b300kb/tools/query.sh'
for q in ['m:wf_metric_calibration/bank_conflicts','m:wf_metric_calibration/tensor_pct_elapsed','q:arch/scheduler_sharing.issue_rate_threshold','f:tcgen05_ld/M063']:
 v=run(['bash',old,'get',q]);j=json.loads(v);assert j['found'];out('formal ATH get',q,(h(v),j.get('confidence'),j['citation'],str(j.get('value',''))[:300]))
eight={'l1tex__data_bank_conflicts_pipe_lsu_mem_shared.sum','l1tex__data_pipe_lsu_wavefronts_mem_shared.sum','smsp__thread_inst_executed_per_inst_executed.ratio','smsp__sass_average_branch_targets_threads_uniform.pct','l1tex__t_requests_pipe_lsu_mem_global_op_atom.sum','l1tex__t_requests_pipe_lsu_mem_global_op_red.sum',*['sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_'+k for k in ['active','elapsed']]}
def action(path):
 rep=ncu_report.load_report(str(path));assert len(rep)==len(rep[0])==1
 return rep[0][0]
def val(a,k):return a.metric_by_name(k).value()
def session(p):
 s=run([ncu,'--import',p,'--page','session']).decode();return re.search(r'Nsight Compute Target\s+([\d.]+ \(build \d+\))',s)[1]
hp=A/'reference-projects/cutex/txl_fa_profile.ncu-rep';a=action(hp);assert hp.read_bytes()==getfile('reference-projects/cutex','txl_fa_profile.ncu-rep');names=set(a.metric_names())
reg=['launch__occupancy_limit_'+k for k in ['registers','shared_mem','barriers','warps','blocks']]
mem=['launch__shared_mem_per_block'+s for s in ['_dynamic','_driver','_static','','_allocated']]
dims=['launch__'+dim+'_dim_'+xyz for dim in ['grid','block'] for xyz in 'xyz']
raw=list(csv.reader(io.StringIO(run([ncu,'--import',hp,'--page','raw','--csv','--print-units','base']).decode())))
assert [val(a,k) for k in reg]==[1,1,6,5,32] and [val(a,k) for k in mem]==[196728,1024,0,197752,197760]
assert [val(a,k) for k in dims]==[8,512,1,384,1,1] and val(a,'device__attribute_multiprocessor_count')==114
assert val(a,'sm__maximum_warps_per_active_cycle_pct')==100*(384/32)/(2048/32)
assert val(a,'launch__waves_per_multiprocessor')==4096/114
out('H100 occupancy+raw',session(hp),[h(hp.read_bytes()),a.name(),len(names),len(raw[0]),len(names-set(raw[0])),[val(a,k) for k in dims], [val(a,k) for k in reg], [val(a,k) for k in mem],4096/114,18.75,sorted(names&eight)])
for p in sorted(SDK.rglob('*.ncu-rep')):
 a=action(p); vs={k:val(a,k) for k in ['gpu__time_duration.sum','l1tex__t_sectors_pipe_lsu_mem_global_op_ld.sum','l1tex__t_requests_pipe_lsu_mem_global_op_ld.sum']}
 out('A4500 session/action',p.name,[h(p.read_bytes()),session(p),a.name(),len(a.metric_names()),vs])
dirs=H/'gpu_wiki_collect_20261203/h3/Antoniomv7/gb300-microbench'; reports=list(dirs.rglob('*.ncu-rep'));counts=Counter()
for p in reports:
 a=action(p);ns=set(a.metric_names());counts.update({'dur':int('gpu__time_duration.sum' in ns),'dram_pair':int({'dram__bytes_read.sum','dram__bytes_write.sum'}<=ns),'any8':int(bool(ns&eight))})
 if p.parent.name=='gemm-profile-hot' and p.name.startswith('00_'):
  vs=[val(a,k) for k in ['dram__bytes_read.sum','dram__bytes_write.sum','gpu__time_duration.sum']];out('B300 hot original action',session(p),[h(p.read_bytes()),vs,sum(vs[:2])/vs[-1]])
assert counts=={'dur':34,'dram_pair':28,'any8':0};out('B300 set','34 unique contents, 18 basenames',[len({h(p.read_bytes()) for p in reports}),len(set(p.name for p in reports)),dict(counts)])
s=H/'athanor/athanor/profiler/selftest'
for n in ['after_final','after_deep_sass']:
 p=s/(n+'.json');j=json.loads(p.read_bytes());res=j['results'];pick=[(r['id'],r['verdict'],r['observed']['dur_ns'],r['observed']['tensor_pct'],r['observed']['gbps'],r['observed']['tflops']) for r in res if r['id'].startswith(('C_','G_','K2_','M','N_'))]
 out('GPU2 selftests',n,[h(p.read_bytes()),j['arch'],j['gpu'],j['deep'],j['sass'],dict(Counter(r['verdict'] for r in res)),pick])
pub=C/'h3/r07b/AbiralShakya__ChewingOn_RackScaleSimulation'; cr=pub/'calibration/results/b300-sxm6-ac-sm103';ref=json.loads((cr/'ncu_reference.json').read_bytes())['kernels']
assert not any(set(k['ncu'])&eight for k in ref)
rr=tab(wiki('E40019-b300-reference-launches.tsv'))
for a,r in zip(ref,rr,strict=True):
 assert a['label']==r['case'] and a['launch_index']==int(r['launch_skip'])
 for key,rawkey in [('duration_ns','gpu__time_duration.sum'),('block_threads','launch__block_size'),('dynamic_shared_B_per_block','launch__shared_mem_per_block_dynamic')]:
  assert int(r[key])==a['ncu'][rawkey]
sh=[k for k in ref if k['kernel']=='smem_bw_kernel'];out('G4 reference',h((cr/'ncu_reference.json').read_bytes()),[len(ref),[x['launch_index'] for x in sh],sh[1]['ncu']['gpu__time_duration.sum']/sh[0]['ncu']['gpu__time_duration.sum'],[x['ncu']['smsp__average_warps_issue_stalled_short_scoreboard_per_issue_active.ratio'] for x in sh]])
p=cr/'raw/tma.json';j=json.loads(p.read_bytes());out('G6 TMA',h(p.read_bytes()),[j['bulk_g2s_latency'][-2:],j['bulk_g2s_bandwidth'][-1],148*((8*2**30//148)//32768)*32768])
p=cr/'raw/tc_mma_sync.json';j=json.loads(p.read_bytes());m=j['tc']['mma_sync_m16n8k32_s8_s32'];out('G5 IMMA',h(p.read_bytes()),[j['device'],m['latency_cycles'],m['warp_mma_per_clk_per_sm']*8192,m['flop_per_clk_per_sm']*j['device']['sm_count']*j['sm_clock_mhz_measured']/1e6])
for n,needle in [('sched_basic/protocol.json','128.0'),('warp_issue/protocol-v3.json','255')]:
 p=C/'h3/r07b/CycleScope-project__CycleScope/tools/microbench'/n;t=p.read_text();assert needle in t and 'b300' in t.lower();out('G6 MIT protocol',(n,h(p.read_bytes())),needle)
def scope_of(b):return {node.name:node for node in ast.parse(b).body if hasattr(node,'name')}
def definitions(nodes,ns):
 t=ast.Module(body=nodes,type_ignores=[]);exec(compile('from __future__ import annotations\n'+ast.unparse(t),'<pinned>', 'exec'),ns)
b=getfile('reference-projects/FlashMLA','tests/kernelkit/bench.py');ns={'dataclasses':dataclasses,'is_using_profiling_tools':lambda:False};definitions([scope_of(b)['BenchKinetoRawResult']],ns);cls=ns['BenchKinetoRawResult'];t=cls(False,2,{'main':[(0,2),(4,7),(10,12),(14,17)],'tail':[(8,9),(18,19)]});o=[t.get_kernel_time('main'),t.get_kernel_times(['main'],return_avg_individual_run=True)[0],t.get_e2e_time('main','tail')];assert o==[5,2.5,9];out('CUDA timing host source',h(b),o)
b=getfile('reference-projects/quack','quack/dsl/cute_tensor_indexing.py');fns=scope_of(b);ns={};definitions([fns[n] for n in ['_is_full_slice','_index_uses_ellipsis','_shape_rank','_shape_mode','_canonicalize_cute_tensor_index']],ns)
fn=ns['_canonicalize_cute_tensor_index'];v=fn((slice(None),1,2),(2,3,4))
try:fn(slice(None,None,1), (2,3,4))
except ValueError as ex:out('QuACK host canonicalization',h(b),[v,type(ex).__name__,str(ex)])
else:raise AssertionError
mk='reference-projects/LeetCUDA';b=getfile(mk,'kernels/nms/README.md');src=getfile(mk,'kernels/nms/nms.cu');py=getfile(mk,'kernels/nms/nms.py')
for field in ['boxes.index_select(0, order_t)','keep_indices.push_back(i)','torch::empty','if (keep[i] == 0)','keep.to(torch::kCPU)']:assert field in src.decode()
for line in b.decode().splitlines():
 if 'out_nms' in line:out('NMS captured last three & keep',h(b),line.strip())
out('NMS fixed implementation',h(src),[h(py),'threshold=.5, 10 warmups, 100 wall repetitions; order=[1,0] for scores .2,.9, sorted position 0 maps to original index 1'])
for f,pg,needle in [('slides/cuda-slides/volta-architecture-whitepaper.pdf','15','1114'),('slides/cuda-slides/CUTLASS/ACCELERATING A TRITON FUSED KERNEL FOR W4A16 QUANTIZED INFERENCE WITH SPLITK WORK DECOMPOSITION.pdf','5','4.6')]:
 b=getfile(mk,f);p=subprocess.run(['pdftotext','-f',pg,'-l',pg,'-layout','-','-'],input=b,stdout=subprocess.PIPE,check=True);tx=p.stdout.decode();assert needle in tx;out('original paper',str(f)+'#'+pg,[h(b),[x.strip() for x in tx.splitlines() if needle in x][:3]])
with tempfile.TemporaryDirectory(dir=C) as td:
 t=Path(td); inp=wiki('tmem_x8.ptx').read_text()
 out('PTX assembler','version',run([CUDA/'ptxas','--version']).decode().splitlines()[-2:])
 for target,nreg in [('sm_103f',8),('sm_103f',7),('sm_103a',8),('sm_103',8)]:
  x=inp.replace('.target sm_103a','.target '+target)
  if nreg==7:x=x.replace(',r7}', '}')
  p=t/'test.ptx';p.write_text(x);cmd=[CUDA/'ptxas','-arch='+target,p,'-o',t/'output.cubin'];r=subprocess.run(cmd,capture_output=True)
  assert bool(r.returncode)==(nreg==7 or target=='sm_103')
  if r.returncode:detail=r.stderr.decode().splitlines()[:2]
  else:detail=re.findall(r'\b(?:LDTM|STTM)\.x8(?:\.[A-Z0-9]+)?',run([CUDA/'cuobjdump','--dump-sass',t/'output.cubin']).decode())
  out('PTX actual target',[target,nreg],[r.returncode,detail])
 stage=(C/'gap02_b/stage.cu'); pin=mount['reference-projects/cutlass'];include=Path(pin['read_from']).expanduser()
 assert run(['git','-C',include,'rev-parse','HEAD']).decode().strip()==pin['pin']
 run([CUDA/'nvcc','-std=c++17','--expt-relaxed-constexpr','-arch=sm_103a','-ccbin','/opt/rh/gcc-toolset-13/root/usr/bin/g++',*[f'-I{include/i}' for i in ['include','tools/util/include','examples/common']],stage,'-o',t/'stage'])
 out('CuTe C++ host specialization',pin['pin'],run([t/'stage']).decode().strip())
