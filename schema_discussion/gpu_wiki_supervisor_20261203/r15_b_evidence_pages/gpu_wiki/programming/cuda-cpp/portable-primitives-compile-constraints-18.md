# PORTABLE primitives · 编译时的形状与类型条件（18）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## properties.pass · `::test_mdspan_types`


<a id="gate-394c12a16049632b"></a> `decltype(m.is_exhaustive())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L169)

<a id="gate-e1303d4486c4f703"></a> `decltype(m.is_exhaustive())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 173 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L173)

<a id="gate-2eab189e291d6ae2"></a> `decltype(m.is_exhaustive())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L175)

<a id="gate-a13cc493264d66c1"></a> `decltype(m.is_strided())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L170)


<a id="gate-a5e974428f92f4c2"></a> `decltype(m.is_strided())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L170)

<a id="gate-66b8c82603b48d77"></a> `decltype(m.is_strided())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L174)

<a id="gate-8c541cc0bb120edb"></a> `decltype(m.is_strided())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L176)

<a id="gate-bbffe1e422023629"></a> `decltype(m.is_unique())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 168 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L168)


<a id="gate-f0acd74d7e8cc1a9"></a> `decltype(m.is_unique())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 168 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L168)

<a id="gate-dfa13fce988fe378"></a> `decltype(m.is_unique())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L172)

<a id="gate-e08c2886babd9177"></a> `decltype(m.is_unique())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L174)

<a id="gate-84dfac3a424ff004"></a> `decltype(m.mapping())`、`const M&` 必须满足“类型相同”。 [cccl@87686768 第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L161)


<a id="gate-65ba8d6db26ddf1f"></a> `decltype(m.mapping())`、`const M&` 必须满足“类型相同”。 [cccl@87686768 第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L161)

<a id="gate-fa8e399f325bcc06"></a> `decltype(m.mapping())`、`const M&` 必须满足“类型相同”。 [cccl@87686768 第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L165)

<a id="gate-3d9c9476ac31fd24"></a> `decltype(m.mapping())`、`const M&` 必须满足“类型相同”。 [cccl@87686768 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L167)

<a id="gate-bb8540d3e2a66d03"></a> `decltype(m.rank())`、`typename MDS::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L137)


<a id="gate-0307ecb65485d8ff"></a> `decltype(m.rank())`、`typename MDS::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L137)

<a id="gate-937bcab83817ece4"></a> `decltype(m.rank())`、`typename MDS::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L141)

<a id="gate-937ec973461bc85c"></a> `decltype(m.rank())`、`typename MDS::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L143)

<a id="gate-4a6eb4ccbfbe2c1a"></a> `decltype(m.rank_dynamic())`、`typename MDS::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L142)


<a id="gate-dae6dfe78098e0b8"></a> `decltype(m.rank_dynamic())`、`typename MDS::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L142)

<a id="gate-e38845d5e26bc366"></a> `decltype(m.rank_dynamic())`、`typename MDS::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L146)

<a id="gate-04a790a5b5565c4a"></a> `decltype(m.rank_dynamic())`、`typename MDS::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L148)

<a id="gate-20652d30057e87ea"></a> `decltype(m.size())`、`typename MDS::size_type` 必须满足“类型相同”。 [cccl@87686768 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L148)


<a id="gate-ca6eff6043c8d2f8"></a> `decltype(m.size())`、`typename MDS::size_type` 必须满足“类型相同”。 [cccl@87686768 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L148)

<a id="gate-c186352dae52b51c"></a> `decltype(m.size())`、`typename MDS::size_type` 必须满足“类型相同”。 [cccl@87686768 第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L152)

<a id="gate-6ef18a2cb28d039a"></a> `decltype(m.size())`、`typename MDS::size_type` 必须满足“类型相同”。 [cccl@87686768 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L154)

## ptr_in_range.pass · `::test`

<a id="gate-72590c32ebe42e65"></a> `bool`、`ret_type` 必须满足“类型相同”。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/ptr_in_range.pass.cpp#L66)

## ptr_rebind.pass · `::test`

<a id="gate-3083b65a88898907"></a> `U`、`decltype(cuda::ptr_rebind<V>(ptr))` 必须满足“类型相同”。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/ptr_rebind.pass.cpp#L21)

## quantization · `::loadPackedVec`

<a id="gate-14953d5ae3499bcb"></a> 以下任选一项：（`VecT 的字节数` 必须等于 `16`）；（`VecT 的字节数` 必须等于 `32`）。 [flashinfer@0cb2bc9b 第 46 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L46)

## quantization · `alignas`

<a id="gate-a4a6b7c937a1250a"></a> `SF_VEC_SIZE` 必须等于 `16`。 [flashinfer@0cb2bc9b 第 426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L426)

<a id="gate-ac774673a5d8391e"></a> `PackedVecT 的字节数` 必须等于 `Type 的字节数 * CVT_FP16_TO_FP4_ELTS_PER_THREAD`。 [flashinfer@0cb2bc9b 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L636)

<a id="gate-2dd9c5e13fba3219"></a> `PackedVecT 的字节数` 必须等于 `Type 的字节数 * ELTS_PER_THREAD`。 [flashinfer@0cb2bc9b 第 248 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L248)

<a id="gate-1c5598ace2320882"></a> `PackedVecT 的字节数` 必须等于 `Type 的字节数 * ELTS_PER_THREAD`。 [flashinfer@0cb2bc9b 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L425)

## quantization_utils · `::compute_4over6_error_rn`

<a id="gate-bbf0d45c31ff3143"></a> 当 `条件分支 (NVFP4_4OVER6_CONFIG::errMode == NVFP44Over6ErrMode::MSE)，前项的 else 分支，条件分支 (NVFP4_4OVER6_CONFIG::errMode == NVFP44Over6ErrMode::MAE)，前项的 else 分支` 生效时，`NVFP4_4OVER6_CONFIG::errMode` 必须等于 `NVFP44Over6ErrMode::MAE`。 [flashinfer@0cb2bc9b 第 424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L424)

## quantization_utils · `::cvt_quant_get_sf_out_offset`

<a id="gate-59b88088c53f3995"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)` 生效时，以下任选一项：（`CVT_NUM_THREADS_PER_SF` 必须等于 `1`）；（`CVT_NUM_THREADS_PER_SF` 必须等于 `2`）；（`CVT_NUM_THREADS_PER_SF` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 1051 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1051)

## quantization_utils · `::cvt_quant_to_fp4_get_sf_out_offset`

<a id="gate-713b69b692928ff9"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)` 生效时，以下任选一项：（`CVT_FP4_NUM_THREADS_PER_SF` 必须等于 `1`）；（`CVT_FP4_NUM_THREADS_PER_SF` 必须等于 `2`）。 [flashinfer@0cb2bc9b 第 1100 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1100)

## quantization_utils · `::cvt_warp_fp8_to_fp4`

<a id="gate-2fae3f5bd55d4ce4"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)` 生效时，`CVT_ELTS_PER_THREAD` 必须等于 `16`。 [flashinfer@0cb2bc9b 第 772 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L772)

## quantization_utils · `::fp32_vec_to_e4m3`

<a id="gate-93bed2499d659b47"></a> `u.val 的字节数` 必须等于 `u.elts 的字节数`。 [flashinfer@0cb2bc9b 第 228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L228)

<a id="gate-d7833720c6a8b403"></a> `u.val 的字节数` 必须等于 `u.elts 的字节数`。 [flashinfer@0cb2bc9b 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L245)

## quantization_utils · `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint4, uint64_t> cvt_warp_fp16_to_mxfp8`

<a id="gate-7aa0e4a66245359a"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)` 生效时，以下任选一项：（`CVT_ELTS_PER_THREAD` 必须等于 `8`）；（`CVT_ELTS_PER_THREAD` 必须等于 `16`）。 [flashinfer@0cb2bc9b 第 857 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L857)

## quantization_utils · `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint64_t, uint32_t> cvt_warp_fp16_to_fp4`

<a id="gate-f62d4ed4ba8479e5"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)` 生效时，以下任选一项：（`CVT_ELTS_PER_THREAD` 必须等于 `8`）；（`CVT_ELTS_PER_THREAD` 必须等于 `16`）。 [flashinfer@0cb2bc9b 第 435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L435)

## quantization_utils · `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint64_t, uint32_t> cvt_warp_fp16_to_fp4_with_vec_max`

<a id="gate-54e90afbab4c3858"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)` 生效时，以下任选一项：（`CVT_ELTS_PER_THREAD` 必须等于 `8`）；（`CVT_ELTS_PER_THREAD` 必须等于 `16`）。 [flashinfer@0cb2bc9b 第 695 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L695)

## quantization_utils · `DstVec<T, 4>`

<a id="gate-97f9739f196bc548"></a> `T 的字节数` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L58)

## quantization_utils · `DstVec<T, 8>`

<a id="gate-445cafec92d8047c"></a> `T 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 64 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L64)

## quantization_utils · `PackedVec`

<a id="gate-c4aeb82186e38889"></a> `elts 的字节数` 必须等于 `Type 的字节数 * NUM_ELTS`。 [flashinfer@0cb2bc9b 第 402 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L402)

## quantization_utils · `PackedVec<__nv_fp8_e4m3, NUM_ELTS>`

<a id="gate-6aba4d9b03804745"></a> `elts 的字节数` 必须等于 `__nv_fp8_e4m3 的字节数 * NUM_ELTS`。 [flashinfer@0cb2bc9b 第 410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L410)

## radix_sort · `::cccl_device_radix_sort_build_ex`

<a id="gate-4e0db83bf389b943"></a> `device_radix_sort_policy()(::cuda::arch_id{{CUB_PTX_ARCH / 10}})` 必须等于 `{6}`。 [cccl@87686768 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/radix_sort.cu#L259)

## radix_sort · `radix_sort`

<a id="gate-d606a432893fdb81"></a> `cub::detail::choose_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/radix_sort.cu#L29)

## ranges_overlap.pass · `::test_variants`

<a id="gate-7beff47ff534ffc2"></a> `bool`、`ret_type` 必须满足“类型相同”。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/ranges_overlap.pass.cpp#L48)

## rank_2k · `::compute_rank2k`

<a id="gate-f0c87ac5c3e66b49"></a> 以下任选一项：（`FillModeC` 必须等于 `FillMode::kLower`）；（`FillModeC` 必须等于 `FillMode::kUpper`）。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/rank_2k.h#L85)

<a id="gate-dcf1bfd3f3f52beb"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/rank_2k.h#L79)

## rank_2k · `Rank2K`

<a id="gate-27533ae162e515db"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/rank_2k.h#L231)

<a id="gate-565b102057270608"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/rank_2k.h#L246)

## rank_2k_complex · `::Rank2KComplex`

<a id="gate-d7ecd2c9f23a5a89"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/rank_2k_complex.h#L91)

<a id="gate-31a343d16d1f4169"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 264 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/rank_2k_complex.h#L264)

<a id="gate-5f11cb39926bf80c"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/rank_2k_complex.h#L90)

## rank_k_complex · `::Rank2KComplex`

<a id="gate-ac4374ea3df9329e"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/rank_k_complex.h#L85)

## real_imag.pass · `::test_real_and_imag`

<a id="gate-9dbdc101e4781ca7"></a> `T`、`decltype(cuda::std::declval<const C>().imag())` 必须满足“类型相同”。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L34)

<a id="gate-43f95d8278d04f51"></a> `T`、`decltype(cuda::std::declval<const C>().real())` 必须满足“类型相同”。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L26)

<a id="gate-5c4c62331e47c4ca"></a> `void`、`decltype(cuda::std::declval<C>().imag(T{}))` 必须满足“类型相同”。 [cccl@87686768 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L38)

<a id="gate-25fa50170e6e0a6d"></a> `void`、`decltype(cuda::std::declval<C>().real(T{}))` 必须满足“类型相同”。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L30)

## real_imag.pass · `::test_real_and_imag_volatile`

<a id="gate-f3c769f8a5bb3842"></a> `T`、`decltype(cuda::std::declval<const volatile C>().imag())` 必须满足“类型相同”。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L72)

<a id="gate-f927b49aa6a54ddd"></a> `T`、`decltype(cuda::std::declval<const volatile C>().real())` 必须满足“类型相同”。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L64)

<a id="gate-9b1e5aff6468c4d7"></a> `void`、`decltype(cuda::std::declval<volatile C>().imag(T{}))` 必须满足“类型相同”。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L76)

<a id="gate-9fb556ff33115423"></a> `void`、`decltype(cuda::std::declval<volatile C>().real(T{}))` 必须满足“类型相同”。 [cccl@87686768 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L68)

## require.pass · `::test`

<a id="gate-254d4c4435bd20dd"></a> `decltype(cuda::execution::output_ordering::__get_output_ordering( cuda::execution::__get_requirements(cuda::execution::require(cuda::execution::output_ordering::sorted))))`、`cuda::execution::output_ordering::sorted_t` 必须满足“类型相同”。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/require.pass.cpp#L26)

<a id="gate-b42f03430d999aeb"></a> `decltype(cuda::execution::output_ordering::__get_output_ordering( cuda::execution::__get_requirements(cuda::execution::require(cuda::execution::output_ordering::unsorted))))`、`cuda::execution::output_ordering::unsorted_t` 必须满足“类型相同”。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/require.pass.cpp#L32)

<a id="gate-1612bd7739b7ddcf"></a> `decltype(cuda::execution::determinism::__get_determinism(cuda::execution::__get_requirements( cuda::execution::require(cuda::execution::determinism::not_guaranteed))))`、`cuda::execution::determinism::not_guaranteed_t` 必须满足“类型相同”。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/require.pass.cpp#L21)

<a id="gate-0e0227d43a331558"></a> `decltype(cuda::execution::determinism::__get_determinism(cuda::execution::__get_requirements( cuda::execution::require(cuda::execution::determinism::run_to_run))))`、`cuda::execution::determinism::run_to_run_t` 必须满足“类型相同”。 [cccl@87686768 第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/require.pass.cpp#L16)

## reverse · `::TEST`

<a id="gate-7d554709ddb673cb"></a> `CuTe_core / Reverse_Tuple`。 `cute::remove_cvref_t<decltype(get<0>(t_r))>`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L80)

<a id="gate-4741bc83d63292a3"></a> `CuTe_core / Reverse_Tuple`。 `cute::remove_cvref_t<decltype(get<1>(t_r))>`、`cute::Int<2>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L81)

<a id="gate-223d58e4b5b7e4cd"></a> `CuTe_core / Reverse_Tuple`。 `cute::remove_cvref_t<decltype(get<2>(t_r))>`、`cute::Int<1>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L82)

<a id="gate-da31c90ae6b2a47e"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L100)

<a id="gate-2fc9ff8765bb6b7a"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L110)

<a id="gate-545d598738e7de42"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L121)

<a id="gate-c4131e3aef259aff"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L135)

<a id="gate-47c00e87d656b8e6"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `0`。 [cutlass@e8ecfad7 第 46 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L46)

<a id="gate-ef90ab8c60386bdb"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `0`。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L97)

<a id="gate-cf8e8ac100e60b77"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `1`。 [cutlass@e8ecfad7 第 52 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L52)

<a id="gate-235ea6e222c8dddb"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `1`。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L106)

<a id="gate-0e49f784f9d2d700"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `2`。 [cutlass@e8ecfad7 第 59 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L59)

<a id="gate-3f7e9a9b86a13093"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `2`。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L116)

<a id="gate-31ecdf9eaae4d9bb"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `3`。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L79)

<a id="gate-c79a2ecb26e7b22a"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `5`。 [cutlass@e8ecfad7 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L67)

<a id="gate-8f2aeadb7066bdf0"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `5`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L127)

## rope · `::ceil_div`

<a id="gate-35685b6b9f7c11a9"></a> `kDenominator` 必须大于 `0`。 [hpc-ops@383b07ad 第 21 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L21)

## rope · `::rope_norm_store_kv_fp8_kernel`

<a id="gate-b74a3c61184b6395"></a> 当 `条件分支 (kNormPolicy > 0)` 生效时，`kItemPerThread * kWarpSize` 最小为 `kQKHeadDim`。 [hpc-ops@383b07ad 第 448 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L448)

<a id="gate-956433968d82444c"></a> `kNumVElemPerRow` 可被 `kItemPerThread` 整除。 [hpc-ops@383b07ad 第 618 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L618)

<a id="gate-90d1c50487491bbb"></a> 当 `条件分支 (kNormPolicy > 0)` 生效时，`kQKHeadDim` 可被 `kItemPerThread` 整除。 [hpc-ops@383b07ad 第 447 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L447)

## rope · `::rope_norm_store_kv_kernel`

<a id="gate-b874763a1de8b500"></a> 当 `条件分支 (kNormPolicy > 0)` 生效时，`kItemPerThread * kWarpSize` 最小为 `kQKHeadDim`。 [hpc-ops@383b07ad 第 182 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L182)

<a id="gate-2326a881098fbfab"></a> `kNumPacks` 最大为 `kWarpSize`。 [hpc-ops@383b07ad 第 203 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L203)

<a id="gate-d92123e91f8f1455"></a> `kNumVElemPerRow` 可被 `kItemPerThread` 整除。 [hpc-ops@383b07ad 第 327 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L327)

<a id="gate-b1a28fc0fdddda2f"></a> 当 `条件分支 (kNormPolicy > 0)` 生效时，`kQKHeadDim` 可被 `kItemPerThread` 整除。 [hpc-ops@383b07ad 第 180 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L180)

<a id="gate-7bedc73d4d78764e"></a> `kQKHeadDim` 可被 `kItemPerThread` 整除。 [hpc-ops@383b07ad 第 202 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L202)

## round_up_down.pass · `::test`

<a id="gate-643b8f53259770b0"></a> `decltype(cuda::round_down(T(0)`、`U(1))), CommonType` 必须满足“类型相同”。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/round_up_down.pass.cpp#L32)

<a id="gate-1b91a976d9902e51"></a> `decltype(cuda::round_up(T(0)`、`U(1))), CommonType` 必须满足“类型相同”。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/round_up_down.pass.cpp#L31)

## round_up_down.pass · `::test_enum`

<a id="gate-972465ed0d0ef7e2"></a> `decltype(cuda::round_down(T(0)`、`U(1))), CommonType` 必须满足“类型相同”。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/round_up_down.pass.cpp#L69)

<a id="gate-3285cbca584c91f7"></a> `decltype(cuda::round_up(T(0)`、`U(1))), CommonType` 必须满足“类型相同”。 [cccl@87686768 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/round_up_down.pass.cpp#L68)

## sat_finite.pass · `::test_fp_sat_finite_overflow_handler`

<a id="gate-9a9895e837dc093c"></a> `decltype(Handler::__handle_overflow<T>())`、`T` 必须满足“类型相同”。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/sat_finite.pass.cpp#L30)

<a id="gate-89b60e5b4cffc5f9"></a> `decltype(Handler::__handle_underflow<T>())`、`T` 必须满足“类型相同”。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/sat_finite.pass.cpp#L31)

## scan · `device_scan_policy`

<a id="gate-72b7a1e584e314d4"></a> `cub::detail::choose_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/scan.cu#L45)

## scheduler · `::__opstate_t`

<a id="gate-8551d5ea3cd460ef"></a> 当 `编译分支 __CUDAX_EXECUTION_STREAM_SCHEDULER` 生效时，`__block_threads` 必须不同于 `::cuda::std::dynamic_extent`。 [cccl@87686768 第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/stream/scheduler.cuh#L139)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
