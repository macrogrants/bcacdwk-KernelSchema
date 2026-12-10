# PORTABLE gemm · 编译时的形状与类型条件（20）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_with_reduction_tensor_op · `MmaWithReductionTensorOp`

<a id="gate-02e834f2c48a854f"></a> 以下任选一项：（`ElementB`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::bfloat16_t` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 153 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L153)

<a id="gate-43787b67812015c7"></a> 以下任选一项：（`ElementB`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::bfloat16_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L153)

<a id="gate-1a9d87508658fb20"></a> 以下任选一项：（`ElementB`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::bfloat16_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L153)

<a id="gate-daedb2ba3be1079d"></a> `InstructionShape`、`cutlass::gemm::GemmShape<16, 8, 16>` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 157 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L157)

<a id="gate-cfa8132434f34d65"></a> `InstructionShape`、`cutlass::gemm::GemmShape<16, 8, 16>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L157)

<a id="gate-88e5e57a11532dba"></a> `InstructionShape`、`cutlass::gemm::GemmShape<16, 8, 16>` 必须满足“类型相同”。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L157)

## moe_cute_util · `::util_copy`

<a id="gate-7f060c94d966a46e"></a> `D 的秩` 必须等于 `Int<3>{}`。 [flashinfer@0cb2bc9b 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L165)

<a id="gate-6f98973572fce460"></a> `S 的秩` 必须等于 `Int<3>{}`。 [flashinfer@0cb2bc9b 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L164)

<a id="gate-f3566eb365782b49"></a> `S 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`。 [flashinfer@0cb2bc9b 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L166)

<a id="gate-cc26d55d83921bf9"></a> `S 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L167)

<a id="gate-e323505e36bc3b5d"></a> `S 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L168)

## moe_cutlass_kernel · `::operator()`

<a id="gate-ae7baec0a8d72b85"></a> 当 `编译分支 defined(__CUDA_ARCH__)，编译分支 (__CUDA_ARCH__ >= 800) && (__CUDA_ARCH__ < 890)，编译分支 (__CUDA_ARCH__ >= 890) && (__CUDA_ARCH__ < 900)，编译分支 (__CUDA_ARCH__ >= 900)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 661 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cutlass_kernel.h#L661)

## moe_cutlass_kernel · `::run_kernel_`

<a id="gate-54f22c55cc10974f"></a> 以下任选一项：（同时满足：（`LayoutB`、`layout::RowMajor` 必须满足“类型相同”）；（`kInterleave` 必须等于 `1`））；（同时满足：（`LayoutB`、`layout::ColumnMajor` 必须满足“类型相同”）；（`kInterleave` 最小为 `1`））。 [flashinfer@0cb2bc9b 第 462 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cutlass_kernel.h#L462)

## moe_cutlass_kernel · `MoeFCGemm`

<a id="gate-148661f8237bbf2c"></a> `kTransposed` 必须为假。 [flashinfer@0cb2bc9b 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cutlass_kernel.h#L94)

## moe_gemm_kernels · `TmaWarpSpecializedGroupedGemmInput`

<a id="gate-5790c92c4e26a87b"></a> `cutlass::layout::ColumnMajor`、`TransposeLayoutTag<cutlass::layout::RowMajor>` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 74 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L74)

<a id="gate-de1b2c8be2f255c4"></a> `cutlass::layout::RowMajor`、`TransposeLayoutTag<cutlass::layout::ColumnMajor>` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 72 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L72)

## moe_gemm_template_dispatch · `::MoeGemmRunner<T, WeightType, OutputType, ScaleBiasType, IsMXFPX>::dispatchToArch`

<a id="gate-0340a5272e6b0678"></a> 当 `条件分支 (sm_ >= 75 && sm_ < 80)，前项的 else 分支，条件分支 (sm_ >= 80 && sm_ < 90)，条件分支 (!is_fp4)，条件分支 (use_fp8 &#124;&#124; use_w4afp8)，编译分支 defined(ENABLE_FP8)` 生效时，同时满足：（`OutputType`、`__nv_fp8_e4m3` 必须不满足“类型相同”）；（`OutputType`、`__nv_fp8_e5m2` 必须不满足“类型相同”）。 [flashinfer@0cb2bc9b 第 781 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L781)

<a id="gate-ecbc5e65e797e075"></a> `ScaleBiasType`、`OutputType` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 746 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L746)

## moe_gemm_template_dispatch · `::dispatch`

<a id="gate-5a7becf83532deac"></a> `Arch::kMinComputeCapability` 必须小于 `90`。 [flashinfer@0cb2bc9b 第 249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L249)

## moe_gemm_template_dispatch · `genericMoeGemmKernelLauncher::call`

<a id="gate-ca19576b392de7fa"></a> `arch::kMinComputeCapability` 必须小于 `90`。 [flashinfer@0cb2bc9b 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L104)

<a id="gate-3c4b28002f4d6447"></a> 当 `编译分支 defined(ENABLE_FP8)` 生效时，以下任选一项：（`T`、`__nv_bfloat16` 必须满足“类型相同”）；（`T`、`half` 必须满足“类型相同”）；（`T`、`__nv_fp8_e4m3` 必须满足“类型相同”）；（`T`、`__nv_fp8_e5m2` 必须满足“类型相同”）；（`T`、`float` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L80)

<a id="gate-69b5da3e2d1c6188"></a> 当 `编译分支 defined(ENABLE_FP8)，编译分支 defined(ENABLE_BF16)` 生效时，以下任选一项：（`T`、`__nv_bfloat16` 必须满足“类型相同”）；（`T`、`half` 必须满足“类型相同”）；（`T`、`float` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L87)

<a id="gate-0ed075265f8db218"></a> 当 `编译分支 defined(ENABLE_FP8)，编译分支 defined(ENABLE_BF16)，前项的 else 分支` 生效时，以下任选一项：（`T`、`half` 必须满足“类型相同”）；（`T`、`float` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L92)

## moe_gemm_template_dispatch_tma_ws · `::getDispatchFunctionForSM100`

<a id="gate-732bbfb7636b1edd"></a> 当 `条件分支 ((!is_block_scaled &#124;&#124; Arch::kMinComputeCapability == 103) && FUSION != EpilogueFusion::FINALIZE)，前项的 else 分支` 生效时，以下任选一项：（`FUSION` 必须等于 `EpilogueFusion::FINALIZE`）；（`Arch::kMinComputeCapability` 必须不同于 `103`）。 [flashinfer@0cb2bc9b 第 96 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L96)

## moe_gemm_tma_ws_launcher · `::deduce_layout_sf`

<a id="gate-66985d03b7299f3c"></a> 当 `条件分支 (FLAG && A)` 生效时，`typename GemmGrouped::GemmKernel::CollectiveMainloop::LayoutSFA`、`typename GemmGrouped::GemmKernel::CollectiveMainloop::LayoutSFB` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L76)

<a id="gate-becd511ded84a6c4"></a> 当 `条件分支 (FLAG && A)，前项的 else 分支，条件分支 (FLAG && !A)` 生效时，`typename GemmGrouped::GemmKernel::CollectiveMainloop::LayoutSFA`、`typename GemmGrouped::GemmKernel::CollectiveMainloop::LayoutSFB` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L83)

## moe_gemm_tma_ws_launcher · `SafeFP4`

<a id="gate-99740286631f23ac"></a> 当 `条件分支 (!COMPILE_HOPPER_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 90 && ArchTag::kMinComputeCapability < 100)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 100 && \ ArchTag::kMinComputeCapability < 120)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_SM120_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 120)，前项的 else 分支，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< \ ArchTag, MmaTileShape, ClusterShape, DYNAMIC_CGA, T>)` 生效时，以下任选一项：（`IsBlockScaled` 必须为假）；（`IsBlackwell` 必须为真）。 [flashinfer@0cb2bc9b 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L260)

<a id="gate-6fee466f43119a8c"></a> 当 `条件分支 (!COMPILE_HOPPER_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 90 && ArchTag::kMinComputeCapability < 100)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 100 && \ ArchTag::kMinComputeCapability < 120)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_SM120_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 120)，前项的 else 分支，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< \ ArchTag, MmaTileShape, ClusterShape, DYNAMIC_CGA, T>)` 生效时，以下任选一项：（`IsFP4` 必须为假）；（`IsBlackwell` 必须为真）。 [flashinfer@0cb2bc9b 第 251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L251)

## naive_ws_hgemm_sm8x · `WSHGEMMTraits`

<a id="gate-250c718604173f62"></a> `ProducerThread` 可被 `32` 整除。 [LeetCUDA@a7d8838d 第 50 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L50)

## numeric_conversion · `FastNumericArrayConverter<int8_t, float, N, Round>`

<a id="gate-f0624b359c8ea073"></a> `N` 可被 `4` 整除。 [cute-gemm@37f3a01e 第 3640 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3640)

<a id="gate-c5d4ae6503da0e33"></a> `N` 可被 `4` 整除。 [cutlass@f3fde583 第 7020 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L7020)

<a id="gate-c0b392c96eccae4a"></a> `N` 可被 `4` 整除。 [cutlass@df18f5e4 第 6904 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6904)

## numeric_conversion · `NumericArrayConverter`

<a id="gate-7f498ea805d954f0"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 776 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L776)

<a id="gate-ab87025ddfa9bece"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@f3fde583 第 856 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L856)

<a id="gate-36ca94d38eeab4d1"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 856 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L856)

## numeric_conversion · `NumericArrayConverter<T, T, N, Round, Transform>`

<a id="gate-659cf930462a49bd"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 816 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L816)

<a id="gate-c624d9b049407b07"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@f3fde583 第 896 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L896)

<a id="gate-f0951a6656e0a58d"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 896 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L896)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-8816e677dbd3edb2"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@f3fde583 第 6368 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6368)

<a id="gate-75635d04b1c96e86"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@df18f5e4 第 6252 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6252)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-ebd8fb4739b8660b"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cute-gemm@37f3a01e 第 3366 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3366)

<a id="gate-951b4677fda09188"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@f3fde583 第 6622 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6622)

<a id="gate-720c568d4eae1ef0"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@df18f5e4 第 6506 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6506)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-80fe802c7b7329aa"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@f3fde583 第 6502 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6502)

<a id="gate-80a4df08796e1f30"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@df18f5e4 第 6386 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6386)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-0505840e948ba294"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@f3fde583 第 6750 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6750)

<a id="gate-ef9a948ed122eebd"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@df18f5e4 第 6634 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6634)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, int8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-cbeefefcb63d992e"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cute-gemm@37f3a01e 第 3464 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3464)

<a id="gate-6b3188d106a7fc68"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@f3fde583 第 6844 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6844)

<a id="gate-8bac2487457488b8"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 6728 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6728)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, uint8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-9bc5d36958f85544"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cute-gemm@37f3a01e 第 3527 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3527)

<a id="gate-20c63cc499098ba5"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@f3fde583 第 6907 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6907)

<a id="gate-8af204e8ca29f733"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 6791 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6791)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-f92c0cfa54f06b0a"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@f3fde583 第 4528 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4528)

<a id="gate-261f8f56d4e091f2"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 4412 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4412)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-b6c641927b5dd562"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cute-gemm@37f3a01e 第 2617 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2617)

<a id="gate-ac3dc3b283d72dc9"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@f3fde583 第 4984 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4984)

<a id="gate-0ccae11c694fc31f"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 4868 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4868)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-617a060e0cbe5e21"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@f3fde583 第 4621 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4621)

<a id="gate-eb5937a9b266d523"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 4505 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4505)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-6e56538dbe30fd65"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@f3fde583 第 5198 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5198)

<a id="gate-f85dcfca0bf20f37"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 5082 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5082)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-8ac6c56575a12f64"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@f3fde583 第 4714 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4714)

<a id="gate-cd091714c41b6a60"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 4598 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4598)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-f9480e797127d0d1"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@f3fde583 第 5091 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5091)

<a id="gate-f6a109a02dcdbb64"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 4975 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4975)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-77203e2870dde49f"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@f3fde583 第 4807 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4807)

<a id="gate-379d394b19a99aa2"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 4691 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4691)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-8d0451b2ff51e2b0"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@f3fde583 第 5635 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5635)

<a id="gate-4ae2e61d1bd21ca8"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@df18f5e4 第 5519 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5519)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-9b6e622c1a202e6f"></a> `RegArray::kElements` 最大为 `4`。 [cute-gemm@37f3a01e 第 3029 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3029)

<a id="gate-c686edd5936c9091"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@f3fde583 第 5906 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5906)

<a id="gate-dd7b4165577436d6"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@df18f5e4 第 5790 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5790)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-8b4e349f55a6e21f"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@f3fde583 第 5773 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5773)

<a id="gate-560c34ddadb332a2"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@df18f5e4 第 5657 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5657)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-0ff740c7cc9b1df7"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@f3fde583 第 6046 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6046)

<a id="gate-024ea2923803345e"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@df18f5e4 第 5930 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5930)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, int8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-190db8f5fd13ca63"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cute-gemm@37f3a01e 第 3143 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3143)

<a id="gate-3939c0cbd8bd69af"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@f3fde583 第 6145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6145)

<a id="gate-41acbfe6463f3ffa"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 6029 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6029)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, uint8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-66d530d72295897b"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cute-gemm@37f3a01e 第 3254 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3254)

<a id="gate-e769262214828038"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@f3fde583 第 6256 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6256)

<a id="gate-b72fdc75a5399d37"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 6140 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6140)

## numeric_conversion · `NumericArrayConverter<float, cutlass::float_e2m1_t, N, Round>`

<a id="gate-c07bf62051643267"></a> `N` 可被 `8` 整除。 [cutlass@f3fde583 第 3756 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3756)

<a id="gate-e12408f935fca030"></a> `N` 可被 `8` 整除。 [cutlass@df18f5e4 第 3756 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3756)

## numeric_conversion · `NumericArrayConverter<float, cutlass::int4b_t, N, Round>::packed_convert_vec`

<a id="gate-0aca70595094b343"></a> 以下任选一项：（`offset` 必须等于 `0`）；（`offset` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 2730 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2730)

<a id="gate-8fc5efecef32afa4"></a> 以下任选一项：（`offset` 必须等于 `0`）；（`offset` 必须等于 `4`）。 [cutlass@f3fde583 第 5311 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5311)

<a id="gate-556680f2e6e441a0"></a> 以下任选一项：（`offset` 必须等于 `0`）；（`offset` 必须等于 `4`）。 [cutlass@df18f5e4 第 5195 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5195)

## numeric_conversion · `NumericArrayConverter<float, int8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-bbd1181bcaa9651b"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cute-gemm@37f3a01e 第 2842 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2842)

<a id="gate-b83a6a1e67281afe"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@f3fde583 第 5433 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5433)

<a id="gate-956c0e6dc1ca6e58"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 5317 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5317)

## numeric_conversion · `NumericArrayConverter<float, uint8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-b1746261f5de32d2"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cute-gemm@37f3a01e 第 2921 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2921)

<a id="gate-e20cdef54de2ce2c"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@f3fde583 第 5524 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5524)

<a id="gate-4edf2e9fcafc2544"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 5408 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5408)

## numeric_conversion · `NumericArrayConverter<float_e2m1_t, float, N, Round>`

<a id="gate-a759d08892204227"></a> `N` 可被 `8` 整除。 [cutlass@f3fde583 第 3941 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3941)

<a id="gate-2e26cc09b9058268"></a> `N` 可被 `8` 整除。 [cutlass@df18f5e4 第 3941 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3941)

## numeric_conversion · `NumericArrayConverter<int4b_t, int, N, Round>`

<a id="gate-93460b38bf28a0f8"></a> `N` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 2393 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2393)

<a id="gate-e4dac63535988db0"></a> `N` 可被 `8` 整除。 [cutlass@f3fde583 第 4187 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4187)

<a id="gate-1d9251e9a786743a"></a> `N` 可被 `8` 整除。 [cutlass@df18f5e4 第 4188 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4188)

## numeric_conversion · `NumericArrayConverter<int8_t, int, N, Round>`

<a id="gate-84906ad0dec172ed"></a> `N` 可被 `4` 整除。 [cute-gemm@37f3a01e 第 1155 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1155)

<a id="gate-f0fb42b9cbd9a100"></a> `N` 可被 `4` 整除。 [cutlass@f3fde583 第 1268 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1268)

<a id="gate-fdfd089011bb9116"></a> `N` 可被 `4` 整除。 [cutlass@df18f5e4 第 1268 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1268)

## numeric_conversion · `NumericArrayConverter<int8_t, int4b_t, N, Round>`

<a id="gate-4e6569c5088c08c9"></a> `N` 可被 `8` 整除。 [cutlass@f3fde583 第 4876 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4876)

<a id="gate-350e5c50f4e5b425"></a> `N` 可被 `8` 整除。 [cutlass@df18f5e4 第 4760 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4760)

## numeric_conversion · `NumericArrayConverter<uint4b_t, int, N, Round>`

<a id="gate-474a3771ceeaf8b0"></a> `N` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 2464 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2464)

<a id="gate-d84c5da5184ba3fe"></a> `N` 可被 `8` 整除。 [cutlass@f3fde583 第 4258 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4258)

<a id="gate-3672b190c25e9a9f"></a> `N` 可被 `8` 整除。 [cutlass@df18f5e4 第 4259 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4259)

## numeric_conversion · `NumericArrayConverter<uint8_t, int, N, Round>`

<a id="gate-fbe022583be41791"></a> `N` 可被 `4` 整除。 [cute-gemm@37f3a01e 第 1278 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1278)

<a id="gate-5fc6346f84661f9e"></a> `N` 可被 `4` 整除。 [cutlass@f3fde583 第 1391 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1391)

<a id="gate-e4483afc0d94bf59"></a> `N` 可被 `4` 整除。 [cutlass@df18f5e4 第 1391 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1391)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
