# named barrier：按拼法选择计量窗口

CTA 屏障要核 barrier 编号、到达线程数和实际等待者；减少参与者会改变同步范围。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](warp-collectives.md#bar-arrive) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## named barrier：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-6429508de826"></a>`bar.arrive` | 实测 latency 29 cyc | 原变体未单列测法 · 独立试验 f:named_barrier/M024 · clock64 · 不等待的 arrive 在至多 256 人的组约 29 clk | `get i:bar.arrive/merged` · sync_async.csv:12 |
| <a id="v-abe7d22399ca"></a>`bar.sync-subset` | 实测 speedup 58.9 x | 原变体未单列测法 · 独立试验 f:named_barrier/M022 · clock64 · K200 时把重工作 warp 排除在同步组外，4.03M 降至 68K clk，约 58.9 倍 | `get i:bar.sync-subset/merged` · sync_async.csv:13 |
| <a id="v-6d134475a5ba"></a>`bar.sync` | 实测 latency 38 cyc；实测 id-space 16 count | 原变体未单列测法 · 独立试验 f:named_barrier/M025 · clock64 · 256 人的立即数和默认方式约 38 clk，寄存器 count 约 50 clk · 原变体未单列测法 · 独立试验 f:named_barrier/M007 · run random + deterministic neg-control · 16 个独立 ID 并用，1024 项交换零错 · f:named_barrier/M010 · compile · 立即 ID 合法范围 0–15，达到 16 即编译失败 | `get i:bar.sync/merged` · sync_async.csv:11、sync_async.csv:14 |
| <a id="v-c253bae9e675"></a>`bar.warp.sync` | 实测 sass-cost 0 instr | 原变体未单列测法 · 独立试验 f:named_barrier/M005 · SASS · 编译器在所测已收敛路径消去 warp barrier；与跨线程内存依赖/真实重收敛分开 | `get i:bar.warp.sync/merged` · sync_async.csv:16 |
| <a id="v-e9f84194a53e"></a>`barrier.red.popc.u32` | 判词 semantics pass | 原变体未单列测法 · 独立试验 f:named_barrier/M031 · run random 0/1 predicate · barrier.red 一起完成屏障与 popc/AND/OR，该例真值计数 120 | `get i:barrier.red.popc.u32/merged` · sync_async.csv:15 |

## named barrier：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-7b7e2dce92cb"></a>`bar.red.popc.u32 r0, 0, p;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-bar) | rc=0 · 0030: ISETP.NE.U32.AND P0, PT, RZ, UR4, PT &#124; 0050: BAR.RED.POPC.DEFER_BLOCKING 0x0, P0 &#124; 0060: B2R.RESULT R5 · `b7df401d04bf4605` | rc=0 · 0030: ISETP.NE.U32.AND P0, PT, RZ, UR4, PT &#124; 0050: BAR.RED.POPC.DEFER_BLOCKING 0x0, P0 &#124; 0060: B2R.RESULT R5 · `0424da96f2baffe8` | rc=0 · 0030: ISETP.NE.U32.AND P0, PT, RZ, UR4, PT &#124; 0050: BAR.RED.POPC.DEFER_BLOCKING 0x0, P0 &#124; 0060: B2R.RESULT R5 · `35d82d6cf0256e04` |

## named barrier 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-74d45e48a266"></a>bar 与 barrier 的 CTA 同义写法及阻塞、到达、谓词归约形式可编译 | SASS 静态检查、编译可接受性；compile+SASS | `get f:named_barrier/M001` |
| <a id="v-617f50fa5e17"></a>sm_103/13.2 的同步、到达、计数归约分别映射 BAR.SYNC、BAR.ARV、BAR.RED.POPC | SASS 静态检查；SASS | `get f:named_barrier/M003` |
| <a id="v-569c691c1e76"></a>ID 和 count 可从运行时寄存器提供 | SASS 静态检查；SASS | `get f:named_barrier/M004` |
| <a id="v-ba3750b3b4fe"></a>12.9/13.2 的已测 BAR 族机器码一致 | SASS 静态检查；SASS cross-version | `get f:named_barrier/M006` |
| <a id="v-d39c82f65ef3"></a>ID0 的全 CTA 默认同步与 __syncthreads 生成码及交换结果一致 | SASS 静态检查、运行返回/正确性；SASS+run | `get f:named_barrier/M008` |
| <a id="v-68dc698ed7ad"></a>命名 barrier 有 16 个 CTA 槽、无 token，mbarrier 用 64 位共享对象并跟踪事务字节 | SASS 静态检查；SASS | `get f:named_barrier/M018` |
| <a id="v-53852ebfdc76"></a>立即 count=0 的 sync 被折叠为省略 count 的全 CTA 形态 | SASS 静态检查；SASS | `get f:named_barrier/M032` |
| <a id="v-a87c732e91cc"></a>寄存器零计数的 sync 在本探针可立即释放，和立即数零的生成码不同 | SASS 静态检查、运行返回/正确性；SASS + run | `get f:named_barrier/M033` |

## named barrier 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-106ee9bba6ea"></a>warp 同步拼写为 bar.warp.sync，barrier.warp.sync 被拒 | 编译可接受性；compile | `get f:named_barrier/M002` |
| <a id="v-c05203913d70"></a>16 个独立 ID 并用，1024 项交换零错 | 随机输入/种子、负对照、运行返回/正确性；run random + deterministic neg-control | `get f:named_barrier/M007` |
| <a id="v-e3038feb4315"></a>同一 ID 可在释放后自动复位，三阶段交换通过 | 运行返回/正确性；run | `get f:named_barrier/M009` |
| <a id="v-ba7a9b996740"></a>count=64 只同步两个 warp，其他 warp 可跳过 | 运行返回/正确性；run + timeout | `get f:named_barrier/M011` |
| <a id="v-ee2f334cc5ae"></a>要求的线程数大于实际到达时不能释放 | 负对照、运行返回/正确性；run negative-control + timeout | `get f:named_barrier/M012` |
| <a id="v-15f78971eb3a"></a>要求数小于实际到达可提前换代，64 人用 32 计数的消费者 32 项全错 | 负对照、运行返回/正确性；run negative-control | `get f:named_barrier/M013` |
| <a id="v-83a5cec136fc"></a>立即 33/48 被拒，寄存器 48 在运行时报错；count 须为整 warp | 编译可接受性、运行返回/正确性；compile + run | `get f:named_barrier/M014` |
| <a id="v-1a45a9c4cf8b"></a>128/64/64 人的三个不同 ID 可同时正确交换 | 随机输入/种子、运行返回/正确性；run random | `get f:named_barrier/M015` |
| <a id="v-5a70bea1d478"></a>生产者 arrive 与消费者 sync 各 32 人，共同满足 64 的一次握手 | 随机输入/种子、负对照、运行返回/正确性；run random + deterministic neg-control | `get f:named_barrier/M017` |
| <a id="v-84d47be549ea"></a>生产/计算/写出三 warp 用八个命名 barrier 组成双缓冲，2048 项均正确 | 随机输入/种子、运行返回/正确性；run random | `get f:named_barrier/M019` |
| <a id="v-df4f986a597d"></a>相同转换的子组同步与全 CTA 同步输出都匹配参考 | 随机输入/种子、运行返回/正确性；run random | `get f:named_barrier/M021` |
| <a id="v-05f589a3fe13"></a>K200 时把重工作 warp 排除在同步组外，4.03M 降至 68K clk，约 58.9 倍 | clock64 计时；clock64 · [K=200] | `get f:named_barrier/M022` |
| <a id="v-8f4b1b36b0d7"></a>32/64/128/256/512/1024 个参与者分别为 36/38/42/50/66/98 clk/op | clock64 计时；clock64 amortized | `get f:named_barrier/M023` |
| <a id="v-43ffd06db837"></a>256 人的立即数和默认方式约 38 clk，寄存器 count 约 50 clk | clock64 计时；clock64 | `get f:named_barrier/M025` |
| <a id="v-0e13dbdd73f6"></a>运行时超界 ID 的实测按低四位别名，20/36 都落到槽 4 | 编译可接受性、运行返回/正确性；compile + run | `get f:named_barrier/M027` |
| <a id="v-4611be290c4a"></a>部分 warp 到达属于未定义用法，synccheck 报分歧，即使本次未卡 | 运行返回/正确性；run + sanitizer · [32-lane] | `get f:named_barrier/M028` |
| <a id="v-a4a54fcbb698"></a>生产者单独 arrive 后直接退出可能导致后续消费者永远等不到 | 运行返回/正确性；run + timeout | `get f:named_barrier/M029` |
| <a id="v-b0be8888a8aa"></a>同时工作的子组共享同一个 ID 导致 64/64 错，工具未报告 | 负对照、运行返回/正确性；run negative-control + sanitizer | `get f:named_barrier/M030` |
| <a id="v-3540eab2b200"></a>barrier.red 一起完成屏障与 popc/AND/OR，该例真值计数 120 | 随机输入/种子、运行返回/正确性；run random 0/1 predicate | `get f:named_barrier/M031` |
| <a id="v-2781053131b5"></a>本例零计数同步后，同 ID 的全 CTA 同步可正常工作 | 运行返回/正确性；run | `get f:named_barrier/M035` |

## named barrier 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-146a25899f93"></a>编译器在所测已收敛路径消去 warp barrier；与跨线程内存依赖/真实重收敛分开 | SASS 静态检查；SASS | `get f:named_barrier/M005` |
| <a id="v-5e20de44b7ef"></a>arrive 可继续执行，sync 会等待，对照中只有后者卡住 | 运行返回/正确性；run + timeout | `get f:named_barrier/M016` |
| <a id="v-82124be6de5c"></a>去掉空槽反压后发生跨代等待，生产失去限速 | 负对照、运行返回/正确性；run negative-control | `get f:named_barrier/M020` |
| <a id="v-92b28cadf8dc"></a>不等待的 arrive 在至多 256 人的组约 29 clk | clock64 计时；clock64 · [256 threads] | `get f:named_barrier/M024` |
| <a id="v-9b972d232765"></a>子集同步既减去等待无关 warp 的耗时，也可降低参与计数相关的固定成本 | clock64 计时；clock64 | `get f:named_barrier/M026` |

## named barrier 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-646ff5fd15f8"></a>立即 ID 合法范围 0–15，达到 16 即编译失败 | 编译可接受性；compile | `get f:named_barrier/M010` |
| <a id="v-5734f505e224"></a>arrive 的 count=0 即使是立即数也触发运行时非法指令 | 运行返回/正确性；run | `get f:named_barrier/M034` |

## barrier.red.popc.u32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-9a33c05ee25d"></a>`barrier.red.popc.u32` | 外部的 BAR.SYNC arrival/释放时窗，与本地 BAR.RED.POPC + B2R.RESULT 的参与规约和结果消费不同。 | `cta_barrier_release.b300.v1；原字段复核` · `get i:barrier.red.popc.u32/merged` |
