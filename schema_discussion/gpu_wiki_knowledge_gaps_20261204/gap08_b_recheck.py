"""Recheck public measurements from the fixed, licensed sources and both independently acquired collectors."""
import csv, hashlib, io, json, os, re, subprocess, sys
from collections import Counter
from pathlib import Path
D=Path(__file__).resolve().parent
W=Path(sys.argv[1]).resolve()
debs=Path(sys.argv[2])
work=Path.home()/'gpu_wiki_gap_collect_20261204/h3'
public=work/'r07b/AbiralShakya__ChewingOn_RackScaleSimulation'
schedule=work/'r07b/CycleScope-project__CycleScope'
def tab(f):
    with f.open() as fp:return list(csv.DictReader(fp,delimiter='\t'))
def sha(b):return hashlib.sha256(b).hexdigest()
def file_sha(f):return sha(f.read_bytes())
def one(k):return next(W.rglob(k))
journal=[]
ds={r['key']:r for r in tab(D/'gap07_a_sources.tsv')}
keys={r['metric'] for r in tab(one('E40017-gb110-metrics.tsv'))}
bases=sorted({k.partition('.')[0] for k in keys})
expected={'','pct_of_peak_sustained_active','pct_of_peak_sustained_elapsed','peak_sustained','peak_sustained_active','peak_sustained_active.per_second','peak_sustained_elapsed','peak_sustained_elapsed.per_second','per_cycle_active','per_cycle_elapsed','per_second'}
for trio,rel,build in [('610','2026.1.0','37166530'),('611','2026.1.1','37634170')]:
    pkg=debs/('ncu'+trio+'.deb')
    assert file_sha(pkg)==ds[pkg.name]['sha256']
    sdk=debs/f'extract{trio}/opt/nvidia/nsight-compute'/rel
    for file in ['sections/ComputeWorkloadAnalysis.section','sections/SharedMemoryConflicts.py','sections/HighPipeUtilization.py','target/linux-desktop-glibc_2_11_3-x64/ncu']:
        f=sdk/file;assert file_sha(f)==ds[rel+'/'+file]['sha256']
    ver=subprocess.check_output([sdk/'ncu','--version'],text=True)
    assert rel+'.0 (build '+build+')' in ver
    rule=(sdk/'sections/HighPipeUtilization.py').read_text()
    assert set(re.findall(r'Pipeline\("TC",\s*(\d+),\s*(\d+),',rule))=={('100','100'),('110','110')}
    chart=(sdk/'sections/ComputeWorkloadAnalysis.section').read_text()
    assert len(re.findall(r'Label: "TC"\s+Name: "sm__pipe_tc_cycles_active.avg.pct_of_peak_sustained_(?:elapsed|active)"\s+Filter \{\s+Items \{\s+MinArch: CC_100\s+MaxArch: CC_100\s+\}\s+Items \{\s+MinArch: CC_103\s+MaxArch: CC_103',chart))==2
    env={**os.environ,'NV_COMPUTE_PROFILER_DISABLE_STOCK_FILE_DEPLOYMENT':'1'}
    data=subprocess.check_output([sdk/'ncu','--query-metrics-mode','suffix','--chips','gb110','--metrics',','.join(bases),'--csv'],env=env)
    rows=list(csv.DictReader(io.StringIO(data.decode())))
    assert sha(data)==ds['query'+trio]['sha256'] and len(rows)==484
    catalog={r['Metric name'] for r in rows}
    assert all(r['gb110']=='1' and r['Metric type']=='Counter' for r in rows)
    assert catalog=={'.'.join(filter(None,(b,roll,t))) for b in bases for roll in ('avg','min','max','sum') for t in expected}
    assert keys<=catalog
    journal.append((pkg.name,rel+'.0 '+build,len(data),sha(data),'484 names = 11 × 4 × 11; 23 calibrated definitions; chart CC103 yes / TC rule no'))
b_sources=tab(D/'gap07_b_sources.tsv')
verified={}
for row in csv.reader((D/'gap07_b_sources.tsv').open(),delimiter='\t'):
    if row[0] in ('P01','P01C','P01M','P03','P03C','P03T','S01','S02'):
        f=(public if row[0][0]=='P' else schedule)/row[4]
        assert file_sha(f)==row[7]
        verified[row[0]]=f
assert len(verified)==8
data=json.loads(verified['P01'].read_text())['kernels']
local=tab(one('E40019-b300-reference-launches.tsv'))
eight={'l1tex__data_bank_conflicts_pipe_lsu_mem_shared.sum','l1tex__data_pipe_lsu_wavefronts_mem_shared.sum','smsp__thread_inst_executed_per_inst_executed.ratio','smsp__sass_average_branch_targets_threads_uniform.pct','l1tex__t_requests_pipe_lsu_mem_global_op_atom.sum','l1tex__t_requests_pipe_lsu_mem_global_op_red.sum','sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_active','sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed'}
assert len(local)==len(data)==20 and {r['case'] for r in local}=={x['label'] for x in data}
for s,r in zip(data,local):
    m=s['ncu'];assert not m.keys()&eight
    assert (s['label'],s['kernel'],s['launch_index'])==(r['case'],r['kernel_filter'],int(r['launch_skip']))
    for field,raw in [('grid_blocks','launch__grid_size'),('block_threads','launch__block_size'),('dynamic_shared_B_per_block','launch__shared_mem_per_block_dynamic'),('duration_ns','gpu__time_duration.sum')]:
        assert int(r[field])==m[raw]
    for reason in ('mio_throttle','short_scoreboard','long_scoreboard'):
        assert float(r[reason+'_per_issue_active_ratio'])==m['smsp__average_warps_issue_stalled_'+reason+'_per_issue_active.ratio']
shared=[r for r in local if r['kernel_filter']=='smem_bw_kernel'];assert len(shared)==2
assert [int(r['duration_ns']) for r in shared]==[70368,2074912] and round(2074912/70368,2)==29.49
j=json.loads(verified['P03'].read_text());tma=one('E20027-*.md').read_text()
assert j['device']['name']=='NVIDIA B300 SXM6 AC' and j['device']['sm_count']==148 and j['sm_clock_mhz_measured']==2030.94
for r in j['bulk_g2s_latency']:
    assert f"| {r['bytes']:,} | {r['l2_cycles']:,} | {r['hbm_cycles']:,} |" in tma
for r in j['bulk_g2s_bandwidth']:
    assert f"| {r['chunk_bytes']//1024} | {r['one_sm_bytes_per_clk']:.4f} | {r['allsm_bytes_per_clk_per_sm']:.4f} | {r['allsm_GBps']:,.2f} |" in tma
assert round(84.5816*2.03094,2)==171.78 and 148*((8<<30)//148//32768)*32768==8588754944
for k,s in [('S01','B300 128.0'),('S02','129 for the holder and 255 for the waiter')]:
    assert s in verified[k].read_text()
with (D/'gap08_b_collector_receipts.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['package','actual_version_build','query_bytes','query_sha256','checked']);w.writerows(journal)
print('2 actual collectors, 2×484 names and 23 calibrated names; both CC gates. 8 original public files match hashes. 20 real launch rows including 8 missing fields each; 10 latency, 3 different-normalization rate rows; 2 independent scheduler protocols.')
