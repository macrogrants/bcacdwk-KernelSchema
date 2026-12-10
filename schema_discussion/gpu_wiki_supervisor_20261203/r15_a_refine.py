"""Reader-oriented grouping, with original physical identities kept in routes and evidence."""
from r15_a_common import *
from decimal import Decimal,InvalidOperation
from collections import defaultdict
from urllib.parse import unquote

# Types below are identified by the original field/operation, not by coincidences in its digits.
def eqnum(s,t):
    try:return Decimal(str(s).replace(',',''))==Decimal(str(t).replace(',',''))
    except InvalidOperation:return str(s).strip()==str(t).strip()
def fieldval(s,u):
    s=str(s).strip();u=str(u).strip();return s+((' '+u) if u and not s.endswith(' '+u) and u not in ('verdict','null') else '')
def fieldproof(x):
    parts=x['physical_source'].split(' | ')
    return {p for p in parts if re.fullmatch(r'sources/[^ ]+\.csv:\d+',p)}
def instruction_rows():
    from r15_a_ath_pages import VAR,BUILDS,titlefam
    hist=groupby(rawrows('r10_b_instruction.tsv.gz'),lambda z:z[0]['formal_anchor'])
    evidence=[]
    for k,v in VAR.items():
        a=v['anchor'];book='opcode-'+slug(v['family']);title=titlefam(v['family'])+'：按拼法选择计量窗口'
        heads[book]=title;guides[book]=TOPIC_READING.get(v['family'],'')+'先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。'
        name=v['original_mnemonic'];rs=hist[a];own=[r for r,x in rs if x['view'] in ('variant','projection')];projs=[x for r,x in rs if x['view']=='projection']
        measurements=[];refs=[]
        for x in projs:
            tag,m=x['metric'].strip('/').split('/',1);where=x['role'].split(' | ')[-1];where=where if where not in ('未明示',tag,'measured','verdict') else ''
            val=fieldval(x['value'],x['unit']);measurements.append(('实测 ' if tag=='measured' else '判词 ')+m+' '+val+('（'+where+'）' if where else ''))
        if not measurements:measurements=[pretty(v['fields'])]
        independent=[]
        for r,x in rs:
            if x['view']!='historical_csv':continue
            witnesses=[z for z in projs if x['physical_source'] in fieldproof(z) and z['metric'].rsplit('/',1)[-1]==x['metric'] and (z['unit']==x['unit'] or x['unit']=='verdict')]
            for q in witnesses:
                norm=q['value'].removesuffix(' '+q['unit'])
                if eqnum(norm,x['value']) or q['value'].strip()==x['value'].strip():break
            else:q=None
            if q is None:independent.append((r,x));continue
            refs.append(x['physical_source'].split('/')[-1]);own.append(r)
            evidence.append((r['row_id'],q['id'],x['physical_source'],x['metric'],x['value'],x['unit'],x['clock_window'],'同物理行、原字段、值和量纲'))
        note=clean(v['window_and_independent_context']).replace('源行未单列测法。详见所引族 finding 或本行条件','原变体未单列测法').replace('各独立旁证的测法和结果','独立试验').replace(' | ',' · ')
        cols=('助记符与作者报告的 SASS','字段、单位与窗口','方法与独立对照','出处')
        adr=add(a,book,title,'这条变体测到了什么',cols,(code(name)+((' · '+code(v['author_sass'])) if v['author_sass'] else ''),md('；'.join(measurements)),md(note),code('get '+k)+(' · '+md('、'.join(uniq(refs))) if refs else '')),own,identity=k,specific=v['fields'])
        for r,x in independent:
            # Different underlying evidence or an unmatched unit keeps its own condition and original precision.
            add(a,book,title,'另一个原行给出的窗口与结果',('变体','具名字段和原值','实际窗及限制','对应原记录'),(code(name),md(x['metric']+' '+fieldval(x['value'],x['unit'])),md(pretty(x['clock_window']) or x['role']),code(x['physical_source'])+' · '+code('get '+k)),[r],identity=r['row_id'])
        if v['independent_operands']:
            tests=[t for t in BUILDS.get(name,[]) if t['subject_ptx']==v['independent_operands']]
            assert len(tests)==3
            # Each column still identifies its target, evidence object and PC/diagnostic.
            outs=[]
            for t in sorted(tests,key=lambda z:('sm_103','sm_103f','sm_103a').index(z['target'])):
                diag=static_reading(t)
                outs.append(md('rc='+t['ptxas_rc']+' · '+diag)+' · '+code((t['cubin_sha256'] or t['ptx_sha256'])[:16]))
            add(a,book,title,'这组操作数在哪些目标上可汇编',('PTX 9.1 输入（ptxas 13.1.115）','sm_103','sm_103f','sm_103a'),(code(v['independent_operands'])+'<br>'+md(tests[0]['condition'])+' · '+ext('https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#'+tests[0]['manual_anchor'],'ISA'),*outs),identity=k+'build')
    out('r15_a_instruction_equivalence.tsv','original_row projection source field value unit method criterion',evidence)

def historic_group(cases):
    for (a,where,board),rr in cases.items():
        # A fixed printed row can compare different boards. The original subject in the grouping key
        # prevents coalescing those cards' results; different metric columns remain named.
        items=[];notes=[];names=[];basis=[]
        for r,x in rr:
            field=x['field'];lab,col=(field.split(' / ',1)+[''])[:2];names.append(lab)
            v=x['source_value'];u=x['original_unit']
            if x['id'].startswith('NOTE-'):
                if v:notes.append(v)
                continue
            if v in ('—','N/A','n/a','null',''):v='原列 '+(v or '空')
            if u.startswith(('原','无','∅')) or v.startswith('原列 '):u=''
            if 'HISTORY-RIDGE' in r['r12_decisions']:u='FLOP/byte'
            if u and (u.lower() in v.lower() or ('/' in u and '/' in v)):u=''
            items.append((col or lab)+' = '+fieldval(v,u))
            basis.append(x['conditions'].split('；')[0])
            if r['r12_decisions'] and x['id'].startswith('OLD-b300'):notes.append(clean(x['reader_use']))
        title=label_for(a);ref=cite(where)
        add(a,'',title,'原卡历史资料怎样区分指令、峰值和用途',('板型或原架构','参数','原列名、数值及口径','适用范围与固定来源'),(md(board),md(join(names,'、')),md('；'.join(uniq(items))) if items else md(' · '.join(uniq(notes))),md(join(basis+notes,'；'))+' · '+ref),[r for r,x in rr],identity=where+board,specific='固定表同行；按原卡、列名与单位选值')
def label_for(a):
    from r15_a_cards import label
    return label(a.split('#')[1])
def identity_group(cases):
    for (a,blob),rr in cases.items():
        vals={x['field']:x['source_value'] for _,x in rr};n=Path(blob).stem;empty={k for k,v in vals.items() if v in ('','null','{}','[]')};strong={k:v for k,v in vals.items() if k not in empty}
        keys=uniq([strong.get(k,'') for k in ('vendor','arch','product','sm_arch','compute_capability')])
        applies=join([k+'='+pretty(v) for k,v in strong.items() if k not in ('vendor','arch','product','sm_arch','compute_capability')],'；')
        src=cite(rr[0][1]['source_coordinate']);add(a,'',label_for(a),'历史记录的架构与指令适用范围',('具名对象','原声明的供应商、架构或产品','适用键与约束','来源'),(code(n),md(' / '.join(keys)),md(join([applies,'原记录未给 '+', '.join(sorted(empty)) if empty else ''])),src),[r for r,x in rr],identity=blob,specific='同一对象 identity 块，保留原适用键及空项')
def moral_tables():
    ms=tab('r14_a_moral_measures.tsv');ss=tab('r14_a_moral_samples.tsv.gz');g=groupby(tab('r12_a_moral_groups.tsv'),lambda r:r['source'])
    matching=defaultdict(list);other=defaultdict(list);madr={};ledger=[]
    for r,x in rawrows('r10_b_h3_observations.tsv.gz'):
        if x['view']!='moral_group':continue
        cfg=g[x['key']][0];mid=cfg['method'].replace('_','-')+'-'+cfg['stages_or_N']+'-'+cfg['in_flight_KiB_or_depth'];op=cfg['method']
        if x['metric'] in ('arithmetic_mean','campaign1_median','campaign2_median','campaign3_median'):
            prop='effective_gbps' if op in ('ldgsts','tma') else 'flops_per_cycle/per-active-sm'
            matching[mid+'/'+prop].append((r,x))
        elif x['metric']=='mean_of_campaign_median_cycles_per_UMMA':
            matching[mid+'/cycles_per_umma'].append((r,x))
        else:other[mid].append((r,x))
    descriptions={'elapsed_cycles':'计时窗长度（发起 SM 的 clock64）','loop_elapsed_ns':'同窗墙钟跨度（globaltimer）','cycles_per_umma':'整组每发一条 UMMA 的均摊周期','effective_sm_clock_mhz':'发起 SM 频率','flops_per_cycle':'组内每周期浮点操作','loop_tflops':'组内热循环算力','useful_bytes':'整核逻辑载荷','kernel_time_ms':'整核 CUDA event 时间','effective_gbps':'整核逻辑带宽'}
    for m in ms:
        a=m['sample_anchor'];pg,frag=a.split('#');copy=pg==BM;book='copy-campaigns' if copy else 'umma-campaigns';title=('拷贝 · 按在途数据量与 stage 数查三轮结果' if copy else 'UMMA · 按组内 SM 数、N 与发射深度查三轮结果')
        heads[book]=title
        guides[book]=('GPU 为 NVIDIA B300 SXM6 AC。按相同方法、stage 与在途 KiB/SM 比较。useful_bytes 按逻辑 payload 计，kernel_time_ms 是包住整个 kernel 的 CUDA event，二者在单样本内相除得到 GB/s。' if copy else 'GPU 为 NVIDIA B300 SXM6 AC，BF16 输入。按 1 或 2 个活跃 SM、N 和深度选同一行。C 是 clock64 周期，T 为同窗 globaltimer 的 ns，发起时钟为 1000×C/T MHz。组吞吐除以活跃 SM 数 G 后才可同另一组作每 SM 比较。')+' 每轮有 30 个样本。各量先分别取当轮中位，再平均三轮；同一次计算在作者显示列和重算列的舍入差异保留。'+ext(MO,'Moral 固定数据包')
        key=m['primary'];per=key.endswith('/per-active-sm');metric=m['raw_input']
        label=descriptions[metric]+(' ÷ 活跃 SM 数' if per else '');geom=(m['method']+' · '+m['N_or_stages']+' stages，'+m['depth_or_in_flight_KiB']+' KiB/SM' if copy else m['active_SMs_in_UMMA_work_unit']+' SM，N='+m['N_or_stages']+'，depth='+m['depth_or_in_flight_KiB'])
        rawvals=[m['median'+str(j)+'_normalized'] for j in (1,2,3)];mean=m['mean_of_three'];audit=[];members=[]
        for rr,x in matching.pop(key,[]):
            v=x['metric'];j=int(v[8])-1 if v.startswith('campaign') else None;target=rawvals[j] if j is not None else mean
            # Compare complete original and normalized representations. Retain extra displayed digits that cannot round-trip.
            assert abs(Decimal(x['value'])-Decimal(target))<=Decimal('0.0000011'),(key,x['value'],target)
            if not eqnum(x['value'],target):audit.append((('第'+str(j+1)+'轮') if j is not None else '原汇总')+' '+x['value'])
            members.append(rr);ledger.append((rr['row_id'],x['physical_source'],v,x['value'],x['unit'],key,target,'同配置、计量与统计窗；各自显示精度保留'))
        author=join([m['published_column']+' = '+m['published_value'] if m['published_column'] else '',*audit],'；')
        group='各方法的载荷、时长和逻辑带宽' if copy else ('工作量、同窗时长与时钟' if metric in ('elapsed_cycles','loop_elapsed_ns','cycles_per_umma','effective_sm_clock_mhz') else '每组与每活跃 SM 的浮点运算率')
        vv=(md(geom),md(label+' · '+m['raw_input']),md(mean+' '+m['primary_unit']),md(' / '.join(rawvals)),md(author or '按发布原样本重算')+((' · '+code(m['published_analysis_row'])) if m['published_analysis_row'] else ''))
        akey=add(pg+('#ldgsts-tma' if copy else '#mma-issue'),book,title,group,('实验配置','物理量','三轮中位的平均','第 1 / 2 / 3 轮中位（同单位）','原作者列或复算'),vv,members,identity=key,fixed=slug(key))
        madr[key]=akey
    assert not matching,matching
    for mid,rx in other.items():
        r,x=rx[0];a=r['formal_anchor'];copy=a.startswith(BM);book='copy-campaigns' if copy else 'umma-campaigns'
        vals={y['metric']:y for rr,y in rx};cfg=g[x['key']][0]
        sd=vals['sample_sd'];q=next((y for n,y in vals.items() if n!='sample_sd'),None)
        adr=add(a,book,'与主测量相关的离散度和对照','三轮的离散度和独立比值',('配置','三个 campaign 中位的样本标准差','独立的计数或组间比值','分析表原行'),(md(mid),md(fieldval(sd['value'],sd['unit'])),(md(('另一 counter campaign 的 DRAM/有用字节' if copy else '2-SM/1-SM 整组工作速率')+' = '+q['value']) if q else '此配置未列'),code(x['key'])),[rr for rr,y in rx],identity=mid)
        for rr,y in rx:ledger.append((rr['row_id'],y['physical_source'],y['metric'],y['value'],y['unit'],adr,y['value'],'独立统计量；同配置的各原列分开'))
    extra=[]
    for z in ss:
        adr=madr[z['same_unit_group_primary']]
        extra.append((z['fixed_original_row'],z['sample_index'],z['campaign'],z['raw_field'],z['raw_value'],z['raw_unit'],adr,z['r10_id']))
        if z['r10_id']:track(BY[z['r10_id']],adr,z['raw_field']+'，sample '+z['sample_index']+'，campaign '+z['campaign'],'同配置同字段；campaign 内取中位')
    out('r15_a_moral_fields.tsv.gz','original_row sample_index campaign raw_field raw_value raw_unit primary R10',extra)
    out('r15_a_moral_stat_identity.tsv','original_id source original_metric value unit condition_metric_or_primary primary_display identity',ledger)

def model_sources(index):
    refs=defaultdict(list)
    for r,x in rawrows('r10_b_model.tsv.gz'):
        for k in index[x['key']]['source_ids'].split('|'):
            refs[k].append((x['family'],x['metric'],x['operation'],x['physical_source']))
    grouped=defaultdict(list);evidence=[]
    grades={'measured':'登记为实测依据','experimental':'作者列为实验性','structural':'模型结构约定','placeholder':'占位值','unregistered':'模型引用了未登记的来源'}
    for r,x in rawrows('r10_b_model_registry.tsv.gz'):
        name=x['key'];rr=refs[name];attrs=sorted({(Path(f).stem,m) for f,m,op,p in rr});note=x['conditions']
        # Distinct protocol clauses (timing window, threshold, failure, SASS gate, repeats) remain distinct.
        qualifier='；'.join(v.strip() for v in re.findall(r'\(([^()]*?)\)',note) if re.search(r'pass|gate|fit|tim|check|repeat|\d|measur|proto|correct|stall',v,re.I))
        qualifier=re.sub(r'\$(?:A|CYCLESCOPE_ARTIFACT_ROOT)/[^ ;,()]+','作者的运行产物',qualifier)
        qualifier=re.sub(r'(?:tools|artifacts)/[A-Za-z0-9_./*-]+',lambda m:'配套 '+m[0].rsplit('/',1)[-1],qualifier)
        parts=tuple(attrs);grouped[(r['formal_anchor'],x['value'],parts,qualifier)].append((r,x))
        for f,m,op,source in sorted(set(rr)):
            evidence.append((name,x['value'],f,m,op,source,x['physical_source'],note))
    for (a,grade,attrs,qual),rx in grouped.items():
        fams={f for f,m in attrs};book=('model-sources-umma' if any('tensor.' in f for f in fams) else ('model-sources-storage' if any(re.search('storage|memory|tmem',f) for f in fams) else 'model-sources-execution'))
        guides[book]='先找要核的模型字段，再看作者如何为它取证。同一来源可以支撑多个模型字段，多个登记也可以共同支撑一条曲线。这里只记录字段级联系；原样本仅有私有位置时，本版模型的具体坐标仍属于发布配置。'
        source=ext(CY+'configs/mechanism_tree/blackwell/sources.json','固定版来源登记')
        role=grades.get(grade,grade);attrs_by=defaultdict(list)
        for f,m in attrs:attrs_by[f].append(m)
        fielddesc='；'.join(f+'：'+', '.join(ms) for f,ms in attrs_by.items())
        meaning={'measured':'作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。','experimental':'作者保留实验性等级；度量或拟合尚受原协议门槛限制。','structural':'这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。','placeholder':'当前字段只填占位，使用模拟输出时须把这一分支单独标示。','unregistered':'固定 sources.json 未找到这个 ID；模型点可回文件核数，来源身份仍缺。'}[grade]
        names=join([x['key'] for r,x in rx],'，')
        add(a,book,'CycleScope 的模型字段如何追到作者依据',role,('实际使用这些来源的机制与量','证据能支持的判断','实见来源 ID','出处'),(md(fielddesc),md(meaning+(' 原登记限定：'+qual if qual else '')),md(names),source),[r for r,x in rx],identity=str((grade,attrs,qual)),specific='具名 source ID 与其所支撑的字段集合')
    out('r15_a_model_source_edges.tsv.gz','source_id grade file metric operation selected_coordinate registry_position published_locator',evidence)
def friendly_branch(op):
    s=op.partition('.root')[2].lstrip('/') or op
    return s.replace('predicated_on=0','谓词关').replace('predicated_on=1','谓词开').replace('/operation_class=',' / ').replace('operation_class=','').replace('/match_distinct_values=','，不同值数=')
def model_services(facts,index):
    # Pivot on a real instruction branch. Coalesce operation names only when the full set of
    # model outputs, units and per-output provenance agree. Match ranges remain explicit.
    branch=defaultdict(list);journ=[]
    for r,x in facts:
        model=index[x['key']]
        sig=(x['metric'],x['value'],x['unit'],model['published_evidence'],model['source_ids'])
        key=(r['formal_anchor'],x['operation'],x['conditions'],x['geometry'])
        branch[key].append((sig,r,x))
    groups0=defaultdict(list)
    for (a,op,cond,geo),rs in branch.items():
        profile=tuple(sorted({s for s,r,x in rs}));groups0[(a,cond,geo,profile)].append((op,rs))
    for (a,c,g,profile),bb in groups0.items():
        name=join([friendly_branch(o) for o,rs in bb],'；');members=[r for op,rs in bb for s,r,x in rs]
        timing=[];other=[];by_source=defaultdict(list)
        for metric,val,u,ev,ids in profile:
            show=metric+'='+fieldval(val,u)
            (timing if metric in ('completion_latency_cycles','result_latency_cycles','issue_interval_cycles','stage_residence_cycles','occupancy_cycles') else other).append(show)
            by_source[ev,ids].append(metric)
        evidence='；'.join(', '.join(metrics)+' ← '+(ids or ev)+(('（'+ev+'）') if ids else '') for (ev,ids),metrics in by_source.items())
        cond=join([pretty(c),pretty(g)],'；').strip()
        book='model-instruction-service';title='CycleScope · 指令何时可再次发射，结果何时可用？';heads[book]=title
        guides[book]='先在谓词状态与 SASS 操作相同的分支上读 issue_interval_cycles，再用 result_latency_cycles 判断有依赖的后继何时可读，用 completion_latency_cycles 核完成窗。模型所需的端口、排队及微操作另列。结构约定和占位零不能作为设备时延。'+ext(CY+'configs/mechanism_tree/blackwell/leaves/instruction.service.json','固定版 instruction.service.json')
        cat='发射、结果与完成的周期' if timing else '结构路由与微操作'
        add(a,book,title,cat,('谓词、操作和守卫','周期字段','其他模型参数','各字段的来源登记'),(md(name+(('；'+cond) if cond else '')),md('；'.join(timing)),md('；'.join(other)),md(evidence)),members,identity=str((c,g,profile)),specific='同一指令服务分支的命名字段；仅完全相同模型剖面合列操作')
def collapse_tensor(packed):
    res={};tmp=defaultdict(list)
    for key,seq in packed.items():
        if len(key)!=15:res[key]=seq;continue
        # The parent's source set and guard stay in the key. An entire N→value vector must
        # agree before major/shift choices can share a row.
        pairs=tuple((n,val) for n,val,r in sorted(seq,key=lambda v:v[0]))
        root=key[:7]+key[9:]
        tmp[root,pairs].append((key[7],key[8],seq))
    for (root,pairs),blocks in tmp.items():
        combos=', '.join('('+str(ma)+','+str(sh)+')' for ma,sh,seq in sorted(blocks,key=lambda z:(z[0],z[1])))
        key=root[:7]+(combos,'',)+root[7:]
        seq=[(n,val,r) for ma,sh,l in blocks for n,val,r in l];res[key]=seq
    return res
def dev_aliases():
    out0=defaultdict(list)
    for r,x in rawrows('r10_b_h1.tsv.gz'):
        if x['view'] in ('h1_device','h1_method','h1_paragraph_readout') and r['row_id'] in routes:
            out0[x['input_record']].append((r,x))
    return out0
def axes_dict(x):
    # Preserve the original dimensions when two source domains use the same name.
    out0={}
    def put(k,v,namespace):
        name=field(k);key=(namespace+'.'+name if name in out0 and out0[name]!=compact(v) else name)
        out0[key]=compact(v)
    for namespace in ('geometry','working_set','conditions'):
        for text in x[namespace].split(' | '):
            v=obj(text)
            if not isinstance(v,dict):
                if text:put(namespace,text,namespace)
                continue
            for k,u in v.items():
                if k in ('U5_conc','D9_conc','A4_scale') and isinstance(u,dict):
                    for sub,y in u.items():
                        if sub in ('warps_per_scheduler','warps_total') and 'warps' in u and 'schedulers' in u:continue
                        put(sub,y,namespace)
                elif u not in (None,[],{}):put(k,u,namespace)
    return out0
AX={'nthreads':'线程','grid':'grid','block':'block','warps':'活动 warp','mask':'掩码','schedulers':'调度器','ilp_accumulators':'独立累加器','dep_shape':'依赖','coexist':'共跑','predication':'谓词','work_iters_ffma':'FFMA 工作迭代','occ_cta_per_sm':'CTA/SM','G2_ncta':'CTA 数','ncta':'CTA 数','working_set_bytes':'工作集 B','steps':'依赖步数','fmt':'格式','align':'对齐','pattern':'访问模式','sparse':'稀疏性','phase':'阶段','gpu':'GPU','script':'探针','run':'测量方法','residency':'驻留','unit':'执行单元','instr':'被测指令','prober':'对照操作','resource_held':'占用对象','resource_probed':'所探资源','tested_instr':'被测操作','grid_ctas':'网格 CTA','driver':'驱动脚本','threads':'线程','resident_slots':'常驻槽','source_family':'探针族','burst_n':'每次连发数','tma_tile_bytes':'TMA tile 字节'}
def axis_text(m):
    return '；'.join(AX.get(k,k)+'='+v for k,v in m.items())
def prepare_probes(cases):
    page_groups=defaultdict(list)
    for r,x in cases:
        key=(r['formal_anchor'].split('#')[0],x['family'],x['operation'] if x['family']=='compute_units_ext' else '')
        page_groups[key].append((r,x))
    cache={};common={}
    for key,rs in page_groups.items():
        for r,x in rs:cache[x['key']]=axes_dict(x)
        first=cache[rs[0][1]['key']]
        same={k:v for k,v in first.items() if len(rs)>1 and all(cache[x['key']].get(k)==v for r,x in rs)}
        common[key]=same
    return cache,common
def quantity_series(rows0):
    taken=set();series=defaultdict(list);aggreg=defaultdict(list)
    for r,x in rows0:
        k=x['key'];a=r['formal_anchor'];v=x['view']
        if v=='family_aggregate':
            m=re.fullmatch(r'cells (c:[^ ]+/) --metric ([^ ]+) --agg (\w+)',k)
            if m:
                aggreg[a,m[1],m[3]].append((r,x));taken.add(r['row_id'])
        elif v=='quantity' and x['metric']=='/value':
            m=re.fullmatch(r'(.+)\[(\d+)\]',k)
            if not m:continue
            coord=x['physical_source'].partition('@')[2]
            # Same source family and exact named field plus window. The registered ID of
            # each member is retained; no undisclosed array axes are reconstructed.
            scope=(x['unit'],x['evidence'],x['conditions'],x['clock_window'],x['original_device'],x['role'])
            sourcefile=coord.rsplit(':',1)[0]
            series[a,m[1],sourcefile,scope].append((int(m[2]),r,x))
    for (a,prefix,sf,(u,grade,cond,win,device,role)),seq in series.items():
        if len(seq)<2:continue
        ordered=sorted(seq,key=lambda z:z[0]);assert len({n for n,r,x in ordered})==len(ordered)
        op=ordered[0][2]['operation'].split('.')[0];book='parameters-'+slug(op);title=op+'：已返回的原曲线能回答什么？'
        extra=join([pretty(win) if win not in ('[]','{}') else '',pretty(cond) if not cond.startswith('b300kb://') else ''])
        vals='，'.join(str(n)+'→'+x['value'] for n,r,x in ordered)
        level='原 unit 未列；采用返回下标，物理轴需回原测具名工况' if not u else '原单位 '+u
        proof=code('get '+ordered[0][2]['key']);hint=code(prefix)+' + 表内方括号下标'
        ar=add(a,book,title,'固定测量或模型曲线的逐点值',('确切原字段','返回下标 → 原值','单位、证据与独立的测量轴','回查一个实见点'),(code(prefix.split('/',1)[-1]),md(vals),md(join([level,clean(grade),extra])),proof+' · '+hint),[r for n,r,x in ordered],identity=str((prefix,sf,grade,cond,win)),specific='同曲线同源同单位，按实际返回的原下标选值')
        taken.update(r['row_id'] for n,r,x in ordered)
    for (a,fam,agg),rx in aggreg.items():
        numeric=[];empty=[]
        for r,x in rx:
            c=dict(y.split('=',1) for y in x['conditions'].split(' | ') if '=' in y)
            count=c.get('numeric_count','');total=c.get('total_matches','')
            entry=x['metric']+'='+x['value']+'（'+count+'/'+total+' 个格有数）'
            if x['value'] in ('','null','{}','[]','None'):entry=x['metric']+'（'+(count if count else '原返回未报数字数')+'/'+total+'）';empty.append(entry)
            else:numeric.append(entry)
        book='probe-aggregate-metrics';title='怎样查询一族探针的极值，并找到可解释的工况？';heads[book]=title
        guides[book]='对原 family 分字段做 max 汇总。每一列有自己的有效格数，最大值可以出自不同配置。要解释延迟、带宽或事务字节，再到同族具名工况核原单位、工作集和计时窗。'
        add(a,book,title,'按原 family 比较哪些量有有效返回',('探针族','各字段的 '+agg+' 及有效格数 / 命中格数','原聚合未给目标数','可复验的正式查询'),(code(fam),md('；'.join(numeric) or '此组未返回数字极值'),md('，'.join(empty) or '本行各列有数字'),code(rx[0][1]['key'])),[r for r,x in rx],identity=fam+agg,specific='同一次聚合的 family/agg，按具名 metric 区分各自有效格集合')
    return taken

def flash_tables(a,root,zs):
    entries={k:(r,x) for r,x,k in zs};d={k:x['value'] for k,(r,x) in entries.items()};p=a.split('#')[0];book='flashkda-phase-budget';url=ext(FL,'作者决策记录')+' '+code(root)
    if root.startswith('/phase_profile/cells/'):
        dims=f"{d['device']}，{d['group']}，N={d['n']}，{d['rows']} 行"
        phases=[k.split('/')[1] for k in d if k.startswith('phase_cycles/')]
        guides[book]='作者使用程序内 phase 仪表划分开销。先匹配 B300 的输入 N 与 row group，比较同一行各阶段的 cycles 和份额，再用全核时窗核 prologue/epilogue。六份 NCU 输入未随固定树发布，phase 数值只按作者的仪表解释。'+ext(FL,'固定发布版本')
        taken=set();basegroup=next((v for v in d if v=='kernel_cycles'),None)
        for ph in phases:
            keys=['phase_cycles/'+ph,'share_percent/'+ph,'share_min_percent/'+ph,'share_max_percent/'+ph];assert all(k in entries for k in keys)
            addr=add(a,book,'FlashKDA：哪一段占用了行处理时间？','阶段周期及占行窗的份额',('实际输入','阶段','cycles','平均份额（%）','份额最小 / 最大（%）'),(md(dims),code(ph),md(d[keys[0]]),md(d[keys[1]]),md(d[keys[2]]+' / '+d[keys[3]])),[entries[k][0] for k in keys],identity=root+ph,specific='同一输入与 phase 下的 cycles 和三类占比')
            taken.update(keys)
        leftovers=[(r,x,k) for r,x,k in zs if k not in taken]
        result='；'.join(k+'='+x['value']+((' '+x['unit']) if x['unit'] else '') for r,x,k in leftovers if k not in ('device','n','rows','group'))
        add(a,book,'FlashKDA：哪一段占用了行处理时间？','整核时间与行间差异',('输入与行数','kernel/row 的窗口与前后处理','固定原件'),(md(dims),md(result),url),[r for r,x,k in leftovers],identity=root,specific='同一个 phase cell 的整核时间及行窗')
        return
    if root.startswith('/budget_table/compiled/') and 'instantiation' in d:
        title='FlashKDA · 编译配置如何消耗寄存器与共享内存';named=d.get('id','')+' / '+d['instantiation']
        known={'id','instantiation','registers','static_smem','spill_loads','spill_stores','stack','description','label','commit'}
        extra=join([k+'='+d[k] for k in d if k not in known and d[k] not in ('','[]','null')],'；')
        vals=(md(named),md(d.get('registers','—')+' regs/thread；static '+d.get('static_smem','—')+' B'),md(' / '.join(d.get(k,'—') for k in ('spill_loads','spill_stores','stack'))),md(join([d.get('description',''),d.get('label',''),extra]))+' · '+code(d.get('commit',''))+' · '+url)
        add(a,book,title,'独立编译实例',('配置 / 入口','寄存器与静态 SMEM','spill loads / stores / stack（原字段）','适用条件和来源'),vals,[r for r,x,k in zs],identity=root)
        return
    cat=('API 实例的启动资源' if 'api_instances' in root else '工作负载、架构或预算条件')
    who=join([d.get('name',''),d.get('id',''),d.get('device',''),d.get('description','')]) or root.partition('/budget_table/')[2] or root
    val='；'.join(k+'='+x['value']+(' '+x['unit'] if x['unit'] else '') for r,x,k in zs if k not in ('id','name','device','description') and x['value'] not in ('','[]','null'))
    if not val:val=join([x['value'] for r,x,k in zs]) or '该配置下未提供具体目标值。'
    add(a,book,'FlashKDA · 预算与实际入口',cat,('配置或入口','实际字段、单位与限制','原件'),(md(who),md(val),url),[r for r,x,k in zs],identity=root)
def topology_graph(rows1):
    grouped=defaultdict(list);nodes={};edges=[]
    relations={'contains':'包含','contains_as_param':'将对方作为组件参数','bidi':'与对方双向连接','flows_to':'数据流向','controls':'控制','reads_descriptor_for':'读取其描述符','synchronizes_with':'与对方同步','cooperates_with':'与对方协作','shares_address_space_with':'共享地址空间'}
    for r,x in rows1:
        src=x['source_coordinate'];key=src[9:].partition('@')[0];assert key.startswith('n:')
        owner=x['field'];target=x['source_value'];rel=x['conditions'];a=r['formal_anchor']
        if rel=='node':nodes[owner]=(r,x,key)
        else:grouped[(a,owner,rel,x['original_subject'],x['evidence'])].append((r,x,key))
    for owner,(r,x,k) in nodes.items():
        a=r['formal_anchor'];facts=clean(x['reader_use'])
        add(a,'',label_for(a),'这台设备模型中的组件负责什么',('模型内标识','组件的技术作用与取证边界','正式原键'),(code(owner),md(facts),code('get '+k)),[r],identity=k)
    for (a,owner,rel,board,grade),rx in grouped.items():
        # The same named target can have two distinct graph records (#1). Keep every source key.
        dest=uniq([x['source_value'] for r,x,k in rx]);tails=join(dest,'、');refs=' · '.join(code('get '+k) for r,x,k in rx)
        meaning=relations[rel]+' '+tails+'。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。'
        add(a,'',label_for(a),'组件之间传递什么或同步什么',('起点','关系和全部具名端点','正式原键'),(code(owner),md(meaning),refs),[r for r,x,k in rx],identity=owner+rel+board+grade)
def component_pages(rows1):
    bins=defaultdict(list)
    for r,x in rows1:
        cite0=x['source_coordinate'].split('@')[0].removeprefix('b300kb://');group=cite0.rsplit('/',1)[0]
        meaning=clean(x['reader_use'])
        bins[r['formal_anchor'],group,meaning,x['evidence']].append((r,x,cite0))
    for (a,parent,meaning,grade),rows0 in bins.items():
        kinds=join([x['field'] for r,x,k in rows0],'、');refs=' · '.join(code('get '+k) for r,x,k in rows0)
        add(a,'',label_for(a),'元件说明中已经有原证的结论',('具名元件','原说明的技术结论与限制','对应的公开查询入口'),(code(parent.removeprefix('p:data/arch/layer2_components/'))+' · '+md(kinds),md(meaning),refs),[r for r,x,k in rows0],identity=parent+meaning+grade)
def common_table(cols,rr):
    rr=list(rr);cols=list(cols);vals=[list(v) for rid,v in rr];intro=[];remove=set()
    if len(rr)>=3:
        for j,col in enumerate(cols):
            cv=[v[j] for v in vals]
            if len(set(cv))==1 and col in ('原件','来源','证据','固定来源','适用范围','原条件与窗口','原件定位','固定修订') and len(cols)-len(remove)>2:
                if cv[0] not in ('','—','[]','{}'):intro.append(col+'：'+cv[0])
                remove.add(j);continue
            if not any(ch in col for ch in ['源','据','原件','出处','原列','版本']):continue
            # Only factor references genuinely present in every row of this particular table.
            token=re.compile(r'\[[^\]\n]+\]\(https?://[^)\s]+\)')
            refs=set(token.findall(cv[0]))
            for v in cv[1:]:refs.intersection_update(token.findall(v))
            for ref in sorted(refs):
                for v in vals:v[j]=v[j].replace(ref,'').strip(' ·；')
                intro.append(ref)
            if refs and all(not v[j] for v in vals) and len(cols)-len(remove)>2:remove.add(j)
    show=[j for j in range(len(cols)) if j not in remove]
    headers='| '+' | '.join(cols[j] for j in show)+' |\n| '+' | '.join('---' for j in show)+' |'
    table='\n'.join('| <a id="'+rid+'"></a>'+' | '.join((v[j] or '—') for j in show)+' |' for (rid,_),v in zip(rr,vals))
    return ('\n'+' · '.join(uniq(intro))+'\n' if intro else '')+'\n'+headers+'\n'+table+'\n'
TOPIC_READING={
'activation_math':'把近似指数、倒数或 tanh 放入依赖链时，先核具体 MUFU 编码；估算多个独立元素的速率要另选有并发的试验。','atomics':'按是否消费返回值选择 atom 或 red。再对齐地址争用、数据类型和内存序；同地址的 warp 汇聚收益不能搬到独立地址。','cache_control':'驱逐策略、cache operator 与工作集决定实际驻留。可汇编的 cache hint 仍需用命中率、流量或延迟检验。','cluster_dsmem':'先确认发起 CTA 与目标 CTA 是否在同一 cluster、对端是否仍驻留；发起、传输和参与者等待是三个不同的窗。','cp_async_bulk_tensor':'TMA 读写前确定 tensor map、方向、tile 与完成 barrier。单次等待和多发后收尾测出的是不同的量。','cp_async_legacy':'比较 cp.async.ca 和 .cg 前要核 L1 路径、向量宽度、stage 深度和等待点；这些条件会同时改变有效延迟与带宽。','cvt_quant':'按源类型、舍入模式和输出编码选变体；打包两个元素时同时查看每指令与每元素分母。','dequant_bitops':'把解包、位操作、类型转换和后续乘加分别定位到实际 SASS，再比较依赖链。','elect_sync':'检查参与 mask、选举者和使用选举结果的后继。只有按相同 warp 布局计时的结果可作为延迟依据。','fence':'先选作用域与内存序，再核被等待的前序工作。背靠背 fence 和含写入的完成窗回答不同问题。','mbarrier':'同步代价依参与者、phase、arrival 和预期传输字节。先核进展条件，再用所需的到达或等待窗口。','mma_sync_ldmatrix':'按 M/N/K、输入 dtype、布局、累加器和加载形态选行；有依赖的 MMA 与多个独立累加器的发射节奏分别计。','named_barrier':'CTA 屏障要核 barrier 编号、到达线程数和实际等待者；减少参与者会改变同步范围。','packed_half_math':'半精度打包操作需区分每条指令和每个元素。看完整 SASS 和打包的 lane，再决定哪些独立链能填满管线。','persistent_sched':'从可常驻 CTA 数、取消或取新任务的操作和退出分支判断调度开销；同样的 grid 尺寸可以有不同尾部。','setmaxnreg':'寄存器在 warpgroup 间的增减涉及同步与可用预算；先确认具体目标接受所选操作，再读原机观察。','special_registers':'读取 special register 时应核身份域、计时器频率和是否为全 GPU 公共时基。','tcgen05_alloc':'先核 CTA group、两侧参与、TMEM 列数及后续 release。一次成功申请和整个生命周期可重复完成是不同证据。','tcgen05_commit':'确认 commit 通知哪个 barrier、覆盖多少先前操作。循环中每次等待与末尾只等待一次的发射代价不同。','tcgen05_cp':'按源 SMEM descriptor、TMEM 列布局、指令形态和在途数选行。用 TS 供给 MMA 时应把这条拷贝的节奏计入。','tcgen05_dealloc':'按实际 allocation 的 group 和所有者配对释放，再验证后继申请；独立的 relinquish 有自己的作用。','tcgen05_fence':'先确定 fence 位于线程同步之前或之后，并从实际 SASS 确认后端是否保留了它。','tcgen05_ld':'区分发起一个 TMEM load、等待 load、以及将结果用于后续运算。shape、.xN、寄存器足迹都可能改变窗口。','tcgen05_mma':'先选 kind、group、A 的 SS/TS 来源、累加器及稀疏形态。单发等待测完成，多发只在最后等待可估发射节奏。','tcgen05_relinquish':'核 release permit 的参与要求及后继申请；回收 TMEM allocation 需检查单独的释放步骤。','tcgen05_shift':'查看 shift 是独立指令还是融合进 MMA 修饰符，再检查 A 来源和相对 PC。','tcgen05_st':'先看 TMEM 的写入形态及何处 wait::st；单次提交、背靠背发射和可见完成分别选窗。','tcgen05_wait':'等待哪一类 TMEM 操作由 wait 的变体决定；应把前序工作和观测者一起列入时延条件。','tma_gather_scatter':'先核 tensor rank、索引集合、元素宽度和目标，按实际搬运的元素及调度方式读吞吐。','vectorized_ldst':'以实际地址对齐、访问宽度和生成的 load/store 条数选择数据；PTX 向量写法可能被后端拆分。','warp_reduction':'按 op、dtype 和目标选择 REDUX 或 CREDUX。独立归约吞吐、每条等价输入字节及链上等待不能互换。'}
PROBE_READING={'compute_matrix':'比较计算单元时检查是否同一输入类型、相同算术计数和 SM 分母。独发吞吐与混发窗口分列。','async_occupancy_gpu_log':'这里记录各次探针的 GPU 与 clean 门禁。采集受到占用或没有清洁性标记时，应保留原状态，再决定能否用该时段的占用读数。','steady_thermal_gpu_log':'按每次记录的 GPU、环境和日志状态判断采集能否作热稳态对照。','sched5_gpu_log':'调度日志的状态转换和 BUSY 判词限定采样环境；检查实际 GPU 与对应实验阶段。','steady_thermal':'按负载占空比、持续时间和采样窗区分有效时钟、温度和板功率。不同阶段的峰值不能组成同一时刻的工作点。','global_ld':'先配对标量/向量宽度、地址对齐、工作集和 cache operator。misaligned 失败格保留实际 SASS 和失败条件。','copy_engine':'区分 CE 与 SM 发起拷贝、host 与 device 端点、pinned 与 pageable、单向与双向载荷。','format_xbytes':'比较逻辑输入、实际事务字节和指令操作数宽度，打包元素与 block scale 分开计算。','grid_sched_raw':'比较有屏障和无屏障的同一程序窗，保留常驻配置与等待次数。单 barrier 成本从总窗差值除以次数得到。','sched_issue':'先匹配激活的 warp、scheduler 及依赖链，再读每周期发射率；总活跃线程相同并不保证布局相同。','smem_bank':'按 lane 的地址、bank 映射和每个 lane 的读写宽度区分冲突度，LDSM 的静态证据不能给出未采的冲突计数。','tma_bulk':'先对齐 TMA 形态、tile 和在途字节，再比较发起率或服务时间。','tma_prefetch':'预取的收益依消费者何时发起及工作集是否驻留，单条发射与后继 load 的等待分开读。','tma_gather4':'按索引组合和 tile 选择 gather4，对比连续拷贝时应配齐有用字节。','decompression_engine':'解压吞吐按输出字节计，另列输入压缩量、算法、块大小和驱动支持。','v8_align':'向量访问须区分自然对齐与错位情形，并核 256-bit 形态是否实际生成。','cp_async':'一次搬运的线宽、cache 形态、stage 数和 wait group 决定热窗口。','cluster_bulk':'多目的拷贝区分 rank0 自身完成和所有目的端到达，再比较 tile 与在途数。','constant_cache':'constant cache 的广播收益随一 warp 的不同地址数而变，应固定访问模式、工作集和并行度。','mmu_tlb':'使用页数与工作集相配的指针链调查 TLB 压力。延迟台阶并不能单独确定页表层数或 TLB 容量。','l0i_icache':'比较相同执行指令数但不同代码足迹的热循环，检查是否有分支、unroll 或缓存预热差别。','dsmem':'shared 地址位于本地或远端 CTA 会改变路径；必须核 cluster 大小和目标 rank。','mma_shape_ext':'按具体 MMA 形状、group、数据类型和等待点比较拟合斜率，保留小 burst 的离散差分。','tcgen05_cp':'把 TMEM 拷贝形态、每次字节和在途请求配齐，再看 SMEM→TMEM 的发射与持续速率。'}
def short_param_sections(body):
    sec_re=re.compile(r'(?m)^<a id="(instance-[a-z0-9-]+)"></a>\n\n### [^\n]+\n')
    all_s=list(sec_re.finditer(body));ranges=[]
    for m in all_s:
        e=re.search(r'(?m)^<a id="[a-z0-9-]+"></a>\n',body[m.end():]);end=m.end()+e.start() if e else len(body)
        piece=body[m.end():end];ls=[s for s in piece.splitlines() if s.strip()];rr=[s for s in ls if s.startswith('| <a id=')]
        if not rr or len(rr)>3 or any(not (l.startswith('|') or l.startswith('**')) for l in ls):continue
        hdr=next((l for l in ls if l.startswith('| ') and not l.startswith('| <a') and '---' not in l),'')
        if not hdr:continue
        f=m[1];prefix=next((k for k in ('copy-engine','gpc','hbm-controller','l2-cache','l2-residency-controller','mmu','nvlink-controller') if f.startswith('instance-'+k+'-')),None)
        if prefix:ranges.append((m.start(),end,f,prefix,hdr,rr))
    themes={'copy-engine':'拷贝方向和 CE 启动开销','gpc':'GPC 放置和 cluster 上限','hbm-controller':'HBM 控制器、容量与流量','l2-cache':'L2 容量、分区与延迟','l2-residency-controller':'L2 访问策略和保留窗口','mmu':'MMU 与页访问','nvlink-controller':'NVLink 的端点和传输机制'}
    blocks=defaultdict(list)
    for t in ranges:blocks[t[3],t[4]].append(t)
    swaps={}
    for (scope,hdr),rs in blocks.items():
        if len(rs)<2:continue
        lines=['\n### '+themes[scope]+'：这台实例给出了哪些值？','',hdr,'| '+' | '.join(['---']*len(hdr.strip('| ').split(' | ')))+' |']
        for first,last,frag,parent,head,rr in rs:
            swaps[first]=(last,'')
            short=frag.removeprefix('instance-'+scope+'-').replace('-',' ')
            lines.append(rr[0].replace('| <a id=', '| <a id="'+frag+'"></a>'+short+' · <a id=',1));lines.extend(rr[1:])
        k0=rs[0][0];swaps[k0]=(swaps[k0][0],'\n'.join(lines)+'\n\n')
    for k,(e,s) in sorted(swaps.items(),reverse=True):body=body[:k]+s+body[e:]
    return body
def gpu004_tables(zs):
    from statistics import median
    from ast import literal_eval
    snapshots=tab('r08_b_napkin_runs.tsv');ordered=[x['source'] for x in snapshots]
    gemm=tab('r08_b_napkin_shapes.tsv');sr={x['source']:x for x in snapshots};gs={x['source']:x for x in gemm};cols0=['10-12 22:50:21','11-05 23:44:00','11-05 23:46:50','11-05 23:46:52']
    scope='；'.join(f"{lb}（{sr[n]['captured_at']}，driver {sr[n]['driver']}，CUDA {sr[n]['cuda']}）"+ext(NP+n,'原运行') for lb,n in zip(cols0,ordered))
    gemmscope='；'.join(f"{lb} 对应 GEMM 子记录 {gs[n]['captured_at']}，driver {gs[n]['own_driver']}，CUDA {gs[n]['cuda']}" for lb,n in zip(cols0,ordered))+'。四份均标 '+gs[ordered[0]]['library']+'。'
    book='gpu004-measurements';title='gpu004 的四次 B300 测量：传输、指针链与 GEMM';heads[book]=title
    guides[book]='同一行按原方法、原单位对齐四次采集。每一列仍代表自己的设备采集时间。嵌套 GEMM 使用自身的驱动与时戳。范围由对应原样本求出，各次实测单独保留。'
    batches=defaultdict(lambda:defaultdict(list));notes=[]
    for r,x in zs:
        key=x['key'];file,pointer=key.split('#',1);suffix=pointer.removeprefix('/measured')
        if x['view']=='napkin_round':
            suffix=suffix.rsplit('/',1)[0]
        if x['view']=='napkin_gemm_shape':
            z=next(z for z in gemm if z['source']==file and z['pointer']==pointer);shape=(z['name'],z['dtype'],z['m'],z['n'],z['k'])
        else:shape=()
        batches[r['formal_anchor'],x['view'],x['operation'],x['metric'],x['unit'],suffix,x['clock_window'],shape][file].append((r,x))
    for (a,view,op,metric,unit,suf,win,shape),by in batches.items():
        for f,rx in by.items():
            if view!='napkin_round':assert len(rx)==1
        vals=[];members=[];checks=[]
        for f in ordered:
            rr=by.get(f,[])
            if not rr:vals.append('原文件无此工况');continue
            members.extend(r for r,x in rr)
            if view=='napkin_round':
                samples=sorted(Decimal(x['value']) for r,x in rr)
                vals.append(' / '.join(str(x) for x in (samples[0],median(samples),samples[-1])))
            else:
                r,x=rr[0];vals.append(x['value'])
                if view=='napkin_gemm_shape':
                    checks.append(gs[f]['library']);z=next(z for z in gemm if z['source']==f and z['pointer']==x['key'].split('#')[1]);d=literal_eval(z['check'])
                    vals[-1]+='；max abs error '+str(d.get('max_abs_error'))+'，'+str(d.get('passed'))+'（抽 '+str(d.get('sampled'))+'、rtol='+str(d.get('rtol'))+'、atol='+str(d.get('atol'))+'）'
        if view=='napkin_round':
            desc=op+'；'+unit+'，各列为最小 / 中位 / 最大'
            sub='每项七次的离散程度';which=gemmscope if '/gemm_shapes/' in suf else scope
        elif view=='napkin_gemm_shape':
            desc=' × '.join(shape[2:])+'，'+shape[0]+'，'+shape[1]+'；'+unit
            sub='GEMM 形状怎样改变整核吞吐';which=gemmscope
        else:desc=op+'（'+unit+'）';sub='不同测量窗的原次结果';which=scope
        adr=add(a,book,title,sub,('对象与原单位',*cols0,'测量边界'),(md(desc),*(md(v) for v in vals),md(win or ('作者的整 kernel 测量；误差来自抽样比较' if shape else '作者原字段'))),members,identity=str((a,view,suf,metric,win)),scope=which,specific='同一指标或形状，四个原运行保持独立列')
        for f,rr in by.items():
            for r,x in rr:notes.append((r['row_id'],x['key'],view,x['value'],x['unit'],f,sr[f]['captured_at'],(gs[f]['captured_at'] if '/gemm_shapes/' in suf else sr[f]['captured_at']),adr))
    out('r15_a_gpu004_observations.tsv.gz','row_id pointer view original_value original_unit run_file parent_timestamp measurement_timestamp primary',notes)
def peer_matrix(zs):
    ps={r['json_pointer']:r for r in tab('r12_a_p2p.tsv')}
    grouped=defaultdict(list)
    for r,x in zs:
        k=x['key'];z=ps[k];grouped[r['formal_anchor'],z['testcase'],z['unit'],z['statistic'],z['bytes_or_accesses']].append((r,x,z))
    for (a,test,u,stat,den),rs in grouped.items():
        src=ext(NP+'profiles/nvbandwidth/b300x2/nvbandwidth.json','gpu004 完整矩阵')
        vals=[]
        for r,x,z in sorted(rs,key=lambda row:(int(row[2]['row']),int(row[2]['col']))):
            idx='['+z['row']+']['+z['col']+']';vals.append(idx+' '+z['payload_or_request_target']+' = '+z['raw']+(' '+u if z['raw']!='N/A' else '')+'；发起方 '+z['initiator'])
        guides['peer-bandwidth']='CE 与 SM 发起的测试有独立路径。按原矩阵 [row][col] 和发起方定位方向；GB/s 的载荷测量与以 access 数计的依赖访问分开读。双端相同的 N/A 原样保留。'
        add(a,'peer-bandwidth','双卡 nvbandwidth：矩阵的读写方向和分母','按 testcase 读端点，而不是对调矩阵',('具名测试','原矩阵、数据或请求方向与结果','统计和工作量','原件'),(code(test),md('；'.join(vals)),md(stat+'；'+den),src),[r for r,x,z in rs],identity=test,specific='同一次 testcase 的实际端点，按矩阵 row/col 选择')
def preset_bundles(rows0):
    profiles=defaultdict(list)
    for r,x in rows0:
        rev=x['source_coordinate'].split(':',1)[0];pg=r['formal_anchor'].split('#')[0];src=x['source_coordinate']
        implementation='TVM CUDA tag registry' if 'tag_registry' in src else 'Composable Kernel dispatcher' if 'arch_specs.json' in src else '目标注册表'
        profiles[pg,implementation,x['original_subject'],rev,x['conditions']].append((r,x))
    grouped=defaultdict(list)
    for (pg,system,tag,rev,cond),rx in profiles.items():
        fields=tuple(sorted({(x['field'],x['source_value'],x['original_unit']) for r,x in rx}))
        grouped[pg,system,cond,fields].append((tag,rev,rx))
    for (pg,system,cond,fields),branches in grouped.items():
        names=sorted({tag for tag,rev,rx in branches});rx=[(r,x) for tag,rev,rs in branches for r,x in rs]
        addrs=sorted({r['formal_anchor'] for r,x in rx});a=next((a for a in addrs if a.endswith(('presets-arch','presets-architecture'))),addrs[0])
        refs={}
        for tag,rev,pairs0 in branches:
            x=pairs0[0][1];refs.setdefault(rev,cite(x['source_coordinate']))
        props=[]
        for f,v,u in fields:
            if f=='max_shared_memory_per_block':u='B/block'
            elif f=='registers_per_block':u='个 32-bit 寄存器/block'
            elif f in ('thread_warp_size','warp_size'):u='threads/warp'
            elif f=='max_threads_per_block':u='threads/block'
            elif f=='lds_capacity_kb':u='KB'
            elif u.startswith(('原','∅','无')):u=''
            props.append(f+' = '+fieldval(v,u))
        title=system+' 用哪组代码生成参数？'
        ar=add(a,'',title,'具有相同完整选型参数的 target',('同版 target tag','具名字段和原值','适用代码与修订'),(md('、'.join(names)),md('；'.join(props)),md(system+'。'+clean(cond))+' · '+' · '.join(refs.values())),[r for r,x in rx],identity=str((system,cond,fields)),specific='同版同一完整 target 参数向量；按打印的 target 和字段选值')
        for orig in addrs:nav[orig].add((pg,title,'具有相同完整选型参数的 target',ar.split('#')[1]))
def static_reading(t):
    if t['ptxas_rc']!='0':
        msgs=[re.sub(r"ptxas probe.ptx, line \d+; error\s*:\s*",'',x) for x in t['diagnostic'].split(' | ') if x and 'ptxas fatal' not in x]
        return '；'.join(uniq(msgs))
    src=t['selected_relative_pcs_see_full_sass']
    if not src:return '该独立体已编译；所选范围没有可指认的目标操作。'
    if len(src)<=230:return src
    hits=[]
    for i in src.split(' | '):
        m=re.match(r'([0-9A-Fa-f]+):\s+(?:@!?[A-Za-z]\d+\s+)?(\S+)',i)
        if m:hits.append((m[1],m[2],i))
    if not hits:return src
    data=defaultdict(list)
    for pc,op,full in hits:data[op].append((pc,full))
    areas=[]
    for op,rs in data.items():
        first=rs[0]
        if op.startswith('CALL'):areas.append(first[1]);continue
        areas.append(op+' @0x'+first[0]+('（选段中 '+str(len(rs))+' 次，末 PC 0x'+rs[-1][0]+'）' if len(rs)>1 else ''))
    return '；'.join(areas)
def derived_requests(qs):
    handled=set();grouped=defaultdict(list)
    for r,x in qs:
        if x['view'] in ('derive','derive_request'):grouped[x['operation']].append((r,x))
    receipts=[]
    for op,rx in grouped.items():
        a=rx[0][0]['formal_anchor'];root=op.split()[1];tags=op.split();answer=[];detail=[];limits=[];note=''
        for r,x in rx:
            handled.add(r['row_id']);note=x['interpretation'] or note
            if x['view']=='derive':
                answer.append(fieldval(x['value'],x['unit']));continue
            inp=obj(x['value']) or {}
            for k,v in inp.items():
                receipts.append((r['row_id'],op,k,compact(v),x['physical_source']))
                parts=k.strip('/').split('/')
                if parts[0]=='reduced_to_fit_cap':limits.append('/'.join(parts[1:])+'='+str(v));continue
                if parts[0]=='per_precision':name=parts[1]+' '+parts[-1]
                elif parts[0]=='gemm_peak_by_operand_form' and 'per_operand_form' in parts:name=parts[2].upper()+' / '+' '.join(parts[3:])
                elif parts[0]=='gemm_peak_by_operand_form':name='GEMM / '+' '.join(parts[1:])
                elif parts[0]=='ridge_by_operand_form':name=parts[1].upper()+' / '+parts[-1]
                elif parts[0]=='alt_path_ceiling':name='备选管线 / '+' '.join(parts[1:])
                elif parts[0]=='args':name='输入 '+parts[-1]
                elif parts[0]=='intermediates':name='取整中间量 '+parts[-1]
                else:name=' / '.join(parts)
                entry=name+'='+compact(v)
                if ('selected_peak_tflops' in parts or k in ('/value','/blocks_per_sm','/warps_per_sm','/stages','/occupancy_pct')):answer.append(entry)
                else:detail.append(entry)
        book='derived-quantities';title='如何从原卡条件推导峰值、占用率和 stage 数';heads[book]=title
        guides[book]='每行可以使用所列 derive 命令回放。峰值、ridge 和并发是模型计算；应先匹配精度、SS/TS 供数路径或每 CTA 的资源输入，再用对应配置实测验证。'
        ret=join(answer,'；') or ('该次只返回接口或参数说明' if not detail else '具体分支见同一行')
        ad=add(a,book,title,{'peak_tflops':'按 SS 或 TS 选每卡算力','peak_bandwidth':'按存储层选带宽','occupancy':'块与 warp 的哪种准入预算最紧','pipeline_stages':'时延与发射间隔需要几级缓冲','ridge_point':'用哪层带宽计算 FLOP/byte'}.get(root,'可用的推导'),('正式调用','所选结果或答题范围','同次输入、中间量与可比较的分支','公式和使用条件'),(code(op),md(ret),md(join(detail,'；') or '此请求未单列其他计算量'),md(clean(note) or '此结果由相同参数的正式 derive 请求给出。')+((' 原返回限制：'+md('；'.join(limits))) if limits else '')),[r for r,x in rx],identity=op,specific='相同正式请求的返回和原视图，按所名字段区分不同模型分母')
        for r,x in rx:nav[r['formal_anchor']].add((ad.split('#')[0],title,'对应推导与参数',ad.split('#')[1]))
    out('r15_a_derive_fields.tsv','original_id verb return_pointer original_value original_source',receipts)
    return handled
