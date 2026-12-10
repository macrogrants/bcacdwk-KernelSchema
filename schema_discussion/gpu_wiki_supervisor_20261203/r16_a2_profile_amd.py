from r16_a2_core import *
def run():
    rows0=list(rows('r16_a2_profile_material.tsv.gz'));rs={int(x['physical']):x for x in rows0 if 'history_records' in x['table']}
    seen={};notes=[];obs=[]
    def group(ids,pg,tag,title,text,kind=READ):
        links=[]
        for i in ids:
            q=rs[i];url=ref('@old',OLD,q['path'],int(q['first']),int(q['last']));links.append('['+Path(q['path']).name+' L'+q['first']+']('+url+')')
        ad=''
        if text:ad=wiki_section(pg,tag,title,text+'\n\n'+' · '.join(dict.fromkeys(links)))
        for i in ids:assert i not in seen;seen[i]=(kind,ad,title)
    MI='hardware/amd/MI308X_hardware_datasheet.md';X='hardware/amd/MI300X_hardware_datasheet.md';CD='hardware/amd/MI355X_hardware_datasheet.md';H='profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md'
    group([5],MI,'pmc-dkdv-loads','dK/dV 同一个 dO 被读两次时怎样证明等待来自哪条路径？','旧作者对 MI308X 的 dK+dV 观察到每 wave 172 条 VMEM、约 60% 等待。一条路径协作装入 lds_dot，另一条为 dP 的 MFMA B 独立做 8 次 VMEM；每 wave 平均 5.5 轮，模型给重复读 44 次。把 dP 提到 Qᵀ 覆盖 lds_dot 之前，保留同一 B 布局从 LDS 读，作者报 7.66→6.52 ms（约 −14.9%）。复核时同时查 SQ_INSTS_VMEM、SQ_WAIT_ANY 和正确性，原计数不能独立证明因果。这里只归作者观测，不接入 FlyDSL 编程前端。')
    group([15,16,17,195],MI,'gdn-trace-window','MI308X 的 chunk GDN 怎么选可比 dispatch 窗和 V 轴并行度？','两端都从已备好 a/g_cumsum 的后半段入手；旧基线窗口合计 recompute_w_u_fwd、fwd_h 与 fwd_o，同一 rocprofv3 --kernel-trace 按匹配 dispatch duration 求和。PyTorch 只作数值参考，输入构造与前半段另列。对热形状 (8,32,128,128) 作者保留 BLOCK_DV=64；(2,8,128,128)、(8,16,128,128) 在该方案只有 16/32 CTA，而原机有 80 CU，改用 BDV32 可增加并行度。V47 后的静态 LDS/VGPR 减少不保证大 T 更快，应核各形状的 SQ_LDS_BANK_CONFLICT、VMEM/TCP 和 wait；一 CTA/CU 与递归依赖仍能限制。旧文为 2026-05-09 的作者实践，自述不再保存全版本 changelog。')
    group([49,51],MI,'lds-counter-denominators','为何 72.7% 的 LDS 指令比不等于 72.7% 的墙钟损失？','旧 V7 位压缩 mask 的 100×SQ_LDS_BANK_CONFLICT/SQ_INSTS_LDS 给 72.7%，而作者按 GPU 时间定义的派生 LDSBankConflict 仅 3.7%。改变 VT_STRIDE 或用 K_PAD=0 的 XOR 后还须看墙钟。另一窗删去 37 个 s_nop cycles，作者观测反而慢约 1.78%；四条 MFMA 链有 16–31 cycle 的 drain，替代掩码的 VALU 从 96 条增至 128 条。旁证 MfmaUtil 约 29.6%。将指令数、指令间等待和时间占比分开，不能把每个静态 NOP 都算入关键路径。')
    group([77],MI,'moe-host-scalar','为何导出 valid_blocks 会污染 MoE 的版本比较？','原 profile 路径在热循环里读取 num_valid_ids[0].item() 会引入宿主同步/传输。保留 v2 对照时把 exact valid_blocks 的诊断放在测量以外，按原路径使用已缓存或上界的 launch 策略，并逐项配平 routing、量化和各 stage 窗口。')
    group([90],MI,'rocprof-library-pair','遇到 profiler configuration period 的 SIGABRT，应核哪两套库？','该案例载入了 PyTorch 自带的 librocprofiler-sdk.so 及 register 库与系统 ROCm 的另一套组合。保留可复原的环境，对照进程实际加载的库及 ROCm/rocprofv3 版本；作者在原环境调整链接后重试。该故障发生在 profiler 初始化阶段，不能填某个 GPU kernel 的执行时长。')
    group([197,199,205],MI,'attention-output-scope','同为 MI308X attention，应先对齐哪一条输出合同？','BF16 mask+LSE 的旧记述从 V0–V7 的 50.6→71.8 TFLOP/s 延续，约 +42%。另一支明确是 D64 BF16 无 mask；作者指出早期 CK/SDPA 的无 mask 数字是 FP16，不能当该 BF16 验收基线。SageAttention 又使用量化；gfx942/80 CU 上 S=8192 与 32768 分别报 191.9 与 199.1 TFLOP/s（后者约 42.7% 原峰值），其 62–64 TFLOP/s 是另一路对照。以上原作者汇总没有在这个投影里提供可复导的报告。')
    group([219],CD,'historic-gqa-platform','CDNA4 的 GQA D256 报告使用了哪种硬件和参考？','作者章首页写 MI355X/gfx950、256 CU、8 XCD、160 KB LDS/CU、8 TB/s HBM、2.5 PFLOP/s dense BF16 Matrix，以 aiter CK 的 flash_attn_varlen_func（BlockFmhaPipelineQRKSVS）为基线。数字属于这份 2026-04-28 环境描述；它没有给此投影的独立计数器样本或工具生产版本。')
    group([211,225,239,383],X,'tools-and-observed-traces','工具说明中的版本和已观测 trace 如何分开？','MI300X/gfx942 的指令级说明写 ROCm 7.0.1、rocprofv3 1.0.0；CDNA4/gfx950 的另一份 guide 在 2026-03-28 更新，更新日期不能给另一份 trace 定版本。AMD 原通用入口使用 /opt/rocm/bin 下 rocprofv3 做应用 tracing 或计数器采集；ATT 指令解码另需对应 decoder。Hopper 工具说明只将 CUDA 12.x、SM90 及 H20/H100/H200 列为目标环境，未提供一个真实报告的生产版。')
    group([206,262,279,342,343,346,378,379,382],None,'','本选择器原段仅为索引/修订时间/社区编译来源或适用工具类别，技术义务由独立后续原节承担。','',ROLE)
    group([470,471],X,'amd-ir-isa-or-trace','导出 AMDGCN/MLIR 和启用 HSA debug agent 是否得到性能计数？','旧示意区分 AMDGCN_ENABLE_DUMP=1 的 ISA 文本与 MLIR_ENABLE_DUMP=1 的 IR；内存调试则通过 HSA_TOOLS_LIB 指向 librocm-debug-agent.so.2 并设置 HSA_ENABLE_DEBUG=1，示例构建使用 -ggdb -O0。调试构建的指令/时长不同于优化产物，这些选项也不会自行生成 rocprofv3 counter 或 ATT 报告。原版本、实际库和运行输出仍应与本机对应。')
    group([473],X,'amd-roof-tile','选 tile 时怎样同时约束算术强度和 CU 占用？','先用同一 tile 的有效工作/有效字节比对机器 ridge，再算 grid 可提供多少 CTA、每 CTA 的 LDS 与寄存器，以及可容纳的驻留数。较大 tile 可以提高复用却减少可用工作，N 边界和 stride 还会造成无效载入。算术强度不能单独决定最优 tile。')
    group([192],'programming/cuda-cpp/stream-event-and-validation.md','host-scalar-vs-shape','读取一个 GPU 标量和读取张量 shape 为何给出不同的 launch 间隔？','旧 sparse decode 作者的 12 µs 工作在 launch 前读取 num_valid.item() 增加约 60 µs 串行等待，挪到 launch 后仍见约 30 µs。作者另报约 9 倍的某整段变化；只用 12 和 60 相加除 12 得 6，无法由这两个值独立复算 9。block_table.shape[1] 是已有的宿主元数据，可据之选 max_num_pages==1 的分支；原文另报这种选择约 0.3 µs。按数据内容选路时可在设备端保留判断并让空 split 自行退出。')
    for i,r in rs.items():
        if i in seen:continue
        # Remaining complete source workflows are read by the distinct method; preserve actual command/windows with per-source options.
        if not r['path'].endswith(('optimization-guide.md','pattern_overview.md','roofline-analysis-methodology.md')):continue
        vals=r['original'];s=' '.join(vals.split());loc=r['path'].split('/docs/')[1].split('/');is_nv=loc[0]=='nvidia';pg=H if is_nv else MI if 'mi308x' in r['path'] else CD if 'cdna4' in r['path'] else X
        keys=re.findall(r'(?<![A-Za-z0-9_])(?:rocprofv3|ncu|nsys|rocprof|SQ_[A-Z0-9_]+|TCC_[A-Z0-9_]+|smsp__[A-Za-z_0-9.]+|sm__[A-Za-z_0-9.]+|l1tex__[A-Za-z_0-9.]+|dram__[A-Za-z_0-9.]+|--[\w-]+)(?![A-Za-z0-9_])',s)
        hd=r['heading'].lower()
        if 'workflow' in hd or 'validation and' in hd:
            body='旧指南按总工作量/最小读写字节先做 roofline，再从原 trace 的单个 kernel 或 ISA 段检查地址、等待和占用，最后在固定 shape/精度下做参考数值与计时回归。compute_utilization 的模型只给上界，表内的 profiling 脚本/CLI 是步骤，不能替代运行产物。'
        elif 'instruction-level' in hd:
            body='先从 trace 中按设备与 dispatch/launch 确定单一 kernel，取该范围的指令位置、stall 分类及对应资源。原指南的命令是采集方法；相同源码行可映到多条 ISA，HIT、LATENCY、STALL 和 stall 原因必须保留各自分母。没有报告或指令序列时只能按操作类型提出下一次采集。'
        elif 'roofline' in hd or 'utilization' in hd or 'bottleneck' in hd or 'performance upper bound' in hd:
            body='先固定输入规模与原精度，以算法有效 FLOP/字节计算算术强度，与同卡峰值算力/带宽之比比较；再看并行工作块相对实际 CU/SM 数、每组共享/LDS 与寄存器、是否只剩下填不满一波的工作量。上下界是推导，不能用单个指令计数断定整卡饱和。重复实验应对齐同一计时边界。'
        else:continue
        body+=' 固定原节为 '+r['heading']+'。'
        if keys:body+=' 其具名工具、选项或计数包括 '+', '.join(dict.fromkeys(keys))+'。'
        group([i],pg,'archived-method-'+str(i),r['heading']+' 的原测法适用于什么范围？',body)
    # Scope of a migrated record selector, not a blanket close of every technical statement in its Markdown chapter.
    for i,(st,ad,why) in seen.items():
        q=rs[i];notes.append((q['table'],i,q['old_id'],q['path'],q['blob'],q['first'],q['last'],q['sha256'],st,ad,why))
        if not ad:continue
        for r in rows0:
            if 'history_sections' in r['table'] and r['path']==q['path'] and int(q['first'])<=int(r['first'])<=int(r['last'])<=int(q['last']):
                # Exact narrow intersections are recorded for secondary semantic inspection; the record-axis treatment alone is not a section sign-off.
                obs.append((r['table'],r['physical'],r['old_id'],r['path'],r['first'],r['last'],i,ad))
    save('r16_a2_profile_record_methods.tsv','table physical old_id path blob lo hi sha256 status primary reason',notes)
    save('r16_a2_profile_method_sections.tsv','table physical old_id path lo hi record_index candidate_primary',obs)
    print('record selectors',len(notes),'branches needing explicit review',sorted(set(rs)-set(seen)),'related sections',len(obs))
if __name__=='__main__':run()
