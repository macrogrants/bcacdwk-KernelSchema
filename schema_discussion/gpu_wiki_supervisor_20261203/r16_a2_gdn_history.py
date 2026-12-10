from r16_a2_core import *
PG='programming/cute-dsl/sm120-state-and-copy-controls.md'
def run():
    files={r['path'].rsplit('/',1)[-1]:r['path'] for r in rows('r16_scope_arbiter_old_446.tsv') if '/blackwell-geforce/' in r['path']}
    old=list(rows('r16_scope_max2_old_tasks.tsv.gz'));pf=list(rows('r16_a2_profile_material.tsv.gz'));o=[];tr=[]
    stories={
    'gdn-chunk-fwd-pitfalls.md':[
    ('BF16 的 128-bit 拷贝应给每个值多少元素？','此旧例使用 16 位 BF16、128 位 cp.async，每组要 8 个元素；val_layout=(1,4) 描述 64 bit，实际会被 128 bit atom 的指针对齐检查拒绝。用 (1,8) 同时核源地址、目的地址及沿 K 的连续性。'),
    ('多行 shared 的首地址何时仍有 16 字节对齐？','以 K=128 BF16 为例，row stride=130 时一行 260 B，第二行首地址模 16 为 4。原路径改为 KQ_STRIDE=136，即 272 B、8 个元素的整数倍。padding 解决 bank 映射时还要维持每行 cp.async 的位宽。'),
    ('Q/K 归一化后哪个 rank-2 slice 才是连续的？','在 (B,H,T,K) 上固定 B/H，可留下沿 K 连续的 (T,K) 子矩阵；若原物理顺序 (B,T,H,K)，H 位于 T/K 中间，跨 T 的步长会变。选择 K0 的写出布局要对齐 K1 的实际 slice，不能只看逻辑 shape。'),
    ('编译后的 warm call 还应再次传 Constexpr 吗？','旧 CuTe DSL 将 Constexpr 绑定于 cute.compile 时，warm callable 的运行参数只保留动态张量及 Int32。仍按原未编译签名传静态实参会造成错位、异常或错误输出；先用完整参考逐元素核第一次重放。'),
    ('拆成 @cute.jit helper 能减少寄存器活期吗？','作者在 V5a、V9、V12a 三次只重排 helper 作用域，寄存器和 spill 均未改善。关键是变量最后一次使用与跨循环存活的实际 IR，而不是 Python 函数的文本边界；以同 shape 的 ptxas/NCU 或实际 ISA 核资源。'),
    ('为什么 v 外层会令 64 个值长时间留在寄存器？','v 外、t 内时 sK[t,tidx] 的 32 项和 sExpDecay[t] 的 32 项与 v 无关，旧编译器可将它们提到 v 循环外。把 t 放外层、v 放内层让本次 k/decay 只需少量临时寄存器，同时保持递归更新次序。'),
    ('高寄存器压力下增加 iterator 有什么代价？','原例已贴近 255 regs/thread，再增加长寿命 swizzle 或首版 cp.async iterator 时 spill 约增六倍。V1 将循环改为 t 外并处理 K2 融合后约 198 regs，V3 才能容纳 TiledCopy。单纯将 shared stride 从 +2 调成 +8 未必需要新的 iterator；不要把两种改动合并归因。'),
    ('合并 K1/K2 时，哪个量必须穿过 Neumann 求解？','若 acc_qS 不能保留到 Neumann solve 后，溢出走一次 global 往返，作者估约 0.23 ms，可能耗掉少一次 kernel launch 的收益。比较常驻片段所需寄存器及实际 end-to-end 时长，再决定是否融合。'),
    ('为什么只让 tidx==0 进入 TMA producer 会挂起？','在旧 CuTe 4.4.2 路径里，producer 的 elect_one 和 barrier 协议假定整 warp 走到同一点。单线程进入 acquire/copy 并不保证 warp 内选举或 expect_tx 完成。以 warp_id==0 让整个指定 warp 参与，并核 producer/consumer 的具体 group 计数。'),
    ('D-1 与 D-2 可否同时算作经过验证？','D-1 将所有 warp 都当作 producer/consumer、共用同一组 pipeline 时，旧作者实测三个测试挂住。每个 warp 的 elected lane 会改变 barrier 记账。D-2 的隔离 pipeline/buffer 仍是未测试设计；原笔记相互矛盾的“都可用”结尾不构成 GPU 验证。'),
    ('TMA 的 producer_commit 为空时由谁标记完成？','该版 PipelineTmaAsync 的真正完整通知依靠 TMA 写入 transaction barrier，并由 expect_tx 的字节数匹配；producer_commit 的空操作不会为错误的目标 barrier 补一次到达。检查相同槽、phase、字节数以及 consumer wait/release。'),
    ('工作负载短时，TMA+warp specialization 为何更慢？','小 tile 且有串行依赖时，独立 producer warp、barrier 和较少的有效 consumer 可能大于拷贝收益。作者同 shape 的 V1 cp.async P50 1.1047 ms，V4 TMA 1.7119 ms，约慢 55%，数值正确。8/16 KB 等小传输不能按大 tile 的吞吐估计。'),
    ('copy-out 的线程数若不能整除元素数会怎样？','旧 kernel 用固定迭代数将 shared 数据拷出；非整除会遗漏余数，作者报 max_err=3.234375。若所有线程在 wait 与 CTA barrier 后参与拷出，须用完整 CTA 线程数和一致的步长；否则用有界的末轮谓词。'),
    ('只用一次的 V 一定适合绕过 shared staging 吗？','V30 将 RHS 直接从 global 读，正确但 repeat-100 从 V29 的 0.6861 退为 0.7200 ms；NCU K1 从 706.40 到 743.58 µs。cp.async staging 在此可隐藏延迟并为消费布局供数。'),
    ('消掉 STS.U16 还剩哪些 shared/转换代价？','V29 repeat-100 P50 为 0.6859 ms，距作者约 0.675 ms 的 1.3×目标仍有差距；原采集另列 LDS.U16=6,291,456、LDS.64=1,572,864。后续应连同 F2FP、SHF 及共享读/打包路径一起看，不能把单类 store 为零当作终点。'),
    ('K-decay 的临时矩阵能否按代数消掉？','先确认比例因子对该轴是否能分配到小向量并在原先的精度阶段合并。作者以 V31 去掉 K-decay scratch 的 materialize/重读，K1 从 V29 的 706.40 降至 607.33 µs。真正收益来自少一次铺开/转换路径，必须检查输出与递归 state。'),
    ('为什么把 sK 改个转置视图仍喂不进正确的 fragment？','转置视图的物理装载需配套 transpose=True、num_matrices=4 的 LdMatrix8x8x16bOp，并按 A 角色 make_tiled_copy_A。仅别名重排不改变硬件读法；核原 BF16 16-bit 元素与 128-bit 传输的行地址。'),
    ('去掉状态更新里的 FFMA 就会更快吗？','把 FP32 递归状态转存 shared 再以 MMA 重写虽可少一类 FFMA，旧窗约 1.26 ms，额外桥接/转换和同步会占时间。原例保留 register-resident FP32 state，仅在 BF16 MMA 操作数桥接处用有利于 R2S/LDSM 的 shared。'),
    ('为什么选择 BV=16 而不继续扩大 V tile？','V32/pair-V 可增加复用却扩大活跃 accumulators，越过寄存器分配台阶后出现 spill。对该 shape 原作者保留 BV=16，优先移除重复 scratch，而不是把单个 CTA 的 V 列数当普适最优。'),
    ('为什么 global 连续仍可能不能用更宽的 CopyUniversalOp？','宽 store 同时要求 global 目的和源 accumulator fragment 的连续/对齐分量足够；其一不足便不能用更宽 atom。作者在当前布局保留合法 32-bit copy。'),
    ('相对快路径、相对 FLA 和 1.3×目标的分母是什么？','V29 为 0.6859 ms，作者给目标约 0.6753 ms；V31 0.6142 ms 对 FLA 0.8768 ms 的比约 1.43。先固定实际 workload、同一步数与计时边界，再区分相对初版和相对外部基线。'),
    ('为何只缓存 preprocess 会造成虚假的吞吐提升？','原合同要求每次重算 K0/K_inv/K1，另应输出并更新 final_state。V113 的约 0.531–0.533 ms 是这套合同中的计时。跳过预处理的 cache-hit 或只算输出的路径要单列，不能偿付同一道目标。'),
    ('Bx2/Bx4 仅改运行时分支能保证尾块正确吗？','原 CuTe 编译布局随 copy atom 形状而变，T=50000 的尾部路径出现 rel_err 约 1.5021e−2 起的错误。作者将 Bx2 改为专门的 launcher，只用于 T=6144 无尾；tail 或 STATE_SPLIT=True 保持已有 final_state 路径。'),
    ('cache policy 和 L2 窗口的 probe 都是正确的吗？','V121 将 K1 GLOBAL 改 STREAMING 的候选未通过最终输出；另一些窗口提示通过正确性却更慢，m/gqk/mgqk 分别 0.5737/0.5805/0.5759 ms，V113 同口径约 0.531–0.533 ms。正确性与实际收益分别判。'),
    ('计数 pass 中 K1 的 Duration 应如何换算？','V122 NCU 的 K1 565.09 µs，另一份 V113 单次 nsys 为 383.456 µs，版本与采集窗有别。152.45 MB / 565.09 µs≈269.78 GB/s；2.87 TB/s 的内层吞吐和 91.32% L2 命中率不能当作该 DRAM 分母。'),
    ('output-only TMA demo 能否替代带最终状态的 GDN 验收？','须输出完整 output 与 final_state，且同一次执行重算 K0/K_inv/K1。原 V113 对照的资源和真实条件应保留；只验证一部分输出的 TMA 试验即使编译或局部比对通过，也不满足这一合同。')],
    'gdn-decode-pitfalls.md':[
    ('SM120 能照搬 SM100 的哪一部分？','用实际 SM120 warp 级 MMA/寄存器路径检查，不能因同属 Blackwell 便假设有 SM100 的 tcgen05/TMEM 或相同 Tensor Core 调度。比较需要保留原 GPU、工具链与 dtype。'),
    ('128-bit cp.async 的对齐如何表达？','源指针必须让编译器看到 16 B 对齐，旧 MLIR 将仅 32-bit 对齐的源拒绝。先检查真实地址、stride 和分片对齐，再声明正确的 assumed_align，不用声明掩盖实际错位。'),
    ('传 64-bit 宽能绕过 GLOBAL 路径的限制吗？','该原子/缓存模式的 verifier 对 cp_size 只接收 128 bit，改成 64 仍会被拒。更换 cache/op 路径或合法包装，须独立核其支持宽度。'),
    ('cache modifier 与 L1 eviction priority 可以随意叠加吗？','该版 nvvm.load.ext 禁止同时给 load_cache_modifier 与 eviction priority。对独立的 cache 试验每次只改一个可接受选项，并保持输入与时钟。'),
    ('为什么直接实例化 CopyOp 会失败？','cpasync.CopyOp 是抽象类，_make_trait 未实现；应该选择描述实际方向和传输语义的具体 op。构造 trait、生成 PTX 与 GPU 执行是不同证据。'),
    ('把 K 维拆给多个 warp 为什么没有缩短时间？','原跨 warp shared 归约要写中间量、同步再读。旧窗多 warp 409 µs，比单 warp 395 µs 略慢；更多 warp/CTA 也会消耗驻留预算。'),
    ('流式状态更新的 L1 命中越高越好吗？','原 T=1 窗见 L1 hit 81%、memory throughput 411 GB/s、L2 接近 96% 而 DRAM 约 34%。复用的 scale/状态与流式大数组应拆开看；单个总命中率不保证访存接近 HBM 上限。'),
    ('手工设置 mbarrier 后 kernel 不返回，能否据此否定 TMA？','旧作者的手工 TMA gate 超过 30 分钟被终止。逐槽核 init/expect_tx/phase、实际活动 warp 与发出 TMA 的线程，再用可复验的小输入验证；原挂起说明该配置未完成，不能推广成设备不支持 TMA。'),
    ('如何从 DSL 值拿到 MLIR 层对象？','旧版 extract/get_value 路径要求 raw_value 的底层 ir.Value；把高层 value 直接送入引发 isinstance 断言。先检查用的是 DSL 数值还是底层 SSA。'),
    ('vector extract 缺哪个位置参数？','该版 get_value/extract 还要分别传 coord 与 component，对应动态位置从调用接口单列；少传会给 missing dynamic_position 的 TypeError。'),
    ('把每 CTA 的 BV 加倍，哪些计数反向变化？','作者在 V13 的约 87.7% Max BW 后将 BV 从 8 改 16，Max BW 约 87.24%、wall 相近，L1 hit 33%→53%。同卡峰值百分比、缓存复用和 wall 需要逐项核。'),
    ('recast_tensor 接收的是哪类 dtype？','该原入口接 Numeric 元素类型；传 MLIR vector<4xf32> 触发 TypeError。要以合适的标量 dtype 与布局表达向量访问，并验证实际编译的访存形态。')],
    'sm120-moe-data-prep-pitfalls.md':[
    ('warp 内合并 atomicAdd 为何没改善 histogram？','原 256 项 shared counter 的热点冲突可能跨 warp，__match_any_sync 只聚合同一 warp 内等键。V7→V8 的冲突 wavefront 比 68.52%→68.57%，MIO/ShortScoreboard 约 51%，wall 反慢 24.5%。区分每 warp 重复值与跨 warp bank 竞争。'),
    ('排序 6144 个以上键为什么会慢于未完全合并的 scatter？','原 V10 使 a_map 不合并比例 68%→61%，但绝对 sector 反升且排序指令数约 5.8 倍，端到端慢 41.5%。报告正确性/排序工作量与原 scatter 约 11.4 µs，不能只以百分比下降判断收益。'),
    ('消掉 histogram 的 barrier 为何还能让整体退化？','旧 V11-A 中 Warp Cyc/Issued Inst 44.11→25.12（约 −43%），但 occupancy 64%→21%，隐藏 long scoreboard 的能力下降，wall 慢 25.1%。V9 四路复制仅约 5 KB shared，在 T=6144 的 graph 窗约 24.61 µs，V7 约 24.62 µs。'),
    ('哪些规则是架构上限，哪些是实际收益？','每条 NCU Est. Speedup 假设其他代价不变；多种 stall 各达约 30% 时需联合看绝对 workload、寄存器、shared、原/候选 CTA 和独立 wall。V8/V10/V11-A 的三项失败与 V9 的资源受控试验保留各自输入、计数和版本，不能把建议的局部上限相加。')]}
    for name,pairs in stories.items():
        p=files[name];b,ss=original('@old',OLD,p);ns=[i for i,s in enumerate(ss,1) if re.match(r'^##\s+\d+\.',s)];assert len(ns)==len(pairs),(name,len(ns),len(pairs))
        self_intro='原项目是 SM120 的 GDN 或 MoE 算子。数据按旧作者所列卡、编译分支和输入保留。局部源码、静态资源、正确性和实机墙钟是不同证据。'
        text='';regions=[]
        for j,((title,ans),pos) in enumerate(zip(pairs,ns)):
            hi=(ns[j+1]-1 if j+1<len(ns) else next((k for k,l in enumerate(ss,1) if k>pos and re.match(r'^## (?:Quick|Related|Reference)',l,re.I)),len(ss)+1)-1)
            lab='old-'+tag(Path(name).stem)+'-'+str(j+1)
            text+='\n\n<a id="'+lab+'"></a>\n\n**'+title+'**  '+ans+' [该试验及原条件]('+ref('@old',OLD,p,pos,hi)+')'
            regions.append((pos,hi,PG+'#'+lab,title))
        wiki_section(PG,'source-'+tag(Path(name).stem),('SM120 chunk GDN：拷贝、状态与版本窗' if name.startswith('gdn-chunk') else 'SM120 decode GDN：类型、归约与缓存' if name.startswith('gdn-decode') else 'SM120 MoE 准备：原子、排序与同步的代价'),self_intro+text)
        for typ,items in [('old',old),('profile',pf)]:
            for row in items:
                if row['path']!=p:continue
                a=int(row['start'] if typ=='old' else row['first']);e=int(row['end'] if typ=='old' else row['last'])
                match=[x for x in regions if x[0]<=a and e<=x[1]]
                if not match:continue
                _,_,ad,title=match[0]
                if typ=='old':o.append((row['r13_id'],p,b,a,e,row['source_sha256'],READ,ad,title,ref('@old',OLD,p,a,e)))
                else:tr.append((row['table'],row['physical'],row['old_id'],p,b,a,e,row['sha256'],READ,ad,title))
    save('r16_a2_old_gdn.tsv.gz','r13_line path blob lo hi sha256 status primary reason source_url',o);save('r16_a2_profile_gdn.tsv.gz','table physical old_id path blob lo hi sha256 status primary reason',tr);print(len(o),len(tr))
if __name__=='__main__':run()
