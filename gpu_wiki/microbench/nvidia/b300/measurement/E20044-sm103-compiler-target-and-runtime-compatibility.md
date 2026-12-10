# E20044 SM103 的工具、编译目标与运行支持

CUDA 12.9 GA 的工具链引入 sm_103、sm_103f、sm_103a。仅有 CC 10.3 的设备名不足以决定专用指令能否运行；分别核对 ptxas 版本、分支目标和 operand form，然后检查生成的 SASS 与本机驱动。

**给定工具链哪些目标能汇编，哪些条件才能运行某个功能？**

<a id="target-support"></a>

## 工具链、目标后缀与运行环境

各实机数据集的编译与驱动环境须分别核对：
- **L20D 历史案**：`build_target=10.3a`、设备 CC 10.3，原元数据记 nvcc 13.1.115、驱动 580.105.08、NCU 2025.4.1.0；
- **Moral 实验**：nvcc 13.1.80、CuTe DSL 4.6.1、驱动 610.43.02；
- **Session 采集**：CUDA 13.3、采集器 NCU 2025.4.0.0（复读工具 2025.4.1.0）；
- **CycleScope**：具名 trace 的 `driver_version` 与 `cuda_version` 均记 13.2，其 suite 另有独立驱动与 profiler 版本；
- **gpu004**：主运行环境与内嵌 GEMM 环境分别记录。

| 值与单位 | 适用范围 |
| --- | --- |
| 12.9 GA 新增 SM 10.3 三种 compiler target，分发组件 CUDA NVCC 12.9.41、cuobjdump 12.9.26、nvdisasm 12.9.19。  | sm_103, sm_103f, sm_103a |
| NVCC 12.9.86，cuobjdump 12.9.82，nvdisasm 12.9.88。  | CUDA 12.9 Update 1 |
| NVCC、cuobjdump、nvdisasm 均 13.2.51，13.2.0 归档 PTX ISA 9.2（ptx）。  | CUDA 13.2 |
| 前者是 NVCC 虚拟架构表中的三个独立拼写，后者是实际 GPU 架构表中的三个独立拼写，--gpu-code 控制嵌入实际或虚拟目标。  | compute_103{,f,a}，sm_103{,f,a} |
| 表列 compute_100f 覆盖 CC 10.0 和 10.3，compute_103f 仅列 10.3。 a 类代码要求精确 CC。  | compute_100f / compute_103f / architecture-specific |
| 8.8 新增 103/103a 和 family f targets，用于 tcgen05 新增 .block16/.block32 和 K=96，K=96 的专用目标是 sm_103a。  | sm_103 / sm_103a / sm_103f |
| 2025-09-18 发布的 CUTLASS v4.2.0 宣布 B300 SM103 kernels，列 example 89/90 与 sm103 单测。 cpp:503–520 将示例运行条件写为 CUDA≥12.9、实机 CC exactly 10.3，另受 CUTLASS_ARCH_MMA_SM103_SUPPORTED 编译门控。  | CUTLASS C++ / Blackwell SM103 / B300 GPUs |
| CUTLASS 59b61c60 的默认 A/B E2M1 配 UE4M3 scale、VS16，A row-major/B column-major 且连续 32 元素，C/D BF16，累加 float，tile 128×128×768、cluster 2×4×1。 向 mainloop 分别给 A/B stride 和 SFA/SFB layout，can_implement、run、host blockscaled ref 是独立步骤。  | example 89 / Sm103 / KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103 |
| 2026-02-26 的公告称 CuTe DSL 以 CTK 13.1 支持 GB300，同节链接 SM103 batched 3xFP4 blockscaled GEMM。 源码自身写 Blackwell SM103 并有 MXF4 格式/参考路径。  | CuTe DSL / GB300 / CTK 13.1，SM103 dense blockscaled GEMM |
| MXF4 使用 E2M1、E8M0、scale vector 32，A[M,K,L] 与 B[N,K,L] 的 K 连续。 tile M/N 各 128 或 256，M=256 的 cluster M 为偶数，M/N 为 2 的幂且各≤4、乘积≤16。 实装 A/B 连续维 16 B、C 32 B。 可执行参考以每侧数据乘 scale 后 einsum，有 --skip_ref_check 跳过开关。  | Sm103BlockScaledPersistentDenseGemmKernel |
| 该例以每次乘加 2 FLOP，用 2×M×N×K/1e9 除以秒（batch 固定 1），未额外计 scale、访存或 epilogue。 老 Toolkit、错误 CC、缺编译宏时存在 0 退出而未执行 kernel 的路径。  | CUTLASS example 89 GFLOP/s，CUDA C++ 验证入口 |
| K=96，block32 的 scale_A 为 M×3、scale_B 为 3×N，mxf4nvf4 block16 对应 M×6、6×N。 SMEM descriptor 的 leading dimension stride 使用 byte-address mode 的 Target ISA Note 明列 sm_103a。  | .block16 / .block32 / K=96 |
| 9.3 仍把 group2 的 alloc、dealloc、relinquish 列为两个 peer CTA 各一 warp 的集体操作，.kind::i8 专用清单继续没有 103，base .ashift 的 M 与 A collector 限制仍在。  | ISA 9.3 / sm_103 / CTA group::2 |

适用范围：ptxas --version / --help，Linux x86_64

| 值与单位 |
| --- |
| 12.9, V12.9.41 Build cuda_12.9.r12.9/compiler.35813241_0，--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 |
| 12.9, V12.9.86 Build cuda_12.9.r12.9/compiler.36037853_0，--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 |
| 13.2, V13.2.51 Build cuda_13.2.r13.2/compiler.37434383_0，--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 |

**实机报告或工作负载**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| cuda_toolkit | Cuda compilation tools, release 13.1, V13.1.80 | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| cutlass_commit | — | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| python | 3.12.3 | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| packages/torch | 2.10.0+cu130 | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| packages/nvidia-cutlass-dsl | 4.6.1 | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| packages/cuda-python | 13.0.3 | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| packages/cuda-bindings | 13.0.3 | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| packages/nvidia-cublas | 13.1.0.3 | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| nsight_compute | Version 2025.4.0.0 (build 36690805) (public-release) | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| gpu/driver_version | 610.43.02 | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| gpu/power_limit | 1100.00 W | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| gpu/clocks_max_sm | 2032 MHz | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| gpu/clocks_max_memory | 3996 MHz | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| gpu/ecc_mode_current | Enabled | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| gpu/vbios_version | 97.10.41.00.02 | NVIDIA B300 SXM6 AC，2026-10-21，capture metadata |
| name | NVIDIA L20D 标签／版本 | NVIDIA L20D，历史 MXFP4 测量环境，原显示名 NVIDIA L20D |
| build_target | 10.3a 标签／版本 | NVIDIA L20D，历史 MXFP4 测量环境，原显示名 NVIDIA L20D |
| driver | 580.105.08 标签／版本 | NVIDIA L20D，历史 MXFP4 测量环境，原显示名 NVIDIA L20D |
| torch | 2.9.0+cu130 标签／版本 | NVIDIA L20D，历史 MXFP4 测量环境，原显示名 NVIDIA L20D |
| torch_cuda | 13.0 标签／版本 | NVIDIA L20D，历史 MXFP4 测量环境，原显示名 NVIDIA L20D |
| nvcc | V13.1.115 标签／版本 | NVIDIA L20D，历史 MXFP4 测量环境，原显示名 NVIDIA L20D |
| ncu | 2025.4.1.0 标签／版本 | NVIDIA L20D，历史 MXFP4 测量环境，原显示名 NVIDIA L20D |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 12.9 GA 新增 SM 10.3 三种 compiler target，分发组件 CUDA NVCC 12.9.41、cuobjdump 12.9.26、nvdisasm 12.9.19。 | 安装包组件版本，历史 报告的 ptxas 小版本需从该机或原构建响应取得。 |
| NVCC 12.9.86，cuobjdump 12.9.82，nvdisasm 12.9.88。 | CUDA 12.9 GA 与 Update 1 的工具修订不同，单看主次版本无法确定具体二进制。 |
| NVCC、cuobjdump、nvdisasm 均 13.2.51，13.2.0 归档 PTX ISA 9.2（ptx）。 | 包表与某案 nvcc 同号仍不证明同一 ptxas、cubin 或 PC。 |
| 前者是 NVCC 虚拟架构表中的三个独立拼写，后者是实际 GPU 架构表中的三个独立拼写，--gpu-code 控制嵌入实际或虚拟目标。 | 记录 -arch/-code、.target、ELF 架构和运行设备为四项。 三后缀的特性集合有区别。 |
| 表列 compute_100f 覆盖 CC 10.0 和 10.3，compute_103f 仅列 10.3。 a 类代码要求精确 CC。 | 10.3 CC 号本身不携带 a/f 后缀。 10.0 专用 a 指令不能直接按“10.3 数字更高”归类。 |
| 8.8 新增 103/103a 和 family f targets，用于 tcgen05 新增 .block16/.block32 和 K=96，K=96 的专用目标是 sm_103a。 | 同算子 mainloop tile 的 K=768 与单指令 K=96 各有分母，先检查 kind、shape 和 CTAs。 |
| K=96，block32 的 scale_A 为 M×3、scale_B 为 3×N，mxf4nvf4 block16 对应 M×6、6×N。 SMEM descriptor 的 leading dimension stride 使用 byte-address mode 的 Target ISA Note 明列 sm_103a。 | 这是单次 MMA 的布局，不等同于批量输入的 host scale tensor 或 CUTLASS mainloop tile 布局。 |
| 2025-09-18 发布的 CUTLASS v4.2.0 宣布 B300 SM103 kernels，列 example 89/90 与 sm103 单测。 cpp:503–520 将示例运行条件写为 CUDA≥12.9、实机 CC exactly 10.3，另受 CUTLASS_ARCH_MMA_SM103_SUPPORTED 编译门控。 | 目标支持证明与实际 首个输入 正确性证书各自独立。 此 release 不证明跑过该 case。 |
| 2026-02-26 的公告称 CuTe DSL 以 CTK 13.1 支持 GB300，同节链接 SM103 batched 3xFP4 blockscaled GEMM。 源码自身写 Blackwell SM103 并有 MXF4 格式/参考路径。 | 保留发布项原产品名，B300 与 GB300 共享 CC 10.3，不能把发布说明当 B300 首个输入 实验机结果。 |
| CUTLASS 59b61c60 的默认 A/B E2M1 配 UE4M3 scale、VS16，A row-major/B column-major 且连续 32 元素，C/D BF16，累加 float，tile 128×128×768、cluster 2×4×1。 向 mainloop 分别给 A/B stride 和 SFA/SFB layout，can_implement、run、host blockscaled ref 是独立步骤。 | 默认配置是 NVF4 型 scale，不能把 example 89 名称直接当 MXFP4 VS32。 VS32 工况需按所用版本和 scale 类型另列。 |
| 该例以每次乘加 2 FLOP，用 2×M×N×K/1e9 除以秒（batch 固定 1），未额外计 scale、访存或 epilogue。 老 Toolkit、错误 CC、缺编译宏时存在 0 退出而未执行 kernel 的路径。 | 这给出算子算术强度分子的约定。 B300 数据表单行未给其标定 kernel、operand form、FMA 计法或时钟，验证还应看实际 launch 和 reference。 |
| MXF4 使用 E2M1、E8M0、scale vector 32，A[M,K,L] 与 B[N,K,L] 的 K 连续。 tile M/N 各 128 或 256，M=256 的 cluster M 为偶数，M/N 为 2 的幂且各≤4、乘积≤16。 实装 A/B 连续维 16 B、C 32 B。 可执行参考以每侧数据乘 scale 后 einsum，有 --skip_ref_check 跳过开关。 | 此处未构建或运行，公开源不证明任意尾 tile 或所有输入。 在所用修订逐个核 can_implement、控制台参数、reference 及 scale layout。 |
| 9.3 仍把 group2 的 alloc、dealloc、relinquish 列为两个 peer CTA 各一 warp 的集体操作，.kind::i8 专用清单继续没有 103，base .ashift 的 M 与 A collector 限制仍在。 | 用 9.2 解释原报告的目标时代，9.3 的复对提供版本参照，同一厂商的手册不计作独立实验机复现。 |
| 12.9, V12.9.41 Build cuda_12.9.r12.9/compiler.35813241_0，--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 | 这里只执行版本和选项查询。 没有生成 cubin、使用 GPU 或证明 独立微测 现场正好使用该发行件。 |
| 12.9, V12.9.86 Build cuda_12.9.r12.9/compiler.36037853_0，--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 | 这里只执行版本和选项查询。 没有生成 cubin、使用 GPU 或证明 独立微测 现场正好使用该发行件。 |
| 13.2, V13.2.51 Build cuda_13.2.r13.2/compiler.37434383_0，--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 | 这里只执行版本和选项查询。 没有生成 cubin、使用 GPU 或证明 独立微测 现场正好使用该发行件。 |

CUTLASS e8ecfad7 的同名例改用 1SM / 2SM 两个 tile 与运行时 preferred、fallback cluster，其默认值均为 2×1×1。[两版默认值](../../../../programming/cute-cpp/E60001-blockscaled-scale-layout.md#example-89) · [新配置的 AB / SF 流水容量与手工级数反例](../../../../programming/cute-cpp/E60008-pipeline-storage-and-wait.md#stages)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [一次 GEMM 的 DRAM 字节与带宽](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#other-captures) · [按指令形式、ptxas 版本和目标查汇编结果](../../../../programming/ptx/E80002-target-and-assembler-matrix.md#contract)
