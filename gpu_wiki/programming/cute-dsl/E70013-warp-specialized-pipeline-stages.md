# E70013　DSL 环形流水线的 stage 和 phase

对 R 个 stage 的环，状态至少含 slot 和 phase。producer_acquire 等这个槽的上一轮 consumer_release，填好后 producer_commit；consumer_wait 等本轮数据，完成包括异步 MMA 在内的消费后 release。advance 越过 R 个槽时翻 phase。

适用条件为 CuTe DSL，SM90/100/103 的具名 pipeline；同步边界与内存空间配对。

<a id="contract"></a>

## 输入和验证

令 R=2，消费第 0 轮槽 0 时 producer 可以填槽 1，但重写第 2 轮槽 0 前必须看到第 0 轮对应的释放。漏切 phase 可能误用旧 ready。多 warpgroup 与 cluster 的参与者数、事务字节、尾部 drain 需对应实际循环。

<a id="stages"></a>

## Python pipeline 的 full 与 empty 如何推进

原 4.4.2 的 PipelineTmaAsync 里，producer_acquire 的 elect 和到达、TMA 完成记入 full barrier、消费者释放分别驱动不同计数。增加额外 warp 到达会改变 phase；据实际 pipeline 类和生产/消费组核参与者。

<a id="ring-phases"></a>

## 两级环形 pipeline 在重用第 0 槽时应等哪个 phase

固定 CuTe DSL 的 make_pipeline_state 将 producer 起于 (index,phase)=(0,1)，consumer 起于 (0,0)。每次 advance 先加 index，达到 stages 才回到 0 并异或 1。两级时 producer 依次 (0,1)、(1,1)、(0,0)、(1,0)，consumer 对应 (0,0)、(1,0)、(0,1)、(1,1)。错把 slot index 当 phase 会在第二次访问同一槽时等错世代；还要配对 producer 提交与 consumer 释放。

<a id="bias-and-loss"></a>

## 非方形输出怎样查融合 bias 的广播方向？交叉熵可选梯度又怎样验

固定 QuACK 的 RowVecLoad 长度为 N、沿 M 广播；ColVecLoad 长度为 M、沿 N 广播。取 2×3 的零矩阵，同时加 row=(1,2,4) 和 col=(10,20)，应得两行 (11,12,14)、(21,22,24)。原实现 N-major 的 col 向量可跨连续 epi_n 重用。

<a id="detail-5"></a>

对不加类别权重的单行 logits=(0,ln 3)，target=1，loss=ln(4/3)，dx=(1/4,−1/4)。该发行版求 lse 后单独处理 ignore 与 target_weight，可按需写出 lse 与 dx。online 分支会依据 mdX 是否为空选择是否返回 exp_x；因此仅凭“需要梯度”不能断言一定走双遍。

<a id="gather-register-release"></a>

## 不带 C 的 SM100 gather GEMM 为什么卡在 setmaxregister_increase

QuACK 的 `gemm_dgated` 同时开启 `colvec_reduce` 与 `gather_A` 时，3 个 warpgroup（12 warp、384 线程）共享寄存器预算（关闭 `gather_A` 时仅用 2 个 warpgroup；作者报告静态机器码出现 90 条 `STL`/`LDL`，关闭 `colvec_reduce` 对照为 0，属静态指令数）。三组方案把 epilogue 调升至 256、其余两组各降至 120（每线程合计 496，在 504 预算内），但实际释放取决于每个 warp 是否执行到 `decrease`。当 `C` 为空且 `epi_load` warp 把 `decrease` 写在读 `C` 的编译分支内时，两组供给合计只释放 `48×96 + 48×128 = 10,752` 个寄存器，而 epilogue 需要 `88×128 = 11,264` 个，缺口 512 导致卡死；须将 `decrease` 移出可选 `C` 分支，再分别验证 `C` 为空与非空路径。

<a id="dsl-coordinate-query"></a>

## gridDim、blockIdx 和 warp id 中哪一个可以作为 CTA 内线程编号

block=(8,8,1) 时，thread_idx=(3,4,0) 在 CTA 内线性编号为 35，因此 warp_idx 为 1。grid_dim 说的是网格规模，block_idx 说的是 CTA 在网格的位置，cluster 的线性 CTA rank 又有自己的编号域。符号维度在编译期描述未知值，divisibility 是实参应满足的整除条件。

<a id="detail-8"></a>

| 查询 | 输出和单位 |
| --- | --- |
| `cute.arch.grid_dim()` | 返回 grid 各轴的 CTA 数 |
| `cute.arch.block_dim()` | 返回一个 CTA 各轴的线程数 |
| `cute.arch.block_idx()` | 返回本 CTA 在 grid 内的三维编号 |
| `cute.arch.thread_idx()` | 返回线程在 CTA 内的三维编号 |
| `cute.arch.warp_idx()` | 先按 x 快变将 CTA 内的 thread id 线性化，再整除 32 |
| `cute.arch.lane_idx()` | 读取 warp 内 lane 编号 |
| `cute.arch.block_idx_in_cluster()` | 读取 CTA 在 cluster 内的线性 rank |
| `cute.arch.cluster_idx()` | 读取当前 cluster 在 grid 内的三维编号 |
| `cute.sym_int()` | 默认 32-bit、divisibility=1 的符号整数量 |

<a id="detail-9"></a>

## 历史图的 2、3、4、5、6、7 是测得的最优 stage 值吗

不是。该示意图以 Performance 对 `num_stages` 作轴，原文概括的只是定性权衡：stage 过少时 MMA 可能等待，过多则 shared memory 占用压低 occupancy。图中没有采集器、工作量、数值纵轴或可复现样本，不能把峰值当作通用最优级数；应按同一 tile 的单 stage 存储和目标卡 residency 算上界，再在同工作负载下实测。

<a id="detail-10"></a>

## 布局的元素数和覆盖地址数如何分开

size 对普通 tensor/layout 查询逻辑域的元素数，mode 为静态整数序列。shape=(2,3) 的全域大小为 6，取 mode=[1] 得 3；对 stride=(1,4) 的布局，最大位移为 9，实际覆盖的地址跨度为 10 个槽。TiledMma 与 TiledCopy 在该 SDK 实现里走自己的 size 属性，必须区分对象种类。

<a id="detail-11"></a>

| 调用函数 | 局部表达式 | 随后的用途 |
| --- | --- | --- |
| run_gdn_decode_kernel_small_batch_pretranspose | `cute.size(q.shape[0])` | `grid_batch = B * HV` |
| GemmSm100._compute_stages | `cute.size(epi_tile[1])` | `cute.size(epi_tile[1]) <= 16` |
| dKGemmKernel.epilogue_scatter_reduce | `cute.size(tTR_tAcc.shape, mode=[3])` | `range(subtile_cnt)` |

<a id="detail-12"></a>

## 计算一份 staged tile 的存储应使用哪个字节数

固定实现先求 layout 的 cosize，再将 cosize×dtype.width 除以 8 向上取整。上例 10 个槽若为 FP16 需 20 B；若只用 6 个逻辑元素估计则会少 8 B。layout 为 None 时为 0；内层 Swizzle 取 outer 的 cosize，需要调用者保证置换落在相应陪域。若 ComposedLayout 内层是普通 Layout，则取内层 cosize。

<a id="detail-13"></a>

| 调用函数 | 局部表达式 | 随后的用途 |
| --- | --- | --- |
| KDAChunkwise.__call__ | `cute.size_in_bytes(self.q_dtype, q_smem_layout)` | `self.tma_copy_q_bytes = q_copy_size` |
| PersistentDenseGemmKernel.__call__ | `cute.size_in_bytes(self.a_dtype, a_smem_layout)` | `self.num_tma_load_bytes = (a_copy_size + b_copy_size) * atom_thr_size` |
| DenseGemmKernel.__call__ | `cute.size_in_bytes(self.a_dtype, a_smem_layout)` | `self.num_tma_load_bytes = (a_copy_size + b_copy_size) * atom_thr_size` |

<a id="detail-14"></a>

## 怎样给 ragged tile 保留全局坐标

identity tensor 存在的是坐标映射，按 shape=(2,3) 在 (1,2) 索引时得到坐标 (1,2)。实现 pack shape 并产生 identity tensor，无需真实输入数组。让它与数据使用相同的分块和分区，再以逻辑边界判定 lane；它本身不读取 A/B，也不是提前生成的数值掩码。

<a id="detail-15"></a>

| 调用函数 | 局部表达式 | 随后的用途 |
| --- | --- | --- |
| test_patched_setitem_forwards_canonicalized_index | `cute.make_identity_tensor((2, 3, 4))` | `tensor[:, 1, 2] = 'sentinel'` |
| store_scale_to_smem | `cute.make_identity_tensor((tile_m, tile_n))` | `tScS = thr_mma.partition_C(cS)` |
| CPDeltaRuleMNPrecomputeSm90.compute_loop_body | `cute.make_identity_tensor((self.D, self.BLK))` | `tYcK = y_thr_mma.partition_C(cK)` |

第一行是对 setter 转发参数的检验。具体到 shape=(2,3,4)，索引转成 (None,1,2)。[读写补丁的条件和本地算例](E70007-jit-targets-and-ffi-inputs.md#slice-canonicalization)

<a id="detail-16"></a>

## 给指针换一个 layout 会搬数据吗

make_tensor 把 iterator 和 layout 配成一个 view。连续存放 6 个值时，(2,3) 与 stride=(3,1) 将 (1,2) 映到第 5 个位置；改变 stride 会改变同一指针的取址。该创建动作没有读写数据；原 iterator 的地址空间、元素类型与 backing storage 的边界仍然有效。

<a id="detail-17"></a>

| 调用函数 | 局部表达式 | 随后的用途 |
| --- | --- | --- |
| MatrixInverse64x64.make_acc_as_a | `cute.make_tensor(a_tensor.iterator, layout=acc.layout)` | `op_as_acc.store(acc.load().to(dtype))` |
| FlashAttentionBackwardSm100.dQacc_reduce | `cute.make_tensor(tdQrdQ[None, stage].iterator, tdQsdQ_r2s.shape)` | `cute.copy(thr_copy_dQaccum_r2s, tdQrdQ_r2s, tdQsdQ_r2s)` |

<a id="detail-18"></a>

## 计算 tile 个数如何处理尾块

当输入和 tiler 都为整数时，固定实现使用 (n+t−1)//t。129 个元素、tile 宽 64 需要 3 个 tile，末 tile 仅 1 个有效元素。这个数仅用于覆盖范围，访问实际数据时仍须加尾部判断。嵌套 shape/tiler 走另一条 CuTe IR 分支，标量算例不可随意用于跨轴平铺。

<a id="detail-19"></a>

| 调用函数 | 局部表达式 | 随后的用途 |
| --- | --- | --- |
| RMSNormBackward.kernel | `cute.ceil_div(M, tiler_mn[0])` | `init_bidx < M_ceil` |
| run_gdn_decode_bf16state_mtp_ilp4 | `cute.ceil_div(v_dim, tile_v)` | `grid_size = B * HV * num_v_tiles` |
| AttentionMask.apply_mask_mod_sm100_vector | `cute.ceil_div(ncol, vec_size)` | `const_expr(cute.ceil_div(ncol, vec_size))` |

<a id="detail-20"></a>

## MNK 问题的 A、B 和 C 各自选哪些轴

CuTe local_tile 等价于先 zipped_divide 再按 rest 坐标取 tile。对 GEMM 的 (M,N,K)，A 的投影 (1,None,1) 选 M,K，B 的 (None,1,1) 选 N,K，C 的 (1,1,None) 选 M,N。以 M=65、tile_M=64 为例，最后一块的 overlay 并不会自行抹掉越界 lane。保留 None 的坐标可以留下切片维。

<a id="detail-21"></a>

| 调用函数 | 局部表达式 | 随后的用途 |
| --- | --- | --- |
| sgemm_kernel | `cute.local_tile(A, cta_tiler, tiler_coord, proj=(1, None, 1))` | `print(f'{LOG} gA {gA.type}')` |
| kernel | `cute.local_tile(mA_mkl, mma_tiler_mnk, mma_coord_mnk, proj=(1, None, 1))` | `tCgA = thr_mma.partition_A(gA)` |

<a id="detail-22"></a>

## 从 Python 形状、注册或验证入口追下一步

Python 的布局构造得到编译期对象。后续向 kernel 传递张量时，真实的 stride、dtype 和对齐承诺仍须与特化一致。[JIT 目标与 DLPack 形参](E70007-jit-targets-and-ffi-inputs.md)

<a id="quack-arch-entry"></a>

## 输入交给归约对象还是 GEMM 构建器

归约入口以行宽 N、输入 dtype、stage 数与中间归约类型初始化，后续再选 lane/row 与 cluster。GEMM 则按设备能力、A/B/C/D 类型、tile 与 epilogue 选择具体类。该版本还有 SM80/SM120 的独立配置生成，不能把旧资料列出的 SM90/SM100 当支持全集。

<a id="quack-arch-compile"></a>

## Python、MLIR、可加载模块与实际运行有哪些分界

CuTe DSL 的 Python callable 构建 IR，完成 lowering、PTX/二进制生成后仍需按相同的 ABI 参数进入设备。TVM-FFI 路径可配假 tensor、符号 shape 和环境流生成缓存签名；假输入不会产生 GPU 数值或性能结果。

<a id="quack-arch-cache"></a>

## 编译缓存和 autotune 缓存哪个需要重测

前者识别已绑定的 dtype、形状/布局、编译参数与目标对应的可执行对象，后者记录某组输入下选择的配置。新 driver、GPU、对齐或库版本可能只使原执行结果失去可比性，也可能要求重编。并行预编译用 worker 接收任务、生成结果并回传，未验证动作不算新 case；原缓存位置与当前进程的来源应保留。

<a id="quack-arch-search"></a>

## 两个 tile 都可构建时，哪一个算真正选择

旧调优候选包含 tile_m、tile_n、cluster_m/n、swap_ab、raster/swizzle 与设备条件。旧示意 128×192、cluster=(2,1)、max_swizzle_size=8 只是候选。固定本库按 SM80/90/100/120 分生成器，先排不合法配置，再在固定 shape、相同输出与计时窗内选；旧示意 warmup=5、rep=25 是该 benchmark 参数。启发式缩小搜索空间不等价于在原机验证所有候选。

<a id="quack-arch-framework"></a>

## custom_op 的 fake 行为和 autograd 后向谁读取真实张量

custom_op 暴露正常入口，register_fake 提供 shape/dtype/device 等编译元数据，不能证明真 kernel 执行。autograd 前向按实际算子保存后向所需值：Softmax 保存 y，再利用 dy 与 y 计算 dx；CE 还要保存 x/target/lse/weight，不能复用 Softmax 的缓存合同。

<a id="quack-arch-varlen"></a>

## ragged load 和 store 可以共用同一个指针平移吗

按序列的 offset 与真实 length 建立局部 slice，核 packed/ragged 维度与 tail。旧使用 ptr_shift 基于对齐为 TMA 视图平移；读侧越界处理、写侧前缀和相邻序列保护要分别验证。一个逻辑上相同的 shape 不会自动保证两端对齐或可写范围相同。

<a id="quack-arch-static-runtime"></a>

## 输入必须在编译期知道，还是可以在运行时改变

Constexpr 选择控制结构、类型、tile/stage 与资源；符号或运行整数可在同一已编译约束内变更。NamedTuple/dataclass 参数把张量指针、长度、选项送入设备 ABI；不要把 Python 对象字段数当作所有目标的运行参数数。按正常入口分别验证 compile/fake 元数据、不同输入的 reference 对照和设备实际运行，文件索引本身只作定位。

<a id="quack-epilogue-dispatch"></a>

## GEMM 的输入分派和 epilogue 如何彼此独立

A/B 输入精度、C/D 类型、矩阵/cluster 形状与架构确定基础 MMA；rowvec/colvec bias、激活/附加输出、swap_ab、persistent 调度等再决定可用的输出路径。CUDA capability、实例配置被列出和实际 GPU 执行分开。

<a id="quack-epilogue-hopper"></a>

## SM90 的 ping-pong 调度改变了谁读取与写回

GemmSm90 的这一 SS 变体由 TMA 将 A/B 搬入 shared，四个 warp 作为 warpgroup 发出 WGMMA，累加在寄存器。ping-pong 的不同 warpgroup 可以处理不同 output tile；要核 shared slot 的 full/empty 交接、WGMMA commit/wait 和回写。该示例 epi_stage 在 epi_tile_N≤16 时 4、否则 2，sched_stage 随 pingpong 取 2/1；这些只属于该配置，不是架构常数。

<a id="quack-epilogue-sm100"></a>

## SM100 的 UMMA、TMEM、CLC 与 gather_A 的资源怎样分开

该版 `GemmSm100` 按配置选 1/2-CTA 指令与 TMEM accumulator（SMEM 供哪些操作数视具体路径），生产、发射与回写 warp 各自维护对应数据与 barrier。四种调度模式分属不同机制：`NONE` 每 CTA 单 tile，`STATIC` 固定跨距，`DYNAMIC` 软件计数领取，`CLC` 硬件取消未启动工作。开启 `gather_A=True` 后变为 3 warpgroup / 384 线程（`504/3 = 168`），与 2 组方案的初始配额不同，寄存器重分配前须核对实际执行释放的 warp 数；同时不要把 `tcgen05` 单线程发射误认为 128 个发射者。

<a id="quack-epilogue-sm120"></a>

## 同名 Blackwell GEMM 为什么在 RTX 5090 需要不同 fragment

`GemmSm120` 选用 warp 级 `16×8×16` `MmaF16BF16Op`，需要经 `ldmatrix` 等指令把数据从 shared 搬入寄存器并在寄存器中累加——与 Hopper 的 warpgroup MMA 及 SM100 的 TMEM 均不同。选型时须核对 SM120 实现支持的 dtype、SMEM 上限及 DMA/MMA warp 数，不可直接套用 SM100 的 epilogue TMEM 布局。

<a id="quack-epilogue-linear-ce"></a>

## 线性层加 CE 分块时，哪些中间量需要跨 chunk 保存

按正常线性层的参数与可训练项核 x、weight、bias 的梯度；分块 CE 示例以 chunk_size=4096 示意，不要求为固定值。在可重用 workspace 里计算每块 logits/逐行 loss，dW 对各块累加；保留最后块/需要的 lse、target 与输入，按 autograd 或显式 backward 对齐 dX/dW。

<a id="quack-epilogue-round-schedule"></a>

## 随机舍入和 tile scheduler 的随机/顺序状态分别是什么

原实现对 FP32→BF16 的 packed 转换有 round-to-nearest 与 stochastic 选择。该示例每两项 FP32 消费一个 32-bit 随机值，一次 Philox 给四个值；必须在相同 seed/offset 和目标支持下重现。快速整除/指数近似另有数值域。tile scheduler 的 STATIC 步幅、DYNAMIC 原子索引、CLC 任务与 raster/swizzle 决定访存/分派次序，同一个随机种子不等于同一 tile 分配。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `PipelineTmaCpAsyncUmma.create` | 满足时拒绝 | `not isinstance(barrier_storage, cute.Pointer)` | `TypeError` |

## 相关条目

[CuTe 流水资源的生产、提交与等待](../cute-cpp/E60008-pipeline-storage-and-wait.md) · [CuTe DSL 的 copy 参与者和完成协议](E70003-async-copy-and-pipeline-completion.md)
