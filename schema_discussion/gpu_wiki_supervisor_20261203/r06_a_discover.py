"""Build H2 navigation through documented read-only verbs. Store coordinates and facts only."""
import csv
import hashlib
import json
import os
import re
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from r05_b_cells import extract, leaves, unit, status_for, select_env

D=Path(__file__).resolve().parent
Q=Path.home()/'athanor/b300kb/tools/query.sh'
ENV=dict(os.environ,PATH='/opt/venv/python3.13.12/bin:'+os.environ['PATH'],PYTHONDONTWRITEBYTECODE='1')
def read(file):
    with (D/(file+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def js(v): return json.dumps(v,ensure_ascii=False,separators=(',',':'))
def out(name,header,rows):
    with (D/('r06_a_'+name+'.tsv')).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def q(a):
    p=subprocess.run(['bash',str(Q),*a],env=ENV,stdout=subprocess.PIPE,check=True)
    return json.loads(p.stdout)
def batch(fn,items):
    with ThreadPoolExecutor(max_workers=8) as pool:return list(pool.map(fn,items))
def slug(t):return t.lower().replace('_','-')
def trimfacts(v):
    if isinstance(v,(float,int,bool)) or v is None:return v
    if isinstance(v,str):return v if len(v)<=80 and len(v.split())<=7 else {'text_chars':len(v)}
    if isinstance(v,list):return [trimfacts(x) for x in v]
    return {k:trimfacts(x) for k,x in v.items()}
def path_anchor(k,topic):
    f=k.lower();mb='microbench/nvidia/B300/'; hw='hardware/nvidia/B300_hardware_datasheet.md#'
    if k.startswith('p:docs/ingest_schema') or 'cost_functions' in f:return 'programming/sass/b300-blockscaled-mma.md#measurement-model'
    if 'layer2_components' in f or k.startswith('n:'):return hw+('memory' if topic=='memory' else 'execution-limits')
    if topic=='thermal' or 'thermal' in f or 'clocks' in f or 'clock_domain' in f:return hw+'clocks-power'
    if topic=='formats' or 'block_scale' in f or 'precision' in f:return 'programming/ptx/b300-blockscaled-mma.md#formats'
    if topic=='memory':return mb+'memory.md#memory-parameters'
    if topic=='sync':return mb+'warp-collectives.md#synchronization'
    if topic=='compute':return mb+'warp-collectives.md#instruction-measurements'
    return hw+('identity' if 'chip_scale' in f or 'device' in f else 'execution-limits')
def seedsets():
    seeds={};native={}
    def ingest(file,field,kind,tfield=None,topic=None):
        for r in read(file):
            k=r[field];seeds.setdefault(k,file)
            if topic or tfield:native[k]=topic or r[tfield]
    for file,field,kind,tfield,topic in [
        ('r05_a_findings','atom_id','finding','topic',None),('r05_a_variants','atom_id','instr',None,'instructions'),
        ('r05_b_cell_context','id','cell','topic',None),('r05_a_quantities','atom_id','quantity',None,None),
        ('r05_b_quantities','id','quantity',None,None),('r05_b_schemas','id','schema',None,None),
        ('r05_b_components','id','component',None,'memory'),('r05_a_support','id','mixed',None,None),
        ('r05_a_pages','page_id','page',None,None),('r05_b_page_routes','id','page',None,None),
        ('r05_a_extra_routes','id','mixed',None,None),('r04_b_support','resolved_id','mixed',None,None),
        ('r04_b_keys','id','mixed',None,None),('r04_b_quantity_branches','returned_id','mixed',None,None),
        ('r04_b_component_queries','id','mixed',None,None),('r05_b_semantic_hits','id','mixed','topic',None)]:
        ingest(file,field,kind,tfield,topic)
    seeds.pop('',None)
    for r in read('r05_b_quantities'):
        if r['topic_check']=='verified memory':native[r['id']]='memory'
    for r in read('r04_b_quantity_branches'):native[r['returned_id']]='memory'
    ins_context={i['atom_id'] for i in read('r04_a_instruction_context')}
    for r in read('r05_a_support'):
        k=r['id']; kind=r['kind']
        native[k]=({'quantity':'instructions','technique':'techniques','pending':'pending','deadpath':'dead_paths'}.get(kind) or ('instructions' if k in ins_context else 'techniques'))
    for r in read('r05_b_schemas'):native[r['id']]='formats' if 'mma_shape' in r['id'] else 'sync'
    for r in read('r05_b_page_routes'):
        if r['id'].startswith('p:data/memory/'):native[r['id']]='memory'
    return seeds,native

# Each search addresses an identified engineering question; keep the returned IDs and budget.
SEARCH={
('compute','cell'):[
('gaps U1–U6 §208–312','FFMA fmaheavy fmalite sustained peak'),('gaps U1–U6 §208–312','IMAD LOP3 three source throughput'),
('gaps U1–U6 §208–312','MUFU.EX2 MUFU.LG2 SFU pipe latency'),('gaps U1–U6 §208–312','F2F F2FP packed scalar issue'),
('gaps U1–U6 §208–312','HFMA2 divergence BSSY BSYNC'),('gaps U1–U6 §208–312','DFMA double precision shared scheduler'),
('gaps U1–U6 §208–312','URF UIADD3 uniform compiler blocked'),('gaps U1–U6 §208–312','IADD CHAIN strength reduction'),
('gaps U1–U6 §208–312','LD_GLOBAL_V4 register spilling high ILP'),('gaps U1–U6 §208–312','POPC FLO slope'),('gaps U1–U6 §208–312','CVT_RT_BF16 round trip conversion')],
('sync','cell'):[
('gaps S/G + gate','sched_issue victim HFMA2 tcgen05.mma contained'),('gaps S/G + gate','sched_issue per scheduler issuer simultaneous independent'),
('gaps S/G + gate','grid_sched dispatch spearman cluster residency dynamic smem'),('gaps S/G + gate','grid_sched_raw cooperative grid sync release spin atomic control'),
('gaps S/G + gate','persistent multiwave imbalance endtime dispersion wave boundary'),('gaps S/G + gate','async_occupancy_gpu_log contaminated GPU gate verdict')],
('chip','quantity'):[('卡档','B300 device properties compute capability identity SKU'),('卡档','chip_scale SM GPC count CUDA cores warp scheduler per SM'),
('卡档','clocks cudacore tensor boost nominal DVFS TDP'),('卡档','B300 PCIe NVLink link width host NUMA'),('卡档','cross architecture tensor_peak_tflops precision'),
('卡档','launch limits blocks threads maximum register shared per block'),('卡档','GB300 HBM capacity memory bus clock')],
('compute','quantity'):[('gaps U1–U6','FP32 INT32 SFU FP64 lane rate sustained peak'),('gaps U1–U6','pipe fmaheavy fmalite theoretical occupancy instruction issue'),
('模型成本表','instruction level parallelism dependency issue depth'),('模型成本表','tensor core scaling M N K blockscale overhead source cadence'),
('模型成本表','cp async TMA operand supply overlap bandwidth'),('gaps U1–U6','FP8 FP4 packed scalar conversion op per cyc'),('模型成本表','per instruction ibuffer depth register occupancy'),
('gaps U1–U6','SASS pipeline executed instructions fmaheavy histogram')],
('sync','quantity'):[('S/G 调度','cluster launch control dispatch cancel first wave resident slots'),('S/G 调度','persistent launch overhead endtime imbalance grid feed'),
('S/G 调度','mbarrier arrive try_wait parity cycle cost'),('S/G 调度','scheduler coexistence single subpartition warp issue'),
('S/G 调度','barrier sync costs CTA cluster grid spin'),('S/G 调度','async occupancy contained TMA tcgen05.fence issuer wait')],
('formats','quantity'):[('MXFP4 GEMM','block_scale sf layout operand precision scale vector mxfp4 nvfp4'),
('MXFP4 GEMM','E2M1 E4M3 E5M2 TF32 f8f6f4 format support packing'),('MXFP4 GEMM','M N K tcgen05.mma shape alignment sparse K packed'),
('MXFP4 GEMM','capabilities FP64 FP32 accumulation allowed precision')],
('thermal','quantity'):[('steady_thermal','thermal steady power draw clock tensor duty DVFS temperature sustained'),
('steady_thermal','power idle clocks cooldown baseline mixed load tensor fp32 SM clock'),
('steady_thermal','energy efficiency warmup throttle limit equilibrium')],
('chip','component'):[('拓扑卡档','GPU contains clock domains PCIe chip')],
('compute','component'):[('SM 拓扑','GPC TPC SM subpartition tensor_core warp_scheduler'),
('SM 拓扑','register_file SMEM TMEM LSU load_store_unit tensor_core TMA'),('SM 拓扑','fp64 int32 fp32 core SFU uniform ALU pipeline'),
('SM 拓扑','GSP PMU dispatch control instruction cache scoreboard operand collector')],
('sync','component'):[('同步拓扑','cluster launch control gigathread engine cluster_cga dsmem barrier scoreboard'),
('同步拓扑','subpartition warp scheduler dispatch mbarrier sync')],
('chip','page'):[('卡档及工程文档','B300 architecture component topology GPU card measured cost register SM limits'),
('卡档及工程文档','ingest schema PTX SASS pipeline measurement calibration coverage'),('卡档及工程文档','probe measurement hardware clocks thermal latency compute')]
}
def main():
    seeds,native=seedsets(); obtained=defaultdict(set); seen_by_topic=defaultdict(set);logs=[];named={}
    def runjobs(jobs):
        unique={}
        for a,t,why in jobs:unique.setdefault(tuple(a),(t,why))
        for (a,(t,why)),res in zip(unique.items(),batch(q,list(unique))):
            found=[]
            def register(k,cert=False):
                if not k or not isinstance(k,str) or not re.match(r'^(?:pr|[qpfntcdism]):',k):return
                obtained[k].add(js(a));found.append(k)
                if cert and t:seen_by_topic[k].add(t)
            for sub in ('atoms','results','cells','pages','key_constraints'):
                for it in (res[sub] if isinstance(res.get(sub),list) else []):
                    if isinstance(it,dict):
                        register(it.get('id') or it.get('atom'),bool((a[0]=='topic' and sub=='atoms') or (a[0]=='search' and not it.get('linked_as'))))
                        if isinstance(it.get('sibling_atoms_folded'),int) and t and not it.get('linked_as'):named[(it.get('id'),t)]=it['sibling_atoms_folded']
            if a[0]=='get':
                register(res.get('id'))
                for k in res.get('other_matches',[]):register(k)
            limits={k:res[k] for k in ('count','total','total_matches','distinct_groups','showing','other_match_count','truncated','omitted_for_cap','reduced_to_fit_cap','_truncated','found') if k in res}
            if a[0]=='verify':limits.update({k:res[k] for k in ('atoms','atoms_probe_harness','atoms_pending_review','n_pass','n_checks','skipped')})
            if a[0]=='topic' and len(a)==1:limits['topics']=res['topics']
            logs.append([js(a),why,t,js(limits),js(found),js(res.get('source_files',[])),len(js(res)),hashlib.sha256(js(res).encode()).hexdigest()])
    jobs=[(['topic'],'','主题及 kind 原生计数'),(['verify','--group','anchors'],'','原生锚量与源表边界')]
    for t in read('r04_a_anchor'):jobs.append((['topic',t['topic'],'--atoms-only','--limit',t['total']],t['topic'],'该主题的正式样本及容量'))
    for r in read('r05_b_family_coverage'):jobs.append((['cells','c:'+r['family']+'/'],r['topic'],'实名 cell 族分母'))
    for r in read('r04_a_quantity_bounds'):jobs.append((['get',r['denominator_get']],'','R4 六测量组与峰值 namespace 边界'))
    for r in read('r05_b_quantity_curves'):
        if int(r['actual_keys'])<int(r['reported_matching']):
            jobs.append((['get',r['named_prefix']],'','具名数组实际列键与全长'))
            jobs.append((['get',r['named_prefix'].split('.curve')[0]],'','具名父项的完整可见数组'))
    for (topic,kind),questions in SEARCH.items():
        for reason,terms in questions:jobs.append((['search',terms,'--kind',kind,'--topic',topic,'--limit','20'],topic,reason))
    for t in ('chip','compute','sync','formats','thermal','memory','instructions'):jobs.append((['page',t],'','主题及相关来源页'))
    runjobs(jobs)
    # Follow topology nodes already returned by a public search; retrieve the named component's
    # own pages, quantities and connections. This is one question per real hardware component.
    nodes=set(k[2:].split('~')[0] for k in set(seeds)|set(obtained) if k.startswith('n:'))
    for k in list(seeds)+list(obtained):
        if k.startswith('n:') and '~' in k:nodes.add(k.split('~')[-1].split('#')[0])
    for k in list(obtained):
        if k.startswith('p:data/arch/layer2_components/'):
            nodes.add(k[len('p:data/arch/layer2_components/'):].rsplit('/',1)[0].replace('/','.'))
    jobs=[]
    for name in sorted(nodes):
        leaf=name.split('.')[-1]
        jobs.append((['page',leaf],'','实名硬件组件 '+name+' 的技术页和边'))
        jobs.append((['search',name,'--kind','quantity','--limit','20'],'','实名硬件组件 '+name+' 的容量、速率或约束'))
        jobs.append((['search',name,'--kind','component','--limit','20'],'','实名硬件组件 '+name+' 的连接关系'))
    runjobs(jobs)
    # All legacy parent rows/axes declared in a returned span, with explicit list of objects.
    # Only dereference an array point when it has a displayed row and value in its parent.
    curve=[]
    import yaml
    for r in read('r05_b_quantity_curves'):
        if int(r['actual_keys'])>=int(r['reported_matching']):continue
        arr=r['named_prefix'];parent=arr.split('.curve')[0];obj=q(['get',parent]);txt=obj['source_text']['text']
        rows=[]
        for block in re.findall(r'-\s*(\{[^{}]+\})',txt):
            e=yaml.safe_load(block)
            if isinstance(e,dict) and 'value' in e:rows.append(e)
        assert len(rows)==int(r['reported_matching']),(arr,len(rows))
        for i,e in enumerate(rows):
            k=f'{arr}[{i}]';hit=q(['get',k]);assert hit.get('id')==k and hit.get('value')==e['value']
            obtained[k].add('公开父数组第 '+str(i)+' 个零基实列；get '+parent)
            curve.append([k,parent,i,js({a:b for a,b in e.items() if a!='value'}),e['value'],obj.get('unit',''),hit['citation'],obj['citation']])
        k0=arr+'[0]';m=q(['search',k0[2:],'--kind','quantity','--topic','memory','--limit','9'])
        # Topic search folds identical path stems. The declared group has the same size as the
        # fully observed array only when that representative's sibling count matches.
        matches=[h for h in m['results'] if h['id']==k0]
        if matches and 1+matches[0].get('sibling_atoms_folded',0)==len(rows):
            for i in range(len(rows)):seen_by_topic[f'{arr}[{i}]'].add('memory')
        logs.append([js(['search',k0[2:],'--kind','quantity','--topic','memory','--limit','9']),'具名数组在 memory 中的折叠组大小','memory',js({'siblings':[(h['id'],h.get('sibling_atoms_folded',0)) for h in matches]}),js([h['id'] for h in m['results']]),'[]',len(js(m)),hashlib.sha256(js(m).encode()).hexdigest()])
    out('curve_points','atom parent index axis value parent_unit citation parent_citation',curve)
    out('queries','argv question native_topic counts_and_caps returned_keys source_coordinates canonical_json_chars canonical_sha256',logs)
    out('discovery','atom r45_disposition_source observed_by native_topic_proof known_native_topic',[[k,seeds.get(k,''),js(sorted(obtained[k])),js(sorted(seen_by_topic[k])),native.get(k,'')] for k in sorted(set(seeds)|set(obtained))])
    out('folds','representative native_topic siblings_returned_count',[(k,t,n) for (k,t),n in sorted(named.items())])
if __name__=='__main__':main()
