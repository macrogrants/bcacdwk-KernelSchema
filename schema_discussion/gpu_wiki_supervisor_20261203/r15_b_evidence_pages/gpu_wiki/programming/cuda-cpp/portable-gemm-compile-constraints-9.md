# PORTABLE gemm · 编译时的形状与类型条件（9）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## float_subbyte · `mx_float6_t`

<a id="gate-2afec63837f24df8"></a> 以下任选一项：（`F6Type`、`cutlass::float_e2m3_t` 必须满足“类型相同”）；（`F6Type`、`cutlass::float_e3m2_t` 必须满足“类型相同”）；（`F6Type`、`type_erased_dynamic_float6_t` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 474 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/float_subbyte.h#L474)

## float_subbyte · `nv_float4_t`

<a id="gate-ab9c2132997db80c"></a> 以下任选一项：（`F4Type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`F4Type`、`type_erased_dynamic_float4_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 508 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float_subbyte.h#L508)

<a id="gate-cb2134ba0a814bbe"></a> 以下任选一项：（`F4Type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`F4Type`、`type_erased_dynamic_float4_t` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 499 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/float_subbyte.h#L499)

## fmha_grouped · `FMHAGrouped::iterative_softmax`

<a id="gate-bc590b0f8113bf2e"></a> `kQueriesPerBlock` 可被 `kNumWarpsPerBlock` 整除。 [cutlass@f3fde583 第 903 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L903)

## fp8_blockscale_gemm_kernel · `::cooperative_1x128_by_128x128_fp8_gemm_kernel`

<a id="gate-27f4b7e694d8b045"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))` 生效时，`TILE_K` 可被 `ScaleGranKA` 整除。 [flashinfer@0cb2bc9b 第 262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L262)

<a id="gate-caab69af86b87441"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))` 生效时，`TILE_K` 必须等于 `128`。 [flashinfer@0cb2bc9b 第 257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L257)

<a id="gate-a80d79ef302c43ac"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))` 生效时，同时满足：（`ElementA 的字节数` 必须等于 `1`）；（`ElementB 的字节数` 必须等于 `1`）。 [flashinfer@0cb2bc9b 第 256 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L256)

## fp8_blockscale_gemm_kernel · `Fp8Gemm::Fp8Gemm`

<a id="gate-a3cd6173aafa01cb"></a> `!(ScaleTypeA` 必须等于 `ScaleType::PerSubChannel && (ScaleGranMA == 0 &#124;&#124; ScaleGranKA == 0))`。 [flashinfer@0cb2bc9b 第 665 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L665)

<a id="gate-dad146018f16300a"></a> 同时满足：（`TILE_M` 可被 `ScaleGranMA` 整除）；（`TILE_K` 可被 `ScaleGranKA` 整除）。 [flashinfer@0cb2bc9b 第 667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L667)

## fp8_blockscale_gemm_kernel · `Fp8Gemm::get_num_stages`

<a id="gate-428f8829552197dc"></a> `get_smem_size(4)` 最大为 `sm90_capacity`。 [flashinfer@0cb2bc9b 第 655 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L655)

## fp8_blockscale_gemm_kernel · `Fp8Gemm::make_2d_tma_scales_a_desc`

<a id="gate-a686f3a0853f2ce2"></a> `TILE_K` 可被 `ScaleGranKA` 整除。 [flashinfer@0cb2bc9b 第 781 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L781)

<a id="gate-6a47105285be6201"></a> `TILE_M` 可被 `ScaleGranMA` 整除。 [flashinfer@0cb2bc9b 第 780 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L780)

<a id="gate-fde0cb788737da5f"></a> `T 的字节数 * alignment` 必须等于 `tma_alignment_bytes`。 [flashinfer@0cb2bc9b 第 785 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L785)

## fp8_blockscale_gemm_kernel · `Fp8Gemm::run`

<a id="gate-0de33fb44405bd5a"></a> `TILE_N` 必须等于 `WGMMA_OP::N`。 [flashinfer@0cb2bc9b 第 686 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L686)

<a id="gate-606ea1b0d090b516"></a> `TILE_N` 必须等于 `WGMMA_OP::N`。 [flashinfer@0cb2bc9b 第 715 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L715)

<a id="gate-53fdbce4f99778d1"></a> `TILE_N` 必须等于 `WGMMA_OP::N`。 [flashinfer@0cb2bc9b 第 747 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L747)

## fp8_blockscale_mma_utils · `::warpgroup_wait`

<a id="gate-0c60d57a66a2aedf"></a> 当 `编译分支 CUTLASS_ARCH_MMA_SM90A_ENABLED` 生效时，同时满足：（`N` 最小为 `0`）；（`N` 最大为 `7`）。 [flashinfer@0cb2bc9b 第 500 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_mma_utils.cuh#L500)

## fp8_blockscale_tma_utils · `::get_CUtensorMapDataType`

<a id="gate-c0a92c51013d309f"></a> 当 `条件分支 (std::is_same<T, int8_t>::value)，前项的 else 分支，条件分支 (std::is_same<T, uint8_t>::value)，前项的 else 分支，条件分支 (std::is_same<T, __nv_fp8_e4m3>::value)，前项的 else 分支，条件分支 (std::is_same<T, __nv_fp8_e5m2>::value)，前项的 else 分支，条件分支 (std::is_same<T, uint16_t>::value)，前项的 else 分支，条件分支 (std::is_same<T, uint32_t>::value)，前项的 else 分支，条件分支 (std::is_same<T, uint64_t>::value)，前项的 else 分支，条件分支 (std::is_same<T, int32_t>::value)，前项的 else 分支，条件分支 (std::is_same<T, int64_t>::value)，前项的 else 分支，条件分支 (std::is_same<T, __half>::value)，前项的 else 分支，条件分支 (std::is_same<T, float>::value)，前项的 else 分支，条件分支 (std::is_same<T, double>::value)，前项的 else 分支` 生效时，`T 的字节数` 必须小于 `0`。 [flashinfer@0cb2bc9b 第 56 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_tma_utils.cuh#L56)

## fpA_intB_gemm_template · `::generic_mixed_gemm_kernelLauncher`

<a id="gate-7c397a9333303f96"></a> 当 `编译分支 ENABLE_BF16` 生效时，以下任选一项：（`ActivationType`、`WeightType` 必须满足“类型相同”）；（`WeightType`、`uint8_t` 必须满足“类型相同”）；（`WeightType`、`cutlass::uint4b_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L76)

<a id="gate-d4bf86aa8d0e64da"></a> 当 `编译分支 ENABLE_BF16，编译分支 ENABLE_FP8，前项的 else 分支` 生效时，以下任选一项：（`ActivationType`、`half` 必须满足“类型相同”）；（`ActivationType`、`float` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 71 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L71)

## fpA_intB_gemm_template · `fpA_intB_gemm_template`

<a id="gate-961ac067c4c636a5"></a> 当 `条件分支 (sm_ >= 75 && sm_ < 80)，前项的 else 分支，条件分支 ((sm_ >= 80 && sm_ < 89) &#124;&#124; sm_ >= 100)，前项的 else 分支，条件分支 (sm_ == 89)，前项的 else 分支，条件分支 (sm_ == 90)` 生效时，以下任选一项：（`ActivationType`、`__nv_fp8_e4m3` 必须不满足“类型相同”）；（`ScaleZeroType`、`half` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 453 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L453)

## functional · `::TEST`

<a id="gate-096476b702a51e36"></a> `Functional / maximum_half_host_propagate_NaN`。 `decltype(result)`、`cutlass::half_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 525 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L525)

<a id="gate-017931d3db2c0d0f"></a> `Functional / maximum_half_host_dont_propagate_NaN`。 `decltype(result)`、`cutlass::half_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 538 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L538)

## fused_moe_kernel_routine · `::run_routine`

<a id="gate-2cbdd48310df9c4e"></a> `size(gmem_tiled_copy_A)` 必须等于 `size(tiled_mma)`。 [flashinfer@0cb2bc9b 第 236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L236)

<a id="gate-db286af5c8a93a9d"></a> `size(gmem_tiled_copy_A)` 必须等于 `size(tiled_mma)`。 [flashinfer@0cb2bc9b 第 613 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L613)

<a id="gate-100782a4f33ebb22"></a> `size(gmem_tiled_copy_B)` 必须等于 `size(tiled_mma)`。 [flashinfer@0cb2bc9b 第 237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L237)

<a id="gate-36bc24adf75ab3cb"></a> `size(gmem_tiled_copy_B)` 必须等于 `size(tiled_mma)`。 [flashinfer@0cb2bc9b 第 614 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L614)

<a id="gate-1e2c6530b566b231"></a> `tOrInput 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L228)

<a id="gate-f820886459ba3386"></a> `tOrInput 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 610 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L610)

<a id="gate-4188e88b0f5d3cf3"></a> `tOrInput 的 mode 1 长度` 必须等于 `accum_gate 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 229 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L229)

<a id="gate-f2aa7775c0659fa2"></a> `tOrfc1 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L230)

<a id="gate-3e1d7998f9447e2f"></a> `tOrfc1 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 611 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L611)

<a id="gate-821fc70ab4802ace"></a> `tOrfc1 的 mode 1 长度` 必须等于 `accum_gate 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L231)

<a id="gate-8ca090b084671bc4"></a> `tOrfc1g 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L232)

<a id="gate-aaecb5c04e3061aa"></a> `tOrfc1g 的 mode 1 长度` 必须等于 `accum_gate 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L233)

<a id="gate-fdc8bc943855d509"></a> `tOsInput 的 mode 1 长度` 必须等于 `tOrInput_copy_view 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L244)

<a id="gate-928f1d910cd364b7"></a> `tOsInput 的 mode 1 长度` 必须等于 `tOrInput_copy_view 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L621)

<a id="gate-60b2a6ddbca16444"></a> `tOsfc1 的 mode 1 长度` 必须等于 `tOrfc1_copy_view 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L254)

<a id="gate-cac7c5f189737067"></a> `tOsfc1 的 mode 1 长度` 必须等于 `tOrfc1_copy_view 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 628 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L628)

<a id="gate-da760ed64e9b3da3"></a> `tOsfc1g 的 mode 1 长度` 必须等于 `tOrfc1g_copy_view 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 256 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L256)

<a id="gate-f920520afd32d643"></a> `tOrInput 的 mode 2 长度` 必须等于 `tOrfc1 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 234 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L234)

<a id="gate-6921e29f32586e9d"></a> `tOrInput 的 mode 2 长度` 必须等于 `tOrfc1 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L612)

<a id="gate-a079e7faff3c5205"></a> `tOrInput 的 mode 2 长度` 必须等于 `tOrfc1g 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L235)

<a id="gate-f7cb6f6ea8d385f9"></a> `tOsInput 的 mode 2 长度` 必须等于 `tOrInput_copy_view 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L245)

<a id="gate-da28e65cd2a19938"></a> `tOsInput 的 mode 2 长度` 必须等于 `tOrInput_copy_view 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 622 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L622)

<a id="gate-25913ae97f593229"></a> `tOsfc1 的 mode 2 长度` 必须等于 `tOrfc1_copy_view 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L255)

<a id="gate-e2e57e9b78cbf22d"></a> `tOsfc1 的 mode 2 长度` 必须等于 `tOrfc1_copy_view 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 629 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L629)

<a id="gate-798efa361c5ba0eb"></a> `tOsfc1g 的 mode 2 长度` 必须等于 `tOrfc1g_copy_view 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L257)

## fused_moe_kernel_traits · `Fused_Moe_Kernel_traits_sm80`

<a id="gate-cbe0cb173eacc382"></a> `Stages` 最小为 `2`。 [flashinfer@0cb2bc9b 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L172)

<a id="gate-e02fa2179fd35e10"></a> `TileK_` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L101)

<a id="gate-e073ca2f7e3c2f4b"></a> `TileM_` 可被 `16` 整除。 [flashinfer@0cb2bc9b 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L99)

<a id="gate-a238944584cfc08a"></a> `TileN_` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 100 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L100)

<a id="gate-c26dcf6c6e221fcd"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L154)

<a id="gate-4104f3ba34009718"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L157)

<a id="gate-e424b48baf846be2"></a> `size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{})` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L155)

<a id="gate-9f2389ebfc39aaff"></a> `size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{})` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L158)

<a id="gate-b6f30f95e66e793e"></a> `size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{})` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L156)

<a id="gate-8fe4949fd879b5e3"></a> `size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{})` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L159)

## gemm · `::BatchedGemm`

<a id="gate-79ff6fe5e8f39ba0"></a> 同时满足：（`TensorRefCollectionA::kRank` 必须等于 `2`）；（`TensorRefCollectionB::kRank` 必须等于 `2`）；（`TensorRefCollectionC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 318 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L318)

<a id="gate-e3ea2f594ff235dc"></a> 同时满足：（`TensorRefCollectionA::kRank` 必须等于 `2`）；（`TensorRefCollectionB::kRank` 必须等于 `2`）；（`TensorRefCollectionC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 318 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L318)

## gemm · `::compute_gemm`

<a id="gate-e57601ab2167c95f"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L83)

<a id="gate-367898b616da49ba"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L106)

<a id="gate-8e326c949fcada38"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L83)

<a id="gate-7cd12fd5108fbfa4"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L106)

## gemm · `::gemm`

<a id="gate-e5ea5e19d21f839a"></a> `decay_t<invoke_result_t<ALoadTransformOp`、`TypeA>>, TypeA` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 529 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L529)

<a id="gate-e95a191d010ee6dd"></a> `decay_t<invoke_result_t<BLoadTransformOp`、`TypeB>>, TypeB` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 531 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L531)

<a id="gate-58707236ba581686"></a> `A 的 mode 0 长度` 必须等于 `C 的 mode 0 长度`。 [cute-gemm@37f3a01e 第 218 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L218)

<a id="gate-5b663c47c282169c"></a> `A 的 mode 0 长度` 必须等于 `C 的 mode 0 长度`。 [cute-gemm@37f3a01e 第 246 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L246)

<a id="gate-a29c6f4816fc349e"></a> `A 的 mode 0 长度` 必须等于 `C 的 mode 0 长度`。 [cute-gemm@37f3a01e 第 445 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L445)

<a id="gate-68a5f4ceb055b854"></a> `A 的 mode 0 长度` 必须等于 `C 的 mode 0 长度`。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L218)

<a id="gate-9662fc5610754576"></a> `A 的 mode 0 长度` 必须等于 `C 的 mode 0 长度`。 [cutlass@e8ecfad7 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L246)

<a id="gate-2e9a13d973b3d9a4"></a> `A 的 mode 0 长度` 必须等于 `C 的 mode 0 长度`。 [cutlass@e8ecfad7 第 445 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L445)

<a id="gate-16b71267f47186a5"></a> `A 的 mode 0 长度` 必须等于 `C 的 mode 0 长度`。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L218)

<a id="gate-9ec481dd219b2c93"></a> `A 的 mode 0 长度` 必须等于 `C 的 mode 0 长度`。 [cutlass@f3fde583 第 246 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L246)

<a id="gate-10e51fea815cf998"></a> `A 的 mode 0 长度` 必须等于 `C 的 mode 0 长度`。 [cutlass@f3fde583 第 445 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L445)

<a id="gate-229027024a9c2032"></a> `B 的 mode 0 长度` 必须等于 `C 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 219 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L219)

<a id="gate-0c9da5a3359d48dc"></a> `B 的 mode 0 长度` 必须等于 `C 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 247 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L247)

<a id="gate-ace26aebc806ebd5"></a> `B 的 mode 0 长度` 必须等于 `C 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 446 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L446)

<a id="gate-62049b7465c85d76"></a> `B 的 mode 0 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@e8ecfad7 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L219)

<a id="gate-971b968b25645ebd"></a> `B 的 mode 0 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@e8ecfad7 第 247 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L247)

<a id="gate-48a990dbfc099f27"></a> `B 的 mode 0 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@e8ecfad7 第 446 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L446)

<a id="gate-e8b26991c4086bf6"></a> `B 的 mode 0 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@f3fde583 第 219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L219)

<a id="gate-88580851b14974d2"></a> `B 的 mode 0 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@f3fde583 第 247 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L247)

<a id="gate-4fbbae49b0ba8c19"></a> `B 的 mode 0 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@f3fde583 第 446 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L446)

<a id="gate-c09d0ffd08b7e72d"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）。 [cute-gemm@37f3a01e 第 220 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L220)

<a id="gate-db231530c7e6c1f2"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）。 [cute-gemm@37f3a01e 第 249 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L249)

<a id="gate-e08f8e58dc9ec08a"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）。 [cute-gemm@37f3a01e 第 448 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L448)

<a id="gate-effdfd3061ecc83d"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）。 [cutlass@e8ecfad7 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L220)

<a id="gate-8ee30485b2963eea"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）。 [cutlass@e8ecfad7 第 249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L249)

<a id="gate-dfedb3b5e0923ef3"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）。 [cutlass@e8ecfad7 第 448 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L448)

<a id="gate-45be69f1ef19533a"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）。 [cutlass@f3fde583 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L220)

<a id="gate-fbf66c07639f3a8e"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）。 [cutlass@f3fde583 第 249 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L249)

<a id="gate-1dfadacc8335ae2f"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）。 [cutlass@f3fde583 第 448 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L448)

<a id="gate-084473a019523aa9"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）；（`C 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`）。 [cute-gemm@37f3a01e 第 283 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L283)

<a id="gate-10578967d462169e"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）；（`C 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`）。 [cute-gemm@37f3a01e 第 409 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L409)

<a id="gate-f9934e01da1bf446"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）；（`C 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`）。 [cute-gemm@37f3a01e 第 482 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L482)

<a id="gate-985d045cf38657a5"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）；（`C 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`）。 [cutlass@e8ecfad7 第 283 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L283)

<a id="gate-7e8632c640b5669c"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）；（`C 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`）。 [cutlass@e8ecfad7 第 409 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L409)

<a id="gate-a5e5e1d1d192ae5a"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）；（`C 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`）。 [cutlass@e8ecfad7 第 483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L483)

<a id="gate-34878dd0232757fd"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）；（`C 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`）。 [cutlass@f3fde583 第 283 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L283)

<a id="gate-98c94725f5488b8e"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）；（`C 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`）。 [cutlass@f3fde583 第 409 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L409)

<a id="gate-1046baade8acf891"></a> 同时满足：（`C 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`）；（`C 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`）；（`C 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`）。 [cutlass@f3fde583 第 483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L483)

<a id="gate-9911157f1b2fe47e"></a> `A 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 0 长度`。 [cute-gemm@37f3a01e 第 521 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L521)

<a id="gate-d58cf1e6c70c51b2"></a> `B 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 522 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L522)

<a id="gate-68f83f6841e72129"></a> `A 的 mode 1 长度` 必须等于 `B 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 248 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L248)

<a id="gate-0f992b337ce47c53"></a> `A 的 mode 1 长度` 必须等于 `B 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 447 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L447)

<a id="gate-8ae70f557afc801d"></a> `A 的 mode 1 长度` 必须等于 `B 的 mode 1 长度`。 [cutlass@e8ecfad7 第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L248)

<a id="gate-3162b9fbe023bf30"></a> `A 的 mode 1 长度` 必须等于 `B 的 mode 1 长度`。 [cutlass@e8ecfad7 第 447 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L447)

<a id="gate-777508f1609d48d3"></a> `A 的 mode 1 长度` 必须等于 `B 的 mode 1 长度`。 [cutlass@f3fde583 第 248 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L248)

<a id="gate-611ce9988036cf47"></a> `A 的 mode 1 长度` 必须等于 `B 的 mode 1 长度`。 [cutlass@f3fde583 第 447 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L447)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
