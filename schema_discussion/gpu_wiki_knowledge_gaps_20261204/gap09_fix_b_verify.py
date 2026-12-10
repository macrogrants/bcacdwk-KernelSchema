"""Validate the repaired pages against fixed source blobs, a real NCU action and offline 2026.1 dictionary results."""
import csv, hashlib, io, json, re, subprocess, sys
from collections import Counter
from pathlib import Path
D=Path(__file__).resolve().parent
W=Path(sys.argv[1]).resolve()
C=Path.home()/'gpu_wiki_gap_collect_20261204/gap09_fix_b'
SDK=Path('/opt/nvidia/nsight-compute/2025.4.1')
sys.path.insert(0,str(SDK/'extras/python'))
import ncu_report
def sha(b):return hashlib.sha256(b).hexdigest()
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def page(k):return next(W.rglob(k+'-*.md')).read_text()
def put(n,header,data):
 with (D/n).open('w') as fp:
  wr=csv.writer(fp,delimiter='\t',lineterminator='\n');wr.writerow(header);wr.writerows(data)
m={r['mount']:r for r in tab(D/'gap01_a_mounts.tsv')}
sources=[]
def read(repo,f,span):
 r=m['reference-projects/'+repo];b=subprocess.check_output(['git','-C',Path(r['read_from']).expanduser(),'show',r['pin']+':'+f])
 sources.append([repo,r['pin'],f,span,sha(b)])
 return b
hp=Path(m['reference-projects/cutex']['read_from']).expanduser()/'txl_fa_profile.ncu-rep'
assert read('cutex',hp.name,'range 0, action 0; SDK + original Session')==hp.read_bytes()
rep=ncu_report.load_report(str(hp));assert len(rep)==len(rep[0])==1
a=rep[0][0];assert a.name()=='_attn_fwd_ws_tma_txl3'
def v(k):return a.metric_by_name(k).value()
session=subprocess.check_output([SDK/'ncu','--import',hp,'--page','session'],text=True);assert '2025.1.1.0 (build 35528883)' in session
assert [v('launch__occupancy_limit_'+k) for k in ('registers','shared_mem','barriers','warps','blocks')]==[1,1,6,5,32]
assert [v('launch__shared_mem_per_block'+k) for k in ['_dynamic','_static','_driver','','_allocated']]==[196728,0,1024,197752,197760]
assert [v('launch__'+k+'_dim_'+d) for k in ('grid','block') for d in 'xyz']==[8,512,1,384,1,1]
assert v('launch__registers_per_thread')==168 and v('device__attribute_multiprocessor_count')==114 and v('device__attribute_max_warps_per_multiprocessor')==64
assert v('sm__maximum_warps_avg_per_active_cycle')==384/32 and v('sm__maximum_warps_per_active_cycle_pct')==100*(384/32)/64==18.75
assert abs(v('launch__waves_per_multiprocessor')-4096/114)<1e-8 and not any(s.startswith('sm__warps_active.') for s in a.metric_names())
assert all(x in page('E40008') for x in ['197,752','197,760','18.75%','35.9298','1 | 1 | 6 | 5 | 32','(8,512,1)','168','114 SM'])
p17,p19=page('E40017'),page('E40019')
shell=p17.split('bank=l1tex__')[1].split('ncu --version')[0];shell='bank=l1tex__'+shell
names=subprocess.check_output(['bash','-eu','-c',shell+'printf "%s" "$m"'],text=True).strip().split(',')
requests=['smsp__sass_inst_executed_op_shared_ld.sum','smsp__sass_inst_executed_op_shared_st.sum','smsp__inst_executed_op_ldsm.sum']
assert not set(requests)-set(names) and len(names)==len(set(names))
sr=[]
for ver in ('2026.1.0','2026.1.1'):
 f=C/('metrics-'+ver+'.csv')
 data=f.read_bytes()
 assert sha(data)=='17f9cfc8e9c1f4b3c1cd1d5b83a6bac28b5d13e6122bd9a8d32dcdb91fa82530'
 lookup={r['Metric name']:r for r in csv.DictReader(io.StringIO(data.decode()))}
 for req in requests:assert lookup[req]['gb110']=='1'
 assert 'cycles where 1 instruction was issued' in lookup['smsp__issue_active.sum']['Metric description']
 for kind in ['mio_throttle','short_scoreboard','long_scoreboard']:
  k='smsp__warps_issue_stalled_'+kind+'.sum';rr='smsp__average_warps_issue_stalled_'+kind+'_per_issue_active.ratio'
  assert 'cumulative # of warps' in lookup[k]['Metric description'] and 'per issue cycle' in lookup[rr]['Metric description']
  sr.append([ver,rr,k,'smsp__issue_active.sum',lookup[rr]['Metric unit'],sha(data)])
 sec=C/('opt/nvidia/nsight-compute/'+ver+'/sections/WarpStateStatistics.section')
 if sec.exists():
  t=sec.read_text();assert 'Warp State (All Cycles)' in t and 'Cycles per Instruction' in t and 'smsp__average_warps_issue_stalled_mio_throttle_per_issue_active.ratio' in t
  sources.append(['NVIDIA NCU GB110',ver,'sections/WarpStateStatistics.section','1–43 / stall metrics',sha(sec.read_bytes())])
 assert (32*8)/2==128 and '573.36' in p19 and '没有发射指令的周期' in p19
put('gap09_fix_b_gb110.tsv',['release','ratio','numerator_family','issue_active_count','dictionary_unit','joint_query_sha256'],sr)
le=read('LeetCUDA','kernels/nms/README.md','printed results for four input sizes').decode()
src=read('LeetCUDA','kernels/nms/nms.cu','14–58, 71–104').decode()
py=read('LeetCUDA','kernels/nms/nms.py','27–84').decode()
assert 'GNU GENERAL PUBLIC LICENSE' in read('LeetCUDA','LICENSE','GPL-3.0 fixed release').decode()
for x in ('scores.sort(/*stable=*/true','boxes.index_select','keep_indices.push_back(i)','keep.to(torch::kCPU)','torch::empty','if (keep[i] == 0)'):assert x in src
assert py.index('end = time.time()') < py.index('out_val = sorted')
assert 'warmup: int = 10' in py and 'iters: int = 100' in py
nr=[]
for n,buf in re.findall(r'nboxes=(\d+)\s*\n(.*?)(?=\n---|\n```|$)',le,re.S):
 z=re.findall(r'out_nms(_th)?:\s*(\[[^\]]+\]), len of keep: (\d+), time:([\d.]+)ms',buf)
 if len(z)!=2:continue
 ii=[', '.join(re.findall(r'\d+',row[1])) for row in z]
 assert z[0][2]==z[1][2]
 s=f'| {n} | {z[0][2]} | {ii[0]} | {ii[1]} | {z[0][3]} / {z[1][3]} |'
 assert s in page('E50028');nr.append((n,z[0][2],*ii,ii[0]==ii[1]))
assert len(nr)==4 and [row[-1] for row in nr]==[True,False,False,True]
oracle=json.loads((D/'gap09_fix_b_nms_cpu.json').read_text());assert len(oracle['cases'])==3 and [r['mapped_to_original'] for r in oracle['cases']]==[[1],[0],[0,1]]
put('gap09_fix_b_nms_rows.tsv',['boxes','keep','extension_last_three','torchvision_last_three','printed_subset_equal'],nr)
published=tab(next(W.rglob('E50010-kda-decode-layout-times.tsv')))
raws={}
for device,srcname in [('H20-3e','H203E'),('GB200','GB200')]:
 src=read('cuLA','BENCHMARK_KDA_DECODE_'+srcname+'.md','Performance tables H8/H32/H64, 24 rows').decode()
 assert 'warmup=30, rep=200, ncu_mode=False' in src
 head=kind=None
 for ln in src.splitlines():
  if ln.startswith('## KDA Decode '):head=int(re.search(r'H=(\d+)',ln)[1])
  if ln.startswith('### '):kind=ln
  mrow=re.match(r'^\| (\d+) \|',ln)
  if kind!='### Performance' or not mrow:continue
  vals=[x.strip().strip('*').rstrip('x') for x in ln.strip('|').split('|')]
  raws[(device,head,int(vals[0]))]=vals[1:]
assert len(raws)==len(published)==48
for r in published:
 num=[r[k] for k in ('cula_v_last_ms','cula_k_last_ms','fla_v_last_ms','reported_fla_over_cula_v','reported_fla_over_cula_k')]
 assert num==raws[(r['device'],int(r['H']),int(r['N']))]
 v,k,f,rv,rk=map(float,num);assert abs(f/v-rv)<.008 and abs(f/k-rk)<.008
bench=read('cuLA','benchmarks/bench_kda_decode.py','64–84,209–325,350–362').decode();ut=read('cuLA','benchmarks/utils.py','63–93').decode()
assert 'setup_fn=setup_cula_v_last, warmup=w, rep=r' in bench and ut.index('setup_fn()',ut.index('for i in range(rep):'))<ut.index('starts[i].record()')
assert 'times[len(times) // 4 : 3 * len(times) // 4]' in ut and 'Copyright 2025-2026 Ant Group Co., Ltd.' in read('cuLA','LICENSE','Apache-2.0 / original attribution').decode()
assert next(W.rglob('cuLA-LICENSE.txt')).read_bytes()==read('cuLA','LICENSE','frozen local text')
put('gap09_fix_b_sources.tsv',['source','fixed_revision','path','selection','sha256'],sources)
# The source-position projection uses physical row joins, not legacy projection labels.
history_a=tab(D/'gap06_a_history.tsv');history_b=tab(D/'gap06_b_history.tsv')
lookup={r['previous_ledger']+':'+r['physical_row']:r for r in history_a}
join=[lookup[r['旧投影坐标']] for r in history_b]
def identities(rows):return {(r['actual_mount'],r['parent_lock_or_migration_pin'],r['path']) for r in rows}
assert len(history_a)==661 and len(identities(history_a))==147 and len({r['blob'] for r in history_a})==146
assert len(join)==629 and len(identities(join))==119 and len({x['固定 blob'] for x in history_b})==118
assert all(a['blob']==b['固定 blob'] for a,b in zip(join,history_b))
outcomes=Counter(r['本轮针对工具问题的结论'] for r in history_b)
assert sorted(outcomes.values())==[8,43,51,112,415]
print(json.dumps({'H100_original':hp.name,'H100_action_fields':len(a.metric_names()),'theoretical_pct':18.75,'waves':4096/114,'requests_in_normal_template':requests,'GB110_named_fields_checked_each_collector':10,'NMS_raw_rows':8,'NMS_serial_CPU_and_torchvision_cases':3,'KDA_fixed_rows':len(raws),'KDA_actual_numeric_cells':len(raws)*5,'R06A_positions_files_blobs':[661,147,146],'R06B_positions_files_blobs':[629,119,118],'R06B_dispositions':outcomes},indent=2,ensure_ascii=False))
