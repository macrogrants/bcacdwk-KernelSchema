# PORTABLE primitives · 编译时的形状与类型条件（15）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mixed_dtype_utils · `packed_scale_t`

<a id="gate-b0a3d084084995fa"></a> `sizeof_bits_v<ElementScale>` 必须等于 `8`。 [cutlass@e8ecfad7 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L182)

<a id="gate-eafbb935580f77a6"></a> `sizeof_bits_v<T>` 必须等于 `8`。 [cutlass@147f5673 第 181 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L181)

## moeAlltoAllKernels · `::vectorized_combine_impl`

<a id="gate-3e03676d2a1fac5b"></a> 当 `条件分支 (QuantMode == MoeA2ACombineQuantMode::NONE)，前项的 else 分支，条件分支 (QuantMode == MoeA2ACombineQuantMode::MXFP8)` 生效时，`elems_per_vec` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 789 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L789)

<a id="gate-ff5ff564a642ec0f"></a> 当 `条件分支 (QuantMode == MoeA2ACombineQuantMode::NONE)，前项的 else 分支，条件分支 (QuantMode == MoeA2ACombineQuantMode::MXFP8)，前项的 else 分支，条件分支 (QuantMode == MoeA2ACombineQuantMode::NVFP4 &#124;&#124; QuantMode == MoeA2ACombineQuantMode::MXFP4)` 生效时，以下任选一项：（`elems_per_vec` 必须等于 `8`）；（`elems_per_vec` 必须等于 `16`）。 [flashinfer@0cb2bc9b 第 795 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L795)

## moeTopKFuncs · `::reduceTopK`

<a id="gate-b4048b23cba05d51"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`K` 必须小于 `kWARP_SIZE`。 [flashinfer@0cb2bc9b 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L161)

<a id="gate-de679ad62613e8f4"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`K` 必须小于 `kWARP_SIZE`。 [flashinfer@0cb2bc9b 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L215)

<a id="gate-bd8384cef3f2467a"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`K` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L160)

<a id="gate-80b2697be5393752"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`K` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L214)

<a id="gate-639a167b7da06474"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`N` 最大为 `16`。 [flashinfer@0cb2bc9b 第 217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L217)

<a id="gate-de4a9716589ab957"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，以下任选一项：（`N` 最大为 `4`）；（`N` 可被 `4` 整除）。 [flashinfer@0cb2bc9b 第 218 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L218)

<a id="gate-1631e2646b1959bd"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`N` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L216)

## moeTopKFuncs · `::reduceTopKFunc`

<a id="gate-bd9f0ae890a02c0d"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`K` 必须小于 `kWARP_SIZE`。 [flashinfer@0cb2bc9b 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L180)

<a id="gate-5f2857ed27a383bd"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`K` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L179)

<a id="gate-a23493ad41d2dddc"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`N` 必须小于 `5`。 [flashinfer@0cb2bc9b 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L182)

<a id="gate-8276d727c24296e3"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，`N` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L181)

## moeTopKFuncs · `TopKRedType`

<a id="gate-1939458145d658d9"></a> 当 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H` 生效时，以下任选一项：（`T`、`float` 必须满足“类型相同”）；（`T`、`half` 必须满足“类型相同”）；（`T`、`__nv_bfloat16` 必须满足“类型相同”）；（`T`、`int` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 38 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L38)

## moe_bgmv_impl · `::moe_bgmv_expand_sliced`

<a id="gate-e7a4f6f24bca2bb4"></a> `feat_in` 可被 `vec_size` 整除。 [flashinfer@0cb2bc9b 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L389)

## moe_kernels · `CutlassMoeFCRunner`

<a id="gate-d99da0d1d04d94d3"></a> 当 `编译分支 defined(ENABLE_FP4)` 生效时，`BackBoneType`、`__nv_fp4_e2m1` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 594 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L594)

<a id="gate-af0fde4bbf4d29fe"></a> 当 `编译分支 defined(ENABLE_FP8)` 生效时，`BackBoneType`、`__nv_fp8_e4m3` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 580 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L580)

<a id="gate-aeb49027ddcd6757"></a> 当 `编译分支 defined(ENABLE_FP4)` 生效时，`OutputType`、`__nv_fp4_e2m1` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 596 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L596)

<a id="gate-a951643642d9509d"></a> 当 `编译分支 defined(ENABLE_FP8)` 生效时，`OutputType`、`__nv_fp8_e4m3` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 582 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L582)

<a id="gate-cb415872b1ca88a8"></a> `OutputType`、`BackBoneType` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 613 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L613)

<a id="gate-4394dd0e2d7f11da"></a> 以下任选一项：（`T`、`WeightType` 必须满足“类型相同”）；（`T`、`float` 必须不满足“类型相同”）。 [flashinfer@0cb2bc9b 第 621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L621)

## move.pass · `::mixin_accessor`

<a id="gate-64cc66f8d3789a73"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/move.pass.cpp#L90)

<a id="gate-ee1073fda2b29590"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/move.pass.cpp#L107)



<a id="gate-8d96a35d0ec7f75f"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/move.pass.cpp#L90)

<a id="gate-01cf1ca24a05178c"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/move.pass.cpp#L107)

## move.pass · `::test_mdspan_types`

<a id="gate-bf66b9576fe1fbb2"></a> `cuda::std::is_trivially_move_assignable<MDS>::value` 必须等于 `(cuda::std::is_trivially_move_assignable<H>::value && cuda::std::is_trivially_move_assignable<M>::value && cuda::std::is_trivially_move_assignable<A>::value)`。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/move.pass.cpp#L42)


<a id="gate-a1e1477cd1803f5a"></a> `cuda::std::is_trivially_move_assignable<MDS>::value` 必须等于 `(cuda::std::is_trivially_move_assignable<H>::value && cuda::std::is_trivially_move_assignable<M>::value && cuda::std::is_trivially_move_assignable<A>::value)`。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/move.pass.cpp#L42)

<a id="gate-41b1bf733a18ca4f"></a> `cuda::std::is_trivially_move_assignable<MDS>::value` 必须等于 `(cuda::std::is_trivially_move_assignable<H>::value && cuda::std::is_trivially_move_assignable<M>::value && cuda::std::is_trivially_move_assignable<A>::value)`。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/move.pass.cpp#L41)

<a id="gate-a473bd8ec63e4670"></a> `cuda::std::is_trivially_move_assignable_v<MDS>` 必须等于 `(cuda::std::is_trivially_move_assignable_v<H> && cuda::std::is_trivially_move_assignable_v<M> && cuda::std::is_trivially_move_assignable_v<A>)`。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/move.pass.cpp#L43)

## mul_hi.pass · `::test_type`

<a id="gate-12b4105da25d46bd"></a> `T`、`decltype(cuda::mul_hi(T{}, T{}))` 必须满足“类型相同”。 [cccl@87686768 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/mul_hi.pass.cpp#L25)

## murmurhash3 · `::::cuda::std::uint32_t __fmix32`

<a id="gate-49bc1f863dc86584"></a> 当 `编译分支 _CUDAX___CUCO___HASH_FUNCTIONS_MURMURHASH3_CUH` 生效时，`_Key 的字节数` 必须等于 `4`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hash_functions/murmurhash3.cuh#L52)

## murmurhash3 · `::::cuda::std::uint64_t __fmix64`

<a id="gate-f60f95aa7fd4948b"></a> 当 `编译分支 _CUDAX___CUCO___HASH_FUNCTIONS_MURMURHASH3_CUH，编译分支 _CCCL_HAS_INT128()` 生效时，`_Key 的字节数` 必须等于 `8`。 [cccl@87686768 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hash_functions/murmurhash3.cuh#L67)

## native_hierarchy_query_signatures.compile.pass · `::test_query_as_signatures`

<a id="gate-c29432cd72fde85a"></a> `ExtentsRet`、`decltype(cuda::thread_level::extents_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L62)

<a id="gate-5d8eb5b97c316ce3"></a> `ExtentsRet`、`decltype(cuda::warp_level::extents_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L57)

<a id="gate-30681afc3abc4f7c"></a> `T`、`decltype(cuda::block_level::count_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L60)

<a id="gate-2471d561e95c23e8"></a> `T`、`decltype(cuda::block_level::rank_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L68)

<a id="gate-d8ee09d8b6065422"></a> `T`、`decltype(cuda::cluster_level::count_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L61)

<a id="gate-59422827af6ecc8c"></a> `T`、`decltype(cuda::cluster_level::rank_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L70)

<a id="gate-93001c2e8030cc4b"></a> `T`、`decltype(cuda::thread_level::count_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L66)

<a id="gate-9ebad26304119c6b"></a> `T`、`decltype(cuda::thread_level::rank_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L75)

<a id="gate-b1405700f2c1bdca"></a> `T`、`decltype(cuda::warp_level::count_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L61)

<a id="gate-68dcb1b70c83b12a"></a> `T`、`decltype(cuda::warp_level::rank_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L69)

<a id="gate-9a2453315cda6da0"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::block_level::dims_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L52)

<a id="gate-0fa911f32be7af47"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::block_level::index_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L64)

<a id="gate-cb429e973a1a601e"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::cluster_level::dims_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L52)

<a id="gate-e78abd30954774fd"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::cluster_level::index_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L65)

<a id="gate-e764cc72ec013da2"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::thread_level::dims_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L56)

<a id="gate-594a635d5684a221"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::thread_level::index_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L70)

<a id="gate-251f169e4e40c37b"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::warp_level::dims_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L52)

<a id="gate-9c4869e761197e14"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::warp_level::index_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L65)

<a id="gate-7747e0a3234af93c"></a> `cuda::std::dims<3`、`T>, decltype(cuda::block_level::extents_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L56)

<a id="gate-903b5f54afb9676a"></a> `cuda::std::dims<3`、`T>, decltype(cuda::cluster_level::extents_as<T>(level))` 必须满足“类型相同”。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L57)

## native_hierarchy_query_signatures.compile.pass · `::test_query_signatures`

<a id="gate-bea1b5975a79fed9"></a> `ExtentsRet`、`decltype(cuda::thread_level::extents(level))` 必须满足“类型相同”。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L35)

<a id="gate-ca960594e04c6be1"></a> `ExtentsRet`、`decltype(cuda::warp_level::extents(level))` 必须满足“类型相同”。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L32)

<a id="gate-507a970398951748"></a> `cuda::hierarchy_query_result<cuda::std::size_t>`、`decltype(cuda::block_level::static_dims(level))` 必须满足“类型相同”。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L26)

<a id="gate-77f2ca67cf3eaa98"></a> `cuda::hierarchy_query_result<cuda::std::size_t>`、`decltype(cuda::cluster_level::static_dims(level))` 必须满足“类型相同”。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L26)

<a id="gate-6d8128b6c7abfe17"></a> `cuda::hierarchy_query_result<cuda::std::size_t>`、`decltype(cuda::thread_level::static_dims(level))` 必须满足“类型相同”。 [cccl@87686768 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L27)

<a id="gate-797b6eca51b8df0e"></a> `cuda::hierarchy_query_result<cuda::std::size_t>`、`decltype(cuda::warp_level::static_dims(level))` 必须满足“类型相同”。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L26)

<a id="gate-5157afe8a3c89703"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::block_level::dims(level))` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L22)

<a id="gate-9f7405251ac51668"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::block_level::index(level))` 必须满足“类型相同”。 [cccl@87686768 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L39)

<a id="gate-3e2bbd88ec00c897"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::cluster_level::dims(level))` 必须满足“类型相同”。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L21)

<a id="gate-5cbc66e3163dc940"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::cluster_level::index(level))` 必须满足“类型相同”。 [cccl@87686768 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L39)

<a id="gate-c27b848ff6725c04"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::thread_level::dims(level))` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L22)

<a id="gate-2844ff465c14649f"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::thread_level::index(level))` 必须满足“类型相同”。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L43)

<a id="gate-1127f455de13f5f6"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::warp_level::dims(level))` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L22)

<a id="gate-efe2ce64ebc4aa74"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::warp_level::index(level))` 必须满足“类型相同”。 [cccl@87686768 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L40)

<a id="gate-9690108aa6905f6c"></a> `cuda::std::dims<3`、`unsigned>, decltype(cuda::block_level::extents(level))` 必须满足“类型相同”。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L31)

<a id="gate-7a4533b61875b731"></a> `cuda::std::dims<3`、`unsigned>, decltype(cuda::cluster_level::extents(level))` 必须满足“类型相同”。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L31)

<a id="gate-e37786ea92329857"></a> `cuda::std::size_t`、`decltype(cuda::block_level::count(level))` 必须满足“类型相同”。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L35)

<a id="gate-01d5afb966e888ce"></a> `cuda::std::size_t`、`decltype(cuda::block_level::rank(level))` 必须满足“类型相同”。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L44)

<a id="gate-be531170a2d2b62b"></a> `cuda::std::size_t`、`decltype(cuda::cluster_level::count(level))` 必须满足“类型相同”。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L35)

<a id="gate-c3d0089fee68ab93"></a> `cuda::std::size_t`、`decltype(cuda::cluster_level::rank(level))` 必须满足“类型相同”。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L44)

<a id="gate-fc3789bb4c082cde"></a> `cuda::std::size_t`、`decltype(cuda::thread_level::count(level))` 必须满足“类型相同”。 [cccl@87686768 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L39)

<a id="gate-bf0b6ae92a8e456f"></a> `cuda::std::size_t`、`decltype(cuda::thread_level::rank(level))` 必须满足“类型相同”。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L48)

<a id="gate-db5235a33de24f9a"></a> `cuda::std::size_t`、`decltype(cuda::warp_level::count(level))` 必须满足“类型相同”。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L36)

<a id="gate-1a43e66cba8921a8"></a> `cuda::std::size_t`、`decltype(cuda::warp_level::rank(level))` 必须满足“类型相同”。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L44)

## native_type.pass · `::test_fp_native_type`

<a id="gate-0f9eaf186a90817c"></a> `T`、`cuda::std::__fp_native_type_t<format>` 必须满足“类型相同”。 [cccl@87686768 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/native_type.pass.cpp#L27)

<a id="gate-a9dc89d45b1cbbfd"></a> `T> == !cuda::std::__fp_has_native_type_v<format` 必须满足void 类型条件。 [cccl@87686768 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/native_type.pass.cpp#L28)

## neg.pass · `::test_fp_neg`

<a id="gate-b9b9f686f58e9d6b"></a> `decltype(cuda::std::__fp_neg(T{}))`、`T` 必须满足“类型相同”。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/arithmetic/neg.pass.cpp#L21)

## neg.pass · `::test_type`

<a id="gate-1fbe4990a9c24664"></a> `decltype(cuda::neg(T{}))`、`T` 必须满足“类型相同”。 [cccl@87686768 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/neg.pass.cpp#L27)

## no_sat.pass · `::test_fp_no_sat_overflow_handler`

<a id="gate-b17c6e599f81d171"></a> `decltype(Handler::__handle_overflow<T>())`、`T` 必须满足“类型相同”。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/no_sat.pass.cpp#L30)

<a id="gate-9cbf472bf60b93d7"></a> `decltype(Handler::__handle_underflow<T>())`、`T` 必须满足“类型相同”。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/no_sat.pass.cpp#L31)

## no_unique_address.pass · `::test`

<a id="gate-ddda6efb0585d076"></a> `strided_slice 的字节数` 必须等于 `ExpectedSize`。 [cccl@87686768 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/submdspan/no_unique_address.pass.cpp#L25)

## nvrtc_contraction · `ifndef CUDA_INCLUDE_DIR`

<a id="gate-489e918c07f96dfa"></a> 当 `编译分支 CUDA_INCLUDE_DIR` 生效时，`0` 必须为真。 [cutlass@e8ecfad7 第 43 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_contraction.cu#L43)

## nvrtc_options · `if defined(NVRTC_ONLY_MACRO)`

<a id="gate-0fc5a6a7f90e0612"></a> 当 `编译分支 defined(NVRTC_ONLY_MACRO)` 生效时，`NVRTC_ONLY_MACRO` 必须等于 `42`。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvrtcc/test/nvrtcc_options/nvrtc_options.cu#L24)

## output_ordering.pass · `::test`

<a id="gate-9948217ad2d0d870"></a> `exec::__requirement`、`exec::output_ordering::sorted_t` 必须满足“为后者的基类”。 [cccl@87686768 第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/output_ordering.pass.cpp#L16)

<a id="gate-a1293bd5fd46dc76"></a> `exec::__requirement`、`exec::output_ordering::unsorted_t` 必须满足“为后者的基类”。 [cccl@87686768 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/output_ordering.pass.cpp#L17)

<a id="gate-3b7414cb58221cae"></a> `decltype(exec::output_ordering::__get_output_ordering(exec::output_ordering::sorted))`、`exec::output_ordering::sorted_t` 必须满足“类型相同”。 [cccl@87686768 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/output_ordering.pass.cpp#L19)

<a id="gate-2cb0ec7741e5a289"></a> `decltype(exec::output_ordering::__get_output_ordering(exec::output_ordering::unsorted))`、`exec::output_ordering::unsorted_t` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/output_ordering.pass.cpp#L22)

## overflow_cast.pass · `::test_type`

<a id="gate-f66cd000c8ce9b10"></a> `decltype(cuda::overflow_cast<To>(From{}))`、`cuda::overflow_result<To>` 必须满足“类型相同”。 [cccl@87686768 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_cast.pass.cpp#L28)

## overflow_result.pass · `::test_type`

<a id="gate-1feacb28be110052"></a> `cuda::overflow_result<T>`、`bool` 必须不满足“可转换到后者”。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L55)

<a id="gate-4bba4bbc02fc0e92"></a> `decltype(r.overflow)`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L42)

<a id="gate-bc83a57d0cd699c2"></a> `decltype(r.value)`、`T` 必须满足“类型相同”。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L41)

<a id="gate-adfb2f107299123b"></a> 当 `编译分支 TEST_COMPILER(NVRTC)，前项的 else 分支` 生效时，`offsetof(cuda::overflow_result<T>, overflow)` 必须大于 `offsetof(cuda::overflow_result<T>, value)`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L49)

<a id="gate-a24e10a4758e58a9"></a> 当 `编译分支 TEST_COMPILER(NVRTC)，前项的 else 分支` 生效时，`offsetof(cuda::overflow_result<T>, value)` 必须等于 `0`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L48)

## packed_stride · `::cute::Stride<IntT, cute::Int<1>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-515a50c0a1af9b70"></a> `RankT_` 最小为 `3u`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L156)

<a id="gate-24292285f318e8b9"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L154)

## packed_stride · `::cute::Stride<IntT, cute::Int<1>, int64_t> make_cute_packed_stride`

<a id="gate-b80e23f18ae8b41f"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L79)

## packed_stride · `::cute::Stride<IntT, cute::Int<1>> make_cute_packed_stride`

<a id="gate-a7928f190620f446"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 53 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L53)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT, IntT, IntT>> make_cute_packed_stride`

<a id="gate-7a25c0546c9c0e95"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 279 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L279)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT, IntT>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-9c33f6072931de76"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 470 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L470)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT, IntT>> make_cute_packed_stride`

<a id="gate-0adad73f73527e7a"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L259)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-dc12663adc577969"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L451)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT>> make_cute_packed_stride`

<a id="gate-639ecfa239a6fee1"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L241)

## packed_stride · `::cute::Stride<StrideIntT, cute::Int<1>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-dca35e7c6cf91cd4"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L119)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
