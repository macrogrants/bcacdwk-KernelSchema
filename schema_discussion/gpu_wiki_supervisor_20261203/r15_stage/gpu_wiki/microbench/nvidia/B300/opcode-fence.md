# fence：按拼法选择计量窗口

先选作用域与内存序，再核被等待的前序工作。背靠背 fence 和含写入的完成窗回答不同问题。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#fence) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## fence：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-3b1f46deb238"></a>`fence.acq_rel.gpu` | 实测 latency 265 clk | 原变体未单列测法 · 独立试验 f:fence/M035 · PERF slope clock64 · 单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 · f:fence/M036 · PERF · 所测 CTA 域约 8–9 clk，GPU/cluster 域约 265，普通 proxy 因所需错误/缓存操作少而居中 | `get i:fence.acq_rel.gpu/merged` · sync_async.csv:20 |
| <a id="v-f8260aeb6ada"></a>`fence.mbarrier_init.release.cluster` | 判词 sass no-barrier | 原变体未单列测法 · 独立试验 f:fence/M024 · SASS+run · mbarrier_init.release.cluster 在此只约束编译排序，CTA 的真实线程会合需 BAR.SYNC | `get i:fence.mbarrier_init.release.cluster/merged` · sync_async.csv:22 |
| <a id="v-47f6e2e6b0ce"></a>`fence.proxy.async.global` | 实测 latency 4 clk | 原变体未单列测法 · 独立试验 f:fence/M035 · PERF slope clock64 · 单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 | `get i:fence.proxy.async.global/merged` · sync_async.csv:17 |
| <a id="v-ece4fa7c756d"></a>`fence.proxy.async` | 实测 latency 145 clk；判词 necessity redundant | 原变体未单列测法 · 独立试验 f:fence/M035 · PERF slope clock64 · 单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 · 原变体未单列测法 · 独立试验 f:fence/M018 · run+SASS · 完成等待保留时，移去消费者侧 proxy fence 的多种设置均未见陈旧读 | `get i:fence.proxy.async/merged` · sync_async.csv:19、sync_async.csv:23 |
| <a id="v-efb3f2094739"></a>`fence.sc.cta` | 实测 latency 8 clk | 原变体未单列测法 · 独立试验 f:fence/M035 · PERF slope clock64 · 单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 | `get i:fence.sc.cta/merged` · sync_async.csv:18 |
| <a id="v-ca1cd22c51fd"></a>`fence.sc.sys` | 判词 latency 3976-15835 clk | 原变体未单列测法 · 独立试验 f:fence/M040 · PERF · 系统强序随竞争档次由 3976、7925、15811 至 15835 clk | `get i:fence.sc.sys/merged` · sync_async.csv:21 |

## fence：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-b210290cfd5c"></a>`fence.mbarrier_init.release.cluster;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-membar) | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 · `0a65f3c9267b91ce` | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 · `6be93978eda8a11f` | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 · `9e3ff3c935440b16` |
| <a id="v-2d848e5b29b5"></a>`fence.sc.sys;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-membar) | rc=0 · 0010: MEMBAR.SC.SYS &#124; 0020: ERRBAR &#124; 0030: CGAERRBAR &#124; 0040: CCTL.IVALL · `0e7941bbf011f495` | rc=0 · 0010: MEMBAR.SC.SYS &#124; 0020: ERRBAR &#124; 0030: CGAERRBAR &#124; 0040: CCTL.IVALL · `7fe1c470299d7d12` | rc=0 · 0010: MEMBAR.SC.SYS &#124; 0020: ERRBAR &#124; 0030: CGAERRBAR &#124; 0040: CCTL.IVALL · `53875415ffdb59cc` |

## fence 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-82a204e81813"></a>四种顺序与四种作用域共 16 组合均可用，须写作用域，普通 fence 不接受 state space | 编译可接受性；compile | `get f:fence/M001` |
| <a id="v-477efb35fb8c"></a>membar 可写 cta/gl/sys，cluster 用 fence | 编译可接受性；compile | `get f:fence/M002` |
| <a id="v-ead9f9bfec03"></a>双向 proxy fence 的 async 变体用地址空间，不能附普通 acquire/release | 编译可接受性；compile | `get f:fence/M003` |
| <a id="v-cf605248cde9"></a>membar.proxy 只支持 alias，async 需写 fence.proxy.async | 编译可接受性；compile | `get f:fence/M004` |
| <a id="v-a5e88e7dd54e"></a>mbarrier 初始化发布只有 release.cluster 的写法通过 | 编译可接受性；compile | `get f:fence/M005` |
| <a id="v-d34b0774ace9"></a>tensormap→generic 的 release 可选四个范围，acquire 需给地址及大小 | 编译可接受性；compile | `get f:fence/M006` |
| <a id="v-fb8b74f163a8"></a>所列 shared 与 async::generic 的 sync_restrict 变体通过编译 | 编译可接受性；compile | `get f:fence/M007` |
| <a id="v-6bd4dfcce4d6"></a>单 CTA 的五种初始化同步方法在六种种子上都通过，外推须保留作用域 | 运行返回/正确性；run bounded-spin · [single-CTA] | `get f:fence/M023` |
| <a id="v-b31daefcdefa"></a>2 万轮跨 CTA 消息测试均未见 stale；反转标志/数据的负对照出现陈旧读，跨域发布仍需遵守合同 | 负对照、运行返回/正确性；run negative-control | `get f:fence/M025` |
| <a id="v-806f8d1c5513"></a>生产 TMA warp 与 MMA warp 经 mbarrier 握手 | 运行返回/正确性；run | `get f:fence/M030` |
| <a id="v-80ca3e1b55cb"></a>单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 | clock64 计时、计量斜率；PERF slope clock64 · [single warp, cta=8.2, cta=9.0] | `get f:fence/M035` |
| <a id="v-1958024666ab"></a>所测 CTA 域约 8–9 clk，GPU/cluster 域约 265，普通 proxy 因所需错误/缓存操作少而居中 | 方法类别见本行报告方法/试验名；PERF | `get f:fence/M036` |
| <a id="v-b654c39b29c4"></a>34.1 clk/轮基线，加普通 proxy 为 162.8，CTA shared 为 59.6，global view 为 34.9 | 方法类别见本行报告方法/试验名；PERF throughput · [cta=59.6] | `get f:fence/M037` |
| <a id="v-a88d01b67f97"></a>148 SM 的竞争探针由约 735 clk 增至 16 CTA/SM 下 1240–1265 clk | 方法类别见本行报告方法/试验名；PERF · [SM=148, 1 CTA] | `get f:fence/M039` |
| <a id="v-5e3a98b492ae"></a>系统强序随竞争档次由 3976、7925、15811 至 15835 clk | 方法类别见本行报告方法/试验名；PERF | `get f:fence/M040` |

## fence 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-aa224ab886fe"></a>CTA 范围采用 CTA MEMBAR；GPU 与所试 cluster 路径采用 GPU MEMBAR 并带错误处理和缓存操作 | SASS 静态检查；SASS | `get f:fence/M008` |
| <a id="v-4ba2e90efe4a"></a>GPU acquire 只失效缓存，release 排空写入，acq_rel 组合两者 | SASS 静态检查；SASS | `get f:fence/M009` |
| <a id="v-228c9ab71903"></a>global proxy 只需异步全局 view 指令，shared CTA/cluster 各加 CTA/GPU 范围 MEMBAR | SASS 静态检查；SASS | `get f:fence/M010` |
| <a id="v-3e43ec732cfb"></a>ASYNC.S/G 区分共享与全局异步视图，普通线程 fence 没有这条指令 | SASS 静态检查；SASS | `get f:fence/M011` |
| <a id="v-90f803a1dc41"></a>alias fence 经 GPU/SYS 两级强序及失效；tensormap 的 GPU release 排空写入 | SASS 静态检查；SASS | `get f:fence/M012` |
| <a id="v-89705670ac6c"></a>所列 GPU/SYS/cluster 通用强序/发布路径伴随错误屏障；acquire 单独路径另见 M009 | SASS 静态检查；SASS | `get f:fence/M013` |
| <a id="v-85cfe056fe30"></a>membar.cta/gl/sys 的受测编码与相应 fence.sc 完全相同 | SASS 静态检查；SASS | `get f:fence/M014` |
| <a id="v-eafa361c90b4"></a>连续五次 async proxy fence 未被合并，五次对应十条 SASS | SASS 静态检查；SASS | `get f:fence/M015` |
| <a id="v-3caa642427ea"></a>改变 -O0 至 -O3，受测 fence 的指令数量相同 | SASS 静态检查；SASS | `get f:fence/M016` |
| <a id="v-d69ac19b57d7"></a>单 CTA 先同步再用 async store 时，加删显式 fence 均通过；内存模型的 generic→async 发布仍须遵守 | SASS 静态检查、运行返回/正确性；run+SASS · [single CTA, single-CTA] | `get f:fence/M022` |
| <a id="v-2a863a24f2a1"></a>mbarrier_init.release.cluster 在此只约束编译排序，CTA 的真实线程会合需 BAR.SYNC | SASS 静态检查、运行返回/正确性；SASS+run | `get f:fence/M024` |
| <a id="v-d8eae60ed411"></a>cluster release arrive 已包含发布 fence 与信号；relaxed 只有信号，wait 再失效缓存 | SASS 静态检查；SASS | `get f:fence/M026` |
| <a id="v-f389db40bcc2"></a>若使用 relaxed arrive，需另行提供跨 CTA 所需发布顺序 | SASS 静态检查、运行返回/正确性；SASS+run | `get f:fence/M027` |
| <a id="v-6e7f9015406d"></a>cluster 上下文里的初始化 fence 也未发独立 fence，约束 init 在 relaxed arrive 之前 | SASS 静态检查；SASS | `get f:fence/M028` |
| <a id="v-0288402eec2a"></a>该深流水没有逐 stage proxy fence | SASS 静态检查；SASS | `get f:fence/M031` |
| <a id="v-bcaca2c8e797"></a>以 L2 为目标的 tensor 预取未生成 SMEM 可见性 fence | SASS 静态检查；SASS | `get f:fence/M032` |
| <a id="v-0708ab8deaff"></a>两个 TMEM load 间加 tcgen05.fence 的代码与原样相同；proxy.async 加的是独立共享视图路径 | SASS 静态检查、运行返回/正确性；SASS+run | `get f:fence/M033` |
| <a id="v-c233b2d9ec2b"></a>MMA 写 TMEM 后读的顺序由 TCGEN 的提交、排序、scoreboard 负责 | SASS 静态检查、运行返回/正确性；SASS+run | `get f:fence/M034` |
| <a id="v-d020db5abc65"></a>shared::cta 的 sync_restrict 可把 cluster release 降成 CTA MEMBAR 加 ASYNC.S，三种种子的 DSMEM 检查通过 | SASS 静态检查、运行返回/正确性；SASS+run | `get f:fence/M041` |
| <a id="v-a1eed6d479b9"></a>跨 CTA 错用 CTA fence 本机 2 万轮无陈旧读，其编码作用域不足以给出跨 CTA 保证 | SASS 静态检查、运行返回/正确性；run+SASS | `get f:fence/M043` |
| <a id="v-368f348b8dd6"></a>描述符缓存失效使用 tensormap::generic acquire，数据用的 async proxy fence 无法替代 | SASS 静态检查；SASS | `get f:fence/M044` |

## fence 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-7cdce694c425"></a>TMA 到 SMEM 后经事务完成、parity 等待及显式 fence 的泛型读零错 | 随机输入/种子、运行返回/正确性；run random BF16 | `get f:fence/M017` |
| <a id="v-aa6ed7886c5c"></a>完成等待保留时，移去消费者侧 proxy fence 的多种设置均未见陈旧读 | SASS 静态检查、运行返回/正确性；run+SASS · 完成往返 | `get f:fence/M018` |
| <a id="v-f946724232b1"></a>去掉 mbarrier 等待后出现约 3.3–4.3 万个错误，多数来自预置哨兵 | 负对照、运行返回/正确性；run negative-control | `get f:fence/M019` |
| <a id="v-9b658ed8955e"></a>未显式请求时编译器在生产侧插入一个 ASYNC.S，消费者等待后无 fence 仍正确 | SASS 静态检查、运行返回/正确性；SASS+run | `get f:fence/M020` |
| <a id="v-b64c131884f8"></a>该读方向消费者侧省去 fence 的观测，成立于有事务完成等待和生产发布的路径 | SASS 静态检查、运行返回/正确性；SASS+run | `get f:fence/M021` |
| <a id="v-fda109896c53"></a>真实 TMA→MMA 序列约 18 次载入共用初始化区一次 ASYNC.S，消费靠事务完成等待 | SASS 静态检查、运行返回/正确性；run+SASS | `get f:fence/M029` |
| <a id="v-bd46316a51df"></a>两 CTA multicast TMA 各自 group1 MMA，三种额外 fence 设置均 8192/8192 正确，有每 CTA 的事务等待 | 运行返回/正确性；run · [2-CTA] | `get f:fence/M042` |

## fence 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-fc1bba96a37d"></a>GPU 范围排空可阻塞后续发射，单纯 global view 在该循环里几乎被掩盖 | 方法类别见本行报告方法/试验名；PERF | `get f:fence/M038` |

## fence.mbarrier_init.release.cluster 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-361212ce8e3a"></a>`fence.mbarrier_init.release.cluster` | 空标本完整反汇编 0x0 LDC、0x10 NOP、0x20 EXIT；没有待初始化/消费者，无法把 NOP 时长指定给 release.cluster。 | `原字段复核；原字段复核` · `get i:fence.mbarrier_init.release.cluster/merged` |

## fence.sc.sys 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-bdc2fbfb5e26"></a>`fence.sc.sys` | MEMBAR.ALL.CTA 的资源间隔和 drain 实验与 MEMBAR.SC.SYS/ERRBAR/CGAERRBAR 的 scope 与强度各异。 | `mechtree.w7.svc.fence.membar_cta；membar_fence_drain.b300.v1` · `get i:fence.sc.sys/merged` |
