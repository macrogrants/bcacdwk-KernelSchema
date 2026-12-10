# SM100 mma · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm100_desc · `::F16F32Format to_F16F32Format`

<a id="gate-d94af8726ce56fdb"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L145)

<a id="gate-8cab9e65d0247fa2"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@147f5673 第 145 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_desc.hpp#L145)

<a id="gate-bed2c5cba6fb7706"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@71275920 第 145 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_desc.hpp#L145)

## mma_sm100_desc · `::MXF8F6F4Format to_MXF8F6F4Format`

<a id="gate-477bf57f32021544"></a> 当 `条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L196)

<a id="gate-48e0cd31926cdc18"></a> 当 `条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@147f5673 第 196 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_desc.hpp#L196)

<a id="gate-6867a67db330045c"></a> 当 `条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@71275920 第 196 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_desc.hpp#L196)

## mma_sm100_desc · `::ScaleFormat to_ScaleFormat`

<a id="gate-8635bb1d3acc51d5"></a> 当 `条件分支 (is_same_v<T, float_ue4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_ue8m0_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L233)

<a id="gate-50ad184a17d02299"></a> 当 `条件分支 (is_same_v<T, float_ue4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_ue8m0_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@147f5673 第 233 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_desc.hpp#L233)

<a id="gate-18c03fb964c98709"></a> 当 `条件分支 (is_same_v<T, float_ue4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_ue8m0_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@71275920 第 233 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_desc.hpp#L233)

## mma_sm100_desc · `::make_column_zero_mask`

<a id="gate-5ede77ef5e34b2d9"></a> `FLT_S` 必须等于 `3`。 [cutlass@e8ecfad7 第 297 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L297)

<a id="gate-34225608756b47b2"></a> `FLT_S` 必须等于 `3`。 [cutlass@147f5673 第 297 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_desc.hpp#L297)

<a id="gate-a54dacbe21282ade"></a> `FLT_S` 必须等于 `3`。 [cutlass@71275920 第 297 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_desc.hpp#L297)

<a id="gate-9cc83dc1fe2a2122"></a> 以下任选一项：（`ShapeType`、`cutlass::FastDivmod` 必须满足“类型相同”）；（`ShapeType` 必须满足整型条件）。 [cutlass@e8ecfad7 第 293 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L293)

<a id="gate-91a8a178ed30fb7a"></a> 以下任选一项：（`ShapeType`、`cutlass::FastDivmod` 必须满足“类型相同”）；（`ShapeType` 必须满足整型条件）。 [cutlass@147f5673 第 293 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_desc.hpp#L293)

<a id="gate-d7e4c74935609216"></a> 以下任选一项：（`ShapeType`、`cutlass::FastDivmod` 必须满足“类型相同”）；（`ShapeType` 必须满足整型条件）。 [cutlass@71275920 第 293 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_desc.hpp#L293)

## mma_sm100_desc · `::to_CFormat`

<a id="gate-cb14c1c55b40fab6"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, float>)，前项的 else 分支，条件分支 (is_same_v<T, int32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 409 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L409)

<a id="gate-63c4613f07414c4e"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, float>)，前项的 else 分支，条件分支 (is_same_v<T, int32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@147f5673 第 409 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_desc.hpp#L409)

<a id="gate-be0520d072d4dfd7"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, float>)，前项的 else 分支，条件分支 (is_same_v<T, int32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@71275920 第 409 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_desc.hpp#L409)

## mma_sm100_desc · `::to_MXF4Format`

<a id="gate-37c586f949d0edc3"></a> 当 `条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L213)

<a id="gate-9d825d6456518fa7"></a> 当 `条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@147f5673 第 213 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_desc.hpp#L213)

<a id="gate-d1d8955cdfe2c95a"></a> 当 `条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@71275920 第 213 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_desc.hpp#L213)

## mma_sm100_desc · `::to_S8Format`

<a id="gate-8493649025161e86"></a> 当 `条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L165)

<a id="gate-83389c3810026cb5"></a> 当 `条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@147f5673 第 165 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_desc.hpp#L165)

<a id="gate-a55d2f7440aaa6b0"></a> 当 `条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@71275920 第 165 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_desc.hpp#L165)

## mma_sm100_desc · `::to_UMMAFormat`

<a id="gate-e45c316aaf6b2a68"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float6_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float4_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float4_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float6_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e3m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 401 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L401)

<a id="gate-d3c34bc1ce5215e2"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float6_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float4_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float4_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float6_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e3m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@147f5673 第 401 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_desc.hpp#L401)

<a id="gate-8f6a6bc8ad532656"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float6_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float4_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float4_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float6_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e3m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@71275920 第 401 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_desc.hpp#L401)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_SS`

<a id="gate-5148431e57cc01c4"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 555 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L555)

<a id="gate-eae483308f725f8c"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 555 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L555)

<a id="gate-544d12be14fbd30b"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 425 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L425)

<a id="gate-37fe7d069e932233"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 425 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L425)

<a id="gate-3db6b3cfd516bcfc"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 554 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L554)

<a id="gate-eabe49ffc90d0d60"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 554 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L554)

<a id="gate-b56da7e0984087be"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 424 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L424)

<a id="gate-bbfdab1dd4beea76"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 424 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L424)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_SS_SCALED`

<a id="gate-6cd1062fc683dd73"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 762 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L762)

<a id="gate-f438a61fa57662ec"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 762 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L762)

<a id="gate-7a1a5f21a918e009"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 549 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L549)

<a id="gate-9117bdfcfda74a32"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 549 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L549)

<a id="gate-e4966e4dffe8351b"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 761 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L761)

<a id="gate-a1173a2f1bac9979"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 761 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L761)

<a id="gate-d3e499d9a02b2dd6"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 548 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L548)

<a id="gate-4dd8d2187f2d6a09"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 548 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L548)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_SS_SPARSE`

<a id="gate-eae0a2d48eeb6ec8"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 930 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L930)

<a id="gate-5cd27c724ddcab68"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 930 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L930)

<a id="gate-f088a7ef4fb13a4f"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 674 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L674)

<a id="gate-f4d2e9c5fc493942"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 674 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L674)

<a id="gate-7a6ccaa6467be717"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 929 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L929)

<a id="gate-00668908b733f7d0"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 929 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L929)

<a id="gate-12fe447368314512"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 673 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L673)

<a id="gate-cf0704c21d018a0a"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 673 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L673)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_TS`

<a id="gate-e4686a5af6e94481"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 638 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L638)

<a id="gate-2b52c54f9491df0e"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 638 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L638)

<a id="gate-eb5e6317ee6fb7be"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 508 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L508)

<a id="gate-824963aa9cbe36fe"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 508 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L508)

<a id="gate-c785b199b0359939"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 637 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L637)

<a id="gate-fc8bb8cca3098f6e"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 637 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L637)

<a id="gate-7c5dff95974efb81"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 507 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L507)

<a id="gate-bd2dc77f3605dfb9"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 507 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L507)

<a id="gate-a3d68b0d61d9911f"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 639 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L639)

<a id="gate-9dfe380d1fbd707b"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 639 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L639)

<a id="gate-4bb23c18fc087280"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 509 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L509)

<a id="gate-bdb79d51362be7b2"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 509 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L509)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_TS_SCALED`

<a id="gate-fb74c9f75dfe9964"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 847 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L847)

<a id="gate-7cb53b67d78a598f"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 847 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L847)

<a id="gate-552344b800849912"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 591 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L591)

<a id="gate-4f0ee1fc86c45f1d"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 591 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L591)

<a id="gate-a2c3f51ca9077153"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 846 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L846)

<a id="gate-4ec3547ddc69d5ab"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 846 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L846)

<a id="gate-766e8572d0b74085"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 590 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L590)

<a id="gate-c92409f851ce5403"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 590 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L590)

<a id="gate-ff80b748e4430798"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 848 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L848)

<a id="gate-7e7aa59304ec13a8"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 848 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L848)

<a id="gate-799ef5089d49723f"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 592 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L592)

<a id="gate-baffd5e1a7a642cd"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 592 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L592)

## mma_sm100_umma · `SM100_MMA_F16BF16_SS`

<a id="gate-2604d5fd2387498c"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L89)

<a id="gate-d3d07d710391b29c"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 89 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L89)

<a id="gate-67d3b69fc4150c16"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 89 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L89)

<a id="gate-c7d96bc0cbc51470"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 89 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L89)

<a id="gate-a42c709d3c62591e"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L88)

<a id="gate-1e69e729eead47b5"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 88 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L88)

<a id="gate-86d6bdf5bebf5361"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 88 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L88)

<a id="gate-9e99edb1abe02257"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 88 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L88)

## mma_sm100_umma · `SM100_MMA_F16BF16_SS_SCALED`

<a id="gate-1a36bdb606e12785"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L302)

<a id="gate-4ef18f33e609ed06"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 302 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L302)

<a id="gate-53aa16f8cd693297"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 217 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L217)

<a id="gate-8ef0cdea9d8262b0"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 217 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L217)

<a id="gate-ba579378e683cd08"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 301 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L301)

<a id="gate-c46ea6407d89b7fd"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 301 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L301)

<a id="gate-6f41684cc511f661"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 216 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L216)

<a id="gate-b10849bd57642688"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 216 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L216)

## mma_sm100_umma · `SM100_MMA_F16BF16_SS_SPARSE`

<a id="gate-5ff43e637c9e4a98"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L474)

<a id="gate-33036be48025571b"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 474 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L474)

<a id="gate-fce71fd7af655c53"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 344 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L344)

<a id="gate-493b87999586b217"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 344 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L344)

<a id="gate-16df9ae54dd8e091"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 473 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L473)

<a id="gate-26e4fc3a56ba2977"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 473 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L473)

<a id="gate-69ed1085376e5678"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 343 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L343)

<a id="gate-74696629b78b8f69"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 343 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L343)

## mma_sm100_umma · `SM100_MMA_F16BF16_TS`

<a id="gate-0c8d6a92a4199d36"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L174)

<a id="gate-343113c5844d16e6"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 174 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L174)

<a id="gate-436bc93196a75a0b"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@147f5673 第 174 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L174)

<a id="gate-1da67ef32afc44ed"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@71275920 第 174 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L174)

<a id="gate-94d55919383f8499"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L173)

<a id="gate-6543de668957e7fd"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 173 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L173)

<a id="gate-aceb6698b0a6ac6e"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 173 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L173)

<a id="gate-37cd70554f59dd98"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 173 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L173)

<a id="gate-e0f94466a062a456"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L178)

<a id="gate-48389d6f5898e3f8"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 178 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L178)

<a id="gate-52095116741ebec5"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 178 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L178)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
