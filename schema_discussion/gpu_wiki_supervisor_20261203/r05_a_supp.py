from r05_a_facts import *
from r05_a_quantity import source_tags,limits
from collections import defaultdict
def safe_value(v):
    if isinstance(v,dict):return {k:safe_value(x) for k,x in v.items() if k not in ('note','note_qualitative','notes','explanation','claim','repro','rationale','why','description','read_as','source_text','reported_by','gate') and not k.endswith('_note')}
    if isinstance(v,list):return [safe_value(x) for x in v]
    if isinstance(v,str) and (len(v)>84 or len(v.split())>12):return {'source_pointer_needed':True,'numeric_terms':num(v),'identifiers':list(dict.fromkeys(re.findall(r'\b[\w.%:-]*[_.][\w.%:-]+\b',v)))}
    return v
PR={
1:'远端 cluster arrive 与把 TMA 完成直接写向对端对象是不同合同，后者本例未完成。',2:'单 kernel 混用 group1 与 group2 在函数级被 ptxas 拒，同核的尾部切换不可依靠。',3:'M256N256K16 双 CTA 的纯发起窗口每 SM 四 tile 为 507.5 cyc，等每 SM 工作单 CTA 为 510.8；完成通知另有约 151 cyc 的组间差。',4:'FP32 成对 FMA/add/mul 在自报目标各为一条双宽 SASS，max 的同形态未通过；这是代码形态。',5:'八 warp 的同列 TMEM 读取重复前四 warp 的 datapath，跨组分工应按列区区分。',6:'报告者的特定编译/启动条件下含 alloc 的驻留查询得到 1 CTA/SM，需与已测 permit、资源及 N-split 分开核对。',7:'逐 lane 不同常量索引的查表受重放拖累，改用 ALU 反量化显著缩短该 NVFP4 GEMM。',8:'换用较宽共享读所需 padding 使双缓冲由 64KiB 升到 78KiB、驻留由 3 降至 2，抵消读指令节省。',9:'数据相关的 FP4/FP8 LUT 从常量区转到 SMEM，该 GEMM1 从 4165 到 1496 µs。',10:'所述 BF16 WMMA 使用通用加载和 MOVM，少累加器案例受共享读约束，增 tile 的实得仅约 1.28 倍。',11:'E4M3 双 K-major、M128N128、普通 FP8 的 idesc 0x08200010 在本例逐项对齐。',12:'rank4 无 swizzle 的 TensorMap 可通过维序安排产生 K-major INTER 的 SMEM 字节顺序。',13:'M128、FP8 K32，输出 N128/64 的开销约 64/48 cyc；输出减半不等于耗时减半。',14:'用 test_wait 热轮询替代 try_wait 睡眠，该 FP8 attention 从 84.8 增至 93.2µs；这是热整核 A/B。',15:'同 TMEM/SMEM 预算的 KV 宽256 比128约慢 9%，热态 92.4 对 84.8µs。',16:'FP8 x4 随机舍入打包限所试 FP32 源，第一源放最高字节；八 warp 子步 628 cyc，两个 x2 加合并为 614。',17:'F8F6F4 的 F16 累加器可启动，但把结果简单解为 64 列 F16x2 无法验证；与 F16-kind 单独区分。',18:'自报 F8F6F4/F16 占 128 列且低半存值；与 PR028/030/038 的读回模型一起复核。',19:'FP8 的 N128/64/32 各约 64.04/48.02/45.45 cyc，固定总输出下两次/四次窄操作更慢。',20:'八 warp 的 softmax 子步中，位近似 EXP2 因转换受限慢于原生 EX2，1092 对 614 cyc。',21:'所试 .x8.pack::16b 需八目的寄存器，报告跨 16 列；条件限该 F16 累加读回模型。',22:'从 F32 动态压成 F16x2 再做指数的转换成本可能盖过发射节省，直接得到 F16 输入时条件不同。',23:'F16x2 的 EX2 报 0.52 warp-inst/cyc/SM，元素速率约 33/SM/cyc，接近标量。',24:'直接从 BF16 套用 SW128 描述符到该 FP8 形状的六种尝试失败；同构建的 INTER 对照通过。',25:'18 warp/CTA、1 CTA/SM 的流水中额外 arrive 的边际成本约 1.4 cyc/arrive，不能代替单发延迟。',26:'报告的 896 线程构建已按 72 寄存器编译，事后提高硬件预算没有恢复编译时未分配的寄存器。',27:'报告者称普通 FP8 的 F16 D 未按元素宽度把列数减半。PR028 曾撤回，PR030 再撤回该撤回。',28:'此记录一度撤回 PR027 的列数判断，称读取错误也可能来自布局；该表内保留后续 PR030。',29:'自报普通 FP8 的 F16 累加仍用 128 列；列内格式与 PR038 等读图冲突须复核。',30:'报告者撤回 PR028，重新主张 F16 不释放列；F32 对照零错，仍属未通过 harness 的提案。',31:'普通 E4M3 的 B-MN idesc 可执行；不要把针对 block_scale 的双 K-major 限制外推。',32:'普通 E4M3 的 B-MN、LBO1024/SBO128/LT0 在该形状按 N 连续字节布置可逐项读对。',33:'无 swizzle 的四维 TensorMap 交换箱体外轴，能从行主序 FP8 直接形成所验证的 MN-major B 排列。',34:'16B 内层维度的 16KB tile 需要约 1024 次小请求，该 attention 整核慢约 20–26µs。',35:'固定总工作将 N128 改两次 N64 或四次 N32，分别需 1.50 与约 2.84 倍的 MMA 时间。',36:'在该按 M 分的 M256N128 双 CTA 里每侧仍持 N128 列，报告每 SM 的计算成本比约 1。',37:'双 CTA 的 M256 以 rank×128 加本地 warp×32+lane 定行，各侧按自身 M128 输出布局读取。',38:'另一份指称 N128 的 F16 D 仍占 128 列，所试按行映射有 16507/32768 半字错，具体布局仍有争议。',39:'148 个同工作 CTA 的生存时长随 SM 位置出现约 10% 离散，基准比较需考虑位置和波次。',40:'E4M3 的 B-MN 直读行主序 V 虽位级等价，T2944/3328/5632 的整体额外耗时约 12.5/16.5/30µs。',41:'从已同步 stream 发空 kernel 的 event 包络约 5.31µs，参数、动态 SMEM 和 grid 改动在该对照影响小。',42:'短 kernel 的热 CUDA Graph replay 在此样例约额外 2–2.5µs，dispatch 与 kernel 时间须区分。'}
TECH=['提高每次 HBM 搬运承载的有效计算，用 ridge 与实际字节核对收益。','分开搬运与独立计算并验证完成顺序和实际重叠。','整理数据相关分支或用谓词避免同一 warp 重复执行两条长路径。','在共享内存转置或归约中验证 bank 重放，再比较 padding 或 swizzle 的容量代价。','确认跨 CTA 的复用工作集及有效 L2 容量后评估驻留策略。','检查同 warp 的地址连续性、sector 使用率及有效流量。','在中间结果可留片上时合并生产和消费，按减少的往返字节计收益。','延迟受限可尝试更多独立累加器，检查寄存器增长与驻留损失。','动态分配、split-K 或 stream-K 可降低尾波，额外归约须计入。','按误差合同选窄输入或存储并单算 scale 成本，累加精度独立选择。','带宽未满且访问可并行时增加独立在途请求。','找出限制驻留的具体寄存器、SMEM 或线程槽，核对更高并行度是否遮住延迟。','打包算术可省寄存器或指令；元素吞吐增益须按具体指令、管线、精度实测。','轻量多 tile 的启动与尾部负载可用常驻 CTA 摊销。','在可重叠的时间窗口内提前发访问，检查缓存污染和距离。','以空余计算重算廉价中间量，比较节省的访存和新增加的管线压力。','缩小参与同步的线程范围或使用 warp 集合操作，维护相同可见性。','以每线程输出小块增加寄存器复用，对照 spill 和 occupancy。','令不同 tile 的载入与计算重叠，缓冲深度不能超过片上容量。','把适配的矩阵/超越运算映射到 TC/SFU，确认数据准备和专用管线利用。','按复用轴选 tile，同时检查片上容量与尾 tile 代价。','连续且自然对齐的数据用宽加载降低指令压力，按有效字节比较。','拆分生产 warp 与计算 warp，核对队列空间、驻留和握手代价。','按 SM 波宽协调 tile 和 grid，稀疏尾波可通过切分或累计工作缩短。']
def supplemental():
    rows=readtab('instruction_context')+readtab('optimization_routes')+readtab('pending')
    # All secondary keys encountered in R4 have an explicit disposition.
    rr=pool(lambda x:exact(x['atom_id']),rows)
    ordt=iter(TECH); out=[]
    for x,r in zip(rows,rr):
        i=r['id'];category=r['kind'];s=r.get('source_text',{});p=i.split('/')[0];c=r['claim'];v=r.get('value');scope=[];mat={}
        state='实取'; meth=flags(str(r.get('measured_via','')),METHOD);notes='';u=r.get('unit','');main='programming/ptx/b300-blockscaled-mma.md#'+sequence_anchor(p)
        if category=='pending':
            notes=PR[int(i.rsplit('PR',1)[-1])];m=r['pending_review'];scope=source_tags(m.get('hw_context',''))+limits(c);state='待复核自报（23 量、19 负例分计）';main=anchor(i.split('/')[0].split(':')[1]);mat={'repro_available':bool(m.get('repro')),'hw_context_available':bool(m.get('hw_context')),'related_from_report':[v for v in re.findall(r'(?:f|i|q|pr):[\w.:/%+\[\]-]+',c) if not v.endswith('/')],'record_kind':m['record_kind']}
            if i.endswith('PR003'):scope+=['产品元数据 L20D / cc 8.9；报告另称 B300 sm_103a，身份待核']
            if len(u)>100:u=u.split(':')[0][:90]+'（长 unit 的剩余条件回原键）'
        elif category=='technique':notes=next(ordt);main='programming/cuda-cpp/b300-mxfp4-gemm.md#'+sequence_anchor(i)
        elif category=='deadpath':
            state='负例实取；不计性能观测';f=p[2:];tag=c.split(' — ')[-1].split('||')[0];j0=s.get('text','')
            try:q=json.loads(j0)
            except (TypeError,ValueError):q={}
            mat={k:safe_value(z) for k,z in q.items() if re.match(r'^[UD]\d+_',k) and k not in ('U5_conc',)}
            if isinstance(q.get('U5_conc'),dict):mat['U5_conc']={k:q['U5_conc'][k] for k in ('warps_total','nthreads','mask') if k in q['U5_conc']}
            if f=='compute_units_ext':notes='编译器折叠后回边中的被测指令数不符，此结构的读数作废。' if 'SASS' in tag else '来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。'
            if f=='compute_units_ext' and ('61824 > 65536' in tag or '57408 > 65536' in tag):notes+=' 原行不等式与算术矛盾，阻塞原因待 R6 核实。'
            if f!='compute_units_ext':notes={'decompression_engine':'该驱动 batch 解压接口仅开放 DEFLATE/SNAPPY/LZ4，ANS 的旧带宽非本方法实得。','global_ld':'128 位加载须满足 16B 自然对齐，此形态没有有效搬运时间。','mmu_tlb':'接口只显出 2MB 页下约 3–4GB 的 reach 拐点，表项数、层数和相联度不可直接读。','nvlink_p2p':'指定的两张卡位于同一 NUMA 节点，缺跨 NUMA 设备对。','tcgen05_mma':'sm_103a 汇编不支持此 TCGEN i8 kind。','tma_bulk':'四级缓冲所需 262144B 超过所报 232448B 容量。' if '262144' in tag else 'TMA 的单轴 box 超过 256 元素，被编码器拒绝。','v8_align':'该具体向量宽度与指针偏移违反自然对齐，报告运行错误，无法计带宽。'}[f]
            scope=limits(c.split('||')[0]);main=anchor(f)
        elif category=='mapping':
            notes={'m:instr_dtype_preserving':'按变换标记其是否保持每元素数据格式。','m:instr_family_chain':'列语义相关的指令链、串行步数和停顿类型，属参考映射。','m:instr_kernel_level':'将整个 kernel 的机制关联到相应指令族。','m:instr_kind_family':'将算子语义归到具名指令主题。','m:instr_kind_impl':'按语义 kind 保留实现候选、输入类型、角色和引用，选择时须另核具体成本。','m:instr_opclass':'此 SASS 名的默认操作类属于软件分类。','m:instr_operand_form':'此 SASS 名的操作数或目的寄存器形式用于解释依赖。','m:technique_lever':'技术名与受影响轴、相应证据的映射。','m:wf_inline_signal':'源码语法信号供识别内联或设备端实现。','m:wf_lever_probe':'将优化动作配到具名验证探针。','m:wf_metric_calibration':'读 NCU 比率时保留具体 kernel、归一分母和所示对照。','m:wf_op_source_token':'用技术 token 识别一类源操作，只作导航。','m:wf_probe_contract':'探针合同的受测量、轴与可验证优化在结构字段中分开。','m:wf_symptom_technique':'把瓶颈症状接到可验证的候选技术。','m:wf_track_group':'按资源/传输级给调度轨分类。','m:wf_track_technique':'给特定资源瓶颈配候选优化方向。','m:wf_work_op':'该标签是软件模型可接受的操作类。'}[p]
        else:notes='代码对 SASS 操作类使用的回退周期，缺该变体实测时只留为模型参数。';state='代码默认参数实取'
        out.append({'id':i,'kind':category,'source_citation':r['citation'],'source_span':s.get('lines') or '仅正式键或引用行','confidence':r.get('confidence'),'method':meth,'selfwritten':notes,'value_or_structured_relation':safe_value(v),'unit':u,'probe_conditions':scope,'qualifier':mat,'source_numbers':num(c.split('||')[0]) if category in ('pending','deadpath') else [],'target':main,'state':state})
    write('support',out)
def derived():
    res=[]
    for row in readtab('derived_routes'):
        a=json.loads(row['argv']);r=ask(*a);p=r.get('precision','');vals={};refs=[]
        def walk(t,path):
            if isinstance(t,dict):
                for k,v in t.items():
                    if k in ('claim','read_as','note','formula','stored_formula','derivation','atoms_cited','read_as_cap','usage','read_with','see','applies_when','read_as_operands'):continue
                    walk(v,path+'/'+k)
            elif isinstance(t,list):
                for n,v in enumerate(t):walk(v,path+'/'+str(n))
            elif isinstance(t,(int,float,bool)) or t is None:vals[path]=t
            elif isinstance(t,str) and (path.endswith(('/unit','/from','/source','/confidence')) or path.startswith('/binding_resource/')):vals[path]=t
        walk(r,'');refs=[z if isinstance(z,str) else z.get('atom') for z in r.get('atoms_cited',[])]
        q=r.get('quantity','')
        txt={'peak_tflops':'整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。','pipeline_stages':'按完成时延除以可持续每次间隔，向上取整后加一个缓冲级，并与 SMEM 容量核对。','occupancy':'各算线程/warp 槽、块数上限、分配粒度后的寄存器和共享内存容量，取限制驻留的最小值。','ridge_point':'同一单位体系用运算峰除以该内存层带宽求 FLOP/byte。'}.get(q,'列出可计算的量和内存层；概览不能作一个实测点。')
        res.append({'argv':a,'quantity':q,'summary':txt,'result_and_input_pointers':vals,'input_atom_ids':refs,'cap_reductions':safe_value(r.get('reduced_to_fit_cap',{})),'has_numeric_result':any(isinstance(v,(int,float)) and not isinstance(v,bool) for k,v in vals.items() if not k.startswith(('/inputs','/args','/reduced'))),'precision':p,'state':'正式 derive 计算/参数边界；不计原机实测'})
    write('derived',res)
if __name__=='__main__':{'support':supplemental,'derived':derived}[sys.argv[1]]()
