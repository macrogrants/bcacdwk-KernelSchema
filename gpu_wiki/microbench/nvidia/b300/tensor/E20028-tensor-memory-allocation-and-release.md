# E20028 TMEM 列的分配、归还与 relinquish

TMEM 以列为单位。某稳态测试中单 CTA alloc/dealloc 分别为 298/235 cyc，冷申请约 351 cyc，双 CTA 稳态申请为 343 cyc。资源紧张时释放唤醒另计 ns；group 2 的申请与释放要求双方相应的完整 warp 参与。

**列数、CTA group 与分配权限何时决定延迟、拒绝或唤醒？**

<a id="two-cta-lifetime"></a>

## 2-CTA 分配、释放与 N 拆分

在一项 group::2 试验中仅 leader CTA 发 alloc，程序能正常运行、退出码为 0；释放的 bookkeeping 仍要求两个 CTA 各发对应 dealloc。只在另一 CTA relinquish 可能在退出时报告 TMEM 未全部释放。保存分配、MMA、释放与退出的各自条件，才能定位生命周期错误。

固定每 SM 工作量的另一 GEMM 对照在 4096³ 得 cluster2/单 CTA = 355/539 TFLOP/s。该配置由一个 CTA 持有全 N 累加器；TMEM 吃满会限制驻留。分别让两 CTA 各持 N64，对应 cluster-N=128，指令描述符 n_dim 编码为 16。这个 N-split 在受 TMEM 限制的配置能从 1 到 2 blocks/SM。355/539 属先前那种实现的整核计时，不能作为双 CTA 分配或正确拆 N 的固定耗时。

<a id="columns"></a>

## arch_res 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 容量 / TMEM cols | col 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| 容量 / TMEM / legal sizes | [32, 64, 128, 256, 512] 未确定，代码/跨架构表 |
| tmem col bytes | 512 B/col derived / 程序/模型引用，代码/跨架构表 |
| 启动阶段 / tmem alloc cyc | 298 实测 |
| 容量 / TMEM / total | 512 未确定，代码/跨架构表 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 容量 / TMEM / alloc cost cyc | 298 cyc 实测 | — |
| 容量 / TMEM / alloc cost cyc cta group2 | 343 cyc 实测 | — |
| 容量 / TMEM / budget scope | per_sm 实测 | — |
| 容量 / TMEM / dealloc cost cyc | 206 cyc 实测 | — |
| 容量 / TMEM / dealloc mandatory | True 实测 | — |
| capacity.tmem.legal_sizes · /value/0 · 容量 / TMEM / legal sizes | 32 col 实测 | — |
| capacity.tmem.legal_sizes · /value/1 · 容量 / TMEM / legal sizes | 64 col 实测 | — |
| capacity.tmem.legal_sizes · /value/2 · 容量 / TMEM / legal sizes | 128 col 实测 | — |
| capacity.tmem.legal_sizes · /value/3 · 容量 / TMEM / legal sizes | 256 col 实测 | — |
| capacity.tmem.legal_sizes · /value/4 · 容量 / TMEM / legal sizes | 512 col 实测 | — |
| 容量 / TMEM / port scope | per_subpartition_bound_to_warp_id 实测 | gpu=[GPU2]，workload=[nrep=4000, warp 共同原点, grid=1]，并发访存与资源占用对照 |
| 容量 / TMEM / relinquish cost cyc | 31 cyc 实测 | — |
| 容量 / TMEM / total | 512 col/SM 实测 | dimensions=[256KB] |

<a id="tcgen05-alloc-variants"></a>

## tcgen05 alloc · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.alloc` | 作者未给 | latency=298 cyc [cyc] / dealloc-wakeup=992 ns [ns] / 作者判读 legal-nCols=32-512 [columns] |
| `tcgen05.alloc.cta_group::2` | 作者未给 | latency=343 cyc [cyc] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.alloc.cta_group::2` | 实测 latency 343 cyc | 旁证 · clock64 (j4_cta2_latency) · 双 CTA 稳态分配 343 cyc，比单 CTA 高 45 cyc |
| `tcgen05.alloc` | 实测 latency 298 cyc（初次冷态），实测 dealloc-wakeup 992 ns，作者判读 legal-nCols 32-512 columns | 旁证 · clock64 (e12b) · 第一次冷申请约 351 cyc，与列数关系弱 · clock64 (e12b) · 稳态 alloc/dealloc 各 298/235 cyc，首用多约 53 · 旁证 · compile/run · 单次最大 512 列，544 不合法 · run+timeout (e3) · 同一 CTA 累计 16×32 或 8×64 可行，再多一块就等待 · 旁证 · clock64 (v22) · 释放唤醒的无/有 relinquish 两路约 992/725 ns，另测交还约 57 cyc |

<a id="tcgen05-dealloc-variants"></a>

## tcgen05 dealloc · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.dealloc` | 作者未给 | latency=206 cyc [cyc] / 作者判读 mandatory=yes [verdict] / 作者判读 zeroing=cta-exit [verdict] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.dealloc` | 实测 latency 206 cyc，作者判读 mandatory yes，作者判读 zeroing cta-exit | 旁证 · clock64 (d2b, d13) · 32–512 列间释放时延基本不变，支持仅作位图记账的解释 · clock64 (d2b, d13b, d2c) · 稳态释放一组为 206/208/217 cyc（最小/均值/最大），另一组为 205，单 warp 另一构建为 224/224/228 · 旁证 · run (d7_cross_kernel) · 缺释放的错误可持续到进程结束，正常释放而省 relinquish 未出现该错误 · 旁证 · random round-trip (d20, d7b, v9) · 同 CTA 重用、CTA 退出、kernel 退出三种生命周期的清理行为应分别记录 |

<a id="tcgen05-relinquish-variants"></a>

## tcgen05 relinquish · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.relinquish_alloc_permit` | 作者未给 | throughput-gain=8 x [x] / 作者判读 latency=26-36 [cyc] / 作者判读 then-alloc=illegal [verdict] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.relinquish_alloc_permit` | 实测 throughput-gain 8 x，作者判读 latency 26-36 cyc，作者判读 then-alloc illegal | 旁证 · clock64 (R4/J1) · 交还冷态约 52 cyc，稳态 26–36，配套分配/释放各约 239/215 · clock64 (R4/J2) · 连续千次约 36 cyc/次，未见阻塞或重复扣减 · 旁证 · peak-concurrency counting (R13) · 晚交还时每 SM 仅一个并发持有者，早交还的 32/128 列对应峰 16/4 · timing (R14) · 16 块/SM、每块 200µs 的整 grid 晚/早交还分别 3.221/0.406 ms · 旁证 · negative-control (C1/R5) · 交还之后再次申请立即在运行期报错 |

<a id="tcgen05-alloc"></a>

## tcgen05 alloc：按拼法选择计量窗口

先核 CTA group、两侧参与、TMEM 列数及后续 release。 一次成功申请和整个生命周期可重复完成是不同证据。

<a id="tcgen05-alloc-operands-and-participants"></a>

## tcgen05 alloc · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| alloc 的目标是存放返回地址的 SMEM，末参数按列计，有 group1/2 形态 | 编译可接受性，compile |
| 64 项编译组合中 20 通过，合法列数 32/64/128/256/512，是否写 shared::cta 不改变结果 | 编译可接受性，compile matrix (a1_modifier_matrix) |
| 可省 shared::cta，传入地址仍必须指向共享内存 | 编译可接受性、运行返回/正确性，compile+run (e1b) |
| b32、sync、aligned 都必填 | 编译可接受性，compile |
| 分配结果以一个 u32 写入调用者指定的共享位置 | 随机输入/种子、逐元素/位对照，random round-trip (e2, e1) |
| 低 16 位表示列，高 16 位表示 lane 轴，32x32b 对该轴有对齐要求 | 随机输入/种子、逐元素/位对照，random round-trip (v8) |
| warp 的 32 个 lane 可使用同一地址，各自落到对应 TMEM 行 | 运行返回/正确性，run (e1, v8) · [32 warp, 32 lanes] |
| 混合分配 32/64/128 列得到 0/64/128，较大块按自身体量对齐 | 运行返回/正确性，run (e2) |
| 64、256 列块落在相应列边界，随机读写验证互不重叠 | 随机输入/种子、逐元素/位对照，random round-trip (v1,v2) · 完成往返 |
| 池有余量仍需约 160–192 ns 的分配包装开销 | clock64 计时，clock64 (e6) |
| 唤醒非严格 FIFO，约 35% 顺序变化，本次未见饥饿 | 运行返回/正确性，run (v21) |
| 按所试分配序列，每 SM 先找最低的满足对齐的空区，空池首块为列0 | 运行返回/正确性，run (e4) |
| 连续三个 32 列块可占 0/32/64 | 运行返回/正确性，run (e4) |
| 释放三块中间一块后，下个等宽请求复用列32 | 运行返回/正确性，run (e4) |
| 32/64 混合分配示例给出 0/64/32/128/192，能回填小空隙 | 随机输入/种子、逐元素/位对照，random round-trip (v2) · 尾端等待 |
| 全部释放后再申请 512 列从零开始，容量完全恢复 | 运行返回/正确性，run |
| 32 列的空洞可服务小块，却不足以容纳 64 列，不能指望搬移压缩 | 运行返回/正确性，run+timeout (d5_hole) |
| 其他 warp 反复分配时已有块的位置与数据保持稳定 | 随机输入/种子、逐元素/位对照，random round-trip (v19) |
| 单次最大 512 列，544 不合法 | 编译可接受性、运行返回/正确性，compile/run · [Single CTA] |
| 同 SM 驻留 CTA 共用 512 列，15 CTA 得到互异列区 | 随机输入/种子、逐元素/位对照，random round-trip (e5b) |
| 双 CTA 各有与本 SM 对应的 512 列，能同时在各自列0分配完整容量 | 随机输入/种子、逐元素/位对照，random round-trip (v29) · [two CTAs] |
| 512 列是分配测得，128 行 datapath 来自规格，按 32bit 元素推得 256KB/SM | 与规格/库对照、运行返回/正确性，run (columns) + spec (lanes) · [128 lane, 128-lane] |
| group1 可用全部 512 列，未见保留段 | 运行返回/正确性，run |
| group2 的相邻 SM 伙伴各有独立本地 TMEM 地址空间 | 运行返回/正确性，run+smid (e9) |
| 双 CTA 的分配单独测试可使用不同列数，后续双 SM MMA 兼容性未测 | 运行返回/正确性，run · [two CTAs] |
| 该组测试要求偶数 cluster launch，与 cluster_dsmem/ 的单块退化条件需并列 | 负对照，negative-control + cudaPeekAtLastError (v4d, f5_odd_cluster) |
| 本地物理读取的对照只读到本 SM 写入的 1024 项 | 随机输入/种子、逐元素/位对照，random round-trip (v26, v4) |
| 同一 kernel 混用 group1 和 group2 会被 ptxas 拒 | 编译可接受性，compile |
| 保持一致活动范围的微测可完成，编程时仍遵守 sync.aligned 的整 warp 合同 | 运行返回/正确性，run (e8) · [32-lane] |
| 在同 warp 混用不同执行掩码会卡在分配包装的同步处，插 syncwarp 未修复 | 负对照，negative-control timeout (v6, v6b) · [32-lane] |
| 八个 warp 可独立取得互异列区，同一 warp 重复申请的次数受容量及许可约束 | 随机输入/种子、逐元素/位对照，random round-trip (v7, v12) · [8 warps] |
| 分配后可以先使用再释放再交还，也可先交还许可后使用已分配区 | 随机输入/种子、逐元素/位对照，random round-trip (e10, h1) |
| 每笔分配须释放，已全部释放但不交还许可不污染随后的 kernel | 运行返回/正确性，run (e10, e10b) |
| 释放的地址和列数要与原申请精确配对，不能将 256 拆成两笔 128 | 运行返回/正确性，run (h4_split_dealloc) |
| 重复/过量释放及未完全归还产生不同运行时错误，维护逐笔配对 | 负对照，negative-control fresh-process (v28b) |
| 同 warp 能立即见到 holder，跨 warp 发布要同步，百万读中有 4 次未同步读到哨兵 | 随机输入/种子、逐元素/位对照，random round-trip w/ sentinel (v20, e7b) |
| 同 warp 的 alloc→st→ld 随机检查在四种额外同步设置均通过 | 随机输入/种子、逐元素/位对照，random round-trip (v15, h1) |
| 五个合法列数在同 harness 的申请/释放周期相同 | clock64 计时，clock64 (e12b) |
| 同 SM 的 15 个 CTA 竞争仍取得各自互异区域 | 运行返回/正确性，run (e5b, e6) |
| 分配与 TMEM load/store 并发正确，分配与 MMA 并发未检验 | 随机输入/种子、逐元素/位对照，random round-trip (v19) |
| 同 CTA 再次得到旧区时须显式初始化 | 随机输入/种子、逐元素/位对照，random round-trip (v9) |
| 跨 kernel 的本测观察为零，含 CUDA Graph，数据初始化请遵照分配生命周期 | 随机输入/种子、逐元素/位对照，random round-trip (v14, v23) · 完成往返 |
| 寄存器输入的部分非标准数会产生取整行为，调用前严格验证五个合法档位 | 运行返回/正确性，run (e11) |
| 超 512 的测试值被拒，错误报告阶段随立即/寄存器形式而异 | 编译可接受性、运行返回/正确性，compile+run (a1, e11) |
| 返回 holder 所在地址空间须为共享内存 | 运行返回/正确性，run (m5_dst_space) |
| 同一 holder 连续分配会丢失旧地址，应分别保存每笔返回值并正确释放 | 运行返回/正确性，run (e11 mode1/mode2) |
| TMEM 访问边界由调用者验证，缺少运行时诊断并不能证明地址属于该分配 | 随机输入/种子、逐元素/位对照，random round-trip (v5) · 生命周期核验 |
| 八种种子的随机读写回归及多 CTA 对照通过，分配地址不随数据种子变 | 随机输入/种子、逐元素/位对照，random round-trip multi-seed |

<a id="tcgen05-alloc-invalid-inputs"></a>

## tcgen05 alloc · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 非法常量一般编译失败，非法寄存器值一般运行失败，部分取整例外见 | 编译可接受性，compile + runtime (a1, e11) |
| 超出容量而一直不释放会持续等待，无自动检测超时 | 负对照，negative-control timeout (c6_deadlock) |
| 交还许可后再分配会使 launch 失败 | 运行返回/正确性，run (e10 T3) |
| 零列数的常量编译失败，寄存器形式运行时报告非法 | 编译可接受性、运行返回/正确性，compile+run (a1, e11) · [nCols=0] |
| 非合法二次幂列数被立即数校验或运行时校验拒绝 | 编译可接受性、运行返回/正确性，compile+run (a1, e11) |

<a id="tcgen05-alloc-machine-code"></a>

## tcgen05 alloc · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 一个 PTX alloc 会展开约 15 条指令，核心对 SM 位图做对齐查找并置位 | SASS 静态检查，SASS cuobjdump |
| 展开含 leader 选举、位图检查、睡眠重试、记账和 warp 会合 | SASS 静态检查，SASS · [one lane] |
| 启用 TCGEN 本例每 CTA 多 1024B 静态 SMEM，寄存器增 2–4 | SASS 静态检查，cuobjdump --dump-resource-usage (a2_resource_ab) |
| 返回地址以列为单位，分配 32/256 列时对应步长 32/256 | SASS 静态检查、运行返回/正确性，SASS+run (e2) |

<a id="tcgen05-alloc-dependency-latency"></a>

## tcgen05 alloc · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 编译器生成隐式 WARPSYNC.ALL，其等待条件需按 warp 解释 | SASS 静态检查，SASS |
| 同 SM 只有两块 256 列可并存，其余驻留 CTA 在池外等待，样例约 64 ms 才获释放 | SASS 静态检查、运行返回/正确性，run + SASS (e6) |
| 等待者仍占驻留资源，以 nanosleep 让其他 warp 运行 | 运行返回/正确性，run (e6) |
| 同一 CTA 累计 16×32 或 8×64 可行，再多一块就等待 | 运行返回/正确性，run+timeout (e3) · [Single CTA] |
| 不同区的并发申请/释放由原子串行记账，归还后可唤醒等待者 | 随机输入/种子、逐元素/位对照，random round-trip (v19) |
| holder 须以 4B 对齐，错误可延迟至同步时报告 | 运行返回/正确性，run (m6_dst_align) |

<a id="tcgen05-alloc-issue-rate"></a>

## tcgen05 alloc · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 释放唤醒的无/有 relinquish 两路约 992/725 ns，另测交还约 57 cyc | clock64 计时，clock64 (v22) |
| 第一次冷申请约 351 cyc，与列数关系弱 | clock64 计时，clock64 (e12b) · 初次冷态 |
| 稳态 alloc/dealloc 各 298/235 cyc，首用多约 53 | clock64 计时，clock64 (e12b) |
| 双 CTA 稳态分配 343 cyc，比单 CTA 高 45 cyc | clock64 计时，clock64 (j4_cta2_latency) |
| 1 至 16 warp 并发由 304 到 381 cyc，申请加释放约 533 cyc，换算基于约 1.8GHz | clock64 计时，clock64 (e12c) |

<a id="tcgen05-dealloc"></a>

## tcgen05 dealloc：按拼法选择计量窗口

按实际 allocation 的 group 和所有者配对释放，再验证后继申请，独立的 relinquish 有自己的作用。

<a id="tcgen05-dealloc-operands-and-participants"></a>

## tcgen05 dealloc · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 释放接收 TMEM 列地址和列数，不接受用于 alloc 返回槽的 shared::cta | 编译可接受性，compile |
| group1/2 的 32 项汇编矩阵有 10 通过，各为 32–512 的五档二次幂列数 | 编译可接受性，compile matrix (a1_compile_matrix) |
| 必须写 sync.aligned 和 b32 | 编译可接受性，compile |
| 释放操作的地址空间由 TMEM 地址决定，加 shared::cta 会被拒 | 编译可接受性，compile |
| 只支持与原申请精确匹配的地址与列数，多笔独立申请可任意顺序释放 | 运行返回/正确性，run (d5_matching, d5b_isolate) |
| 不能只释放原块前半或后半 | 运行返回/正确性，run (d5) |
| 给块内偏移的地址不能匹配记录的起始边界 | 运行返回/正确性，run (d5) |
| 同 warp 各 lane 提供不同释放地址不满足 aligned 要求 | 运行返回/正确性，run · [32 lanes] |
| copy 与释放的竞速/同步对照校验和相同，限该组时序 | 随机输入/种子，random raced-vs-synced (d19_dealloc_vs_cp) · [32-lane] · 完成往返 |
| 同 CTA 回收再用须重新初始化内容 | 随机输入/种子、逐元素/位对照，random round-trip (v9 sibling) |
| 32–512 列间释放时延基本不变，支持仅作位图记账的解释 | clock64 计时，clock64 (d2b, d13) |
| 跨 kernel 的观测为新区域全零，不能代替调用者初始化 | 随机输入/种子、逐元素/位对照，random round-trip (d7b_data_persistence) |
| 同 SM 在不同 CTA 生命周期中观察到初值清零 | 随机输入/种子、逐元素/位对照，random round-trip + smid handshake (d20_cross_cta_leak) · 完成往返 |
| 同 CTA 重用、CTA 退出、kernel 退出三种生命周期的清理行为应分别记录 | 随机输入/种子、逐元素/位对照，random round-trip (d20, d7b, v9) · 完成往返 |
| 立即同宽再分配会优先复用刚释放的起始列 | 运行返回/正确性，run (d12) |
| 释放中间块后适配的小申请回填，邻区数据保持，过大的块不能塞入小洞 | 随机输入/种子、逐元素/位对照，random round-trip (d12b, 3 seed) · 完成往返 |
| 同笔分配不允许重复释放 | 运行返回/正确性，run (d6_misuse, d5b) |
| 彼此独立的分配可以颠倒释放顺序 | 运行返回/正确性，run (d11 MODE3/4) |
| group1 由本 CTA 释放其本地列区 | 运行返回/正确性，run |
| 128/64 列的非对称申请及对应释放在两侧独立测试都正确 | 随机输入/种子、逐元素/位对照，random round-trip (d22, ) · [two CTAs] · 完成往返 |
| 两 CTA 的释放错开约 9.1 亿周期与同时释放都完成 | 随机输入/种子、逐元素/位对照，random round-trip (d9 MODE0/1, d9b) · [two CTAs] |
| 相邻 SM 的两个 CTA 均可从本地列0起用，地址值相同不表示存储共享 | 运行返回/正确性，run+smid (d9_smid_probe) |
| group1 alloc 配 group2 dealloc 在同 kernel 被拒 | 编译可接受性，compile |
| 完整 32 lane 执行同一释放的测例通过 | 运行返回/正确性，run (g2_lane_skip MODE0) · [32 lanes] |
| 在同一 warp 分歧执行释放会卡住，显式 syncwarp 的尝试也未修复 | 负对照，negative-control timeout (g2_lane_skip, exit=143) |
| 供应库所用的经 CTA 同步再由选举 lane 执行的完整范式在特定 harness 通过，不能删去前置条件 | 运行返回/正确性，run (d18) · [32-lane] |
| 可在两笔独立释放之间交还许可，第二笔释放仍正常 | 随机输入/种子、逐元素/位对照，random round-trip (d21 MODE0/1/2) · 完成往返 |
| 未配对释放是否报告错误与编译器是否消除该路径有关，必须按所有权追踪配对 | 运行返回/正确性，run (d11 MODE0/MODE1) |
| 缺释放的错误可持续到进程结束，正常释放而省 relinquish 未出现该错误 | 运行返回/正确性，run (d7_cross_kernel) |
| 释放后不可再读写该区域，硬件未保证用后释放得到诊断 | 随机输入/种子、逐元素/位对照，random round-trip (d23_write_after_dealloc) · 生命周期核验 |
| 悬空引用在未同步的异步操作下可能导致无响应，应在释放前完成并停止引用 | 运行返回/正确性，run (d18, d23) · 生命周期核验 |
| 不同块的申请与释放可同时前进，释放还会唤醒等资源的 warp | 运行返回/正确性，run (v19 sibling) |
| 零列在常量或运行期均不合法 | 编译可接受性、运行返回/正确性，compile+run (a1, d10b) · [nCols=0] |
| 一些非标准寄存器列数会取整，必须在调用方仅传五个合法档 | 运行返回/正确性，run (d10b) |
| 释放地址必须来自仍存活的本地分配，错误地址可能缺乏诊断 | 运行返回/正确性，run (d6_d) · 生命周期核验 |
| 多种种子的分配/释放回归结果一致，八 CTA 的周期统计重复为 206/207/214 | 随机输入/种子、逐元素/位对照，random round-trip multi-seed · [8 CTAs] · 完成往返 |

<a id="tcgen05-dealloc-invalid-inputs"></a>

## tcgen05 dealloc · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 非法立即数和寄存器值分别在汇编或执行时暴露，取整例外见 | 编译可接受性、运行返回/正确性，compile+run (d10b) |
| 该 launch 合同为偶数 cluster，普通启动的测例失败 | 负对照，negative-control (alloc sibling F.5) |
| 多个 warp 同时操作同一释放的实验可通过，与单线程顺序重复释放的失败分开 | 随机输入/种子、逐元素/位对照，random round-trip (d8b, d8c) · [16 warps] · 完成往返 |
| 已获取区可在交还许可前后释放，交还只限制后续申请 | 随机输入/种子、逐元素/位对照，random round-trip (d14 MODE0/3) |
| 交还许可后申请会失败 | 运行返回/正确性，run (d14 MODE1/2) |
| 受测 96/288 等非合法粒度或 1024 超界会被编译或执行检查拒绝 | 编译可接受性、运行返回/正确性，compile+run (a1, d10b) |

<a id="tcgen05-dealloc-machine-code"></a>

## tcgen05 dealloc · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 核心 UTCATOMSWS.AND 一次清理分配位图，外围有软件包装 | SASS 静态检查，SASS |
| 包装计算 32 列块数并核对宽度与边界两类位图，最后更新池记账 | SASS 静态检查，SASS |
| 仅含释放而无分配的微型 kernel 会被 ptxas 特化，不能检验完整释放合同 | SASS 静态检查，SASS |
| 双 CTA 的申请有 2CTA 专用操作，而释放核心仍为每 CTA 的普通位图清除 | SASS 静态检查，SASS |
| 地址单位为列，释放只读一字的 TMEM 地址 | SASS 静态检查、运行返回/正确性，SASS+run |

<a id="tcgen05-dealloc-dependency-latency"></a>

## tcgen05 dealloc · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 约十余条 SASS，包装无睡眠重试或异步完成等待 | SASS 静态检查，SASS |
| 多档 STTM 数和等待设置的受控顺序测试均正确，不能当作 release 的 drain 保证 | 随机输入/种子、逐元素/位对照，random round-trip (d4) · [single-warp] |
| 在途 MMA 的无保护时序有时碰巧正确，释放前须先完成，本组还出现等待不返回 | 运行前后计时、随机输入/种子、逐元素/位对照，random round-trip + timing (d18_dealloc_vs_mma) · [m64n128k16, 32-lane] · 完成往返 |
| dealloc 的包装不等待在途工作，用户显式放在之前的同步须分开计时 | SASS 静态检查、运行返回/正确性，SASS+run |

<a id="tcgen05-dealloc-issue-rate"></a>

## tcgen05 dealloc · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| MMA 链从 157 增至 4189 cyc，而 dealloc 仍约 130–168 cyc，证明它不排空 MMA | clock64 计时、运行前后计时，differential clock64 timing (d24_mma_dealloc_timing) · 完成往返 |
| 稳态释放一组为 206/208/217 cyc（最小/均值/最大），另一组为 205，单 warp 另一构建为 224/224/228 | clock64 计时，clock64 (d2b, d13b, d2c) · [1-warp] |
| group1 与 group2 释放核心相同，未见类似分配额外 45 cyc 的开销 | SASS 静态检查、clock64 计时，SASS+clock64 |
| 首次约 198 cyc，热态约 223，跨运行落在 198–231 | clock64 计时，clock64 (d13c) · 初次冷态 |
| 同 SM 八 warp 多约 3 cyc，十六 warp 的竞争多约 17–22 | clock64 计时，clock64 (d2c) · [8 warps, 16 warps] |
| 不同 SM 的 1–8 CTA 比较给 206/207/214 cyc，未见跨 SM 竞争 | clock64 计时，clock64 (d2d) · [8 CTA] |

<a id="tcgen05-relinquish"></a>

## tcgen05 relinquish：按拼法选择计量窗口

核 release permit 的参与要求及后继申请，回收 TMEM allocation 需检查单独的释放步骤。

<a id="tcgen05-relinquish-operands-and-participants"></a>

## tcgen05 relinquish · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 交还许可只接受 group1/2，无地址或列数操作数 | 编译可接受性，compile |
| sync、aligned、cta_group 都必须存在 | 编译可接受性，compile |
| group0/3、额外地址空间或宽度被拒，修饰顺序可交换 | 编译可接受性，compile |
| 五种种子在写、交还、读、释放后零错，已取得 TMEM 内容保留 | 随机输入/种子、逐元素/位对照，random round-trip (R0) |
| 交还之后再次申请立即在运行期报错 | 负对照，negative-control (C1/R5) |
| 连续三次或五次交还都正常 | 运行返回/正确性，run (C3) |
| 即便从未分配，先交还也会关闭本 CTA 之后申请的可能 | 运行返回/正确性，run (C4) |
| 从不使用 TMEM 的普通 kernel 不要求交还许可 | 运行返回/正确性，run (C5) |
| 先交还后使用释放、先使用释放再交还两种顺序均通过 | 随机输入/种子、逐元素/位对照，random round-trip (D1/D2) |
| 交还后仍可释放已经持有的列 | 运行返回/正确性，run (D3) |
| 交还不是释放，仍持未释放区退出会报未完全归还 | 运行返回/正确性，run (R11) |
| 交还后已取得区上 MMA、读写、释放继续正常，三种种子的 BF16 GEMM 通过 | 随机输入/种子、逐元素/位对照，random round-trip (I1/R9) · 完成往返 |
| 交还与 CTA 同步的相关位置可在本例互换 | 随机输入/种子、逐元素/位对照，random round-trip (I4) |
| 含 TCGEN fence、commit、wait 的正确链允许先交还再执行已有区上的操作 | 随机输入/种子、逐元素/位对照，random round-trip (I5) · 完成往返 |
| 占满列后只交还许可并不增加空闲列，148 个申请者仍等至释放，平均约 2ms | peak-concurrency + prober election (原件复核) |
| 129/129 个申请者在持有者交还后进入，物理列则待释放 | GAP isolation (R13b) |
| 后来 CTA 需同时满足许可可用和所需列区可用 | 运行返回/正确性，run (G3) |
| 晚交还时每 SM 仅一个并发持有者，早交还的 32/128 列对应峰 16/4 | peak-concurrency counting (R13) |
| 16 块/SM、每块 200µs 的整 grid 晚/早交还分别 3.221/0.406 ms | 运行前后计时，timing (R14) · [SM × 200] |
| 早交还允许下一批 CTA 先申请，整 grid 对照约快 8 倍 | 运行前后计时，timing (J4/R14) |
| 若该 kernel 完整释放，省交还后下一 kernel 的申请仍正常 | 运行返回/正确性，run (R16) |
| grid 结束的探针结果支持许可和位图状态重置 | 运行返回/正确性，run () |
| 连续 200 个省交还但正确释放的 kernel 未出现容量下降 | 运行返回/正确性，run (R17) |
| 漏掉 dealloc 的错误可持续影响后续 launch，与单纯省略交还不同 | 运行返回/正确性，run (R15) |
| 该 B300/CUDA13.2 的故障上下文在本进程内 reset 未恢复，新的进程可用 | 负对照，negative-control (/H5b) |
| 许可从发生申请后持有，到交还或 CTA 退出结束，主要影响 kernel 内调度 | 运行返回/正确性，run (B.2) |
| 某一 warp 交还使同 CTA 所有其他 warp 也不能再申请 | 运行返回/正确性，run (F4/R20a) · [one warp] |
| 同 CTA 的多个 warp 共用许可，可同时尝试分配互异区域 | 运行返回/正确性，run (R20b) |
| 八个 warp 重复交还的四种种子回归均正确 | 随机输入/种子、逐元素/位对照，random round-trip (F3/R19) · [8-warp] |
| sync.aligned 要求 warp 中参与线程一致执行 | 运行返回/正确性，run (F1) · [32 lanes] |
| 分歧交还属未定义，直接退出可能不报错，随后重收敛再分配的测例可挂起 | 负对照，negative-control timeout (F2) · [single lane] |
| group1 的交还只改变本 CTA 的许可 | 运行返回/正确性，run (E1) |
| group2 只一边或均不交还可结束，双方各自释放义务另计 | 运行返回/正确性，run (E2/E5) · [one CTA] |
| 双 CTA 交还相差 1ms 的样例数据正确 | 随机输入/种子、逐元素/位对照，random round-trip (E6) · [two CTAs] |
| 双 CTA 只一侧结束后，不应再以原 peer 对申请新 group2 区域 | 负对照，negative-control (E7/R22) · [one CTA] |
| 提前交还本身可执行，但阻断之后所有分配 | 运行返回/正确性，run (R7) |
| 已真实退出的 lane 与稍后重收敛的分歧 lane 行为不同，遵守完整 warp 的 aligned 要求 | 运行返回/正确性，run (R27) |
| NCU 2026.1 枚举到 11 个相关指标，交还单独的 tensor 字节和管线计数为零，分配/释放对照为 20.71MB | NCU 计数器，ncu (R29) |
| 已处于漏释放错误的上下文多次 reset 仍未恢复，此恢复结论限该平台实测 | 负对照，negative-control (H5b) |

<a id="tcgen05-relinquish-machine-code"></a>

## tcgen05 relinquish · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 从选举 lane 更新池计数并设置本 CTA 的交还标志，无位图分配或重试循环 | SASS 静态检查，SASS (sass_dumps) |
| 隔离探针把虚拟配额交还与物理列位图区分，不同包装归因需与 核对 | SASS 静态检查，SASS isolation (R2, R30) |
| 两种 group 的交还 SASS 相同，各自只改本 CTA 的许可 | SASS 静态检查，SASS |
| 独立包装约八条 SASS，未插 warp barrier，仍须符合收敛合同 | SASS 静态检查，SASS |
| 仅交还的 kernel 为 4 寄存器、静态 SMEM 0，带分配的对照为 1028B | SASS 静态检查，cuobjdump --dump-resource-usage (R3) |
| 来源将同 SM 的分配许可与 512 列物理位图分开建模，交还影响前者，dealloc 处理后者 | SASS 静态检查，SASS + behavior (G) |
| 四个隔离场景中虚拟计数操作的立即数均为 0x80，与列数无关 | SASS 静态检查，SASS (R28) |
| 隔离代码只有交还会生成虚拟许可计数操作，分配/释放各自表现为找位置或清位 | SASS 静态检查，SASS isolation (R30) |

<a id="tcgen05-relinquish-dependency-latency"></a>

## tcgen05 relinquish · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 交还冷态约 52 cyc，稳态 26–36，配套分配/释放各约 239/215 | clock64 计时，clock64 (R4/J1) · 初次冷态 |

<a id="tcgen05-relinquish-issue-rate"></a>

## tcgen05 relinquish · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 连续千次约 36 cyc/次，未见阻塞或重复扣减 | clock64 计时，clock64 (R4/J2) · 背靠背 |
| 通常 kernel 仅一次，约 46 cyc，对本例总时长影响很小 | clock64 计时，clock64 (J3) |

<a id="tcgen05-relinquish-invalid-inputs"></a>

## tcgen05 relinquish · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 编译允许该顺序，运行时分配包装根据本 CTA 已交还标志拒绝 | SASS 静态检查、运行返回/正确性，SASS + run (C2) |
| 已持有多块时释放与交还可交织，交还仅限制新申请 | 运行返回/正确性，run (D4/D5) |
| 此实验的 group2 无 cluster launch 会在启动时失败，应同时读启动返回值 | 负对照，negative-control + peek (E3/L5) |
| 同一 kernel 的分配、交还混用两种 group 会在 ptxas 拒绝 | 编译可接受性，compile (E4) · [single CTA, one cta] |

<a id="allocation"></a>

## tcgen05 alloc的测法与边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 alloc | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 alloc | TMEM 始址和列数、分配包装、池竞争、释放及作用域。 [NVIDIA B300, sm_103a, CUDA 13.2.51]，[13.2, 580.105, 148 SM, 8, 1, 12345, 99999, 3735928559, 42, 777, 7777, 424242, 512 columns, 128] |
| tcgen05 alloc | alloc 直接给列，128 个 datapath 来自形状/规格，256KB/SM 不是仅凭 alloc 测得。 [128, 256KB/S, 32., 128] |
| tcgen05 alloc | 两 CTA 不同申请大小时的后续 MMA、跨侧 TMEM 和 alloc 与 MMA 的干扰在本实验未测。 [2, 2, 2, 2] |
| tcgen05 alloc | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| alloc group1 residual 183 cycles residual | alloc-only window less empty and known ptxas wrapper stall corrections，source compares groups at 32/128/512 columns includes wrapper dependencies, reference 历史 C-ALLOC for 2CTA 114 |

<a id="release"></a>

## tcgen05 dealloc的测法与边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 dealloc | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 dealloc | 列区成对释放、位图回收、在途运算与生命周期。 [NVIDIA B300, sm_103a, CUDA 13.2.51]，[13.2, 580.105, 148 SM, 512 columns, 128] |
| tcgen05 dealloc | 释放只观察到列，128 行与 256KB/SM 的含义引用规格或其它形状试验。 [128, 256KB/S] |
| tcgen05 dealloc | 进程终止后的驱动上下文回收时延未计量，和 dealloc 单指令分开。 |
| tcgen05 dealloc | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| dealloc residual over stalls 78 cycles residual | reported dealloc sub-observation in alloc-only source, per-dealloc grouping/sample count not given experimental，no subsequent launch/ownership proof |

<a id="relinquish"></a>

## tcgen05 relinquish的测法与边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 relinquish | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 relinquish | 区分交还分配许可与释放已持有的列，核对 CTA 与双 CTA 合同。 [NVIDIA B300, sm_103a, sm_103, CUDA 13.2.51, compute_103a]，[148 SM, 13.2, 580.105, 512 columns, 128] |
| tcgen05 relinquish | 0x80 在探针中保持固定，许可计数器位宽、量纲及到并发能力的硬件映射缺可读计数。 [0x80, 0x80, 1] |
| tcgen05 relinquish | 跨 B200/B300 的 TMEM 总容量和带宽需要各卡来源，交还指令只验证 B300 的 512 列上限。 [512] |
| tcgen05 relinquish | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

[双 CTA 与单 CTA 的等工作量对照](../memory/E20023-cluster-shared-memory-and-multicast.md)

[双 CTA 持 full-N 或拆分 N 时的驻留](E20003-tcgen05-mma-issue-and-completion.md)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [group 2 的释放与完成协议](../../../../programming/ptx/E80007-tensor-memory-allocation-and-completion.md#two-cta-lifecycle)
