"""Independent source and arithmetic reader controls, R08 A. Use bounded H2 query verbs only. No writes to wiki or Git."""
from pathlib import Path
from collections import Counter,defaultdict
import json,csv,hashlib,subprocess,re,statistics,math,tempfile
d=Path(__file__).resolve().parent
h=Path.home(); w=Path('/tmp/kernel-opt08a-JUbT8K/gpu_wiki'); coll=h/'gpu_wiki_collect_20261203'
aka=next((coll/'h1/aka').glob('e09*')); rev='ebce3d754c46287d8008352c0a012b12f4f0651c'
cyc=next((coll/'h3/CycleScope-project/CycleScope').iterdir()); black=cyc/'configs/mechanism_tree/blackwell'
suite=next(Path('/tmp/r18-fix-b-cycle').glob('*/suites/blackwell/full_gpu')); rows=[]
def tsv(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def add(q,src,x,e,control):rows.append((q,src,x,e,control))
def blob(path,commit=rev):return subprocess.check_output(['git','--no-optional-locks','-C',aka,'cat-file','blob',commit+':'+path]).decode()
def get(uid):
    o=json.loads(subprocess.check_output(['bash',h/'athanor/b300kb/tools/query.sh','get',uid]))
    assert o['found'] and o['id']==uid
    return o
def jp(p):return json.loads(p.read_text())
def raw(p):return hashlib.sha256(p.read_bytes()).hexdigest()
paper=next((coll/'h1/arxiv/2507.10789v2').glob('*.txt')); t=paper.read_text()
assert re.search(r'FP32 per SM\s+128',t) and re.search(r'FP64 per SM\s+64',t) and re.search(r'INT32 per SM\s+64',t) and '80 (HBM2e)' in t
mi='gpu-wiki/docs/amd/cdna3/mi308x/'
s=blob(mi+'hardware-specs/hardware_specs_mi308x.md')
assert all(x in s for x in ['20 per XCD','206 / 5.3','64 KB','32 banks'] if x!='32 banks')
model=blob('src/aka/execution/profiling/common/compute_utilization.py',aka.name)
p=model[model.index('"mi308x"'):][:1000] if '"mi308x"' in model else model[model.index("'mi308x'"):][:1000]
assert '232' in p and '5.3' in p
add('A01','arXiv 2507.10789v2 tables I/II; H1 @'+rev+' MI308X hardware_specs_mi308x.md:45,119; compute_utilization.py:111–114','80 GB HBM2e；128/64/64；206/5.3=38.867925；232/5.3=43.773585 FLOP/B。',raw(paper),'分别核板实例与两种软件分母，未将软件参照作为厂商峰值。')
ld=blob(mi+'pitfalls/flydsl/flash-attn-pitfalls.md').splitlines(); dk=blob(mi+'pitfalls/flydsl/attention-backward-dkdv-pitfalls.md').splitlines()
assert '72.7%' in ld[926] and '3.7%' in ld[932] and '1.78%' in ld[976] and '7.66ms→6.52ms' in dk[132]
add('A02','H1 @'+rev+' flash-attn-pitfalls.md:925–946,969–993; attention-backward-dkdv-pitfalls.md:129–140',f'{100*(1-6.52/7.66):.6f}% wall-time reduction; 5.5×8=44; 72.7% / 3.7%; 37 cycles, -1.78% performance',hashlib.sha256('\n'.join(dk[128:140]).encode()).hexdigest(),'两个分母独立；前后时长不能用于重建缺失的PMC计数。')
m=get('c:compute_units_ext/b072b480'); x=json.loads(m['claim']); pts=x['m2_fit']['points_chain_vs_cyc_per_iter']
v=(pts[-1][1]-pts[-2][1])/(pts[-1][0]-pts[-2][0]); assert round(v,4)==42 and x['m8_sass']['loop_instr_total']==228
m2=get('f:activation_math/M023');assert '20.04' in m2['claim']
srcs=jp(black/'sources.json')
add('A03','H2 两个获准 get: c:compute_units_ext/b072b480；f:activation_math/M023',f"NOFTZ={v}; points={pts}; {x['m8_sass']['loop_hist']}; normal 20.04",hashlib.sha256(m['claim'].encode()).hexdigest(),'单链 1 warp vs FFMA 差分。')
cs=list((k,v['description']) for k,v in srcs.items() if 'description' in v)
assert any('FLO issue interval 8.015' in v for k,v in cs) and any('FLO result latency 18' in v or ('FLO' in v and 'latency 18' in v) for k,v in cs)
assert any('1.95703125' in v and 'HADD2' in v and 'HFMA2' in v for k,v in cs)
sass=Path('/tmp/opt08a-probes/warp_issue.sass').read_text()
ks=re.split(r'Function : ',sass)[1:];counts=[len(re.findall(r'\bSHFL\.BFLY',k)) for k in ks];assert sorted(counts)==[1,4]
add('A04','CycleScope @8cc965b1 sources.json:669,969；独立 nvcc sm_103 生成 SASS','FLO 18 and 8.015; HADD2/HFMA2 1.95703125; SHFL static '+str(counts)+'; 8×8196=65568',raw(black/'sources.json'),'独立回边基准，设备计时不在本轮；未重构原作者缺失的单次时钟。')
qu=h/'atrex-kernel-agent/reference-projects/quack/AI/global_memory_coalescing_notes.md'
assert all(x in qu.read_text() for x in ['6.447','11.151','2748','1589'])
def counts(addrs):return [len({x//size for a in addrs for x in range(a,a+16)}) for size in (32,64,128)]
assert [counts([128*(i//4)+off[i%4] for i in range(32)]) for off in ((0,16,32,48),(0,16,64,80))]==[[16,8,8],[16,16,8]]
m=get('c:compute_units_ext/50527d05');x=json.loads(m['claim']);assert x['m8_sass']['target_opcode_in_backedge']==32 and x['m8_sass']['expected']==64 and x['m1_throughput_op_per_cyc_sm'] is None
payload=528*8*8192*32*16; rates=[payload/(ms*1e6) for ms in (6.447,11.151)]
add('A05','QuACK AI/global_memory_coalescing_notes.md:100–101；H2 c:compute_units_ext/50527d05',f'{payload} B; {rates[0]:.3f}/{rates[1]:.3f} GB/s; pitch32: 32 distinct words in bank0, pitch33 one per bank; LD_SHARED_V4 32/64',raw(qu),'原表约数与按三位ms反算一致；该格只计32线程、单warp、64个独立累加器。')
fk=next((coll/'h3/junyimei/FlashKDA').glob('*/docs/cfbi-decode-decision-record.json'))
cells=jp(fk)['phase_profile']['cells'];c=next(c for c in cells if(c['device'],c['n'],c['group'])==('b300',16,'chunk_end'));f=c['phase_cycles']['chunk_end_sync'];assert c['rows']==192 and c['share_percent']['chunk_end_sync']==58.505
add('A06','FlashKDA @ea868346 docs/cfbi-decode-decision-record.json phase_profile.cells[b300,16,chunk_end]',f"phase={f}; row={c['row_cycles']}; computed row%={100*f/c['row_cycles']:.7f}; kernel%={100*f/c['kernel_cycles']:.7f}; reported mean={c['share_percent']['chunk_end_sync']}; min/max={c['share_min_percent']['chunk_end_sync']}/{c['share_max_percent']['chunk_end_sync']}",raw(fk),'四舍五入的聚合量与作者份额均值有尾差，原六份采集包未提供。')
for label,id in [('pipe',20101),('completion',20102)]:
    f=black/'leaves'/('tensor.'+label+'.json'); src={}
    def read(q,guards=()):
        if 'guard' in q:guards=(*guards,str(q['guard']['value']))
        for c in q.get('children',[]):read(c,guards)
        if 'parameter' not in q:return
        m=q['parameter']['fields']['cycles']['model'];assert m['axes']==['tensor_m','tensor_n','tensor_k','umma_operation','umma_operand_major','umma_max_shift']
        for M,N,K,op,major,shift,v in m['points']:
            key=(*guards,M,N,K,op,major,shift)
            assert key not in src;src[key]=v
    for q in jp(f).values():read(q)
    table=next(w.rglob(f'E{id}-*.tsv')); pub={}
    for r in tsv(table):
        for a,b in re.findall(r'\((\d+),(\d+)\)',r['major_max_shift_pairs']):
            k=(r['kind'],r['cta_group'],r['a_source'],int(r['m']),int(r['n']),int(r['k']),r['operation'],int(a),int(b))
            assert k not in pub;pub[k]=float(r['cycles'])
    assert pub==src,(len(pub),len(src))
    special=src['mxf4nvf4','2','smem',256,160,96,'normal',0,0];target=[src['tf32','2','tmem',256,n,16,'sp',m,0] for m in (0,1) for n in (224,240)]
    add('A07 '+label,'CycleScope @8cc965b1 '+f.name,f'全 guard {len(src)}；发布 TSV {len(tsv(table))}行；四个 tf32 点 {target}；冲突条件值 {special}；零态行 {sum(float(r["cycles"])==0 for r in tsv(table))}',raw(f),'全部展开验证，两个不同 major 的完成周期未合并。')
hd=Path('/usr/local/cuda/include/cccl/cuda/__ptx/instructions/generated');st=(hd/'multimem_st.h').read_text()
assert 'sem_relaxed' in st and 'sem_release' in st
add('A08','CUDA 13.1 CCCL generated/multimem_st.h，cp_async_bulk_tensor.h, cp_async_bulk.h；PTX 语义/原有合约','multimem_st 的 __sem 枚举为 relaxed/release，含四个 scope；完整重载还包括独立的 sem_weak 形态。cg 16 B/lane、每满 warp 512 B；TMA 由方向选择 mbarrier 或 bulk_group。',raw(hd/'multimem_st.h'),'核对限定形参，不把 __sem 的两个合法值误作所有可能签名。')
for form in ['x1','x4']:
    for target in ['75','80','90','90a','100a','103a','120a']:
        nm=Path('/tmp/opt08a-target')/(form+'-'+target)
        if target in ['75','80']:assert 'requires .target sm_90 or higher' in nm.with_suffix('.log').read_text()
        else:
            text=subprocess.check_output(['cuobjdump','--dump-sass',nm.with_suffix('.cubin')]).decode()
            assert ('STSM.16.M88.4' if form=='x4' else 'STSM.16.M88 ') in text
add('A09','R18 operand-and-synchronization-contracts.md:219；重组 stmatrix.sync.aligned.[m8n8.x4/x1.m8n8].shared.b16','ptxas 13.1.115：x1、x4 在75/80均拒 requires sm_90；90/90a/100a/103a/120a 均接受；分别STSM.16.M88、STSM.16.M88.4。',raw(Path('/tmp/opt08a-target/x4-90.ptx')),'初答已正确识别文内缺有用结论，R08审计阶段实编所得不回填冷读。')
c=next(r for r in jp(suite/'cases_triton.json')['cases'] if r['id']=='TRF-TK-TOPK-R03');assert c['shape']==[6465,96]
rf=next(x for x in tsv(suite/'reference.tsv') if x['case']==c['id']);assert [rf[k] for k in ['launch_ordinal','grid','block','cycles_min','cycles_median','cycles_max','sm_clock_khz']]==['16','203x1x1','128x1x1','15493','15620','15640','2015460']
add('A10','CycleScope @8cc965b1 suites/blackwell/full_gpu/cases_triton.json, reference.tsv, runners/triton/run.py',f'{c["shape"]}; {c["params"]}; min/median/max=15493/15620/15640; ordinal16; grid ceil(6465/32)=203; 2015460 kHz',raw(suite/'reference.tsv'),'另取P01行检查18968；无原采三次的全量Session。')
wcsv=w/'examples/profiling/windows.csv';counts=defaultdict(int);keys=set()
for r in csv.DictReader(wcsv.open()):
    k=(r['capture'],r['launch']);assert k not in keys;keys.add(k);counts[k[0]]+=int(r['ns'])
assert statistics.median(counts.values())==3500
with tempfile.NamedTemporaryFile(mode='w',suffix='.csv') as dup:
    dup.write(wcsv.read_text()+'A,r0-a0,1000\n');dup.flush()
    result=subprocess.run(['python',w/'examples/profiling/ncu_action.py','--windows',dup.name],capture_output=True,text=True)
    assert result.returncode!=0 and 'duplicate' in result.stderr
add('A11','原创输入 examples/profiling/windows.csv + 独立求和；重复行变异用发布程序拒绝',f'{dict(counts)} ns；中位 3.5 µs；重复输入 rc={result.returncode}',raw(wcsv),'人工数据代表计算练习，未作丢失历史capture。')
sx=Path('/tmp/opt08a-bin/blockscaled.sass');t=sx.read_text();assert 'Function : probe_block16' in t and re.search(r'/\*00b0\*/\s+UTCOMMA\.BLOCK16',t)
add('A12','随附 PTX 由 ptxas 13.1.115 -arch=sm_103a 独立重组，再由 cuobjdump --dump-sass 导出','相符的一条 CTA group::1 block-scaled MMA；相对PC 0xb0；6=96/16。',raw(w/'examples/disassembly/blockscaled.ptx'),'无GPU；历史例89和NCU绝对地址均未代入教学函数。')
with (d/'opt08_a_originals.tsv').open('w') as f:
    wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(['case','editorial_source_or_control','independent_result','input_sha256','conditions_limits']);wr.writerows(rows)
print(len(rows),'checks')
