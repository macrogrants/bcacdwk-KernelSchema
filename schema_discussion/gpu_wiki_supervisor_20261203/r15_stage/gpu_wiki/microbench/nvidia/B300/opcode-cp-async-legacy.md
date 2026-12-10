# cp async legacy：按拼法选择计量窗口

比较 cp.async.ca 和 .cg 前要核 L1 路径、向量宽度、stage 深度和等待点；这些条件会同时改变有效延迟与带宽。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#cp-async) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## cp async legacy：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-6f57a3b22fda"></a>`cp.async-vs-tma` | 实测 small-tile 1.4 x | 原变体未单列测法 · 独立试验 f:cp_async_legacy/M020 · clock64 timing (d_small_load_overhead) · 8 KB 单次传输 TMA 1321 cyc、cp.async 1813 cyc；两者描述符与对齐条件不同。 | `get i:cp.async-vs-tma/merged` · memory_bandwidth.csv:33 |
| <a id="v-8da4498d38b4"></a>`cp.async.ca.shared.global` | 实测 l1-hit 96.88 percent | 原变体未单列测法 · 独立试验 f:cp_async_legacy/M012 · ncu (b_ca_cg_l1) · 重读时 .ca 的 L1 hit 为 96.88%，L2 读约 57.8K sector；.cg 约 1.23M sector，由 L2 命中。 | `get i:cp.async.ca.shared.global/merged` · memory_bandwidth.csv:31 |
| <a id="v-a59b91901bba"></a>`cp.async.cg.shared.global` | 实测 bandwidth 5744 GB/s | 原变体未单列测法 · 独立试验 f:cp_async_legacy/M022 · timing best-of-N (E1) · 1 GiB、4 stages 的带宽，同步/ca/cg/TMA 分别为 3589/5666/5744/5476 GB/s。 | `get i:cp.async.cg.shared.global/merged` · memory_bandwidth.csv:30 |
| <a id="v-80e4e691e028"></a>`cp.async` | 实测 bandwidth-deep 6953 GB/s | 原变体未单列测法 · 独立试验 f:cp_async_legacy/M023 · timing (e2_depth_sweep) · 该探针用 2/3/4/6/8/12 stages 得到 3746/4709/5701/5777/5825/6953 GB/s；GPU3 复测未再现 st12 最优，见 reconcile_report.md:26–31；保留为原探针观测。 | `get i:cp.async/merged` · memory_bandwidth.csv:32 |

## cp async legacy 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-6fde66f4a27f"></a>.ca 的拷贝宽度可取 4、8、16 B。 | ptxas；编译可接受性 | `get f:cp_async_legacy/M001` |
| <a id="v-d2689dc31d56"></a>.cg 拷贝宽度为 16 B。 | ptxas；编译可接受性 · dimensions=[16B] | `get f:cp_async_legacy/M002` |
| <a id="v-c1767fb5f19f"></a>第四参数给出有效源字节，少于拷贝宽度时尾部填零。 | ptxas + run；编译可接受性、运行返回/正确性 | `get f:cp_async_legacy/M004` |
| <a id="v-9b08ae877c34"></a>commit_group、wait_group、wait_all 以及两种 mbarrier arrive 形式均通过汇编。 | ptxas；编译可接受性 | `get f:cp_async_legacy/M005` |
| <a id="v-2602664d4c1e"></a>.ca 的三个宽度分别生成 LDGSTS.E、.64、.128；.cg16 带 BYPASS。 | SASS cuobjdump；SASS 静态检查 | `get f:cp_async_legacy/M006` |
| <a id="v-f6714f23e363"></a>给 16 B 形式传入有效长度后在 SASS 中出现 ZFILL。 | SASS cuobjdump；SASS 静态检查 | `get f:cp_async_legacy/M007` |
| <a id="v-6cb6a67e9047"></a>.ca 和 .cg 的同宽指令差在 L1 BYPASS，group 数由 SB0 管理。 | SASS cuobjdump；SASS 静态检查 | `get f:cp_async_legacy/M009` |
| <a id="v-0cd3d4f4099d"></a>全局到共享的 LDGSTS 不使用中间数据寄存器；同步拷贝的 LDG/STS 需要中间寄存器。 | SASS + negative-control (b_datapath_sass)；SASS 静态检查、负对照 | `get f:cp_async_legacy/M010` |
| <a id="v-eed25ec1a87e"></a>sm_103a 汇编器接收集成 cp.async 到 CTA mbarrier 的 arrive 与 .noinc。 | ptxas compile-legality；编译可接受性 · gpu=[sm_103a] | `get f:cp_async_legacy/M031` |

## cp async legacy 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-0607220fd68e"></a>目的地址空间为 shared；global 目的在汇编时失败。 | ptxas；编译可接受性 | `get f:cp_async_legacy/M003` |
| <a id="v-ae5aa15b078f"></a>非法宽度汇编拒绝；cg16 的目的未对齐会在运行时出错。 | ptxas + run (f_unalign)；编译可接受性、运行返回/正确性 · dimensions=[16B] | `get f:cp_async_legacy/M025` |
| <a id="v-84e429999476"></a>128 KB、从末发 group 反向读的探针中，等待深度过大连续 200 次失败。 | negative-control (f_error_modes)；负对照 · dimensions=[128KB] | `get f:cp_async_legacy/M026` |
| <a id="v-954e25773967"></a>扩大窗口后省略 wait 的 200 次均失败，wait_all 加 CTA 同步的对照通过。 | negative-control (f_error_modes)；负对照 | `get f:cp_async_legacy/M029` |

## cp async legacy 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-c36a956054a0"></a>commit 推进 SB0 scoreboard，wait_group N 等待计数降至 N；wait_all 等至 0。 | SASS cuobjdump；SASS 静态检查 · 完成往返 | `get f:cp_async_legacy/M008` |
| <a id="v-33287cc61aff"></a>同一 mbarrier 的 bytes 与 arrival 维度可分别等待 bulk 拷贝和 .noinc 的普通 cp.async。 | random verify (c_unified_barrier)；随机输入/种子、运行返回/正确性 · 完成往返 | `get f:cp_async_legacy/M016` |

## cp async legacy 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-ea88a1501800"></a>2/3/4/6/8 个 stage 分别用 wait_group(STAGES−1) 均通过随机数据检查。 | random verify (b_pipeline)；随机输入/种子、运行返回/正确性 · [STAGES=2/3/4/6/8]；workload=[STAGES=2/3/4/6/8] | `get f:cp_async_legacy/M011` |
| <a id="v-e84405b3236e"></a>重读时 .ca 的 L1 hit 为 96.88%，L2 读约 57.8K sector；.cg 约 1.23M sector，由 L2 命中。 | ncu (b_ca_cg_l1)；NCU 计数器 · workload=[tile re]，timing=[ncu] | `get f:cp_async_legacy/M012` |
| <a id="v-c5a7b7ba8484"></a>四种合法 ca/cg 宽度的逐字节填零对照全部正确。 | random cell verify (b_zfill)；随机输入/种子、逐元素/位对照、运行返回/正确性 · dimensions=[4B, 8B] | `get f:cp_async_legacy/M013` |
| <a id="v-3a37dd5d7a34"></a>以全源数据作反例，四组分别约半数字节不符，能检测 zfill。 | negative-control (b_zfill)；负对照 | `get f:cp_async_legacy/M014` |
| <a id="v-794cf1bd28fd"></a>默认 mbarrier arrive 自增期望到达数；预先计数的协议需配 .noinc，否则可能不翻相。 | run (c_mbar_arrive)；运行返回/正确性 · 完成往返 | `get f:cp_async_legacy/M015` |
| <a id="v-b509962ea47e"></a>commit/wait 使用 SB0，跨 warp 或需统一 TMA 完成时可选共享内存中的 mbarrier。 | analysis of measured；方法类别见本行报告方法/试验名 · workload=[warp handoff] | `get f:cp_async_legacy/M017` |
| <a id="v-1393e1848568"></a>从 4096 随机索引抓取 3000 行，每行 512 B，结果校验通过。 | random verify (d_gather)；随机输入/种子、运行返回/正确性 · dimensions=[512B] | `get f:cp_async_legacy/M018` |
| <a id="v-0c9945fc1586"></a>8192 token、8 个专家，每 token 512 B 的按专家重排校验通过。 | random verify (d_moe_permute)；随机输入/种子、运行返回/正确性 · dimensions=[512B] | `get f:cp_async_legacy/M019` |
| <a id="v-a5917149eda3"></a>cp.async 接 ldmatrix 再做 m16n8k16 mma.sync，128 个结果与 CPU 全部匹配。 | random verify (d_cpasync_mma)；随机输入/种子、运行返回/正确性 · [m16n8k16] | `get f:cp_async_legacy/M021` |
| <a id="v-06fce6581e48"></a>NCU 的 LSU 指令占比 ca/cg 约 23%、TMA 约 3.7%，各自 DRAM 利用约 74%。 | ncu (e4_contention)；NCU 计数器 · timing=[ncu] | `get f:cp_async_legacy/M024` |
| <a id="v-7911dbdc2307"></a>mbarrier 期望到达数与实际到达数不匹配，try_wait 挂起。 | run；运行返回/正确性 | `get f:cp_async_legacy/M027` |
| <a id="v-8f8723423853"></a>把有效长度 16 B 错报为 8 B 导致末 8 B 清零，共丢 2048 B。 | deterministic negative-control (badsrc)；负对照 · dimensions=[8B, 2048B] | `get f:cp_async_legacy/M028` |
| <a id="v-59a206e82bae"></a>小 tile 顺序读的 200 轮没有暴露竞态；该负例不足以验证同步安全性。 | negative-control comparison；负对照 · workload=[tile forward] | `get f:cp_async_legacy/M030` |

## cp async legacy 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-183d5fbfb467"></a>8 KB 单次传输 TMA 1321 cyc、cp.async 1813 cyc；两者描述符与对齐条件不同。 | clock64 timing (d_small_load_overhead)；clock64 计时、运行前后计时 · timing=[clock64]，dimensions=[8KB, 64B] | `get f:cp_async_legacy/M020` |
| <a id="v-d87ce8518940"></a>1 GiB、4 stages 的带宽，同步/ca/cg/TMA 分别为 3589/5666/5744/5476 GB/s。 | timing best-of-N (E1)；运行前后计时 · [STAGES=4]；workload=[STAGES=4]，dimensions=[1GiB, 5476 GB] | `get f:cp_async_legacy/M022` |
| <a id="v-e17f7e4cf772"></a>该探针用 2/3/4/6/8/12 stages 得到 3746/4709/5701/5777/5825/6953 GB/s；GPU3 复测未再现 st12 最优，见 reconcile_report.md:26–31；保留为原探针观测。 | timing (e2_depth_sweep)；运行前后计时、参数扫量 · [STAGES=12]；workload=[STAGES depth, STAGES=12]，dimensions=[6953 GB] | `get f:cp_async_legacy/M023` |
