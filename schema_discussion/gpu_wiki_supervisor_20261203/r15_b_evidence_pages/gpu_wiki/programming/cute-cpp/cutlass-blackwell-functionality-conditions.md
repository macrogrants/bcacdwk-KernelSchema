# CUTLASS · blackwell_functionality 的版本化配置

同名参数存在于多版手册。下面每项按该版的表头、配置、布局、数据类型或层级解释。相对 Hopper 的倍率限于作者原定义，不作为某个 B300 kernel 的实测速率。

<a id="row-725240832aca4a"></a> `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::tf32`（Blackwell SM100 GEMMs），条件 `MMA with A={tf32} x B={tf32} TN, NT, TT, NN layouts`；手册的相对吞吐口径 `2x Hopper Tf32 Tensor Core`。 [固定手册第 14 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L14)

<a id="row-b5e86fa9c2e7bb"></a> `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::f16`（Blackwell SM100 GEMMs），条件 `MMA with A={f16} x B={f16} or A={bf16} x B={bf16}  TN, NT, TT, NN layouts`；手册的相对吞吐口径 `2x Hopper Fp16 Tensor Core`。 [固定手册第 15 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L15)

<a id="row-6ab5d6cbd518fb"></a> `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::i8`（Blackwell SM100 GEMMs），条件 `MMA with A={i8} x B={i8} or A={u8} x B={u8}  TN, NT, TT, NN layouts`；手册的相对吞吐口径 `2x Hopper I8 Tensor Core`。 [固定手册第 16 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L16)

<a id="row-39bb5cf157c80c"></a> `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::f8f6f4`（Blackwell SM100 GEMMs），条件 `Mixed precision MMA with A={f4,f6,f8} x B={f4,f6,f8} TN, NT, TT, NN layouts`；手册的相对吞吐口径 `2x Hopper Fp8 Tensor Core`。 [固定手册第 17 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L17)

<a id="row-3991306c0a6940"></a> `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::mxf8f6f4.block_scale`（Blackwell SM100 GEMMs），条件 `MMA, TN, NT, TT, NN`；手册的相对吞吐口径 `2x Hopper Fp8 Tensor Core`。 [固定手册第 18 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L18)

<a id="row-d0384d64dd1811"></a> `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::mxf4.block_scale`（Blackwell SM100 GEMMs），条件 `Block scaled MMA with A={mxf4} x B={mxf4} with TN layouts`；手册的相对吞吐口径 `4x Hopper Fp8 Tensor Core`。 [固定手册第 19 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L19)

<a id="row-5e7992da4a057e"></a> `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::mxf4nvf4.block_scale.scale_vec_size::[2X&#124;4X]`（Blackwell SM100 GEMMs），条件 `Block scaled MMA with A={mxf4} x B={mxf4} or A={nvf4} x B={nvf4} with TN layouts`；手册的相对吞吐口径 `4x Hopper Fp8 Tensor Core`。 [固定手册第 20 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L20)

<a id="row-a1ddf2e8f5ae94"></a> `float_e4m3_t`（Blackwell Narrow Precision Data Types），Bit Size `8`；Exponent Bits `4`；Mantissa Bits `3`；Signed `Yes`。 [固定手册第 47 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L47)

<a id="row-bdec32d09f5577"></a> `float_e5m2_t`（Blackwell Narrow Precision Data Types），Bit Size `8`；Exponent Bits `5`；Mantissa Bits `2`；Signed `Yes`。 [固定手册第 48 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L48)

<a id="row-f9e13a83b1047b"></a> `float_e2m3_t`（Blackwell Narrow Precision Data Types），Bit Size `6`；Exponent Bits `2`；Mantissa Bits `3`；Signed `Yes`。 [固定手册第 49 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L49)

<a id="row-3f77f0c819ef12"></a> `float_e3m2_t`（Blackwell Narrow Precision Data Types），Bit Size `6`；Exponent Bits `3`；Mantissa Bits `2`；Signed `Yes`。 [固定手册第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L50)

<a id="row-11c5f7cea87879"></a> `float_e2m1_t`（Blackwell Narrow Precision Data Types），Bit Size `4`；Exponent Bits `2`；Mantissa Bits `1`；Signed `Yes`。 [固定手册第 51 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L51)

<a id="row-3a9b9333d8b0ab"></a> `float_ue8m0_t[^1]`（Blackwell Narrow Precision Data Types），Bit Size `8`；Exponent Bits `8`；Mantissa Bits `0`；Signed `No`。 [固定手册第 52 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L52)

<a id="row-31673d38c8444e"></a> `float_ue4m3_t[^1]`（Blackwell Narrow Precision Data Types），Bit Size `8`；Exponent Bits `4`；Mantissa Bits `3`；Signed `No`。 [固定手册第 53 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L53)

<a id="row-648dac27a37d73"></a> `mx_float8_t\<Any F8type\>`（Blackwell Narrow Precision Data Types），OCP Compliant `Yes`；SF Vector Size (Dense) `32`；SF Vector Size (Sparse) `64`；Scale Factor Type `float_ue8m0_t`。 [固定手册第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L62)

<a id="row-e33e8608b22331"></a> `mx_float6_t\<Any F6Type\>`（Blackwell Narrow Precision Data Types），OCP Compliant `Yes`；SF Vector Size (Dense) `32`；SF Vector Size (Sparse) `64`；Scale Factor Type `float_ue8m0_t`。 [固定手册第 63 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L63)

<a id="row-e1f550acae38c0"></a> `mx_float4_t`（Blackwell Narrow Precision Data Types），OCP Compliant `Yes`；SF Vector Size (Dense) `32`；SF Vector Size (Sparse) `64`；Scale Factor Type `float_ue8m0_t`。 [固定手册第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L64)

<a id="row-3ba95681597c95"></a> `nv_float4_t`（Blackwell Narrow Precision Data Types），OCP Compliant `No`；SF Vector Size (Dense) `16`；SF Vector Size (Sparse) `32`；Scale Factor Type `float_ue4m3_t`。 [固定手册第 65 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L65)

<a id="row-f6897de8152c4f"></a> `1`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 4 / 4；字节数还取决于元素位宽；A 元素 `tfloat32_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `tfloat32_t`；稠密性 `Dense`；MMA kind `tf32`。 [固定手册第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L79)

<a id="row-c2ae2d599d8bfa"></a> `2`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 8 / 8；字节数还取决于元素位宽；A 元素 `half_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `half_t`；稠密性 `Dense`；MMA kind `f16`；上游测试名 `Unit tests`。 [固定手册第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L80)

<a id="row-22d97a90a100cd"></a> `3`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 8 / 8；字节数还取决于元素位宽；A 元素 `bfloat16_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `bfloat16_t`；稠密性 `Dense`；MMA kind `f16`；上游测试名 `Similar to half_t unit tests`。 [固定手册第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L81)

<a id="row-daf01e25463822"></a> `4`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 / 16；字节数还取决于元素位宽；A 元素 `int8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `int8_t`；稠密性 `Dense`；MMA kind `i8`；上游测试名 `Unit tests`。 [固定手册第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L82)

<a id="row-5c68d5222757c3"></a> `5`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 / 16；字节数还取决于元素位宽；A 元素 `uint8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `uint8_t`；稠密性 `Dense`；MMA kind `i8`；上游测试名 `Similar to int8_t unit tests`。 [固定手册第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L83)

<a id="row-0669f369676d45"></a> `6`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 4  (N) / 8 (T) / 4；字节数还取决于元素位宽；A 元素 `tfloat32_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `tfloat32_t`；稠密性 `Sparse`；MMA kind `tf32`；上游测试名 `Unit tests`。 [固定手册第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L84)

<a id="row-2c720d3232a58e"></a> `7`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 8  (N) / 16 (T) / 8；字节数还取决于元素位宽；A 元素 `half_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `half_t`；稠密性 `Sparse`；MMA kind `f16`；上游测试名 `Unit tests`。 [固定手册第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L85)

<a id="row-3ac2b6368095b2"></a> `8`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 8  (N) / 16 (T) / 8；字节数还取决于元素位宽；A 元素 `bfloat16_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `bfloat16_t`；稠密性 `Sparse`；MMA kind `f16`；上游测试名 `Similar to half_t unit tests`。 [固定手册第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L86)

<a id="row-0bb20ad57568f2"></a> `9`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 (N) / 32 (T) / 16；字节数还取决于元素位宽；A 元素 `int8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `int8_t`；稠密性 `Sparse`；MMA kind `i8`；上游测试名 `Unit tests`。 [固定手册第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L87)

<a id="row-34fea3348c0996"></a> `10`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 (N) / 32 (T) / 16；字节数还取决于元素位宽；A 元素 `uint8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `uint8_t`；稠密性 `Sparse`；MMA kind `i8`；上游测试名 `Similar to int8_t unit tests`。 [固定手册第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L88)

<a id="row-3069611a2d71e3"></a> `1`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 128；字节数还取决于元素位宽；A 元素 `float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float4_t`；稠密性 `Dense`；MMA kind `f8f6f4`；上游测试名 `TN, NT, NN, TT`。 [固定手册第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L101)

<a id="row-88bc43ae479866"></a> `2`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 128；字节数还取决于元素位宽；A 元素 `float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float6_t`；稠密性 `Dense`；MMA kind `f8f6f4`；上游测试名 `TN, NT, NN, TT`。 [固定手册第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L102)

<a id="row-a7680bdfebba33"></a> `3`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 128；字节数还取决于元素位宽；A 元素 `float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float4_t`；稠密性 `Dense`；MMA kind `f8f6f4`；上游测试名 `TN, NT, NN, TT`。 [固定手册第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L103)

<a id="row-86c0b6fd3c5fd4"></a> `4`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 16；字节数还取决于元素位宽；A 元素 `float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float8_t`；稠密性 `Dense`；MMA kind `f8f6f4`；上游测试名 `TN unit tests  /  NT unit tests`。 [固定手册第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L104)

<a id="row-731fb8475cac59"></a> `5`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 / 128；字节数还取决于元素位宽；A 元素 `float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float4_t`；稠密性 `Dense`；MMA kind `f8f6f4`；上游测试名 `TN unit tests  /  NT unit tests`。 [固定手册第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L105)

<a id="row-404dd8dfe9fb1d"></a> `6`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 128；字节数还取决于元素位宽；A 元素 `float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float6_t`；稠密性 `Dense`；MMA kind `f8f6f4`；上游测试名 `TN, NT, NN, TT`。 [固定手册第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L106)

<a id="row-310109fdedc23c"></a> `7`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 16；字节数还取决于元素位宽；A 元素 `float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float8_t`；稠密性 `Dense`；MMA kind `f8f6f4`；上游测试名 `TN unit tests  /  NT unit tests`。 [固定手册第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L107)

<a id="row-83aff461dd2913"></a> `8`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 / 128；字节数还取决于元素位宽；A 元素 `float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float6_t`；稠密性 `Dense`；MMA kind `f8f6f4`；上游测试名 `TN unit tests  /  NT unit tests`。 [固定手册第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L108)

<a id="row-05f01cba7c561c"></a> `9`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 / 16；字节数还取决于元素位宽；A 元素 `float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float8_t`；稠密性 `Dense`；MMA kind `f8f6f4`；上游测试名 `Unit tests`。 [固定手册第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L109)

<a id="row-ac1574ea4179b1"></a> `10`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 128；字节数还取决于元素位宽；A 元素 `float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float4_t`；稠密性 `Sparse`；MMA kind `f8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L110)

<a id="row-72127026b0d2fb"></a> `11`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 128；字节数还取决于元素位宽；A 元素 `float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float6_t`；稠密性 `Sparse`；MMA kind `f8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L111)

<a id="row-3710aa7d43b157"></a> `12`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 128；字节数还取决于元素位宽；A 元素 `float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float4_t`；稠密性 `Sparse`；MMA kind `f8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L112)

<a id="row-482d1d2d26724d"></a> `13`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 16；字节数还取决于元素位宽；A 元素 `float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float8_t`；稠密性 `Sparse`；MMA kind `f8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L113)

<a id="row-22f35b5fdce6bd"></a> `14`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16  (N) / 32  (T) / 128；字节数还取决于元素位宽；A 元素 `float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float4_t`；稠密性 `Sparse`；MMA kind `f8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L114)

<a id="row-89ff483fa72eee"></a> `15`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 128；字节数还取决于元素位宽；A 元素 `float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float6_t`；稠密性 `Sparse`；MMA kind `f8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L115)

<a id="row-1c9a0a0ca74aba"></a> `16`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 16；字节数还取决于元素位宽；A 元素 `float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float8_t`；稠密性 `Sparse`；MMA kind `f8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L116)

<a id="row-5a3549d8f682f7"></a> `17`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16  (N) / 32  (T) / 128；字节数还取决于元素位宽；A 元素 `float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float6_t`；稠密性 `Sparse`；MMA kind `f8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L117)

<a id="row-507047046af16c"></a> `18`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16  (N) / 32  (T) / 16；字节数还取决于元素位宽；A 元素 `float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `float8_t`；稠密性 `Sparse`；MMA kind `f8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L118)

<a id="row-7ff031d7b70326"></a> `1`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 32 / 32；字节数还取决于元素位宽；A 元素 `nv_float4_t`；A/B 布局 `TN`；B 元素 `nv_float4_t`；稠密性 `Dense`；MMA kind `mxf4nvf4`；上游测试名 `TN unit tests`。 [固定手册第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L124)

<a id="row-bc8b2a253cf5a6"></a> `2`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 32 / 32；字节数还取决于元素位宽；A 元素 `mx_float4_t`；A/B 布局 `TN`；B 元素 `mx_float4_t`；稠密性 `Dense`；MMA kind `mxf4, mxf4nvf4`；上游测试名 `TN unit tests`。 [固定手册第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L125)

<a id="row-74e005950e435c"></a> `3`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 128；字节数还取决于元素位宽；A 元素 `mx_float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float4_t`；稠密性 `Dense`；MMA kind `mxf8f6f4`；上游测试名 `NT unit tests`。 [固定手册第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L126)

<a id="row-1df9496ba7c53c"></a> `4`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 128；字节数还取决于元素位宽；A 元素 `mx_float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float6_t`；稠密性 `Dense`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests / NT unit tests`。 [固定手册第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L127)

<a id="row-60dd5e185da27f"></a> `5`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 128；字节数还取决于元素位宽；A 元素 `mx_float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float4_t`；稠密性 `Dense`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests / NT unit tests`。 [固定手册第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L128)

<a id="row-5793a58e5a0dbf"></a> `6`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 16；字节数还取决于元素位宽；A 元素 `mx_float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float8_t`；稠密性 `Dense`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests / NT unit tests`。 [固定手册第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L129)

<a id="row-386f03c3859218"></a> `7`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 / 128；字节数还取决于元素位宽；A 元素 `mx_float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float4_t`；稠密性 `Dense`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests / NT unit tests`。 [固定手册第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L130)

<a id="row-cb9422b864d748"></a> `8`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 128；字节数还取决于元素位宽；A 元素 `mx_float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float6_t`；稠密性 `Dense`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests / NT unit tests`。 [固定手册第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L131)

<a id="row-9ec3178a5ac1bd"></a> `9`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 / 16；字节数还取决于元素位宽；A 元素 `mx_float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float8_t`；稠密性 `Dense`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests / NT unit tests`。 [固定手册第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L132)

<a id="row-99ae389bbee9ea"></a> `10`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 / 128；字节数还取决于元素位宽；A 元素 `mx_float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float6_t`；稠密性 `Dense`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests / NT unit tests`。 [固定手册第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L133)

<a id="row-79b9bef0788d6a"></a> `11`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16 / 16；字节数还取决于元素位宽；A 元素 `mx_float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float8_t`；稠密性 `Dense`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests / NT unit tests`。 [固定手册第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L134)

<a id="row-95a09aad58a5e0"></a> `12`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 32  (N) / 64  (T) / 32；字节数还取决于元素位宽；A 元素 `nv_float4_t`；A/B 布局 `TN`；B 元素 `nv_float4_t`；稠密性 `Sparse`；MMA kind `mxf4nvf4`；上游测试名 `TN unit tests`。 [固定手册第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L135)

<a id="row-1b668f8d4caee8"></a> `13`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 32  (N) / 64  (T) / 32；字节数还取决于元素位宽；A 元素 `mx_float4_t`；A/B 布局 `TN`；B 元素 `mx_float4_t`；稠密性 `Sparse`；MMA kind `mxf4, mxf4nvf4`；上游测试名 `TN unit tests`。 [固定手册第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L136)

<a id="row-b8a59f2a37adb1"></a> `14`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 128；字节数还取决于元素位宽；A 元素 `mx_float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float4_t`；稠密性 `Sparse`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L137)

<a id="row-c3ef0d871f8f9a"></a> `15`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 128；字节数还取决于元素位宽；A 元素 `mx_float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float6_t`；稠密性 `Sparse`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L138)

<a id="row-482421e9e9d6e4"></a> `16`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 128；字节数还取决于元素位宽；A 元素 `mx_float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float4_t`；稠密性 `Sparse`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L139)

<a id="row-8f66262b9bb7f3"></a> `17`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 16；字节数还取决于元素位宽；A 元素 `mx_float4_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float8_t`；稠密性 `Sparse`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L140)

<a id="row-ea0be6b27c471b"></a> `18`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16  (N) / 32  (T) / 128；字节数还取决于元素位宽；A 元素 `mx_float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float4_t`；稠密性 `Sparse`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L141)

<a id="row-ab80ee04c1df74"></a> `19`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 128；字节数还取决于元素位宽；A 元素 `mx_float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float6_t`；稠密性 `Sparse`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L142)

<a id="row-73d6771269cb51"></a> `20`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 128 (N) / 256 (T) / 16；字节数还取决于元素位宽；A 元素 `mx_float6_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float8_t`；稠密性 `Sparse`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L143)

<a id="row-9981e612acd335"></a> `21`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16  (N) / 32  (T) / 128；字节数还取决于元素位宽；A 元素 `mx_float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float6_t`；稠密性 `Sparse`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L144)

<a id="row-e01c21c3f84a96"></a> `22`（Layouts, Tensor Alignment Requirements to Target `tcgen05.mma` Instructions），A/B 元素对齐分别为 16  (N) / 32  (T) / 16；字节数还取决于元素位宽；A 元素 `mx_float8_t`；A/B 布局 `TN, NN, NT, TT`；B 元素 `mx_float8_t`；稠密性 `Sparse`；MMA kind `mxf8f6f4`；上游测试名 `TN unit tests`。 [固定手册第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L145)

<a id="row-2919d358c54128"></a> `Dense`（MMA tile shapes supported），MMA tile `64x64x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L155)

<a id="row-caf40a2a2dbfcc"></a> `Dense`（MMA tile shapes supported），MMA tile `64x128x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L156)

<a id="row-d55164128d001a"></a> `Dense`（MMA tile shapes supported），MMA tile `64x192x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L157)

<a id="row-182c5de3eeda88"></a> `Dense`（MMA tile shapes supported），MMA tile `64x256x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L158)

<a id="row-b1db18e797ac75"></a> `Dense`（MMA tile shapes supported），MMA tile `128x64x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L159)

<a id="row-0152e69f0da379"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L160)

<a id="row-f1e2ac5faf14ea"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L161)

<a id="row-6027737f2c54b6"></a> `Dense`（MMA tile shapes supported），MMA tile `128x256x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L162)

<a id="row-45484ba557f927"></a> `Dense`（MMA tile shapes supported），MMA tile `128x64x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L163)

<a id="row-6d81a1d243193f"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L164)

<a id="row-ed60596e3d18e1"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L165)

<a id="row-5024f20039f2a5"></a> `Dense`（MMA tile shapes supported），MMA tile `128x256x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L166)

<a id="row-d0b019581cda52"></a> `Dense`（MMA tile shapes supported），MMA tile `256x64x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L167)

<a id="row-1e9bcd94335e70"></a> `Dense`（MMA tile shapes supported），MMA tile `256x128x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L168)

<a id="row-c30db10b118b3f"></a> `Dense`（MMA tile shapes supported），MMA tile `256x192x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 169 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L169)

<a id="row-71e63e88d98dc3"></a> `Dense`（MMA tile shapes supported），MMA tile `256x256x(4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L170)

<a id="row-f7020f756bc692"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x64x(2/4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L171)

<a id="row-94430c2680351c"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x128x(2/4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L172)

<a id="row-fae8d6102e29ab"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x192x(2/4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L173)

<a id="row-529115a7449213"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x256x(2/4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L174)

<a id="row-8faf1b30f111cc"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x64x(2/4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L175)

<a id="row-940891e6cb30c1"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x(2/4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L176)

<a id="row-dc29424792002d"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x192x(2/4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L177)

<a id="row-54098069e9a508"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x256x(2/4*MMA-K)`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L178)

<a id="row-f2239e758f5ae1"></a> `Dense`（MMA tile shapes supported），MMA tile `64x64x128`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L184)

<a id="row-1a4ae8c1a3d33c"></a> `Dense`（MMA tile shapes supported），MMA tile `64x128x128`，列为支持的布局是 TN, TT；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L185)

<a id="row-4c18a9bd8d6e2c"></a> `Dense`（MMA tile shapes supported），MMA tile `64x192x128`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L186)

<a id="row-4b8bc11af3fadb"></a> `Dense`（MMA tile shapes supported），MMA tile `64x256x128`，列为支持的布局是 TN, TT；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L187)

<a id="row-81e2ad32f4299a"></a> `Dense`（MMA tile shapes supported），MMA tile `128x64x128`，列为支持的布局是 TN, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L188)

<a id="row-27fb101965cbae"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L189)

<a id="row-6cf33faa7c0f76"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x128`，列为支持的布局是 TN, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L190)

<a id="row-5c723339bd9ce7"></a> `Dense`（MMA tile shapes supported），MMA tile `128x256x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L191)

<a id="row-46f5973376e877"></a> `Dense`（MMA tile shapes supported），MMA tile `128x64x128`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L192)

<a id="row-64cce3e36e1b7d"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x128`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L193)

<a id="row-320c287bc56ec9"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x128`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L194)

<a id="row-6e70ffb81b2c22"></a> `Dense`（MMA tile shapes supported），MMA tile `128x256x128`，列为支持的布局是 TN, TT；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L195)

<a id="row-96e58350c24ca6"></a> `Dense`（MMA tile shapes supported），MMA tile `256x64x128`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L196)

<a id="row-6c0a95fccc09b1"></a> `Dense`（MMA tile shapes supported），MMA tile `256x128x128`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L197)

<a id="row-251ca3ad8516be"></a> `Dense`（MMA tile shapes supported），MMA tile `256x192x128`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L198)

<a id="row-7526f46a37e039"></a> `Dense`（MMA tile shapes supported），MMA tile `256x256x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L199)

<a id="row-15753ec828588a"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x128x128`，列为支持的布局是 NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L200)

<a id="row-40232d9e467caa"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x128x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L201)

<a id="row-b5b57422f7630c"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x256x128`，列为支持的布局是 NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L202)

<a id="row-4c60fb2dbdd98b"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x256x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 203 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L203)

<a id="row-6a471063b06bfa"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x128`，列为支持的布局是 NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L204)

<a id="row-1e8bfca27d35cb"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x256`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L205)

<a id="row-d0ca7e1baac3ab"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x256x128`，列为支持的布局是 NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L206)

<a id="row-af63d1700929e4"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x256x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L207)

<a id="row-1bcf82ed03adbb"></a> `Dense`（MMA tile shapes supported），MMA tile `64x64x128`，列为支持的布局是 TN, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L213)

<a id="row-65d3d7a75ab41f"></a> `Dense`（MMA tile shapes supported），MMA tile `64x128x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L214)

<a id="row-b66d3e7a7aee83"></a> `Dense`（MMA tile shapes supported），MMA tile `64x192x128`，列为支持的布局是 TN, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L215)

<a id="row-98fcffbfafbdd7"></a> `Dense`（MMA tile shapes supported），MMA tile `64x256x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L216)

<a id="row-a7b3a2a138f81d"></a> `Dense`（MMA tile shapes supported），MMA tile `128x64x128`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L221)

<a id="row-90dfaec20df465"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x128`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L222)

<a id="row-a7ebd82ccae224"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x128`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L223)

<a id="row-e927ecf90c40a0"></a> `Dense`（MMA tile shapes supported），MMA tile `128x256x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L224)

<a id="row-80a3732ff4bdac"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x128x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L229)

<a id="row-3e564444a3a6d7"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x256x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L231)

<a id="row-265a369d9af79a"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x128`，列为支持的布局是 TN, TT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L233)

<a id="row-dc0e5577d39622"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x256x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 235 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L235)

<a id="row-1bd389fadc0b9c"></a> `Dense`（MMA tile shapes supported），MMA tile `64x64x128`，列为支持的布局是 TN, TT；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 242 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L242)

<a id="row-29745a3b446dd9"></a> `Dense`（MMA tile shapes supported），MMA tile `64x192x128`，列为支持的布局是 TN, TT；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 244 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L244)

<a id="row-96a6cbafb94c73"></a> `Dense`（MMA tile shapes supported），MMA tile `128x64x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L246)

<a id="row-67fc39445bbff3"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L248)

<a id="row-f2ff96ae23cc79"></a> `Dense`（MMA tile shapes supported），MMA tile `128x64x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 250 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L250)

<a id="row-55f2d337ccbda1"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x128`，列为支持的布局是 TN, TT；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 251 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L251)

<a id="row-864ff3ca6dbf77"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x128`，列为支持的布局是 TN, TT；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L252)

<a id="row-3709a6bde47069"></a> `Dense`（MMA tile shapes supported），MMA tile `256x64x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 254 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L254)

<a id="row-1c67ffc7b11c2c"></a> `Dense`（MMA tile shapes supported），MMA tile `256x128x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 255 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L255)

<a id="row-8d384666df77c4"></a> `Dense`（MMA tile shapes supported），MMA tile `256x192x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 256 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L256)

<a id="row-39d2641e697658"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x128`，列为支持的布局是 NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L262)

<a id="row-dfb68ada06ac0e"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 263 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L263)

<a id="row-782699cc6d0737"></a> `Dense`（MMA tile shapes supported），MMA tile `64x64x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 271 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L271)

<a id="row-8e247bc0dc1584"></a> `Dense`（MMA tile shapes supported），MMA tile `64x192x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmSm100`。 [固定手册第 273 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L273)

<a id="row-b4f504b485f055"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L280)

<a id="row-be3868085d7e1e"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmSm100`。 [固定手册第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L281)

<a id="row-c921e2c4ecf26c"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x64x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L287)

<a id="row-b807a40157cc0c"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x192x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmSm100`。 [固定手册第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L289)

<a id="row-25dcfc34833d1c"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x64x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 291 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L291)

<a id="row-eef07c393d1c30"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 292 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L292)

<a id="row-8f5aa898a8e2e4"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x192x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmSm100`。 [固定手册第 293 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L293)

<a id="row-456c69b19eadd8"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x256`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmNvf4Sm100`。 [固定手册第 299 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L299)

<a id="row-60704fc86ea569"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x256`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmNvf4Sm100`。 [固定手册第 300 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L300)

<a id="row-1938b81907190b"></a> `Dense`（MMA tile shapes supported），MMA tile `128x256x256`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmNvf4Sm100`。 [固定手册第 301 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L301)

<a id="row-438a65880b862b"></a> `Dense`（MMA tile shapes supported），MMA tile `256x128x256`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmNvf4Sm100`。 [固定手册第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L302)

<a id="row-1f2f989ea8c954"></a> `Dense`（MMA tile shapes supported），MMA tile `256x192x256`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmNvf4Sm100`。 [固定手册第 303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L303)

<a id="row-b5e1a67aba07dc"></a> `Dense`（MMA tile shapes supported），MMA tile `256x256x256`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmNvf4Sm100`。 [固定手册第 304 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L304)

<a id="row-d25630593618ea"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x128x256`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmNvf4Sm100`。 [固定手册第 305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L305)

<a id="row-6fa487efe3f5bf"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x256x256`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmNvf4Sm100`。 [固定手册第 306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L306)

<a id="row-0537aa6fc160ce"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x256`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmNvf4Sm100`。 [固定手册第 307 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L307)

<a id="row-2453702a8b9ad0"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x256x256`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmNvf4Sm100`。 [固定手册第 308 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L308)

<a id="row-1a01a62d98f9cd"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x256`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmMxf4Sm100`。 [固定手册第 313 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L313)

<a id="row-65b23af7196878"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x256`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmMxf4Sm100`。 [固定手册第 314 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L314)

<a id="row-76498e01503d3d"></a> `Dense`（MMA tile shapes supported），MMA tile `128x256x256`，列为支持的布局是 TN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmMxf4Sm100`。 [固定手册第 315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L315)

<a id="row-c99175068ff58d"></a> `Dense`（MMA tile shapes supported），MMA tile `256x128x256`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmMxf4Sm100`。 [固定手册第 316 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L316)

<a id="row-736cf66a1f42d6"></a> `Dense`（MMA tile shapes supported），MMA tile `256x192x256`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmMxf4Sm100`。 [固定手册第 317 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L317)

<a id="row-916c033b983d8c"></a> `Dense`（MMA tile shapes supported），MMA tile `256x256x256`，列为支持的布局是 TN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmMxf4Sm100`。 [固定手册第 318 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L318)

<a id="row-352296e0b42d51"></a> `Dense`（MMA tile shapes supported），MMA tile `128x128x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [固定手册第 327 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L327)

<a id="row-4acf0cecaee3d2"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x128`，列为支持的布局是 TN, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [固定手册第 328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L328)

<a id="row-5cb7a9d910e8cd"></a> `Dense`（MMA tile shapes supported），MMA tile `128x256x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [固定手册第 329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L329)

<a id="row-9b3b4d68b1850c"></a> `Dense`（MMA tile shapes supported），MMA tile `256x128x128`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 330 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L330)

<a id="row-01ad3e9b57cd53"></a> `Dense`（MMA tile shapes supported），MMA tile `256x192x128`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 331 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L331)

<a id="row-756387cc4b0612"></a> `Dense`（MMA tile shapes supported），MMA tile `256x256x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 332 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L332)

<a id="row-f7d48e4d5315ca"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x128x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [固定手册第 333 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L333)

<a id="row-491c8086319ddb"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x192x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [固定手册第 334 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L334)

<a id="row-5d6583983472af"></a> `Sparse`（MMA tile shapes supported），MMA tile `128x256x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelSparseTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [固定手册第 335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L335)

<a id="row-3c166f438eeebc"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x256`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 336 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L336)

<a id="row-6147fbd0539a44"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x192x256`，列为支持的布局是 TN, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 337 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L337)

<a id="row-c91e0c5d2c5365"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x256x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 338 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L338)

<a id="row-4a146ab13a9c60"></a> `Dense`（MMA tile shapes supported），MMA tile `128x192x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `1SM`；调度策略 `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [固定手册第 360 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L360)

<a id="row-26ed61065d8c6c"></a> `Dense`（MMA tile shapes supported），MMA tile `256x128x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L362)

<a id="row-6582782be0da7d"></a> `Dense`（MMA tile shapes supported），MMA tile `256x192x128`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 363 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L363)

<a id="row-aafe89e4a45250"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x128x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L368)

<a id="row-97cd8322def568"></a> `Sparse`（MMA tile shapes supported），MMA tile `256x192x256`，列为支持的布局是 TN, TT, NT, NN；占用的 SM 数 `2SM`；调度策略 `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [固定手册第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L369)

<a id="row-0b4f43b4bcbfa2"></a> `Dense`（Epilogue config supported），占用的 SM 数 `1SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized1Sm`；Legacy / Narrow Precision `Legacy & Narrow Precision`。 [固定手册第 377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L377)

<a id="row-248ad0448d93cf"></a> `Dense`（Epilogue config supported），占用的 SM 数 `1SM`；Epilogue Dispatch Policy `cutlass::epilogue::NoSmemWarpSpecialized1Sm`；Legacy / Narrow Precision `Legacy & Narrow Precision`。 [固定手册第 378 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L378)

<a id="row-f7db018ab573ba"></a> `Dense`（Epilogue config supported），占用的 SM 数 `2SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized2Sm`；Legacy / Narrow Precision `Legacy & Narrow Precision`。 [固定手册第 379 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L379)

<a id="row-b498af0ada3f23"></a> `Dense`（Epilogue config supported），占用的 SM 数 `2SM`；Epilogue Dispatch Policy `cutlass::epilogue::NoSmemWarpSpecialized2Sm`；Legacy / Narrow Precision `Legacy & Narrow Precision`。 [固定手册第 380 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L380)

<a id="row-1521065122f3ab"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `1SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized1Sm`；Legacy / Narrow Precision `Legacy`。 [固定手册第 381 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L381)

<a id="row-2c0bb04f9731f0"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `1SM`；Epilogue Dispatch Policy `cutlass::epilogue::NoSmemWarpSpecialized1Sm`；Legacy / Narrow Precision `Legacy`。 [固定手册第 382 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L382)

<a id="row-20a81330757c5d"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `2SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized2Sm`；Legacy / Narrow Precision `Legacy`。 [固定手册第 383 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L383)

<a id="row-bb36f7879b1755"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `2SM`；Epilogue Dispatch Policy `cutlass::epilogue::NoSmemWarpSpecialized2Sm`；Legacy / Narrow Precision `Legacy`。 [固定手册第 384 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L384)

<a id="row-f095f110f7a910"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `1SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized1SmNvf4`；Legacy / Narrow Precision `Narrow Precision (nvf4)`。 [固定手册第 385 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L385)

<a id="row-aa509af1638ed4"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `2SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized2SmNvf4`；Legacy / Narrow Precision `Narrow Precision (nvf4)`。 [固定手册第 386 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L386)

<a id="row-6d869bc9a27ecc"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `1SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized1SmMxf4`；Legacy / Narrow Precision `Narrow Precision (mxf4)`。 [固定手册第 387 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L387)

<a id="row-563f87255d0073"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `2SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized2SmMxf4`；Legacy / Narrow Precision `Narrow Precision (mxf4)`。 [固定手册第 388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L388)

<a id="row-671595b293b1bd"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `1SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized1SmMxf8f6f4`；Legacy / Narrow Precision `Narrow Precision (mxf8f6f4)`。 [固定手册第 389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L389)

<a id="row-c886af8d5857cf"></a> `Sparse`（Epilogue config supported），占用的 SM 数 `2SM`；Epilogue Dispatch Policy `cutlass::epilogue::TmaWarpSpecialized2SmMxf8f6f4`；Legacy / Narrow Precision `Narrow Precision (mxf8f6f4)`。 [固定手册第 390 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L390)

<a id="row-0461efbe1cc607"></a> `1SM`（Epilogue config supported），MMA tile Shape `64x64xMMA_TileShape_K`；PerSmTileShape_MNK `64x64xMMA_TileShape_K`。 [固定手册第 395 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L395)

<a id="row-dedc7b6735dce0"></a> `1SM`（Epilogue config supported），MMA tile Shape `64x128xMMA_TileShape_K`；PerSmTileShape_MNK `64x128xMMA_TileShape_K`。 [固定手册第 396 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L396)

<a id="row-78595f5b1f091e"></a> `1SM`（Epilogue config supported），MMA tile Shape `64x192xMMA_TileShape_K`；PerSmTileShape_MNK `64x192xMMA_TileShape_K`。 [固定手册第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L397)

<a id="row-c26d7b780fa75f"></a> `1SM`（Epilogue config supported），MMA tile Shape `64x256xMMA_TileShape_K`；PerSmTileShape_MNK `64x256xMMA_TileShape_K`。 [固定手册第 398 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L398)

<a id="row-d1bd6a4e2d32d0"></a> `1SM`（Epilogue config supported），MMA tile Shape `128x64xMMA_TileShape_K`；PerSmTileShape_MNK `128x64xMMA_TileShape_K`。 [固定手册第 399 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L399)

<a id="row-ca40e58ea21f86"></a> `1SM`（Epilogue config supported），MMA tile Shape `128x128xMMA_TileShape_K`；PerSmTileShape_MNK `128x128xMMA_TileShape_K`。 [固定手册第 400 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L400)

<a id="row-e3da4985a5c3fd"></a> `1SM`（Epilogue config supported），MMA tile Shape `128x192xMMA_TileShape_K`；PerSmTileShape_MNK `128x192xMMA_TileShape_K`。 [固定手册第 401 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L401)

<a id="row-c76a5ed90a9e79"></a> `1SM`（Epilogue config supported），MMA tile Shape `128x256xMMA_TileShape_K`；PerSmTileShape_MNK `128x256xMMA_TileShape_K`。 [固定手册第 402 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L402)

<a id="row-0c02ae39261d8c"></a> `2SM`（Epilogue config supported），MMA tile Shape `128x64xMMA_TileShape_K`；PerSmTileShape_MNK `64x64xMMA_TileShape_K`。 [固定手册第 403 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L403)

<a id="row-427adbfc8b3c8f"></a> `2SM`（Epilogue config supported），MMA tile Shape `128x128xMMA_TileShape_K`；PerSmTileShape_MNK `64x128xMMA_TileShape_K`。 [固定手册第 404 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L404)

<a id="row-3e834b17fcebca"></a> `2SM`（Epilogue config supported），MMA tile Shape `128x192xMMA_TileShape_K`；PerSmTileShape_MNK `64x192xMMA_TileShape_K`。 [固定手册第 405 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L405)

<a id="row-378a15b15cf4eb"></a> `2SM`（Epilogue config supported），MMA tile Shape `128x256xMMA_TileShape_K`；PerSmTileShape_MNK `64x256xMMA_TileShape_K`。 [固定手册第 406 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L406)

<a id="row-c1efe22f983481"></a> `2SM`（Epilogue config supported），MMA tile Shape `256x64xMMA_TileShape_K`；PerSmTileShape_MNK `128x64xMMA_TileShape_K`。 [固定手册第 407 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L407)

<a id="row-986d0761a08098"></a> `2SM`（Epilogue config supported），MMA tile Shape `256x128xMMA_TileShape_K`；PerSmTileShape_MNK `128x128xMMA_TileShape_K`。 [固定手册第 408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L408)

<a id="row-e1f44217d024f0"></a> `2SM`（Epilogue config supported），MMA tile Shape `256x192xMMA_TileShape_K`；PerSmTileShape_MNK `128x192xMMA_TileShape_K`。 [固定手册第 409 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L409)

<a id="row-c3d2e3abb02558"></a> `2SM`（Epilogue config supported），MMA tile Shape `256x256xMMA_TileShape_K`；PerSmTileShape_MNK `128x256xMMA_TileShape_K`。 [固定手册第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L410)

<a id="row-5ef39fc242200d"></a> `mma.sync.aligned.kind::f8f6f4`（Blackwell SM120 GEMMs），条件 `Mixed precision MMA with A={f4,f6,f8} x B={f4,f6,f8} TN layouts`；手册的相对吞吐口径 `1x Ada Fp8 Tensor Core(2x for FP32 accumulator)`；上游测试名 `unit test`。 [固定手册第 663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L663)

<a id="row-93f41d7f75a287"></a> `mma.sync.aligned.kind::mxf8f6f4.block_scale`（Blackwell SM120 GEMMs），条件 `Block scaled mixed precision MMA with A={mxf4,mxf6,mxf8} x B={mxf4,mxf6,mxf8} with TN layouts`；手册的相对吞吐口径 `1x Ada Fp8 Tensor Core(2x for FP32 accumulator)`；上游测试名 `unit test`。 [固定手册第 664 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L664)

<a id="row-8754f7db062e94"></a> `mma.sync.aligned.kind::mxf4.block_scale`（Blackwell SM120 GEMMs），条件 `Block scaled MMA with A={mxf4} x B={mxf4} with TN layouts`；手册的相对吞吐口径 `2x Ada Fp8 Tensor Core(4x for FP32 accumulator)`；上游测试名 `unit test`。 [固定手册第 665 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L665)

<a id="row-ba2a9251760f82"></a> `mma.sync.aligned.kind::mxf4nvf4.block_scale.scale_vec::[2X&#124;4X]`（Blackwell SM120 GEMMs），条件 `Block scaled MMA with A={mxf4} x B={mxf4} or A={nvf4} x B={nvf4} with TN layouts`；手册的相对吞吐口径 `2x Ada Fp8 Tensor Core(4x for FP32 accumulator)`；上游测试名 `unit test`。 [固定手册第 666 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L666)

[返回CUTLASS 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
