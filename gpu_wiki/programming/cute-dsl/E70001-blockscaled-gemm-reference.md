# E70001　CuTe DSL blockscaled GEMM 的独立参考

CUTLASS DSL 4.4.0 的 blockscaled GEMM 示例默认计算纯 `A×Bᵀ`，并将结果写入 `c_tensor`。建立数值参考时需分清两条路径与证据边界：

- **原示例默认路径**：使用与设备张量分离保存的 FP32 逻辑副本（`a_ref`、`b_ref`、`sfa_ref`、`sfb_ref`），按分组扩到 `K` 并在 FP32 中累加后与回读的 `c_tensor` 比对；它验证端到端逻辑算式，但不区分输入量化误差与 kernel 计算误差。
- **实际编码解码复算**：改用带舍入或饱和的新编码，或需要单独核对解包与 scale 物理排布时，应另取与被测端分离的真实 payload 与 scale 副本，各自解码后在 FP32 中沿 `K` 累加并转 BF16（不可拿 kernel 产出的 `D` 反推输入，否则形成循环验证）。在 `examples/operators` 运行 `python3 mxfp4_writeback.py`，即走后一条路径，逐项算出 129×128 个写回结果。

适用条件：CuTe DSL（CUTLASS DSL 4.4.0），以人工输入验证；[目标编译与离线边界见下文](#compile-target)。

[复算 16512 个写回位置](../../examples/operators/mxfp4_writeback.py)

<a id="contract"></a>

## 输入和验证

移植到带 `α`、旧 `C` 且允许 `C`/`D` 别名的 ABI 时，必须在写回前保存旧 `C`。`M129/N128/K256` 的人工题中，点积全为 28，乘 `α=0.5` 得 14，加原 `C=1` 得 15；16,512 个输出含尾行都需逐项核对。若把 K32 改写为两个 K16 的 UE4M3 scale，引入的量化误差应按转换后的实际 payload/scale 重新解码核算。SM103 例 89 在 `M128/N256/K64/L1` 下两侧 scale 的物理容量为 512 / 1,024 个元素。

<a id="input-contract"></a>

## 运行示例自带的参数检查

对 K-major 的 FP4 A/B，连续维需凑齐 16 B，即 `K` 为 32 的倍数。示例支持 E8M0 配分组长 32，或 E4M3 配分组长 16；MMA tile 的 `M=256` 时要求 cluster `M` 为偶数；输出为 BF16 且 N-major 时还检查 N 方向 32 B 对齐。该门禁只校验传入的类型、布局与几何参数。

<a id="reference-inputs"></a>

## Python 参考读的是什么，c_tensor 写的是什么

原示例先生成另存的 FP32 逻辑 `a_ref`、`b_ref`，再构建对应 A/B 类型的设备张量。逻辑 scale 参考形状为 `(L, M或N, ceil(K/VS))`；`sfa_ref`、`sfb_ref` 沿 `K` 展开并裁去尾部，另一路则按 128 行 × 4 个 K 分组组织物理块并转换为 MMA scale 编码。默认参考独立计算 `sum_k((a_ref × sfa_ref) × (b_ref × sfb_ref))`，把 `c_tensor` 回读为 FP32，BF16 比较取 `atol=tolerance`、`rtol=0.01`。改用带舍入或饱和的新编码时，必须另从实际编码后的 payload 与 scale 解码复算，才能分开定位量化误差与 kernel 计算误差。

<a id="detail-4"></a>

该接口本身只算缩放后的纯 `A×Bᵀ`（人工点积得 28）；若要与历史 ABI（`alpha=0.5` 得 14，加与旧 `D` 共享存储的 `C=1` 得 15）保持同一数学合同，须在最终转 BF16 **之前**施加 `alpha` 与可选旧 `C`，否则对已转成 BF16 的中间值再做 epilogue 会引入额外舍入。CPU 人工题的三个精确整数只验证选对了分支，一般输入仍须在原容差下独立核验。[CUDA 接口的 alpha、C 与 D 写回](../cuda-cpp/E50001-mxfp4-gemm-writeback.md)

<a id="compile-target"></a>

## 参数通过后，能生成哪个目标的指令

同一组人工描述符（M=N=128、K=768、L=1、VS32、cluster 1×1），在 4.4.0 cu13 以前端 `sm_103a` 编译，得到的 PTX ISA 9.1 有 `tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::2X`，同一模块的首个 `UTCOMMA` 位于函数相对偏移 `0x2370`。cubin SHA-256 为 `92620c7cb14259330327fe69289f4c53c8995cb3bebf2d12f9aa94627c423218`。同样的描述符在请求 sm_103 和 sm_103f 时也通过 can_implement，但 DSL 4.4.0 的 SM103MmaMXF4Op 白名单只收 sm_100a、sm_103a；两个请求均在生成 cubin 前抛 OpError。此处的成功止于虚拟描述符离线编译，尚缺该示例在目标设备的实际输出。NVIDIA 的示例源码采用 BSD-3-Clause，DSL 4.4.0 二进制发行包另有其发行许可。

<a id="compiled-modules"></a>

## 三个成功模块各自发出什么

在 103a 上，M128 的 VS32 用 scale_vec::2X，VS16 用 ::4X；后者的首个 UTCOMMA.BLOCK16 在自己的 0x2670。M256、cluster(2,1) 的 VS32 发 group::2，首个 UTCOMMA.2CTA 在自己的 0x28d0。对照时分别携带 PTX SHA、cubin SHA 及函数；全部属于离线编译。

<a id="detail-7"></a>

DSL 自己的三组 PTX/cubin 对；与例 89 分别取各自对象。[同一 cubin 的完整函数与相对偏移](../sass/E90001-cubin-function-offsets.md#same-cubin)

<a id="pipeline"></a>

## Python 编排怎样落到实际操作

从构造实际 MMA/copy atom 的 helper 下钻，核 CTA group、scale layout 和 shared 描述符。生产者的 barrier、消费者读取与后续 TMEM drain 共享 stage 的生命周期。运行时是否走到这个 kernel，需 wrapper 的有效分发和对应 launch。

<a id="detail-9"></a>

## NVFP4 GEMM 的四条 TMA 流如何对应数据和比例

A、B 装 nibble 数据，SFA、SFB 使用独立 scale 布局；四路各自调用 `make_tiled_tma_atom`，取对应的 GMEM tensor、shared layout 与 CTA tile。发起传输时须把各路预期字节加总到对应 pipeline stage，等待完成后再把 scale 搬入 MMA 的 TMEM scale 槽；单 warp 发起者仍需遵守全部参与方的完成与归还约定。WGMMA 的手动/TMA 两版只能作前代参考，不能照搬累加器位置；当 SFA/SFB 与 A/B 的比例分组不同时，需按各自布局核对该 stage 的字节数与消费位置。

<a id="detail-10"></a>

## SM100 helper 中 CTA group、TMEM allocator、TMA mask 是怎样串起来的

先按 dtype、scale vector、tile 与 1CTA/2CTA 选定 blockscaled tiled MMA，再基于同一 atom 和 cluster 生成 A/B/SFB 的 TMA atom 与 multicast mask。`TmemAllocator.allocate`/`retrieve_ptr`/`free` 须与列数及读者生命周期匹配；`get_tmem_load_op` 与 `make_tmem_copy` 构造 TMEM→register 读出，`get_smem_store_op` 选择最终 staging。`PipelineTmaUmma`、`PipelineUmmaAsync`、`PipelineAsyncUmma` 的生产者/消费者顺序各不相同；排查错误时依次核对 allocator、barrier 的 phase/bytes、地址对齐与实际目标。

<a id="detail-11"></a>

## 2CTA、cluster 与 epilogue tile 如何作为调优变量

先取实际设备的 `max_active_clusters`，选定合法的 cluster、tile 与精度后，用相同输入和数值容差比较；切换 2CTA 或启用 TMA store 会联动改变 SMEM、TMEM 与线程分工。编译期或 tracer 的调试输出仅反映选型与布局，吞吐须另取稳态 kernel 时间。

<a id="detail-12"></a>

## W4A4+LoRA 的“FA4 骨架”到底借了哪些部分

这是带低秩残差和逐列 affine 的 NVFP4 GEMM：它借用的是显式 warp 状态、持久 tile 循环和 2CTA 交接，算术本身不含 attention 的在线 softmax。v1 从 1CTA（按 M 选 128×128 或较大 tile）起步，单把 CTA group 改成 TWO 尚未同步更新 5 项依赖：AB stage、pair barrier、跨 tile 状态、LoRA 独立预取和 epilogue 数据。旧文中的 v1 约 27→28% MFU 与 pure CUTLASS 的 10–18 个百分点增益来自不同实现；B200 与 RTX PRO 6000 的 dense NVFP4 峰值与 binary 准入也须分开计。报告中的 `566→1685` 为 `+197.7%`；若按作者旧表以 `10 PFLOP/s` 作同一 dense 峰值，则分别对应 `5.66%` 与 `16.85%`，不能在同一个分母下把 566 写成 `4.2%`。

<a id="detail-13"></a>

## 把 LoRA 与主 MMA 写到相同 TMEM 后，wcscale 会乘到谁

两份 tiled MMA 须把同一输出坐标映到同一 TMEM 单元：首次写覆盖，后续开启累加；按 `stride=K_atoms/R_atoms` 插入一次 LoRA atom 需满足余数与 rank 条件。SFA/SFB 与 `ACCUMULATE` 的 setter 在 Python tracing 阶段绑定到具体发射点。举例：主积 2、LoRA 3、`wcscale` 4、`bias` 1 时，先合入再做 affine 得 `21`，只缩放主积再加 LoRA 得 `12`。2CTA 下的 leader、`extra_tx_count`、SMEM scale 阶段与持久坐标均不可简化为单一 warp 索引。

<a id="detail-14"></a>

## 为何没有输出、GPU busy 并不足以定位九分钟的挂起

该旧案例的根因在 phase 约定错配：单 stage 的 `pipeline_acc` 在初始化时预先 arrive，使 empty mbarrier 初始可用 parity 为 1，而生产者仍以 0 申请槽位，消费者又在等待生产者。示例将 `acc_producer_phase` 初值改为 1 解开互等，但这一改法仅在相同 init/phase 约定下有效；GPU 忙碌或超时本身不能定位其他 kernel。

<a id="detail-15"></a>

## LA 与 LU 应该都除以 2CTA 组大小吗

作者在 `R=128`、FP16、2CTA 下逐个核对 `stage=0` 的 `cosize`：`LA=16384` 元素（`32768 B`）与手算一致，`LU=8192` 元素（`16384 B`）只是手算 `32768 B` 的一半，因此只修 `LU` 的每 CTA 字节口径；多扣的 16 KiB 曾把 AB stages 从 4 压到 2（数值仍通过，但流水偏浅）。C1 的两级 LoRA prologue（改 LA/LU stage 数）与 LU 除以 pair 大小（改单 stage 每 CTA 字节数）虽都能释放主循环 stage，但不是同一个实验，须分轮对比。旧 B200 形状 `M=4352, K=3840, N=3072` 的 `566→1685 TFLOP/s`（约 `+197.7%`）与同形状 profiler 窗的 duration `−31.2%`、SM throughput `+11.99 pp`、SM active cycles `−36.3%` 各自使用不同分子分母，不可混用。

<a id="detail-16"></a>

## 同一 B200 的参考峰值、HMMA 子流水与跨卡 MFU 如何分开

`hmma subpipe active` 统计多种矩阵指令的活跃占比，不能单归因于 NVFP4，需结合 `UTCQMMA` 的 dtype 专项与指令 PC；`long_scoreboard` 常源于 L1TEX 数据依赖，也不直接等同于 shared load。B200 K-heavy `4352×15360×3840` 上，pure CUTLASS 1CTA 128×256、2CTA 256×128/256 依次为 `41.0%`、`59.0%`、`63.4%`，含 LoRA/affine 版本为 `27.3%`（同卡差 `36.1 pp`）。RTX PRO 6000 须用其自身峰值与模块对照，作者的 FP16 4/4、BF16 某工况 `−3.2 pp` 不能代换 B200 工作量或耗时；按两卡 `10` 与 `4 PFLOP/s` 归一化得到的峰值比 `2.5` 也不是 kernel 时长比。后续 overlapping accumulation 与更大 tile 会竞争同一 TMEM；含 LoRA 的 fp16/bf16 路径、pure CUTLASS 与 nunchaku 三套算术/实现分开记录。

## 相关条目

[MXFP4 GEMM 的解包、缩放与写回](../cuda-cpp/E50001-mxfp4-gemm-writeback.md) · [例 89 的 SFA、SFB 地址与容量](../cute-cpp/E60001-blockscaled-scale-layout.md) · [SM103 指令形式与汇编目标](../ptx/E80002-target-and-assembler-matrix.md)
