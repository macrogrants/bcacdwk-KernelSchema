# PORTABLE primitives · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## barriers · `MBarrier::mha::conditional_t<scope == Scope::CTA, ArrivalToken, void> arrive`

<a id="gate-cf845292d9da097b"></a> 当 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900，前项的 else 分支` 生效时，同时满足：（`scope` 必须等于 `Scope::CTA`）；（`order` 必须等于 `ArriveOrder::RELEASE`）。 [flashinfer@0cb2bc9b 第 105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L105)

## barriers · `MBarrier::mha::conditional_t<scope == Scope::CTA, ArrivalToken, void> arrive_tx`

<a id="gate-dce7dba05e4e47bf"></a> 当 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900，条件分支 (arriveCount == 1)，条件分支 (scope == Scope::CTA)，前项的 else 分支` 生效时，`scope` 必须等于 `Scope::CGA`。 [flashinfer@0cb2bc9b 第 193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L193)

## base.pass · `::test`

<a id="gate-e98050cb580e2c3b"></a> `noexcept(static_cast<transform_iter&&>(iter).base())` 必须等于 `cuda::std::is_nothrow_move_constructible_v<Iter>`。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/transform_iterator/base.pass.cpp#L34)

## bfloat16 · `bfloat16_t::bfloat16_t`

<a id="gate-b51d048fb337fa58"></a> 同时满足：（`T` 必须满足整型条件）；（`T 的字节数` 必须等于 `4`）。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L85)

## binary_search · `device_reduce_policy`

<a id="gate-0a323980f3d5c85d"></a> `cub::detail::choose_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/binary_search.cu#L37)

## bit_field · `bit_field`

<a id="gate-be52b2c5e20695f2"></a> 同时满足：（`0` 必须小于 `NumBits`）；（`NumBits` 最大为 `64`）。 [cutlass@e8ecfad7 第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/bit_field.hpp#L50)

<a id="gate-35a80b0157b5db9b"></a> 以下任选一项：（`OtherValueType 的字节数` 必须等于 `value_type 的字节数`）；（`OtherValueType`、`dummy_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 63 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/bit_field.hpp#L63)

## bit_reverse.pass · `::test`

<a id="gate-91f8be8fb04e696e"></a> `cuda::bit_reverse(T{0b11001001})` 必须等于 `(T{0b10010011} << (nl::digits - 8u))`。 [cccl@87686768 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/bit/bit_reverse.pass.cpp#L27)

<a id="gate-f0a41621c405f5a4"></a> `cuda::bit_reverse(T{0})` 必须等于 `T{0}`。 [cccl@87686768 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/bit/bit_reverse.pass.cpp#L25)

<a id="gate-7f6a93e5546b882e"></a> `cuda::bit_reverse(T{T{0b10010011} << (nl::digits - 8u)})` 必须等于 `T{0b11001001}`。 [cccl@87686768 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/bit/bit_reverse.pass.cpp#L28)

<a id="gate-f6935c31eee810ba"></a> `cuda::bit_reverse(all_ones)` 必须等于 `all_ones`。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/bit/bit_reverse.pass.cpp#L24)

<a id="gate-f8ba4c27a82696cd"></a> `cuda::bit_reverse(half_low)` 必须等于 `half_high`。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/bit/bit_reverse.pass.cpp#L26)

## blockwise_scale_layout · `Sm1xxBlockwiseScaleConfig::smem_atom_layoutSFA`

<a id="gate-2346428742bb189e"></a> `CtaShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L78)

## blockwise_scale_layout · `Sm1xxBlockwiseScaleConfig::smem_atom_layoutSFB`

<a id="gate-0c226bc339fe0527"></a> `CtaShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L108)

## buddy_allocator · `buddy_allocator_metadata::next_power_of_two`

<a id="gate-6e30e9497469c531"></a> `size_t 的字节数` 最大为 `8`。 [cccl@87686768 第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/allocators/buddy_allocator.cuh#L157)

## buffer · `buffer`

<a id="gate-1ae0157e82f34ae4"></a> 当 `编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK()，条件分支 (_Accessability == mr::__memory_accessibility ::__host_device)，前项的 else 分支，条件分支 (_Accessability == mr::__memory_accessibility ::__host)，前项的 else 分支，条件分支 (sizeof(_Tp) <= 4)，前项的 else 分支，编译分支 _CCCL_CUDA_COMPILATION()，前项的 else 分支` 生效时，`_Tp 的字节数` 最大为 `4`。 [cccl@87686768 第 717 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L717)

## call.pass · `::test`

<a id="gate-6428f463ff6ac038"></a> `cuda::std::is_nothrow_invocable_v<Fn, Tuple>` 必须等于 `IsNoexcept`。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/zip_function/call.pass.cpp#L91)

## cast.pass · `::test_fp_cast`

<a id="gate-ee071904c5eccf17"></a> `To`、`decltype(cuda::std::__fp_cast<To>(From{}))` 必须满足“类型相同”。 [cccl@87686768 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cast.pass.cpp#L28)

## catch2_test_helper · `::SafeBitCast`

<a id="gate-57767a153d86491a"></a> `T 的字节数` 必须等于 `U 的字节数`。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/catch2_test_helper.h#L107)

## cluster_launch · `tag_t`

<a id="gate-52cdbd367a18c789"></a> 当 `编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)` 生效时，`OverloadedOperatorAmpersand 的字节数` 必须等于 `4 * int 的字节数`。 [cutlass@e8ecfad7 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L187)

## cmath.pass · `::test`

<a id="gate-91f55ea18d5b3225"></a> `decltype(cuda::ceil_div(T(0)`、`U(1))), Common` 必须满足“类型相同”。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath.pass.cpp#L29)

## coalesce · `::test_coalesce`

<a id="gate-203bd7f7a340460c"></a> `depth(coalesce_layout)` 最大为 `Int<1>{}`。 [cutlass@e8ecfad7 第 48 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/coalesce.cpp#L48)

## combine · `::flash_fwd_mla_combine_kernel`

<a id="gate-446fb751fb68cf78"></a> `HEAD_DIM_V % (32*4)` 必须等于 `0`。 [FlashMLA@9241ae3e 第 62 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L62)

<a id="gate-3910ae75561ce6bc"></a> `NUM_THREADS/32` 必须等于 `BLOCK_SIZE_M`。 [FlashMLA@9241ae3e 第 23 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L23)

<a id="gate-b0fae809d15146c3"></a> `ElementT 的字节数` 必须等于 `2`。 [FlashMLA@9241ae3e 第 158 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L158)

## common · `::getVectorLoadSizeForFullUtilization`

<a id="gate-b7b2e4a275d2f6ad"></a> 当 `编译分支 FLASHINFER_MAMBA_COMMON_CUH_` 生效时，`float4 的字节数` 最小为 `T 的字节数`。 [flashinfer@0cb2bc9b 第 65 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/common.cuh#L65)

## common · `PackedAligned`

<a id="gate-696be0801f294f89"></a> 当 `编译分支 FLASHINFER_MAMBA_COMMON_CUH_` 生效时，`N` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 43 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/common.cuh#L43)

## common · `PrefetchSize`

<a id="gate-acc4ee70f2581f34"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800))` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [FlashMLA@9241ae3e 第 45 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/common.h#L45)

## common · `bf16x16`

<a id="gate-17f75df80825205a"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800))` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cuLA@6cacc37f 第 69 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/common.h#L69)

## compact_xmajor · `::TEST`

<a id="gate-8df9725002c28235"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(1)` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 46 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L46)

<a id="gate-4a27eac1af98c8a6"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(8)` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 47 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L47)

<a id="gate-2ad7c9ed61d99f30"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<1>{})` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 41 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L41)

<a id="gate-648cc87abb9c36fd"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 42 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L42)

<a id="gate-d823fe36375d2d63"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<8>{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 43 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L43)

<a id="gate-52a81c6bb9dcde0a"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 44 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L44)

<a id="gate-a6d7027e08849368"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 52 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L52)

<a id="gate-e2a4415e4e778840"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 58 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L58)

<a id="gate-2bbe869a9fb2defa"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L64)

<a id="gate-4d28a5d436d43496"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 70 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L70)

<a id="gate-5e90442259fd76b7"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L76)

<a id="gate-f6a9cc53f4f14417"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L82)

<a id="gate-9f19d6413505cb90"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(1)` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L144)

<a id="gate-befe02c19c54dbd4"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(8)` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L145)

<a id="gate-41abed46745b1cef"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<1>{})` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L139)

<a id="gate-12930efe5b212eee"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L140)

<a id="gate-e378f39ae894d9f1"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<8>{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L141)

<a id="gate-c548bcc3ae0ba2fd"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L142)

<a id="gate-33cd94f7763e61a9"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L150)

<a id="gate-716e4f2726769354"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L156)

<a id="gate-c1050d866e46f41f"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L162)

<a id="gate-40831dc01812ac43"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L168)

<a id="gate-95c87bee1fc25e94"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L174)

<a id="gate-6e10f75d3f060bda"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@e8ecfad7 第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L180)

## compare.pass · `::test`

<a id="gate-1995d90b79060f89"></a> `noexcept(iter1` 必须不同于 `iter2)`。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/constant_iterator/compare.pass.cpp#L45)

<a id="gate-920a7fe3114d7501"></a> `noexcept(iter1` 必须不同于 `iter2)`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/compare.pass.cpp#L46)

<a id="gate-587089963491be4b"></a> `noexcept(iter1` 必须小于 `iter2)`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/constant_iterator/compare.pass.cpp#L46)

<a id="gate-bffcc394306dc945"></a> `noexcept(iter1` 必须小于 `iter2)`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/compare.pass.cpp#L47)

<a id="gate-52df83669db2233e"></a> `noexcept(iter1` 最大为 `iter2)`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/constant_iterator/compare.pass.cpp#L47)

<a id="gate-cd8216165760eb39"></a> `noexcept(iter1` 最大为 `iter2)`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/compare.pass.cpp#L49)

<a id="gate-3a111f7b350c6ecf"></a> 当 `编译分支 TEST_HAS_SPACESHIP()` 生效时，`noexcept(iter1` 最大为 `> iter2)`。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/compare.pass.cpp#L57)

<a id="gate-f661bb1b85707bdb"></a> `noexcept(iter1` 必须等于 `iter2)`。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/constant_iterator/compare.pass.cpp#L44)

<a id="gate-a7abaf74c0e05df9"></a> `noexcept(iter1` 必须等于 `iter2)`。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/compare.pass.cpp#L45)

<a id="gate-37131b12af0289c7"></a> `noexcept(iter1` 必须大于 `iter2)`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/constant_iterator/compare.pass.cpp#L48)

<a id="gate-2fc346ea9c198d1b"></a> `noexcept(iter1` 必须大于 `iter2)`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/compare.pass.cpp#L48)

<a id="gate-91ffe5ee263f1a28"></a> `noexcept(iter1` 最小为 `iter2)`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/constant_iterator/compare.pass.cpp#L49)

<a id="gate-39bbbcb645045506"></a> `noexcept(iter1` 最小为 `iter2)`。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/compare.pass.cpp#L50)

## compare_types · `one_way_ne`

<a id="gate-390e62436cfc9511"></a> 当 `编译分支 TEST_SUPPORT_COMPARE_TYPES_H，编译分支 TEST_STD_VER > 2017` 生效时，`requires(explicit_operators const x, one_way_ne const y) { x` 必须不同于 `y; }`。 [cccl@87686768 第 301 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/compare_types.h#L301)

## completion_behavior · `get_completion_behavior_t::operator()`

<a id="gate-7eecf310a8c43f7c"></a> 当 `编译分支 __CUDAX_EXECUTION_COMPLETION_BEHAVIOR` 生效时，`__query_result_t<_Attrs`、`get_completion_behavior_t, const _Env&>, __completion_behavior::completion_behavior` 必须满足“可转换到后者”。 [cccl@87686768 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/completion_behavior.cuh#L135)

<a id="gate-a5212b1300917fc5"></a> 当 `编译分支 __CUDAX_EXECUTION_COMPLETION_BEHAVIOR` 生效时，`__query_result_t<_Attrs`、`get_completion_behavior_t>, __completion_behavior::completion_behavior` 必须满足“可转换到后者”。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/completion_behavior.cuh#L122)

## completion_signatures · `::select`

<a id="gate-3735572e210c108c"></a> 当 `条件分支 (_Tag{} == set_value)，前项的 else 分支，条件分支 (_Tag{} == set_error)，前项的 else 分支` 生效时，`_Tag{}` 必须等于 `set_stopped`。 [cccl@87686768 第 455 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/completion_signatures.cuh#L455)

## complex · `::TEST`

<a id="gate-d80f0d9bbeee44e3"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_d)`、`double` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L136)

<a id="gate-fa71c3bc30341f56"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_f)`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L152)

<a id="gate-0953cbb72c0a1332"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L167)

<a id="gate-ae2371a570eea310"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_d)`、`double` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L144)

<a id="gate-82f6bd30325bee4e"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_d)`、`double` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L200)

<a id="gate-ab2f49e5469e8e6e"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_f)`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L160)

<a id="gate-6e546d0272d58707"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_f)`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L212)

<a id="gate-9f4d546f7f084db4"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_i)`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L188)

<a id="gate-b14538cf201dffe4"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_i)`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L236)

<a id="gate-e2869fe4ff2d44b6"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L175)

<a id="gate-175c48d3f8f1b5a3"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L224)

<a id="gate-bdcbe35f76859f38"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_d)`、`double` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L140)

<a id="gate-3ccc0615495dc113"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_d)`、`double` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L196)

<a id="gate-92024a1aa58dbd6d"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_f)`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L156)

<a id="gate-3934b7778d4c8325"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_f)`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L208)

<a id="gate-a7247dac6afe47a7"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_i)`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L184)

<a id="gate-4dd6275150919113"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_i)`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L232)

<a id="gate-54585519aea4926b"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L171)

<a id="gate-ba86872a3efbed8c"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L220)

<a id="gate-44c468da5343906b"></a> `complex / real_and_imag_with_custom_types`。 `decltype(x_i)`、`FakeReal` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 346 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L346)

<a id="gate-e99f951884c3745c"></a> `complex / real_and_imag_with_custom_types`。 `decltype(x_r)`、`FakeReal` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 343 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L343)

<a id="gate-1646933db58795fe"></a> `complex / real_and_imag_with_custom_types`。 `decltype(z_i)`、`FakeReal` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 356 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L356)

<a id="gate-ea38adf0adc9f0dc"></a> `complex / real_and_imag_with_custom_types`。 `decltype(z_r)`、`FakeReal` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 353 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L353)

## complex · `::conj_tester`

<a id="gate-6b8f79af05d8541f"></a> `decltype(z_c)`、`T` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L368)

<a id="gate-d900f7db6f970957"></a> `decltype(z_c2)`、`T` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 380 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L380)

## compute_capability.pass · `::test`

<a id="gate-1bc9b9191ad2cf35"></a> `cuda::arch_id`、`cuda::compute_capability` 必须不满足“可转换到后者”。 [cccl@87686768 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L102)

<a id="gate-9bb6fbc7a7a78054"></a> `cuda::compute_capability`、`int` 必须不满足“可转换到后者”。 [cccl@87686768 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L176)

<a id="gate-5790a1b79ceb6209"></a> `int`、`cuda::compute_capability` 必须不满足“可转换到后者”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L86)

<a id="gate-a231cab156618fb5"></a> `bool`、`decltype(operator!=(cuda::compute_capability{}, cuda::compute_capability{}))` 必须满足“类型相同”。 [cccl@87686768 第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L186)

<a id="gate-b71324ef3f9965e4"></a> `bool`、`decltype(operator<(cuda::compute_capability{}, cuda::compute_capability{}))` 必须满足“类型相同”。 [cccl@87686768 第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L188)

<a id="gate-3fb0df49dc44730e"></a> `bool`、`decltype(operator<=(cuda::compute_capability{}, cuda::compute_capability{}))` 必须满足“类型相同”。 [cccl@87686768 第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L190)

<a id="gate-6d3308bbf4e4028e"></a> `bool`、`decltype(operator==(cuda::compute_capability{}, cuda::compute_capability{}))` 必须满足“类型相同”。 [cccl@87686768 第 184 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L184)

<a id="gate-ed93b3affc63b135"></a> `bool`、`decltype(operator>(cuda::compute_capability{}, cuda::compute_capability{}))` 必须满足“类型相同”。 [cccl@87686768 第 192 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L192)

<a id="gate-3fa3badee9beb047"></a> `bool`、`decltype(operator>=(cuda::compute_capability{}, cuda::compute_capability{}))` 必须满足“类型相同”。 [cccl@87686768 第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L194)

<a id="gate-c789337f3ee5f58e"></a> `int`、`decltype(cuda::compute_capability{}.get())` 必须满足“类型相同”。 [cccl@87686768 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L136)

<a id="gate-31783c48d06481db"></a> `int`、`decltype(cuda::compute_capability{}.major())` 必须满足“类型相同”。 [cccl@87686768 第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L152)

<a id="gate-c946c9b33caa0a79"></a> `int`、`decltype(cuda::compute_capability{}.major_cap())` 必须满足“类型相同”。 [cccl@87686768 第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L145)

<a id="gate-02a9c9ed43bca26f"></a> `int`、`decltype(cuda::compute_capability{}.minor())` 必须满足“类型相同”。 [cccl@87686768 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L167)

<a id="gate-a8e6f8d7b5063de7"></a> `int`、`decltype(cuda::compute_capability{}.minor_cap())` 必须满足“类型相同”。 [cccl@87686768 第 160 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L160)

<a id="gate-6c4e157e7a708ce4"></a> `noexcept(operator` 必须不同于 `(cuda::compute_capability{}, cuda::compute_capability{}))`。 [cccl@87686768 第 198 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L198)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
