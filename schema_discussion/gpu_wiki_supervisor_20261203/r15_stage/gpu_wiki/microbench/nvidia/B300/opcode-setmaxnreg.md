# setmaxnreg：按拼法选择计量窗口

寄存器在 warpgroup 间的增减涉及同步与可用预算；先确认具体目标接受所选操作，再读原机观察。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#setmaxnreg) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## setmaxnreg：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-e0f9c7655ccf"></a>`setmaxnreg.dec.sync.aligned.u32` · `USETMAXREG.DEALLOC.CTAPOOL` | 实测 latency 78 cyc | clock64 · 独立试验 f:setmaxnreg/M021 · clock64 (e1) · 资源足够的 inc 约 53 cyc，dec 约 78，成对约 100–150 cyc，计钟底数约 2 | `get i:setmaxnreg.dec.sync.aligned.u32/merged` · instruction_measured.csv:51 |
| <a id="v-a6669917151b"></a>`setmaxnreg.inc.sync.aligned.u32` · `USETMAXREG.TRY_ALLOC.CTAPOOL` | 实测 latency 53 cyc | clock64 · 独立试验 f:setmaxnreg/M021 · clock64 (e1) · 资源足够的 inc 约 53 cyc，dec 约 78，成对约 100–150 cyc，计钟底数约 2 | `get i:setmaxnreg.inc.sync.aligned.u32/merged` · instruction_measured.csv:52 |

## setmaxnreg 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-88defa1c7c2a"></a>设备字段为 65536 个 32 位寄存器/SM、65536/CTA、warp32、148 SM | 设备属性；cudaGetDeviceProperties (b_regfile_probe) · [warp=32.] | `get f:setmaxnreg/M001` |
| <a id="v-96c338245d1d"></a>各 warpgroup 每线程预算总和不能超过 warpgroup 数乘入口预算，池容量再乘 128 | 随机输入/种子、运行返回/正确性；random verify + hang-boundary (b_conserve_nwg) | `get f:setmaxnreg/M010` |
| <a id="v-b38234ab2099"></a>五组受控测试最大可行值均刚好到池总额，消费者再加 8 就挂起 | 参数扫量、运行返回/正确性；hang-boundary sweep isolated (rv_boundary_sweep) | `get f:setmaxnreg/M011` |
| <a id="v-4f8e3bcdad4f"></a>本例双参数 launch_bounds 以 65536/(最低驻留块数×线程数) 约束入口，maxnreg 显式给值 | 编译可接受性；compile | `get f:setmaxnreg/M012` |
| <a id="v-07c7fd978e07"></a>部分 warpgroup 执行属未定义；池足够的本例未报错，不能据此外推 | 负对照、运行返回/正确性；run negative-control (b_aligned) · [128 threads] | `get f:setmaxnreg/M013` |
| <a id="v-491b2bde81f7"></a>单消费者可申请上限为 min(256,WG数×入口−其余生产者总额) | 分析/估计、运行返回/正确性；derivation + verify | `get f:setmaxnreg/M015` |
| <a id="v-f5208d4e5cb1"></a>两组的 40/232 在入口128 卡住、144 成功，入口128 时消费者至多216 | 运行返回/正确性；run (c1) · [1-CTA, 2-CTA] | `get f:setmaxnreg/M016` |
| <a id="v-c24faaa8af8e"></a>总请求超过生产者释放额会让消费者永久重试 | 运行返回/正确性；run (c3) | `get f:setmaxnreg/M017` |
| <a id="v-9bb260a0973d"></a>重负载消费者的驻留从 1.00 到 1.76 CTA/SM，warp 利用从 6.34% 到 11.2% | NCU 计数器；ncu (d_occupancy) | `get f:setmaxnreg/M019` |
| <a id="v-45a235c37449"></a>该样例在入口一次重分配约百周期，置于 tile 循环会每轮重复支付 | 运行前后计时；timing (e4) | `get f:setmaxnreg/M024` |
| <a id="v-2bbbadc85a5e"></a>超池的 inc 表现为持续自旋，不能期待自动 spill 解决 | 运行返回/正确性；run | `get f:setmaxnreg/M026` |
| <a id="v-f0b9d887a078"></a>160 线程的尾部不满 warpgroup 属未定义，此次未观察到故障 | 运行返回/正确性；run (f6_boundary) | `get f:setmaxnreg/M028` |

## setmaxnreg 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-478ca77b9b82"></a>让编译器确定入口寄存器预算，双参数 launch_bounds、函数 maxnreg 或 PTX .maxnreg 可启用该指令 | SASS 静态检查；SASS cuobjdump | `get f:setmaxnreg/M002` |
| <a id="v-9e815eeb486f"></a>独立 -maxrregcount 在此例未生成规定入口预算，警告 C7508 后指令被忽略 | SASS 静态检查、编译可接受性；compile + SASS | `get f:setmaxnreg/M003` |
| <a id="v-db744997a3a3"></a>dec 的绝对目标是每线程寄存器数，USETMAXREG.DEALLOC 将富余归还 CTA 池 | SASS 静态检查；SASS cuobjdump | `get f:setmaxnreg/M004` |
| <a id="v-dc1dc582ccf6"></a>inc 的 TRY_ALLOC 加分支重试，池不足时阻塞 | SASS 静态检查；SASS cuobjdump | `get f:setmaxnreg/M005` |
| <a id="v-a8c219e2592d"></a>两侧未发单独 BAR/MEMBAR，收敛由统一指令合同承担 | SASS 静态检查；SASS cuobjdump | `get f:setmaxnreg/M006` |
| <a id="v-22151ed29d46"></a>每个 warpgroup 共 128 线程，四个 warp 必须一致执行 | SASS 静态检查、运行返回/正确性；SASS + run · [128 threads, 4 warps] | `get f:setmaxnreg/M008` |
| <a id="v-d4ca78bc06eb"></a>dec 与 inc 的寄存器均通过相同 CTA 的池转移 | SASS 静态检查、运行返回/正确性；SASS + run (b_conserve3) | `get f:setmaxnreg/M009` |
| <a id="v-f593f5f78735"></a>40/216 的双缓冲 GEMM 在三种规模均与禁用重分配的结果一致 | SASS 静态检查、随机输入/种子、运行返回/正确性；random verify + SASS (d_gemm_ws) · [K=256/512/1024] | `get f:setmaxnreg/M018` |
| <a id="v-05837c080de9"></a>资源不足的 inc 以 TRY_ALLOC 与分支忙等消耗调度机会 | SASS 静态检查；SASS (e2) | `get f:setmaxnreg/M022` |
| <a id="v-b1bedbd78cbc"></a>入口128、100 个累加器的例子中 inc 到216 将 300B 本地 spill 降至零 | 编译可接受性；ptxas resource-usage (e3_spill) | `get f:setmaxnreg/M023` |
| <a id="v-26a68842f26f"></a>生产侧降至 24 后若仍有约 80 活跃寄存器，编译器将多余量 spill，480B 栈样例未见错误 | SASS 静态检查、随机输入/种子、运行返回/正确性；SASS + random verify (f4b_corruption) | `get f:setmaxnreg/M027` |
| <a id="v-575e15b60a88"></a>12.9/13.0/13.2 对同一 sm_103a PTX 的 dec96/inc232 编码一致 | SASS 静态检查、编译可接受性；cross-ptxas SASS diff (xversion) | `get f:setmaxnreg/M029` |
| <a id="v-35e27ee9cabb"></a>sm_103a 的本测 PTX 至少 8.8，12.8 ptxas 不接受该目标，12.9 可 | 编译可接受性；ptxas | `get f:setmaxnreg/M030` |

## setmaxnreg 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-517f74b8f1d6"></a>24–256 按八递增的 30 档都通过；dec 超入口预算或非法立即数被拒 | 编译可接受性；ptxas full enumeration | `get f:setmaxnreg/M007` |
| <a id="v-36b8deaaf9a8"></a>立即数越界、非八的倍数或 dec 高于入口会在 ptxas 阶段失败 | 编译可接受性；ptxas | `get f:setmaxnreg/M025` |

## setmaxnreg 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-2cae968bbff3"></a>dec 后立即可释放，inc 成功后随后代码即可用，等待发生在资源不足的重试阶段 | SASS 静态检查；SASS | `get f:setmaxnreg/M014` |
| <a id="v-6d3ad51b9d80"></a>该依赖链内核仅由 117 到 111 µs，驻留增加的收益取决于瓶颈 | 运行前后计时；timing (d4) | `get f:setmaxnreg/M020` |

## setmaxnreg 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-b1a2eb3c9e91"></a>资源足够的 inc 约 53 cyc，dec 约 78，成对约 100–150 cyc，计钟底数约 2 | clock64 计时；clock64 (e1) | `get f:setmaxnreg/M021` |
