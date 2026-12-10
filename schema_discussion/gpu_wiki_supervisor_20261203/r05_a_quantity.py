"""Read qualified metric values and preserve physical units and distinct observations."""
from r05_a_facts import *
from collections import defaultdict
import yaml

METHODS={
'compute_units-':'单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。',
'issue_slot-':'M128N128K32、f8f6f4，fresh-write，计时区不含 commit/wait。该探针把发起速率与执行/完成分开。',
'issue_misc-':'同类 burst 扫 R1–32 与 warp1/2/4；TMEM store 在末尾 wait::st，共享读不需异步完成通知。',
'mma_shape-':'按形状重复观察发射/管线占用，曲线的轴值应取真实参数字段；仅有数组位置时不推断实际尺寸。',
'async_occupancy-':'两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。',
'tmem_ld-smem-':'32x32b.xW，计时不含 wait::ld，按斜率收敛段取发射率；NREP2000/3000 对照。',
'pipe_occupancy-':'按每指令字节数与每周期带宽折算管线占用；检查单项证据等级与是否另有直接观测。',
'tma_issue-':'2D TMA 搬运 64×32 BF16（4096B），burst 各次目标槽不重叠；发射与完成分窗计量。',
'bulk_issue-':'线性 bulk 的 burst 斜率/截距与冷完成区分；各字段按单项 provenance 解释。',
'coexist-':'单发起者每组四 MMA 后 commit 一次但不等，改变 A 源或 B 收集器，检验 SMEM 供给是否约束节奏。',
'grid_sched-':'设备 globaltimer 记录 CTA 时段；该组还用 host event 对照端到端时间。不同字段可能是测得、两点模型或不可直接归因的代理。',
'lane_rate.yaml':'按 SASS 或操作数精度从原探针投影 lane/元素率，用原单位判断粒度。',
'issue_cost.yaml':'从已命名的操作/探针表汇总。完成、发射、启动者范围与占用各按字段解释。',
'sync_cost.yaml':'按同步原语及线程/CTA 范围回到原行；含发射、完成和 ID 容量等不同量。',
'rates.yaml':'接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。'}
def flow(t):
    rows=[]
    for s in re.findall(r'\{[^{}]+\}',t):
        try:m=yaml.safe_load(s)
        except yaml.YAMLError:continue
        if not isinstance(m,dict) or not all(isinstance(k,(int,str)) for k in m):continue
        kept={str(k):v for k,v in m.items() if isinstance(v,(int,float,bool)) or isinstance(v,str) and len(v)<=45 and re.fullmatch(r'[\w.+:→×~/\- ]+',v) and len(v.split())<=4}
        if kept:rows.append(kept)
    return rows
def limits(t):
    pats=r'(?i)\b(?:NREP|NACC|ILP|warp[s]?|R|NCHAIN|K|grid|REPEATS|NB|N|ctas|cta_count|fetchers|stages)\s*(?:[=:×~]?\s*)\d+(?:\s*[.→–/,x~×\-]+\s*\d+)*|(?:单|双|每)\s*(?:warp|CTA|SM)|\b\d+[- ](?:warp|CTA|SM|threads?)s?\b|\bM\d+N\d+(?:K\d+)?'
    return list(dict.fromkeys(s.strip() for s in re.findall(pats,t)))
def extra_scalars(t):
    return [{'field':k,'value':v} for k,v in re.findall(r'(?<![\w])([A-Za-z_][\w.-]*):\s*(-?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?|true|false|null)(?!\w)',t) if k not in ('value','confidence')]
def source_tags(t):
    return list(dict.fromkeys(re.findall(r'(?i)\b(?:sm_\d+[af]?|B300|L20D|GPU\s?\d|cc\s?10\.3|(?:nvcc|driver|CUDA)[\s=:v]+\d+(?:\.\d+)*)\b',t)))
def build():
    base=readtab('quantities');peaks=readtab('peak_sources')
    rr=pool(exact,[i['atom_id'] for i in base+peaks]);by={r['id']:r for r in rr}
    for key in sorted({r['path'].split('.curve')[0] for r in rr if '.curve' in r['path']}):
        key2='q:arch/'+key
        if key2 in by:continue
        got=ask('get',key2)
        if got.get('id')==key2:by[key2]=got
    out=[];obs=[]
    for row,q in zip(base+peaks,rr):
        i=q['id'];p=q['path'];v=q.get('value');s=q.get('source_text',{});raw=s.get('text','');pr=str(q.get('provenance') or '');m=str(q.get('measured_via') or '');cit=q['citation'];f=cit.split('@')[-1].split(':')[0].rsplit('/',1)[-1]
        ctx=next((v for k,v in METHODS.items() if f.startswith(k)), '精度/架构的来源字面量；由 derive 的具体形式计算整卡上限。')
        conf=q['confidence']; last=p.rsplit('.',1)[-1];classif=last
        if row in peaks:
            classif='原标签下的峰值来源声明'
        elif v is None:
            classif='源投影没有单一数值'
        elif '.curve' in p or '.items[' in p:
            classif='源表数组中的一个投影；须按相应轴和量名解释'
        elif 'dep_latency' in p:classif='依赖链结果延迟'
        elif 'peak_op_per_cyc' in p:classif='每 SM 的峰值操作率'
        elif 'single_warp_issue' in p:classif='单 warp 独立发起的边际周期/warp 指令'
        elif 'pipe_occupancy' in p:classif='执行管线占用或带宽折算'
        elif 'resource_occupancy' in p:classif='所列资源占用周期'
        elif 'issue_occupancy' in p:classif='发起者占用周期'
        elif 'issuer_scope' in p:classif='发起线程/warp 的语义范围'
        elif 'completion' in p:classif='异步完成或其比值/代理，须看字段与单位'
        elif 'per_opcode' in p:classif='按 opcode 的来源速率、倍率或时延'
        elif '.opclass' in p:classif='opclass 模型值，未证为实测' 
        if '占位' in pr or '占位' in m:classif='占位；原数的计量维度不支持字段所指物理量'
        if '参考' in pr and conf!='measured':ctx+=' 属参考/待复核口径。'
        unit=q.get('unit');fieldhint=next((v for k,v in [('single_warp_issue_cyc_per_warp_instr','cyc/warp-instr'),('peak_op_per_cyc_sm','op/cyc/SM'),('dep_latency_cyc','cyc'),('speedup_vs_scalar','× vs scalar'),('latency_cyc','cyc'),('cyc','cyc')] if last.endswith(k)),None)
        pruned=False;detail=flow(raw)
        if '.curve' in p or '.items[' in p:
            parent=i.split('.curve')[0] if '.curve' in i else i.split('.items[')[0]
            q0=by.get(parent,{})
            parenttext=q0.get('source_text',{}).get('text','')
            idx=int(re.search(r'\[(\d+)\]$',p)[1]) if p.endswith(']') else None
            entries=[x for x in flow(parenttext) if 'value' in x]
            if idx is not None and len(entries)>idx and entries[idx].get('value')==v:
                detail=[entries[idx]];parentloc=q0['citation']
            else:
                parentloc='';pruned=not detail
        else:parentloc=''
        if 'single_warp_issue' in p:ctx+=' 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。'
        elif 'dep_latency' in p and v is None:ctx+=' 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。'
        if i=='q:arch/issue_cost.tmem_st.default.issue_occupancy_cyc':ctx+=' R 末等待写完成，4.12 是发起槽纯占用的上界。'
        elif i=='q:arch/issue_cost.bulk_load.default.completion_latency_cyc':ctx+=' 3966 的原量是 GB/s；该数不能作冷完成周期。'
        if 'issue_slot-' in f:ctx+=' 原机标签 L20D/CC10.3，未锁频，NREP500/1500。'
        if '.rates' in p or p.startswith('rates.latency.opclass'):ctx+=' 物理含义须按正式键的原范围，缺原单位则不回填。'
        sourceclass='源表未给文件和行号，仅正式键可回查' if '@' not in cit else ('源锚行和 span '+s.get('lines','') if s else '精确引用行；本次 get 无额外源 span')
        out.append({'atom_id':i,'path':p,'value':json.dumps(v,ensure_ascii=False) if v is not None else 'null','numeric_or_other_type':type(v).__name__,'explicit_unit':unit or '未给','unit_named_in_field_only':fieldhint or '','confidence':conf,'physical_quantity':classif,'method_conditions':ctx,'probe_parameters_in_provenance':limits(pr),'probe_parameters_in_record':limits(raw),'measurement_method_signals':flags(m+' '+pr+' '+raw,METHOD),'scope_device_labels_in_provenance':source_tags(pr),'source_field_values':extra_scalars(raw),'structured_conditions_from_source':detail,'matched_curve_parent':parentloc,'source_curve_axes_incomplete':pruned,'citation':cit,'source_coordinates':sourceclass,'original_fields':'/value /unit /provenance /measured_via /source_text','disposition':('缺测/无单一标量；见源条件' if v is None else '可见投影已取，轴/单位缺项待核' if pruned else '实取；按来源置信解释'),'anchor':('hardware/nvidia/B300_hardware_datasheet.md#tensor-core' if row in peaks and ('sm_103' in i or '_b300.' in i) else ('hardware/nvidia/'+i.split('/')[1]+'#tensor-core' if row in peaks else anchor('quantity-'+str(row['scope']).split('"')[1])))})
        for n,x in enumerate(q.get('also_measured',{}).get('superseded',[])):
            obs.append({'atom_id':i,'pointer':f'/also_measured/superseded/{n}','value':x.get('value'),'original_unit':x.get('unit'),'confidence':x.get('confidence'),'citation':x.get('citation'),'retained_pointer':'/also_measured/retained','retained_value':v,'retained_unit':q.get('unit'),'retained_citation':cit,'method_signals':flags(str(x.get('provenance')),METHOD),'probe_parameters':limits(str(x.get('provenance'))),'source_device_tags':source_tags(str(x.get('provenance'))),'disposition':'独立来源另保留，投影数与取代来源不重复统计'})
    write('quantities',out);write('also_measured',obs)
if __name__=='__main__':build()
