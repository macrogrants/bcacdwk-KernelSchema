# CUTLASS · functionality 的版本化配置

同名参数存在于多版手册。下面每项按该版的表头、配置、布局、数据类型或层级解释。相对 Hopper 的倍率限于作者原定义，不作为某个 B300 kernel 的实测速率。

<a id="row-f2c0c61f440d79"></a> `TensorOp`（CUTLASS 3.x Kernels），要求目标 `90a`；工具包版 `12.0+`；数据类型 `f16, f32`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 33 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L33)

<a id="row-d0e929a52429b0"></a> `TensorOp`（CUTLASS 3.x Kernels），要求目标 `90a`；工具包版 `12.0+`；数据类型 `bf16, f16, f32`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 34 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L34)

<a id="row-28777f24a0aaf8"></a> `TensorOp`（CUTLASS 3.x Kernels），要求目标 `90a`；工具包版 `12.0+`；数据类型 `f32`；上游测试名 `example`。 [固定手册第 35 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L35)

<a id="row-13593e15fc7d7f"></a> `TensorOp`（CUTLASS 3.x Kernels），要求目标 `90a`；工具包版 `12.0+`；数据类型 `s8 * s8 + s32 => {s32, s8}`；上游测试名 `example`。 [固定手册第 36 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L36)

<a id="row-ba046418e894cf"></a> `Simt`（CUTLASS 2.x Kernels），要求目标 `50+`；工具包版 `11.4+`；数据类型 `f32 * f32 + f32 => f32`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 43 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L43)

<a id="row-340c059095df94"></a> `Simt`（CUTLASS 2.x Kernels），要求目标 `50+`；工具包版 `11.4+`；数据类型 `f64 * f64 + f64 => f64`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 44 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L44)

<a id="row-4cab2bde147ef8"></a> `Simt`（CUTLASS 2.x Kernels），要求目标 `60+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f16 => f16`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 45 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L45)

<a id="row-b14bf4b2731ec7"></a> `Simt`（CUTLASS 2.x Kernels），要求目标 `61+`；工具包版 `11.4+`；数据类型 `s8 * s8 + s32 => {s32,s8}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 46 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L46)

<a id="row-eb3be3dbef5911"></a> `WmmaTensorOp`（CUTLASS 2.x Kernels），要求目标 `70+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f16 => f16`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 47 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L47)

<a id="row-3a6cfa876af065"></a> `WmmaTensorOp`（CUTLASS 2.x Kernels），要求目标 `70+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f32 => {f16, f32}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 48 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L48)

<a id="row-4daba4786bfd38"></a> `WmmaTensorOp`（CUTLASS 2.x Kernels），要求目标 `75+`；工具包版 `11.4+`；数据类型 `s8 * s8 + s32 => {s32, s8}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 49 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L49)

<a id="row-45b6f32757e503"></a> `WmmaTensorOp`（CUTLASS 2.x Kernels），要求目标 `75+`；工具包版 `11.4+`；数据类型 `s4 * s4 + s32 => {s32, s4}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L50)

<a id="row-68411d324a7fd3"></a> `WmmaTensorOp`（CUTLASS 2.x Kernels），要求目标 `75+`；工具包版 `11.4+`；数据类型 `b1 ^ b1 + s32 => {s32, b1}`；上游测试名 `example`。 [固定手册第 51 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L51)

<a id="row-d8ebd4847f622a"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `70+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f16 => f16`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 52 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L52)

<a id="row-82aa6ec0458bec"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `70+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f32 => {f16, f32}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 53 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L53)

<a id="row-e631de8a8e3f67"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `75+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f16 => f16`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L54)

<a id="row-092c63a27655cf"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `75+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f32 => {f16, f32}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 55 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L55)

<a id="row-64cf32e0df0ed4"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `75+`；工具包版 `11.4+`；数据类型 `s8 * s8 + s32 => {s32, s8}`；上游测试名 `example`。 [固定手册第 56 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L56)

<a id="row-a561d84971375a"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `75+`；工具包版 `11.4+`；数据类型 `s4 * s4 + s32 => {s32, s4}`；上游测试名 `example`。 [固定手册第 57 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L57)

<a id="row-c428b523a0da83"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `75+`；工具包版 `11.4+`；数据类型 `b1 ^ b1 + s32 => {s32, b1}`；上游测试名 `example`。 [固定手册第 58 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L58)

<a id="row-e8c95e0649a78e"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f16 => f16`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 59 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L59)

<a id="row-de33a67e574cf0"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f32 => {f16, f32}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 60 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L60)

<a id="row-60ea89ccb58e33"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `bf16 * bf16 + f32 => {bf16, f32}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L61)

<a id="row-d24c45d070f4cb"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `tf32 * tf32 + f32 => f32`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L62)

<a id="row-f3e8b23382c78c"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `s8 * s8 + s32 => {s32, s8}`；上游测试名 `example`。 [固定手册第 63 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L63)

<a id="row-53283a23f7d150"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `s4 * s4 + s32 => {s32, s4}`；上游测试名 `example`。 [固定手册第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L64)

<a id="row-e15530dd643eee"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `b1 ^ b1 + s32 => {s32, b1}`；上游测试名 `example`。 [固定手册第 65 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L65)

<a id="row-31d6e1715b106c"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `f64 * f64 + f64 => f64`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 66 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L66)

<a id="row-ffc12e8b5f46c8"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `cf32 * cf32 + cf32 => cf32`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L67)

<a id="row-5786755a9b6fd1"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `cf64 * cf64 + cf64 => cf64`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example, Gaussian 3m`。 [固定手册第 68 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L68)

<a id="row-8741287d385e55"></a> `SpTensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f32 => {f16, f32}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 69 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L69)

<a id="row-bba9efd6b9521c"></a> `SpTensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `bf16 * bf16 + f32 => {bf16, f32}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 70 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L70)

<a id="row-9465456db4884c"></a> `SpTensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `tf32 * tf32 + f32 => f32`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L71)

<a id="row-76493c6a8d7a6f"></a> `SpTensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `s8 * s8 + s32 => {s8, s32}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L72)

<a id="row-359c9d54d04501"></a> `SpTensorOp`（CUTLASS 2.x Kernels），要求目标 `80+`；工具包版 `11.4+`；数据类型 `s4 * s4 + s32 => {s4, s32}`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L73)

<a id="row-4fb57ca7c12f07"></a> `TensorOp`（CUTLASS 2.x Kernels），要求目标 `90+`；工具包版 `11.8+`；数据类型 `f64 * f64 + f64 => f64`；存储布局 `{N,T} x {N,T} => {N,T}`；上游测试名 `example`。 [固定手册第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L74)

<a id="row-7c11405d4a2253"></a> `Simt`（Device-level Implicit GEMM convolution），要求目标 `50+`；工具包版 `11.4+`；数据类型 `f32 * f32 + f32 => f32`；存储布局 `NHWC`；上游测试名 `example`。 [固定手册第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L85)

<a id="row-d34da06c3ca5f4"></a> `Simt`（Device-level Implicit GEMM convolution），要求目标 `50+`；工具包版 `11.4+`；数据类型 `cf32 * cf32 + cf32 => cf32`；存储布局 `NHWC`；上游测试名 `example`。 [固定手册第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L86)

<a id="row-205486d7de5a27"></a> `TensorOp`（Device-level Implicit GEMM convolution），要求目标 `70+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f32 => {f16, f32}`；存储布局 `NHWC`；上游测试名 `example`。 [固定手册第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L87)

<a id="row-5afe3e2baf08f9"></a> `TensorOp`（Device-level Implicit GEMM convolution），要求目标 `75+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f32 => {f16, f32}`；存储布局 `NHWC`；上游测试名 `example`。 [固定手册第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L88)

<a id="row-074f9a9d067857"></a> `TensorOp`（Device-level Implicit GEMM convolution），要求目标 `75+`；工具包版 `11.4+`；数据类型 `s8 * s8 + s32 => {s32, s8}`；存储布局 `NHWC, NCxHWx`；上游测试名 `example, ncxhwx`。 [固定手册第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L89)

<a id="row-25d595962defdc"></a> `TensorOp`（Device-level Implicit GEMM convolution），要求目标 `75+`；工具包版 `11.4+`；数据类型 `s4 * s4 + s32 => {s32, s4}`；存储布局 `NHWC, NCxHWx`；上游测试名 `example, ncxhwx`。 [固定手册第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L90)

<a id="row-1691e64e75f009"></a> `Simt`（Device-level Implicit GEMM convolution），要求目标 `80+`；工具包版 `11.4+`；数据类型 `f32 * f32 + f32 => f32`；存储布局 `NHWC`；上游测试名 `example`。 [固定手册第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L91)

<a id="row-a52db658931129"></a> `Simt`（Device-level Implicit GEMM convolution），要求目标 `80+`；工具包版 `11.4+`；数据类型 `cf32 * cf32 + cf32 => cf32`；存储布局 `NHWC`；上游测试名 `example`。 [固定手册第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L92)

<a id="row-537280d2a33b7b"></a> `TensorOp`（Device-level Implicit GEMM convolution），要求目标 `80+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f32 => {f16, f32}`；存储布局 `NHWC`；上游测试名 `example`。 [固定手册第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L93)

<a id="row-e01bef2fc5a260"></a> `TensorOp`（Device-level Implicit GEMM convolution），要求目标 `80+`；工具包版 `11.4+`；数据类型 `f16 * f16 + f16 => f16`；存储布局 `NHWC`；上游测试名 `example`。 [固定手册第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L94)

<a id="row-c366da50b5730b"></a> `TensorOp`（Device-level Implicit GEMM convolution），要求目标 `80+`；工具包版 `11.4+`；数据类型 `tf32 * tf32 + f32 => f32`；存储布局 `NHWC`；上游测试名 `example`。 [固定手册第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L95)

<a id="row-409e5d6ce0a54f"></a> `TensorOp`（Device-level Implicit GEMM convolution），要求目标 `80+`；工具包版 `11.4+`；数据类型 `s8 * s8 + s32 => {s32, s8}`；存储布局 `NHWC, NCxHWx`；上游测试名 `example, ncxhwx`。 [固定手册第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L96)

<a id="row-4f735f9a555079"></a> `TensorOp`（Device-level Implicit GEMM convolution），要求目标 `80+`；工具包版 `11.4+`；数据类型 `s4 * s4 + s32 => {s32, s4}`；存储布局 `NHWC, NCxHWx`；上游测试名 `example, ncxhwx`。 [固定手册第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L97)

<a id="row-df48d11e821eb3"></a> `TensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `8-by-8-by-4`；warp 形状 `32x32x4, 32x64x4, 64x32x4, 64x64x4`。 [固定手册第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L107)

<a id="row-58519949240071"></a> `TensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `16-by-8-by-8`；warp 形状 `32x32x8, 32x64x8, 64x32x8, 64x64x8`。 [固定手册第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L108)

<a id="row-c18af7e3853752"></a> `TensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `16-by-8-by-16`；warp 形状 `32x32x16, 32x64x16, 64x32x16, 64x64x16`。 [固定手册第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L109)

<a id="row-5ecbf320915e6d"></a> `TensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `8-by-8-by-16`；warp 形状 `32x32x16, 32x64x16, 64x32x16, 64x64x16`。 [固定手册第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L110)

<a id="row-32321c954aeb87"></a> `TensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `8-by-8-by-32`；warp 形状 `32x32x32, 32x64x32, 64x32x32, 64x64x32`。 [固定手册第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L111)

<a id="row-37519612a4b6e4"></a> `TensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `16-by-8-by-32`；warp 形状 `32x32x32, 32x64x32, 64x32x32, 64x64x32`。 [固定手册第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L112)

<a id="row-32304ca3eaf825"></a> `TensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `16-by-8-by-64`；warp 形状 `32x32x64, 32x64x64, 64x32x64, 64x64x64`。 [固定手册第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L113)

<a id="row-57d37e3ec39045"></a> `TensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `8-by-8-by-128`；warp 形状 `32x32x128, 32x64x128, 64x32x128, 64x64x128`。 [固定手册第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L114)

<a id="row-02344d1d24cf97"></a> `TensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `16-by-8-by-256`；warp 形状 `32x32x256, 32x64x256, 64x32x256, 64x64x256`。 [固定手册第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L115)

<a id="row-b8a02496ef1482"></a> `SpTensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `16-by-8-by-16`；warp 形状 `64x64x16, 64x32x16, 32x64x16, 32x32x16`。 [固定手册第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L116)

<a id="row-53e97ce0aacb36"></a> `SpTensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `16-by-8-by-32`；warp 形状 `64x64x32, 64x32x32, 32x64x32, 32x32x32`。 [固定手册第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L117)

<a id="row-891a3bb6c1e8fc"></a> `SpTensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `16-by-8-by-64`；warp 形状 `64x64x64, 64x32x64, 32x64x64, 32x32x64`。 [固定手册第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L118)

<a id="row-2e1f70db1a12e0"></a> `SpTensorOp`（Warp-level Matrix Multiply with Tensor Cores），指令形状 `16-by-8-by-128`；warp 形状 `64x64x128, 64x32x128, 32x64x128, 32x32x128`。 [固定手册第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L119)

<a id="row-82396a23c56e41"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorVoltaTensorOpCongruous<16>`。 [固定手册第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L131)

<a id="row-29cdfb7550bce6"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `RowMajor`；共享布局 `RowMajorVoltaTensorOpCrosswise<16>`。 [固定手册第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L132)

<a id="row-2cfe36cac0f6ea"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorVoltaTensorOpCrosswise<16>`。 [固定手册第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L133)

<a id="row-09560fb7c3bd80"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `RowMajor`；共享布局 `RowMajorVoltaTensorOpCongruous<16>`。 [固定手册第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L134)

<a id="row-f76db9fd94f775"></a> `C`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `RowMajor`；共享布局 `RowMajor`。 [固定手册第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L135)

<a id="row-3339c26fd6ece1"></a> `C`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `float`；全局布局 `RowMajor`；共享布局 `RowMajor`。 [固定手册第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L136)

<a id="row-562c3856e1a3fe"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCongruous<16>`。 [固定手册第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L142)

<a id="row-06b417df4b415b"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<16>`。 [固定手册第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L143)

<a id="row-a38ebec687e398"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCrosswise<16>`。 [固定手册第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L144)

<a id="row-74cadebc87ca6f"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCongruous<16>`。 [固定手册第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L145)

<a id="row-01967ac2b8cba0"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `tfloat32_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCongruous<32>`。 [固定手册第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L153)

<a id="row-d90875853280b8"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `tfloat32_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<32>`。 [固定手册第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L154)

<a id="row-26aa1de6ddf3ce"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `tfloat32_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCrosswise<32>`。 [固定手册第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L155)

<a id="row-663a30b1ee32b4"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `tfloat32_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCongruous<32>`。 [固定手册第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L156)

<a id="row-e49e11f9022747"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t, bfloat16_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCongruous<16>`。 [固定手册第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L164)

<a id="row-af24b72ad639ea"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t, bfloat16_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<16>`。 [固定手册第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L165)

<a id="row-b366d0ddabf773"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t, bfloat16_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCrosswise<16>`。 [固定手册第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L166)

<a id="row-ecdba12b06e60c"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t, bfloat16_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCongruous<16>`。 [固定手册第 167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L167)

<a id="row-408c871939d1cf"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `double`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCongruous<64>`。 [固定手册第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L175)

<a id="row-92e8bc49a07bd4"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `double`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<64>`。 [固定手册第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L176)

<a id="row-d66abd8d39770b"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `double`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCrosswise<64>`。 [固定手册第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L177)

<a id="row-ec0b3d7d5c0525"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `double`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCongruous<64>`。 [固定手册第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L178)

<a id="row-25ec7e84fa8c22"></a> `C`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `double`；全局布局 `RowMajor`；共享布局 `RowMajor`。 [固定手册第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L179)

<a id="row-8bc01af4943a98"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `int8_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<8>`。 [固定手册第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L185)

<a id="row-dad1b974a556e6"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `int8_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCongruous<8>`。 [固定手册第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L186)

<a id="row-6e1ad16497f220"></a> `C`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `int32_t`；全局布局 `RowMajor`；共享布局 `RowMajor`。 [固定手册第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L187)

<a id="row-5d0b0456041433"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `int4b_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<4>`。 [固定手册第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L201)

<a id="row-2642c9782185f0"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `int4b_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCongruous<4>`。 [固定手册第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L202)

<a id="row-233a9f501121f8"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `bin1_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<4>`。 [固定手册第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L217)

<a id="row-bd857d4b9ed6d8"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `bin1_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCongruous<4>`。 [固定手册第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L218)

<a id="row-3758c3977b6b7e"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `tfloat32_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<32, 32>`。 [固定手册第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L226)

<a id="row-9a1fb5575477ca"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `tfloat32_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCrosswise<32, 32>`。 [固定手册第 227 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L227)

<a id="row-7d55be636d77b1"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<16, 64>`。 [固定手册第 234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L234)

<a id="row-209652bd28ddfe"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `half_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCrosswise<16, 64>`。 [固定手册第 235 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L235)

<a id="row-531db7b33d9d20"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `int8_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<8, 128>`。 [固定手册第 242 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L242)

<a id="row-f811c35f406873"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `int8_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCrosswise<8, 128>`。 [固定手册第 243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L243)

<a id="row-e232f0d3ae0487"></a> `A`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `int4b_t`；全局布局 `RowMajor`；共享布局 `RowMajorTensorOpCrosswise<4, 256>`。 [固定手册第 250 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L250)

<a id="row-de911e42c7f168"></a> `B`（Warp-level Matrix Multiply with Tensor Cores），元素类型 `int4b_t`；全局布局 `ColumnMajor`；共享布局 `ColumnMajorTensorOpCrosswise<4, 256>`。 [固定手册第 251 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L251)

<a id="row-41cfa913e26e98"></a> `WmmaTensorOp`（Warp-level Matrix Multiply with CUDA WMMA API），指令形状 `16-by-16-by-16`；warp 形状 `32x32x16, 32x64x16, 64x32x16`。 [固定手册第 262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L262)

<a id="row-5bc185312d8b80"></a> `WmmaTensorOp`（Warp-level Matrix Multiply with CUDA WMMA API），指令形状 `8-by-32-by-16`；warp 形状 `32x32x16, 32x64x16, 64x32x16`。 [固定手册第 263 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L263)

<a id="row-f23648c39c63b7"></a> `WmmaTensorOp`（Warp-level Matrix Multiply with CUDA WMMA API），指令形状 `32-by-8-by-16`；warp 形状 `32x32x16, 32x64x16, 64x32x16`。 [固定手册第 264 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L264)

<a id="row-b65234c2bf552a"></a> `WmmaTensorOp`（Warp-level Matrix Multiply with CUDA WMMA API），指令形状 `8-by-8-by-32`；warp 形状 `32x32x32, 32x64x32, 64x32x32, 64x64x32`。 [固定手册第 265 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L265)

<a id="row-692a918926cca9"></a> `WmmaTensorOp`（Warp-level Matrix Multiply with CUDA WMMA API），指令形状 `8-by-8-by-128`；warp 形状 `32x32x128, 32x64x128, 64x32x128, 64x64x128`。 [固定手册第 266 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L266)

<a id="row-0f897543c057cf"></a> `A`（Warp-level Matrix Multiply with CUDA WMMA API），全局布局 `RowMajor, ColumnMajor`；共享布局 `RowMajor, ColumnMajor`。 [固定手册第 276 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L276)

<a id="row-8988ed5fa02381"></a> `B`（Warp-level Matrix Multiply with CUDA WMMA API），全局布局 `RowMajor, ColumnMajor`；共享布局 `RowMajor, ColumnMajor`。 [固定手册第 277 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L277)

<a id="row-47091c3a600890"></a> `C`（Warp-level Matrix Multiply with CUDA WMMA API），全局布局 `RowMajor, ColumnMajor`；共享布局 `RowMajor, ColumnMajor`。 [固定手册第 278 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L278)

[返回CUTLASS 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
