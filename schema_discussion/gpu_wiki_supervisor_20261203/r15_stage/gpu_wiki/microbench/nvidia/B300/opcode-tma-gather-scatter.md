# tma gather scatter：按拼法选择计量窗口

先核 tensor rank、索引集合、元素宽度和目标，按实际搬运的元素及调度方式读吞吐。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#cp-async-bulk-linear) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tma gather scatter：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-523487f519ab"></a>`cp.async.bulk-linear` | 实测 bandwidth 3966 GB/s | 原变体未单列测法 · 独立试验 f:tma_gather_scatter/M020 · timing (d3) · 256 MB 流式搬运，线性 bulk 的 16/32 KB tile 为 3732/3966 GB/s。 | `get i:cp.async.bulk-linear/merged` · memory_bandwidth.csv:38 |
| <a id="v-490112e63738"></a>`cp.async.bulk.tensor.tile::gather4` | 实测 latency 2375 cyc；实测 bandwidth 1967 GB/s | 原变体未单列测法 · 独立试验 f:tma_gather_scatter/M028 · clock64 (h1) · 256 MB 冷数据、每行 512 B，四条随机行的单次 gather4 中位数 2375 cyc，对照连续四行为 971。 · 原变体未单列测法 · 独立试验 f:tma_gather_scatter/M029 · timing (h3) · 4 stages 持续搬运下，顺序/随机/同一行分别为 1925/1967/1921 GB/s。 | `get i:cp.async.bulk.tensor.tile::gather4/merged` · memory_bandwidth.csv:34、memory_bandwidth.csv:35 |
| <a id="v-21ec79c70380"></a>`cp.reduce.async.bulk.add.f32` | 实测 bandwidth 4515 GB/s | 原变体未单列测法 · 独立试验 f:tma_gather_scatter/M016 · timing (c4) · 512 MB 大于 L2 的独立 tile，普通写 3120 GB/s；RMW 按两倍流量计 4515 GB/s，耗时为普通写的 1.38 倍。 | `get i:cp.reduce.async.bulk.add.f32/merged` · memory_bandwidth.csv:36 |
| <a id="v-86b03145b403"></a>`cp.reduce.async.bulk.add` | 判词 atomicity pass | 原变体未单列测法 · 独立试验 f:tma_gather_scatter/M014 · random verify (c5) · 512 CTA 对同一地址并发整数 bulk.add，和与参考一致。 | `get i:cp.reduce.async.bulk.add/merged` · memory_bandwidth.csv:37 |

## tma gather scatter：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-4c609580081b"></a>`cp.reduce.async.bulk.global.shared::cta.bulk_group.add.u32 [b], [r1], 16;`<br>u32 shared::cta→global, 16 bytes · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-reduce-async-bulk) | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；UMOV @0x0040；ELECT @0x0050；UBLKRED.G.S.ADD @0x0060；BRA.U.ANY @0x0090 · `7d2fb92e87f2bdae` | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；UMOV @0x0040；ELECT @0x0050；UBLKRED.G.S.ADD @0x0060；BRA.U.ANY @0x0090 · `cd1d43ccdbba7e15` | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；UMOV @0x0040；ELECT @0x0050；UBLKRED.G.S.ADD @0x0060；BRA.U.ANY @0x0090 · `1af8a94139b16405` |

## tma gather scatter 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-9026bae6c517"></a>gather4 读限 2D，以 CTA 或 cluster 的 shared 为目的，使用完成字节通知。 | ptxas enumeration；编译可接受性 | `get f:tma_gather_scatter/M001` |
| <a id="v-f8c055fd126a"></a>线性 bulk reduce 不用 TensorMap，从 CTA shared 写到 global，大小为 16 B 整数倍。 | ptxas + run；编译可接受性、运行返回/正确性 · dimensions=[16B] | `get f:tma_gather_scatter/M007` |
| <a id="v-da96a7fb8267"></a>tensor reduce 的目的和坐标由 TensorMap 指定，支持测试的 1D/2D/3D add。 | ptxas；编译可接受性 · workload=[tile legal.] | `get f:tma_gather_scatter/M008` |
| <a id="v-f6032468a551"></a>线性 bulk 按方向区分 global→shared 的 mbarrier 与 shared→global 的 bulk_group，亦支持 cluster shared。 | ptxas；编译可接受性 | `get f:tma_gather_scatter/M009` |
| <a id="v-2eb25996b55b"></a>全局 reduce 的算术/极值/位操作分别有可用类型集合，inc/dec 限 u32。 | ptxas；编译可接受性 | `get f:tma_gather_scatter/M010` |
| <a id="v-758007007b90"></a>gather4 对应 UTMALDG.2D.GATHER4，线性 reduce 对应 UBLKRED.G.S 的操作和类型修饰。 | SASS cuobjdump；SASS 静态检查 | `get f:tma_gather_scatter/M011` |
| <a id="v-23c152863825"></a>该探针报告其测试写法在 sm_90a 被拒；gather4/scatter4 的 PTX 版本要求至少 8.6。通用 bulk 指令仍按具体变体核对。 | ptxas；编译可接受性 · gpu=[sm_100]，toolkit=[CUDA 12.4] | `get f:tma_gather_scatter/M033` |

## tma gather scatter 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-54df8319d6a6"></a>x0 给各行共同的首列、另四坐标分别给行号，SMEM 输出为紧密排列的四行。 | random bf16 cell verify (b1)；随机输入/种子、逐元素/位对照、运行返回/正确性 | `get f:tma_gather_scatter/M002` |
| <a id="v-0079d6083039"></a>TensorMap box={列数,1}，内维至多 256 个元素，expect_tx=4×列数×元素字节。 | run + encode；运行返回/正确性 · 完成往返 | `get f:tma_gather_scatter/M003` |
| <a id="v-4eb80628ff6c"></a>box 第二维大于 1 可通过 host encode，在设备发 gather4 出现 illegal instruction。 | run (B2)；运行返回/正确性 | `get f:tma_gather_scatter/M004` |
| <a id="v-b2ccf6d8fca6"></a>x0×elem_bytes 必须 16 B 对齐，BF16 首列为 8 的倍数时测试通过。 | run per-process probe (b7)；运行返回/正确性 · dimensions=[16B] | `get f:tma_gather_scatter/M005` |
| <a id="v-352f573049a7"></a>五种 box 宽度各 20 次随机对齐 gather 全部通过，旋转参考行顺序全部不符。 | random + negative-control (b7)；随机输入/种子、负对照 | `get f:tma_gather_scatter/M006` |
| <a id="v-b972ca075d7a"></a>f32 加回读正确，bf16.noftz 对照匹配先高精度相加再舍入一次的参考。 | random fp32/bf16 verify (c1)；随机输入/种子、运行返回/正确性 · 完成往返 | `get f:tma_gather_scatter/M012` |
| <a id="v-d6d55e871f77"></a>22 个操作/类型组合各 4096 随机输入与 host 参考比对。 | random + negative-control (c6_redop_sweep)；随机输入/种子、负对照、参数扫量 | `get f:tma_gather_scatter/M013` |
| <a id="v-c4bc281efca6"></a>512 CTA 对同一地址并发整数 bulk.add，和与参考一致。 | random verify (c5)；随机输入/种子、运行返回/正确性 · [512 CTAs] | `get f:tma_gather_scatter/M014` |
| <a id="v-cde4fc7ccffd"></a>8192 token、D=512 的 top-2 合并用原子加，最大误差约 8.9e-7。 | random verify (c2)；随机输入/种子、运行返回/正确性 | `get f:tma_gather_scatter/M015` |
| <a id="v-b0f3b0fc7b5b"></a>gather4 的 SW128 与普通 TMA tile 的行内 XOR 置换相同。 | random position-marker verify (b6)；随机输入/种子、运行返回/正确性 · workload=[tile row] | `get f:tma_gather_scatter/M017` |
| <a id="v-c8a185e8afd0"></a>256 MB 随机行中 gather4 与间接全局读取均约读 269 MB DRAM，L2 sector 数相近。 | ncu + timing (b4/b4b)；NCU 计数器、运行前后计时 · [single-thread]；timing=[ncu]，dimensions=[256MB, 269MB] | `get f:tma_gather_scatter/M018` |
| <a id="v-c7f4a5bef0e0"></a>cluster 内 rank0→rank1 的 SMEM bulk 写，目标先设置本地 mbarrier 后校验正确。 | random fp32 verify (d4)；随机输入/种子、运行返回/正确性 | `get f:tma_gather_scatter/M021` |
| <a id="v-d1e6acd739c5"></a>3D im2col 每次装入一个卷积 tap，用 u16 偏移移动像素窗口。 | random position-marker verify (e1)；随机输入/种子、运行返回/正确性 · dimensions=[16B, 128B] | `get f:tma_gather_scatter/M022` |
| <a id="v-b03586b4ea58"></a>im2col 针对空间滑窗；按任意 token 索引的 MoE 数据流对应 gather。 | analysis (E3)；方法类别见本行报告方法/试验名 | `get f:tma_gather_scatter/M023` |
| <a id="v-45496ce313c8"></a>gather4 和线性 load 在目的 SMEM 的 mbarrier 上计字节，向 global 的 reduce/store 走 bulk_group。 | run (F1)；运行返回/正确性 · 完成往返 | `get f:tma_gather_scatter/M024` |
| <a id="v-82bc252ce7c9"></a>store 和 reduce 测试用 wait_group 深度 0/1/2/4 均通过。 | random fp32 verify (f2)；随机输入/种子、运行返回/正确性 | `get f:tma_gather_scatter/M025` |
| <a id="v-1cf7d5276240"></a>reduce 提交、wait_group&lt;0&gt; 后，同线程读回在有无额外 proxy fence 两种配置均正确。 | random verify (f3)；随机输入/种子、运行返回/正确性 · 完成往返 | `get f:tma_gather_scatter/M026` |
| <a id="v-2d819f7ed515"></a>T=4096、D=H=64、8 专家 top-2 的 gather4→GEMM→bulk.add 共 262144 个值，最大误差 2.3e-5。 | random verify (g3)；随机输入/种子、运行返回/正确性 · 完成往返 | `get f:tma_gather_scatter/M027` |
| <a id="v-479d33d3d8a5"></a>越界 BF16 行按 OOB fill 置零或 NaN，区间内随机数据正确。 | random verify (i1)；随机输入/种子、运行返回/正确性 | `get f:tma_gather_scatter/M030` |
| <a id="v-96b96ad42e6e"></a>bf16 累加 fan-in 2/8/64/512 的误差约 0.004/0.036/0.24/2.18，f32 低于 2e-6。 | random verify (i4)；随机输入/种子、运行返回/正确性 | `get f:tma_gather_scatter/M032` |

## tma gather scatter 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-99e44fd26fa4"></a>512 MB 大于 L2 的独立 tile，普通写 3120 GB/s；RMW 按两倍流量计 4515 GB/s，耗时为普通写的 1.38 倍。 | timing (c4)；运行前后计时 · dimensions=[512MB, 3120 GB, 4515 GB] | `get f:tma_gather_scatter/M016` |
| <a id="v-1073e3c986d4"></a>256 MB 流式搬运，线性 bulk 的 16/32 KB tile 为 3732/3966 GB/s。 | timing (d3)；运行前后计时 · workload=[tile 3732, tile 3966]，dimensions=[256MB, 16KB, 3732 GB, 32KB, 3966 GB] | `get f:tma_gather_scatter/M020` |
| <a id="v-6134009ba1a4"></a>256 MB 冷数据、每行 512 B，四条随机行的单次 gather4 中位数 2375 cyc，对照连续四行为 971。 | clock64 (h1)；clock64 计时 · timing=[clock64]，dimensions=[256MB, 512B] · 初次冷态 | `get f:tma_gather_scatter/M028` |
| <a id="v-44eec31a3b65"></a>4 stages 持续搬运下，顺序/随机/同一行分别为 1925/1967/1921 GB/s。 | timing (h3)；运行前后计时 · dimensions=[1921 GB, 512B] | `get f:tma_gather_scatter/M029` |

## tma gather scatter 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-96e13a6363dc"></a>线性 bulk 的对齐字节范围在 load 与 store 之间往返，检查无差异。 | random fp32 verify (d1)；随机输入/种子、运行返回/正确性 · dimensions=[16B] · 完成往返 | `get f:tma_gather_scatter/M019` |

## tma gather scatter 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-3d89dbf41145"></a>不合规位/算术操作数类型在汇编阶段拒绝；f16/bf16 加还要求 .noftz。 | ptxas；编译可接受性 | `get f:tma_gather_scatter/M031` |

## cp.reduce.async.bulk.add 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-97e96616656e"></a>`cp.reduce.async.bulk.add` | tensor reduce UTMAREDG 与本地线性 global.shared bulk UBLKRED.G.S.ADD 的 descriptor/完成机制不同。 | `mechtree.tma_store.completion.utmaredg；原字段复核` · `get i:cp.reduce.async.bulk.add/merged` |
