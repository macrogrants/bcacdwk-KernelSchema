# R3-B · 算子分块、接口与指标的版本依据

2026-12-03 UTC 回源。R1、R2 输入摘要均与[冻结记录](handoff.md)相符。下文括号中的 A、W、NB 编号指前岗提出的问题。本岗取得的固定归档、Git 文件、原行范围、字节数、SHA-256 和留存件逐一列在[原件索引](sources/R3-B/originals.tsv)。[R2-A 筛选](R2-A.md) · [R2-B 缺件](R2-B.md)

## Hardware

**R3B-CAP · CC 10.3 每个 SM 能否同时放下两块（NB-OCC）。** CUDA 13.1.1 归档的 Programming Guide 表 30 在 10.3 列给出每 SM 最多 32 个常驻 block、64 个 warp、2048 个线程。表 31 的 10.x 列给出每 SM 最多 228 KB 共享内存、每 block 最多 227 KB，单块超过 48 KB 需动态共享内存并显式 opt-in。按表中单位，每块占 120 KB 时，两块合计 240 KB，已超过每 SM 上限。小于上限时仍要核每块寄存器、线程及分配粒度。表 32 列出 10.x 的共享内存容量档位。Blackwell Tuning Guide §1.4.2.3 另以 B200/10.0 说明 carveout，本次 CC 10.3 的数值直接取附录。以上均为架构上限，L20D 作业的实际驻留量仍取决于当次配置。[CAP 表 30–32](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-table-device-and-streaming-multiprocessor-sm-information-per-compute-capability) · [BW 的 B200 小节](https://docs.nvidia.com/cuda/archive/13.1.1/blackwell-tuning-guide/index.html#unified-shared-memory-l1-texture-cache)

**R3B-ID · 何时能把卡名接到额定规格（NB-SKU）。** NVIDIA Linux 580.105.08 的支持表附录 A 有两行 `NVIDIA L20`，另有一行 `NVIDIA B300 SXM6 AC`，其 Device PCI ID 栏为 `3182 10DE 20E6`。逐查该版表中型号，未见 `L20D`。驱动支持名单可核产品拼写。要判定 L20D 作业的物理 SKU、分区及额定带宽，仍缺同次设备身份与对应 SKU 的规格修订。前岗读取的 Athanor 设备字段保留原标签。[DRV 原表 5030–5039、5680–5684 行](https://download.nvidia.com/XFree86/Linux-x86_64/580.105.08/README/supportedchips.html) · [R1-B 的设备字段](R1-B.md)

## Programming

**R3B-K96 · 稠密 FP4 选多大的 MMA tile（A02c、NB-K96）。** 对无 `.ws` 的 `.kind::mxf4` 和 `.kind::mxf4nvf4`，PTX 8.8 表 40 将单 CTA 稠密行列为 M=128、K=64。K=96 出现在双 CTA 稠密行的第三个形状 `256×N×K₁`，其中 K₁=96，N 从 16 到 256、步长 16。紧接的目标注记限定 `sm_103a`。PTX 9.0 表 39 及其目标注记单独核得同一组合。两版均须连读形状中的下标与 K 列，不能把 96 套到同行的 M=128。R2-B 的本地 PTX 9.5 表 48 属另一修订，后轮应按生成 PTX 的版本选表。[P88 表 40 与目标注记，原行 33196–33294](https://docs.nvidia.com/cuda/archive/12.9.1/parallel-thread-execution/index.html#tcgen05-kind-shapes) · [P90 表 39 与目标注记，原行 33070–33168](https://docs.nvidia.com/cuda/archive/13.0.0/parallel-thread-execution/index.html#tcgen05-kind-shapes)

**R3B-RED · 从 TMEM 取数时能合并哪一级归约（A02c）。** PTX 8.8 的 `tcgen05.ld.red` 对每个 lane 自己加载的多列做归约，`.num` 至少为 `.x2`，每个线程得到自己的 32 位 `redVal`。要合并不同 lane 的值，还需另设跨 lane 步骤。该变体的专用 Target ISA Notes 列 `sm_101a`，以及 `sm_101f`、`sm_103f` 或各自同族后继。基本 load 与 K=96 MMA 各有自己的目标条件。[P88 原行 35786–35790、35805–35829](https://docs.nvidia.com/cuda/archive/12.9.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-ld)

**R3B-TC · 哪个线程发起，谁负责移交（A02b、A06a）。** PTX 9.0 表 46 规定，`tcgen05.mma` 的组 1 由当前 CTA 的一个线程发起，组 2 由 CTA 对中的一个线程发起，发起时 peer CTA 须仍活跃。跨线程移交异步 tcgen05 访问时，生产线程以 `before_thread_sync` 约束先前操作，两个线程间建立执行先后关系，消费线程再以 `after_thread_sync` 约束后续操作。该交接的作用域随中间的定序操作。适用目标按该版指令的 Target ISA Notes 核对。Python 工厂返回的对象见 R3B-MMA。[P90 表 46](https://docs.nvidia.com/cuda/archive/13.0.0/parallel-thread-execution/index.html#tcgen05-ops-execution-granularity) · [P90 §9.7.16.11.1，原行 38636–38679](https://docs.nvidia.com/cuda/archive/13.0.0/parallel-thread-execution/index.html#tcgen05-special-sync-operations-fence)

**R3B-PDL · 后继 kernel 的哪部分能提早做（NB-PDL）。** CUDA 13.1 Programming Guide §4.5 覆盖 CC 9.0 起的同流 PDL。后继 launch 开启 `cudaLaunchAttributeProgrammaticStreamSerialization`。前驱各 block 执行触发，未显式触发时以退出完成隐式触发。后继可先准备独立数据，读取前驱写入的 A 与 scale 前，须经 `cudaGridDependencySynchronize` 或另有足以证明数据可见的协议。规范允许调度重叠，没有逐行发布或实际重叠时长的保证。[PDL §4.5.1–2，原行 465–552](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-programming-guide/04-special-topics/programmatic-dependent-launch.html#api-description)

**R3B-COPY · 四个 int32 能否合成一次访存（NB-DSL）。** Python CuTe DSL 4.6.1 的 `autovec_copy` 要求两端元素等位宽、shape 静态。它取两端共同布局的元素数与各自布局对齐量的最大公约数，换算为位，再与两端指针的对齐位数及 256 取最大公约数。共同区间大于一个元素且所得位宽为整字节时，构造相应宽度的 copy atom。否则走 `basic_copy`。对 4×int32，基址 16 B 对齐只满足一项条件，另一端指针、子视图布局和有效边界也要核实。R2-B 所引 QSA 调用方对通过边界检查的四元组标注 16 B 对齐，并调用此 API。要认定该构建发出 128 位访存，仍缺目标函数的指令记录。[PY-A 的 4.6.1 实现，原行 331–422](https://github.com/NVIDIA/cutlass/blob/e05f953a5b3d38adc240df2ff928e0421c2abba3/python/CuTeDSL/cutlass/cute/algorithm.py#L331-L422) · [QSA 调用点，KernelSchema ef24b7f 原行 303–319](../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/qsa_preprocess.py)

**R3B-MMA · Python helper 接受哪种 tile（A06a）。** 4.6.1 的 `cutlass.utils.sm100` 指向 `blackwell_helpers`。`make_trivial_tiled_mma` 的新签名分别接收 A/B 类型、两者主序、累加类型、CTA 组和 (M,N)，A 来源默认 SMEM。两端同为 F16 或同为 BF16 时，该分支补 K=16。同为 TF32 或同为 F32 时补 K=8。函数返回构造好的 `TiledMma`。要判断某个调用方是否重复发射或死锁，仍需发射点的线程谓词、lowering 和同步路径。[PY-E 别名，原行 124](https://github.com/NVIDIA/cutlass/blob/e05f953a5b3d38adc240df2ff928e0421c2abba3/python/CuTeDSL/cutlass/utils/__init__.py#L124) · [PY-M 签名与实现，原行 1037–1206](https://github.com/NVIDIA/cutlass/blob/e05f953a5b3d38adc240df2ff928e0421c2abba3/python/CuTeDSL/cutlass/utils/blackwell_helpers.py#L1037-L1206)

**R3B-LAYOUT · C++ CuTe 的行距用什么单位（W04、NB-CPP）。** C++ 4.2.1 的 `make_layout(shape)` 默认取紧密 LayoutLeft，显式的 shape、stride 则原样进入布局。普通坐标经 `crd2idx` 得到元素索引。官方 4×2 示例的坐标 (2,1)，列主序 stride (1,4) 对应 6，行主序 (2,1) 对应 5。若行尾带填充、改为 (3,1)，同一坐标对应 7。转换成字节时才乘元素大小。此处已补到该版头文件。具体构建采用哪个 include 仍须随构建核实。[CPP-D 上游的坐标图节选](sources/R3-B/cute-layout-examples.md) · [CPP-H 的构造与映射节选](sources/R3-B/cute-layout.hpp.txt)

**R3B-DOT · BF16 dot 能从精度参数推出哪条指令（A13a、NB-BIN）。** Triton 3.7.1 的 `tl.dot` 把 `input_precision` 定义在 F32×F32。BF16×BF16 位于该选项声明的作用范围之外。NVIDIA Binary Utilities 13.1 表明，嵌入的 PTX、fatbin 的 ELF 镜像以及 cubin 反汇编是三种可分别定位的内容。要给某个 B200 构建认定 MMA 助记符，须有同一构建的目标镜像、函数及 SASS 指令位置。旧卡片仍缺其 Triton 修订和构建产物。4.6.1 拷贝的机器宽度也受此证据门槛约束。[TR-D 的参数原行](sources/R3-B/triton-dot.py.txt) · [BIN §2.2 的 dump-ptx、dump-sass、function、gpu-architecture、list-elf](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#cuobjdump-options-table)

**R3B-WMMA · RDNA4 与 gfx1250 能否共用一个 Gluon 布局（A12c）。** Triton 3.7.1 的 Gluon `rdna4.wmma` 固定传入布局版本 2，`AMDWMMALayout` 将 gfx1200、gfx1201 列为版本 2 示例，gfx1250 列为版本 3。前端校验要求 acc 存在且采用对应版本。A、B 须为 `DotOperandLayout`，各自的父布局须为相应版本的 `AMDWMMALayout`。把版本 3 的 acc 直接传到这个 RDNA4 入口会在该校验处失败。具体 ISA 的 lane 到 fragment 映射仍须相应目标的指令定义。[TR-R 入口](sources/R3-B/gluon-rdna4-wmma.py.txt) · [TR-V 校验](sources/R3-B/gluon-wmma-verify.py.txt) · [TR-L 版本表](sources/R3-B/gluon-wmma-versions.py.txt)

## Sota.Kernel

**R3B-CAUSAL · 哪些 K/V 块需要逐元素因果掩码。** OpenAI kernel team 的 Triton 3.7.1 FlashAttention-2 前向教程中，因果模式令外层 STAGE=3。以完整 Q 块、FP16 路径为例，令块号为 t、块高为 M。第一段扫描键位置 [0,tM)，这里的键对整个 Q 块都可见。第二段扫描 [tM,(t+1)M)，在这 M 列内按 BLOCK_N 分块，每个小块都逐行列比较并施加掩码。两段连续传递行最大值、归一化累加量与输出累加器，末尾统一归一化。配置会筛去因果模式下 BLOCK_N 大于 M 的组合，另要求 BLOCK_N ≤ HEAD_DIM。这样省掉前缀块的掩码，但后面的 Q 块仍需扫描更长的前缀。这段源码能解释 A09 所提的块间工作量差异。MI300X 的 zigzag 映射及其加速比仍须回到该原案取证。证据为发布版源码，未取计时。[TR-K 区间与掩码原行](sources/R3-B/triton-causal-forward.py.txt) · [配置、状态传递及 epilogue，原行 135–247](https://github.com/triton-lang/triton/blob/f797708c0626e5f9840ca5b0a98790e2c7cb09ad/python/tutorials/06-fused-attention.py#L135-L247) · [调用方因果开关，原行 516](https://github.com/triton-lang/triton/blob/f797708c0626e5f9840ca5b0a98790e2c7cb09ad/python/tutorials/06-fused-attention.py#L516)

## Profile

**R3B-NCU · long scoreboard 能否归因于 DRAM（A04、NB-WARP、NB-DRAM）。** Nsight Compute 2025.4 归档页内标 v2025.4.1。每个 SM 按固定周期间隔随机采一个活跃 warp 的 PC 与调度状态。同周期调度器可以发射另一个 warp。`smsp__pcsamp_warps_issue_stalled_long_scoreboard_not_issued` 计等待 L1TEX 数据依赖且该调度器当周期未发射的样本。若算样本份额，注明分母取同一 action 的全部样本或未发射样本。区分缓存路径等待与 DRAM 流量，需回到产生依赖的指令与对应报告的 Device Memory 表。其 Bytes 覆盖 L2 与设备内存之间的传输，Throughput 为 B/s。单次采样份额不能换算成 DRAM 等待周期。[NCU §2.4.8，原行 2014–2040](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#warp-stall-reasons-not-issued) · [§2.5.2](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#warp-sampling) · [§2.11.5](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#device-memory)

## 取件与许可

成功项的 HTTP 状态均为 200。CuTe 的三个 raw 请求（algorithm.py、blackwell_helpers.py、layout.hpp）在收到 HTTP 响应前连接被重置，Triton core.py 的 raw 请求读取超时。随后各自使用固定提交的官方 Contents API 取得正文，解码后核对 API 的 Git blob 对象号。索引中的源码 SHA-256 对应文件字节，HTML 对应完整页面响应正文，TAG 行对应 ref 的 JSON 响应。Nsight 的在线页和 R2-B 随包手册分别留有整件散列。[原件索引](sources/R3-B/originals.tsv)

NVIDIA 手册、驱动名单及文件头标注 `LicenseRef-NvidiaProprietary` 的 Python DSL 只留自写事实和定位。C++ 手册与头文件各自标注 BSD-3-Clause，各节选保留本文件版权声明。Triton 节选按项目 MIT 许可随附 Philippe Tillet、OpenAI 的版权及许可原文。前向教程另署 OpenAI kernel team，算法归 Tri Dao。各切片按索引所列原行顺序拼接，原行未改写。[Triton 许可](sources/R3-B/LICENSE-triton.txt) · [Triton 教程署名](https://github.com/triton-lang/triton/blob/f797708c0626e5f9840ca5b0a98790e2c7cb09ad/python/tutorials/06-fused-attention.py#L1-L14)
