"""Read pinned snapshot objects and permitted query.sh search/get replies, and check independent ledgers."""
import hashlib
import json
from pathlib import Path
import subprocess
from bs4 import BeautifulSoup

d = Path(__file__).resolve().parent
h = d.parents[2]
a = h/'atrex-kernel-agent'
base = h/'gpu_wiki_collect_20261203'
ath = h/'athanor'
aka = 'e09aea9a1c888171d188559398e9d9ebe5b9eadf'
athrev = '4b36474c3b9525e96d13427d5a241792c306bb60'
curev = 'e8ecfad75b44d1ad56264f5001d877e9e47fe080'
cyrev = '8cc965b1593e5e050b178bb62fbbdc9be0d184e8'
ppurev = 'ff1a055950ba70c308bf27357acf9bd4f7b61719'
actrev = '129651181ed29ec3d3e61df786f610926b739a9b'
nvrev = 'f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7'
src = []
def record(entity,pin,location,data):
    src.append((entity,pin,location,hashlib.sha256(data).hexdigest()))
    return data
def cmd(*args):
    return subprocess.check_output(args)
def git(repo,*args):
    return cmd('git','-C',repo,*args)
def oldtext(repo,pin,path):
    return record('git blob',pin,path,git(repo,'show',pin+':'+path)).decode()
def fileobj(repo,pin,path):
    return record('snapshot file',pin,path,(repo/path).read_bytes())
def query(term,key):
    result=json.loads(cmd('bash',ath/'b300kb/tools/query.sh','search',term))
    assert any(r['id']==key for r in result['results']), (term,key)
    data=cmd('bash',ath/'b300kb/tools/query.sh','get',key)
    obj=json.loads(data)
    record('query.sh get JSON',athrev,obj['citation'],data)
    return obj
def cell(term,key):
    obj=query(term,key)
    assert obj['confidence']=='measured'
    return json.loads(obj['claim'])
assert git(ath,'rev-parse','HEAD').decode().strip()==athrev
atomic=query('global_curve_gatomics_per_s_by_contention','q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eglobal_curve_gatomics_per_s_by_contention')
expected=dict(C1=912,C2=853,C4=735,C8=601,C16=574,C32=517,C64=461,C128=256,C256=140,C512=69,C1024=35,C4096=14,Call=1.48)
assert atomic['confidence']=='measured' and atomic['value']==expected and '每地址争用线程数' in atomic['claim']
for rate,k,op,lane in [('117.44','3fc20e4d','ld.const(LDC)',1),('155.81','0da80fe6','ld.global.nc(LDG.E.CONSTANT)',1),('2513.79','21205e75','ld.const(LDC)',32)]:
    row=cell(rate,'c:constant_cache/'+k)
    assert (row['D2_instr'],row['D4_shape']['wsBytes'],row['D9_conc']['lanes'],row['m5_latency_cyc'])==(op,65536,lane,float(rate))
    assert 'iters=4096' in row['provenance']['clean_raw']
for rate,k,size in [('592.43','ce8dc541',256),('1186.32','e37b2a60',512),('2371.47','b7c1226f',1024)]:
    r=cell(rate,'c:tma_gather4/'+k); t=r['D4_shape']
    assert [t[k] for k in ['rowBytes','tile_bytes','grid','stages','nGathers']]==[size,4*size,148,4,512]
    assert r['D5_pattern']=='random4' and r['m2_bw_gbps']==float(rate)
for rate,k,size,agg in [('711.38','98bbba4f',128,1422.76),('451.97','8527019d',16,903.94),('743.34','1f82b46f',256,1486.68)]:
    r=cell(rate,'c:nvlink_p2p/'+k)
    assert r['D4_shape']['bytes']==size*2**20 and r['m2_bw_gbps']==agg and r['D9_conc']=={'nstreams':2,'dirs':2}
    assert r['provenance']['per_dir_gbps']==float(rate)
res=query('115712','q:arch/capacity.smem.max_dynamic_smem_2cta_bytes')
lad=query('capacity.smem','q:arch/capacity.smem.occupancy_ladder')
assert res['value']==115712 and all(s in lad['provenance'] for s in ('cudaOccupancyMaxActiveBlocksPerMultiprocessor','580.105.08','13.2.51'))
assert all(s in lad['source_text']['text'] for s in ('0B→16','76KB→2','114KB→1'))
assert [233472//((n+1)*1024) for n in (75,76,113,114)]==[3,2,2,1]
cy=base/'h3/CycleScope-project/CycleScope'/cyrev
def cyobj(path):return json.loads(fileobj(cy,cyrev,'configs/mechanism_tree/blackwell/'+path))
alls=cyobj('sources.json'); A=alls['cta_barrier_release.b300.v1']; B=alls['placement.b300.v1']
assert A['evidence']==B['evidence']=='measured'
assert all(t in A['description'] for t in ('53.20/59.19/67.18/84.19/118.25','3.99 wait + 8.99 barrier + 1.00 selected','6.81 barrier','16.31 barrier + 3.02 not_selected','13.06','ceil(server_start + 14.0)'))
assert '30 % / 29 % at d = 4' in B['description']
fields=cyobj('leaves/synchronization.cta.release.json')['synchronization.cta.release.root']['fields']
assert fields['cycles']['model']['points']==[[n,14] for n in (1,4,8,16,32)] and [fields[k]['model']['value'] for k in ('service_interval_cycles','defer_stop_distance_cycles')]==[2,5]
ctrl=cyobj('leaves/control.branch.json')
for n,vals in enumerate([(13,8,0),(16,6,3)]):
    f=ctrl[f'control.branch.root/predicated_on=1/operation_class=BSYNC/branch_taken={n}']['fields']
    assert tuple(f[k]['model']['value'] for k in ('control_envelope','fallthrough_resolve_cycles','resolve_cycles'))==vals
inst=cyobj('leaves/instruction.service.json')
for op,chain in [('LDC',2),('LDCU',4)]:
    f=inst['instruction.service.root/predicated_on=1/operation_class='+op]['fields']
    assert [f[k]['model']['value'] for k in ('issue_interval_cycles','result_latency_cycles','completion_latency_cycles','return_chain','return_interval_cycles','warp_inflight_group')]==[0,1,1,chain,2,4]
    assert ('sm_service_interval_cycles' in f)==(op=='LDC')
nv=base/'h3/gpu004/napkin-math-gpu'/nvrev
pre='profiles/nvbandwidth/b300x2/'
run=json.loads(fileobj(nv,nvrev,pre+'run.json'))
assert '--testSamples' in run['command'] and '7' in run['command'] and '512' in run['command']
nvobs=json.loads(fileobj(nv,nvrev,pre+'nvbandwidth.json'))['nvbandwidth']['testcases']
smwrite=next(r for r in nvobs if r['name']=='device_to_device_memcpy_write_sm')
assert smwrite['bandwidth_matrix'][1][0]=='717.387'
for name,pin in [('cutlass',curev),('actlize',actrev),('hggc-samples',ppurev)]:
    assert git(a,'rev-parse',aka+':reference-projects/'+name).decode().strip()==pin
inc='include/cutlass/'
cu=a/'reference-projects/cutlass'
for name in ['epilogue/collective/builders/sm90_builder.inl','epilogue/collective/builders/sm90_common.inl','detail/layout.hpp','epilogue/collective/detail.hpp','epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp']:
    data=oldtext(cu,curev,inc+name)
    assert data==(cu/(inc+name)).read_text()
subs=base/'h1/aka'/aka/'reference-projects'
ai='Samples/5_Performance/aiu_throughput/'
aiusrc=oldtext(subs/'hggc-samples',ppurev,ai+'aiu_throughput.hg')
aiudoc=oldtext(subs/'hggc-samples',ppurev,ai+'README.md')
bank=oldtext(subs/'hggc-samples',ppurev,'Samples/5_Performance/smem_bank_conflict/smem_bank_conflict.hg')
assert all(s in aiusrc for s in ['{16, 32, 64, 128, 256}','big_h * MAT_C * 2','aiu.gbps / cp.gbps','kIterations = 1000','ppu.tc01.ldmatrix.swzl','<<<1, n_threads'])
assert 'ppu001 only' in aiudoc
assert all(s in bank for s in ['{1, 2, 4, 8, 16, 32}','kBlockSize * kReads * sizeof(float)','(tid * stride + i) % kSmemFloats','gbps / baseline'])
assert len(set((i*8)%32 for i in range(32)))==4 and len(set(i*8 for i in range(32)))==32 and 256*256*4==262144
ppu=oldtext(a,aka,'src/aka/execution/skills/ppu-acu-joint-profile/references/ppu0015_bottlenecks.md')
assert all(s in ppu for s in ['tc02','1024-byte','64-byte blocks','128-byte and 256-byte','2D tile and 5D im2col'])
act=oldtext(subs/'actlize',actrev,'include/cute/arch/copy_ppu0015_aiu.hpp')
assert all(f'PPU0015_AIU_LOAD_IMPL<NumBitsPerTMA, {bits},' in act for bits in [8,16,32]) and '__HGGC_ARCH__ >= 150' in act
assert 'PPU0015(M890' in oldtext(subs/'actlize',actrev,'README.md')
for slug in ['2507.10789v2','2512.02189v3']:
    root=base/'h1/arxiv'/slug
    doc=BeautifulSoup(fileobj(root,slug,slug+'.html'),'html.parser')
    fileobj(root,slug,slug+'.pdf')
    def rows(id):
        return [[' '.join(e.stripped_strings) for e in tr.find_all(['td','th'])] for tr in doc.find(id=id).find_all('tr')][1:]
    def words(id):return ' '.join(doc.find(id=id).stripped_strings)
    if slug.startswith('2507'):
        assert [r[-2:] for r in rows('S7.T7')]==[['0.887','0.233'],['0.554','0.191'],['0.674','0.192'],['0.759','0.217'],['0.239','0.134']]
        assert all(s in words('S7.F11') for s in ['4.710 ms','omitted from the graph'])
        assert round(2*8192**3/(.004710*1e12),2)==233.44 and '1024 times' in words('S4.SS2')
        assert 'serialized,' in words('S4.I1.i1') and 'independent instructions' in words('S4.I1.i1')
    else:
        assert [r[-3:] for r in rows('S7.T14')]==[['5.08','3.16×','39.32'],['4.94','3.16×','201.44'],['5.03','3.16×','71.93']]
        assert [r[-3:-1] for r in rows('S5.T3') if r[0].endswith('KB')]==[['1','1024'],['2','512'],['8','256'],['8','256']]
        assert 'peak single-operation throughput' in words('S4.SS1.SSS2')
        t=' '.join(doc.stripped_strings)
        assert 'software compression' in t and 'an estimated 3.16' in t
(d/'audit2a_source_entities.tsv').write_text('type\tversion\tentity\tsha256\n'+''.join('\t'.join(r)+'\n' for r in src))
print(f'{len(src)} source entities verified. Compiled cases are recorded separately. No device run.')
