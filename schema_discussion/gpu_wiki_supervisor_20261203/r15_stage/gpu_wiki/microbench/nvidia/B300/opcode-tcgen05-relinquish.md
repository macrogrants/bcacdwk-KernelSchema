# tcgen05 relinquish：按拼法选择计量窗口

核 release permit 的参与要求及后继申请；回收 TMEM allocation 需检查单独的释放步骤。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#tcgen05-relinquish) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 relinquish：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-0d3d7a675ff9"></a>`tcgen05.relinquish_alloc_permit` | 实测 throughput-gain 8 x；判词 latency 26-36 cyc；判词 then-alloc illegal | 原变体未单列测法 · 独立试验 f:tcgen05_relinquish/M010 · clock64 (R4/J1) · 交还冷态约 52 cyc，稳态 26–36，配套分配/释放各约 239/215 · f:tcgen05_relinquish/M011 · clock64 (R4/J2) · 连续千次约 36 cyc/次，未见阻塞或重复扣减 · 原变体未单列测法 · 独立试验 f:tcgen05_relinquish/M029 · peak-concurrency counting (R13) · 晚交还时每 SM 仅一个并发持有者，早交还的 32/128 列对应峰 16/4 · f:tcgen05_relinquish/M030 · timing (R14) · 16 块/SM、每块 200µs 的整 grid 晚/早交还分别 3.221/0.406 ms · 原变体未单列测法 · 独立试验 f:tcgen05_relinquish/M013 · negative-control (C1/R5) · 交还之后再次申请立即在运行期报错 | `get i:tcgen05.relinquish_alloc_permit/merged` · sync_async.csv:39、sync_async.csv:40、sync_async.csv:41 |

## tcgen05 relinquish 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-a6acabe5be48"></a>交还许可只接受 group1/2，无地址或列数操作数 | 编译可接受性；compile | `get f:tcgen05_relinquish/M001` |
| <a id="v-79d320aeebe4"></a>sync、aligned、cta_group 都必须存在 | 编译可接受性；compile | `get f:tcgen05_relinquish/M002` |
| <a id="v-0f6fbadfc162"></a>group0/3、额外地址空间或宽度被拒，修饰顺序可交换 | 编译可接受性；compile | `get f:tcgen05_relinquish/M003` |
| <a id="v-b7a87edcb7dd"></a>五种种子在写、交还、读、释放后零错，已取得 TMEM 内容保留 | 随机输入/种子、逐元素/位对照；random round-trip (R0) | `get f:tcgen05_relinquish/M009` |
| <a id="v-a80e782c892e"></a>交还之后再次申请立即在运行期报错 | 负对照；negative-control (C1/R5) | `get f:tcgen05_relinquish/M013` |
| <a id="v-26ff64278088"></a>连续三次或五次交还都正常 | 运行返回/正确性；run (C3) | `get f:tcgen05_relinquish/M015` |
| <a id="v-75aa7e426a18"></a>即便从未分配，先交还也会关闭本 CTA 之后申请的可能 | 运行返回/正确性；run (C4) | `get f:tcgen05_relinquish/M016` |
| <a id="v-0fc5ca68e45c"></a>从不使用 TMEM 的普通 kernel 不要求交还许可 | 运行返回/正确性；run (C5) | `get f:tcgen05_relinquish/M017` |
| <a id="v-d07b000ddc5d"></a>先交还后使用释放、先使用释放再交还两种顺序均通过 | 随机输入/种子、逐元素/位对照；random round-trip (D1/D2) | `get f:tcgen05_relinquish/M018` |
| <a id="v-e22675835cae"></a>交还后仍可释放已经持有的列 | 运行返回/正确性；run (D3) | `get f:tcgen05_relinquish/M019` |
| <a id="v-cd033bcad487"></a>交还不是释放；仍持未释放区退出会报未完全归还 | 运行返回/正确性；run (R11) | `get f:tcgen05_relinquish/M021` |
| <a id="v-542057a4c871"></a>交还后已取得区上 MMA、读写、释放继续正常，三种种子的 BF16 GEMM 通过 | 随机输入/种子、逐元素/位对照；random round-trip (I1/R9) · 完成往返 | `get f:tcgen05_relinquish/M022` |
| <a id="v-6c0af91afd0b"></a>交还与 CTA 同步的相关位置可在本例互换 | 随机输入/种子、逐元素/位对照；random round-trip (I4) | `get f:tcgen05_relinquish/M023` |
| <a id="v-d91283324f48"></a>含 TCGEN fence、commit、wait 的正确链允许先交还再执行已有区上的操作 | 随机输入/种子、逐元素/位对照；random round-trip (I5) · 完成往返 | `get f:tcgen05_relinquish/M024` |
| <a id="v-009db5ad10c1"></a>占满列后只交还许可并不增加空闲列，148 个申请者仍等至释放，平均约 2ms | 方法类别见本行报告方法/试验名；peak-concurrency + prober election (原件复核) | `get f:tcgen05_relinquish/M026` |
| <a id="v-d05359f2d085"></a>129/129 个申请者在持有者交还后进入，物理列则待释放 | 方法类别见本行报告方法/试验名；GAP isolation (R13b) | `get f:tcgen05_relinquish/M027` |
| <a id="v-82f678170aa2"></a>后来 CTA 需同时满足许可可用和所需列区可用 | 运行返回/正确性；run (G3) | `get f:tcgen05_relinquish/M028` |
| <a id="v-406c25e9b3a1"></a>晚交还时每 SM 仅一个并发持有者，早交还的 32/128 列对应峰 16/4 | 方法类别见本行报告方法/试验名；peak-concurrency counting (R13) | `get f:tcgen05_relinquish/M029` |
| <a id="v-bba84f005a04"></a>16 块/SM、每块 200µs 的整 grid 晚/早交还分别 3.221/0.406 ms | 运行前后计时；timing (R14) · [SM × 200] | `get f:tcgen05_relinquish/M030` |
| <a id="v-91763a27b073"></a>早交还允许下一批 CTA 先申请，整 grid 对照约快 8 倍 | 运行前后计时；timing (J4/R14) | `get f:tcgen05_relinquish/M031` |
| <a id="v-eddd186e0d0e"></a>若该 kernel 完整释放，省交还后下一 kernel 的申请仍正常 | 运行返回/正确性；run (R16) | `get f:tcgen05_relinquish/M032` |
| <a id="v-8fde223526c4"></a>grid 结束的探针结果支持许可和位图状态重置 | 运行返回/正确性；run (H3) | `get f:tcgen05_relinquish/M033` |
| <a id="v-11bede2a6e96"></a>连续 200 个省交还但正确释放的 kernel 未出现容量下降 | 运行返回/正确性；run (R17) | `get f:tcgen05_relinquish/M034` |
| <a id="v-523214cf147e"></a>漏掉 dealloc 的错误可持续影响后续 launch，与单纯省略交还不同 | 运行返回/正确性；run (R15) | `get f:tcgen05_relinquish/M035` |
| <a id="v-c965ff839d19"></a>该 B300/CUDA13.2 的故障上下文在本进程内 reset 未恢复，新的进程可用 | 负对照；negative-control (H5/H5b) | `get f:tcgen05_relinquish/M036` |
| <a id="v-5b377a0800a6"></a>许可从发生申请后持有，到交还或 CTA 退出结束，主要影响 kernel 内调度 | 运行返回/正确性；run (B.2) | `get f:tcgen05_relinquish/M037` |
| <a id="v-2f799a6f4454"></a>某一 warp 交还使同 CTA 所有其他 warp 也不能再申请 | 运行返回/正确性；run (F4/R20a) · [one warp] | `get f:tcgen05_relinquish/M038` |
| <a id="v-1580ed609bb6"></a>同 CTA 的多个 warp 共用许可，可同时尝试分配互异区域 | 运行返回/正确性；run (R20b) | `get f:tcgen05_relinquish/M039` |
| <a id="v-1f948b408236"></a>八个 warp 重复交还的四种种子回归均正确 | 随机输入/种子、逐元素/位对照；random round-trip (F3/R19) · [8-warp] | `get f:tcgen05_relinquish/M040` |
| <a id="v-3bcdc27c2cfc"></a>sync.aligned 要求 warp 中参与线程一致执行 | 运行返回/正确性；run (F1) · [32 lanes] | `get f:tcgen05_relinquish/M041` |
| <a id="v-43dc42f25af1"></a>分歧交还属未定义，直接退出可能不报错，随后重收敛再分配的测例可挂起 | 负对照；negative-control timeout (F2) · [single lane] | `get f:tcgen05_relinquish/M042` |
| <a id="v-3df2e11df09a"></a>group1 的交还只改变本 CTA 的许可 | 运行返回/正确性；run (E1) | `get f:tcgen05_relinquish/M043` |
| <a id="v-a8cccd76ef12"></a>group2 只一边或均不交还可结束；双方各自释放义务另计 | 运行返回/正确性；run (E2/E5) · [one CTA] | `get f:tcgen05_relinquish/M044` |
| <a id="v-7de403c6b619"></a>双 CTA 交还相差 1ms 的样例数据正确 | 随机输入/种子、逐元素/位对照；random round-trip (E6) · [two CTAs] | `get f:tcgen05_relinquish/M047` |
| <a id="v-dc6b4e209bc2"></a>双 CTA 只一侧结束后，不应再以原 peer 对申请新 group2 区域 | 负对照；negative-control (E7/R22) · [one CTA] | `get f:tcgen05_relinquish/M048` |
| <a id="v-51f4728091ed"></a>提前交还本身可执行，但阻断之后所有分配 | 运行返回/正确性；run (R7) | `get f:tcgen05_relinquish/M049` |
| <a id="v-de25f0ebae78"></a>已真实退出的 lane 与稍后重收敛的分歧 lane 行为不同；遵守完整 warp 的 aligned 要求 | 运行返回/正确性；run (R27) | `get f:tcgen05_relinquish/M050` |
| <a id="v-3dadb3b82b35"></a>NCU 2026.1 枚举到 11 个相关指标；交还单独的 tensor 字节和管线计数为零，分配/释放对照为 20.71MB | NCU 计数器；ncu (R29) | `get f:tcgen05_relinquish/M053` |
| <a id="v-05f9b9922ace"></a>已处于漏释放错误的上下文多次 reset 仍未恢复；此恢复结论限该平台实测 | 负对照；negative-control (H5b) | `get f:tcgen05_relinquish/M054` |

## tcgen05 relinquish 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-fe7910e23db8"></a>从选举 lane 更新池计数并设置本 CTA 的交还标志，无位图分配或重试循环 | SASS 静态检查；SASS (sass_dumps) | `get f:tcgen05_relinquish/M004` |
| <a id="v-7322d6fd89e4"></a>隔离探针把虚拟配额交还与物理列位图区分；不同包装归因需与 M052 核对 | SASS 静态检查；SASS isolation (R2, R30) | `get f:tcgen05_relinquish/M005` |
| <a id="v-977eb87fc83d"></a>两种 group 的交还 SASS 相同，各自只改本 CTA 的许可 | SASS 静态检查；SASS | `get f:tcgen05_relinquish/M006` |
| <a id="v-b8ff3b5f70bf"></a>独立包装约八条 SASS，未插 warp barrier；仍须符合收敛合同 | SASS 静态检查；SASS | `get f:tcgen05_relinquish/M007` |
| <a id="v-e35332470e4e"></a>仅交还的 kernel 为 4 寄存器、静态 SMEM 0，带分配的对照为 1028B | SASS 静态检查；cuobjdump --dump-resource-usage (R3) | `get f:tcgen05_relinquish/M008` |
| <a id="v-346cc71b5fe9"></a>来源将同 SM 的分配许可与 512 列物理位图分开建模，交还影响前者，dealloc 处理后者 | SASS 静态检查；SASS + behavior (G) | `get f:tcgen05_relinquish/M025` |
| <a id="v-fcd769c73447"></a>四个隔离场景中虚拟计数操作的立即数均为 0x80，与列数无关 | SASS 静态检查；SASS (R28) | `get f:tcgen05_relinquish/M051` |
| <a id="v-600311983242"></a>隔离代码只有交还会生成虚拟许可计数操作，分配/释放各自表现为找位置或清位 | SASS 静态检查；SASS isolation (R30) | `get f:tcgen05_relinquish/M052` |

## tcgen05 relinquish 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-bca36ed36b24"></a>交还冷态约 52 cyc，稳态 26–36，配套分配/释放各约 239/215 | clock64 计时；clock64 (R4/J1) · 初次冷态 | `get f:tcgen05_relinquish/M010` |

## tcgen05 relinquish 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-651951688c8b"></a>连续千次约 36 cyc/次，未见阻塞或重复扣减 | clock64 计时；clock64 (R4/J2) · 背靠背 | `get f:tcgen05_relinquish/M011` |
| <a id="v-8f2d3ca2117e"></a>通常 kernel 仅一次，约 46 cyc，对本例总时长影响很小 | clock64 计时；clock64 (J3) | `get f:tcgen05_relinquish/M012` |

## tcgen05 relinquish 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-acde3359b3c2"></a>编译允许该顺序，运行时分配包装根据本 CTA 已交还标志拒绝 | SASS 静态检查、运行返回/正确性；SASS + run (C2) | `get f:tcgen05_relinquish/M014` |
| <a id="v-234f9b9446cf"></a>已持有多块时释放与交还可交织，交还仅限制新申请 | 运行返回/正确性；run (D4/D5) | `get f:tcgen05_relinquish/M020` |
| <a id="v-80fc0a77961b"></a>此实验的 group2 无 cluster launch 会在启动时失败，应同时读启动返回值 | 负对照；negative-control + peek (E3/L5) | `get f:tcgen05_relinquish/M045` |
| <a id="v-79ab494fea34"></a>同一 kernel 的分配、交还混用两种 group 会在 ptxas 拒绝 | 编译可接受性；compile (E4) · [single CTA, one cta] | `get f:tcgen05_relinquish/M046` |
