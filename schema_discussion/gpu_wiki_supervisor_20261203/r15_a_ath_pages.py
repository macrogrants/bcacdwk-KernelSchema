from r15_a_common import *
VAR={x['variant']:x for x in tab('r13_a_variants.tsv')}
TR={x['case_key']:x for x in tab('r13_a_transfers.tsv.gz')}
BUILDS=groupby(tab('r08_a_builds.tsv'),lambda r:r['form'])
NAMES={'compute_units_ext':'算术指令与调度器布置','compute_matrix':'标量与张量吞吐','grid_sched':'波次、尾部与跨 CTA 同步','grid_sched_raw':'网格屏障的计时对照','async_occupancy':'异步指令的资源占用','global_ld':'全局载入的对齐与事务','tcgen05_ldst':'TMEM 载入与存储','nvlink_p2p':'直连与远端拷贝','mmu_tlb':'页表与 TLB','smem_bank':'共享内存 bank 冲突','tma_bulk':'TMA tile 大小与在途请求','atomic':'原子读改写与归约','latency':'工作集与指针链延迟','steady_thermal':'稳态功耗与持续时钟','steady_thermal_gpu_log':'稳态热测的设备状态','sched_issue':'warp 调度与发射','cache_control':'缓存驻留与驱逐','mma_shape_ext':'MMA 形状与依赖','tcgen05_mma':'tcgen05 MMA 操作数与发射','activation_math':'激活函数与 MUFU','packed_half_math':'半精度打包运算','warp_shuffle':'warp 内的数据交换','cluster_dsmem':'cluster 间读写','copy_engine':'拷贝引擎与端点','decompression_engine':'解压格式、吞吐与字节分母','tma_prefetch':'TMA 预取','tma_gather4':'TMA gather4','v8_align':'向量访问的对齐','cp_async':'异步 global→shared','cluster_bulk':'cluster bulk 与多目的','constant_cache':'常量缓存与广播','tcgen05_cp':'SMEM 到 TMEM 的搬运','format_xbytes':'payload 与事务字节','l0i_icache':'指令缓存工作集','dsmem':'远端共享内存','async_occupancy_gpu_log':'异步探针的设备状态','sched5_gpu_log':'调度探针的设备状态'}
MIX={'compute_units_ext':'选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。','async_occupancy':'对齐被测指令的 burst 与探针的延迟偏移，用同一 grid 的中性条件估计占用。探针延时的变化只在所列资源、源/目的地址和计时窗下有效。','grid_sched':'按 CTA 数、常驻槽位、每 CTA 工作分布和启动形式选行。wall 是整核时间，单 CTA 最大值和利用率分别描述尾部和并行工作。','atomic':'先定位返回形式、争用地址数及数据步长。带宽、每秒原子操作及有效元素率各有独立分母。','latency':'单线程依赖链的下一地址要等前一条 load 完成。工作集大小和步数决定缓存层；事务宽度不表示一次访问的时长。','tcgen05_ldst':'载入后是否等待并消费、每 lane 的寄存器数和 .xN 会改变结果。用单 warp 的 burst 率估发射，用有依赖消费的时间窗估可见延迟。','nvlink_p2p':'从请求发起方、数据源和实际目的端读方向。相同尺寸下，远端路径的在途数和测量窗口也必须配对。'}
def titlefam(f):return NAMES.get(f,f.replace('_',' '))
def opname(x):return x['operation'] or x['family']
def iv():
    from r15_a_refine import instruction_rows
    instruction_rows()
def mname(m):
    m=m.lstrip('/');m=re.sub(r'^(?:m\d+[a-z]?_)','',m)
    return m.replace('coexist_degradation/','共存/').replace('occupancy_gate/','启动资源/').replace('m8_sass/','SASS/').replace('4_conflict/','')
def cell():
    from r15_a_refine import prepare_probes,axis_text,PROBE_READING
    cs=rawrows('r10_b_cases.tsv.gz');axis_cache,axis_common=prepare_probes(cs);nsets=defaultdict(list)
    fs=groupby(rawrows('r10_b_cell_fields.tsv.gz'),lambda z:z[1]['key'])
    for r,x in cs:
        a=r['formal_anchor'];k=x['key'];fam=x['family'];book='probe-'+slug(fam)
        if fam=='compute_units_ext':book+='-'+slug(opname(x));title='各发射条件下的 '+opname(x)
        else:title=titlefam(fam)
        guides[book]=MIX.get(fam,PROBE_READING.get(fam,'按原操作、输入和计时器核探针。'))
        t=TR.get(k,{});win=t.get('method') or x['clock_window'] or '源格未单列计时窗'
        key=(a.split('#')[0],fam,x['operation'] if fam=='compute_units_ext' else '')
        shared=axis_common[key];axes=axis_text({k0:v0 for k0,v0 in axis_cache[k].items() if k0 not in shared});sref=code('get '+k)
        shared_note=('本表各工况的共同条件：'+axis_text(shared)+'。' if shared else '')

        note=join([t.get('direction_layer'),x['access'],win,x['evidence']], '；')
        if fam.endswith('_gpu_log'):
            cg=obj(x['conditions'].split(' | ')[0]) or {};flag=cg.get('environment_gate',{}).get('clean','原格未给')
            note+='；采集 clean='+str(flag)+'。只判断本次采集环境。'
        comments=x['interpretation'].split(' | ');first=obj(comments[0])
        if isinstance(first,dict):
            tags=first.get('observed_regime_tags',[])
            if tags:note+='；'+join(tags)
            if first.get('p4_verdict'):note+='；中性对照判读 '+first['p4_verdict']
            if first.get('latency_scope'):note+='；'+first['latency_scope']
        if t and t['state']!='measured':
            note+='；'+join(clean(y) for y in comments[1:] if y and not y.startswith(('r0','[')))

        # Keep raw machine counters separate from target metrics, and keep nulls as nulls.
        parts=defaultdict(list)
        curve=defaultdict(dict)
        for f,ff in fs.get(k,[]):
            metric=ff['metric'];view=ff['view']
            if view=='sweep_point':
                m=re.match(r'/curve/(\d+)/(.+)',metric)
                if m:curve[int(m[1])][m[2]]=(f,ff);continue
            cat='缺项' if view=='explicit_null' else ('核验' if view in ('counter','additional_measure') or metric.startswith(('/m6_occupancy','/m8_sass','/m7_')) else '结果')
            parts[cat].append((f,ff))
        def readout(z):
            rr,y=z;val=y['value'];unit=y['unit']
            if y['metric'].startswith('/m_slope_points/'):unit='cyc/新增 MMA'
            return mname(y['metric'])+'='+val+((' '+unit) if unit and unit!='null' else '')
        headline=join([opname(x),x['sass']], ' · ')
        val='；'.join(readout(z) for z in parts['结果']) or '源格只有状态、执行旁证或探针返回量'
        nullnames=tuple(sorted(mname(y['metric']) for _,y in parts['缺项']))
        nid='missing-'+uid('/'.join((book,*nullnames))) if nullnames else ''
        if nid:sref+=' · [未报告字段](#'+nid+')'
        p=add(a,book,title,'测量工况',('原操作、窗口与状态','操作数、并发及工作集','所测量与读数','授权查询'),(md(headline)+'<br>'+md(note),md(axes),md(val),sref),[r]+[z[0] for z in parts['结果']],identity=k,specific='该条件及各具名测量列',scope=shared_note)
        if nullnames:nsets[a.split('#')[0],book,title,nid,nullnames].append((a,r,x,parts['缺项']))
        for cat in ['核验']:
            items=parts[cat]
            if not items:continue
            txt='，'.join(mname(y['metric']) for _,y in items)+' 均为 null' if cat=='缺项' else '；'.join(readout(z) for z in items)
            add(a,book,title,'执行旁证与缺项',('对应工况','状态','执行条件或原格未给的量'),(sref,cat,md(txt)),[rr for rr,y in items],identity=k+cat,specific='原工况中具名的字段')
        if curve:
            rr=[f for line in curve.values() for f,y in line.values()];cols=list(dict.fromkeys(c for line in curve.values() for c in line))
            data=[' / '.join((line[c][1]['value'] if c in line else '—') for c in cols) for i,line in sorted(curve.items())]
            labels=[c+((' ('+next(y['unit'] for ln in curve.values() for k2,(f,y) in ln.items() if k2==c)+')') if any(ln.get(c,({},{}))[1].get('unit') for ln in curve.values()) else '') for c in cols]
            add(a,book,title,'扫描时序',('对应工况','按原顺序配对的轴与单位','各点'),(sref,md(' / '.join(labels)),md('；'.join(data))),rr,identity=k,specific='原序号与具名的轴或读数')
    for (pg,book,title,nid,names),cases0 in nsets.items():
        a=cases0[0][0];members=[rr for _,_,_,items in cases0 for rr,ff in items]
        refs=join([x['operation'] for _,_,x,_ in cases0],'、')
        ad=add(a,book,title,'哪些字段在所选工况缺测',('受影响的操作','原格显式为空的字段','读法'),(md(refs),md('、'.join(names)+' 均为 null'),'适用于在本页回引此行的 '+str(len(cases0))+' 个具体工况；其余测量按各工况的原键和计时窗读取。'),members,identity=nid,fixed=nid,specific='同一探针族、明确相同的空字段集合；工况仍以每个原键逆查')
        for extra,_,x,_ in cases0:nav[extra].add((pg if pg.startswith('hardware/') else str(Path(pg).with_name(book+'.md')),title,'哪些字段在所选工况缺测',nid))
def findings():
    from r15_a_refine import quantity_series,derived_requests
    qr=rawrows('r10_b_quantity.tsv.gz');handled=quantity_series(qr)|derived_requests(qr)
    for r,x in rawrows('r10_b_finding.tsv.gz')+rawrows('r10_b_support.tsv.gz')+qr:
        if r['row_id'] in handled:continue
        a=r['formal_anchor'];fam=x['family'];v=x['view'];nm=x['operation'];k=x['key'];frag=a.split('#')[1]
        if v=='finding':
            book=('opcode-' if fam in {v['family'] for v in VAR.values()} else 'method-')+slug(fam);title=titlefam(fam)+' 的探针判断'
            stmt=x['value'];win=x['clock_window'].lower()
            if re.search('失败|拒绝|限制|非法|无效|超出|未支持',stmt):label='哪些输入或操作会被拒绝'
            elif re.search('依赖|往返|延迟|等待|冷态|首发',stmt):label='需要等待多久'
            elif re.search('吞吐|带宽|发射|cycle|cyc|GB/s|TFLOP',stmt,re.I):label='怎样估算发射率或吞吐'
            elif re.search('sass|ptxas|objdump',win):label='编译器实际生成什么'
            else:label='布局、参与者和运行结果'
            cols=('条件下的技术结论','观测方法','可复核的证据')
            vals=(md(clean(x['value'])),md(join([pretty(x['clock_window']),pretty(x['conditions']),x['role'] if x['role']!='未明示' else ''])),code('get '+k))
        elif v in ('quantity','alternate_source','derive','family_aggregate') or 'quantity' in r['source_line']:
            root=nm.split('.')[0].replace('gpu','实例');book='parameters-'+(slug(root) or 'instance')
            title=root+' 的参数与测量口径';label='参数选择';cols=('参数、探针或派生请求','量、单位及状态','原条件与窗口','正式入口')
            shown=pretty(x['value']);status=clean(x['evidence']).replace('；须按原证据身份使用','').replace('源表数组中的一个投影；须按相应轴和量名解释','来源数组中的投影')
            if '量维度不支持' in status or '计量维度不支持' in status:shown='此字段的目标量未测得；原记录另给 '+shown
            method=join([pretty(q) for q in (x['clock_window'],x['conditions']) if q not in ('[]','{}','')])
            from urllib.parse import unquote
            vals=(md(unquote(nm)+(' · '+x['metric'] if x['metric']!='/value' else '')),md(join([shown,x['unit'],status],' ')),md(method),cite(x['physical_source'],k))
        else:
            fam=(k.split('/')[0] if v=='deadpath' else fam);book='method-notes-'+slug(frag.split('-')[0]);title=titlefam(x['family'])+'的方法与判读';label='测法及适用条件';cols=('测量主题','已知条件或失败原因','取得方法与原定位')
            val=x['value'] or r['supported_statement_or_reason']
            if k.startswith('d:') and ('DFMA' in r['r12_decisions'] or '个寄存器' in r['supported_statement_or_reason']):val=r['supported_statement_or_reason']
            vals=(md(nm),md(join([clean(val),pretty(x['conditions']),pretty(x['clock_window'])],'；')),cite(x['physical_source'],k)+(' '+code(x['physical_source'].split('@')[-1].split(':')[-1]) if v=='family_method_line' else ''))
        if k.startswith('pr:'):continue
        add(a,book,title,label,cols,vals,[r],identity=join([r['row_id']]))
def newer():
    rows=tab('r15_a_ath_new.tsv');added={}
    for x in rows:
        k=x['uid'];c=json.loads(x['selected']);v=json.loads(x['value'])
        if x['kind']=='quantity':
            suffix=k.split('.')[-1];adr=CARD+'#payload-'+suffix
            add(CARD+'#numeric-behavior','','紧凑输入元素的字节','逻辑宽度',('输入','每元素载荷','来源和条件'),(code(suffix),f'{v} {x["unit"]}',code('get '+k)+' · reference-derived，逻辑 payload，scale、对齐及内存事务各自计。'),identity=k,fixed=adr.split('#')[1])
        elif x['native_topic']=='compute':
            op=c['U2_instr'];cc=c['U5_conc'];pr=c['provenance']; met=[]
            for n,u in [('m1_throughput_op_per_cyc_sm','op/cyc/SM'),('m1b_elem_per_cyc_sm','elem/cyc/SM'),('m2_latency_cyc','cyc latency'),('m3_issue_occupancy_cyc_per_unit_per_warp','cyc/unit/warp'),('m3b_cyc_per_loop_instr','cyc/循环指令')]:
                if c.get(n) is not None:met.append(str(c[n])+' '+u)
            if c.get('m2_note'):met.append('单链读数含回边控制，纯依赖延迟另用拟合斜率')
            gate=c.get('m6_occupancy_gate',{});sass=c.get('m8_sass',{})
            if gate.get('regs_per_thread') is not None:met.append(str(gate['regs_per_thread'])+' regs/thread，spill '+str(gate.get('spill_bytes','未给'))+' B')
            if sass.get('target_opcode_in_backedge') is not None:met.append('回边目标 '+str(sass['target_opcode_in_backedge'])+' / '+str(sass.get('loop_instr_total','未给'))+' 条指令')
            if c.get('m5_coexist_degradation'):met.append('共存 '+compact(c['m5_coexist_degradation']))
            adr=add(BI+'#instruction-catalog','probe-'+slug('compute_units_ext')+'-'+slug(op),'各发射条件下的 '+op,'独立链、布局与共存',('指令与窗口','调度器与独立链','选定读数','正式查询'),(md(f"{op} / {c['U3_fmt']}，GPU{pr.get('gpu','?')} {pr.get('phase','')}"),md(join([compact(cc),str(c['U4_ilp_accumulators'])+' accumulators',c['U6_dep_shape'],c['U7_coexist'],c['U8_predication']])),md('；'.join(met)),code('get '+k)),identity=k,fixed=slug(op)+'-'+k.split('/')[-1])
        elif x['native_topic']=='sync':
            shape=join([c.get('G1_scope'),c.get('G2_ncta'),c.get('G3_imbalance'),c.get('G4_form'),('block='+str(c['block']) if 'block' in c else ''),('barriers='+str(c['n_barriers']) if 'n_barriers' in c else '')])
            vals='；'.join(field(n)+'='+str(v)+((' µs' if 'us' in n else ' cyc' if 'cyc' in n else '')) for n,v in c.items() if n.startswith('m_') and not isinstance(v,(dict,list)))
            adr=add(BW+'#grid','probe-grid-sched','波次、尾部与跨 CTA 同步','网格同步与工作分配',('原始问题与实际配置','时间窗及比例','正式查询'),(md(shape),md(vals),code('get '+k)),identity=k,fixed='grid-'+k.split('/')[-1])
        added[k]=adr
    return added
def peer_measurements(peer_new):
    result={}
    def order(pair):
        c=json.loads(pair[1]['selected']);return (pair[1]['kind'],c.get('work_iters_ffma',0),c.get('G2_ncta',0),pair[0])
    for k,x in sorted(peer_new.items(),key=order):
        c=json.loads(x['selected'])
        if k=='q:l2/gpu.gpc.tpc.sm.subpartition.sfu%2Ethroughput_per_cycle':
            assert json.loads(x['value'])==16 and not x['unit'] and '15.84≈16/cyc/SM' in x['provenance']
            a=add(CARD+'#compute','','每 SM 的 SFU 饱和发射率','SFU 吞吐的归一分母',('测量对象','原定量字段','原实验给出的分母与用途','正式查询'),
                  ('SFU，近饱和测量','throughput_per_cycle = 16，get 未另列 unit','2026-07-09 的 compute_throughput_fp32_fp64_int_sfu 来源给 achieved **15.84/cyc/SM**，约为 **16/cyc/SM**。SFU 的组件路径经过 subpartition，原实测按每个完整 SM 归一。估算整机时采用实际活跃 SM 数；单条 MUFU 的依赖延迟须另按指令查。',code('get '+k)),identity=k,fixed='sfu-throughput-per-sm')
        elif x['kind']=='cell' and c.get('G4_form')=='persistent(148 resident, atomic work queue) vs plain_multi_wave':
            assert c['G1_scope']=='none' and c['G3_imbalance']=='uniform'
            pr=c['provenance'];shape=f"{c['G2_ncta']} CTA，{c['work_iters_ffma']} FFMA 工作迭代，{c['n_waves_frac']} 波"
            a=add(BW+'#grid','probe-grid-sched','波次、尾部与跨 CTA 同步','均匀网格怎样比较常驻队列和普通多波',('相同输入的两种执行','普通 multiwave 的整核 wall（µs）','148 CTA 常驻原子工作队列的整核 wall（µs）','原 speedup / 每 CTA 的 tile 分配不均比','授权原件'),
                  (md(shape),str(c['m_wall_us_multiwave']),str(c['m_wall_us_persistent']),str(c['m_persistent_speedup_x'])+'× / '+str(c['m_tiles_per_cta_imbalance_x'])+'×；判词 '+c['m7_regime'],code('get '+k)),identity=k,fixed='grid-'+k.rsplit('/',1)[1],scope=f"原格为 GPU{pr['gpu']} 的 {pr['stage']} 阶段，每点 {pr['reps']} 次，{c['block']} threads/CTA、{c['occ_cta_per_sm']} CTA/SM。各 tile 负载均匀；plain 网格按多波启动，另一侧以 148 个常驻 CTA 通过原子队列取 tile。speedup 为普通 wall 除以常驻 wall。相同 CTA 数必须再匹配 work_iters_ffma。")
        else:
            raise ValueError('先按正式 get 的量纲与工况为此新原子选读者行：'+k)
        result[k]=a
    return result
