"""Independent source/recalculation and host-only checks. Writes only its stdout."""
from pathlib import Path
from statistics import median, mean
from hashlib import sha256
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from bs4 import BeautifulSoup
import csv, io, json, os, re, runpy, subprocess, tarfile

P = Path(__file__).resolve().parent
H = P.parents[2]
W = Path('/tmp/gpu-wiki-followup-r2-02wskdt3/gpu_wiki')
SRC = H/'gpu_wiki_collect_20261203'

def run(cmd, ok=0):
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    assert proc.returncode==ok, (cmd,proc.returncode, proc.stdout[-1200:])
    return proc.stdout

def obj(key):
    raw=run(['bash',H/'athanor/b300kb/tools/query.sh','get',key]); d=json.loads(raw)
    print('ATH',key,d['confidence'],sha256(raw.encode()).hexdigest()[:12])
    return d

def cell(key):return json.loads(obj(key)['claim'])
def pin(path):
    raw=path.read_bytes();print('file',path.name,sha256(raw).hexdigest()[:14]); return raw

def html(num):return BeautifulSoup(pin(SRC/'h1/arxiv'/num/(num+'.html')),'html.parser')

for k,bytes_,ms,r in [('global_ld/1c19a791',536870912,.08723,6154.52),('global_ld/814c76c6',268435456,.06387,4202.71),('global_ld/34bb3059',134217728,.04630,2898.62),('v8_align/10ff58c7',536870912,.08682,6184.01),('cp_async/ad2088c8',310378496,.05072,6119.45),('cp_async/25652efd',310378496,.05021,6181.85)]:
    x=cell('c:'+k); log=x['provenance']['clean_raw']; assert f'moved={bytes_}' in log and x['m2_bw_gbps']==r and float(re.search(r'ms=([.\d]+)',log)[1])==ms
    calc=bytes_/(ms*1e6); assert abs(calc/r-1)<.00014
    print('useful B, rounded ms, published GB/s, rounded recompute',bytes_,ms,r,round(calc,3))
assert '部分L2' in obj('q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ecoalesced_stride1_gbps')['provenance']
curve=obj('q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps')['value'];assert [curve['s1'],curve['s2']]==[2334,1583]
addr=runpy.run_path(str(W/'examples/memory/warp_addresses.py'))['covered']
for offset,w,s,expect in [(0,4,1,4),(0,4,2,8),(4,4,1,5),(0,16,1,16),(0,16,2,32),(0,32,1,32)]:
    assert addr((offset+w*s*i for i in range(32)),w,32)==expect
print('32-lane address-only sectors: 4,8,5,16,32,32')
print('published address example',run(['python3',W/'examples/memory/warp_addresses.py']).splitlines()[9:11])
grid=obj('c:grid_sched/001cbe72')['claim'];assert all(s in grid for s in ('0.20168','"m_nsm_distinct": 148','"m_dispatch_order_exact_pct": 0','"dyn_smem_b": 115712'))
for k,cy in [('a5652521',201.01),('5e6c0f4f',38.01)]:assert cell('c:dsmem/'+k)['m5_latency_cyc']==cy
assert obj('i:fma.rn.f32/merged')['value']==4.06
for name,x in [('bar.sync','38'),('bar.arrive','29')]:assert 'latency='+x in obj('i:'+name+'/merged')['claim']
assert '混口径别名' in obj('q:code/facts._build_b300.mbarrier_latency_cyc')['claim']
assert 'deprecated: true' in obj('q:arch/rates.latency.mbarrier_cyc')['source_text']['text']
assert obj('q:arch/handshake.mbarrier.round_trip_cyc')['value']==487
legacy=obj('f:cp_async_legacy/M022')['claim'];assert all(str(v) in legacy for v in (3589,5666,5744,5476))
means={}
tar=next((SRC/'h3/Antoniomv7').rglob('study*.tar.gz'))
with tarfile.open(tar,'r:gz') as f:
    for m in f.getmembers():
        if m.name.endswith('/raw/memory_paths.csv'):
            rows=list(csv.DictReader(io.TextIOWrapper(f.extractfile(m))))
            for method in ['ldgsts','tma']:
                vals=[float(q['effective_gbps']) for q in rows if q['method']==method and int(q['stages'])==4 and int(q['bytes_in_flight_per_sm'])==65536];assert len(vals)==30
                means.setdefault(method,[]).append(median(vals))
assert [round(mean(means[k]),2) for k in ('ldgsts','tma')]==[7024.05,6961.02]; print('copy dataset 3×30 each',means)
cal=H/'gpu_wiki_gap_collect_20261204/h3/r07b/AbiralShakya__ChewingOn_RackScaleSimulation/calibration'
reg=json.loads(pin(cal/'results/b300-sxm6-ac-sm103/calibration.json')); assert re.search(r'"bytes": 32768, "l2_cycles": 616, "hbm_cycles": 1516',json.dumps(reg))
raw=pin(cal/'src/bench_tma.cu').decode();assert 'mbarrier.arrive.expect_tx' in raw and 'mbarrier.try_wait.parity' in raw
root=next((SRC/'h3/gpu004/napkin-math-gpu').iterdir()); ps=[root/'profiles/b300.measured.json',*sorted((root/'profiles/repeats/b300').glob('*.json'))]; vals=[]
for p in ps:
    doc=json.loads(pin(p));arr=doc.get('measured',doc)['gemm_shapes']['samples_ms']['gemm_shape_decode-m64_bf16']; assert len(arr)==7;vals.append(median(arr))
assert [round(2*64*8192**2/(v*1e9),2) for v in vals]==[302.47,336.11,328.40,335.72]; print('M64 four medians',vals)
q=obj('q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eglobal_curve_gatomics_per_s_by_contention')['value'];assert q['C32']==517 and q['Call']==1.48
for key,op,cy in [('3fc20e4d','ld.const(LDC)',117.44),('0da80fe6','ld.global.nc(LDG.E.CONSTANT)',155.81)]:
    v=cell('c:constant_cache/'+key);assert (v['D2_instr'],v['D4_shape']['wsBytes'],v['D9_conc']['lanes'],v['m5_latency_cyc'])==(op,65536,1,cy)
cy=next((SRC/'h3/CycleScope-project/CycleScope').iterdir())/'configs/mechanism_tree/blackwell'; c=json.loads(pin(cy/'sources.json')); rel=c['cta_barrier_release.b300.v1']['description'];assert all(x in rel for x in ('16.31 barrier + 3.02 not_selected','84.19','ceil(server_start + 14.0)'))
svc=json.loads(pin(cy/'leaves/instruction.service.json'));assert [svc['instruction.service.root/predicated_on=1/operation_class='+v]['fields']['return_chain']['model']['value'] for v in ('LDC','LDCU')]==[2,4]
lad=obj('q:arch/capacity.smem.occupancy_ladder');assert all(x in lad['source_text']['text'] for x in ('76KB→2','114KB→1'));assert [233472//(1024*(s+1)) for s in (75,76,113,114)]==[3,2,2,1]
test=json.loads(pin(root/'profiles/nvbandwidth/b300x2/nvbandwidth.json'))['nvbandwidth']['testcases'];assert next(q for q in test if q['name']=='device_to_device_memcpy_write_sm')['bandwidth_matrix'][1][0]=='717.387'
a=cell('c:nvlink_p2p/8527019d');assert (a['D4_shape']['bytes'],a['m2_bw_gbps'],a['provenance']['per_dir_gbps'])==(16*2**20,903.94,451.97)
a=cell('c:tma_gather4/ce8dc541');assert [a['D4_shape'][k] for k in ('rowBytes','stages','nGathers','grid','tile_bytes')]==[256,4,512,148,1024];assert a['m2_bw_gbps']==592.43
ppu=Path('/tmp/audit3a-ppu001.hg'); data=ppu.read_bytes() if ppu.exists() else urlopen('https://raw.githubusercontent.com/t-head/hggc-samples/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/aiu_throughput/aiu_throughput.hg',timeout=8).read();assert sha256(data).hexdigest()=='34c65913b15fdc8e7ec97a959fec74ea174fedaf2aa50f8aa4a34578e035cd94'; assert all(s in data.decode() for s in ('rows / TILE_H','big_h * MAT_C * 2','kIterations = 1000','ms / kIterations','aiu_bulk_copy_kernel<<<1, n_threads'))
print('PPU fixed-source',128//16,'warps',128*64*2,'useful B')
a=html('2507.10789v2');assert all(x in a.find(id='S7.T7').get_text(' ',strip=True) for x in ('0.759','0.217'));assert '4.710 ms' in a.find(id='S7.F11').get_text(' ',strip=True);assert round(2*8192**3/(.004710*1e12),2)==233.44
b=html('2512.02189v3');assert all(x in b.find(id='S7.T14').get_text(' ',strip=True) for x in ('circuit5M','201.44','4.94','3.16'));assert all(x in b.get_text(' ',strip=True) for x in ('71.70','60.61','pipeline','512'))
for k,nums in [('M123',['733','334.6']),('M124',['65.5'])]: assert all(s in obj('f:tcgen05_mma/'+k)['claim'] for s in nums)
with TemporaryDirectory(prefix='audit3a-native-') as tmp:
    tmp=Path(tmp); inc=H/'atrex-kernel-agent/reference-projects/cutlass/include'; p=P/'audit2a_sm90.cu'
    raw=p.read_text().replace('Built<ec::EpilogueScheduleAuto,8,8,CustomFusion>','Built<ec::EpilogueScheduleAuto,4,16,CustomFusion>')
    p=tmp/'probe.cu';p.write_text(raw)
    for i,code,txt in [(0,0,''),(1,2,'C/D Should meet TMA alignment'),(3,2,"Auto schedule doesn't support fusion")]:
        s=run(['nvcc','-std=c++17','-arch=sm_90a','-I'+str(inc),'-DPROBE='+str(i),'-c',p,'-o',tmp/'x.o'],code);assert txt in s;print('SM90 compile',i,code,txt)
    for arch in ('sm_103','sm_103a'):
        s=SRC/'h3/local/r8-sm103'/arch/'barrier_red_popc_u32/probe.ptx';run(['ptxas','-arch='+arch,s,'-o',tmp/'r.cubin']);sass=run(['nvdisasm',tmp/'r.cubin']);assert all(x in sass for x in ('BAR.RED.POPC.DEFER_BLOCKING','B2R.RESULT'));print(arch,'RED.POPC and B2R.RESULT in native assembly')
    run(['nvcc','-O3','-std=c++17','-arch=sm_103',W/'examples/memory/pointer_chase.cu','-o',tmp/'chase']);print(run([tmp/'chase','--self-check','65536','262145']).strip());print('no device observation',run([tmp/'chase','65536','262145'],77).strip())
print('PASS independent sources, native static witnesses, address and time denominators')
