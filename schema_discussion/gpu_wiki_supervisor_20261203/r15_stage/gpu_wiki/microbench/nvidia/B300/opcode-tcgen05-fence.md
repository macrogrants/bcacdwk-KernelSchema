# tcgen05 fence：按拼法选择计量窗口

先确定 fence 位于线程同步之前或之后，并从实际 SASS 确认后端是否保留了它。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#tcgen05-fence) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 fence：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-4f0300d637c0"></a>`tcgen05.fence` | 判词 necessity not-required | 原变体未单列测法 · 独立试验 f:tcgen05_fence/M023 · J.3 · SMEM→TMEM copy 后 M128N64K16 BF16 MMA，有 commit+mbar 时加删 fence 均 8192/8192 | `get i:tcgen05.fence/merged` · sync_async.csv:52 |
| <a id="v-b75a0dfe56c3"></a>`tcgen05.fence::after_thread_sync` | 判词 semantics acquire | 原变体未单列测法 · 独立试验 f:tcgen05_fence/M018 · SASS + placement + OSS usage + PTX §9.7.17.11.1 · before 在生产者同步前发布，after 在消费者同步后获取 | `get i:tcgen05.fence::after_thread_sync/merged` · sync_async.csv:51 |
| <a id="v-14699c926680"></a>`tcgen05.fence::before_thread_sync` | 实测 latency 2.4 clk（完成往返） | 原变体未单列测法 · 独立试验 f:tcgen05_fence/M009 · H1/H2 clock64 slope · before 约 2.4 clk，after 约 2.4–3，CTA MEMBAR 对照 8 · f:tcgen05_fence/M010 · H2/G1 · 有待完成 load 时 fence 自身约 2 clk，约 110 clk 的停顿在消费寄存器处 | `get i:tcgen05.fence::before_thread_sync/merged` · sync_async.csv:50 |

## tcgen05 fence：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-f1a0b8180c4b"></a>`tcgen05.fence::before_thread_sync;`<br>before_thread_sync instance of broad historical label · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-special-sync-operations-fence) | rc=255 · Instruction 'tcgen05.fence' not supported on .target 'sm_103' · `6c8efdf6941d00e6` | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 · `b61308a9d9a98bd2` | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 · `089a1bf03bfc7d5d` |
| <a id="v-ea5d5f534ad6"></a>`tcgen05.fence::after_thread_sync;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-special-sync-operations-fence) | rc=255 · Instruction 'tcgen05.fence' not supported on .target 'sm_103' · `725b0d8ba4c13574` | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 · `085a23b7b671c683` | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 · `b40dc5902316985b` |

## tcgen05 fence 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-93e8dfe1dee8"></a>仅 before_thread_sync 与 after_thread_sync 两个无操作数形态合法 | 编译可接受性；A1 compile matrix | `get f:tcgen05_fence/M001` |
| <a id="v-d12ebaf74bf5"></a>before 约 2.4 clk，after 约 2.4–3，CTA MEMBAR 对照 8 | clock64 计时、计量斜率；H1/H2 clock64 slope | `get f:tcgen05_fence/M009` |
| <a id="v-6c3bde9424e6"></a>有待完成 load 时 fence 自身约 2 clk，约 110 clk 的停顿在消费寄存器处 | 方法类别见本行报告方法/试验名；H2/G1 · 依赖结果的回读、完成往返 | `get f:tcgen05_fence/M010` |
| <a id="v-af7464719a73"></a>TMEM load 到实际用其结果约 110 clk | 方法类别见本行报告方法/试验名；G1 incidental · 依赖结果的回读、完成往返 | `get f:tcgen05_fence/M011` |
| <a id="v-eb5aa97556af"></a>单 lane 或 7/32 lane 执行此 per-thread 操作的测试均可结束 | 运行返回/正确性；E1/E2 run · [32 lanes, single-lane] | `get f:tcgen05_fence/M012` |
| <a id="v-0f4838f4a39c"></a>256 次 MMA 每次插 fence 与仅循环前插分别 17160/17162 clk，开销在本流水中隐藏 | 方法类别见本行报告方法/试验名；H.3 latency | `get f:tcgen05_fence/M020` |
| <a id="v-4fbf1e0dc3d2"></a>部分其他线程已退出时，存活线程执行 fence 的两组测试可完成 | 运行返回/正确性；I.5 run | `get f:tcgen05_fence/M021` |
| <a id="v-90c6a96825e5"></a>SMEM→TMEM copy 后 M128N64K16 BF16 MMA，有 commit+mbar 时加删 fence 均 8192/8192 | 方法类别见本行报告方法/试验名；J.3 · [m128n64k16] · 完成往返 | `get f:tcgen05_fence/M023` |
| <a id="v-7ddf82b2bacd"></a>一次 fence 可排序之前混合的 TCGEN 异步操作 | 方法类别见本行报告方法/试验名；J.5 PTX ISA doc | `get f:tcgen05_fence/M025` |
| <a id="v-259530dc232a"></a>wait::ld 和 fence 外形都可见 NOP/控制位，前者跟踪载入完成、后者排序 | 方法类别见本行报告方法/试验名；F mechanism · 完成往返 | `get f:tcgen05_fence/M026` |
| <a id="v-63f2b5736376"></a>线程全局内存 fence 和 TCGEN fence 作用于不同代理，单项时钟须按具体范围核对 | 方法类别见本行报告方法/试验名；F | `get f:tcgen05_fence/M027` |
| <a id="v-d9b386ed0308"></a>来源将该形式列在 PTX8.6 及 sm_100 架构专有/家族目标，sm_103a 可用 | 方法类别见本行报告方法/试验名；PTX ISA 9.3 doc | `get f:tcgen05_fence/M028` |
| <a id="v-a99ec7acbb22"></a>文档范式在生产发布标志前用 before，消费者读到标志后用 after，再消费数据 | 方法类别见本行报告方法/试验名；PTX ISA 9.3 §9.7.17.11.1 | `get f:tcgen05_fence/M029` |
| <a id="v-0840be80ea83"></a>跨 warp 用同列索引访问的 TMEM slice 可以不同，改 fence/wait 不能修复布局不匹配 | 方法类别见本行报告方法/试验名；s0/s1/s2 debug · 完成往返 | `get f:tcgen05_fence/M030` |

## tcgen05 fence 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-9916c5a0c397"></a>加入 .sync 或 .aligned 会被 ptxas 拒绝 | 编译可接受性；A1 ptxas | `get f:tcgen05_fence/M002` |
| <a id="v-2886272c29c0"></a>无异步操作、逆序、成串多余调用等测试均可执行，仍可能无效排序 | 运行返回/正确性；I run · 背靠背 | `get f:tcgen05_fence/M017` |

## tcgen05 fence 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-0a01b32187ac"></a>before/after 必须显式给出，不接受 CTA/cluster 作用域或寄存器参数 | 编译可接受性；A1 ptxas | `get f:tcgen05_fence/M003` |
| <a id="v-11bae27c47a3"></a>生成码以 NOP 和相邻异步指令 scoreboard 控制位表达排序 | SASS 静态检查；A4 cuobjdump | `get f:tcgen05_fence/M004` |
| <a id="v-6da47416d9cb"></a>没有单独 MEMBAR/DEPBAR/BAR；线程 fence 与会合另有专用码 | SASS 静态检查；A4 SASS | `get f:tcgen05_fence/M005` |
| <a id="v-c59382cb1c54"></a>无异步上下文时两方向均为 NOP，五条仍保留五个 NOP | SASS 静态检查；A4/A5 SASS | `get f:tcgen05_fence/M006` |
| <a id="v-70457fa5715c"></a>在 TMEM load 后排序改变 LDTM 的写屏障控制字，并增加带控制位 NOP | SASS 静态检查；A4 SASS control-word diff | `get f:tcgen05_fence/M007` |
| <a id="v-a9988a43a210"></a>五种 TCGEN 数据操作均可被该排序约束，底层相应码仍为 STTM/UTCCP/UTCSHIFT/UTCHMMA/LDTM | SASS 静态检查、运行返回/正确性；B1 SASS+run | `get f:tcgen05_fence/M013` |
| <a id="v-61beb0644d18"></a>commit 有真实完成通知；此前排序可随 commit 提供 | SASS 静态检查；B2/C2/B.commit SASS · 完成往返 | `get f:tcgen05_fence/M014` |
| <a id="v-c9518564273a"></a>普通 cp.async/bulk 的完成和代理不同，插入 TCGEN fence 未改其路径 | SASS 静态检查；B4 SASS · 完成往返 | `get f:tcgen05_fence/M016` |
| <a id="v-2ac2cfa38c85"></a>before 在生产者同步前发布，after 在消费者同步后获取 | SASS 静态检查；SASS + placement + OSS usage + PTX §9.7.17.11.1 | `get f:tcgen05_fence/M018` |
| <a id="v-472d046e6f3f"></a>两次独立 LDTM 间加 fence 会保留调度边界 | SASS 静态检查；SASS | `get f:tcgen05_fence/M019` |
| <a id="v-18afa8206b72"></a>O0–O3 的 MEMBAR+DEPBAR 数都为 2，来自分配自旋 | SASS 静态检查；O-level/a6 SASS | `get f:tcgen05_fence/M022` |
| <a id="v-3591fd674ff0"></a>在双 CTA 下仍是线程本地排序，无跨 CTA 会合指令 | SASS 静态检查、运行返回/正确性；E.4 run+SASS | `get f:tcgen05_fence/M024` |

## tcgen05 fence 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-6d860a704581"></a>排序由相邻操作的依赖位表达，不是独立阻塞等待 | 方法类别见本行报告方法/试验名；A4 qualitative | `get f:tcgen05_fence/M008` |
| <a id="v-479d91010a05"></a>alloc/dealloc 为带等待的同步操作，独立于异步数据排序 | SASS 静态检查；B3 SASS | `get f:tcgen05_fence/M015` |

## tcgen05.fence 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-8cbfb308a058"></a>`tcgen05.fence` | 空标本 before_thread_sync 到 EXIT 只有 LDC/NOP/EXIT，需两侧线程同步及 TMEM consumer 才能考察可见性或代价。 | `原字段复核；PTX9.1 tcgen05-fence` · `get i:tcgen05.fence/merged` |

## tcgen05.fence::after_thread_sync 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-c026bf875fe1"></a>`tcgen05.fence::after_thread_sync` | 空标本 after_thread_sync 到 EXIT 只有 LDC/NOP/EXIT；先前另一线程 TMEM 生产和实际消费者均未执行。 | `原字段复核；PTX9.1 tcgen05-fence` · `get i:tcgen05.fence::after_thread_sync/merged` |
