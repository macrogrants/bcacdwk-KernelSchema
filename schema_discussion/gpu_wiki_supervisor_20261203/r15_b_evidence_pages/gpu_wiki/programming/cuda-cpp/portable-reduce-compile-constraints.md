# PORTABLE reduce · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## agent_reduce · `AgentWarpReducePolicy`

<a id="gate-6eaa95f81e31ecbb"></a> `(BLOCK_THREADS % WARP_THREADS)` 必须等于 `0`。 [cccl@87686768 第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce.cuh#L130)

## block_reduce_raking · `BlockReduceRaking::Reduce`

<a id="gate-dd1ef10ac309bd8b"></a> 当 `条件分支 (WARP_SYNCHRONOUS)，前项的 else 分支，条件分支 (linear_tid < RAKING_THREADS)` 生效时，`RAKING_THREADS` 最大为 `warp_threads`。 [cccl@87686768 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking.cuh#L197)

## catch2_test_thread_reduce_partial · `catch2_test_thread_reduce_partial`

<a id="gate-eda636701daf045d"></a> `max_size` 必须大于 `4`。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/thread_reduce/catch2_test_thread_reduce_partial.cu#L116)

## catch2_test_warp_segmented_reduce · `params_t`

<a id="gate-9ac96eb22c133fc5"></a> 以下任选一项：（`segmented_mod` 必须等于 `reduce_mode::tail_flags`）；（`segmented_mod` 必须等于 `reduce_mode::head_flags`）。 [cccl@87686768 第 271 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L271)

<a id="gate-7b53212db69340d9"></a> 以下任选一项：（`segmented_mod` 必须等于 `reduce_mode::tail_flags`）；（`segmented_mod` 必须等于 `reduce_mode::head_flags`）。 [cccl@87686768 第 315 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L315)

## device_reduce · `::cudaError_t ArgMax`

<a id="gate-1f4c9236209002bf"></a> `requested_determinism_t`、`::cuda::execution::determinism::gpu_to_gpu_t` 必须不满足“类型相同”。 [cccl@87686768 第 1932 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L1932)

## device_reduce · `::cudaError_t ArgMin`

<a id="gate-f7cd3a1388af11eb"></a> `requested_determinism_t`、`::cuda::execution::determinism::gpu_to_gpu_t` 必须不满足“类型相同”。 [cccl@87686768 第 1169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L1169)

## device_reduce · `::cudaError_t Max`

<a id="gate-8bdd67aa29b73d36"></a> `requested_determinism_t`、`::cuda::execution::determinism::gpu_to_gpu_t` 必须不满足“类型相同”。 [cccl@87686768 第 1554 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L1554)

<a id="gate-8aea560cf9282d90"></a> 当 `编译分支 CCCL_SUPPRESS_NUMERIC_LIMITS_CHECK_IN_CUB_DEVICE_REDUCE_MIN_MAX` 生效时，`limits_t::is_specialized` 必须为真。 [cccl@87686768 第 1466 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L1466)

## device_reduce · `::cudaError_t Min`

<a id="gate-e3405bd2f386f543"></a> `requested_determinism_t`、`::cuda::execution::determinism::gpu_to_gpu_t` 必须不满足“类型相同”。 [cccl@87686768 第 919 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L919)

<a id="gate-7bd1d1a089caa605"></a> 当 `编译分支 CCCL_SUPPRESS_NUMERIC_LIMITS_CHECK_IN_CUB_DEVICE_REDUCE_MIN_MAX` 生效时，`limits_t::is_specialized` 必须为真。 [cccl@87686768 第 831 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L831)

## device_reduce · `::cudaError_t Reduce`

<a id="gate-0ff44b5776ab144d"></a> `supported` 必须为真。 [cccl@87686768 第 479 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L479)

## device_segmented_reduce · `DeviceSegmentedReduce::cudaError_t ArgMax`

<a id="gate-5fab82004dc0a385"></a> `OverrideOffsetT` 必须满足整型条件。 [cccl@87686768 第 1484 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L1484)

<a id="gate-4b9075c5053d937a"></a> `int`、`OutputKeyT` 必须满足“类型相同”。 [cccl@87686768 第 1476 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L1476)

<a id="gate-882276edb52ff7e0"></a> `int`、`output_key_t` 必须满足“类型相同”。 [cccl@87686768 第 1585 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L1585)

## device_segmented_reduce · `DeviceSegmentedReduce::cudaError_t ArgMin`

<a id="gate-4ea1a119a878d5f2"></a> `OverrideOffsetT` 必须满足整型条件。 [cccl@87686768 第 1023 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L1023)

<a id="gate-d6fd94ec86384b31"></a> `int`、`OutputKeyT` 必须满足“类型相同”。 [cccl@87686768 第 1015 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L1015)

<a id="gate-e70f3b2eff38fa07"></a> `int`、`output_key_t` 必须满足“类型相同”。 [cccl@87686768 第 1127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L1127)

## device_segmented_reduce · `DeviceSegmentedReduce::cudaError_t Max`

<a id="gate-1d0344cdc56349c6"></a> `OffsetT` 必须满足整型条件。 [cccl@87686768 第 1257 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L1257)

## device_segmented_reduce · `DeviceSegmentedReduce::cudaError_t Min`

<a id="gate-657cd01c002eac2b"></a> `OffsetT` 必须满足整型条件。 [cccl@87686768 第 793 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L793)

## device_segmented_reduce · `DeviceSegmentedReduce::cudaError_t Reduce`

<a id="gate-c00b32631f1a4928"></a> `OffsetT` 必须满足整型条件。 [cccl@87686768 第 198 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L198)

## device_segmented_reduce · `DeviceSegmentedReduce::cudaError_t Sum`

<a id="gate-b08b63d7b48d97bb"></a> `requested_determinism_t`、`::cuda::execution::determinism::gpu_to_gpu_t` 必须不满足“类型相同”。 [cccl@87686768 第 541 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L541)

<a id="gate-ba1759c45975ece8"></a> `OffsetT` 必须满足整型条件。 [cccl@87686768 第 408 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L408)

<a id="gate-509ef11367566311"></a> `OffsetT` 必须满足整型条件。 [cccl@87686768 第 544 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_reduce.cuh#L544)

## dispatch_fixed_size_segmented_reduce · `DispatchFixedSizeSegmentedReduce::InvokePasses`

<a id="gate-a21564ab570b7b72"></a> `small_items_per_tile` 必须小于 `medium_items_per_tile`。 [cccl@87686768 第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_fixed_size_segmented_reduce.cuh#L186)

## fuse_allreduce_rmsnorm_low_latency · `::getPackedLamportInit`

<a id="gate-7fc36b39796ba5e6"></a> `PackedType 的字节数 % T 的字节数` 必须等于 `0`。 [hpc-ops@383b07ad 第 151 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L151)

## fuse_allreduce_rmsnorm_low_latency · `::isNegZero`

<a id="gate-615d6002744c9204"></a> 当 `条件分支 (std::is_same_v<T, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat16> &#124;&#124; std::is_same_v<T, __nv_half>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [hpc-ops@383b07ad 第 144 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L144)

## fuse_allreduce_rmsnorm_low_latency · `::loadPackedVolatile`

<a id="gate-37990ec7668f0d90"></a> 当 `编译分支 __CUDACC__` 生效时，`PackedType 的字节数` 必须等于 `0`。 [hpc-ops@383b07ad 第 341 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L341)

## fuse_allreduce_rmsnorm_low_latency · `::negZero`

<a id="gate-277a8e37de30487d"></a> 当 `条件分支 (std::is_same_v<T, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat16> &#124;&#124; std::is_same_v<T, __nv_half>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [hpc-ops@383b07ad 第 132 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L132)

## fuse_allreduce_rmsnorm_low_latency · `::rmsNormLamport`

<a id="gate-b1cee26fd03c2027"></a> `T_IN`、`T_OUT` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 147 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.cu#L147)

## kernel_reduce · `::DeviceReduceKernel`

<a id="gate-9a1cfe211089f79a"></a> `typename AgentReduceT::TempStorage 的字节数` 最大为 `max_smem_per_block`。 [cccl@87686768 第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_reduce.cuh#L158)

## kernel_reduce · `::DeviceReduceSingleTileKernel`

<a id="gate-5c2c08d0cc221202"></a> `typename AgentReduceT::TempStorage 的字节数` 最大为 `max_smem_per_block`。 [cccl@87686768 第 251 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_reduce.cuh#L251)

## kernel_reduce · `::NondeterministicDeviceReduceAtomicKernel`

<a id="gate-aba398f8aebbc669"></a> `AccumT`、`double` 必须不满足“类型相同”。 [cccl@87686768 第 533 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_reduce.cuh#L533)

## reduce · `::cccl_device_reduce_build_ex`

<a id="gate-20e92b32cd5b0028"></a> `device_reduce_policy()(::cuda::arch_id{{CUB_PTX_ARCH / 10}})` 必须等于 `{7}`。 [cccl@87686768 第 277 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/reduce.cu#L277)

## reduce · `device_reduce_policy`

<a id="gate-17330ffb0676bc51"></a> `cub::detail::choose_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/reduce.cu#L41)

## reduceKernelUtils · `::batchWarpReduceSum`

<a id="gate-da489590568d7c4e"></a> 当 `编译分支 ENABLE_FP8` 生效时，`Packed 的字节数` 必须等于 `type 的字节数`。 [flashinfer@0cb2bc9b 第 170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/reduceKernelUtils.cuh#L170)

<a id="gate-b235b26727203736"></a> 当 `编译分支 ENABLE_FP8` 生效时，`Packed 的字节数` 必须等于 `type 的字节数`。 [flashinfer@0cb2bc9b 第 170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/reduceKernelUtils.cuh#L170)

## reduce_kernel · `FuncSumPostDiv`

<a id="gate-a3f419d15a9a4352"></a> `T(0)` 必须小于 `T(-1)`。 [nccl@1933fdd6 第 864 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L864)

## reduce_scatter · `RunWorkColl<ncclFuncReduceScatter, T, RedOp, NCCL_ALGO_COLLNET_DIRECT, NCCL_PROTO_SIMPLE>::Scatterer::operator()`

<a id="gate-34d4ad8b0212e5de"></a> 以下任选一项：（`MaxDsts` 最大为 `1`）；（`MaxSrcs` 最大为 `1`）。 [nccl@1933fdd6 第 365 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_scatter.h#L365)

<a id="gate-5ee330b6e2f90380"></a> `SlicePerChunk` 必须等于 `1`。 [nccl@1933fdd6 第 364 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_scatter.h#L364)

## reduce_scatter · `RunWorkColl<ncclFuncReduceScatter, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::Scatterer::operator()`

<a id="gate-4337b5f16cc2ec94"></a> 以下任选一项：（`MaxDsts` 最大为 `1`）；（`MaxSrcs` 最大为 `1`）。 [nccl@1933fdd6 第 158 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_scatter.h#L158)

<a id="gate-3bf736944e07b956"></a> `SlicePerChunk` 必须等于 `1`。 [nccl@1933fdd6 第 157 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_scatter.h#L157)

## segmented_reduce · `::cccl_device_segmented_reduce_build_ex`

<a id="gate-5864c387d0fe803f"></a> `device_segmented_reduce_policy()(::cuda::arch_id{{CUB_PTX_ARCH / 10}})` 必须等于 `{9}`。 [cccl@87686768 第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/segmented_reduce.cu#L217)

## segmented_reduce · `device_segmented_reduce_policy`

<a id="gate-c85a2f62d394c076"></a> `OffsetT 的字节数` 必须等于 `::cuda::std::uint64_t 的字节数`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/segmented_reduce.cu#L46)

<a id="gate-306cb1ab0dd18508"></a> `cub::detail::choose_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/segmented_reduce.cu#L42)

## tensor_reduce · `::batch_reduce`

<a id="gate-097344df963fcb8c"></a> `src 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 69 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_reduce.hpp#L69)

## test_segmented_reduce · `SegmentedReduce_LargeNumSegments_Fixture_Tag`

<a id="gate-831f07db14d8ca58"></a> `n_segments_over_int_max` 必须大于 `INT_MAX`。 [cccl@87686768 第 751 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_segmented_reduce.cpp#L751)

<a id="gate-b8938e8cea32db12"></a> `n_segments_under_int_max` 必须小于 `INT_MAX`。 [cccl@87686768 第 748 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_segmented_reduce.cpp#L748)

## thread_reduce · `::ThreadReduceSimd`

<a id="gate-fdccbbd4a5b21a3e"></a> 当 `编译分支 _CCCL_DOXYGEN_INVOKED` 生效时，`simd_ratio` 必须等于 `2`。 [cccl@87686768 第 353 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_reduce.cuh#L353)

## trtllm_allreduce · `::lamport_style_one_shot_all_reduce_norm_kernel`

<a id="gate-08e5f9ea528d4288"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDA_ARCH__ < 1200))` 生效时，`RanksPerNode` 最大为 `MAX_RANKS_PER_NODE`。 [flashinfer@0cb2bc9b 第 713 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L713)

## trtllm_allreduce_fusion · `::__forceinline__ vec_t<T, VEC_SIZE> allreduce_sum`

<a id="gate-b8e6ddd44baea2b3"></a> 当 `条件分支 (Fp32Acc)` 生效时，`T`、`float` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 1285 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1285)

## trtllm_allreduce_fusion · `::cvt_quant_to_fp4_get_sf_out_offset`

<a id="gate-f37e515e994f8c0a"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)` 生效时，以下任选一项：（`CVT_FP4_NUM_THREADS_PER_SF` 必须等于 `1`）；（`CVT_FP4_NUM_THREADS_PER_SF` 必须等于 `2`）。 [flashinfer@0cb2bc9b 第 494 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L494)

## trtllm_allreduce_fusion · `FusedOp::operator()`

<a id="gate-326b9b3f6cfb5531"></a> 当 `条件分支 (GetQuantType<Pattern> == QuantType::kFP8)，前项的 else 分支，条件分支 (GetQuantType<Pattern> == QuantType::kPerTokenGroupFP8Packed)，前项的 else 分支` 生效时，`GetQuantType<Pattern>` 必须等于 `QuantType::kNone`。 [flashinfer@0cb2bc9b 第 1146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1146)

## trtllm_mnnvl_allreduce · `::PackedVec<PackedType, T> reduceLamportRanksChunked`

<a id="gate-e7e7085d59ec5949"></a> `WorldSize` 可被 `kRankChunk` 整除。 [flashinfer@0cb2bc9b 第 548 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L548)

<a id="gate-bdd5d39e9a2761d1"></a> `kRankChunk` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 547 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L547)

## trtllm_mnnvl_allreduce · `::PackedVec<PackedType, T> reduceOneshotDeterministic`

<a id="gate-90ae89cb8ee6cbdf"></a> `LocalRank` 必须小于 `WorldSize`。 [flashinfer@0cb2bc9b 第 526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L526)

## trtllm_mnnvl_allreduce · `::VolatilePackedLoad<PackedType> loadPackedVolatile`

<a id="gate-4f3488d127147262"></a> `PackedType 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 409 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L409)

## trtllm_mnnvl_allreduce · `::getPackedLamportInit`

<a id="gate-6ce84c945e6d03c9"></a> `PackedType 的字节数 % T 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L182)

## trtllm_mnnvl_allreduce · `::isNegZero`

<a id="gate-56bb28918820d522"></a> 当 `条件分支 (std::is_same_v<T, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat16> &#124;&#124; std::is_same_v<T, __nv_half>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L175)

## trtllm_mnnvl_allreduce · `::negZero`

<a id="gate-98e87e9fb260a382"></a> 当 `条件分支 (std::is_same_v<T, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat16> &#124;&#124; std::is_same_v<T, __nv_half>)，前项的 else 分支` 生效时，`T 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L155)

## trtllm_mnnvl_allreduce · `::oneshotAllreduceFusionKernel`

<a id="gate-55cd7582c8580cfa"></a> 以下任选一项：（`QType` 必须等于 `QuantType::kNone`）；（`RMSNormFusion` 必须为真）。 [flashinfer@0cb2bc9b 第 822 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L822)

## trtllm_mnnvl_allreduce · `::quant_fp8`

<a id="gate-846e03edf4ba4552"></a> 以下任选一项：（`ELTS_PER_THREAD` 必须等于 `8`）；（`ELTS_PER_THREAD` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L771)

## trtllm_mnnvl_allreduce · `::quant_nvfp4`

<a id="gate-fb92f7e495644d80"></a> 当 `编译分支 CUDA_VERSION >= 12080` 生效时，同时满足：（`ELTS_PER_THREAD` 必须等于 `8`）；（以下任选一项：（`T`、`half` 必须满足“类型相同”）；（`T`、`__nv_bfloat16` 必须满足“类型相同”））。 [flashinfer@0cb2bc9b 第 790 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L790)

## trtllm_mnnvl_allreduce · `::waitOneshotRemoteRanks`

<a id="gate-5277532f05735f84"></a> `LocalRank` 必须小于 `WorldSize`。 [flashinfer@0cb2bc9b 第 510 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L510)

## trtllm_moe_allreduce_fusion · `::cvt_quant_to_fp4_get_sf_out_offset`

<a id="gate-0efc929ec6d97b15"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)` 生效时，以下任选一项：（`CVT_FP4_NUM_THREADS_PER_SF` 必须等于 `1`）；（`CVT_FP4_NUM_THREADS_PER_SF` 必须等于 `2`）。 [flashinfer@0cb2bc9b 第 472 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L472)

## vllm_custom_all_reduce · `packed_t`

<a id="gate-97ca82de329bf883"></a> `alignof(IPC_KEY)` 必须等于 `alignof(cudaIpcMemHandle_t)`。 [flashinfer@0cb2bc9b 第 292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L292)

<a id="gate-6c220ef01f262739"></a> `IPC_KEY 的字节数` 必须等于 `cudaIpcMemHandle_t 的字节数`。 [flashinfer@0cb2bc9b 第 291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L291)

## vllm_custom_all_reduce · `vllm_custom_all_reduce`

<a id="gate-6b1507a4f0da54c2"></a> `void* 的字节数` 必须等于 `fptr_t 的字节数`。 [flashinfer@0cb2bc9b 第 15 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/vllm_custom_all_reduce.cu#L15)

## warp_reduce · `WarpReduce`

<a id="gate-2c99802c861e663d"></a> 同时满足：（`LogicalWarpThreads` 最小为 `1`）；（`LogicalWarpThreads` 最大为 `detail::warp_threads`）。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_reduce.cuh#L133)

## warp_reduce_shfl · `::reduce_op_sync`

<a id="gate-4c905b6160908ba3"></a> `T` 必须满足整型条件。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_shfl.cuh#L47)

<a id="gate-8ce8b5b9f4cbbccc"></a> `T 的字节数` 最大为 `unsigned 的字节数`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_shfl.cuh#L48)

[返回PORTABLE reduce 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
