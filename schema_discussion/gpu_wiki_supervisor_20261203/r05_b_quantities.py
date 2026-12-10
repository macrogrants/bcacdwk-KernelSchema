"""Compile source-backed properties, dependency routes and genuinely named measurement curves."""
from r05_b_cells import *
from urllib.parse import unquote
import shlex
import yaml
def branch(args): return json.loads(subprocess.check_output(['bash',str(Q),*args],env=ENV))
def pterms(v):
    if not v:return {}
    s=js(v)
    out={}
    for k,pat in {'gpu':r'GPU\s*\d+|sm_10[03]a?|cc\s*10\.3','toolkit':r'(?:CUDA|nvcc|driver|ptxas)[ =v]*(?:\d+\.)+\d+', 'workload':r'\b(?:NREP|NACC|R|ILP|STAGES|grid|block|stride|warp[s]?|tile|TILE|nrep)[= ]+[\w×./,]+','timing':r'\b(?:ncu|clock64|cuEvent|cudaEvent|CUDA event|min-of-\d+|NVIDIA SMI)\b','probe':r'\b\w+(?:_probe|\.cu)\b','dimensions':r'(?<![a-zA-Z0-9])[1-9]\d*[×x]\d+(?:[×x]\d+)?|\b\d+(?:\.\d+)?\s*(?:KiB|GiB|MiB|KB|MB|GB|B|GHz)\b'}.items():
        vals=list(dict.fromkeys(re.findall(pat,s,re.I)))
        if vals:out[k]=vals
    return out
def flow(text):
    text=text.strip()
    if not text.startswith(('- {','{')):return {}
    try:
        obj=yaml.safe_load(text.lstrip('- '))
    except (yaml.YAMLError, ValueError):return {}
    if not isinstance(obj,dict):return {}
    return {k:v for k,v in obj.items() if k not in ('value','confidence','note','provenance','measured_via','measure_via','source','reason','evidence') and (isinstance(v,(float,int,bool)) or isinstance(v,str) and len(v)<50)}
def q_unit(d,condition):
    if 'unit'in d:return d['unit'],'get.unit'
    p=unquote(d['path']).lower()
    mapped={'capacity.registers.alloc_unit':('reg32/warp','get.provenance 的舍入粒度；寄存器语境'),'capacity.registers.total':('reg32/SM','p:data/gap_spec_v2.md:247'),'capacity.registers.setmaxnreg_range':('reg32/thread','setmaxnreg 受限寄存器数'),'capacity.smem.optin_max_per_block':('B/block','q:arch/capacity.smem.max_dynamic_smem_1cta_bytes'),'capacity.smem.total':('B/SM','p:data/gap_spec_v2.md:437'),'capacity.tmem.total':('col/SM','f:tcgen05_ld/M065'),'capacity.tmem.legal_sizes':('col','p:data/memory/memory.md:49'),'capacity.warps.total':('warp/SM','per-SM capacity quantity'),'memory_system.l2.partitions':('count','分区模型数量'),'gpu.l2_cache.partitions':('count','分区模型数量')}
    if p in mapped:return mapped[p]
    if p.endswith('_kb'):return 'KB','父/末级路径字段'
    if p.endswith('_factor'):return 'ratio','末级路径字段'
    if 'rates.load_patterns.items.' in p:return 'GB/s','p:data/memory/reconcile_report.md:258–278,323–332；代码回退为读入的 GB/s'
    for tail,u in [('rates.bandwidth.l2.peak_at_16mb','TB/s'),('rates.bandwidth.smem2tmem','TB/s'),('rates.bandwidth.smem_read','B/cyc/SM'),('rates.bandwidth.smem_write','B/cyc/SM')]:
        if p.endswith(tail):return u,'相关正式原子 q:arch/'+p[p.index('rates.bandwidth.'):]
    if p.startswith(('global_layout.l2_working_set_cliff.curve[','rates.bandwidth.l2.working_set_curve.curve.items[')):return 'TB/s','p:data/memory/reconcile_report.md:59–62；无工作集的单格不补猜'
    if '[' in p:
        for prefix,u in [('capacity.smem.effective_l1_kb','KB'),('isolated_read_bpcyc_per_sm','B/cyc/SM'),('peak_bpcyc_per_sm','B/cyc/SM'),('pipe_occupancy_cyc_per_x8','cyc/x8')]:
            if prefix in p:return u,'数组父字段所示；索引为条件'
        return '','该点的 value 未单列单位；条件键和指标须分别回引'
    for pat,u in [('total_bw_tb_per_s','TB/s'),('bw_tbps','TB/s'),('bw_gbps','GB/s'),('bandwidth_gbps','GB/s'),('mechanism_gbps','GB/s'),('throughput_by_stride_gbps','GB/s'),('throughput_tflops','TFLOPS'),('op_per_cyc_sm','op/cyc/SM'),('cyc_per_warp_instr','cyc/warp-instr'),('cyc_per_cp','cyc/cp'),('ghz','GHz'),('mhz','MHz'),('latency_cycles','cyc'),('penalty_cycles','cyc'),('_cyc','cyc'),('_bytes','B'),('capacity_gb','GB'),('hbm_gb','GB'),('capacity_mb','MB'),('carveout_mb','MB'),('window_mb','MB'),('cliff_gb','GB'),('_us','µs'),('width_bits','bit'),('pressure_onset_pages','pages'),('tmem_footprint_cols','col'),('sm_count','SM'),('count_per_l2','count')]:
        if pat in p:return u,'路径字段'
    return '', '源未给独立单位'
QTEXT={'smem_bandwidth.bank_limit_scope_correction':'128 B/cyc 适用于标量 b32 的重放粒度，宽访问需用自己的上限。','smem_bandwidth.conflict_penalty.closed_form':'吞吐取指令限额与 bank 带宽除以冲突路数两者的较小值。','smem_layout.bank_geometry':'共享内存按 32 bank、4 B/bank 编址。','smem_layout.xor_swizzle.perf_consequence':'此探针的 XOR 布局使吞吐恢复到无冲突对照。','tmem_layout.accumulator_readout.layout_F.perf_consequence':'layout F 的结果读出只用一半 datapath。','gpu.hbm_controller.hbm_stack.note':'HBM 参数页给出理论 7.67、实测读 6.78 TB/s，位宽 7680 bit、内存时钟 3996 MHz。','gpu.nvlink_controller.bw_per_mechanism_gbps.note':'多请求饱和的 copy engine/寄存器访问约 775/759 GB/s，单发 TMA 受时延影响。','gpu.nvlink_controller.encoding.TMA':'跨设备的张量搬运经 NVLink。','gpu.nvlink_controller.encoding.copy_engine':'DMA 大块 P2P 可接近该测试的链路上限。','gpu.nvlink_controller.encoding.register-level':'此项描述由发起线程执行的细粒度 peer 访存。','gpu.nvlink_controller.topology':'GPU 之间走 NVLink，主机使用 PCIe 5。','capacity.smem.occupancy_ladder':'每 SM 的 SMEM 预算整除每 block 的动态请求与预留量之和。'}
COMP={'gpu.copy_engine':'DMA 可用于主机与设备间、设备间的拷贝，吞吐依具体方向与大小。','gpu.hbm_controller':'HBM 控制器连接物理堆栈；通道数和映射仍需实测。','gpu.hbm_controller.hbm_stack':'组件说明报告 HBM3e，容量 287 GB、理论 7.67 TB/s、实测读 6.78 TB/s。','gpu.l2_cache':'GPU 级最后级缓存。','gpu.l2_cache.l2_partition':'4 个分区是模型假设；文档给出跨区增量约 150–250 cyc。','gpu.l2_residency_controller':'通过 PTX policy 或 CUDA window 调整 L2 驻留；超过预算可能退化。','gpu.mmu':'普通负载与 TMA 都涉及地址翻译。','gpu.mmu.tlb':'地址翻译缓存；具体表项数未由此记录确定。','gpu.nvlink_controller':'NVLink 5 GPU 互连；饱和数值需到对应 peer 探针。','gpu.xbar':'SM 到 L2 的片上互连；作者转述跨分区访问的额外时延。'}
def main():
 support={r['resolved_id']:r for r in read('r04_b_support.tsv')}; akeys={r['atom_id']for r in read('r04_a_quantities.tsv')};a_peaks={r.get('atom_id') or r.get('id') for r in read('r04_a_peak_sources.tsv')}
 sem=read('r05_b_semantic_hits.tsv')
 quantkeys={k for k,v in support.items() if v['kind']=='quantity'};old=quantkeys.copy()
 known_memory={r['returned_id'] for r in read('r04_b_quantity_branches.tsv') if r['relation']=='match'}|{r['id'] for r in read('r04_b_keys.tsv') if r['id'].startswith('q:') and '--topic memory' in r['obtained_via']}
 assert len(known_memory)==220
 q_origin={k:'R4 精确支持键' for k in quantkeys}
 for r in sem:
    if r['kind']=='quantity':q_origin.setdefault(r['id'],'search '+r['question_terms']);quantkeys.add(r['id'])
 for item in read('r04_a_quantities.tsv'):
    if '@sources/memory/' in item['citation']:
        k=item['atom_id'];quantkeys.add(k);q_origin.setdefault(k,'R4 A quantity，访存来源')
 curves=[]
 for k in sorted(old):
    if not k.endswith('[0]'):continue
    arr=k[:-3];hit=branch(['get',arr]);ids=[hit.get('id')]+hit.get('other_matches',[])
    for actual in ids:
        if actual and re.fullmatch(re.escape(arr)+r'\[\d+\]',actual):
            q_origin.setdefault(actual,'get '+arr);quantkeys.add(actual)
    curves.append([arr,1+hit.get('other_match_count',0),len(ids),','.join(ids),'仅收该具名曲线实际返回的索引键'])
 derived=[];atoms=set()
 for rr in read('r04_b_refs.tsv'):
    if rr['type']!='derived': continue
    d=ask(*shlex.split(rr['key']));q=d['quantity'];l=d['level'];obj=d.get('per_level',{}).get(l,d)
    facts=obj.get('ridge_by_operand_form',{})
    derived.append([rr['key'],q,l,obj.get('tb_per_s',obj.get('value')),d['unit'],obj['formula'],js(obj.get('inputs')),js(facts),js(d.get('atoms_cited',[]))])
    atoms.update(x for x in d.get('atoms_cited',[]) if x.startswith('q:'))
 for k in atoms:q_origin.setdefault(k,'derive atoms_cited');quantkeys.add(k)
 emit('derived',['query','quantity','level','value','unit','formula','inputs_and_source','operand_specific','atoms_cited'],derived)
 emit('quantity_curves',['named_prefix','reported_matching','actual_keys','returned_ids','boundary'],curves)
 # Confirm category through a semantic search over an exact known atom. Only exact identity qualifies.
 to_verify=sorted(quantkeys-known_memory)
 def category(k):
    b=ask('search',k,'--kind','quantity','--topic','memory','--limit','5')
    return k,any(i['id']==k and not i.get('linked_as') for i in b.get('results',[]))
 with ThreadPoolExecutor(8) as ex:
    for k,match in ex.map(category,to_verify):
        if match:known_memory.add(k)
 vals=[];secondary=[];qflags=[]
 with ThreadPoolExecutor(8) as ex:
    for k,d in zip(sorted(quantkeys),ex.map(get,sorted(quantkeys))):
        s=d.get('source_text',{});path=d['path'];conditions=flow(s.get('text','')); env=pterms(d.get('provenance') or d.get('measured_via'))
        u,ub=q_unit(d,conditions);v=d.get('value'); lab=d['claim'].partition(': ')[0]
        primary='A quantity/peak' if k in akeys|a_peaks else 'B quantity'
        use='程序/模型引用' if k.startswith('q:code/') else ('跨架构命名规格' if k.startswith('q:xarch/') else d['confidence'])
        st='explicit null' if 'value'in d and v is None else ('missing value' if 'value'not in d else 'value')
        coordinate=d['citation'].partition('@')[2] or (str(d.get('provenance','')) if str(d.get('provenance','')).startswith('code:') else '')
        if isinstance(v,str):v=QTEXT.get(unquote(path),v if len(v)<100 else '见单项原字段描述')
        if v is None and d.get('value_is_null_because'): env['null_reason_terms']=pterms(d['value_is_null_because'])
        if v is not None:
            items=list(leaves(v,'/value'))
        else:items=[('/value',None)]
        for ptr,x in items:
            vals.append([k,d['citation'],ptr,st,x if x is not None else '',u,ub,lab,js(conditions),js(env),d['confidence'],use,primary,'verified memory' if k in known_memory else 'other/unconfirmed',q_origin[k],s.get('lines',''),s.get('excerpt',False),coordinate])
        if 'also_measured'in d:
            for i,other in enumerate(d['also_measured'].get('superseded',[])):
                secondary.append([k,d['citation'],'/also_measured/superseded/'+str(i),other.get('value'),other.get('unit'),other.get('confidence'),other.get('citation',''),other.get('declared_in'),js(pterms(other.get('provenance')))])
        if v is None:
            reason=js(d.get('value_is_null_because') or d.get('measured_via') or s.get('text',''))
            # Retain the measure's engineering status, without reproducing the source span.
            classes=[name for pat,name in [('blocked|不[可能]测|not exposed|没.*暴露','此接口/探针无法直接观测'),('reprobe|needs.reprobe|待.*测|未测|pending','需专门复测'),('hypoth|推测','建模假设'),('occupancy|occup','需专门的占用探针'),('bandwidth|带宽','带宽字段无可用标量'),('latency|延迟','延迟字段无可用标量')] if re.search(pat,reason,re.I)]
            qflags.append([k,d['citation'],d['confidence'],js(list(d.keys())),','.join(classes) or '该条没有独立量值；回引底层节点说明'])
 emit('quantities',['id','citation','field','presence','value_or_semantics','unit','unit_basis','source_label','source_conditions','environment_and_method','confidence','evidence_class','primary_owner','topic_check','origin','source_span','source_excerpt','visible_source_coordinate'],vals)
 emit('quantity_missing',['id','citation','confidence','response_fields','status'],qflags)
 emit('quantity_also_measured',['id','citation','field','value','unit','confidence','independent_source','declared_in','conditions'],secondary)
 compkeys=sorted(k for k,v in support.items() if v['kind']=='component');comps=[];uniq={}
 for k in compkeys:
    d=get(k);name=d['path']; ident=k[2:];base=ident.split('#')[0];prev=uniq.setdefault(base,k)
    if '~' in ident:
        l,rel,r=base.split('~');desc={'bidi':'双向连接','controls':'管理','contains':'包含'}[rel]
        note=l+' '+desc+' '+r+('，模型声明数 '+str(d['value']) if d.get('value') is not None else '')
    else:note=COMP[ident]
    comps.append([k,d['citation'],d['confidence'],note,prev,'别处再次声明同一边' if prev!=k else '拓扑/组件描述','/claim'+(' + /value' if 'value'in d else '')])
 emit('components',['id','citation','confidence','engineering_fact','canonical_component_or_edge','relationship','field'],comps)
 print('quantity',len(quantkeys),'memory verified',len(known_memory),'new exact',len(quantkeys-old),'components',len(comps))
if __name__=='__main__':main()
