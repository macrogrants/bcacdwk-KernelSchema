"""获准接口的实名卡资源与组件、热工况和来源关系。仅保留自写技术说明和需要的数值。"""
from urllib.parse import unquote
from r10_a_common import *
R='ATH 固定 4b36474c，仅原获准受众和查询；用自述、键与定位，不复制原文或原表。'
PG={
'gpu':'设备模型从 GPC 的执行组织、L2/HBM 的存储路径、互联及功耗管理解释同一 launch。顶层组件列表和数量记录需各自回设备或探针。',
'cluster_cga':'同一 cluster 的 CTA 共同驻留后启动，可用 DSMEM、cluster.sync 和 rank。可移植 cluster 上限 8 CTA，ATH 此机的非可移植配置到 16。用目标配置的 occupancy 检查准入。',
'dsmem_network':'mapa 将本 CTA 的共享地址映射到同 cluster 的目标 rank。文中 30–50 cycle 的来源是 Hopper，B300 该路径单独计时。',
'cluster_launch_control':'持久 CTA 可尝试取消尚未派发的 CTA 工作并查询结果，再接受下一 tile。一次请求不保证获取成功。',
'copy_engine':'DMA 路径承担 host/device 和 peer 拷贝。旧文约 775 GB/s 属特定 P2P 拷贝，选行还需核 CE/SM、方向和载荷。',
'gigathread_engine':'全局调度为 grid 分发 CTA；启动与迁移角色来自组件模型，程序指定线程块与集群形状，具体 SM 放置由硬件决定。',
'gpc':'CTA 整体驻同一 SM；cluster 以一个 GPC 为界同时准入。ATH 机报 8 GPC，SM 数落入 16/18/20；满尺寸 cluster 受最小 GPC 限制，空闲 SM 可被碎片化。其 size-16 cluster 所见 smid 跨 2–109，连续编号不足以判断归属。完整 smid→GPC 尚缺。作者 occupancy 模型对 CUDA API 校 17/17。',
'tpc':'ATH 每 TPC 模型为双 SM；smid 曾成对出现。知识页把双 CTA 配对描述为同 TPC，GPC 章仍标放置亲和是推测；硬件路由、共享哪侧以及实际增益待同机验证。',
'intra_tpc_network':'双 SM 操作数共享是 ATH TPC 模型中的路径；物理协议、带宽或周期未由该图测得。',
'sm':'SM 由四个子分区发射 warp，驻留需要寄存器、共享内存和线程等同时容纳。Moral 的逐 SM 设备字段可对照。',
'collector_buffer':'作者用 fill/use/lastuse/discard 描述 .ws 路径对 B 操作数的复用；该页未确定片上物理位置和容量。',
'decompression_engine':'ATH 汇报 nvCOMP 5.1 九种格式，ANS 数据通路约 747 GB/s。输入压缩和输出解压字节不同；文中实验标识与 B200 论文应分别引用。',
'mbarrier_hw':'mbarrier 的到达数、事务字节及 phase/parity 分别参与完成判断；TMA 生产者和等待者必须遵守同一阶段的协议。',
'smem':'矩阵共享内存描述符以 64 bit 编码基址、步长、布局版本和 swizzle。源示意的 32/64/128 B 模式须回具体类型和编码合同；共享 SRAM 池、每 SM 及每 block 限额分列。',
'subpartition':'模型把一个 SM 划为四个 issue 子分区，各有 warp 选择和寄存器路径；整 SM 与单调度器的并发和速率口径分开。',
'fp32_pipe':'FFMA、FADD 和 FMUL 走单精度运算；频率用同一加载窗口的 SM 实钟。',
'ibuffer':'作者把指令缓冲挂在子分区。队列或 fetch/decode 宽度须凭另一个参数或实验定量。',
'int_pipe':'按 opcode 查实际管线。ATH 的特定 IMAD 观察归 fmaheavy，不能用一条早期 INT/FP32 lane 比覆盖整数指令。',
'l0i_cache':'组件模型将第一级指令缓存及相关预取归子分区；代码工作集与数据缓存分开判断。',
'ldst_unit':'global/shared/constant load-store 和 atomic 对应多种后端，字节和事务必须按具体地址空间、缓存和操作分母读。',
'register_file':'设备报告 65536 个 32-bit reg/SM；作者 FFMA 三源与 FADD/FMUL 双源均约 107.8 ops/cyc/SM，只能说明该工作负载未见额外读惩罚。物理 bank / 读口数被 collector/reuse 遮蔽。',
'rf_cache':'operand-reuse 行为可作寄存器读压力的候选解释，B300 上独立物理 RF cache 仍待确认。',
'tensor_core':'idesc 用于选 MMA 形状与数据类型；NVFP4 用 E4M3 block scale、MX 用 E8M0。SS/TS 从不同路径供给 A。旧 UTC/Q/O 简写须经同版反汇编核对。旧独立 TC 时钟说法已由 H-003 更正。',
'uniform_pipe':'warp 内读取一致数值时可出现 uniform datapath；实际选择以编译目标和 SASS 为准。',
'warp_scheduler':'ready warp 能否 issue 还取决于依赖、执行管线和 barrier 等。stall/yield、读写 barrier index、wait mask、reuse 是来源的编码分类，具体位域和代际须另核。',
'tma_engine':'TMA 把 tensor map 描述的全局 tile 异步搬至共享内存，可用事务 mbarrier 等待。前史猜测直接进 TMEM 需另证。',
'tmem':'作者 TMEM 资源为 512 列、256 KB/SM。tcgen05.ld 的约 6.56 TB/s 与 TC↔TMEM 的内部读写模型 16/8 TB/s 属不同路径。M=128 与另一 layout 的 lane permutation 为模型，地址映射仍待读回。',
'gsp':'组件图把片上微控制器列入调度辅助；B300 的具体职责来自推测，缺独立验证。',
'hbm_controller':'HBM 访问经过控制器，具体 channel 地址映射及启用堆栈数在该拓扑中待核。',
'hbm_stack':'ATH 以 287 GB 报告容量，按 7680 bit×3996 MHz×2÷8 推出约 7.67 TB/s，持续读探针约 6.78 TB/s。保留观测、计算与产品额定 7.7 TB/s 三种条件。',
'l2_cache':'L2 全 GPU 可见。A100/H100 dual 对照与 B300 四分区模型按代际署名；B300 该页把四分区明标暂定。',
'l2_partition':'ATH 模型暂列四个 L2 分区、跨区惩罚估计约 150–250 cycle；归属和时钟条件须用探针确认。设备的 slice 数不等同于这四个逻辑分区。',
'l2_residency_controller':'access policy window 与 cache policy 可提高数据保留优先级；驻留受并发工作集和设备可用空间约束。',
'mmu':'地址转换由 MMU/TLB 模型承担，普通 load 与 TMA 的虚址行为应按各自访问模式量。',
'tlb':'普通地址和 TMA 地址均涉及翻译。前代 A100 的 14 组及约 2 GB 线索不直接填入 B300 容量。',
'nvlink_controller':'原作者以 18×53.125 推出单向 956.25 GB/s；原厂架构按 18×100 GB/s 双向标称。CE、peer TMA 与 LD/ST 的有效载荷和并发各异，实际吞吐各归相应格。',
'pmu':'APIs 的功率限制、采样板功耗及 DVFS 下实际 SM 时钟各有采样边界。',
'sm_clock_domain':'整数、FP32、LD/ST 等运行时钟按实际负载求得；不能用设备最大频率替持续时钟。',
'tc_clock_domain':'H-003 更正：该 ATH 测试 FMA 负载 SM 约 2.028 GHz，MMA 时 SM 约 1.902 GHz，反算有效张量约 1.894 GHz。用同载荷实钟，不能据两种数断言两个独立物理时钟。',
'xbar':'组件模型用 SM↔L2 的互连解释远近惩罚；四分区和 150–250 cycle 数依原模型/计时核实。'}
def main():
    fs=['r06_a_supp_quantity.tsv','r05_a_quantities.tsv','r05_b_quantities.tsv','r05_b_measurements.tsv','r05_b_cell_context.tsv','r05_b_components.tsv','r06_a_supp_topology.tsv','r06_a_page_sections.tsv','r06_a_quantity_notes.tsv']
    idx={}
    for f in fs:
        buckets=defaultdict(list)
        for i,r in read(f):buckets[r.get('id',r.get('atom_id',r.get('atom','')))].append((i,r))
        idx[f]=buckets
    out=[];ledger=[];formal='r06_a_routes.tsv'
    for i,r in read(formal):
        k=r['atom'];kd=r['kind'];area=r['target_page_anchor'];inside=area.startswith('hardware');qg=k.startswith(('q:arch/capacity.','q:arch/memory_system.','q:arch/capabilities.','q:l2/','q:code/arch_res.','q:arch/identity.','q:arch/chip_scale.'))
        if not (inside or qg or (kd in ('quantity','page') and r['native_topic']=='chip')):continue
        if area.endswith(('#clocks-power','#clock-power')):area=B+'power-thermal'
        sclass=('ATH 原键 '+r['confidence']);ref=gid(formal,i);loc=r['citation'];cond='原机/编译版本只取该键明示内容。';base='ATH-'+str(i-1).zfill(4);scope='ATH B300 / sm_103 系列；依原字段'
        if k.startswith('q:xarch/'):scope=k.split('/')[1]+' 目标预设或参考对照；设备身份按原键'
        sub=scope.split('；')[0]
        def add(field,v,u,ex,why,src='',state='可写',eid=None,main=''):
            ident=eid or base
            out.append(row(ident,ref+('；'+src if src else ''),loc,sub,scope,field,v,u,ex,sclass,why,area,state,main,R))
        if kd=='quantity':
            f=next((f for f in fs[:3] if idx[f].get(k) and r['main_evidence'].startswith(f)),None) or next((f for f in fs[:3] if idx[f].get(k)),None)
            if f is None:raise KeyError(k)
            for j,(ln,z) in enumerate(idx[f][k]):
                val=z.get('factual_value',z.get('value_or_semantics',z.get('value','')));u=z.get('original_unit',z.get('unit',z.get('explicit_unit','')));extra=z.get('method_conditions') or ' '.join(v for v in [z.get('source_conditions'),z.get('environment_and_method'),z.get('scope_signals'),z.get('method_signals')] if v and v not in ('{}','[]'))
                note=next((zz['使用时的技术含义'] for _,zz in idx[fs[-1]].get(k,[])),'')
                atomfield=unquote(k).split('/',1)[-1]+(' '+z['field'] if z.get('field') else '')
                fact=note or ('这是软件查表预设。先核其原板、运算类型、SS/TS、可见 SM 和时钟。' if k.startswith(('q:code/','q:xarch/')) else use(section(atomfield)))
                if 'items[' in k or 'curve[' in k:fact+=' 原数组下标按 同 atom 的 R6 条件对齐；无实名轴的点留原下标。'
                if not val or val in ('null','None'):fact+=' 该字段无单值；原数组、另测结果或父结构须各自溯源。'
                if len(val)>180 or (' ' in val and ('source' in val or len(val)>90)):val=note or '原记录为解释或复合对象，按所引原 ID/字段回读';fact=note or fact
                add(atomfield,val or '未给单标量',u,extra or cond,fact,gid(f,ln),'无单值或另列条件' if not val or val in ('null','None') else '获准自述',base+('-'+str(j+1) if j else ''))
        elif kd=='component':
            _,t=idx['r06_a_supp_topology.tsv'][k][0];node=t['subject'].split('.')[-1]
            w=t['relationship'];field=t['subject'];vid=t['target'] if w!='node' else '组件节点';fact=PG.get(node,'组件级说明；以相邻资源和指令条件界定。')
            if w!='node':fact={'contains':'模型把所列节点作为本组件的子组件。','bidi':'组件图标示可双向交互；无方向带宽结果。','controls':'模型将此处列为控制关系；触发条件另核。'}.get(w,'该关系在 ATH 拓扑模型中给出，原边名保留；速率和实现协议另核。')
            alias=t['canonical_node_or_edge'];mainid=next(('ATH-'+str(ii-1).zfill(4) for ii,rr in read(formal) if rr['atom']==alias),base) if alias!=k else base
            add(field,vid,'关系',w,fact,r['own_evidence'],'同拓扑边合并' if alias!=k else '获准自述',main=mainid)
        elif kd=='cell':
            _,z=idx['r05_b_cell_context.tsv'][k][0];pr=json.loads(z['row_provenance_fields']);c=z['conditions_by_field']
            measures=idx['r05_b_measurements.tsv'].get(k,[])
            if 'gpu_log' in k:
                env=json.loads(c).get('environment_gate',{});add('环境门禁 / '+z['family'],'clean='+str(env.get('clean','原格未给')),'布尔',c,'只用于判定该采集时段的环境可用性；芯片额定资源另有卡档。',r['main_evidence'],'原采样环境回引')
            else:
                for j,(ii,y) in enumerate(measures):
                    add(y['field'],y['value'],y['original_unit_or_field_semantics'],c+'；'+rawv(pr),'在此负载占空比和持续时间下看时钟、板功耗与温度。污染标识与重复样本保留。',gid('r05_b_measurements.tsv',ii),'获准自述',base+('-'+str(j+1) if j else ''))
                if not measures:add('聚合或条件',z['implementation_or_verdict'],'原键',c,'保留该格采集状态。',r['main_evidence'],'原采样环境回引')
        elif kd=='page':
            secs=idx['r06_a_page_sections.tsv'].get(k,[]);part=k.rsplit('/',2)[-2]
            if '/layer2_components/' in k:
                fact=PG.get(part)
                if not fact:raise KeyError(part)
                v='组件、行为与局限';why=fact
                if k.endswith('/link.md'):v='原组件图的入出边';why='绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。'
                c='内文 '+', '.join(z['start']+'–'+z['end'] for _,z in secs)
            else:
                v='文档条件／移交';c=', '.join(z['start']+'–'+z['end'] for _,z in secs)
                why={'b300-needs-reprobe.md':'列出前代参数切换到 B300 时待重测的时钟、资源或机制，前代值不作新卡观测。','cost-model-hardware-params-schema.md':'成本模型 schema 和字段定义，供参数溯源；该页不构成设备采样。','pipeline_deepening_notes.md':'流水加深设计笔记；量值需回各 probe 或同机工况。','stage1_dependency_analysis.md':'工具依赖图和 SSA 分析接口，属实现/方法；不形成板卡测量。'}.get(k.split('/')[-1], '原资料为数据或模型使用导航；synthetic 示例是校验工具的构造数据。' if '/model/' in k else '方法、探针或资料导航；原数字按关联探针键核。')
            add(k.split('/')[-1],v,'文档',c,why,r['main_evidence'],'组件说明／交叉' if '/layer2_components/' in k else '方法导航')
        ledger.append([k,kd,i,r['target_page_anchor'],base,'原硬件路由' if inside else '硬件交叉字段；计量或编程主段保留',r['main_atom'],r['own_evidence']])
    dump('ath',HEAD,out);dump('ath_routes','native_atom kind r06_line original_anchor first_evidence_id relationship original_main_atom original_evidence'.split(),ledger)
if __name__=='__main__':main()
