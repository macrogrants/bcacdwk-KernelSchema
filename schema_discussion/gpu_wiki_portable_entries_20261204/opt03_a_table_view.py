"""Reader-facing representations for provenance classes and aggregate measurements."""
import re
from pathlib import PurePosixPath

CLASSES={
'历史规格':'历史规格表','历史字段':'历史技术参数','原厂单 GPU 规格':'厂商单 GPU 规格','固定实验或项目说明':'实验设置与作者报告','固定软件选型或实现条件':'软件实现或预算条件','历史记录的架构与指令适用范围':'架构说明与指令支持范围','采集实例或工作负载':'实机报告或工作负载','ATH 实例与模型':'给定实例的参数，实测、规格推导与未知按值标示','作者实验方法与正文观察':'论文方法与观察','Aaron Jarmusch 等论文的固定行':'Jarmusch 等的论文数据','论文作者卡档或支持表':'论文设备表或支持矩阵','独立编译实例':'静态汇编检查','固定测量或模型曲线的逐点值':'按已知横轴取点，未知轴保留顺序','工作负载、架构或预算条件':'工作负载配置与模型预算','参数选择':'软件参数与选择条件'}
def contexts(src):
    out={}
    for p,rows in src.items():
        label=''
        for n,l in enumerate(rows,1):
            x=l.strip().strip('*').removeprefix('<summary>').removesuffix('</summary>')
            if x in CLASSES:label=CLASSES[x]
            elif l.startswith(('##','</details>')):label=''
            out[p,n]=label
    return out
def cap(p,h,ctx,kind):
    if kind=='measurement':return '历史微测，执行状态、拟合量与计数随各工况列示'
    if '模型字段与值' in h or '字段性质' in h or '模型量' in ''.join(h):return '发布模型的守卫、字段与适用范围'
    if '输入与并发' in h:return '实机结果与输入条件'
    if '规格或量值' in h or '规格' in ctx:return ctx or '历史规格或作者采用的预算'
    if '校准' in ctx:return ctx
    if p.endswith('derived-quantities.md'):return '按给定资源或峰值推导'
    if p.endswith(('gpu004-measurements.md','copy-campaigns.md','umma-campaigns.md')):return '实机观测，统计窗口见各列'
    if p.endswith('/probe-aggregate-metrics.md'):return '各列独立汇总'
    return ctx
def name_metric(name):
    k=re.sub(r'^m(?:\d+[a-z]?)?_','',name)
    m={'txn_bytes':('事务字节','B'),'bw_gbps':('带宽','GB/s'),'latency_cyc':('返回或完成时延','cyc'),'sector_util_pct':('sector 利用率','%'),'occupancy_pct':('占用率','%'),'Gatom_s':('原子操作率','Gatom/s'),'Gelem_s':('元素率','Gelem/s'),'elem_throughput_Gelem_s':('元素率','Gelem/s'),'B_per_cyc':('服务字节','B/cyc'),'Gincr_s':('递增操作率','Gincr/s'),'scale_overhead_pct':('scale/payload','%'),'converged':('是否收敛','布尔'),'conflict':('冲突分类/子指标','嵌套字段'),'shape_coverage':('形状覆盖','字段'),'issue_occupancy_cyc_per_unit_per_warp':('单 warp 执行单元占用','cyc/unit/warp'),'throughput_op_per_cyc_sm':('操作率','op/cyc/SM'),'elem_per_cyc_sm':('元素率','elem/cyc/SM'),'useful_lane_op_per_cyc_sm':('有效操作率','lane-op/cyc/SM'),'cyc_per_loop_instr':('回边指令均摊','cyc/instr'),'pct_of_structural_limit':('结构上限比例','%')}
    if k in m:return m[k]
    if k in CUSTOM_UNITS:return k,CUSTOM_UNITS[k]
    if k.endswith('_cyc_per_op') or k.endswith('_cyc_per_op_marginal_slope_cyc'):return k,'cyc/op'
    for suffix,unit in [('_cyc2','cyc²'),('_cyc','cyc'),('_us','µs'),('_ns','ns'),('_pct','%'),('_bytes','B'),('_B_per_cyc','B/cyc'),('_x','倍'),('_ratio','比例')]:
        if k.endswith(suffix):return k,unit
    return k,'按字段定义'
def aggrows(vs, points):
    from decimal import Decimal
    family=vs[0].strip(chr(96)).strip('/').removeprefix('c:')
    out=[]
    for name,val,shown,total in re.findall(r'(\w+)=([^（；]+)（(\d+)/(\d+) 个格有数）',vs[1]):
        n,unit=name_metric(name)
        matches={}
        if re.fullmatch(r'-?[\d.]+',val):
            field=re.sub(r'^m(?:\d+[a-z]?)?_','',name)
            matches=points.get((family,field,Decimal(val)),{})
        example='—'
        if matches:
            example=next(iter(matches.values()))
            if len(matches)>1:example=f'已列工况中有 {len(matches)} 项同值。例：'+example
        out.append((n, val, unit, shown+'/'+total,'布尔状态' if val in ('true','false','True','False') else '该字段独立极值',example))
    for name,total in re.findall(r'(\w+)（原返回未报数字数/(\d+)）',vs[2]):
        n,unit=name_metric(name);out.append((n,'—',unit,'?/'+total,'有效数未给，不能按零填','—'))
    return out
CUSTOM_UNITS={
 'bytes_per_op':'B/op','serialization_factor_vs_div1':'相对无分歧倍率','fit':'拟合对象','note':'定性备注','coexist_degradation':'共跑退化对象','occupancy_gate':'启动状态','latency_ms':'ms','bar_cyc_total_med':'cyc','cta_us_max':'µs','cta_us_med':'µs','cta_us_min':'µs','cyc_spread_max':'cyc','cyc_spread_min':'cyc','dispatch_spearman_rho':'Spearman ρ','endtime_dispersion':'比例','endtime_dispersion_p90':'比例','idle_frac':'比例','max_active_clusters':'clusters','max_resident_cta':'CTA','neutral_ctrl_cyc_total':'cyc','nsm_distinct':'SM 数','prev_ncta':'CTA 数','spin_iters_per_bar':'spin iterations/barrier','timeouts':'count','util':'比例','wall_us_med':'µs','wall_us_multiwave':'µs','wall_us_persistent':'µs','wave2_first_bid_frac':'比例','convergence_vs_nbar':'各屏障次数的收敛状态','cyc_per_inst':'cyc/instr','slowdown_vs_smallest':'相对最小工作集倍率','R1_cyc_per_burst':'cyc/burst','cyc_per_mma':'cyc/MMA','eff_K':'K 元素','eff_pct_perSM':'%','flop_per_mma':'FLOP/MMA','knee_R':'在途操作数','curve_cyc_per_mma':'曲线，cyc/MMA','slope_points':'拟合点','victim_cyc_per_instr':'cyc/instr','window_containment':'比例','correctness':'正确性结果','Bcyc_singlewarp':'B/cyc/warp','resource_demand_B_per_cyc':'B/cyc','resource_occupancy_per_op_cyc':'cyc/op','resource_occupancy_per_op_marginal_slope_cyc':'cyc/op','issue_occupancy_marginal_slope_cyc':'cyc/op','issue_per_op_cyc':'cyc/op'}
def problem_name(val):
    q=val
    for t in ('facts._build_b300.','knowledge._apply_memory_kb_overrides.','facts.ArchFacts.','estimate2._ACCUM_COLS.','arch_res.','facts.','derivations.','knowledge.'):
        if q.startswith(t):q=q[len(t):]
    names={'gpu':'GPU','gpc':'GPC','tpc':'TPC','sm':'SM','smem':'shared','tmem':'TMEM','hbm':'HBM','l2':'L2','l1':'L1','registers':'寄存器','threads':'线程','capacity':'容量','rates':'速率','bandwidth':'带宽','BANDWIDTH':'带宽','CAPACITY':'容量','SMEM_bytes':'shared 字节数','alloc_unit':'分配粒度','granularity_bytes':'分配粒度（B）','optin_max_per_block':'每 CTA opt-in 上限（B）','reserved_per_block_bytes':'每 CTA 预留（B）','total_smem_per_chip_kb':'全卡 shared 总量（原字段 KB）','peak_op_per_cyc_sm':'峰值操作率（op/cyc/SM）','dep_latency_cyc':'依赖时延（cyc）','per_instruction':'指令','per_opcode':'操作','fp32_alu':'FP32 ALU','fp64_alu':'FP64 ALU','int_alu':'整数 ALU','packed_16b':'16 位打包','sfu_mufu':'SFU / MUFU','cvt_unit':'转换单元','issue_cost':'发起开销','default':'默认条件','sm_count':'SM 数','chip_scale':'芯片规模','active_state_ghz':'活动频率（GHz）','clocks':'时钟','sync_cost':'同步成本','mma_handshake':'MMA 握手','smem_bandwidth':'shared 带宽','tmem_access_model':'TMEM 访问模型','items':'数列','curve':'曲线','prologue':'启动阶段','completion_latency_cyc':'完成时延（cyc）','issue_occupancy_cyc':'发起占用（cyc）','software':'软件','tensor_peak_tflops':'Tensor 峰值（TFLOP/s）','model':'模型','bytes_per_elem':'每元素字节数','_build_b300':'B300','reference':'参考','hbm2e':'HBM2e','true':'true'}
    return ' / '.join(names.get(z,z.replace('_',' ')) for z in re.split(r'[./]',q) if z)
def read_points(src, key_from, cols, trule, stripped, cleaners):
    from collections import defaultdict
    from decimal import Decimal, InvalidOperation
    clean,normop=cleaners
    result=defaultdict(dict)
    for p,ls in src.items():
        if '/B300/' not in p or 'probe-' not in p or 'aggregate' in p:continue
        hs=()
        for n,l in enumerate(ls):
            if n+1<len(ls) and trule.match(ls[n+1]):hs=tuple(cols(l));continue
            if not l.startswith('|') or trule.match(l) or '授权查询' not in hs or hs[0] not in ('原操作、窗口与状态','操作数、并发及工作集'):continue
            vs=cols(stripped(l));k=key_from(l)
            if not k or len(vs)!=len(hs):continue
            family=k.split('/')[0]
            form=' '.join(clean(normop(v)) for h,v in zip(hs,vs) if h in ('原操作、窗口与状态','操作数、并发及工作集'))
            form=re.sub(r' · \[.*?\]', '',form).split('；探针=')[0].replace('，执行单元=', '，单元=')
            form=re.sub(r'\s+· (?:[^，·]* / ){1,4}[^，·]*(?= [\w\u4e00-\u9fff]+=)',' ',form)
            candidate=[]
            for h,v in zip(hs,vs):
                if h in ('所测量与读数','该工况的其他量'):
                    candidate.extend(re.findall(r'(?:^|；)([\w/]+)=(-?[\d.]+)(?=\s|；|$)',v))
                for hh,val in zip(h.split(' / '),v.split(' / ')):
                    field=hh.split(' (')[0]
                    if re.fullmatch(r'[\w/]+',field) and re.fullmatch(r'-?[\d.]+',val):candidate.append((field,val))
            for field,val in candidate:
                try:dec=Decimal(val)
                except InvalidOperation:continue
                group=(family,field,dec)
                result[group].setdefault(k,form)
    return result
