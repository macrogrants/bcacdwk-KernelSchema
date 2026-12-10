# persistent sched：按拼法选择计量窗口

从可常驻 CTA 数、取消或取新任务的操作和退出分支判断调度开销；同样的 grid 尺寸可以有不同尾部。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#clusterlaunchcontrol-query-cancel) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## persistent sched：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-b852ee896d00"></a>`clusterlaunchcontrol.query_cancel` | 判词 semantics exit-on-false | 原变体未单列测法 · 独立试验 f:persistent_sched/M007 · run (B2) · is_canceled 为假时退出，之后重复 try_cancel 属未定义 | `get i:clusterlaunchcontrol.query_cancel/merged` · sync_async.csv:57 |
| <a id="v-ae7ae2968240"></a>`clusterlaunchcontrol.try_cancel.multicast` · `UGETNEXTWORKID.BROADCAST` | 判词 correctness pass | random+host-ref · 独立试验 f:persistent_sched/M009 · run sweep (B5) · cluster2/4 均按整组领取，返回首 CTA，编号能被组大小整除 | `get i:clusterlaunchcontrol.try_cancel.multicast/merged` · instruction_measured.csv:54 |
| <a id="v-bbc122e0e6d8"></a>`clusterlaunchcontrol.try_cancel` · `UGETNEXTWORKID.SELFCAST` | 实测 latency 2554 cyc | clock64 · 独立试验 f:persistent_sched/M019 · clock64 latency (E1) · 2368/296 个并发 CTA 的未重叠取工往返约 2554/510 周期，分别约 1.26/0.25 µs | `get i:clusterlaunchcontrol.try_cancel/merged` · instruction_measured.csv:53 |
| <a id="v-f738a0bd4c68"></a>`griddepcontrol.launch_dependents` · `none` | 实测 overlap-saving 11.1 percent | timing · 独立试验 f:persistent_sched/M013 · timing (C1/C3/E3) · 前后两个 kernel 重叠后每对由 1.750 到 1.556 ms，节约 11.1% | `get i:griddepcontrol.launch_dependents/merged` · instruction_measured.csv:55 |

## persistent sched：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-3d7e3b48a2de"></a>`mov.b128 q, {r1,r2,r3,r4}; clusterlaunchcontrol.query_cancel.is_canceled.pred.b128 p, q; selp.u32 r0, 1, 0, p;`<br>is_canceled form only · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-query-cancel) | rc=0 · 0050: LOP3.LUT P0, RZ, R6, 0x1, RZ, 0xc0, !PT &#124; 0060: SEL R5, RZ, 0x1, !P0 · `099459db6e891f52` | rc=0 · 0050: LOP3.LUT P0, RZ, R6, 0x1, RZ, 0xc0, !PT &#124; 0060: SEL R5, RZ, 0x1, !P0 · `3c23869382cd82bf` | rc=0 · 0050: LOP3.LUT P0, RZ, R6, 0x1, RZ, 0xc0, !PT &#124; 0060: SEL R5, RZ, 0x1, !P0 · `28161ffaf5844608` |
| <a id="v-c245b376b518"></a>`clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.multicast::cluster::all.b128 [r1], [r2];`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-try-cancel) | rc=255 · Feature '.multicast::cluster::all' not supported on .target 'sm_103' · `75ae719759c5327e` | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0070）；ELECT @0x0040；UGETNEXTWORKID.BROADCAST @0x0050；BRA.U.ANY @0x0080 · `b3fc58309febf071` | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0070）；ELECT @0x0040；UGETNEXTWORKID.BROADCAST @0x0050；BRA.U.ANY @0x0080 · `a330a66193370071` |

## persistent sched 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-c4e9ee76298c"></a>CLC 的 b128 result 需 16B 对齐的共享内存，异步完成向 mbarrier 计 16B，待完成后查被取消坐标 | 编译可接受性、运行返回/正确性；compile+run | `get f:persistent_sched/M001` |
| <a id="v-3f191909198f"></a>128 线程块的同时驻留上限 2368，4096/8192 CTA 各取消 1728/5824；低于上限时无工作可取消 | 运行返回/正确性、设备属性；run + occupancy API (B1/B2) · [128-thread] | `get f:persistent_sched/M006` |
| <a id="v-df5ea47e872b"></a>is_canceled 为假时退出，之后重复 try_cancel 属未定义 | 运行返回/正确性；run (B2) | `get f:persistent_sched/M007` |
| <a id="v-b216220705a1"></a>众多小 tile 的 CLC 对全局 atomicAdd 队列约快 10%，工作大时差异收窄 | 运行前后计时；timing + balance stats (B4) · 尾端等待 | `get f:persistent_sched/M008` |
| <a id="v-257c29bc19e9"></a>cluster2/4 均按整组领取，返回首 CTA，编号能被组大小整除 | 参数扫量、运行返回/正确性；run sweep (B5) | `get f:persistent_sched/M009` |
| <a id="v-053dc1dd171b"></a>观测领取大致沿原 grid 波次，若需 L2 复用另行安排 tile 顺序 | 运行返回/正确性；run per-CTA analysis (B6) · [single CTA] | `get f:persistent_sched/M010` |
| <a id="v-250263f0ffee"></a>生产端 launch_dependents 使后继可调度，后继 wait 取得前序完成和可见性 | 编译可接受性、运行返回/正确性；compile+run (C) · 完成往返 | `get f:persistent_sched/M011` |
| <a id="v-c395d98d44b1"></a>后继 launch 需在同一 stream 启用 programmaticStreamSerializationAllowed | 运行返回/正确性；run (C4) | `get f:persistent_sched/M012` |
| <a id="v-3447cb343a64"></a>前后两个 kernel 重叠后每对由 1.750 到 1.556 ms，节约 11.1% | 运行前后计时；timing (C1/C3/E3) | `get f:persistent_sched/M013` |
| <a id="v-6da99e9e8c03"></a>1024 线程块 GEMM 最多驻留 296 CTA，1024/2304 tile 各经 CLC 领取 728/2008，全部 tile 各一次 | 随机输入/种子、运行返回/正确性；random verify + cover (D1) · [1024 threads, M=1024, M=1536, M=512] | `get f:persistent_sched/M015` |
| <a id="v-827e616a8580"></a>均衡 1536³ 下动态、静态轮转、swizzle 分别约 0.70/0.74/0.74 ms，调度与空间遍历可组合 | 运行前后计时；timing (D2) | `get f:persistent_sched/M016` |
| <a id="v-c7067880b4ac"></a>偏斜 MoE 对单 expert 静态分配有最高 15–19 倍优势，对公平扁平轮转仅 1.0–1.07 倍 | 运行前后计时、随机输入/种子；random skewed multi-seed timing + cover (D3, clc_moe_balance2) | `get f:persistent_sched/M017` |
| <a id="v-078f1920d8e9"></a>2–8 级 PDL 链的随机正确性均通过，节约 4.7%–15.3% | 运行前后计时、随机输入/种子、运行返回/正确性；random verify + timing (D4) | `get f:persistent_sched/M018` |
| <a id="v-5a1ff32a1e76"></a>2000 次 launch 平均 4.38 µs，超整波一个 tile 约多 4.9%，均衡负载普通 grid 约快 8% | 运行前后计时；timing (E2) | `get f:persistent_sched/M020` |
| <a id="v-731c85d0c7fa"></a>CLC 结果地址偏 4B 时触发未对齐错误 | 运行返回/正确性；run | `get f:persistent_sched/M021` |
| <a id="v-a21eb0c14e59"></a>CUDA 13 读取频率可用 cudaDevAttrClockRate，所述 cudaDeviceProp 成员已移除 | 编译可接受性；compile | `get f:persistent_sched/M027` |

## persistent sched 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-00156eeb38c4"></a>本地取工作和 multicast 分别用 UGETNEXTWORKID.SELFCAST/BROADCAST | SASS 静态检查；SASS cuobjdump | `get f:persistent_sched/M002` |
| <a id="v-4e999bbcd3f9"></a>query 的实现载入 128 位 handle，取 bit0 判取消并解出 CTA 坐标 | SASS 静态检查；SASS cuobjdump | `get f:persistent_sched/M003` |
| <a id="v-546ba8396cfa"></a>arrive.expect_tx 与 parity wait 分别用 SYNCS 到达和相位检查 | SASS 静态检查；SASS cuobjdump | `get f:persistent_sched/M004` |
| <a id="v-2ca04ec02f12"></a>try_cancel/query 需 PTX≥8.6、sm_100+，multicast 另有架构家族要求，griddepcontrol 从 sm_90+ | 编译可接受性；ptxas | `get f:persistent_sched/M005` |
| <a id="v-b586184fdc28"></a>sm_90 上该 CLC 指令在编译阶段被拒 | 编译可接受性；ptxas | `get f:persistent_sched/M023` |
| <a id="v-ea5f90b25219"></a>13.0/13.2 汇编同一 CLC PTX，43 条操作序列相同 | SASS 静态检查、编译可接受性；cross-ptxas SASS diff | `get f:persistent_sched/M026` |

## persistent sched 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-a79614f20664"></a>前序写出并发布后触发，后继先做无依赖 prologue，再 wait 读数据；随机对照通过 | 随机输入/种子、运行返回/正确性；random verify (C2/C3) | `get f:persistent_sched/M014` |
| <a id="v-b6305eef354b"></a>2368/296 个并发 CTA 的未重叠取工往返约 2554/510 周期，分别约 1.26/0.25 µs | clock64 计时；clock64 latency (E1) · 完成往返 | `get f:persistent_sched/M019` |
| <a id="v-63dc50190ebd"></a>缺匹配 launch_dependents 的 wait 在本例退为等待前序 grid 完成，结果正确 | 运行返回/正确性；run · 完成往返 | `get f:persistent_sched/M024` |

## persistent sched 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-7b179c822b27"></a>未等 mbar 完成即读 handle 的样例启动失败 | 运行返回/正确性；run · 完成往返 | `get f:persistent_sched/M022` |
| <a id="v-cf4897cb0dae"></a>忽略取消失败可导致漏项、重做或循环不退出，应在首次失败结束该领取循环 | 运行返回/正确性；run (F5) | `get f:persistent_sched/M025` |

## clusterlaunchcontrol.query_cancel 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-3781f48e95b7"></a>`clusterlaunchcontrol.query_cancel` | 来源键虽叫 query，实际从 UGETNEXTWORKID 发起经 test_wait 到完成，扣 arrive 得 266.4 cycles；本地 query.is_canceled 只是位测试 LOP3+SEL。 | `mechtree.w2.instruction.clc.query` · `get i:clusterlaunchcontrol.query_cancel/merged` |

## clusterlaunchcontrol.try_cancel.multicast 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-65141b1e3d6a"></a>`clusterlaunchcontrol.try_cancel.multicast` | 32 个探针 SM、总 n=4096；取消/拒绝响应的 266.4 cycles 与该 multicast::cluster::all 的独立 issue 或一次掩码的完成各自独立。 | `mechtree.w2.instruction.clc.query` · `get i:clusterlaunchcontrol.try_cancel.multicast/merged` |
