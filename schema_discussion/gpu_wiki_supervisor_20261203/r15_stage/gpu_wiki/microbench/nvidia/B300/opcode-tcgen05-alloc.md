# tcgen05 alloc：按拼法选择计量窗口

先核 CTA group、两侧参与、TMEM 列数及后续 release。一次成功申请和整个生命周期可重复完成是不同证据。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#tcgen05-alloc) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 alloc：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-ccc864d7f1cd"></a>`tcgen05.alloc.cta_group::2` | 实测 latency 343 cyc | 原变体未单列测法 · 独立试验 f:tcgen05_alloc/M055 · clock64 (j4_cta2_latency) · 双 CTA 稳态分配 343 cyc，比单 CTA 高 45 cyc | `get i:tcgen05.alloc.cta_group::2/merged` · sync_async.csv:34 |
| <a id="v-b90e09926184"></a>`tcgen05.alloc` | 实测 latency 298 cyc（初次冷态）；实测 dealloc-wakeup 992 ns；判词 legal-nCols 32-512 columns | 原变体未单列测法 · 独立试验 f:tcgen05_alloc/M052 · clock64 (e12b) · 第一次冷申请约 351 cyc，与列数关系弱 · f:tcgen05_alloc/M053 · clock64 (e12b) · 稳态 alloc/dealloc 各 298/235 cyc，首用多约 53 · 原变体未单列测法 · 独立试验 f:tcgen05_alloc/M029 · compile/run · 单次最大 512 列，544 不合法 · f:tcgen05_alloc/M030 · run+timeout (e3) · 同一 CTA 累计 16×32 或 8×64 可行，再多一块就等待 · 原变体未单列测法 · 独立试验 f:tcgen05_alloc/M019 · clock64 (v22) · 释放唤醒的无/有 relinquish 两路约 992/725 ns，另测交还约 57 cyc | `get i:tcgen05.alloc/merged` · sync_async.csv:32、sync_async.csv:33、sync_async.csv:35 |

## tcgen05 alloc 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-fc7dcf568752"></a>alloc 的目标是存放返回地址的 SMEM，末参数按列计，有 group1/2 形态 | 编译可接受性；compile | `get f:tcgen05_alloc/M001` |
| <a id="v-118182f98fac"></a>64 项编译组合中 20 通过；合法列数 32/64/128/256/512，是否写 shared::cta 不改变结果 | 编译可接受性；compile matrix (a1_modifier_matrix) | `get f:tcgen05_alloc/M002` |
| <a id="v-918b3beffec7"></a>可省 shared::cta，传入地址仍必须指向共享内存 | 编译可接受性、运行返回/正确性；compile+run (e1b) | `get f:tcgen05_alloc/M004` |
| <a id="v-57238416ff64"></a>b32、sync、aligned 都必填 | 编译可接受性；compile | `get f:tcgen05_alloc/M005` |
| <a id="v-217d90114cba"></a>分配结果以一个 u32 写入调用者指定的共享位置 | 随机输入/种子、逐元素/位对照；random round-trip (e2, e1) | `get f:tcgen05_alloc/M010` |
| <a id="v-0bc67882b201"></a>低 16 位表示列，高 16 位表示 lane 轴；32x32b 对该轴有对齐要求 | 随机输入/种子、逐元素/位对照；random round-trip (v8) | `get f:tcgen05_alloc/M012` |
| <a id="v-a438fa3a892f"></a>warp 的 32 个 lane 可使用同一地址，各自落到对应 TMEM 行 | 运行返回/正确性；run (e1, v8) · [32 warp, 32 lanes] | `get f:tcgen05_alloc/M013` |
| <a id="v-b4bcce1c1fc5"></a>混合分配 32/64/128 列得到 0/64/128，较大块按自身体量对齐 | 运行返回/正确性；run (e2) | `get f:tcgen05_alloc/M014` |
| <a id="v-b78557ac9b91"></a>64、256 列块落在相应列边界，随机读写验证互不重叠 | 随机输入/种子、逐元素/位对照；random round-trip (v1,v2) · 完成往返 | `get f:tcgen05_alloc/M015` |
| <a id="v-ced1ef076fc9"></a>池有余量仍需约 160–192 ns 的分配包装开销 | clock64 计时；clock64 (e6) | `get f:tcgen05_alloc/M016` |
| <a id="v-710e647d2d9e"></a>唤醒非严格 FIFO，约 35% 顺序变化，本次未见饥饿 | 运行返回/正确性；run (v21) | `get f:tcgen05_alloc/M020` |
| <a id="v-ba77c1ba446d"></a>按所试分配序列，每 SM 先找最低的满足对齐的空区，空池首块为列0 | 运行返回/正确性；run (e4) | `get f:tcgen05_alloc/M022` |
| <a id="v-4f7864c4956d"></a>连续三个 32 列块可占 0/32/64 | 运行返回/正确性；run (e4) | `get f:tcgen05_alloc/M023` |
| <a id="v-7481ccf78805"></a>释放三块中间一块后，下个等宽请求复用列32 | 运行返回/正确性；run (e4) | `get f:tcgen05_alloc/M024` |
| <a id="v-5abbc0180be1"></a>32/64 混合分配示例给出 0/64/32/128/192，能回填小空隙 | 随机输入/种子、逐元素/位对照；random round-trip (v2) · 尾端等待 | `get f:tcgen05_alloc/M025` |
| <a id="v-537a80128b4e"></a>全部释放后再申请 512 列从零开始，容量完全恢复 | 运行返回/正确性；run | `get f:tcgen05_alloc/M026` |
| <a id="v-b824db415174"></a>32 列的空洞可服务小块，却不足以容纳 64 列，不能指望搬移压缩 | 运行返回/正确性；run+timeout (d5_hole) | `get f:tcgen05_alloc/M027` |
| <a id="v-2e13dd952868"></a>其他 warp 反复分配时已有块的位置与数据保持稳定 | 随机输入/种子、逐元素/位对照；random round-trip (v19) | `get f:tcgen05_alloc/M028` |
| <a id="v-15bb435c4e7b"></a>单次最大 512 列，544 不合法 | 编译可接受性、运行返回/正确性；compile/run · [Single CTA] | `get f:tcgen05_alloc/M029` |
| <a id="v-0969e651ceb2"></a>同 SM 驻留 CTA 共用 512 列，15 CTA 得到互异列区 | 随机输入/种子、逐元素/位对照；random round-trip (e5b) | `get f:tcgen05_alloc/M031` |
| <a id="v-2be97b4b7872"></a>双 CTA 各有与本 SM 对应的 512 列，能同时在各自列0分配完整容量 | 随机输入/种子、逐元素/位对照；random round-trip (v29) · [two CTAs] | `get f:tcgen05_alloc/M032` |
| <a id="v-a25395d69fa2"></a>512 列是分配测得；128 行 datapath 来自规格，按 32bit 元素推得 256KB/SM | 与规格/库对照、运行返回/正确性；run (columns) + spec (lanes) · [128 lane, 128-lane] | `get f:tcgen05_alloc/M033` |
| <a id="v-fc4713eb5b01"></a>group1 可用全部 512 列，未见保留段 | 运行返回/正确性；run | `get f:tcgen05_alloc/M034` |
| <a id="v-2de4a83e659e"></a>group2 的相邻 SM 伙伴各有独立本地 TMEM 地址空间 | 运行返回/正确性；run+smid (e9) | `get f:tcgen05_alloc/M035` |
| <a id="v-838dbbb474ea"></a>双 CTA 的分配单独测试可使用不同列数；后续双 SM MMA 兼容性未测 | 运行返回/正确性；run · [two CTAs] | `get f:tcgen05_alloc/M037` |
| <a id="v-713c2d6d3638"></a>该组测试要求偶数 cluster launch；与 cluster_dsmem/M046 的单块退化条件需并列 | 负对照；negative-control + cudaPeekAtLastError (v4d, f5_odd_cluster) | `get f:tcgen05_alloc/M038` |
| <a id="v-2392146dceb6"></a>本地物理读取的对照只读到本 SM 写入的 1024 项 | 随机输入/种子、逐元素/位对照；random round-trip (v26, v4) | `get f:tcgen05_alloc/M039` |
| <a id="v-11ec738daa51"></a>同一 kernel 混用 group1 和 group2 会被 ptxas 拒 | 编译可接受性；compile | `get f:tcgen05_alloc/M040` |
| <a id="v-20ed23f9d86d"></a>保持一致活动范围的微测可完成；编程时仍遵守 sync.aligned 的整 warp 合同 | 运行返回/正确性；run (e8) · [32-lane] | `get f:tcgen05_alloc/M041` |
| <a id="v-cc908b3d69a4"></a>在同 warp 混用不同执行掩码会卡在分配包装的同步处，插 syncwarp 未修复 | 负对照；negative-control timeout (v6, v6b) · [32-lane] | `get f:tcgen05_alloc/M042` |
| <a id="v-13a96ac456d2"></a>八个 warp 可独立取得互异列区，同一 warp 重复申请的次数受容量及许可约束 | 随机输入/种子、逐元素/位对照；random round-trip (v7, v12) · [8 warps] | `get f:tcgen05_alloc/M043` |
| <a id="v-d151a9b2334a"></a>分配后可以先使用再释放再交还，也可先交还许可后使用已分配区 | 随机输入/种子、逐元素/位对照；random round-trip (e10, h1) | `get f:tcgen05_alloc/M044` |
| <a id="v-f25a13817587"></a>每笔分配须释放；已全部释放但不交还许可不污染随后的 kernel | 运行返回/正确性；run (e10, e10b) | `get f:tcgen05_alloc/M046` |
| <a id="v-2e87b7286e9c"></a>释放的地址和列数要与原申请精确配对，不能将 256 拆成两笔 128 | 运行返回/正确性；run (h4_split_dealloc) | `get f:tcgen05_alloc/M047` |
| <a id="v-3fcaf34018b6"></a>重复/过量释放及未完全归还产生不同运行时错误，维护逐笔配对 | 负对照；negative-control fresh-process (v28b) | `get f:tcgen05_alloc/M048` |
| <a id="v-74b5def3b1cf"></a>同 warp 能立即见到 holder，跨 warp 发布要同步；百万读中有 4 次未同步读到哨兵 | 随机输入/种子、逐元素/位对照；random round-trip w/ sentinel (v20, e7b) | `get f:tcgen05_alloc/M049` |
| <a id="v-b35e18858b46"></a>同 warp 的 alloc→st→ld 随机检查在四种额外同步设置均通过 | 随机输入/种子、逐元素/位对照；random round-trip (v15, h1) | `get f:tcgen05_alloc/M050` |
| <a id="v-779092cb0e37"></a>五个合法列数在同 harness 的申请/释放周期相同 | clock64 计时；clock64 (e12b) | `get f:tcgen05_alloc/M054` |
| <a id="v-133e385e432d"></a>同 SM 的 15 个 CTA 竞争仍取得各自互异区域 | 运行返回/正确性；run (e5b, e6) | `get f:tcgen05_alloc/M057` |
| <a id="v-09ba8bf1e0c1"></a>分配与 TMEM load/store 并发正确；分配与 MMA 并发未检验 | 随机输入/种子、逐元素/位对照；random round-trip (v19) | `get f:tcgen05_alloc/M058` |
| <a id="v-7a6177e1fa6b"></a>同 CTA 再次得到旧区时须显式初始化 | 随机输入/种子、逐元素/位对照；random round-trip (v9) | `get f:tcgen05_alloc/M059` |
| <a id="v-0df38ab51261"></a>跨 kernel 的本测观察为零，含 CUDA Graph；数据初始化请遵照分配生命周期 | 随机输入/种子、逐元素/位对照；random round-trip (v14, v23) · 完成往返 | `get f:tcgen05_alloc/M060` |
| <a id="v-eb4e990f3781"></a>寄存器输入的部分非标准数会产生取整行为；调用前严格验证五个合法档位 | 运行返回/正确性；run (e11) | `get f:tcgen05_alloc/M063` |
| <a id="v-aa697523209d"></a>超 512 的测试值被拒，错误报告阶段随立即/寄存器形式而异 | 编译可接受性、运行返回/正确性；compile+run (a1, e11) | `get f:tcgen05_alloc/M064` |
| <a id="v-51029841b2ff"></a>返回 holder 所在地址空间须为共享内存 | 运行返回/正确性；run (m5_dst_space) | `get f:tcgen05_alloc/M065` |
| <a id="v-776b2c04fd92"></a>同一 holder 连续分配会丢失旧地址，应分别保存每笔返回值并正确释放 | 运行返回/正确性；run (e11 mode1/mode2) | `get f:tcgen05_alloc/M067` |
| <a id="v-df92a9b5cb40"></a>TMEM 访问边界由调用者验证；缺少运行时诊断并不能证明地址属于该分配 | 随机输入/种子、逐元素/位对照；random round-trip (v5) · 生命周期核验 | `get f:tcgen05_alloc/M068` |
| <a id="v-f21f687a1698"></a>八种种子的随机读写回归及多 CTA 对照通过，分配地址不随数据种子变 | 随机输入/种子、逐元素/位对照；random round-trip multi-seed | `get f:tcgen05_alloc/M069` |

## tcgen05 alloc 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-f807a21a5091"></a>非法常量一般编译失败，非法寄存器值一般运行失败；部分取整例外见 M063 | 编译可接受性；compile + runtime (a1, e11) | `get f:tcgen05_alloc/M003` |
| <a id="v-36c863d06878"></a>超出容量而一直不释放会持续等待，无自动检测超时 | 负对照；negative-control timeout (c6_deadlock) | `get f:tcgen05_alloc/M021` |
| <a id="v-7fa526ff1a43"></a>交还许可后再分配会使 launch 失败 | 运行返回/正确性；run (e10 T3) | `get f:tcgen05_alloc/M045` |
| <a id="v-c0fb587b6ecd"></a>零列数的常量编译失败，寄存器形式运行时报告非法 | 编译可接受性、运行返回/正确性；compile+run (a1, e11) · [nCols=0] | `get f:tcgen05_alloc/M061` |
| <a id="v-75c2136c6772"></a>非合法二次幂列数被立即数校验或运行时校验拒绝 | 编译可接受性、运行返回/正确性；compile+run (a1, e11) | `get f:tcgen05_alloc/M062` |

## tcgen05 alloc 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-58495f866858"></a>一个 PTX alloc 会展开约 15 条指令，核心对 SM 位图做对齐查找并置位 | SASS 静态检查；SASS cuobjdump | `get f:tcgen05_alloc/M006` |
| <a id="v-716af6c4c85f"></a>展开含 leader 选举、位图检查、睡眠重试、记账和 warp 会合 | SASS 静态检查；SASS · [one lane] | `get f:tcgen05_alloc/M007` |
| <a id="v-5cf32e8cd264"></a>启用 TCGEN 本例每 CTA 多 1024B 静态 SMEM，寄存器增 2–4 | SASS 静态检查；cuobjdump --dump-resource-usage (a2_resource_ab) | `get f:tcgen05_alloc/M009` |
| <a id="v-58b0874c7ab4"></a>返回地址以列为单位，分配 32/256 列时对应步长 32/256 | SASS 静态检查、运行返回/正确性；SASS+run (e2) | `get f:tcgen05_alloc/M011` |

## tcgen05 alloc 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-e57d2c3970d1"></a>编译器生成隐式 WARPSYNC.ALL，其等待条件需按 warp 解释 | SASS 静态检查；SASS | `get f:tcgen05_alloc/M008` |
| <a id="v-672803f3364e"></a>同 SM 只有两块 256 列可并存，其余驻留 CTA 在池外等待，样例约 64 ms 才获释放 | SASS 静态检查、运行返回/正确性；run + SASS (e6) | `get f:tcgen05_alloc/M017` |
| <a id="v-f5ec7d9e8654"></a>等待者仍占驻留资源，以 nanosleep 让其他 warp 运行 | 运行返回/正确性；run (e6) | `get f:tcgen05_alloc/M018` |
| <a id="v-e8bcc47f685f"></a>同一 CTA 累计 16×32 或 8×64 可行，再多一块就等待 | 运行返回/正确性；run+timeout (e3) · [Single CTA] | `get f:tcgen05_alloc/M030` |
| <a id="v-3649fab71d77"></a>不同区的并发申请/释放由原子串行记账，归还后可唤醒等待者 | 随机输入/种子、逐元素/位对照；random round-trip (v19) | `get f:tcgen05_alloc/M051` |
| <a id="v-7c4b409263b7"></a>holder 须以 4B 对齐，错误可延迟至同步时报告 | 运行返回/正确性；run (m6_dst_align) | `get f:tcgen05_alloc/M066` |

## tcgen05 alloc 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-23aa2df3e616"></a>释放唤醒的无/有 relinquish 两路约 992/725 ns，另测交还约 57 cyc | clock64 计时；clock64 (v22) | `get f:tcgen05_alloc/M019` |
| <a id="v-cf50bc351e81"></a>第一次冷申请约 351 cyc，与列数关系弱 | clock64 计时；clock64 (e12b) · 初次冷态 | `get f:tcgen05_alloc/M052` |
| <a id="v-a6c8d0a0a98a"></a>稳态 alloc/dealloc 各 298/235 cyc，首用多约 53 | clock64 计时；clock64 (e12b) | `get f:tcgen05_alloc/M053` |
| <a id="v-c1ddd1181b88"></a>双 CTA 稳态分配 343 cyc，比单 CTA 高 45 cyc | clock64 计时；clock64 (j4_cta2_latency) | `get f:tcgen05_alloc/M055` |
| <a id="v-02b90ddbc8df"></a>1 至 16 warp 并发由 304 到 381 cyc，申请加释放约 533 cyc，换算基于约 1.8GHz | clock64 计时；clock64 (e12c) | `get f:tcgen05_alloc/M056` |
