# mbarrier：按拼法选择计量窗口

同步代价依参与者、phase、arrival 和预期传输字节。先核进展条件，再用所需的到达或等待窗口。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#mbarrier) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## mbarrier：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-6f4bcba32037"></a>`mbarrier-pingpong` | 实测 round-trip 487 cyc | 原变体未单列测法 · 独立试验 f:mbarrier/M056 · clock64 · 纯握手往返每 stage 约 487 clk/240ns，增加级数隐藏等待而不缩短单握手 | `get i:mbarrier-pingpong/merged` · sync_async.csv:7 |
| <a id="v-1e55732cd77f"></a>`mbarrier.arrive-concurrent` | 实测 scaling 73 cyc | 原变体未单列测法 · 独立试验 f:mbarrier/M053 · clock64 · 同一 barrier 的并发到达从 32 线程约 16 clk 到 1024 线程约 73 clk | `get i:mbarrier.arrive-concurrent/merged` · sync_async.csv:10 |
| <a id="v-3645c265fcd7"></a>`mbarrier.arrive.expect_tx` | 实测 latency 24 cyc | 原变体未单列测法 · 独立试验 f:mbarrier/M019 · run random bytes · arrive.expect_tx 同时贡献一次到达并登记本代事务字节 · f:mbarrier/M021 · run random · 相位翻转需要到达数和剩余事务字节两者同时归零 · f:mbarrier/M051 · clock64 · 登记事务字节的 arrive 与普通 arrive 在本计时等价 | `get i:mbarrier.arrive.expect_tx/merged` · sync_async.csv:4 |
| <a id="v-de5846888f56"></a>`mbarrier.arrive.shared::cluster` | 判词 semantics remote-arrive | 原变体未单列测法 · 独立试验 f:mbarrier/M036 · run random payload · follower 对映射过的 leader 地址作 cluster arrive，leader 用本地 wait · f:mbarrier/M037 · compile matrix + run · 没有远端 try_wait/test_wait 指令，消费者应等待自身 CTA 的对象 | `get i:mbarrier.arrive.shared::cluster/merged` · sync_async.csv:9 |
| <a id="v-9b8bfb605625"></a>`mbarrier.arrive` | 实测 latency 24 cyc | 原变体未单列测法 · 独立试验 f:mbarrier/M050 · clock64 amortized loop · 单线程 clock64 中 init 约 46、arrive/expect_tx/complete_tx 各 24、未就绪 test_wait 26 clk · f:mbarrier/M016 · run · arrive 按线程计数，T 个线程各一次正好完成 init(T) | `get i:mbarrier.arrive/merged` · sync_async.csv:3 |
| <a id="v-57d84fba3f15"></a>`mbarrier.init` | 实测 latency 46 cyc | 原变体未单列测法 · 独立试验 f:mbarrier/M050 · clock64 amortized loop · 单线程 clock64 中 init 约 46、arrive/expect_tx/complete_tx 各 24、未就绪 test_wait 26 clk | `get i:mbarrier.init/merged` · sync_async.csv:2 |
| <a id="v-d3fcad9f2305"></a>`mbarrier.test_wait.parity` | 实测 latency 50 cyc | 原变体未单列测法 · 独立试验 f:mbarrier/M028 · clock64 · test_wait 立即返回，重复调用会热轮询；有的单步未就绪计时仅 26 clk | `get i:mbarrier.test_wait.parity/merged` · sync_async.csv:6 |
| <a id="v-8d48612644c5"></a>`mbarrier.try_wait.parity` | 实测 latency-suspend 7772 cyc | 原变体未单列测法 · 独立试验 f:mbarrier/M027 · clock64 latency · 未就绪 try_wait 一次约 7772 clk 后返假，就绪时约 50 clk | `get i:mbarrier.try_wait.parity/merged` · sync_async.csv:5 |
| <a id="v-bb6c75a76b3b"></a>`mbarrier` | 实测 max-per-cta 29040 count | 原变体未单列测法 · 独立试验 f:mbarrier/M055 · run · opt-in 232448B 给容量推算 29056 个，实际 29040 个工作 | `get i:mbarrier/merged` · sync_async.csv:8 |

## mbarrier：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-3c1865b8ae46"></a>`mbarrier.arrive.release.cluster.shared::cluster.b64 _, [r1];`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-mbarrier-arrive) | rc=0 · 0020: MEMBAR.ALL.CTA &#124; 0030: MEMBAR.ALL.GPU &#124; 0040: ERRBAR &#124; 0050: CGAERRBAR &#124; 0060: SYNCS.ARRIVE.TRANS64.RED.A1T0 RZ, [UR4], RZ · `e4d1b4e227056bb5` | rc=0 · 0020: MEMBAR.ALL.CTA &#124; 0030: MEMBAR.ALL.GPU &#124; 0040: ERRBAR &#124; 0050: CGAERRBAR &#124; 0060: SYNCS.ARRIVE.TRANS64.RED.A1T0 RZ, [UR4], RZ · `1fe3572a044d3c51` | rc=0 · 0020: MEMBAR.ALL.CTA &#124; 0030: MEMBAR.ALL.GPU &#124; 0040: ERRBAR &#124; 0050: CGAERRBAR &#124; 0060: SYNCS.ARRIVE.TRANS64.RED.A1T0 RZ, [UR4], RZ · `895a60947fbdcb92` |

## mbarrier 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-1dc8104d37a5"></a>.shared 与 .shared::cta 在探针的编码相同 | SASS 静态检查、编译可接受性；compile+SASS | `get f:mbarrier/M001` |
| <a id="v-ad787da4fc8e"></a>初始化、失效、到达、事务完成、相位查询各有不同 SYNCS opcode；try_wait 带 TRYWAIT 位 | SASS 静态检查；SASS (cuobjdump) | `get f:mbarrier/M006` |

## mbarrier 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-0c4467a9e5ab"></a>远端 cluster 地址可用于到达/事务/退出计数等，初始化、废止和等待限本地 | 编译可接受性；compile matrix | `get f:mbarrier/M002` |
| <a id="v-c0cb7e7a06b9"></a>普通项各一条 SASS，带 ticks 的尝试等待包括 TRYWAIT、NANOSLEEP 和复查 | SASS 静态检查；SASS | `get f:mbarrier/M007` |
| <a id="v-4549b99c0df5"></a>没有远端 try_wait/test_wait 指令，消费者应等待自身 CTA 的对象 | 编译可接受性、运行返回/正确性；compile matrix + run | `get f:mbarrier/M037` |
| <a id="v-0cecfd5d7004"></a>随机 TMA 强制按完整字节数登记，带完成通知的读入后等待，再读 SMEM，零错 | 运行返回/正确性；run real TMA | `get f:mbarrier/M040` |
| <a id="v-d896033852b0"></a>消费者等待 TMA 完成约 890 clk，返回后数据正确 | clock64 计时；clock64 | `get f:mbarrier/M042` |
| <a id="v-aa41f9119d3b"></a>TMA 消费侧的事务等待提供可见性，初始化向异步代理发布仍有对应排序要求 | SASS 静态检查、运行返回/正确性；run+SASS | `get f:mbarrier/M044` |
| <a id="v-8149d875b3e6"></a>MMA、commit、等待后读取 TMEM，三个种子各 8192/8192 | 运行返回/正确性；run · 完成往返 | `get f:mbarrier/M046` |
| <a id="v-b7ed6343ed4c"></a>纯握手往返每 stage 约 487 clk/240ns，增加级数隐藏等待而不缩短单握手 | clock64 计时；clock64 · 完成往返 | `get f:mbarrier/M056` |
| <a id="v-d28c5645d34b"></a>synccheck 未能报告错相位的逻辑等待，地址错误可由 memcheck 查 | 运行返回/正确性；sanitizer + run | `get f:mbarrier/M058` |
| <a id="v-d22f5a6d2509"></a>等待错误 parity 可一直不结束 | 负对照、运行返回/正确性；run negative-control (bounded spin) | `get f:mbarrier/M059` |

## mbarrier 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-0ae61126e70e"></a>远端 arrive 须将返回端写为丢弃，不能取本地 token | 编译可接受性；compile | `get f:mbarrier/M003` |
| <a id="v-e39d12f159ff"></a>退出用 arrive_drop、带下划线，本地形式有返回 token | 编译可接受性；compile | `get f:mbarrier/M004` |
| <a id="v-c7337f03f900"></a>共享对象为八字节且须 8B 对齐 | 负对照、运行返回/正确性；run negative-control | `get f:mbarrier/M005` |
| <a id="v-ad2ed58a0956"></a>初始化 N 表示每代须满足 N 次到达，2–15 的随机检查直到末次才换代 | 随机输入/种子、运行返回/正确性；run random | `get f:mbarrier/M008` |
| <a id="v-b3321736426f"></a>初始当前相位为 0；查询相位 P 返回该 P 是否已完成，随后交替 | 运行返回/正确性；run test_wait probe · 完成往返 | `get f:mbarrier/M009` |
| <a id="v-62793d9eba37"></a>init(0) 在本例立即完成，随后再 arrive 会因下溢报错 | 负对照、运行返回/正确性；run negative-control (isolated launch) | `get f:mbarrier/M010` |
| <a id="v-83ce9112e774"></a>再次 init 抹去未完成的旧计数，回到新相位 0 | 运行返回/正确性；run | `get f:mbarrier/M011` |
| <a id="v-fbbac2a2829b"></a>inval 废止对象后可在原地址重新初始化 | 运行返回/正确性；run | `get f:mbarrier/M012` |
| <a id="v-a10a8eaa137b"></a>单次普通到达减一，返回 token 可读操作前的 pending 数 | 运行返回/正确性；run + pending_count token | `get f:mbarrier/M014` |
| <a id="v-cc0c1fe3d2f3"></a>一次显式 count=M 可抵 M 次到达 | 随机输入/种子、运行返回/正确性；run random | `get f:mbarrier/M015` |
| <a id="v-257ef170d236"></a>arrive 按线程计数，T 个线程各一次正好完成 init(T) | 运行返回/正确性；run | `get f:mbarrier/M016` |
| <a id="v-e32922851c8d"></a>arrive_drop 本代贡献一个到达，从下一代起永久减一名参与者 | 随机输入/种子、运行返回/正确性；run random N | `get f:mbarrier/M018` |
| <a id="v-068374520fb1"></a>arrive.expect_tx 同时贡献一次到达并登记本代事务字节 | 随机输入/种子、运行返回/正确性；run random bytes | `get f:mbarrier/M019` |
| <a id="v-5c7ed353f67d"></a>complete_tx 按交付字节计入，真实带 complete_tx::bytes 的 TMA 自动触发 | 运行返回/正确性；run | `get f:mbarrier/M020` |
| <a id="v-4eef5099357d"></a>相位翻转需要到达数和剩余事务字节两者同时归零 | 随机输入/种子、运行返回/正确性；run random | `get f:mbarrier/M021` |
| <a id="v-413c677e2f0d"></a>多个 expect_tx 的字节量相加 | 运行返回/正确性；run | `get f:mbarrier/M022` |
| <a id="v-68c7960c6707"></a>交付不足或跨过预期字节的两个错误设置均不能完成 | 负对照、运行返回/正确性；run negative-control (dunder/dover, bounded spin) | `get f:mbarrier/M023` |
| <a id="v-db2ba079bfff"></a>TMA 的计量单位是字节，32×64×4 一块为 8192B，逐元素无错 | 随机输入/种子、运行返回/正确性；run real TMA random tensor | `get f:mbarrier/M024` |
| <a id="v-fe8eb299a3ce"></a>try_wait.parity(P) 在当前 parity 已异于 P 时成功，消费者每轮翻转跟踪位 | clock64 计时、随机输入/种子、运行返回/正确性；run random N + clock64 | `get f:mbarrier/M025` |
| <a id="v-eb88f9d481e9"></a>try_wait 与 test_wait 判据相同，挂起行为不同 | 运行返回/正确性；run | `get f:mbarrier/M026` |
| <a id="v-04ffc364987a"></a>未就绪 try_wait 一次约 7772 clk 后返假，就绪时约 50 clk | clock64 计时；clock64 latency | `get f:mbarrier/M027` |
| <a id="v-313fe40d0858"></a>test_wait 立即返回，重复调用会热轮询；有的单步未就绪计时仅 26 clk | clock64 计时；clock64 | `get f:mbarrier/M028` |
| <a id="v-ae03f3452035"></a>ticks 从零扫至一百万仍约 7.7–7.9k clk，带参数形态生成三条 SASS | clock64 计时；clock64 | `get f:mbarrier/M029` |
| <a id="v-30b17c7c21a6"></a>旧 parity 的完成信号仅在下一次同 parity 回绕前有效 | 运行返回/正确性；run | `get f:mbarrier/M030` |
| <a id="v-4346412fd3df"></a>S 级 ring 用两组 S 个 load/free barrier，空槽初始需预先 arrive | 随机输入/种子、host/CPU 参考、运行返回/正确性；run random+host ref | `get f:mbarrier/M031` |
| <a id="v-225405a496c3"></a>STAGES1–5 及两级深 K512–2048 均可正确，之前卡住源于软件相位跟踪 | 随机输入/种子、host/CPU 参考、运行返回/正确性；run multi-seed+host ref · [STAGES=1..5, STAGES=2] | `get f:mbarrier/M032` |
| <a id="v-14586e2decc6"></a>每槽分别维护 load/free 相位，用后翻位；persistent 跨 tile 继续累计 | 运行返回/正确性；run | `get f:mbarrier/M033` |
| <a id="v-61cfa23df48f"></a>两级以上误用全局单相位会读未就绪槽，导致错误或卡住 | 负对照、运行返回/正确性；run negative-control | `get f:mbarrier/M034` |
| <a id="v-cdb258df9952"></a>普通共享写、arrive、wait、读的跨线程发布在多种种子通过 | 运行返回/正确性；run | `get f:mbarrier/M035` |
| <a id="v-d42db9a79f92"></a>follower 对映射过的 leader 地址作 cluster arrive，leader 用本地 wait | 随机输入/种子、运行返回/正确性；run random payload | `get f:mbarrier/M036` |
| <a id="v-a72c40767a2d"></a>远端写随机负载后 arrive，leader 在本地 wait 后读回正确值 | 随机输入/种子、运行返回/正确性；run random payload | `get f:mbarrier/M038` |
| <a id="v-05597fd2d41b"></a>整组会合用 cluster barrier；计数、事务字节及定向通知用 mbarrier | 运行返回/正确性；run | `get f:mbarrier/M039` |
| <a id="v-591227262146"></a>本例 expect_tx 放在 TMA 发起前后均通过，两者都在消费者 wait 前 | 运行返回/正确性；run mode0/mode1 | `get f:mbarrier/M041` |
| <a id="v-02aec52d9e35"></a>两个 8192B TMA 共用一个对象，登记 16384B 后两 tile 都正确 | 运行返回/正确性；run end-to-end | `get f:mbarrier/M043` |
| <a id="v-5abb1c871249"></a>commit 在本线程先前 MMA 完成后贡献一个到达，配 init(1) | 随机输入/种子、运行返回/正确性；run random BF16 GEMM · 完成往返 | `get f:mbarrier/M045` |
| <a id="v-a41fd7f1ae80"></a>一个 kernel 内可用独立对象分别记 TMA 字节和 MMA 完成 | 运行返回/正确性；run | `get f:mbarrier/M047` |
| <a id="v-d2c60b6f1bf7"></a>单 tile 加删 after_thread_sync 都通过，commit 本身跟踪完成 | 负对照、运行返回/正确性；run negative-control · 完成往返 | `get f:mbarrier/M048` |
| <a id="v-2915a8d9fbd0"></a>TMA、MMA、尾声完整链通过对照 | 运行返回/正确性；run | `get f:mbarrier/M049` |
| <a id="v-73278743b835"></a>单线程 clock64 中 init 约 46、arrive/expect_tx/complete_tx 各 24、未就绪 test_wait 26 clk | clock64 计时；clock64 amortized loop · [single-thread] | `get f:mbarrier/M050` |
| <a id="v-faa37a126a9f"></a>登记事务字节的 arrive 与普通 arrive 在本计时等价 | clock64 计时；clock64 | `get f:mbarrier/M051` |
| <a id="v-140282565289"></a>同一 barrier 的并发到达从 32 线程约 16 clk 到 1024 线程约 73 clk | clock64 计时；clock64 | `get f:mbarrier/M053` |
| <a id="v-9e9988871a3e"></a>每对象占共享内存 8B，容量和驻留受 SMEM 配置约束 | 运行返回/正确性；run | `get f:mbarrier/M054` |
| <a id="v-63cae5fb1050"></a>opt-in 232448B 给容量推算 29056 个，实际 29040 个工作 | 运行返回/正确性；run | `get f:mbarrier/M055` |
| <a id="v-477ee5e8bd3a"></a>至多 256 对象时 32 块/SM，4096 时 6 块，至少 16384 时此配置占用查询返回 0 | 运行返回/正确性；run · [N=4096] | `get f:mbarrier/M057` |
| <a id="v-8edfb6cc223f"></a>应 arrive 的一部分线程跳过时计数不归零 | 负对照、运行返回/正确性；run negative-control | `get f:mbarrier/M061` |
| <a id="v-a316de70b93a"></a>对象已 inval 后继续用属未定义，这次未崩溃 | 运行返回/正确性；run | `get f:mbarrier/M062` |

## mbarrier 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-14b7e28a797e"></a>未初始化时等待不换代，直接 arrive 报 launch 失败 | 负对照、运行返回/正确性；run negative-control | `get f:mbarrier/M013` |
| <a id="v-1c39228a2855"></a>并发超额到达会失败，顺序多次可以正常跨代 | 负对照、运行返回/正确性；run negative-control | `get f:mbarrier/M017` |
| <a id="v-0c000ecf7417"></a>将非共享地址传入对象操作报非法访存 | 负对照、运行返回/正确性；run negative-control | `get f:mbarrier/M060` |

## mbarrier 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-e5456845e3d0"></a>远端与本地 arrive 的发射端约 24 clk，不含远端完成 | clock64 计时；clock64 | `get f:mbarrier/M052` |

## mbarrier.arrive.shared::cluster 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-534c3b2b49ea"></a>`mbarrier.arrive.shared::cluster` | 87.78 cycles 是扣除开销后的 phase-completion→waiter release；该远端 arrive 的发起、参与和地址独立。 | `mechtree.w1.mbarrier.release；原字段复核` · `get i:mbarrier.arrive.shared::cluster/merged` |
