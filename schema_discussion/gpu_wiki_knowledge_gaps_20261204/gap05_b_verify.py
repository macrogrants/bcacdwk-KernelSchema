"""Read-only checks against fixed producer files, published data and explicit wiki links."""
import ast
import csv
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.dont_write_bytecode = True
D = Path(__file__).resolve().parent
W = D.parents[1] / 'gpu_wiki'
H = Path.home()
A = H / 'atrex-kernel-agent'
S = H / 'athanor' / 'athanor/profiler/selftest'
SAMPLE = Path('/opt/nvidia/nsight-compute/2025.4.1')
C = H/'gpu_wiki_gap_collect_20261204'
sys.path[:0] = [str(SAMPLE/'extras/python'),str(A/'src/aka/execution/profiling/nvidia/ncu_helpers')]
import ncu_report
import source_metrics
import row_key

def read(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter='\t'))
def base(i):
    return next(W.rglob(i+'-*.md'))
def number(r,k):
    return float(r[k])
def sh(*args):
    return subprocess.check_output(args, text=True)
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def fragment(page,anchor):
    return 'id="'+anchor+'"' in page.read_text() if anchor else True
def reported_source(report):
    return sh(str(SAMPLE/'ncu'),'--import',str(report),'--page','session')
def subset(path, names, env=None):
    tree = ast.parse(path.read_text())
    body = [n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
    assert len(body)==len(names)
    ns = {'re':re} if env is None else env
    exec(compile(ast.Module(body=body,type_ignores=[]), str(path),'exec'),ns)
    return ns
def checked(name):
    print(name)

with (D/'gap03_a_actions.tsv').open() as fp:
    acts=[r for r in list(csv.reader(fp,delimiter='\t')) if r[1]=='R05B']
assert len(acts)==9
for r in acts:
    page, anch=r[3].split('#')
    assert fragment(W/page,anch)
    if r[6]:assert (W/page).with_name(r[6]).exists()
with (D/'gap03_a_crosslinks.tsv').open() as fp:
    refs=[r for r in csv.reader(fp,delimiter='\t') if r[-1]=='R05B' or r[0].startswith(('hardware/nvidia/E10029','microbench/nvidia/b300/arithmetic/E20007')) and 'E4001' in r[1]]
for s,t,_,who in refs:
    p=W/s.partition('#')[0];f,_,anchor=t.partition('#');q=W/f
    rel=os.path.relpath(q,p.parent)+('#'+anchor if anchor else '')
    assert ']('+rel+')' in p.read_text() and q.is_file(), (s,t)
    assert fragment(q,anchor)
checked(f'{len(acts)} reserved anchors; {len(refs)} planned R05B / incoming R4 links resolve')

# Canonical list of metric names vs the independently exported raw view.
h100=A/'reference-projects/cutex/txl_fa_profile.ncu-rep'
assert sha(h100)=='6f28aa71689562a696090665fa568a660088ee8c894ed5bcaf5f6fab7051a50a'
assert '2025.1.1.0 (build 35528883)' in reported_source(h100)
report=ncu_report.load_report(str(h100))
assert len(report)==len(report[0])==1
action=report[0][0]
raw=list(csv.reader(io.StringIO(sh(str(SAMPLE/'ncu'),'--import',str(h100),'--page','raw','--csv','--print-units','base'))))
names=set(action.metric_names()); exported=set(raw[0][11:])
missing={f'breakdown:{pre}.{roll}.pct_of_peak_sustained_elapsed' for pre in ('sm__throughput','gpu__compute_memory_throughput') for roll in ('avg','min','max','sum')}
assert len(raw[0])==len(set(raw[0]))==1306 and len(names)==len(action.metric_names())==1303
assert names-exported==missing and not exported-names and len(exported)==1295
assert action.name()=='_attn_fwd_ws_tma_txl3'
for k,v in [('gpu__time_duration.sum',999552),('sm__cycles_active.max',1005970),('launch__registers_per_thread',168),('sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed',57.97986171789212)]:
    assert action.metric_by_name(k).value()==v
checked('H100 fixed report SHA256, original Session, four scalar values and 8-element exact set difference')

standards=read(D/'gap02_b_sdk_samples.tsv')
samples=read(next(W.rglob('E40018*.tsv')))
assert len(samples)==len(standards)==6
expected={Path(r['SDK_path']).stem:r for r in standards}
for r in samples:
    ref=expected[r['sample']]
    f=SAMPLE/'extras/samples'/ref['SDK_path']
    assert sha(f)==ref['report_sha256']
    session=reported_source(f)
    assert all(s in session for s in [r['created_as_recorded'],r['device'],'2023.3.0.0 (build 33266684)','2023.3.1','545.19',r['sample_arguments']])
    report=ncu_report.load_report(str(f));act=report[0][0]
    assert len(report)==len(report[0])==1 and act.name()==r['kernel']
    for k in list(ref)[3:]:
        assert act.metric_by_name(k).value()==number(ref,k)==number(r,k)
checked('A4500 6/6 binary hashes and Sessions; 72 directly queried launch metrics vs TSV')
byname={r['sample']:r for r in samples}
d='gpu__time_duration.sum'
assert round(number(byname['transposeCoalesced'],d)/number(byname['transposeNoBankConflicts'],d),3)==1.424
for name,out in [('transposeCoalesced',4),('transposeNoBankConflicts',4),('addConstDouble',8),('addConstDouble3',24)]:
    r=byname[name]
    assert number(r,'l1tex__t_sectors_pipe_lsu_mem_global_op_ld.sum')/number(r,'l1tex__t_requests_pipe_lsu_mem_global_op_ld.sum')==out

# Check all 34 previously acquired research reports, no new captures.
public=list((H/'gpu_wiki_collect_20261203/h3').rglob('*.ncu-rep'))
assert len(public)==34
hazards=['l1tex__data_bank_conflicts_pipe_lsu_mem_shared.sum','l1tex__data_pipe_lsu_wavefronts_mem_shared.sum','smsp__thread_inst_executed_per_inst_executed.ratio','smsp__sass_average_branch_targets_threads_uniform.pct','l1tex__t_requests_pipe_lsu_mem_global_op_atom.sum','l1tex__t_requests_pipe_lsu_mem_global_op_red.sum']
tensors=['sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_'+s for s in ['active','elapsed']]
paired=0
public_proofs={r['SHA256']:r for r in read(D/'gap03_b_report_actions.tsv') if r['来源类别'].startswith('既有公开')}
for f in public:
    # R3 producer Session was already checked against the same immutable bytes.
    proof=public_proofs[sha(f)]
    assert sha(f)==proof['SHA256'] and '2025.4.0.0 (build 36690805)' in proof['Session producer']
    rep=ncu_report.load_report(str(f)); assert len(rep)==len(rep[0])==1
    keys=set(rep[0][0].metric_names())
    assert 'gpu__time_duration.sum' in keys and not set(hazards+tensors)&keys
    paired+= {'dram__bytes_read.sum','dram__bytes_write.sum'}<=keys
assert paired==28
checked('34/34 fixed public B300 reports: duration 34, both DRAM 28, six hazard keys and both tensor variants 0')

# Formal queries from previous receipts rather than backend files.
cal=read(next(W.rglob('E40017*.tsv')))
for r in read(D/'gap02_b_receipts.tsv'):
    if r['identity'].startswith('m:wf_metric_calibration/'):
        f=C/'gap02_b'/r['receipt']
        assert sha(f)==r['sha256'] and json.loads(f.read_text())['found']
def quantity(case,short):
    return next(r for r in cal if r['case']==case and r['quantity']==short)
bank=quantity('matmul_kernel4','bank_conflicts')
rec=json.loads((C/'gap02_b/ath_metric_bank_conflicts.json').read_text())['value']
assert int(bank['numerator_observed'])==rec['matmul']['bank_conflicts']
assert int(bank['denominator_observed'])==rec['matmul']['shared_wavefronts']
assert round(100*number(bank,'numerator_observed')/number(bank,'denominator_observed'),5)==number(bank,'value')
assert quantity('layernorm_kernel3','bank_conflicts')['denominator_observed']=='NA'
assert number(quantity('vecadd','dram_read_bytes'),'value')==json.loads((C/'gap02_b/ath_metric_dram_read_bytes.json').read_text())['value']['dram_read_write_ratio']
assert round(100-number(quantity('GELU','issue_active_pct'),'value'),1)==33.1
assert round(72.75/76.85*100,2)==94.66 and round(72.75/76.98*100,2)==94.51
checked('12 official get receipt hashes, calibration raw pair, missing denominators, vecadd, issue and both FP32 peak ratios')

selfrows=read(next(W.rglob('E40019*.tsv')))
assert len(selfrows)==60
aliases={'gpu__time_duration.sum_ns':'dur_ns','sm_pct_elapsed':'sm_pct','l1_pct_elapsed':'l1_pct','l2_pct_elapsed':'l2_pct','dram_pct_elapsed':'dram_pct','tensor_pct_active':'tensor_pct','L2_sector_hit_pct_raw':'l2_hit_pct','application_event_TFLOP_s':'tflops','application_event_GB_s':'gbps'}
manifest={x['id']:x for x in json.loads((S/'manifest.json').read_text())['rows']}
assert len(manifest)==18
for stage in ('baseline_nosass','after_final','after_deep_sass'):
    data=json.loads((S/(stage+'.json')).read_text())
    published={r['case']:r for r in selfrows if r['snapshot']==stage}
    for src in data['results']:
        r=published[src['id']];m=manifest[src['id'].split('#')[0]]
        assert r['actual_input']==' '.join([m['bin']]+m['args'])
        assert r['gpu_ordinal']==data['gpu'] and r['compiled_arch']==data['arch']
        assert r['sass']==str(data['sass']) and r['deep']==str(data.get('deep','NA'))
        assert r['verdict']==src['verdict'] and r['category']==src['observed']['category'] and r['precondition_ok']==str(src['precondition_ok'])
        for col,source in aliases.items():
            value=src['observed'][source]
            assert (r[col]=='NA' if value is None else number(r,col)==value),(r['case'],col)
    counts=Counter(x['verdict'] for x in published.values())
    assert counts==(Counter(PASS=10,INVALID=3,FAIL=7) if stage=='baseline_nosass' else Counter(PASS=19,INVALID=1))
assert 'mma.sync.aligned.m16n8k16.row.col.f32.bf16.bf16.f32' in (S/'kernels/k_mma.cu').read_text()
assert '4.0 * (double)bytes' in (S/'kernels/k_reduce.cu').read_text()
assert 65536*1024*16==4096*16384*16==1073741824
assert 1184*256*64*25==484966400 and 1184*128//32*20000*4*4096==1551892480000
checked('60 published case rows vs 3 fixed JSONs; 540 numeric cells incl NA, manifest inputs/modes, verdicts, MMA count, layernorm bytes and atomic oracle')

# Use the real CSV and source helper code on artificial input, independently of the portable example.
remote=A/'src/aka/evaluation/ncu_profile.py'
env=subset(remote,{'metric_rows','kernels','public_result','_json'},{'csv':csv,'io':io,'math':__import__('math'),'copy':__import__('copy'),'json':json,'PREFIX':'[sandbox] PROFILE_JSON=','RESPONSE_LIMIT':64*1024})
k='gpu__time_duration.sum'
long=f'ID,Process ID,Kernel Name,Section Name,Metric Name,Metric Unit,Metric Value\n0,77,F,A,{k},ns,1200\n0,77,F,B,{k},us,7\n'
wide=f'ID,Process ID,Kernel Name,{k},{k}\n,,,ns,us\n0,77,F,1200,7\n'
assert [r['Metric Value'] for r in env['metric_rows'](long)]==['1200','7']
assert [r['Metric Value'] for r in env['metric_rows'](wide)]==['7','7']
assert env['kernels'](long)[0]['traffic']['duration_ns']==7000
distinct=long.replace('0,77,F,B','1,77,F,B').replace(',us,7',',ns,2400')
assert [v['duration_us'] for v in env['kernels'](distinct)]==[1.2,2.4]
summary=env['public_result']({'kernels':[{'name':'F','metrics':{str(i):i for i in range(70)}}]})
assert summary['kernels'][0]['metrics_omitted']==6
with patch.object(source_metrics,'_disasm_maps',return_value=({32:{'file':'f','line':3}}, {32:('OP','')})),patch.object(source_metrics,'_placement',return_value=('attributed',32)),patch.object(source_metrics.U,'is_additive',return_value=True),patch.object(source_metrics.U,'correlation_pcs',return_value=[1056,1056]),patch.object(source_metrics.U,'instance_value_f64',side_effect=[3,5]):
    got=source_metrics.collect({'counter':object()},['counter'],1024)
assert got['sass_acc'][32]['counters']['counter']==3
assert got['line_acc'][('f',3)]['counters']['counter']==8 and got['line_acc'][('f',3)]['coverage']['counter']=={32}
def rows(*v): return {'data':{'rows':[{'key':'r','counters':{'c':n}} for n in v]}}
assert row_key.diff_captures(rows(None),rows(8))[0]['deltas']['counters.c']['delta']==8
assert row_key.diff_captures(rows(7,11),rows(11))[0]['status']=='same'
checked('Original PC helper, CSV wide/long, all values of the join counterexamples, response omission counts')

deep=A/'reference-projects/DeepGEMM-for-sail/tests/utils.py'
parser=subset(deep,{'read_cycle_from_nculog'})['read_cycle_from_nculog']
with tempfile.TemporaryDirectory() as td:
    f=Path(td)/'s'
    f.write_text(''.join(f'gemm{i} Device 0\nsm__cycles_elapsed.max cycle {cyc}\nsm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed % {tc}\ndram__throughput.avg.pct_of_peak_sustained_elapsed % {hbm}\ngpu__time_duration.sum us {us}\n' for i,cyc,tc,hbm,us in [(1,100,10,15,2),(2,200,20,25,3)]))
    cycles,tc,_,hbm,duration=parser(f)
    assert (cycles,tc,hbm,duration)==(300,20,25,3)
pm=subset(A/'reference-projects/DeepGEMM/scripts/quick_plot_pm.py',{'_parse_metric_values'})['_parse_metric_values']
assert pm('7 (2;12)')==(2,12) and pm('7')==(7,)
sail=A/'reference-projects/DeepGEMM-for-sail/tests/utils.py'
assert 'cu__we_pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed' in sail.read_text()
checked('Synthetic dual-launch NCU/ACU parser outputs (300 cycles / 3 us last-window) and PM 2-instance test')

assert (2097152/65536,1048576/32768,1015808/32768)==(32,32,31)
assert 262736*32==8407552 and 141371*32==4523872 and 404107*32==12931424
assert (1-.875)*2097152==262144 and 8388608*32==268435456
for stem in ('l1','smem','dram','l2'):
    f=SAMPLE/'docs/_images'/('memory-tables-'+stem+'.png')
    assert f.is_file()
checked('Four inspected vendor images, SDK Memory Tables, independent integer denominators checked')
example=sh(sys.executable,str(W/'examples/profiling/profile_denominators.py'))
assert all(s in example for s in ('0.07610%','1551892480000 FLOP','2.922176 ms','1.424x'))
checked('Standalone Python 3 example, all three TSVs used via normal entry point')
