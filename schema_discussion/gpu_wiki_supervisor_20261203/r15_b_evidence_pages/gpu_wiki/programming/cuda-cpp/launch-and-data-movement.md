# CUDA 的数据路径、启动配置与验收


<a id="copy"></a>

## 向量化访问究竟要对齐什么

一个 128-bit cp.async 搬八个 bf16。除了第一条源地址，还要检查相邻线程的访问宽度、shared 下一行的 stride 和尾部。旧 SM120 GDN 示例的 stride 为 130 个 bf16，每行前进 260 B，破坏下一行所需的 16 B 对齐。TMA 的 tensor map 则核类型、维度、byte stride、box 和原语版本。

[多卡通信的实现前提](../../hardware/nvidia/B300_hardware_datasheet.md#interconnect)。源/目的 GPU、发起方、方向、CE/SM 分列；无同运行匹配时仅作方法导航。

[方向和参与者](../../microbench/nvidia/B300/memory.md#p2p)。nvbandwidth 原行的发起 GPU 与载荷方向分别核，read_ce 的远端为源。

[按架构、操作和条件进入专题分册](launch-and-data-movement-copy-guide.md)。


[按固定项目版本理解接口](library-contracts-copy.md)。

[接口的参数、形状和实际转调（1）](library-api-shapes-copy-1.md)。

[接口的参数、形状和实际转调（2）](library-api-shapes-copy-2.md)。

<a id="source-nv-tensor-p21"></a> **P21。** CC≥9.0；tensorMap 对齐 64 B，rank 1–5（有 interleave 至少 3），base 通常 16 B 对齐、strides 为 16 B 倍数且 <2^40。16U4_ALIGN16B 例外需 base/strides 各 32 B、globalDim[0] 为 128 倍数、boxDim[0]=128；16U4_ALIGN8B 要求 globalDim[0] 为 2 倍数。 这些是具名 TensorMap 枚举的要求。调用方选 packed-scalar 还是字节描述符应依其源码，不据类型名反推。  [原来源](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-driver-api/group__CUDA__TENSOR__MEMORY.html#group__CUDA__TENSOR__MEMORY_1ga7c7d2aaac9e49294304e755e6f341d7)

<a id="types"></a>

## 输入、累加、回写的精度分别是谁定的

以实际参数和消费端定解码方式。FP4 payload 的存储宽度可相同，scale 却可能是逻辑 FP32 powers of two、packed UE8M0 或 UE4M3。输入转换、累加器、epilogue 缩放、最后 cast 按运算顺序测试。

[按架构、操作和条件进入专题分册](launch-and-data-movement-types-guide.md)。


FP8 与 INT8 的紧凑 payload 均为 **1 B/元素**；给 128 个元素预留 128 B 是裸数据量。额外 scale、对齐和实际内存事务各有分母。[FP8 原授权数值键](../../hardware/nvidia/B300_hardware_datasheet.md#payload-fp8) · [INT8 原授权数值键](../../hardware/nvidia/B300_hardware_datasheet.md#payload-int8)。


[按固定项目版本理解接口](library-contracts-types.md)。

[接口的参数、形状和实际转调（1）](library-api-shapes-types-1.md)。

[接口的参数、形状和实际转调（2）](library-api-shapes-types-2.md)。

[接口的参数、形状和实际转调（3）](library-api-shapes-types-3.md)。

[BLACKWELL types 作用域](blackwell-types-body-contracts.md)。

[HOPPER types 作用域（1）](hopper-types-body-contracts-1.md)。

[HOPPER types 作用域（2）](hopper-types-body-contracts-2.md)。

[HOPPER types 作用域（3）](hopper-types-body-contracts-3.md)。

[PORTABLE types 作用域（1）](portable-types-body-contracts-1.md)。

[PORTABLE types 作用域（2）](portable-types-body-contracts-2.md)。

[PORTABLE types 作用域（3）](portable-types-body-contracts-3.md)。

[PORTABLE types 作用域（4）](portable-types-body-contracts-4.md)。

[PORTABLE types 作用域（5）](portable-types-body-contracts-5.md)。

[PORTABLE types 作用域（6）](portable-types-body-contracts-6.md)。

[PORTABLE types 作用域（7）](portable-types-body-contracts-7.md)。

[PORTABLE types 作用域（8）](portable-types-body-contracts-8.md)。

[PORTABLE types 作用域（9）](portable-types-body-contracts-9.md)。

[PORTABLE types 作用域（10）](portable-types-body-contracts-10.md)。

[PORTABLE types 作用域（11）](portable-types-body-contracts-11.md)。

[PORTABLE types 作用域（12）](portable-types-body-contracts-12.md)。

[PORTABLE types 作用域（13）](portable-types-body-contracts-13.md)。

[PORTABLE types 作用域（14）](portable-types-body-contracts-14.md)。

[PORTABLE types 作用域（15）](portable-types-body-contracts-15.md)。

[PORTABLE types 作用域（16）](portable-types-body-contracts-16.md)。

[PORTABLE types 作用域（17）](portable-types-body-contracts-17.md)。

[PORTABLE types 作用域（18）](portable-types-body-contracts-18.md)。

[PORTABLE types 作用域（19）](portable-types-body-contracts-19.md)。

[PORTABLE types 作用域（20）](portable-types-body-contracts-20.md)。

[PORTABLE types 作用域（21）](portable-types-body-contracts-21.md)。

[PORTABLE types 作用域（22）](portable-types-body-contracts-22.md)。

[PORTABLE types 作用域（23）](portable-types-body-contracts-23.md)。

[PORTABLE types 作用域（24）](portable-types-body-contracts-24.md)。

[PORTABLE types 作用域（25）](portable-types-body-contracts-25.md)。

[PORTABLE types 作用域（26）](portable-types-body-contracts-26.md)。

[PORTABLE types 作用域（27）](portable-types-body-contracts-27.md)。

[PORTABLE types 作用域（28）](portable-types-body-contracts-28.md)。

[PORTABLE types 作用域（29）](portable-types-body-contracts-29.md)。

[PORTABLE types 作用域（30）](portable-types-body-contracts-30.md)。

[PORTABLE types 作用域（31）](portable-types-body-contracts-31.md)。

[PORTABLE types 作用域（32）](portable-types-body-contracts-32.md)。

[PORTABLE types 作用域（33）](portable-types-body-contracts-33.md)。

[PORTABLE types 作用域（34）](portable-types-body-contracts-34.md)。

[PORTABLE types 作用域（35）](portable-types-body-contracts-35.md)。

[SM100 types 作用域（1）](sm100-types-body-contracts-1.md)。

[SM100 types 作用域（2）](sm100-types-body-contracts-2.md)。

[SM100 types 作用域（3）](sm100-types-body-contracts-3.md)。

[SM100 types 作用域（4）](sm100-types-body-contracts-4.md)。

[SM100 types 作用域（5）](sm100-types-body-contracts-5.md)。

[SM103 types 作用域](sm103-types-body-contracts.md)。

[SM120 types 作用域（1）](sm120-types-body-contracts-1.md)。

[SM120 types 作用域（2）](sm120-types-body-contracts-2.md)。

[SM50 types 作用域](sm50-types-body-contracts.md)。

[SM60 types 作用域（1）](sm60-types-body-contracts-1.md)。

[SM60 types 作用域（2）](sm60-types-body-contracts-2.md)。

[SM61 types 作用域](sm61-types-body-contracts.md)。

[SM70 types 作用域（1）](sm70-types-body-contracts-1.md)。

[SM70 types 作用域（2）](sm70-types-body-contracts-2.md)。

[SM75 types 作用域（1）](sm75-types-body-contracts-1.md)。

[SM75 types 作用域（2）](sm75-types-body-contracts-2.md)。

[SM75 types 作用域（3）](sm75-types-body-contracts-3.md)。

[SM75 types 作用域（4）](sm75-types-body-contracts-4.md)。

[SM75 types 作用域（5）](sm75-types-body-contracts-5.md)。

[SM80 types 作用域（1）](sm80-types-body-contracts-1.md)。

[SM80 types 作用域（2）](sm80-types-body-contracts-2.md)。

[SM80 types 作用域（3）](sm80-types-body-contracts-3.md)。

[SM80 types 作用域（4）](sm80-types-body-contracts-4.md)。

[SM80 types 作用域（5）](sm80-types-body-contracts-5.md)。

[SM80 types 作用域（6）](sm80-types-body-contracts-6.md)。

[SM80 types 作用域（7）](sm80-types-body-contracts-7.md)。

[SM80 types 作用域（8）](sm80-types-body-contracts-8.md)。

[SM80 types 作用域（9）](sm80-types-body-contracts-9.md)。

[SM80 types 作用域（10）](sm80-types-body-contracts-10.md)。

[SM80 types 作用域（11）](sm80-types-body-contracts-11.md)。

[SM80 types 作用域（12）](sm80-types-body-contracts-12.md)。

[SM89 types 作用域](sm89-types-body-contracts.md)。

[SM90 types 作用域（1）](sm90-types-body-contracts-1.md)。

[SM90 types 作用域（2）](sm90-types-body-contracts-2.md)。

[SM90 types 作用域（3）](sm90-types-body-contracts-3.md)。

[SM90 types 作用域（4）](sm90-types-body-contracts-4.md)。

[SM90 types 作用域（5）](sm90-types-body-contracts-5.md)。

[SM90 types 作用域（6）](sm90-types-body-contracts-6.md)。

[PORTABLE types 作用域](../cute-cpp/portable-types-body-contracts.md)。

[SM90 types 作用域](../cute-cpp/sm90-types-body-contracts.md)。

[SM100 config 的具体条件（1）](sm100-config-additional-contracts-1.md)。

[SM100 config 的具体条件（2）](sm100-config-additional-contracts-2.md)。

[SM100 config 的具体条件（3）](sm100-config-additional-contracts-3.md)。

[SM90 types 的具体条件](sm90-types-additional-contracts.md)。

[PORTABLE config 的具体条件（1）](portable-config-additional-contracts-1.md)。

[PORTABLE config 的具体条件（2）](portable-config-additional-contracts-2.md)。

[BLACKWELL types 的具体条件](blackwell-types-additional-contracts.md)。

[BLACKWELL config 的具体条件](blackwell-config-additional-contracts.md)。

[SM100 types 的具体条件](sm100-types-additional-contracts.md)。

[PORTABLE types 的具体条件（1）](portable-types-additional-contracts-1.md)。

[PORTABLE types 的具体条件（2）](portable-types-additional-contracts-2.md)。

[PORTABLE types 的具体条件（3）](portable-types-additional-contracts-3.md)。

[PORTABLE types 的具体条件（4）](portable-types-additional-contracts-4.md)。

[PORTABLE types 的具体条件（5）](portable-types-additional-contracts-5.md)。

[PORTABLE types 的具体条件（6）](portable-types-additional-contracts-6.md)。

[PORTABLE types 的具体条件（7）](portable-types-additional-contracts-7.md)。

[PORTABLE types 的具体条件（8）](portable-types-additional-contracts-8.md)。

[SM90 config 的具体条件（1）](sm90-config-additional-contracts-1.md)。

[SM90 config 的具体条件（2）](sm90-config-additional-contracts-2.md)。

[HOPPER types 的具体条件](hopper-types-additional-contracts.md)。

[HOPPER config 的具体条件](hopper-config-additional-contracts.md)。

[SM70 config 的具体条件](sm70-config-additional-contracts.md)。

[SM120 types 的具体条件（1）](sm120-types-additional-contracts-1.md)。

[SM120 types 的具体条件（2）](sm120-types-additional-contracts-2.md)。

[SM103 config 的具体条件](sm103-config-additional-contracts.md)。

[SM120 config 的具体条件](sm120-config-additional-contracts.md)。

[SM103 types 的具体条件](sm103-types-additional-contracts.md)。

[SM60 config 的具体条件](sm60-config-additional-contracts.md)。

[SM80 types 的具体条件](sm80-types-additional-contracts.md)。

[PORTABLE api 的具体条件](portable-api-additional-contracts.md)。

[SM100 api 的具体条件](sm100-api-additional-contracts.md)。

[SM90 api 的具体条件](sm90-api-additional-contracts.md)。

[HOPPER api 的具体条件](hopper-api-additional-contracts.md)。

[BLACKWELL api 的具体条件](blackwell-api-additional-contracts.md)。

[SM120 api 的具体条件](sm120-api-additional-contracts.md)。

<a id="geometry"></a>

## grid、block 和 cluster 怎样对应工作量

核绑定到实际 kernel 的 launch 配置、每 CTA 处理的 tile、尾块谓词及 cluster 维度。小 grid 在只量一或两个 SM 的探针有意如此；对完整算子要另外评估剩余波次与各组行数。

## 几个 lane、warp 或 CTA 共同工作


| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|

[按架构、操作和条件进入专题分册](launch-and-data-movement-geometry-guide.md)。


[按固定项目版本理解接口](library-contracts-geometry.md)。

[接口的参数、形状和实际转调](library-api-shapes-geometry.md)。

**是否应把网格改为 persistent work queue？** 在 ATH 的 B300 受限对照里，普通多波网格和 148 个常驻 CTA 加原子任务队列使用同一均匀负载，1 CTA/SM，每 CTA 128 线程。下列是各自的整核 wall 窗，单位 µs。先固定 CTA 总数和每个任务的 FFMA 迭代，再决定差异是否超过该测法的波动。

| CTA 总数 | FFMA 迭代 | 普通多波 µs | persistent µs | 原授权 UID |
|---|---|---|---|---|
| 148 | 200 | 7.552 | 7.584 | `c:grid_sched/88f088a9` |
| 296 | 200 | 8.608 | 8.544 | `c:grid_sched/917b2697` |
| 296 | 2000 | 20.736 | 20.864 | `c:grid_sched/caa13613` |
| 297 | 2000 | 27.68 | 27.648 | `c:grid_sched/f172f6c4` |
| 592 | 2000 | 36.032 | 35.744 | `c:grid_sched/5ab85e42` |

同为 296 CTA，200 次迭代时 persistent 的读数略低，2,000 次时略高；两次方向相反，需保留每格本身的测窗。五格都是均匀分布，单长尾负载另据相应 probe 评估。

同一均匀任务的完整字段和原回执分别见 [88f088a9](../../microbench/nvidia/B300/probe-grid-sched.md#grid-88f088a9) · [917b2697](../../microbench/nvidia/B300/probe-grid-sched.md#grid-917b2697) · [5ab85e42](../../microbench/nvidia/B300/probe-grid-sched.md#grid-5ab85e42) · [caa13613](../../microbench/nvidia/B300/probe-grid-sched.md#grid-caa13613) · [f172f6c4](../../microbench/nvidia/B300/probe-grid-sched.md#grid-f172f6c4)。

[Python 调用 · 可实例化的 dtype 与 tile（1）](python-configuration-and-runtime-arguments-1.md)。

[Python 调用 · 可实例化的 dtype 与 tile（2）](python-configuration-and-runtime-arguments-2.md)。

[Python 调用 · 可实例化的 dtype 与 tile（3）](python-configuration-and-runtime-arguments-3.md)。

[Python 调用 · 可实例化的 dtype 与 tile（4）](python-configuration-and-runtime-arguments-4.md)。

[Python 调用 · 流水、张量和测试实参](python-input-and-runtime-arguments.md)。

[分组与三角 tile 的调度、空分段和 host 预计算](grouped-tile-scheduling.md)。

<a id="impl-97737b863e26"></a>1SM cluster MMA mainloop 可与 direct-store 的 no-smem epilogue 配对。 | 作者对该实现的说明 | [71_blackwell_gemm_with_collective_builder.cu L501](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L501) · [71_blackwell_gemm_with_collective_builder.cu L507](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L507) · [71_blackwell_gemm_with_collective_builder.cu L507](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L507) |
| <a id="impl-d54eed6806a7"></a>2SM cluster MMA mainloop 的这里也支持 direct-store 的 no-smem epilogue。 | 作者对该实现的说明 | [71_blackwell_gemm_with_collective_builder.cu L512](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L512) · [71_blackwell_gemm_with_collective_builder.cu L518](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L518) · [71_blackwell_gemm_with_collective_builder.cu L518](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L518) |
| <a id="impl-fa7542bea202"></a>主循环先用 multicasted TMA.2SM 将 A 和 B 从 global 搬入共享内存。 | 作者对该实现的说明 | [04_mma_tma_2sm_sm100.cu L89](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/blackwell/04_mma_tma_2sm_sm100.cu#L89) · [04_mma_tma_2sm_sm100.cu L89](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/04_mma_tma_2sm_sm100.cu#L89) · [04_mma_tma_2sm_sm100.cu L89](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/blackwell/04_mma_tma_2sm_sm100.cu#L89) · [05_mma_tma_epi_sm100.cu L87](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L87) · [05_mma_tma_epi_sm100.cu L87](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L87) · [05_mma_tma_epi_sm100.cu L87](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L87) |
| <a id="impl-021520b8fb57"></a>CUTLASS KernelScheduleAuto 按 MMA tile、dtype 与 layout 选择 mxf8f6f4、mxf4 或 nvf4mxf4，以及 1/2 SM 的 tcgen05.mma(.sp)。 | 作者对该实现的说明 | [blackwell_functionality.md L422](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L422) · [blackwell_functionality.md L422](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L422) · [blackwell_functionality.md L422](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L422) |

<a id="synchronization"></a>

## 异步错误和数据可见性在哪里查

CTA 会合、warp 掩码和 stream event 分属不同范围。核调用返回及后续同步的异步错误，再看生产者完成、消费者何时读以及 buffer 何时允许覆盖。跨 stream 的事件依赖要对上实际 record 和 wait。

[按固定项目版本理解接口](library-contracts-synchronization.md)。

[接口的参数、形状和实际转调](library-api-shapes-synchronization.md)。

<a id="resources"></a>

## 资源是设备上限还是这个 kernel 的请求

cudaFuncSetAttribute 挂在具体函数。CTA 申请的 SMEM、workspace 和 register allocation 是不同字段。先查目标实例上限，再用同函数属性和原 launch 验证 residency，软件模型的拒绝仍需原错误码确认。

[实例资源与函数请求的条件](../../hardware/nvidia/B300_hardware_datasheet.md#execution-limits)。同一报告的 SMEM/寄存器字段可核；launch 可行性另需该函数、CTA/warp 分配粒度。

## 具体实现怎样处理资源预算


| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|

[按固定项目版本理解接口](library-contracts-resources.md)。

[接口的参数、形状和实际转调](library-api-shapes-resources.md)。

<a id="impl-0bf0801f5095"></a>局部声明把 num_sms、tc_util 初始化为 0；SM 数需要后续查询或赋值。 | 分支或运行时参数 | [device_runtime.hpp L15](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/device_runtime.hpp#L15) |
| <a id="impl-eed4687a02c0"></a>QK 点积中每四个 lane 作一组 reduce max。4 是算法子组宽度。 | 作者对该实现的说明 | [flash_attn_mma_share_kv.cu L533](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L533) · [flash_attn_mma_share_kv_F32F16F16F32.cu L538](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L538) · [flash_attn_mma_share_kv_F32F16F16F32_rr.cu L538](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L538) · [flash_attn_mma_share_kv_swizzle_q.cu L608](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L608) · [flash_attn_mma_share_kv_swizzle_qk.cu L624](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L624) · [flash_attn_mma_share_kv_swizzle_qkv.cu L637](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L637) · [flash_attn_mma_share_qkv.cu L468](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L468) · [flash_attn_mma_share_qkv_F32F16F16F32.cu L471](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L471) · [flash_attn_mma_share_qkv_F32F16F16F32_rr.cu L472](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L472) · [flash_attn_mma_share_qkv_Os2g.cu L461](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L461) · [flash_attn_mma_share_qkv_swizzle_q.cu L532](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L532) · [flash_attn_mma_share_qkv_swizzle_qk.cu L546](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L546) · [flash_attn_mma_share_qkv_swizzle_qkv.cu L557](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L557) · [flash_attn_mma_split_kv.cu L416](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L416) · [flash_attn_mma_split_q.cu L427](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L427) · [flash_attn_mma_tiling_qk.cu L490](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L490) · [flash_attn_mma_tiling_qk_F32F16F16F32.cu L493](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L493) · [flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu L441](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L441) · [flash_attn_mma_tiling_qk_swizzle_q.cu L628](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L628) · [flash_attn_mma_tiling_qk_swizzle_qk.cu L629](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L629) · [flash_attn_mma_tiling_qk_swizzle_qkv.cu L630](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L630) · [flash_attn_mma_tiling_qkv.cu L437](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L437) · [flash_attn_mma_tiling_qkv_F32F16F16F32.cu L440](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L440) · [flash_attn_mma_tiling_qkv_swizzle_q.cu L577](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L577) · [flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu L547](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L547) · [flash_attn_mma_tiling_qkv_swizzle_qk.cu L580](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L580) · [flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu L550](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L550) · [flash_attn_mma_tiling_qkv_swizzle_qkv.cu L578](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L578) · [flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu L580](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L580) · [prefill.cuh L741](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L741) · [prefill.cuh L814](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L814) |
| <a id="impl-ffbbf340c862"></a>softmax 求和沿每四个 lane 的子组做归约；用组宽计算交叉 lane 的交换步数。 | 作者对该实现的说明 | [flash_attn_mma_share_kv.cu L579](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L579) · [flash_attn_mma_share_kv_F32F16F16F32.cu L587](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L587) · [flash_attn_mma_share_kv_F32F16F16F32_rr.cu L587](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L587) · [flash_attn_mma_share_kv_swizzle_q.cu L654](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L654) · [flash_attn_mma_share_kv_swizzle_qk.cu L670](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L670) · [flash_attn_mma_share_kv_swizzle_qkv.cu L683](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L683) · [flash_attn_mma_share_qkv.cu L514](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L514) · [flash_attn_mma_share_qkv_F32F16F16F32.cu L520](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L520) · [flash_attn_mma_share_qkv_F32F16F16F32_rr.cu L521](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L521) · [flash_attn_mma_share_qkv_Os2g.cu L505](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L505) · [flash_attn_mma_share_qkv_swizzle_q.cu L578](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L578) · [flash_attn_mma_share_qkv_swizzle_qk.cu L592](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L592) · [flash_attn_mma_share_qkv_swizzle_qkv.cu L603](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L603) · [flash_attn_mma_split_kv.cu L487](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L487) · [flash_attn_mma_split_q.cu L474](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L474) · [flash_attn_mma_tiling_qk.cu L536](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L536) · [flash_attn_mma_tiling_qk_F32F16F16F32.cu L542](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L542) · [flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu L490](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L490) · [flash_attn_mma_tiling_qk_swizzle_q.cu L674](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L674) · [flash_attn_mma_tiling_qk_swizzle_qk.cu L675](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L675) · [flash_attn_mma_tiling_qk_swizzle_qkv.cu L676](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L676) · [flash_attn_mma_tiling_qkv.cu L483](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L483) · [flash_attn_mma_tiling_qkv_F32F16F16F32.cu L489](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L489) · [flash_attn_mma_tiling_qkv_swizzle_q.cu L623](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L623) · [flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu L596](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L596) · [flash_attn_mma_tiling_qkv_swizzle_qk.cu L626](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L626) · [flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu L599](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L599) · [flash_attn_mma_tiling_qkv_swizzle_qkv.cu L624](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L624) · [flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu L629](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L629) · [prefill.cuh L785](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L785) · [prefill.cuh L852](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L852) |
| <a id="impl-76e5ff64c8f0"></a>TiledCopy、BlockM、BlockK 的模板把 WARP_SIZE 的缺省值设为 32。 | 固定源中的构建或调用条件 | [hgemv_cute.cu L38](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L38) |
| <a id="impl-23ead79d7781"></a>该特化可由调用者显式给 WARP_SIZE，省略时取 32。 | 固定源中的构建或调用条件 | [hgemv_cute.cu L111](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L111) |
| <a id="impl-f12c824f9d69"></a>此 kernel 采用 block(32,4)。K 为 32 的整数倍时每次内迭可整段覆盖，否则按 NUM_WARPS 循环补齐。 | 作者对该实现的说明 | [notes-v2.cu L827](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L827) |
| <a id="impl-eff6b8f9e125"></a>ROW_PER_WARP=2 且 K_WARP_SIZE=16，一 warp 的前后两组 16 个 lane 分别处理一行。 | 作者对该实现的说明 | [notes-v2.cu L889](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L889) |
| <a id="impl-a5a1beb84882"></a>K_WARP_SIZE=16 时分成两组求和，各组的 k==0 lane 写回。 | 作者对该实现的说明 | [notes-v2.cu L904](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L904) |
| <a id="impl-c5d402cc7ade"></a>Q×Kᵀ 的 warp max 使用 4-lane 子组，操作的归约宽度是 4。 | 作者对该实现的说明 | [notes-v2.cu L2443](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2443) |
| <a id="impl-d61190a40595"></a>该 warp sum 用与 max 同样的 4-lane 子组。 | 作者对该实现的说明 | [notes-v2.cu L2487](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2487) |
| <a id="impl-05760d3a5ef1"></a>此类或函数的实现选择 32 lanes 作为一组，相关索引、归约或数据搬运按该组宽计算。 | 固定源中的构建或调用条件 | [air_top_p.cuh L345](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L345) · [alpha.py L23](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/alpha.py#L23) · [fuse_allreduce_rmsnorm_low_latency.h L370](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L370) · [global_memory_coalescing.py L295](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L295) · [gpu_pipe_microbench.py L67](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L67) · [hybrid_ep.cuh L1525](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1525) · [hybrid_ep.cuh L2496](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2496) · [hybrid_ep.cuh L2619](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2619) · [hybrid_ep.cuh L2908](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2908) · [hybrid_ep.cuh L3992](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3992) · [kda_fully_fused_sm100_wip.py L86](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L86) · [ln_silu_headers.cuh L471](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L471) · [ln_silu_headers.cuh L500](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L500) · [ln_silu_headers.cuh L518](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L518) · [mixed_comm.py L480](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L480) · [mixed_comm_decl.cuh L36](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm_decl.cuh#L36) · [moeCommKernelsCommon.h L40](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/moeCommKernelsCommon.h#L40) · [moeTopKFuncs.cuh L32](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L32) · [noAuxTcKernels.cu L18](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/noAuxTcKernels.cu#L18) · [norm.cuh L155](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L155) · [norm.cuh L277](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L277) · [norm.cuh L393](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L393) · [norm.cuh L42](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L42) · [norm.cuh L525](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L525) · [prefill.cuh L68](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L68) · [quantization_cute_dsl_utils.py L43](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L43) · [trtllm_allreduce.cuh L33](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L33) · [trtllm_alltoall.cuh L44](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L44) · [trtllm_mnnvl_allreduce.cuh L601](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L601) · [utils.cuh L256](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L256) · [warp_shuffle.h L105](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L105) · [warp_shuffle.h L153](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L153) · [warp_shuffle.h L201](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L201) · [warp_shuffle.h L62](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L62) |
| <a id="impl-c0efcac36036"></a>cluster 容量例使用 max_sm_per_gpc=20、cluster_size=8、sm_count=148 三个假设来说明按 GPC 放置。 | 作者对该实现的说明 | [tile_scheduler_params.h L62](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/tile_scheduler_params.h#L62) · [tile_scheduler_params.h L62](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/kernel/tile_scheduler_params.h#L62) · [tile_scheduler_params.h L62](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/tile_scheduler_params.h#L62) · [tile_scheduler_params.h L62](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/tile_scheduler_params.h#L62) · [tile_scheduler_params.h L62](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/kernel/tile_scheduler_params.h#L62) · [tile_scheduler_params.h L62](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/tile_scheduler_params.h#L62) · [tile_scheduler_params.h L62](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/tile_scheduler_params.h#L62) · [tile_scheduler_params.h L62](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/include/cutlass/gemm/kernel/tile_scheduler_params.h#L62) · [tile_scheduler_params.h L62](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/tile_scheduler_params.h#L62) |
| <a id="impl-3c88c82d0a1c"></a>内核列表生成器以 sm_count=16 枚举不足半波的 stream-K／单独 reduction 情形。 | 固定源中的构建或调用条件 | [emit_kernel_listing.py L632](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L632) · [emit_kernel_listing.py L640](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L640) · [emit_kernel_listing.py L640](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L640) · [emit_kernel_listing.py L641](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L641) · [emit_kernel_listing.py L695](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L695) · [emit_kernel_listing.py L695](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/emit_kernel_listing.py#L695) · [emit_kernel_listing.py L695](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/emit_kernel_listing.py#L695) · [emit_kernel_listing.py L695](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/emit_kernel_listing.py#L695) · [emit_kernel_listing.py L695](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L695) |
| <a id="impl-18eb2c31f322"></a>fake mode 返回 132；正常运行通过 torch.cuda.get_device_properties(device).multi_processor_count 查询当前设备。 | 分支或运行时参数 | [interface.py L499](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L499) · [interface.py L566](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L566) |
| <a id="impl-6971a29d751c"></a>num_sms 的局部初值为零。决定实际并发数需要查看随后设备查询或调用者回填。 | 分支或运行时参数 | [cascade.cuh L692](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L692) · [cascade.cuh L744](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L744) · [dispatch_radix_sort.cuh L697](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L697) · [dispatch_topk.cuh L352](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_topk.cuh#L352) · [launch.cuh L28](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/launch.cuh#L28) · [launcher.h L111](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/api/launcher.h#L111) · [page.cuh L337](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/page.cuh#L337) · [page.cuh L561](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/page.cuh#L561) · [pos_enc.cuh L1051](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L1051) · [pos_enc.cuh L1310](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L1310) · [pos_enc.cuh L1402](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L1402) |
| <a id="impl-ecf0769b0430"></a>仅在 sm_count&lt;=0 的分支回退到 188。此常量用于该工作路径的调度。 | 分支或运行时参数 | [sparse_mla_sm120_decode_dsv3_2.cu L84](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv3_2.cu#L84) |
| <a id="impl-cc37b318b563"></a>barrier 初始化的第一个参与参数依 isHeadPadded 选择 warp_size 或 1，另一参数为 nbMathWarps×warp_size。 | 固定源中的构建或调用条件 | [mha_sm90.cu L1449](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1449) |
| <a id="impl-184579ed0c96"></a>调用者保留正数 sm_count；传入零或负数时此处回退为 148。 | 分支或运行时参数 | [gqa_decode.py L2023](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2023) · [gqa_decode_paged.py L1926](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1926) |
| <a id="impl-f281d2a31827"></a>kLOG2_WARP_SIZE=5 是 32-lane 分组的二进制位数。 | 固定源中的构建或调用条件 | [fuse_allreduce_rmsnorm_low_latency.h L371](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L371) · [trtllm_mnnvl_allreduce.cuh L602](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L602) |
| <a id="impl-1d132e8e2ba6"></a>num_blocks_per_sm、num_sms 和 dev_id 在此处均初始化为零；运行值需要接下来的查询。 | 分支或运行时参数 | [norm.cuh L366](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L366) |
| <a id="impl-4465f099876a"></a>这条 traits 赋值将当前 warp_size 配成 32。 | 固定源中的构建或调用条件 | [arch_traits.h L171](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L171) |
| <a id="impl-55782da91992"></a>单节点为网络发送分配 0 个线程；跨节点已注册网络缓冲使用 1 个 warp，其余用 6 个 warp。 | 固定源中的构建或调用条件 | [all_gather.h L251](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_gather.h#L251) |
| <a id="impl-66ec054b0363"></a>MaxSend&gt;0 且 nthreads 达到 NCCL_SIMPLE_EXTRA_GROUP_IF_NTHREADS_GE 时，nworkers 扣除一个 warp。 | 固定源中的构建或调用条件 | [prims_simple.h L597](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_simple.h#L597) |
| <a id="impl-d9cd1363b955"></a>单节点为网络接收分配 0 个线程；跨节点按 netRegUsed 选择 1 或 6 个 warp。 | 固定源中的构建或调用条件 | [reduce_scatter.h L221](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_scatter.h#L221) |
| <a id="impl-701e89450d4b"></a>函数缺省分片起点 sm_id=0、分片数 num_sms=1，另有 offset=0。 | 固定源中的构建或调用条件 | [buffer.cuh L70](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/buffer.cuh#L70) · [buffer.cuh L81](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/buffer.cuh#L81) |
| <a id="impl-e4a8ca39dc2e"></a>调用可覆盖参数 sm_id 和 num_sms，省略时分别为 0 和 1。 | 固定源中的构建或调用条件 | [buffer.cuh L136](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/buffer.cuh#L136) |
| <a id="impl-ec8b3530a5ad"></a>该实例在编译期固定 num_sms=1，反映这里的工作分片数。 | 固定源中的构建或调用条件 | [nixl_ep_ll.cu L1086](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1086) · [nixl_ep_ll.cu L1103](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1103) · [nixl_ep_ll.cu L1119](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1119) |
| <a id="impl-7065a6d96345"></a>作者按 512 个元素及四类原生指令的倒吞吐 1/64、1/64、1/16、1/256 相加，估得约 50 cycles。该式是吞吐下界估算。 | 作者对该实现的说明 | [20250929-hopper-fp8-sparse-deep-dive.md L25](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/docs/20250929-hopper-fp8-sparse-deep-dive.md#L25) |
| <a id="impl-ee079e969d56"></a>该实例将静态 shared 分配控制在 48 KB 以下。 | 作者对该实现的说明 | [hgemm_wmma_stage.cu L1019](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1019) |
| <a id="impl-b93eb7fc1578"></a>128×128 tile、MMA 4×2 与 warp 2×4 (32,64) 的实现请求 98,304 B 动态共享内存。 | 作者对该实现的说明 | [hgemm_wmma_stage.cu L1095](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1095) |
| <a id="impl-d02d75da029c"></a>256×256 tile、MMA 4×4 与 warp 4×4 (64,64,16) 的实现请求 98,304 B 动态共享内存。 | 作者对该实现的说明 | [hgemm_wmma_stage.cu L1233](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1233) |
| <a id="impl-8f35bebaf32e"></a>256×128 tile、warp 4×4 的配置申请 98,304 B 动态共享内存。 | 作者对该实现的说明 | [hgemm_wmma_stage.cu L1355](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1355) |
| <a id="impl-9cc80b0ed0b1"></a>此教学估算以每 SM 65,536 个 32-bit 寄存器计算 256 KiB。 | 作者对该实现的说明 | [notes-v2.cu L30](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L30) |
| <a id="impl-c6082c809bda"></a>此教程按 Hopper 共享内存/L1 的 carveout 解释约 228 KB 的每 SM 资源预算。 | 作者对该实现的说明 | [notes-v2.cu L31](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L31) |
| <a id="impl-f51ddd18e8fa"></a>教程给出的 L2 模型为跨 SM 共享的 50 MB、约 12 TB/s；该文件未给同窗实测。 | 作者对该实现的说明 | [notes-v2.cu L37](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L37) |
| <a id="impl-c93d8b34ebdb"></a>教程的 L1/SMEM 对照假设约 19 TB/s、约 228 KB/SM，用于分析层级带宽。 | 作者对该实现的说明 | [notes-v2.cu L38](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L38) |
| <a id="impl-e2e61255fd41"></a>s_a[BM][BK] 与 s_b[BK][BN] 各以 float 分配；单个 32×32 float tile 需要 4 KiB。总量应加上两数组。 | 固定源中的构建或调用条件 | [notes-v2.cu L943](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L943) |
| <a id="impl-d5baecd865d6"></a>128×128 的该配置需要动态共享内存 98,304 B (96 KiB)。 | 作者对该实现的说明 | [sgemm_wmma_tf32_stage.cu L529](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L529) |
| <a id="impl-2d5f5baf3ddd"></a>BV=64、occupancy 目标为 1、预算 228 KB 时，源实现预定 pipeline stage 分配。 | 作者对该实现的说明 | [chunk_delta_h_sm100.py L143](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L143) |
| <a id="impl-98ba01d9bb52"></a>该实现按 occupancy 目标 1 给共享存储留约 228 KB。 | 作者对该实现的说明 | [chunk_delta_h_pipeline.md L102](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/docs/chunk_delta_h_pipeline.md#L102) |
| <a id="impl-34bdf8bb636a"></a>以 persistent 执行时模型共享用量约 192 KB，非 persistent 配置约 120 KB。 | 作者对该实现的说明 | [fwd_o_pipeline.md L87](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/docs/fwd_o_pipeline.md#L87) |
| <a id="impl-40a7dd453cb9"></a>启用 TMA store 的 epilogue 将数据分为 8 KB 块，按这一块的字节数估算每个 stage 的 buffer。 | 作者对该实现的说明 | [dense_gemm_5.py L548](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L548) · [dense_gemm_6.py L624](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L624) · [dense_gemm_7.py L686](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L686) |
| <a id="impl-9999493a7ac4"></a>此 Blackwell 样例展示两个 SM 协同的张量计算模式。 | 作者对该实现的说明 | [README.md L53](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/README.md#L53) · [README.md L53](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/README.md#L53) · [README.md L53](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/README.md#L53) |
| <a id="impl-642f310cde21"></a>样例将 TMEM 组织表为 128 lanes×512 columns×4 B，即 256 KiB。 | 作者对该实现的说明 | [tgv_gqa.cuh L796](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L796) · [tgv_gqa.cuh L883](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L883) |
| <a id="impl-729709435e5a"></a>这些 SM100 集合式 kernel 将 barrier 放进 shared memory 的低 8 KiB，布局时为它保留这段地址。 | 作者对该实现的说明 | [sm100_gemm_array_tma_warpspecialized.hpp L189](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L189) · [sm100_gemm_array_tma_warpspecialized_mma_transform.hpp L200](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L200) · [sm100_gemm_array_tma_warpspecialized_mma_transform.hpp L200](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L200) · [sm100_gemm_array_tma_warpspecialized_mma_transform.hpp L200](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L200) · [sm100_gemm_array_tma_warpspecialized_mma_transform.hpp L200](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L200) · [sm100_gemm_array_tma_warpspecialized_mma_transform.hpp L200](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L200) · [sm100_gemm_tma_warpspecialized.hpp L184](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L184) · [sm100_gemm_tma_warpspecialized_mma_transform.hpp L189](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L189) · [sm100_gemm_tma_warpspecialized_mma_transform.hpp L189](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L189) · [sm100_gemm_tma_warpspecialized_mma_transform.hpp L189](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L189) · [sm100_gemm_tma_warpspecialized_mma_transform.hpp L189](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L189) · [sm100_sparse_gemm_tma_warpspecialized.hpp L189](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L189) · [sm100_sparse_gemm_tma_warpspecialized.hpp L189](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L189) · [sm100_sparse_gemm_tma_warpspecialized.hpp L189](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L189) · [sm100_sparse_gemm_tma_warpspecialized.hpp L189](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L189) · [sm103_blockscaled_gemm_array_tma_warpspecialized.hpp L198](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L198) · [sm103_blockscaled_gemm_array_tma_warpspecialized.hpp L198](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L198) · [sm103_blockscaled_gemm_array_tma_warpspecialized.hpp L198](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L198) · [sm103_blockscaled_gemm_array_tma_warpspecialized.hpp L198](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L198) · [sm103_blockscaled_gemm_array_tma_warpspecialized.hpp L198](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L198) · [sm103_blockscaled_gemm_tma_warpspecialized.hpp L184](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L184) · [sm103_blockscaled_gemm_tma_warpspecialized.hpp L184](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L184) · [sm103_blockscaled_gemm_tma_warpspecialized.hpp L184](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L184) · [sm103_blockscaled_gemm_tma_warpspecialized.hpp L184](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L184) · [sm103_blockscaled_gemm_tma_warpspecialized.hpp L184](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L184) |
| <a id="impl-439ca1eefe3a"></a>CUTLASS 例用 16816 Tensor Core 类型筛选 Ampere 卷积 kernel。 | 作者对该实现的说明 | [quickstart.md L639](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L639) · [quickstart.md L639](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L639) |
| <a id="impl-f224229f0806"></a>fprop 筛选例另要求 FP16 输入、FP32 累加和 Ampere 16816。 | 作者对该实现的说明 | [quickstart.md L649](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L649) · [quickstart.md L649](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L649) |
| <a id="impl-4db5f29f8f1e"></a>SM86/89 的这条 99 KB 路径关闭 dropout，V 驻寄存器，且关闭双缓冲。 | 固定源中的构建或调用条件 | [flash_bwd_launch_template.h L300](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L300) |
| <a id="impl-f9203cae05da"></a>SM86/89 的源注释将 causal 的 64×64 与 non-causal 的 128×32 区分；后者耗 48 KB，可让 2 CTA/SM 驻留。 | 作者对该实现的说明 | [flash_fwd_launch_template.h L232](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L232) · [flash_fwd_launch_template.h L245](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L245) |
| <a id="impl-1e332d4ee63a"></a>A100 上该分支选择 128×64、128 KB shared 的 tile。 | 作者对该实现的说明 | [flash_fwd_launch_template.h L291](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L291) · [flash_fwd_launch_template.h L304](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L304) |
| <a id="impl-c6e2c2b2625f"></a>该模块复用 SM80 算法时把 163 KB 预算收紧至 99 KB。 | 作者对该实现的说明 | [flash_bwd_sm120.py L5](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L5) · [flash_fwd_sm120.py L5](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L5) |
| <a id="impl-9ed9a846971d"></a>此处在 SM120 上沿用 SM80 逻辑，以 99 KB 的 shared 预算选择可用配置。 | 固定源中的构建或调用条件 | [flash_bwd_sm120.py L30](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L30) · [flash_fwd_sm120.py L33](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L33) |
| <a id="impl-3e17dda658a0"></a>hdim=128、80×128 时对齐可把 shared 总量从 227 推至 228 KB。实现沿用 non-GQA epilogue 的对齐以避免多占空间。 | 作者对该实现的说明 | [epilogue_bwd.hpp L351](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L351) |
| <a id="impl-22ec35e99696"></a>源注释将 shared 总用量由 227 到 228 KB 的变化与该 launch 的 invalid argument 联系。 | 作者对该实现的说明 | [mainloop_fwd_sm90_tma_gmma_ws.hpp L306](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L306) |
| <a id="impl-f2013896990d"></a>gated-delta-net 的固定布局预算合计 225.5 KB；其中 Q 槽为 32,768 B、1 stage。 | 固定源中的构建或调用条件 | [gated_delta_net_chunked.py L57](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L57) |
| <a id="impl-799607b062f6"></a>D≤64 这一支以 KV_BUF=3 估 16+96+96≈208 KB，以约 228 KB 作本实现上限。 | 作者对该实现的说明 | [fmha_library.py L255](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L255) |
| <a id="impl-cc2a94af65ac"></a>D=128 这一支用 KV_BUF=2，32+64+64≈160 KB。 | 作者对该实现的说明 | [fmha_library.py L259](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L259) |
| <a id="impl-a1da4660f01b"></a>D=192 时三个 48 KB 区段合计约 144 KB。 | 作者对该实现的说明 | [fmha_library.py L262](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L262) |
| <a id="impl-208bfd63c993"></a>D=256 时三个 64 KB 区段合计约 192 KB。 | 作者对该实现的说明 | [fmha_library.py L263](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L263) |
| <a id="impl-4d25beb9da56"></a>该 dtype 支的 D≤64 取 KV_BUF=4，四区段 8+64+64+16≈152 KB。 | 作者对该实现的说明 | [fmha_library.py L267](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L267) |
| <a id="impl-b4cfa87d3bd8"></a>同一支 D≤128 取 KV_BUF=2，16+64+64+32≈176 KB。 | 作者对该实现的说明 | [fmha_library.py L271](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L271) |
| <a id="impl-6c980bb3daf0"></a>KV_BUF=2 的该基础布局为 32+64+64+32≈192 KB。 | 作者对该实现的说明 | [fmha_library.py L278](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L278) |
| <a id="impl-0a56f5b32ff2"></a>固定分配 32 行，约多用 2 KB shared，避免 D=64、V_TILE=16 的越界；读写仍依据有效行数。 | 作者对该实现的说明 | [recurrent_kda.py L1200](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1200) |
| <a id="impl-3ad229195a9c"></a>此处保留 ties 时的稳定 behavior；强制额外 tie-break 约需 128 KB/block。 | 作者对该实现的说明 | [sampling.py L1384](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L1384) |
| <a id="impl-97918a6b891b"></a>head_dim=512 单个或 ragged kernel 的 K/V tiles 要在 99 KB SKU 上放下，实现有条件共享 K/V 布局。 | 作者对该实现的说明 | [prefill.cuh L108](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L108) |
| <a id="impl-c348aaad3cd9"></a>99 KB shared 且 NUM_WARPS_KV=2 时也让 FP8 使用这条布局。 | 作者对该实现的说明 | [prefill.cuh L2048](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2048) · [prefill.cuh L3431](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3431) |
| <a id="impl-1648b58fd5be"></a>SG 的编译期断言要求 TOTAL≤101,376 B（99 KiB/block）。 | 固定源中的构建或调用条件 | [smem_layout.cuh L98](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L98) |
| <a id="impl-c56138623ec0"></a>MG 的编译期断言同样要求 TOTAL≤101,376 B。 | 固定源中的构建或调用条件 | [smem_layout.cuh L148](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L148) |
| <a id="impl-72f194cecced"></a>此布局允许多个 CTA 为 SM100 的 2SM MMA 共享相应的操作数布局。 | 作者对该实现的说明 | [tgv_gemm.cuh L230](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L230) |
| <a id="impl-ee123790b091"></a>当 NPREDICTED≤ATOM_ROWS 时，行 tile 模式可省至多 2 KB shared；多出的输出行在写 global 时屏蔽。 | 作者对该实现的说明 | [kernel_checkpointing_ssu.cuh L137](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L137) |
| <a id="impl-ab423ec9db4b"></a>另一行 tile 优化用 stride 0 复用首行，可省至多 1 KB，NPREDICTED&gt;ATOM_ROWS 时无该收益。 | 作者对该实现的说明 | [kernel_checkpointing_ssu.cuh L153](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L153) |
| <a id="impl-66880a44a123"></a>K_BIG 处按 warp 切 B，降低每次 replay 的 shared 读取 18→12 KB（约 33%），并允许 D_PER_CTA&lt;64。 | 作者对该实现的说明 | [kernel_checkpointing_ssu.cuh L266](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L266) |
| <a id="impl-57e087439dbe"></a>使用 --redux-op 选择操作；别名只能指示测量意图，还要核实际 SASS。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L144](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L144) |
| <a id="impl-6504fc5288c1"></a>C++ 入口的整数和选择 --single --redux 4 --redux-op sum_s32。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L147](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L147) |
| <a id="impl-4cfd7c31206d"></a>Python 驱动的整数和选择 --no-suite --redux --redux-op sum_s32。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L151](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L151) |
| <a id="impl-2541774fa9e2"></a>调用测试时以 --single --smem none --cred-f32 4 选独立的四链浮点归约。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L201](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L201) |
| <a id="impl-5269d981eab9"></a>该命令的附加条件为 rep=1、warmup=0、每 block 另预留 1 KiB shared。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L226](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L226) |
| <a id="impl-963efa506c10"></a>先在生成的 PTX 中计数精确 redux.sync.max.f32。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L228](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L228) |
| <a id="impl-ce002b8cbdc2"></a>再反汇编同一对象并计数 CREDUX.MAX.F32，验证后端指令是否出现。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L229](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L229) |
| <a id="impl-780ca5ed8bdb"></a>发行记录的修复针对超过 48 KB 的动态共享申请，需显式为函数 opt in。 | 作者对该实现的说明 | [README.md L117](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/README.md#L117) · [README.md L119](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/README.md#L119) |
| <a id="impl-0f5852eaa1f9"></a>该工作负载在约 100 KB/SM 的架构上扩大 chunk 会占据更多 shared、降低驻留；作者比较了 D=640 的 L20。 | 作者对该实现的说明 | [_utils.py L66](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L66) |
| <a id="impl-18bd6c3ad0a6"></a>该实现构建时限制静态 shared memory/block≤48 KB。 | 固定源中的构建或调用条件 | [kernel_batched_topk.cuh L160](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_batched_topk.cuh#L160) |
| <a id="impl-5f149563c287"></a>在此路径超过可移植的 48 kB shared 需要开启 opt-in。 | 作者对该实现的说明 | [configuration.h L238](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/configuration.h#L238) |
| <a id="impl-b4815d85552b"></a>测试先访问 256 MB 数据刷 L2；比较测量时应复现这个预处理工作集。 | 作者对该实现的说明 | [utils.py L117](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/utils.py#L117) |

<a id="dispatch"></a>

## 怎样识别实际后端

从 forward 或导入的实际 callable 追到 native binding、构建参数、运行门禁与被选函数。一个 header 中有若干 specialization，运行条件或 NCU 窗才能确定哪支被测。

[按架构、操作和条件进入专题分册](launch-and-data-movement-dispatch-guide.md)。


[按固定项目版本理解接口](library-contracts-dispatch.md)。

[接口的参数、形状和实际转调（1）](library-api-shapes-dispatch-1.md)。

[接口的参数、形状和实际转调（2）](library-api-shapes-dispatch-2.md)。

[BLACKWELL implementation 作用域](blackwell-implementation-body-contracts.md)。

[PORTABLE implementation 作用域（1）](portable-implementation-body-contracts-1.md)。

[PORTABLE implementation 作用域（2）](portable-implementation-body-contracts-2.md)。

[PORTABLE implementation 作用域（3）](portable-implementation-body-contracts-3.md)。

[PORTABLE implementation 作用域（4）](portable-implementation-body-contracts-4.md)。

[SM100 implementation 作用域](sm100-implementation-body-contracts.md)。

[SM103 implementation 作用域](sm103-implementation-body-contracts.md)。

[SM120 implementation 作用域](sm120-implementation-body-contracts.md)。

[SM90 implementation 作用域](sm90-implementation-body-contracts.md)。

[PORTABLE implementation 作用域](../cute-cpp/portable-implementation-body-contracts.md)。

[PORTABLE api 的具名调用（1）](portable-api-reader-contracts-1.md)。

[PORTABLE api 的具名调用（2）](portable-api-reader-contracts-2.md)。

[PORTABLE api 的具名调用（3）](portable-api-reader-contracts-3.md)。

[PORTABLE api 的具名调用（4）](portable-api-reader-contracts-4.md)。

[PORTABLE api 的具名调用（5）](portable-api-reader-contracts-5.md)。

[PORTABLE api 的具名调用（6）](portable-api-reader-contracts-6.md)。

[PORTABLE api 的具名调用（7）](portable-api-reader-contracts-7.md)。

[PORTABLE api 的具名调用（8）](portable-api-reader-contracts-8.md)。

[PORTABLE api 的具名调用（9）](portable-api-reader-contracts-9.md)。

[PORTABLE api 的具名调用（10）](portable-api-reader-contracts-10.md)。

[PORTABLE api 的具名调用（11）](portable-api-reader-contracts-11.md)。

[PORTABLE api 的具名调用（12）](portable-api-reader-contracts-12.md)。

[PORTABLE api 的具名调用（13）](portable-api-reader-contracts-13.md)。

[PORTABLE api 的具名调用（14）](portable-api-reader-contracts-14.md)。

[PORTABLE api 的具名调用（15）](portable-api-reader-contracts-15.md)。

[PORTABLE api 的具名调用（16）](portable-api-reader-contracts-16.md)。

[PORTABLE api 的具名调用（17）](portable-api-reader-contracts-17.md)。

[PORTABLE api 的具名调用（18）](portable-api-reader-contracts-18.md)。

[PORTABLE api 的具名调用（19）](portable-api-reader-contracts-19.md)。

[PORTABLE api 的具名调用（20）](portable-api-reader-contracts-20.md)。

[PORTABLE api 的具名调用（21）](portable-api-reader-contracts-21.md)。

[PORTABLE api 的具名调用（22）](portable-api-reader-contracts-22.md)。

[PORTABLE api 的具名调用（23）](portable-api-reader-contracts-23.md)。

[PORTABLE api 的具名调用（24）](portable-api-reader-contracts-24.md)。

[PORTABLE api 的具名调用（25）](portable-api-reader-contracts-25.md)。

[PORTABLE api 的具名调用（26）](portable-api-reader-contracts-26.md)。

[PORTABLE api 的具名调用（27）](portable-api-reader-contracts-27.md)。

[PORTABLE api 的具名调用（28）](portable-api-reader-contracts-28.md)。

[PORTABLE api 的具名调用（29）](portable-api-reader-contracts-29.md)。

[PORTABLE api 的具名调用（30）](portable-api-reader-contracts-30.md)。

[PORTABLE api 的具名调用（31）](portable-api-reader-contracts-31.md)。

[PORTABLE api 的具名调用（32）](portable-api-reader-contracts-32.md)。

[PORTABLE api 的具名调用（33）](portable-api-reader-contracts-33.md)。

[PORTABLE api 的具名调用（34）](portable-api-reader-contracts-34.md)。

[PORTABLE api 的具名调用（35）](portable-api-reader-contracts-35.md)。

[PORTABLE api 的具名调用（36）](portable-api-reader-contracts-36.md)。

[PORTABLE api 的具名调用（37）](portable-api-reader-contracts-37.md)。

[PORTABLE api 的具名调用（38）](portable-api-reader-contracts-38.md)。

[PORTABLE api 的具名调用（39）](portable-api-reader-contracts-39.md)。

[PORTABLE api 的具名调用（40）](portable-api-reader-contracts-40.md)。

[PORTABLE api 的具名调用（41）](portable-api-reader-contracts-41.md)。

[PORTABLE api 的具名调用（42）](portable-api-reader-contracts-42.md)。

[PORTABLE api 的具名调用（43）](portable-api-reader-contracts-43.md)。

[PORTABLE api 的具名调用（44）](portable-api-reader-contracts-44.md)。

[PORTABLE api 的具名调用（45）](portable-api-reader-contracts-45.md)。

[PORTABLE api 的具名调用（46）](portable-api-reader-contracts-46.md)。

[PORTABLE api 的具名调用（47）](portable-api-reader-contracts-47.md)。

[PORTABLE api 的具名调用（48）](portable-api-reader-contracts-48.md)。

[PORTABLE api 的具名调用（49）](portable-api-reader-contracts-49.md)。

[PORTABLE api 的具名调用（50）](portable-api-reader-contracts-50.md)。

[PORTABLE api 的具名调用（51）](portable-api-reader-contracts-51.md)。

[PORTABLE api 的具名调用（52）](portable-api-reader-contracts-52.md)。

[PORTABLE api 的具名调用（53）](portable-api-reader-contracts-53.md)。

[SM100 types 的具名调用（1）](sm100-types-reader-contracts-1.md)。

[SM100 types 的具名调用（2）](sm100-types-reader-contracts-2.md)。

[BLACKWELL api 的具名调用（1）](blackwell-api-reader-contracts-1.md)。

[BLACKWELL api 的具名调用（2）](blackwell-api-reader-contracts-2.md)。

[SM100 api 的具名调用](sm100-api-reader-contracts.md)。

[SM90 api 的具名调用（1）](sm90-api-reader-contracts-1.md)。

[SM90 api 的具名调用（2）](sm90-api-reader-contracts-2.md)。

[SM90 types 的具名调用](sm90-types-reader-contracts.md)。

[SM80 api 的具名调用](sm80-api-reader-contracts.md)。

[HOPPER api 的具名调用](hopper-api-reader-contracts.md)。

[PORTABLE types 的具名调用](portable-types-reader-contracts.md)。

[HOPPER types 的具名调用](hopper-types-reader-contracts.md)。

[SM103 api 的具名调用](sm103-api-reader-contracts.md)。

[BLACKWELL types 的具名调用](blackwell-types-reader-contracts.md)。

[SM80 types 的具名调用](sm80-types-reader-contracts.md)。

[SM120 api 的具名调用](sm120-api-reader-contracts.md)。

[归档 CUTLASS 生成头 · CUDA 调用与发射几何](archived-library-calls.md)。

<a id="validation"></a>

## 怎样发现只在尾块出错的实现

按调用合同比较可观察输出，含写回 D、LSE 或持久 state。零长度分段、末块谓词、最后一组 scale、别名和 graph replay 的输出覆盖是不同条件。缓存中有 reference 哈希只说明已有基准数据；还要核候选树、执行模式及 compare 成功的范围。

[返回 GPU Wiki 目录](../../README.md#by-problem)

[按架构、操作和条件进入专题分册](launch-and-data-movement-validation-guide.md)。


## 固定实现如何使用 validation


| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|


[按固定项目版本理解接口](library-contracts-validation.md)。

[接口的参数、形状和实际转调](library-api-shapes-validation.md)。

[HOPPER reference 作用域](hopper-reference-body-contracts.md)。

[PORTABLE reference 作用域（1）](portable-reference-body-contracts-1.md)。

[PORTABLE reference 作用域（2）](portable-reference-body-contracts-2.md)。

[PORTABLE reference 作用域（3）](portable-reference-body-contracts-3.md)。

[PORTABLE reference 作用域（4）](portable-reference-body-contracts-4.md)。

[PORTABLE reference 作用域（5）](portable-reference-body-contracts-5.md)。

[SM80 reference 作用域（1）](sm80-reference-body-contracts-1.md)。

[SM80 reference 作用域（2）](sm80-reference-body-contracts-2.md)。

[SM80 reference 作用域（3）](sm80-reference-body-contracts-3.md)。

[PORTABLE reference 作用域](../cute-dsl/portable-reference-body-contracts.md)。

[SM90 validation 的具名调用](sm90-validation-reader-contracts.md)。

[PORTABLE validation 的具名调用（1）](portable-validation-reader-contracts-1.md)。

[PORTABLE validation 的具名调用（2）](portable-validation-reader-contracts-2.md)。

[PORTABLE validation 的具名调用（3）](portable-validation-reader-contracts-3.md)。

[PORTABLE validation 的具名调用（4）](portable-validation-reader-contracts-4.md)。

[PORTABLE validation 的具名调用（5）](portable-validation-reader-contracts-5.md)。

[PORTABLE validation 的具名调用（6）](portable-validation-reader-contracts-6.md)。

[PORTABLE validation 的具名调用（7）](portable-validation-reader-contracts-7.md)。

[PORTABLE validation 的具名调用（8）](portable-validation-reader-contracts-8.md)。

[PORTABLE validation 的具名调用（9）](portable-validation-reader-contracts-9.md)。

[PORTABLE validation 的具名调用（10）](portable-validation-reader-contracts-10.md)。

[PORTABLE validation 的具名调用（11）](portable-validation-reader-contracts-11.md)。

[PORTABLE validation 的具名调用（12）](portable-validation-reader-contracts-12.md)。

[PORTABLE validation 的具名调用（13）](portable-validation-reader-contracts-13.md)。

[PORTABLE validation 的具名调用（14）](portable-validation-reader-contracts-14.md)。

[PORTABLE validation 的具名调用（15）](portable-validation-reader-contracts-15.md)。

[PORTABLE validation 的具名调用（16）](portable-validation-reader-contracts-16.md)。

[PORTABLE validation 的具名调用（17）](portable-validation-reader-contracts-17.md)。

[PORTABLE validation 的具名调用（18）](portable-validation-reader-contracts-18.md)。

[PORTABLE validation 的具名调用（19）](portable-validation-reader-contracts-19.md)。

[PORTABLE validation 的具名调用（20）](portable-validation-reader-contracts-20.md)。

[PORTABLE validation 的具名调用（21）](portable-validation-reader-contracts-21.md)。

[PORTABLE validation 的具名调用（22）](portable-validation-reader-contracts-22.md)。

[PORTABLE validation 的具名调用（23）](portable-validation-reader-contracts-23.md)。

[PORTABLE validation 的具名调用（24）](portable-validation-reader-contracts-24.md)。

[PORTABLE validation 的具名调用（25）](portable-validation-reader-contracts-25.md)。

[PORTABLE validation 的具名调用（26）](portable-validation-reader-contracts-26.md)。

[SM80 validation 的具名调用](sm80-validation-reader-contracts.md)。

[HOPPER validation 的具名调用](hopper-validation-reader-contracts.md)。

[SM120 validation 的具名调用](sm120-validation-reader-contracts.md)。

[PORTABLE validation 的具体条件（1）](portable-validation-additional-contracts-1.md)。

[PORTABLE validation 的具体条件（2）](portable-validation-additional-contracts-2.md)。

[PORTABLE validation 的具体条件（3）](portable-validation-additional-contracts-3.md)。

[PORTABLE validation 的具体条件（4）](portable-validation-additional-contracts-4.md)。

[PORTABLE validation 的具体条件](../cute-cpp/portable-validation-additional-contracts.md)。

[SM80 validation 的具体条件](sm80-validation-additional-contracts.md)。

[SM90 validation 的具体条件](sm90-validation-additional-contracts.md)。

[SM80 gemm 测试驱动（1）](sm80-gemm-macro-test-cases-1.md)。

[SM80 gemm 测试驱动（2）](sm80-gemm-macro-test-cases-2.md)。

[SM80 gemm 测试驱动（3）](sm80-gemm-macro-test-cases-3.md)。

[SM80 gemm 测试驱动（4）](sm80-gemm-macro-test-cases-4.md)。

[SM75 gemm 测试驱动](sm75-gemm-macro-test-cases.md)。

[SM50 gemm 测试驱动（1）](sm50-gemm-macro-test-cases-1.md)。

[SM50 gemm 测试驱动（2）](sm50-gemm-macro-test-cases-2.md)。

[SM50 gemm 测试驱动（3）](sm50-gemm-macro-test-cases-3.md)。

[SM50 gemm 测试驱动（4）](sm50-gemm-macro-test-cases-4.md)。

[SM50 gemm 测试驱动（5）](sm50-gemm-macro-test-cases-5.md)。

[SM50 gemm 测试驱动（6）](sm50-gemm-macro-test-cases-6.md)。

[SM50 gemm 测试驱动（7）](sm50-gemm-macro-test-cases-7.md)。

[SM50 gemm 测试驱动（8）](sm50-gemm-macro-test-cases-8.md)。

[SM50 gemm 测试驱动（9）](sm50-gemm-macro-test-cases-9.md)。

[SM50 gemm 测试驱动（10）](sm50-gemm-macro-test-cases-10.md)。

[SM50 gemm 测试驱动（11）](sm50-gemm-macro-test-cases-11.md)。

[SM50 gemm 测试驱动（12）](sm50-gemm-macro-test-cases-12.md)。

[SM50 gemm 测试驱动（13）](sm50-gemm-macro-test-cases-13.md)。

[SM50 gemm 测试驱动（14）](sm50-gemm-macro-test-cases-14.md)。

[SM50 gemm 测试驱动（15）](sm50-gemm-macro-test-cases-15.md)。

[SM50 gemm 测试驱动（16）](sm50-gemm-macro-test-cases-16.md)。

[SM50 gemm 测试驱动（17）](sm50-gemm-macro-test-cases-17.md)。

[SM50 gemm 测试驱动（18）](sm50-gemm-macro-test-cases-18.md)。

[SM50 gemm 测试驱动（19）](sm50-gemm-macro-test-cases-19.md)。

[SM50 gemm 测试驱动（20）](sm50-gemm-macro-test-cases-20.md)。

[SM50 gemm 测试驱动（21）](sm50-gemm-macro-test-cases-21.md)。

[SM50 gemm 测试驱动（22）](sm50-gemm-macro-test-cases-22.md)。

[SM50 gemm 测试驱动（23）](sm50-gemm-macro-test-cases-23.md)。

[SM50 gemm 测试驱动（24）](sm50-gemm-macro-test-cases-24.md)。

[SM50 gemm 测试驱动（25）](sm50-gemm-macro-test-cases-25.md)。

[SM50 gemm 测试驱动（26）](sm50-gemm-macro-test-cases-26.md)。

[SM50 gemm 测试驱动（27）](sm50-gemm-macro-test-cases-27.md)。

[SM50 gemm 测试驱动（28）](sm50-gemm-macro-test-cases-28.md)。

[SM50 gemm 测试驱动（29）](sm50-gemm-macro-test-cases-29.md)。

[PORTABLE primitives · 验证的输入与具体预期](portable-primitives-test-controls.md)。

[PORTABLE conv · 验证的输入与具体预期](portable-conv-test-controls.md)。

[HOPPER primitives · 验证的输入与具体预期](hopper-primitives-test-controls.md)。

[SM100 gemm · 验证的输入与具体预期](sm100-gemm-test-controls.md)。

[PORTABLE gemm · 验证的输入与具体预期（1）](portable-gemm-test-controls-1.md)。

[PORTABLE gemm · 验证的输入与具体预期（2）](portable-gemm-test-controls-2.md)。

[HOPPER gemm · 验证的输入与具体预期](hopper-gemm-test-controls.md)。

<a id="impl-9dedeeece91c"></a>测试先访问 256 MB 数据刷 L2；比较测量时应复现这个预处理工作集。 | 作者对该实现的说明 | [bench.py L9](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/testing/bench.py#L9) |
| <a id="impl-5d9f2256f7f1"></a>测试池远大于所估 SM120 L2（约 96 MB），随机 top-k 索引用于产生 DRAM 工作集。 | 作者对该实现的说明 | [bench_sparse_mla_sm120.py L142](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L142) · [bench_sparse_mla_sm120.py L319](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L319) |
