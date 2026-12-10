# cluster 间读写：按拼法选择计量窗口

先确认发起 CTA 与目标 CTA 是否在同一 cluster、对端是否仍驻留；发起、传输和参与者等待是三个不同的窗。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](warp-collectives.md#atom-shared-cluster-add-u32) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## cluster 间读写：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-4e6f5833b976"></a>`atom.shared::cluster.add.u32` | 判词 correctness pass | 原变体未单列测法 · 独立试验 f:cluster_dsmem/M051 · random verify · 两 CTA、512 线程的远端 u32 原子加和无返回归约都与参考精确一致 | `get i:atom.shared::cluster.add.u32/merged` · sync_async.csv:31 |
| <a id="v-11424611a5cf"></a>`barrier.cluster.arrive+wait` | 实测 latency 356.46 cyc/barrier | 原变体未单列测法 · 独立试验 f:cluster_dsmem/M040 · clock64 · 双 CTA 全线程、5000 次的 arrive+wait 平均 356.46 cyc/barrier | `get i:barrier.cluster.arrive+wait/merged` · sync_async.csv:28 |
| <a id="v-b997883ebc77"></a>`barrier.cluster.wait` | 判词 semantics acquire-only | 原变体未单列测法 · 独立试验 f:cluster_dsmem/M021 · compile (ptxas) + SASS · arrive 可用 relaxed/release；wait 必为 acquire，relaxed 被拒 · f:cluster_dsmem/M024 · run · 仍驻留却不 arrive 的 CTA 会阻塞同组；已退出的 CTA 在本观察被移出 | `get i:barrier.cluster.wait/merged` · sync_async.csv:30 |
| <a id="v-dc096d750bf9"></a>`ld.shared::cluster` | 实测 latency 199 cyc/load（依赖结果的回读）；实测 bandwidth 10.6 B/cyc | 原变体未单列测法 · 独立试验 f:cluster_dsmem/M025 · clock64 pointer-chase latency · blockDim1、clock64 依赖指针追逐，本地/对端为 29.00/198.96 cyc/load · 原变体未单列测法 · 独立试验 f:cluster_dsmem/M042 · clock64 throughput · 128 线程/CTA 的流水访问，对端/局部为 48.08/7.64 cyc/load、10.6/67.1 B/cyc | `get i:ld.shared::cluster/merged` · memory_bandwidth.csv:39、memory_bandwidth.csv:40 |
| <a id="v-08661c290218"></a>`mapa.shared::cluster` | 实测 latency 13 cyc/op | 原变体未单列测法 · 独立试验 f:cluster_dsmem/M015 · SASS + bit-probe · 本机映射低 24 位为共享偏移，高字节为 rank · f:cluster_dsmem/M041 · clock64 throughput · mapa 加地址重算的依赖链为 13.001 cyc/op，不能当独立 PRMT 发射率 | `get i:mapa.shared::cluster/merged` · sync_async.csv:29 |

## cluster 间读写：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-3548d59599dc"></a>`atom.shared::cluster.add.u32 r0, [r1], r2;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-atom) | rc=0 · VOTEU.ANY @0x0020；FLO.U32 @0x0040；UPOPC @0x0060；IMAD @0x0070（选段中 2 次，末 PC 0x0120）；ISETP.EQ.U32.AND @0x0080；ATOM.E.ADD.STRONG.GPU @0x00b0；LOP3.LUT @0x00e0；POPC @0x0100；SHFL.IDX @0x0110 · `d49e1b5eb17ed7dd` | rc=0 · VOTEU.ANY @0x0020；FLO.U32 @0x0040；UPOPC @0x0060；IMAD @0x0070（选段中 2 次，末 PC 0x0120）；ISETP.EQ.U32.AND @0x0080；ATOM.E.ADD.STRONG.GPU @0x00b0；LOP3.LUT @0x00e0；POPC @0x0100；SHFL.IDX @0x0110 · `340e3bbce6e2f12d` | rc=0 · VOTEU.ANY @0x0020；FLO.U32 @0x0040；UPOPC @0x0060；IMAD @0x0070（选段中 2 次，末 PC 0x0120）；ISETP.EQ.U32.AND @0x0080；ATOM.E.ADD.STRONG.GPU @0x00b0；LOP3.LUT @0x00e0；POPC @0x0100；SHFL.IDX @0x0110 · `e0b3dcca825d642e` |
| <a id="v-095678d6ca48"></a>`barrier.cluster.wait.acquire;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-barrier-cluster) | rc=0 · 0020: UISETP.EQ.U32.AND UP0, UPT, UR4, 0x1, UPT &#124; 0040: UCGABAR_WAIT &#124; 0050: CCTL.IVALL &#124; 0070: BAR.SYNC.DEFER_BLOCKING 0x0 · `53aa1e55e5bd78d8` | rc=0 · 0020: UISETP.EQ.U32.AND UP0, UPT, UR4, 0x1, UPT &#124; 0040: UCGABAR_WAIT &#124; 0050: CCTL.IVALL &#124; 0070: BAR.SYNC.DEFER_BLOCKING 0x0 · `882ea8bca8827525` | rc=0 · 0020: UISETP.EQ.U32.AND UP0, UPT, UR4, 0x1, UPT &#124; 0040: UCGABAR_WAIT &#124; 0050: CCTL.IVALL &#124; 0070: BAR.SYNC.DEFER_BLOCKING 0x0 · `51e4de158e412c51` |

## cluster 间读写 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-9120067ed05c"></a>设备 CC10.3、148 SM、支持 cluster，每 SM 报 233472 B 共享内存 | 设备属性；cudaGetDeviceProperties · [SM = 228] | `get f:cluster_dsmem/M001` |
| <a id="v-93e5c0e65aa6"></a>可在 host 的扩展 launch 设置 clusterDim，或用 kernel 的 __cluster_dims__ 标注 | 编译可接受性、运行返回/正确性；compile+run | `get f:cluster_dsmem/M002` |
| <a id="v-245519dfce00"></a>一维 rank 为 blockIdx.x mod C，cluster 序号为整除 C | 编译可接受性、运行返回/正确性；compile+run verify | `get f:cluster_dsmem/M003` |
| <a id="v-fc79663c0c6f"></a>可移植的已试规模为 1、2、4、8 | 运行返回/正确性；run | `get f:cluster_dsmem/M004` |
| <a id="v-49a047da9b48"></a>启动 16 CTA 的非移植 cluster 需显式允许该属性 | 运行返回/正确性；run | `get f:cluster_dsmem/M005` |
| <a id="v-2fd7ae9deefa"></a>本机潜在 cluster 规模查询返回 8 | 运行返回/正确性；run | `get f:cluster_dsmem/M006` |
| <a id="v-0a0618db6fac"></a>二维 cluster 的 CTA 按 x 快、y 慢线性化 | 运行返回/正确性；run verify | `get f:cluster_dsmem/M008` |
| <a id="v-dedd618aa5ad"></a>此配置 cluster2 的最大同时活动组为 592，即 8 CTA/SM | 运行返回/正确性；run · [8 CTA] | `get f:cluster_dsmem/M009` |
| <a id="v-ae73e13e644c"></a>cluster2 只需 rank 的最低位，cluster8 使用三位 | 方法类别见本行报告方法/试验名；bit-probe | `get f:cluster_dsmem/M016` |
| <a id="v-c8e7daccd6c9"></a>映射回自身等于本地地址，目标 rank 覆盖原来的高字节 | 运行返回/正确性；verify | `get f:cluster_dsmem/M017` |
| <a id="v-f3bfd42f0921"></a>mapa 只计算地址，对不存在 rank 的实际读写才报告错误 | 运行返回/正确性；run | `get f:cluster_dsmem/M018` |
| <a id="v-eb70beb111b5"></a>四 CTA 对同一源和目标 rank 得到相同地址映射 | 运行返回/正确性；run · [4 CTAs] | `get f:cluster_dsmem/M019` |
| <a id="v-4c0b978588f2"></a>三个 cluster 的随机跨 CTA 交换在 arrive+wait 后全部读到已发布内容 | 随机输入/种子、运行返回/正确性；random cross-CTA verify · [256 threads] | `get f:cluster_dsmem/M020` |
| <a id="v-e29865c738b2"></a>仍驻留却不 arrive 的 CTA 会阻塞同组；已退出的 CTA 在本观察被移出 | 运行返回/正确性；run | `get f:cluster_dsmem/M024` |
| <a id="v-bec3d682ca9b"></a>两百万轮的单生产单消费试验，正确数据后写标志时未见反序；可移植发布仍按内存模型同步 | 负对照；negative-control litmus | `get f:cluster_dsmem/M027` |
| <a id="v-cac041cc07f5"></a>1D4 和 2D2×2 均验证局部坐标、rank、组大小及全 grid 的 cluster 维度 | 运行返回/正确性；verify | `get f:cluster_dsmem/M028` |
| <a id="v-52fd63d9be26"></a>二维 rank=y×dim.x+x，rank0 充当 leader | 运行返回/正确性；verify | `get f:cluster_dsmem/M029` |
| <a id="v-da6f3ed0ea5a"></a>单次 multicast、mask=3 的 2D TMA 填充两个 CTA；省略 multicast 时 follower 有 256 项错 | 随机输入/种子、负对照、运行返回/正确性；negative-control random verify | `get f:cluster_dsmem/M031` |
| <a id="v-fd790e4bf78c"></a>K512 触发流水回收，缺 multicast commit 时 follower 等不到；K 太小会掩盖这个错误 | 负对照；negative-control · [K=512] | `get f:cluster_dsmem/M032` |
| <a id="v-e2783b2aebae"></a>follower 通过 mapa 定位 leader 的 mbarrier 并远端 arrive，leader 随后读到正确负载 | 随机输入/种子、运行返回/正确性；random verify | `get f:cluster_dsmem/M033` |
| <a id="v-b41ca923b2fa"></a>group2 GEMM 由 leader 发 MMA 与 multicast commit，4096 输出全对；描述符尺寸按 cluster | 随机输入/种子、逐元素/位对照、运行返回/正确性；random cell verify · [2-CTA] | `get f:cluster_dsmem/M034` |
| <a id="v-3142d24cfd89"></a>去掉尾声前的 cluster 同步，follower 提前读取时仅 1908/4096 正确 | 负对照；negative-control · [2-SM] | `get f:cluster_dsmem/M035` |
| <a id="v-398b475d5d3c"></a>随机 BF16、K64/128/512 的双 CTA 输出均 4096/4096，全 cluster 的 N 由两侧组成 | 随机输入/种子、逐元素/位对照、运行返回/正确性；random cell verify · [2-CTA, K=64/128/512, two CTAs] | `get f:cluster_dsmem/M036` |
| <a id="v-7da158b2d742"></a>双 CTA 分配返回相同列偏移，互写互读实验表明两侧各有自身 TMEM 内容 | 随机输入/种子、运行返回/正确性；random verify · [2-SM] | `get f:cluster_dsmem/M037` |
| <a id="v-0d560598d9e0"></a>所试 32 个 cluster2 都放在同 TPC 的相邻偶/奇 SM 对 | 运行返回/正确性；run · [two CTAs, 2-SM] | `get f:cluster_dsmem/M038` |
| <a id="v-365e7d7dde76"></a>在原 B300 环境中 group2 MMA 配双 CTA 分配和组屏障能执行 | 运行返回/正确性；run | `get f:cluster_dsmem/M039` |
| <a id="v-e72d79f1d7a6"></a>128 线程时开 cluster2 的驻留从 16 降为 8 CTA/SM；至少 256 线程的所测设置相同 | 设备属性；cudaOccupancy API · [two CTAs, 128-thread, 8 CTA, 256-thread, blockDim=512, 4 CTA] | `get f:cluster_dsmem/M043` |
| <a id="v-d42626720b8b"></a>无真正 peer 的普通单 CTA launch 能 alloc group2，但双 SM MMA 计算会错 | 运行返回/正确性；run · [grid=1, 2-SM] | `get f:cluster_dsmem/M046` |
| <a id="v-a90650bbd3fb"></a>单 CTA 普通启动可自映射并作 shared::cluster 本地访问 | 运行返回/正确性；run · [single CTA] | `get f:cluster_dsmem/M049` |
| <a id="v-37446d629abd"></a>两 CTA、512 线程的远端 u32 原子加和无返回归约都与参考精确一致 | 随机输入/种子、运行返回/正确性；random verify · [2-CTA, 512-thread] | `get f:cluster_dsmem/M051` |
| <a id="v-de8b3b67a44a"></a>16 位 multicast 掩码逐 bit 选择对应 rank，0x1/5/F/A 的接收集合均吻合 | 随机输入/种子、运行返回/正确性；random verify | `get f:cluster_dsmem/M052` |

## cluster 间读写 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-8058e8087bee"></a>各维 grid 须整除同维 cluster，零长度非法 | 运行返回/正确性；run | `get f:cluster_dsmem/M007` |
| <a id="v-e6c042ee73e8"></a>只做 CTA 同步不足以保住远端共享内存生命周期；该例在对端退出后读失败 | 负对照；negative-control | `get f:cluster_dsmem/M022` |
| <a id="v-1ff5e106dcf8"></a>可移植上限 8，允许非移植到 16，所试 20 及以上启动失败 | 运行返回/正确性；run | `get f:cluster_dsmem/M047` |
| <a id="v-1b8cba468910"></a>无效 rank 的 mapa 本身完成，实际 load 才报 launch 错误 | 运行返回/正确性；run | `get f:cluster_dsmem/M048` |
| <a id="v-2b59c772b957"></a>ptxas 拒绝对 shared::cluster 作 try_wait.parity，wait 仅在本 CTA | 编译可接受性；compile (ptxas) | `get f:cluster_dsmem/M050` |

## cluster 间读写 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-5421e80e13c2"></a>cluster arrive 的 release 路径有 GPU fence/error barrier 后再 signal，relaxed 只发信号 | SASS 静态检查；SASS cuobjdump | `get f:cluster_dsmem/M010` |
| <a id="v-2e6b14b2770e"></a>DSMEM 远端读写用通用 LD.E/ST.E，局部共享用 LDS/STS | SASS 静态检查；SASS cuobjdump | `get f:cluster_dsmem/M012` |
| <a id="v-a24179809a5b"></a>mapa 生成 PRMT 等地址位运算，rank 起于 bit24 | SASS 静态检查；SASS cuobjdump | `get f:cluster_dsmem/M013` |
| <a id="v-6cde4df85f4b"></a>组内坐标来自 SR_CgaCtaId，规模来自 SR_CgaSize | SASS 静态检查；SASS cuobjdump | `get f:cluster_dsmem/M014` |
| <a id="v-60448273051f"></a>本机映射低 24 位为共享偏移，高字节为 rank | SASS 静态检查；SASS + bit-probe | `get f:cluster_dsmem/M015` |
| <a id="v-8500e6fc445b"></a>arrive 可用 relaxed/release；wait 必为 acquire，relaxed 被拒 | SASS 静态检查、编译可接受性；compile (ptxas) + SASS | `get f:cluster_dsmem/M021` |
| <a id="v-780ce0757de0"></a>合作组的 cluster.sync 展开成 cluster 的 arrive 与 wait | SASS 静态检查、运行返回/正确性；SASS + verify | `get f:cluster_dsmem/M023` |
| <a id="v-e6e28c57106f"></a>清 bit24 可对齐到偶数伙伴；在 cluster2 定位 leader，避免对事务字节重复计入 | SASS 静态检查；SASS + model · [2-CTA] | `get f:cluster_dsmem/M026` |

## cluster 间读写 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-bed77ad3fdd7"></a>cluster wait 等待后执行 L1 失效以提供 acquire | SASS 静态检查；SASS cuobjdump | `get f:cluster_dsmem/M011` |
| <a id="v-957cd8821cc1"></a>blockDim1、clock64 依赖指针追逐，本地/对端为 29.00/198.96 cyc/load | clock64 计时；clock64 pointer-chase latency · [blockDim=1] · 依赖结果的回读 | `get f:cluster_dsmem/M025` |
| <a id="v-a6146e33b3ea"></a>mapa 加地址重算的依赖链为 13.001 cyc/op，不能当独立 PRMT 发射率 | clock64 计时；clock64 throughput · 显式依赖链 | `get f:cluster_dsmem/M041` |

## cluster 间读写 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-70f4494b866e"></a>吞吐口径的 ctarank/nctarank/tid 约 0.175 cyc/read，取 x 分量约 0.875 | clock64 计时；clock64 throughput | `get f:cluster_dsmem/M030` |
| <a id="v-64a9c2a0ff2d"></a>双 CTA 全线程、5000 次的 arrive+wait 平均 356.46 cyc/barrier | clock64 计时；clock64 · [2-CTA] | `get f:cluster_dsmem/M040` |
| <a id="v-7eda5ee6dc2b"></a>128 线程/CTA 的流水访问，对端/局部为 48.08/7.64 cyc/load、10.6/67.1 B/cyc | clock64 计时；clock64 throughput | `get f:cluster_dsmem/M042` |
| <a id="v-f956a592bbbd"></a>等每 SM 工作的匹配对照中 cluster2 慢约 21–35%，4096³ 为 355 对 539 TFLOP/s | 运行前后计时；TFLOPS timing head-to-head · [single CTA] | `get f:cluster_dsmem/M044` |
| <a id="v-45a99a49c54a"></a>8192×4096×4096 的双 CTA GEMM 得 394 TFLOP/s 且正确 | 运行前后计时、运行返回/正确性；timing+verify | `get f:cluster_dsmem/M045` |

## atom.shared::cluster.add.u32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-0455d7f9945e"></a>`atom.shared::cluster.add.u32` | 相同 u32 但普通 shared 和跨 CTA namespace 不同，D8 的本地 TMA 也属不同传输。 | `atomic_issue/probe/atomic.cu:52；原字段复核` · `get i:atom.shared::cluster.add.u32/merged` |

## barrier.cluster.wait 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-00c8f7538f35"></a>`barrier.cluster.wait` | 同 wait.acquire 在 cluster 2/4/8 的 arrive.relaxed+wait 合成实验中：校正后 79/91/91 cycles（池化 87，experimental，含 cluster-size 检查）。同 SASS 组件可引；没有单 wait 的独立延迟。 | `mechtree.w2.cluster.release` · `get i:barrier.cluster.wait/merged` |
