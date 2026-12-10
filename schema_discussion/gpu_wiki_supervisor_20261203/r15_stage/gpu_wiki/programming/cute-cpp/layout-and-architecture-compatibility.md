# CUTLASS · 按逻辑主轴、数据格式及架构选择接口

先把 A、B、C 的逻辑维度写全，再核 stride、数据类型和运行目标。旧版 row/column 标签只是布局的一种表示；它不会替你检查目标卡或哪一个 tensor core atom 能用。

<a id="major"></a>

### 为什么旧 API 令 A/B 同为 RowMajor，到 CuTe 却不是同一主轴

旧 A 用 (M,K)，row-major 令 K 连续；旧 B 用 (K,N)，row-major 令 N 连续。但新 GEMM 以 (N,K,L) 描述 B，N 连续对应 B 的第 0 轴，而 A 的 K 连续对应其第 1 轴。C 以 (M,N,L) 描述：旧 ColumnMajor 是 M-major，RowMajor 是 N-major。按实参的实际 stride 验证，不能把字符串 RowMajor 当作恒等的 mode 编号。

| 输入约定 | CuTe A (M,K) stride | CuTe B (N,K) stride |
|---|---|---|
| NT | (1, ldA) | (1, ldB) |
| TN | (ldA, 1) | (ldB, 1) |
| NN | (1, ldA) | (ldB, 1) |
| TT | (ldA, 1) | (1, ldB) |

[2.x 表示与 3.x major mode](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L287-L299) · [四种实参布局](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0x_gemm_tutorial.md#L105-L113)

<a id="clc-warps"></a>

### 一个 persistent CTA 不同 warp 要履行哪种角色

固定的 Blackwell CLC 教程示例将 warp 0 给 MMA、warp 1 给 scheduler、warp 2 给 mainloop load、warp 3 给 epilogue load，warp 4–7 给 epilogue。这个分工属于该 kernel；把 block 从 256 改为 128 线程会直接移除原定的后四个 warp，不能只改 grid 即沿用此协议。比较另一个 persistent kernel 要先从它自己的角色分配和 barrier 到达数开始。[作者的 warp 角色表](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_cluster_launch_control.md#L103-L116)

## 哪些输入组合在该版 device GEMM 或卷积表中有依据

这里按原 opcode class、CC、工具包与布局相同的项合并。dtype 表达式保留哪些表示一起出现；表内给的是 CUTLASS 对应版本的支持范围。具体编译结果和运行仍需另外核。

| 原层级 / 运算类 | CC / Toolkit | A × B、累加与输出选择 | 布局 | 定版技术行 |
|---|---|---|---|---|
| <a id="device-0ea45c2fed"></a>CUTLASS 2.x Kernels / Simt | 50+ / 11.4+ | `f32 * f32 + f32 => f32`, `f64 * f64 + f64 => f64` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L43) |
| <a id="device-381d217f10"></a>CUTLASS 2.x Kernels / Simt | 60+ / 11.4+ | `f16 * f16 + f16 => f16` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L45) |
| <a id="device-b93fd15f79"></a>CUTLASS 2.x Kernels / Simt | 61+ / 11.4+ | `s8 * s8 + s32 => {s32,s8}` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L46) |
| <a id="device-f41b327cd5"></a>CUTLASS 2.x Kernels / SpTensorOp | 80+ / 11.4+ | `bf16 * bf16 + f32 => {bf16, f32}`, `f16 * f16 + f32 => {f16, f32}`, `s4 * s4 + s32 => {s4, s32}`, `s8 * s8 + s32 => {s8, s32}`, `tf32 * tf32 + f32 => f32` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L70) |
| <a id="device-19f9f12134"></a>CUTLASS 2.x Kernels / TensorOp | 70+ / 11.4+ | `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L52) |
| <a id="device-e881f7e848"></a>CUTLASS 2.x Kernels / TensorOp | 75+ / 11.4+ | `b1 ^ b1 + s32 => {s32, b1}`, `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L58) |
| <a id="device-1bb86d9840"></a>CUTLASS 2.x Kernels / TensorOp | 75+ / 11.4+ | `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L54) |
| <a id="device-c1b80b4468"></a>CUTLASS 2.x Kernels / TensorOp | 80+ / 11.4+ | `b1 ^ b1 + s32 => {s32, b1}`, `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L65) |
| <a id="device-997f6b5f40"></a>CUTLASS 2.x Kernels / TensorOp | 80+ / 11.4+ | `bf16 * bf16 + f32 => {bf16, f32}`, `cf32 * cf32 + cf32 => cf32`, `cf64 * cf64 + cf64 => cf64`, `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}`, `f64 * f64 + f64 => f64`, `tf32 * tf32 + f32 => f32` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L61) |
| <a id="device-d76745fc78"></a>CUTLASS 2.x Kernels / TensorOp | 90+ / 11.8+ | `f64 * f64 + f64 => f64` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L74) |
| <a id="device-0ab3be4614"></a>CUTLASS 2.x Kernels / WmmaTensorOp | 70+ / 11.4+ | `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L47) |
| <a id="device-a3890eacd4"></a>CUTLASS 2.x Kernels / WmmaTensorOp | 75+ / 11.4+ | `b1 ^ b1 + s32 => {s32, b1}` | `` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L51) |
| <a id="device-15e1945170"></a>CUTLASS 2.x Kernels / WmmaTensorOp | 75+ / 11.4+ | `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L50) |
| <a id="device-8e2eca9a71"></a>CUTLASS 3.x Kernels / TensorOp | 90a / 12.0+ | `f32`, `s8 * s8 + s32 => {s32, s8}` | `` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L35) |
| <a id="device-ac4c0fbc95"></a>CUTLASS 3.x Kernels / TensorOp | 90a / 12.0+ | `bf16, f16, f32`, `f16, f32` | `{N,T} x {N,T} => {N,T}` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L34) |
| <a id="device-cdf26bb45c"></a>Device-level Implicit GEMM convolution / Simt | 50+ / 11.4+ | `cf32 * cf32 + cf32 => cf32`, `f32 * f32 + f32 => f32` | `NHWC` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L86) |
| <a id="device-d28950999e"></a>Device-level Implicit GEMM convolution / Simt | 80+ / 11.4+ | `cf32 * cf32 + cf32 => cf32`, `f32 * f32 + f32 => f32` | `NHWC` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L92) |
| <a id="device-1f88152fd9"></a>Device-level Implicit GEMM convolution / TensorOp | 70+ / 11.4+ | `f16 * f16 + f32 => {f16, f32}` | `NHWC` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L87) |
| <a id="device-48ac6bf149"></a>Device-level Implicit GEMM convolution / TensorOp | 75+ / 11.4+ | `f16 * f16 + f32 => {f16, f32}` | `NHWC` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L88) |
| <a id="device-85c9cf10bd"></a>Device-level Implicit GEMM convolution / TensorOp | 75+ / 11.4+ | `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `NHWC, NCxHWx` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L90) |
| <a id="device-0dcd665c77"></a>Device-level Implicit GEMM convolution / TensorOp | 80+ / 11.4+ | `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}`, `tf32 * tf32 + f32 => f32` | `NHWC` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L94) |
| <a id="device-541a820e31"></a>Device-level Implicit GEMM convolution / TensorOp | 80+ / 11.4+ | `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `NHWC, NCxHWx` | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L97) |

## 指令形状和一个 warp 覆盖多少输出是两个问题

同样的 warp tile 可由不同指令 shape 重复组成。选择一项 WMMA 或 TensorOp 时，先用其指令 M/N/K 查同一行，再取该行列出的 warp 形状。可得到相同输出 tile 并不代表每 lane 的寄存器分片一致。

| 运算类 | 可共享这组 warp tile 的指令形状 | warp shapes | 来源 |
|---|---|---|---|
| <a id="warp-c815a90b33"></a>WmmaTensorOp | 8-by-8-by-128 | 32x32x128, 32x64x128, 64x32x128, 64x64x128 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L266) |
| <a id="warp-f6b6cac443"></a>WmmaTensorOp | 16-by-16-by-16, 32-by-8-by-16, 8-by-32-by-16 | 32x32x16, 32x64x16, 64x32x16 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L262) |
| <a id="warp-4c3ead3662"></a>WmmaTensorOp | 8-by-8-by-32 | 32x32x32, 32x64x32, 64x32x32, 64x64x32 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L265) |
| <a id="warp-4edbf29140"></a>SpTensorOp | 16-by-8-by-128 | 64x64x128, 64x32x128, 32x64x128, 32x32x128 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L119) |
| <a id="warp-663325719e"></a>SpTensorOp | 16-by-8-by-16 | 64x64x16, 64x32x16, 32x64x16, 32x32x16 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L116) |
| <a id="warp-1402e69354"></a>SpTensorOp | 16-by-8-by-32 | 64x64x32, 64x32x32, 32x64x32, 32x32x32 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L117) |
| <a id="warp-394c18b094"></a>SpTensorOp | 16-by-8-by-64 | 64x64x64, 64x32x64, 32x64x64, 32x32x64 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L118) |
| <a id="warp-4e3d645c73"></a>TensorOp | 8-by-8-by-128 | 32x32x128, 32x64x128, 64x32x128, 64x64x128 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L114) |
| <a id="warp-f679862fe3"></a>TensorOp | 16-by-8-by-16, 8-by-8-by-16 | 32x32x16, 32x64x16, 64x32x16, 64x64x16 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L109) |
| <a id="warp-5985becb98"></a>TensorOp | 16-by-8-by-256 | 32x32x256, 32x64x256, 64x32x256, 64x64x256 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L115) |
| <a id="warp-ad8ed07de4"></a>TensorOp | 16-by-8-by-32, 8-by-8-by-32 | 32x32x32, 32x64x32, 64x32x32, 64x64x32 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L112) |
| <a id="warp-ec4beafe8b"></a>TensorOp | 8-by-8-by-4 | 32x32x4, 32x64x4, 64x32x4, 64x64x4 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L107) |
| <a id="warp-a5b43ae59d"></a>TensorOp | 16-by-8-by-64 | 32x32x64, 32x64x64, 64x32x64, 64x64x64 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L113) |
| <a id="warp-d57a6ed0bb"></a>TensorOp | 16-by-8-by-8 | 32x32x8, 32x64x8, 64x32x8, 64x64x8 | [原行 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L108) |

[查对应 TensorOp 的 A/B/C 从 GMEM 到 SMEM 的具体映射](shared-layout-for-tensor-operands.md)。

[返回CUTLASS 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)

<a id="mixed-hopper"></a>

### Hopper 的混合输入能把 A/B 随便互换吗

原 profiler 的这张表按 A 和 B 有序读。调换 A/B 后量化一侧、布局和所需转换可能改变。

| 原配置/层级 | 允许的搭配或接口 | 出处 |
|---|---|---|
| e4m3 | dtype(B) `f16, bf16` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L106-L108) |
| e5m2 | dtype(B) `f16, bf16` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L106-L109) |
| int8 | dtype(B) `f16, bf16` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L106-L110) |
| uint8 | dtype(B) `f16, bf16` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L106-L111) |
| int4 | dtype(B) `f16, bf16` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L106-L112) |
| int4 | dtype(B) `e4m3, e5m2` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L106-L113) |
| uint4 | dtype(B) `f16, bf16` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L106-L114) |
| int2 | dtype(B) `f16, bf16` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L106-L115) |
| uint2 | dtype(B) `f16, bf16` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L106-L116) |

<a id="conv-instr"></a>

### 隐式 GEMM 卷积的 TensorOp 采用什么输入与累加

这里的 M/N/K 是底层 Tensor Core 指令形状，而非一次卷积的 N/H/W/C。相同 16×8×8 half 乘数可采用不同的 C 累加表示。

| 原配置/层级 | 允许的搭配或接口 | 出处 |
|---|---|---|
| 8x8x32 | A `int4b_t`，B `int4b_t`，C `int32_t` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/implicit_gemm_convolution.md#L526-L528) |
| 8x8x16 | A `int8b_t`，B `int8b_t`，C `int32_t` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/implicit_gemm_convolution.md#L526-L529) |
| 16x8x8 | A `half`，B `half`，C `half` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/implicit_gemm_convolution.md#L526-L530) |
| 16x8x8 | A `half`，B `half`，C `float` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/implicit_gemm_convolution.md#L526-L531) |
