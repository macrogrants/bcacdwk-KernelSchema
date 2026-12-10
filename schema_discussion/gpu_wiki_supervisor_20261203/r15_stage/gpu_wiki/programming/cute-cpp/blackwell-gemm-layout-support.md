# Blackwell GEMM · 按乘数表示和布局选择对齐

先选稠密或稀疏、是否使用 scale，再选 A、B 的准确类型。下文 A×B 只压缩经原逐行验证的完整矩形；两组参数是有序的。A 或 B 为窄格式时，其 N-major、K-major 的对齐要求可不同，单位是元素而非字节。选出 kind 与布局后，再进入 [按同一输入找 MMA tile](blackwell-mainloop-tiles.md)。

## 常规 MMA：输入与对齐

| 实际出现的 A × B 类型组合 | 稠密性 | A/B 布局 | A / B 元素对齐 | kind | 原版本 |
|---|---|---|---|---|---|
| <a id="alignment-8b8fa61d8dbb"></a>{int8_t} × {int8_t}；{uint8_t} × {uint8_t} | Dense | TN, NN, NT, TT | 16 / 16 | `i8` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L82) 等 3 个定版正文 |
| <a id="alignment-5acfc0aa04fb"></a>{tfloat32_t} × {tfloat32_t} | Dense | TN, NN, NT, TT | 4 / 4 | `tf32` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L79) 等 3 个定版正文 |
| <a id="alignment-8e37b9421206"></a>{bfloat16_t} × {bfloat16_t}；{half_t} × {half_t} | Dense | TN, NN, NT, TT | 8 / 8 | `f16` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L80) 等 3 个定版正文 |
| <a id="alignment-7b8ca5a34971"></a>{int8_t} × {int8_t}；{uint8_t} × {uint8_t} | Sparse | TN, NN, NT, TT | 16 (N) / 32 (T) / 16 | `i8` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L87) 等 3 个定版正文 |
| <a id="alignment-1cc089156580"></a>{tfloat32_t} × {tfloat32_t} | Sparse | TN, NN, NT, TT | 4  (N) / 8 (T) / 4 | `tf32` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L84) 等 3 个定版正文 |
| <a id="alignment-050c0e78e192"></a>{bfloat16_t} × {bfloat16_t}；{half_t} × {half_t} | Sparse | TN, NN, NT, TT | 8  (N) / 16 (T) / 8 | `f16` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L85) 等 3 个定版正文 |

## 不带 block scale 的窄精度 MMA：输入与对齐

| 实际出现的 A × B 类型组合 | 稠密性 | A/B 布局 | A / B 元素对齐 | kind | 原版本 |
|---|---|---|---|---|---|
| <a id="alignment-293b1d8afbd4"></a>{float4_t, float6_t} × {float4_t, float6_t} | Dense | TN, NN, NT, TT | 128 / 128 | `f8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L101) 等 3 个定版正文 |
| <a id="alignment-720c4e81c2ac"></a>{float4_t, float6_t} × {float8_t} | Dense | TN, NN, NT, TT | 128 / 16 | `f8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L104) 等 3 个定版正文 |
| <a id="alignment-686f4cdf01cf"></a>{float8_t} × {float4_t, float6_t} | Dense | TN, NN, NT, TT | 16 / 128 | `f8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L105) 等 3 个定版正文 |
| <a id="alignment-d3871f4cae7a"></a>{float8_t} × {float8_t} | Dense | TN, NN, NT, TT | 16 / 16 | `f8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L109) 等 3 个定版正文 |
| <a id="alignment-5a40e410495c"></a>{float4_t, float6_t} × {float4_t, float6_t} | Sparse | TN, NN, NT, TT | 128 (N) / 256 (T) / 128 | `f8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L110) 等 3 个定版正文 |
| <a id="alignment-e9b99c1125df"></a>{float4_t, float6_t} × {float8_t} | Sparse | TN, NN, NT, TT | 128 (N) / 256 (T) / 16 | `f8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L113) 等 3 个定版正文 |
| <a id="alignment-97d44e84c9c5"></a>{float8_t} × {float4_t, float6_t} | Sparse | TN, NN, NT, TT | 16  (N) / 32  (T) / 128 | `f8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L114) 等 3 个定版正文 |
| <a id="alignment-f54830078c17"></a>{float8_t} × {float8_t} | Sparse | TN, NN, NT, TT | 16  (N) / 32  (T) / 16 | `f8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L118) 等 3 个定版正文 |

## 带 block scale 的窄精度 MMA：输入与对齐

| 实际出现的 A × B 类型组合 | 稠密性 | A/B 布局 | A / B 元素对齐 | kind | 原版本 |
|---|---|---|---|---|---|
| <a id="alignment-94590d6ed3ce"></a>{mx_float4_t} × {mx_float4_t} | Dense | TN | 32 / 32 | `mxf4, mxf4nvf4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L125) 等 3 个定版正文 |
| <a id="alignment-e67ca706c2f7"></a>{nv_float4_t} × {nv_float4_t} | Dense | TN | 32 / 32 | `mxf4nvf4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L124) 等 3 个定版正文 |
| <a id="alignment-5c74e7ec0856"></a>{mx_float4_t, mx_float6_t} × {mx_float4_t, mx_float6_t} | Dense | TN, NN, NT, TT | 128 / 128 | `mxf8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L126) 等 3 个定版正文 |
| <a id="alignment-6f93bc139539"></a>{mx_float4_t, mx_float6_t} × {mx_float8_t} | Dense | TN, NN, NT, TT | 128 / 16 | `mxf8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L129) 等 3 个定版正文 |
| <a id="alignment-990fa96a17f2"></a>{mx_float8_t} × {mx_float4_t, mx_float6_t} | Dense | TN, NN, NT, TT | 16 / 128 | `mxf8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L130) 等 3 个定版正文 |
| <a id="alignment-4e1cd4ff9d01"></a>{mx_float8_t} × {mx_float8_t} | Dense | TN, NN, NT, TT | 16 / 16 | `mxf8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L134) 等 3 个定版正文 |
| <a id="alignment-0c1fd676c877"></a>{mx_float4_t} × {mx_float4_t} | Sparse | TN | 32  (N) / 64  (T) / 32 | `mxf4, mxf4nvf4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L136) 等 3 个定版正文 |
| <a id="alignment-6aa513a5f804"></a>{nv_float4_t} × {nv_float4_t} | Sparse | TN | 32  (N) / 64  (T) / 32 | `mxf4nvf4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L135) 等 3 个定版正文 |
| <a id="alignment-a7f043bf6784"></a>{mx_float4_t, mx_float6_t} × {mx_float4_t, mx_float6_t} | Sparse | TN, NN, NT, TT | 128 (N) / 256 (T) / 128 | `mxf8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L137) 等 3 个定版正文 |
| <a id="alignment-2e633db8902a"></a>{mx_float4_t, mx_float6_t} × {mx_float8_t} | Sparse | TN, NN, NT, TT | 128 (N) / 256 (T) / 16 | `mxf8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L140) 等 3 个定版正文 |
| <a id="alignment-248293af1178"></a>{mx_float8_t} × {mx_float4_t, mx_float6_t} | Sparse | TN, NN, NT, TT | 16  (N) / 32  (T) / 128 | `mxf8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L141) 等 3 个定版正文 |
| <a id="alignment-1c0050de7f20"></a>{mx_float8_t} × {mx_float8_t} | Sparse | TN, NN, NT, TT | 16  (N) / 32  (T) / 16 | `mxf8f6f4` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L145) 等 3 个定版正文 |

[返回Blackwell GEMM 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)

## 选 payload 时先数逻辑位宽

有符号格式的总位数包含符号位；unsigned scale 和运行时选择的类型有独立意义。数据位宽与 scale 元数据、函数对齐和物理访存分开计。

| 原类型 | 指数位 | 尾数位 | 有符号 | 总位数 | 来源 |
|---|---|---|---|---|---|
| <a id="format-float-e4m3-t"></a>`float_e4m3_t` | 4 | 3 | Yes | 8 | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L45-L47) |
| <a id="format-float-e5m2-t"></a>`float_e5m2_t` | 5 | 2 | Yes | 8 | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L45-L48) |
| <a id="format-float-e2m3-t"></a>`float_e2m3_t` | 2 | 3 | Yes | 6 | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L45-L49) |
| <a id="format-float-e3m2-t"></a>`float_e3m2_t` | 3 | 2 | Yes | 6 | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L45-L50) |
| <a id="format-float-e2m1-t"></a>`float_e2m1_t` | 2 | 1 | Yes | 4 | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L45-L51) |
| <a id="format-float-ue8m0-t-1"></a>`float_ue8m0_t[^1]` | 8 | 0 | No | 8 | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L45-L52) |
| <a id="format-float-ue4m3-t-1"></a>`float_ue4m3_t[^1]` | 4 | 3 | No | 8 | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L45-L53) |
| <a id="format-mx-float8-t-any-f8type"></a>`mx_float8_t\<Any F8type\>` | — | — | — | — | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L60-L62) |
| <a id="format-mx-float6-t-any-f6type"></a>`mx_float6_t\<Any F6Type\>` | — | — | — | — | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L60-L63) |
| <a id="format-mx-float4-t"></a>`mx_float4_t` | — | — | — | — | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L60-L64) |
| <a id="format-nv-float4-t"></a>`nv_float4_t` | — | — | — | — | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L60-L65) |

## Blackwell SM100 GEMMs 的相对 Tensor Core 口径

倍率保留原比较对象及累加精度；不能把 Hopper、Ada 或另一种格式的分母移作本机 kernel 的 wall-time 速度比。

| 指令族 | 原相对基线 | 该行输入或布局 | 原表 |
|---|---|---|---|
| <a id="relative-8155a95c"></a>`tcgen05.mma(.sp).cta_group::[1&#124;2].kind::tf32` | `2x Hopper Tf32 Tensor Core` | A={tf32}, B={tf32}, TN, NT, TT, NN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L12-L14) |
| <a id="relative-90e93249"></a>`tcgen05.mma(.sp).cta_group::[1&#124;2].kind::f16` | `2x Hopper Fp16 Tensor Core` | A={f16}, B={f16}, A={bf16}, B={bf16}, TN, NT, TT, NN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L12-L15) |
| <a id="relative-2d845b71"></a>`tcgen05.mma(.sp).cta_group::[1&#124;2].kind::i8` | `2x Hopper I8 Tensor Core` | A={i8}, B={i8}, A={u8}, B={u8}, TN, NT, TT, NN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L12-L16) |
| <a id="relative-5efc885b"></a>`tcgen05.mma(.sp).cta_group::[1&#124;2].kind::f8f6f4` | `2x Hopper Fp8 Tensor Core` | A={f4,f6,f8}, B={f4,f6,f8}, TN, NT, TT, NN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L12-L17) |
| <a id="relative-d447f9b6"></a>`tcgen05.mma(.sp).cta_group::[1&#124;2].kind::mxf8f6f4.block_scale` | `2x Hopper Fp8 Tensor Core` | TN, NT, TT, NN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L12-L18) |
| <a id="relative-a3c1ca36"></a>`tcgen05.mma(.sp).cta_group::[1&#124;2].kind::mxf4.block_scale` | `4x Hopper Fp8 Tensor Core` | A={mxf4}, B={mxf4}, TN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L12-L19) |
| <a id="relative-59493121"></a>`tcgen05.mma(.sp).cta_group::[1&#124;2].kind::mxf4nvf4.block_scale.scale_vec_size::[2X&#124;4X]` | `4x Hopper Fp8 Tensor Core` | A={mxf4}, B={mxf4}, A={nvf4}, B={nvf4}, TN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L12-L20) |

## Blackwell SM120 GEMMs 的相对 Tensor Core 口径

倍率保留原比较对象及累加精度；不能把 Hopper、Ada 或另一种格式的分母移作本机 kernel 的 wall-time 速度比。

| 指令族 | 原相对基线 | 该行输入或布局 | 原表 |
|---|---|---|---|
| <a id="relative-1ae6c5f0"></a>`mma.sync.aligned.kind::f8f6f4` | `1x Ada Fp8 Tensor Core(2x for FP32 accumulator)` | A={f4,f6,f8}, B={f4,f6,f8}, TN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L661-L663) |
| <a id="relative-a8b1b2bd"></a>`mma.sync.aligned.kind::mxf8f6f4.block_scale` | `1x Ada Fp8 Tensor Core(2x for FP32 accumulator)` | A={mxf4,mxf6,mxf8}, B={mxf4,mxf6,mxf8}, TN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L661-L664) |
| <a id="relative-370639d5"></a>`mma.sync.aligned.kind::mxf4.block_scale` | `2x Ada Fp8 Tensor Core(4x for FP32 accumulator)` | A={mxf4}, B={mxf4}, TN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L661-L665) |
| <a id="relative-25c8b8de"></a>`mma.sync.aligned.kind::mxf4nvf4.block_scale.scale_vec::[2X&#124;4X]` | `2x Ada Fp8 Tensor Core(4x for FP32 accumulator)` | A={mxf4}, B={mxf4}, A={nvf4}, B={nvf4}, TN | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L661-L666) |
