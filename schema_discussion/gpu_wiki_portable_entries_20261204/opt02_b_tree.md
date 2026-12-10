# B 端逐层索引样张

每段的相对链接以所标 README 的物理目录为基准。根和 examples 的 A 侧行由主管合并。实发时示例表再加可执行命令、输入及实测输出。

## README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40001…E90002 | examples | 标准库人工算例和可选工具链静态例。 | [examples](examples/README.md) |
| E40001…E40016 | profile | Nsight Compute 报告、采集和离线算例，按卡型和实际采集版本。 | [profile](profile/README.md) |
| E50001…E90004 | programming | CUDA C++ 、CuTe C++、CuTe DSL、PTX 与 SASS。 | [programming](programming/README.md) |

## examples/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E80001…E90001 | disassembly | 从完整 PTX 用标准 CUDA 工具生成 cubin/反汇编，按函数查相对 PC。 | [disassembly](disassembly/README.md) |
| E60001 | layout | 人工 scale 映射、物理容量与地址。 | [layout](layout/README.md) |
| E50001…E70001 | operators | FMHA 和 MoE 的小输入、自验输出和舍入顺序。 | [operators](operators/README.md) |
| E40001…E90002 | profiling | 单 action 指标、五窗求和和 PC 关联。 | [profiling](profiling/README.md) |

## examples/disassembly/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E80001 E80002 E90001 | blockscaled.ptx | 一个完整单 CTA block16 指令在自己的静态对象里位于哪？ ptxas sm_103a tcgen05.mma UTCOMMA.BLOCK16。自写仅静态汇编样本；CUDA 13.1.115，无 GPU，未初始化有效 TMEM、禁止作为运行 kernel 演示 | [文件](blockscaled.ptx) |
| E80001 E90001 | sass_offsets.py | 按完整函数名与 CTA group 查 SASS 相对偏移 PTX .entry cuobjdump Function relative PC。标准库，参数为同一目标的 PTX 和 cuobjdump --dump-sass 输出；自写静态样本提供可重建输入 | [文件](sass_offsets.py) |

## examples/layout/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E60001 | scale_layout.py | 如何用地址式列举 SFA/SFB 的全体物理偏移？ VS16 cosize UE4M3 broadcast row K-major。标准库，限定 SM103 K-major M128 N256 K64 L1，完整 512/1024 个唯一偏移 | [文件](scale_layout.py) |

## examples/operators/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E50002 | fmha_contract.py | 相同的两个有效 key 在三种 ABI 下写哪些缓冲？ BF16 FP16 E4M3 LSE sink per-token/head。标准库，单 query/head，有限人工 V=(2,6)，无 GPU | [文件](fmha_contract.py) |
| E50004 | moe_rounding.py | FC1、score、FC2 的 BF16 舍入怎样改变输出？ SwiGLU routing FC1 FC2 BF16 FP32。标准库，固定人工标量，含两路合并和两个错误顺序 | [文件](moe_rounding.py) |
| E50001 E70001 | mxfp4_writeback.py | 人工 M129 的所有 D 如何核出 28、14、15？ MXFP4 E2M1 K32 scale alpha old-C alias BF16 dot。标准库，两个相同行型重复到 M129 N128 K256；精确整数点积，不需运行旧算子 | [文件](mxfp4_writeback.py) |

## examples/profiling/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40001 E40002 E40005 E40007 E90002 | ncu_action.py | 同一 action 怎样算 GB/s、五窗中位并读自己的 PC 样本？ correlation_ids samples decimal GB/s launch_id range action ns µs。默认标准库自验；可选 NCU Python Report Interface 读取使用者文件、显式 range/action | [文件](ncu_action.py) |
| E40004 | ncu_classifier.py | 存储字节比或缺少 metric 时会得到哪些原规则？ Nsight Compute C D E H _mem M bytes_per_sector。标准库，可给自己的单 action JSON；实数缺值与测量窗口有说明 | [文件](ncu_classifier.py) |

## profile/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40001…E40016 | nsight-compute | 按报告中设备架构、采集器版本、range/action 选择。 | [nsight-compute](nsight-compute/README.md) |

## profile/nsight-compute/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40001…E40016 | nvidia-sm103 | B300 SXM6 AC、L20D 或 CycleScope 数据，以采集身份选版本。 | [nvidia-sm103](nvidia-sm103/README.md) |
| E40008 | nvidia-sm90 | H100 PCIe CC9.0，采集器版本见下级。 | [nvidia-sm90](nvidia-sm90/README.md) |

## profile/nsight-compute/nvidia-sm103/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40001…E40007 | 2025.4.0.0 | B300 SXM6 AC：BF16、LDGSTS/TMA、UMMA 同 action，报告与重放。 | [2025.4.0.0](2025.4.0.0/README.md) |
| E40002 | 2025.4.1.0 | L20D/SM103：范围名、五窗中位、缺失计数。 | [2025.4.1.0](2025.4.1.0/README.md) |
| E40009…E40016 | 2026.1.1.0 | B300：七套 500 个 case，active.max 与实际 ordinal。 | [2026.1.1.0](2026.1.1.0/README.md) |

## profile/nsight-compute/nvidia-sm103/2025.4.0.0/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40001 | 一次 GEMM 的 DRAM 字节与带宽 | 4096³ persistent-2CTA 的 43,549,696/67,417,088 B 与 84,864 ns 怎样得到 1307.584 GB/s？ IAction dram__bytes_read.sum dram__bytes_write.sum gpu__time_duration.sum Moral BF16。B300 SM103，NCU 2025.4.0.0，热 launch；十进制 GB/s | [正文](E40001-gemm-action-bandwidth.md) |
| E40003 | 选择 kernel、范围与重放方式 | kernel、application、range replay 各重放什么，如何验证过滤后的 launch？ --import --page raw NVTX replay cache-control clock-control stream context。SM103 采集实例，NCU 2025.4.0.0；区分历史 report 与本机工具 | [正文](E40003-range-replay-and-kernel-filters.md) |
| E40004 | NCU 指标阈值、缺值与标签 | store bytes/sector=15 或 16，哪个标签抑制后备内存判定？ D _mem C E H F M waves_per_multiprocessor bytes_per_sector_mem_global_op_st.ratio。固定规则，B300 NCU 2025.4.0.0 的 34 份报告；人工边界无需 SDK | [正文](E40004-metric-thresholds-and-missing-values.md) |
| E40005 | LDGSTS、TMA 和 UMMA 的采集范围 | LDGSTS 的 3113.710 GB/s 用哪个 action、字节和时长，怎样对回 kernel？ LDGSTS TMA UTCHMMA Campaign 3x8 PC TMA bytes SHA256。B300 SM103，NCU 2025.4.0.0；方向、stage、活动范围和文件身份各自匹配 | [正文](E40005-async-copy-traffic-by-launch.md) |
| E40006 | 占用预算、周期和计数归一化 | 理论块数、active warp、elapsed、active.max、请求数如何选择分母？ occupancy active elapsed SASS counters launch__registers_per_thread scheduler eligible issued。B300 SM103，NCU 2025.4.0.0；rollup、单位和采样所属实例 | [正文](E40006-occupancy-and-counter-rollups.md) |
| E40007 | NCU 的相关 ID、绝对 PC 和源码 | 该 metric 真有自己的逐 PC 样本吗，缺 lineinfo 能得到什么？ has_correlation_ids correlation_ids source_info ptx_by_pc sass_by_pc absolute PC。B300 SM103，NCU 2025.4.0.0，自己的 range/action 与 metric 实例 | [正文](E40007-pc-correlation-and-source-lines.md) |

## profile/nsight-compute/nvidia-sm103/2025.4.1.0/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40002 | L20D 多 launch 的五窗中位 | 哪些 kernel 属于同一测窗，何时求和和换算？ aka_capture_0 range_id action_id result case median ns µs。L20D/SM103，NCU 2025.4.1.0，20×10×5 窗；原单窗时长未随资料发布 | [正文](E40002-l20d-capture-medians.md) |

## profile/nsight-compute/nvidia-sm103/2026.1.1.0/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40009 | 参考 active.max 的实际测窗和序号 | 选哪一次 kernel 的 active.max，如何解释 SQ/SK、时钟和 launch ordinal？ CycleScope sm__cycles_active.max ordinal SQ SK grid block cluster kHz。B300 SM103，NCU 2026.1.1.0，7 套 500 个参考 case；无逐案 Session | [正文](E40009-active-cycles-case-identity.md) |
| E40010 | cuBLASLt 的形状、布局与周期 | beta=1 或 GELU、batch、layout 改变了哪项工作？ BLF cuBLASLt beta epilogue TensorOp heuristic。B300 SM103，NCU 2026.1.1.0，50 case | [正文](E40010-cublas-active-cycles.md) |
| E40011 | CUTLASS GEMM、分组与卷积周期 | 哪一条对应这个 mainloop、cluster、实际 ordinal？ CUF CUTLASS DSL stream-K cluster blockscaled conv。B300 SM103，NCU 2026.1.1.0，100 case | [正文](E40011-cutlass-active-cycles.md) |
| E40012 | DeepGEMM 按形状、转置与 expert 数查周期 | 怎么辨别 NN、NT、masked、einsum 的有效工作与选中 launch？ DGF DeepGEMM einsum grouped masked FP8。B300 SM103，NCU 2026.1.1.0，100 case | [正文](E40012-deepgemm-active-cycles.md) |
| E40013 | FlashAttention 的前向、反向与变长周期 | 是否包含 split-KV、causal 和不同 Q/K 长度？ FAF FlashAttention GQA paged bwd SQ SK。B300 SM103，NCU 2026.1.1.0，100 case | [正文](E40013-flashattention-active-cycles.md) |
| E40014 | FlashInfer attention、GEMM 与融合算子周期 | 给定真实操作、dtype、分页和形状，哪个窗口合适？ FIF FlashInfer GQA RoPE block_sparse sampling decode。B300 SM103，NCU 2026.1.1.0，50 case | [正文](E40014-flashinfer-active-cycles.md) |
| E40015 | FlashMLA 的 split、latent 与预填充周期 | 按 KV 长度和分片，记录中观测的是哪个 kernel？ MLF FlashMLA decode dense topk split rope。B300 SM103，NCU 2026.1.1.0，50 case | [正文](E40015-flashmla-active-cycles.md) |
| E40016 | Triton/Gluon 示例的活跃周期 | 如何区分教程与原生 kernel、matmul 与后续工作？ TRF Gluon Triton attention matmul gather/scatter reduce。B300 SM103，NCU 2026.1.1.0，50 case | [正文](E40016-triton-active-cycles.md) |

## profile/nsight-compute/nvidia-sm90/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40008 | 2025.1.1.0 | H100 PCIe：同一 launch、缺失字段、实际 stall 名。 | [2025.1.1.0](2025.1.1.0/README.md) |

## profile/nsight-compute/nvidia-sm90/2025.1.1.0/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E40008 | H100 PCIe 的流量和停顿计数 | 已有 duration 与缺失的四个 key 能支持怎样的访存结论？ txl_fa_profile PCIe sm90 scoreboard long DRAM bytes requested logical physical。H100 PCIe，采集 NCU 2025.1.1.0，原报告未随包发布 | [正文](E40008-h100-pcie-traffic-and-stall-metrics.md) |

## programming/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E50001…E50032 | cuda-cpp | CUDA C++：张量 ABI、路由舍入、启动、通信与正确性。 | [cuda-cpp](cuda-cpp/README.md) |
| E60001…E60021 | cute-cpp | CuTe C++：布局、warp MMA 操作数、mainloop、epilogue。 | [cute-cpp](cute-cpp/README.md) |
| E70001…E70013 | cute-dsl | CuTe DSL：Python JIT、视图、同步、算子参考。 | [cute-dsl](cute-dsl/README.md) |
| E80001…E80008 | ptx | PTX：完整 target、操作数、屏障协议与汇编接受矩阵。 | [ptx](ptx/README.md) |
| E90001…E90004 | sass | SASS：同 cubin 函数偏移、报告绝对 PC 与指令模型。 | [sass](sass/README.md) |

## programming/cuda-cpp/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E50001 | MXFP4 GEMM 的解包、缩放与写回 | old C、alpha 和别名怎样改变 M129 的 BF16 输出？ MXFP4 E2M1 FP32 K32 alpha C epilogue BF16。历史 L20D SM103；人工 M129 N128 K256，按此输入合同 | [正文](E50001-mxfp4-gemm-writeback.md) |
| E50002 | BF16/FP16 与逐 token/head FP8 FMHA 的可见输出 | 给两个零分数、两个 V 和一个 sink，各 ABI 写什么、返回什么？ fmha_bf16 fmha_fp16 fmha_fp8_per_token_head LSE log2 sinks PV BF16。历史 SM103 合同与 CPU 人工参考；分页、causal、KV scale，逐项区别 | [正文](E50002-fmha-normalization-and-outputs.md) |
| E50003 | paged KV、latent cache 和有效 token | block table、cu_seqlens、top-k 和 cache stride 各限定哪些位置？ page_table KV MLA rope cache GQA sparse KV indices。分页 FMHA/MLA，不同接口的布局、索引和 scale 独立确认 | [正文](E50003-paged-kv-and-latent-cache.md) |
| E50004 | BF16 MoE 的分数、舍入与合并 | 把 score 移到 FC2 后，为何从 0.330078125 变成 0.328125？ bf16_fused_moe SwiGLU FC1 FC2 alpha beta clamp y score。历史 L20D 路由合同；人工有限 FP32/BF16 标量，SwiGLU 无截断 | [正文](E50004-bf16-moe-routing-and-rounding.md) |
| E50005 | 低精度 MoE 的 expert 寻址和量化写回 | 路由错位、空 expert、FP8/MXFP8/NVFP4 scale 应分别怎么验？ fused_moe a_map c_map router E8M0 NVFP4 grouped GEMM mask。具体 MoE ABI、路由表、权重和 activation 的各自尺度 | [正文](E50005-quantized-moe-expert-dispatch.md) |
| E50006 | Grouped GEMM 的 tile 坐标和有效行 | 从全局 tile 找 expert、局部行和 masked 尾块，哪些位置可写？ grouped GEMM expert tile_schedule row offsets M_actual backing storage。按实际 batch/group/offset 区分 masked 与普通 grouped | [正文](E50006-grouped-gemm-tiles-and-mask.md) |
| E50007 | FP8、FP4 与分组 GEMM 的缩放轴 | 两侧 scale 沿哪个轴展开，C/D 是否读写别名？ scaled GEMM MXFP8 NVFP4 UE8M0 blockwise group scale。device API 与历史 L20D 实例，以每个变体的 dtype/stride 为准 | [正文](E50007-quantized-gemm-scale-contracts.md) |
| E50008 | attention 后端选择和 split-KV 合并 | 两个 split 的 LSE 和 O 怎样用同一底数合并，何时可用该 backend？ FlashInfer FlashMLA cuDNN CUTLASS dispatch split_lse paged causal。FlashInfer/FlashMLA 各自固定版本；设备 CC 与操作支持矩阵 | [正文](E50008-attention-backends-and-split-kv.md) |
| E50009 | GDN、KDA 的状态更新和写回 | chunk、decode、MTP 之间需要传什么状态，padding 和别名怎样核？ GDN KDA recurrent_state state_slot MTP conv gate。按 prefill/decode、状态 dtype 和布局区分 | [正文](E50009-recurrent-state-updates.md) |
| E50010 | attention 的计时边界和资源预算 | KV 宽 128→256 的 84.8→92.4 µs 测哪一段，哪些条件共同变化？ FP8 attention MLA FlashKDA end-to-end cold hot TMEM register spill。B300 148 SM CUDA 13.2 单 CTA/SM 的报告与其他卡分别列 | [正文](E50010-attention-timing-windows.md) |
| E50011 | stream、event 与异步错误的观察边界 | kernel enqueue、record、synchronize 和 elapsedTime 的结果分别能判什么？ cudaEventRecord cudaStreamWaitEvent cudaGetLastError graph replay warmup。按 CUDA Runtime 版本、当前设备、流依赖和错误发生点 | [正文](E50011-stream-event-and-launch-status.md) |
| E50012 | 启动几何、共享内存与可驻留块数 | registers/warp、shared/CTA 与 block 数各自如何截断预算？ occupancy grid block cluster cudaFuncSetAttribute cooperative launch。CC 与实例资源模型分开；B300 的 256 线程例有实数 | [正文](E50012-occupancy-and-launch-geometry.md) |
| E50013 | 向量访问的对齐与尾部保护 | float4 主循环、余数与归约怎样避免越界及重复？ float4 epilogue tail dot-product ld/st alignment。基址和偏移同时满足自然对齐；元素数、向量宽度、线程分工 | [正文](E50013-aligned-vector-io-and-tails.md) |
| E50014 | 原子顺序、作用域和返回值 | atomic、fence、signal/wait 如何在正确参与范围建立可见性？ cuda::atomic_ref memory_order system device acquire release thread_scope。CCCL/CUDA 固定声明，地址对齐、空间、内存 order/scope | [正文](E50014-atomic-order-and-memory-scope.md) |
| E50015 | NCCL 元素数、注册与传输完成 | 8 个 BF16 的 count/bytes 如何填写，何时可注销和复用 buffer？ ncclSend ncclRecv regMr irecv isend test iflush NCCLCHECK peer communicator。NCCL NET plugin ABI 按修订和 vtable，stream、rank、device 对齐 | [正文](E50015-nccl-counts-registration-and-completion.md) |
| E50016 | 通信端点、信号、窗口与错误 | NIXL、NVSHMEM 和设备库怎样查询请求、等待完成，并处理错误？ NIXL NVSHMEM signal wait deregister window ncclResult_t status。具体库/transport ABI；同步完成、submit 与 host 返回各查 | [正文](E50016-transport-signals-windows-and-errors.md) |
| E50017 | CUTLASS 构建目标、候选与注册 | 生成枚举、编译分支、注册表和 can_implement 怎样影响选择？ SM103a SM90 SM80 kernel schedule OperationKind manifest reference host device。CUTLASS 各固定版本；生成、静态实例化、注册、发射四步 | [正文](E50017-cutlass-kernel-registration-and-targets.md) |
| E50018 | CUTLASS 原生 API 的模板与失败谓词 | 从失败的 static_assert 怎样定位输入类型、对齐、tile 或特化边界？ static_assert enable_if can_implement dtype layout stride epilogue template。调用者具名特化/固定源码分支；构建通过只证编译 | [正文](E50018-cutlass-template-preconditions.md) |
| E50019 | Thrust 迭代器与 policy 重载 | 选 host/device policy 后读写哪段 range，算法返回什么？ thrust iterator_traits zip_iterator execution_policy transform reduce scatter。固定 CCCL/Thrust 版本与迭代器 category、range 和 output 容量 | [正文](E50019-thrust-iterator-and-policy-overloads.md) |
| E50020 | CCCL 类型、资源与设备编译 | 何时一个类型、函数和资源可在 host/device 构建中使用？ cuda::std type_traits memory_resource allocator cuda::experimental target。固定 CCCL 修订和编译目标，negative test 与可运行调用分列 | [正文](E50020-cccl-types-and-device-compilation.md) |
| E50021 | half、BF16 与窄格式的转换边界 | 舍入、溢出、signed zero、subnormal 按哪种格式和转换模式验？ half_t __half BF16 TF32 saturate finite subnormal round-to-nearest-even。CUTLASS、CUDA 各自类型和 target；存储格式与计算分开 | [正文](E50021-half-conversion-and-rounding.md) |
| E50022 | 比较器、原位输出和浮点容差 | 哪些是参考值、返回状态、变更的 tensor，又怎样判误差？ assert_close allclose relative L2 mismatch fraction reference mutated inputs ULP。具体 fixture/contract 的分母、dtype、舍入和返回约定 | [正文](E50022-numeric-oracles-and-observable-outputs.md) |
| E50023 | SM120 服务端计时和流水开销 | streaming 和并发设置改变了哪个计时窗和资源上限？ SM120 serving latency concurrency pipeline PDL quantization。SM120 具体报告/版本；热端到端、kernel 和静态观察分别记录 | [正文](E50023-sm120-serving-and-pipeline-costs.md) |
| E50024 | 从测量选 tile、供数与归约的改动 | 请求字节、等待、寄存器或指令数变化时怎样设计独立对照？ roofline tile reuse register pressure ILP shared memory fusion。卡、版本、指令与测窗按个案注明；区分历史模型与上报 | [正文](E50024-kernel-bottlenecks-by-measurement.md) |
| E50025 | 库操作的形状、容量与返回值 | 固定的 device 算法收到哪些参数，host reference 和实机输出怎么区分？ CUTLASS host reference CUB storage size workspace result status output iterator。按公开 API 版本与真正调用点区分声明与执行 | [正文](E50025-library-api-arguments-and-results.md) |
| E50026 | 逐元素和激活向量化的原始比较 | 同一输入与 dtype 下各向量宽度、激活的原报告时长怎样读？ LeetCUDA elementwise ELU GELU ReLU sigmoid swish hardshrink hardswish。原机型未披露；同一作者同一 shape/单位内比较 | [正文](E50026-elementwise-vector-timings.md) |
| E50027 | 归约、归一化和 softmax 比较 | 哪些 dot、norm、reduce 行具有相同输入和精度？ LeetCUDA dot-product layer-norm RMSNorm reduce softmax。原机型未披露；保留每格形状、变体、原单位和比较范围 | [正文](E50027-normalization-and-reduction-timings.md) |
| E50028 | 矩阵、重排和索引算子计时 | 哪些 GEMV、transpose、RoPE、NMS 和 embedding 行可直接相互比较？ LeetCUDA hgemv sgemv ws-hgemm transpose rotary embedding NMS。原机型未披露；仅同算子、同形状、同计时方法比较 | [正文](E50028-matrix-and-index-timings.md) |
| E50029 | NCCL 拓扑、协议和环境选项 | 同一 communicator 上，什么设备、协议和环境条件使某路径可用？ ncclTopo ncclParam NVLS IB RoCE P2P collNet NCCL_PARAM。NCCL 固定版本与拓扑；取到默认值与实际选中的通道分开 | [正文](E50029-nccl-topology-protocol-and-environment.md) |
| E50030 | CUB 临时存储与集合算法调用 | DeviceScan/Reduce、BlockLoad/Store 怎样查询 storage bytes、规定参与者和有效区间？ cub::DeviceScan DeviceReduce DeviceRadixSort BlockLoad BlockScan TempStorage。CCCL/CUB 具体 policy、类型、tile 与版本，host 申请/发射分开 | [正文](E50030-cub-temporary-storage-and-collectives.md) |
| E50031 | attention 形状、类型和编译特化 | head dimension、causal、split、SM 宏如何选 forward/backward 实体？ run_mha_fwd run_mha_bwd FlashAttention HDIM SM80 SM90 SM100。具名 FlashAttention/FlashInfer 版本与精度；已编译、注册和执行分列 | [正文](E50031-attention-kernel-specializations.md) |
| E50032 | 张量入口的输入拒绝条件 | stride、contiguous、device、dtype 和 shape 哪个不满足会在 host 端拒绝？ TORCH_CHECK is_cuda contiguous expected strides FlashInfer shape_check。按具名库和实际 guard/exception；接受该关不保证整个调用可运行 | [正文](E50032-tensor-interface-rejection-conditions.md) |
| E50026 | E50026-elementwise-vector-timings.tsv | 同一逐元素算子和形状哪种输出路径用了多少 ms？ LeetCUDA operator shape variant mean_ms status。原机型未披露，数值为作者 warmup 后同步窗口中的单次平均；missing 保空 | [文件](E50026-elementwise-vector-timings.tsv) |
| E50027 | E50027-normalization-and-reduction-timings.tsv | 归约、dot 和归一化的同形状变体分别用多少 ms？ LeetCUDA RMSNorm dot-product reduce dtype ms。原机型未披露；按算子/输入/输出约定比较，不与其他卡混合 | [文件](E50027-normalization-and-reduction-timings.tsv) |
| E50028 | E50028-matrix-and-index-timings.tsv | 怎么查具体矩阵形状和重排/索引算子的计时？ LeetCUDA GEMV GEMM NMS transpose RoPE shape。原机型未披露；每格保留完整形状、变体、原 ms 和缺项 | [文件](E50028-matrix-and-index-timings.tsv) |

## programming/cute-cpp/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E60001 | 例 89 的 SFA、SFB 地址与容量 | VS16、M128 N256 K64 时两个缓冲各多大，地址如何广播？ CUTLASS example 89 Sm103BlockScaledConfig UE4M3 cosize SFA SFB。SM103，CUTLASS e8ecfad7；VS16，M128 N256 K64 L1，主机布局结果 | [正文](E60001-blockscaled-scale-layout.md) |
| E60002 | CuTe 逻辑坐标与地址跨度 | shape=(2,3)、stride=(1,4) 要给几项空间，为什么 size 与 cosize 不同？ Layout shape stride size cosize offset coalesce compact_order compose。按固定 shape/stride 和地址单位；含广播与非连续 view | [正文](E60002-tensor-layout-span-and-stride.md) |
| E60003 | tile、thread 切片与 copy atom | local_tile、TiledCopy 分区和 copy 分别何时真的读写？ local_tile tiled_divide partition_S partition_D retile make_tiled_copy。固定 CTA/lane 布局，合法地址、对齐、predicate、copy atom 参与集合 | [正文](E60003-thread-partition-and-copy-atoms.md) |
| E60004 | warp MMA 的输入和累加寄存器 | SM70/75/80 不同 shape/dtype 下每 lane 分别持有几个寄存器？ mma.sync ARegisters BRegisters CRegisters DRegisters fragment WarpMma。具名 mma atom 的 A/B 转置布局和代码目标 | [正文](E60004-warp-mma-register-fragments.md) |
| E60005 | Hopper GMMA 的 SS、RS 与累加片段 | 哪些输入由 descriptor 给出，N 改变会增加几项 accumulator？ SM90 wgmma GMMA RS SS register descriptor N major scale。SM90a 具体 GMMA atom；寄存器单位与每 lane 分开 | [正文](E60005-hopper-gmma-operands.md) |
| E60006 | Blackwell MMA 的 tile 和数据来源 | 更换 M/N/K、SS/TS、CTA group 时哪层先拒绝？ SM100 SM103 SM120 tcgen05 UMMA sparse SS TS ASource CTAGroup。各架构的特化与 atom/collective 门禁分列；完整形状和类型 | [正文](E60006-blackwell-mma-shapes-and-source.md) |
| E60007 | 块级 GEMM 的尺度粒度与转置 | 沿 M/N/K 取 scale 时哪些维度共享值，转置会交换哪些轴？ ScaleMsPerTile ScaleNsPerTile ScaleK granularity GroupM GroupN。blockwise GEMM 分组与例 89 blockscaled 分开 | [正文](E60007-blockwise-scale-granularity.md) |
| E60008 | CuTe 流水资源的生产、提交与等待 | TMA、cp.async 或 warpgroup 回程中，何时能重用一段 shared？ PipelineState producer_acquire consumer_release mbarrier fence cp_async_wait Stages。SM80/90/100 各机制独立，stage 数、phase、参与者和字节配平 | [正文](E60008-pipeline-storage-and-wait.md) |
| E60009 | TMEM 传输形状和寄存器宽度 | shape×repeat 分别确定多宽的 lane 片段和多少寄存器？ tcgen05 ld st tmem 32x32b 16x256b x128 wait::ld。SM100/103 具名 shape、repeat、register width 和 wait 协议 | [正文](E60009-tmem-transfer-register-width.md) |
| E60010 | TensorOp 操作数的 shared 布局 | global 主序和 operand role 如何确定交错、swizzle 与 shared 索引？ TensorOp MultiplicandCongruous Crosswise Swizzle Major A B shared layout。固定 SM70/75/80/90/100 特化，按操作数和访问窄宽区别 | [正文](E60010-shared-memory-tensor-swizzles.md) |
| E60011 | epilogue 输出类型、存储宽度与数值语义 | 向量宽度、accumulator、C/D、访问器和融合后处理怎么配对？ ElementOutput ElementAccumulator EpilogueOutputOp beta Bias LinearCombination StoreAlignment。按具体 epilogue/target，旧 C 可选时读写条件就地给出 | [正文](E60011-epilogue-vector-width-and-types.md) |
| E60012 | 由输入选择 mainloop、kernel 和流水 | 给定元素、主序、对齐、tile 和 epilogue 后选中了哪个 collective？ CollectiveBuilder CollectiveMma Mainloop DispatchPolicy KernelSchedule StageCountAuto。CUTLASS 各版本 SM80/90/100/103/120 按具名 build 分支 | [正文](E60012-collective-mainloop-selection.md) |
| E60013 | 布局、形状和访问的编译失败 | 哪条 static_assert 会拦这个 shape、步幅或分区？ rank shape divide product layout_a get_nontyped make_layout static_assert。按固定实例和实际参与编译的分支，示例门禁独立 | [正文](E60013-compile-time-layout-predicates.md) |
| E60014 | 稀疏 MMA 的元数据与 packed stride | metadata 寄存器/stride 由哪个稀疏因子、操作数和指令决定？ SPARSE mma.sp metadata E SparseConfig packed_stride sparsity。具体 SM 形态，地址单位、压缩轴和寄存器分别计算 | [正文](E60014-sparse-mma-metadata-and-stride.md) |
| E60015 | 隐式 GEMM 卷积的迭代器与验证 | fprop/dgrad/wgrad 怎样选择输入布局、步幅与迭代器？ ImplicitGemm Conv2d fprop dgrad wgrad iterator dilation。按卷积种类、张量 layout、stride/dilation、split-K 与目标 | [正文](E60015-convolution-iterator-contracts.md) |
| E60016 | GEMM 各层的实际 testbed 输入 | warp、threadblock、device 的 shape、初值和正确性检查各是什么？ Testbed threadblock collective GEMM split-K saturation init reference。固定 CUTLASS 测试配置，测试实例和实际执行区分 | [正文](E60016-gemm-test-shapes-and-fixtures.md) |
| E60017 | 按 trait 定位实际关联类型与特化 | 默认类型在哪里被特化覆盖，模板关联到哪个 descriptor、policy 或参数？ Traits kAlignment DispatchPolicy Kernel::Arguments UnderlyingProblemShape specializations。按公开固定的 CUTLASS/调用者版本，声明和具体实例分开 | [正文](E60017-cutlass-traits-and-specializations.md) |
| E60018 | Blackwell FMHA 的 context、decode 与反向路径 | 哪些维度和 dtype 改变 tile、选择 forward/backward 或拒绝输入？ FMHA context generation decode forward backward DK DV mask head_dim。Blackwell CUTLASS 示例的入口、主序、支持矩阵和条件 | [正文](E60018-blackwell-fmha-forward-and-backward.md) |
| E60019 | 布局组合、乘积与逻辑除法 | compose、tile_to_shape、logical_divide 如何重排坐标又保持地址？ composition tile_to_shape logical_product zipped_divide tiled_product complement。CuTe 具名静态布局与步幅；用带洞或广播的人工坐标验映射 | [正文](E60019-layout-composition-and-logical-division.md) |
| E60020 | A/B/C 的布局、主序和每线程访问宽度 | 同一 tile 的不同操作数选择哪个 SrcLayout/DstLayout、对齐和访问器？ ALayout BLayout SrcLayout DstLayout kAlignment kElementsPerAccess LayoutA LayoutB。按实际 copy/MMA 的操作数角色、target、元素和主序；访问单位明示 | [正文](E60020-mma-operand-layout-and-access-width.md) |
| E60021 | CUTLASS epilogue builder 与融合回调 | 何时选 direct-store、融合 visitor、TMA writer 或指定 collective？ CollectiveEpilogue EpilogueBuilder fusioncallbacks visitor EVT direct_store EpilogueSchedule。按 CUTLASS 修订、输出类型与 target，绑定具体 kernel 与 fusion trait | [正文](E60021-epilogue-builder-and-fusion.md) |

## programming/cute-dsl/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E70001 | CuTe DSL blockscaled GEMM 的独立参考 | 独立 A/B 和 scale 如何验默认纯乘积，移植带 alpha 和旧 C 的合同又如何验？ E2M1 scale A B BF16 FP32 SM103 target CUTLASS DSL。CUTLASS DSL 4.4.0，以人工输入验证；编译目标另核 | [正文](E70001-blockscaled-gemm-reference.md) |
| E70002 | CuTe DSL 的 view、形状和存储空间 | make_layout、domain_offset、slice、group_modes 和 rmem view 会改变哪些地址？ Layout cosize stride domain_offset recast make_tensor rmem gmem。CuTe DSL 固定调用；区分编译期逻辑形状和真实数据搬运 | [正文](E70002-layout-transforms-and-storage.md) |
| E70003 | CuTe DSL 的 copy 参与者和完成协议 | TMA、普通 async copy、TMEM 和 epilogue store 各等什么？ copy TMA mbarrier complete_tx wait_group predicated tail PipelineTmaAsync。架构、方向、stage 和 phase 与实际参与者配对 | [正文](E70003-async-copy-and-pipeline-completion.md) |
| E70004 | warp 参与集合、barrier 与寄存器预算 | 哪些 lane 要到齐，寄存器何时让给消费 warp？ warpgroup setmaxnreg warp_idx elect_one shuffle ballot barrier producer consumer。按 SM90/100/120 和 warp/warpgroup/CTA 作用域 | [正文](E70004-warp-groups-and-register-limits.md) |
| E70005 | DSL 的 MMA、布局与累加器 | A/B 从哪里提供，accumulator 何时可读，描述符在哪构造？ mma_atom tiled_mma make_fragment partition_A warpgroup tcgen05 accumulate。具名 SM90/100/103/120 DSL atom 与 dtype/参与范围 | [正文](E70005-mma-data-paths-and-accumulation.md) |
| E70006 | 向量数值变换和缩放 | 成对 FMA、exp2 和打包转换在哪个精度与底数执行？ fma_packed_f32x2 mul_packed_f32x2 exp2 BF16 recast sigmoid。按调用者元素类型、近似模式与有效 lane | [正文](E70006-packed-math-and-scaling.md) |
| E70007 | JIT 目标、静态参数和 FFI 注册 | Python 动态输入和生成参数何时确定具体 kernel/模块？ cute.jit compile JIT FFI TVM DLPack static args arch cuda stream。CuTe DSL 各修订和项目调用；编译缓存条件独立 | [正文](E70007-jit-targets-and-ffi-inputs.md) |
| E70008 | DSL attention 的前后向与 split-KV | FA4 prefill、decode 或 backward 如何选择输入、写回与计时边界？ FA4 FlashAttention GQA paged KV dQ dK dV causal split LSE。固定 Q/K/V 布局与版本；历史 4 题各有受测 shape/验收 | [正文](E70008-paged-attention-forward-and-backward.md) |
| E70009 | DSL 的 GDN 与 QSA 状态和稀疏地址 | GDN 新旧状态、QSA index 和裁剪输出如何验证？ GDN KDA QSA sparse attention state conv prefill top-k。对应旧算子和选择版本；按有效 token 范围与状态 dtype | [正文](E70009-recurrent-and-sparse-operators.md) |
| E70010 | DSL 的 RMSNorm、softmax、交叉熵和 top-k | mask、分母、tie-break、reduction 和输出 dtype 决定什么结果？ QuACK reduce RMSNorm cross entropy softmax topk gather。具体归约 API 和版本，区分训练/推理与原机计时 | [正文](E70010-normalization-and-reduction-operators.md) |
| E70011 | DSL 的参考、容差、计时与调试 | 怎样以真实输出和 stream event 校验，如何限定 printf 的线程？ assert_close assert_allclose atol rtol mismatch cuda.Event cute.printf。测试与 instrument 按输入、dtype、warmup/stream、参与范围限定 | [正文](E70011-test-oracles-and-instrumentation.md) |
| E70012 | SM120 的状态、copy 宽度和 TMA 代价 | state layout、字节对齐、stage 和 register cliff 如何限制该版本？ SM120 GDN copy_align TMA PDL producer count state stage register。SM120 历史库与运行窗，按具体 cache/stride/参与者判读 | [正文](E70012-sm120-state-layout-and-copy-limits.md) |
| E70013 | DSL 环形流水线的 stage 和 phase | load、MMA、epilogue 之间由哪一组 warp 接管某一槽？ PipelineState advance phase producer_acquire consumer_wait ring warp specialization。SM90/100/103 的具名 pipeline；同步边界与内存空间配对 | [正文](E70013-warp-specialized-pipeline-stages.md) |

## programming/ptx/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E80001 | tcgen05 block-scaled MMA 的操作数和尺度 | K96 的 block16/block32 分别需要多少 SFA/SFB，怎么选择 CTA group？ tcgen05.mma kind::mxf4nvf4 block16 block32 K96 M N TS SS。PTX ISA 9.1/9.2，SM103a K96 规范和 13.1.115 实际对象分列 | [正文](E80001-blockscaled-mma-operands.md) |
| E80002 | SM103 指令形式与汇编目标 | generic、family、specific 下哪些具体指令被当前 ptxas 接受？ sm_103 sm_103f sm_103a compute_103 CUDA 12.9 13.1 K96。按确切 ptxas、ISA、输入形态区分接受和拒绝；无 GPU 实测 | [正文](E80002-target-and-assembler-matrix.md) |
| E80003 | cp.async、TMA 与向量访存操作数 | 方向、地址空间、对齐和 barrier 对哪种 load/store 生效？ cp.async.bulk.tensor cp.async.cg.shared.global ldmatrix stmatrix cache operator gather4。按 PTX ISA、目标、address space、字节单位与方向 | [正文](E80003-async-bulk-copy-and-address-spaces.md) |
| E80004 | mbarrier、fence、atom 和 cluster 同步 | arrival count、expected bytes、parity 与 proxy fence 各自保障什么？ mbarrier.try_wait.parity expect_tx bar.sync fence.proxy clusterlaunchcontrol atom sem。运行条件含 CTA/cluster 作用域、阶段和参与者；按 PTX 版本 | [正文](E80004-barriers-fences-and-memory-orders.md) |
| E80005 | mma、wgmma、tcgen05 的寄存器与描述符 | 一条 matrix 操作的 shape、输入、输出、寄存器约束怎么读？ mma.sync mma.sp wgmma tcgen05.mma idesc UTCHMMA RS SS TS。SM70–SM103/SM120 实现分别查；目标与 dtype 完整形态 | [正文](E80005-matrix-mma-fragments-and-descriptors.md) |
| E80006 | PTX 数值、位操作与 warp 集合指令 | 转换模式、打包顺序、投票 mask 和参与者如何改变结果？ cvt.rn.satfinite e2m1 redux.sync shfl vote lop3 prmt FMA rounding。PTX 语法、target 与 lane mask；SASS 另看同一 cubin | [正文](E80006-vector-conversion-and-warp-votes.md) |
| E80007 | TMEM 分配、读写、提交与完成 | 分配、tcgen05.ld/st、commit 和 wait 分别由谁参与，何时释放？ tcgen05.alloc ld st cp wait commit dealloc CTA group mbarrier TMEM。Blackwell 按 CTA group、shape、重复数、scope 分别处理 | [正文](E80007-tensor-memory-allocation-and-completion.md) |
| E80008 | inline PTX 的类型、寄存器类和降级 | 如何由完整内联块判断真实操作数、fallback 与编译器生成的形式？ asm volatile constraints predicate mov braces red memory clobber ptxas。按编译目标和具名固定代码区分文档示意、字符串和实发汇编 | [正文](E80008-inline-ptx-constraints-and-lowering.md) |

## programming/sass/README.md

| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |
|---|---|---|---|
| E90001 | 同一 cubin 的函数和相对 PC | 完整符号、PTX 与机器码怎样配对，例 89 两处首指令在哪？ UTCOMMA.BLOCK16 UTCOMMA.2CTA.BLOCK16 sm_103a cuobjdump Function symbol relative PC。例 89 静态对象，CUDA 13.1.115；按输入/cubin SHA 和完整符号 | [正文](E90001-cubin-function-offsets.md) |
| E90002 | 从同一 action 的绝对 PC 找源行 | 相同拼写在另一报告中能得到 PTX、源码与动态样本吗？ IAction source_info sass_by_pc lineinfo LDGSTS UTCBAR correlation IDs。B300 SM103 NCU 2025.4.0.0，绝对 PC 随模块与 action 确定 | [正文](E90002-absolute-pcs-and-line-information.md) |
| E90003 | SASS 类别、估算吞吐与物理分母 | 2291、4582、9164、1.1 和缺测 INT8 应按哪个单位和数据路径解读？ REDUX CREDUX HMMA DMMA UTCQMMA UTCOMMA FP4 FP64 INT8 throughput_tflops_per_precision。明确具名芯片、模型字段族、交叉证据和 workload；空值保留 | [正文](E90003-instruction-classes-and-throughput-units.md) |
| E90004 | SASS 等待、依赖链与发射控制 | SASS wait mask、记分牌和 PTX mbarrier 分别约束何种等待？ wait mask scoreboard LDGSTS dependency register yield stalls reuse flags。从对应 cubin 指令及控制码读；动态代价须同窗观测 | [正文](E90004-instruction-dependencies-and-control-codes.md) |
