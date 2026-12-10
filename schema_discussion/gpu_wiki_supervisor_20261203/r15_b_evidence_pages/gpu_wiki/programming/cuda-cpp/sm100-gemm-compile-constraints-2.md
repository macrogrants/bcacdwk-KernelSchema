# SM100 gemm · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## gemm · `SM100_MMA_F16BF16_WS_TS_NOELECT`

<a id="gate-5eab63b22bb870d6"></a> 以下任选一项：（`M` 必须等于 `32`）；（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [FlashMLA@9241ae3e 第 18 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L18)

<a id="gate-29566dd3b2266854"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `256`）。 [FlashMLA@9241ae3e 第 19 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L19)

## group_gemm_fp8_groupwise_sm100 · `::CutlassFP8GroupwiseScaledGroupGEMMSM100`

<a id="gate-b0efe867f839bf56"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM100_CUH_` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFA`、`LayoutSFA` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm100.cuh#L152)

<a id="gate-7560a8f791a49a13"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM100_CUH_` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFB`、`LayoutSFB` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm100.cuh#L154)

## group_gemm_mxfp4_groupwise_sm100 · `::CutlassMXFP4GroupwiseScaledGroupGEMMSM100`

<a id="gate-dfc627b3a3ce6dac"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM100_CUH_` 生效时，`ScaleGranularity` 必须等于 `32`。 [flashinfer@0cb2bc9b 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L185)

## mma_sm100_desc · `::F16F32Format to_F16F32Format`

<a id="gate-07db24352902ffe3"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_desc.hpp#L145)

<a id="gate-1b41f1e8b1e9f7d7"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 145 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_desc.hpp#L145)

## mma_sm100_desc · `::MXF8F6F4Format to_MXF8F6F4Format`

<a id="gate-d004f59dbec2353e"></a> 当 `条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_desc.hpp#L196)

<a id="gate-46448c6d2d25945a"></a> 当 `条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 196 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_desc.hpp#L196)

## mma_sm100_desc · `::ScaleFormat to_ScaleFormat`

<a id="gate-73cc5ebf7d7c87b2"></a> 当 `条件分支 (is_same_v<T, float_ue4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_ue8m0_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 233 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_desc.hpp#L233)

<a id="gate-7b80d76bc25810c5"></a> 当 `条件分支 (is_same_v<T, float_ue4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_ue8m0_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 233 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_desc.hpp#L233)

## mma_sm100_desc · `::make_column_zero_mask`

<a id="gate-487f9f8a5c237620"></a> `FLT_S` 必须等于 `3`。 [cutlass@f3fde583 第 297 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_desc.hpp#L297)

<a id="gate-25f4add913180047"></a> `FLT_S` 必须等于 `3`。 [cutlass@df18f5e4 第 297 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_desc.hpp#L297)

<a id="gate-fb15b293df28f3d2"></a> 以下任选一项：（`ShapeType`、`cutlass::FastDivmod` 必须满足“类型相同”）；（`ShapeType` 必须满足整型条件）。 [cutlass@f3fde583 第 293 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_desc.hpp#L293)

<a id="gate-dd15071a20c67457"></a> 以下任选一项：（`ShapeType`、`cutlass::FastDivmod` 必须满足“类型相同”）；（`ShapeType` 必须满足整型条件）。 [cutlass@df18f5e4 第 293 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_desc.hpp#L293)

## mma_sm100_desc · `::to_CFormat`

<a id="gate-6100005c56bc4dcc"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, float>)，前项的 else 分支，条件分支 (is_same_v<T, int32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 409 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_desc.hpp#L409)

<a id="gate-408eec75c8addef1"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, float>)，前项的 else 分支，条件分支 (is_same_v<T, int32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 409 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_desc.hpp#L409)

## mma_sm100_desc · `::to_MXF4Format`

<a id="gate-85f57e70f187a83c"></a> 当 `条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_desc.hpp#L213)

<a id="gate-88e11983a2acd1f1"></a> 当 `条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 213 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_desc.hpp#L213)

## mma_sm100_desc · `::to_S8Format`

<a id="gate-db67363d5f756a4d"></a> 当 `条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_desc.hpp#L165)

<a id="gate-7dad33d47c00a257"></a> 当 `条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 165 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_desc.hpp#L165)

## mma_sm100_desc · `::to_UMMAFormat`

<a id="gate-2cc679d75b3f85ec"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float6_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float4_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float4_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float6_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e3m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 401 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_desc.hpp#L401)

<a id="gate-51c97d37995e4b9c"></a> 当 `条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float8_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float6_t>)，前项的 else 分支，条件分支 (is_same_v<T, type_erased_dynamic_float4_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float4_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::type_erased_dynamic_float6_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m3_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e3m2_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e3m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, detail::float_e2m1_unpacksmem_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e2m1_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 401 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_desc.hpp#L401)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_SS`

<a id="gate-57bf31b43c870a35"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 425 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L425)

<a id="gate-297d277e6fbb3b5c"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 352 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L352)

<a id="gate-ca10bdcbda43636a"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 424 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L424)

<a id="gate-884b11028f4c61fc"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 351 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L351)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_SS_SCALED`

<a id="gate-d912afb3a457bdf9"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 549 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L549)

<a id="gate-49c569725f301abe"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 476 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L476)

<a id="gate-997ee8c60badb5c3"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 548 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L548)

<a id="gate-cbbdcbd306b52b2e"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 475 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L475)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_SS_SPARSE`

<a id="gate-b303a0da51c053ba"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 674 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L674)

<a id="gate-131388987da2439c"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 673 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L673)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_TS`

<a id="gate-9fab26c386428401"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 508 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L508)

<a id="gate-244693d818dfd2ff"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 435 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L435)

<a id="gate-9b95ad0ab9370c0f"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 507 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L507)

<a id="gate-98e98f83634c8a58"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 434 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L434)

<a id="gate-bf24446f8f64b637"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 509 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L509)

<a id="gate-63ee127478914b66"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 436 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L436)

## mma_sm100_umma · `SM100_MMA_F16BF16_2x1SM_TS_SCALED`

<a id="gate-d65ae158d9f01566"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 591 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L591)

<a id="gate-a19d944dd4efe262"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 518 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L518)

<a id="gate-9a9f2924bc3d8ca3"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 590 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L590)

<a id="gate-dde2d933f7678c2d"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 517 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L517)

<a id="gate-7ba142e9b406985f"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 592 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L592)

<a id="gate-1e9a42b2fce2d8f4"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 519 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L519)

## mma_sm100_umma · `SM100_MMA_F16BF16_SS`

<a id="gate-6215d0a00cd35947"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 94 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L94)

<a id="gate-8f79b9e07908845a"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L89)

<a id="gate-04d472f46994d1bd"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L88)

<a id="gate-13acb4073d893544"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 93 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L93)

## mma_sm100_umma · `SM100_MMA_F16BF16_SS_SCALED`

<a id="gate-e2e992a9e565f9ab"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 224 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L224)

<a id="gate-894c7e5c377d018e"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 217 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L217)

<a id="gate-e478dc41c61241c0"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L216)

<a id="gate-5dd371c316b7d0f0"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 223 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L223)

## mma_sm100_umma · `SM100_MMA_F16BF16_SS_SPARSE`

<a id="gate-366d4f103f4f998d"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 344 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L344)

<a id="gate-4deb66e2b9c83ac4"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 343 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L343)

## mma_sm100_umma · `SM100_MMA_F16BF16_TS`

<a id="gate-8c5dd3b2a55a41aa"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@f3fde583 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L174)

<a id="gate-6707a073e6005d50"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 181 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L181)

<a id="gate-b9f5895f39047dc7"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 173 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L173)

<a id="gate-9d609f79b39ceff3"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 180 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L180)

<a id="gate-81495e4ef374d3f3"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L178)

<a id="gate-83f40f6bdf6bfe9e"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 185 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L185)

## mma_sm100_umma · `SM100_MMA_F16BF16_TS_SCALED`

<a id="gate-e6c330c4d66d3929"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@f3fde583 第 259 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L259)

<a id="gate-bb9a773dd54d5ba5"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 268 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L268)

<a id="gate-2af3afa22e1576f9"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 258 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L258)

<a id="gate-07a958d2b2bff2c7"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 267 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L267)

<a id="gate-8e64cdaf5b0782e8"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 263 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L263)

<a id="gate-9457e6feacd414d6"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 272 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L272)

## mma_sm100_umma · `SM100_MMA_F8F6F4_2x1SM_SS_SPARSE`

<a id="gate-0e0c15cde9dc6f78"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1320 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1320)

<a id="gate-baa62f2b41f613a8"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 1319 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1319)

## mma_sm100_umma · `SM100_MMA_F8F6F4_2x1SM_TS`

<a id="gate-557d8767dcf83fee"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1079 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1079)

<a id="gate-9315a0dfd896beec"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 844 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L844)

<a id="gate-4d5a573383caf58e"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 1078 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1078)

<a id="gate-f2ecc384af615dfd"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 843 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L843)

<a id="gate-cf32a888a9fbb854"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 1080 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1080)

<a id="gate-af16e3f23610af56"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 845 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L845)

## mma_sm100_umma · `SM100_MMA_F8F6F4_SS_SPARSE`

<a id="gate-d6016a93e3322303"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@f3fde583 第 1120 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1120)

<a id="gate-8fd599672f4eb445"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 1119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1119)

## mma_sm100_umma · `SM100_MMA_F8F6F4_TS`

<a id="gate-7161110efbd798c9"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@f3fde583 第 1035 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1035)

<a id="gate-ebd478df9ef47da0"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 800 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L800)

<a id="gate-a64336b06c519af0"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 1034 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1034)

<a id="gate-1871f8e4c815a03f"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 799 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L799)

<a id="gate-27c90cdbc25fe8b0"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 1039 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1039)

<a id="gate-8943e4a2fd78580b"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 804 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L804)

## mma_sm100_umma · `SM100_MMA_MXF4NVF4_2x1SM_SS_SPARSE`

<a id="gate-1188c0a412330c9e"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1572 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1572)

<a id="gate-cb92cc2eba38f736"></a> 以下任选一项：（`VS` 必须等于 `32`）；（`VS` 必须等于 `64`）。 [cutlass@f3fde583 第 1573 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1573)

## mma_sm100_umma · `SM100_MMA_MXF4NVF4_SS_SPARSE`

<a id="gate-578c8af97fda2b01"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1432 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1432)

<a id="gate-add4c00ec7b50647"></a> `M` 必须等于 `128`。 [cutlass@f3fde583 第 1431 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1431)

## mma_sm100_umma · `SM100_MMA_MXF4_2x1SM_SS`

<a id="gate-96334676f5a3c6ac"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1503 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1503)

<a id="gate-6c9aac42ce676417"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 1025 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L1025)

<a id="gate-009932f4279877d5"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@f3fde583 第 1504 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1504)

<a id="gate-4e7d6d4a3fb1b1ca"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@df18f5e4 第 1026 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L1026)

<a id="gate-ac0c195b0a22851d"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 1502 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1502)

<a id="gate-090e7a3db330f5bb"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 1024 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L1024)

## mma_sm100_umma · `SM100_MMA_MXF4_SS`

<a id="gate-f6930e5673a6fc0e"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1361 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1361)

<a id="gate-56cd9214f9a3b1f8"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 960 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L960)

<a id="gate-135fec2f495faf85"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@f3fde583 第 1362 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1362)

<a id="gate-793ac0419926e887"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@df18f5e4 第 961 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L961)

<a id="gate-d7b7162fe5871d29"></a> `M` 必须等于 `128`。 [cutlass@f3fde583 第 1360 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1360)

<a id="gate-0df1ed698a064dd5"></a> `M` 必须等于 `128`。 [cutlass@df18f5e4 第 959 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L959)

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_2x1SM_SS`

<a id="gate-3dfd360e35ea5d78"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1280 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1280)

<a id="gate-74331dcc2be7a708"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 919 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L919)

<a id="gate-c55dcee7523de181"></a> `M` 必须等于 `256`。 [cutlass@f3fde583 第 1279 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1279)

<a id="gate-bc7ca6053bbe0ce8"></a> `M` 必须等于 `256`。 [cutlass@df18f5e4 第 918 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L918)

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_2x1SM_SS_SPARSE`

<a id="gate-0717f91fd0f682a7"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1239)

<a id="gate-858f3903cbdd3891"></a> `M` 必须等于 `256`。 [cutlass@f3fde583 第 1238 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1238)

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_SS`

<a id="gate-e31b2a205c44d98a"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 993 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L993)

<a id="gate-1c1f9783cbae0b77"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 758 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L758)

<a id="gate-85017a715e708a90"></a> `M` 必须等于 `128`。 [cutlass@f3fde583 第 992 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L992)

<a id="gate-7e5a1b690bb5bb51"></a> `M` 必须等于 `128`。 [cutlass@df18f5e4 第 757 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L757)

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_SS_SPARSE`

<a id="gate-5365f60850da0744"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1163)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
