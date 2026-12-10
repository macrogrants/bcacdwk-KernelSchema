# PORTABLE · 调用与编译的必要条件（6）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-8bb76f00465654"></a> `R::num == 0 && R::den == 1`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `0`）；（`R::den` 必须等于 `1`）。 [ratio_add.pass.cpp 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_add.pass.cpp#L61)

<a id="read-13358439a63d1b"></a> `R::num == 1 && R::den == 1`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `1`）；（`R::den` 必须等于 `1`）。 [ratio_add.pass.cpp 第 67 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_add.pass.cpp#L67)

<a id="read-0d9e93fc0f2a7c"></a> `R::num == 1 && R::den == 1`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `1`）；（`R::den` 必须等于 `1`）。 [ratio_divide.pass.cpp 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_divide.pass.cpp#L19)

<a id="read-4dc747c8e6f8d5"></a> `R::num == 1 && R::den == 1`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `1`）；（`R::den` 必须等于 `1`）。 [ratio_multiply.pass.cpp 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_multiply.pass.cpp#L19)

<a id="read-634cd877a5fed8"></a> `R::num == 1 && R::den == 2`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `1`）；（`R::den` 必须等于 `2`）。 [ratio_add.pass.cpp 第 31 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_add.pass.cpp#L31)

<a id="read-ad6c11e6d88c21"></a> `R::num == 1 && R::den == 2`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `1`）；（`R::den` 必须等于 `2`）。 [ratio_divide.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_divide.pass.cpp#L25)

<a id="read-5edb98b0ed3b51"></a> `R::num == 1 && R::den == 2`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `1`）；（`R::den` 必须等于 `2`）。 [ratio_multiply.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_multiply.pass.cpp#L25)

<a id="read-7fab46c27277b4"></a> `R::num == 127970191639601LL && R::den == 5177331081415LL`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `127970191639601LL`）；（`R::den` 必须等于 `5177331081415LL`）。 [ratio_add.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_add.pass.cpp#L55)

<a id="read-80aae94dd0f609"></a> `R::num == 15519594064236LL && R::den == 5177331081415LL`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `15519594064236LL`）；（`R::den` 必须等于 `5177331081415LL`）。 [ratio_multiply.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_multiply.pass.cpp#L55)

<a id="read-355f8d0bbdfd1a"></a> `R::num == 2 && R::den == 1`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `2`）；（`R::den` 必须等于 `1`）。 [ratio_add.pass.cpp 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_add.pass.cpp#L19)

<a id="read-94e2d2e9de3262"></a> `R::num == 3 && R::den == 2`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `3`）；（`R::den` 必须等于 `2`）。 [ratio_add.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_add.pass.cpp#L25)

<a id="read-5ae47f7cb8db87"></a> `R::num == 630992477165LL && R::den == 127339199162436LL`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `630992477165LL`）；（`R::den` 必须等于 `127339199162436LL`）。 [ratio_divide.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_divide.pass.cpp#L55)

<a id="read-6461e0fd96166f"></a> `RERUN_RE.search(v.get(<literal>) or '')`。当 `RERUN_RE.search(v.get('version') or '')` 成立时，返回预设值。 [ladder.py 第 69 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/ladder.py#L69)

<a id="read-f4b1e1032a9ed2"></a> `RERUN_RE.search(v[<literal>])`。当 `RERUN_RE.search(v['version'])` 成立时，返回预设值。 [ladder.py 第 67 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/opt-trace-mining/scripts/ladder.py#L67)

<a id="read-09ad8504456ec9"></a> `SIZE_MAX == cuda::std::numeric_limits<cuda::std::size_t>::max()`。该模板的必要谓词：`SIZE_MAX` 必须等于 `cuda::std::numeric_limits<cuda::std::size_t>::max()`。 [cstdint.pass.cpp 第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L194)

<a id="read-5f832784aa6c0b"></a> `ST == -1`。该模板的必要谓词：`ST` 必须等于 `-1`。 [verbose_assert.h 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/verbose_assert.h#L29)

<a id="read-6eb55fd5fd08eb"></a> `StrideShape::kRow >= 0 && StrideShape::kColumn >= 0`。该模板的必要谓词：同时满足：（`StrideShape::kRow` 最小为 `0`）；（`StrideShape::kColumn` 最小为 `0`）。 [default_depthwise_fprop.h 第 470 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L470)

<a id="read-b7e738c096cfa5"></a> `StrideShape::kRow >= 0 && StrideShape::kColumn >= 0`。该模板的必要谓词：同时满足：（`StrideShape::kRow` 最小为 `0`）；（`StrideShape::kColumn` 最小为 `0`）。 [default_depthwise_fprop.h 第 470 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L470)

<a id="read-744c3b27e3d9a8"></a> `StrideShape::kRow >= 0 && StrideShape::kColumn >= 0`。该模板的必要谓词：同时满足：（`StrideShape::kRow` 最小为 `0`）；（`StrideShape::kColumn` 最小为 `0`）。 [default_depthwise_fprop.h 第 470 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L470)

<a id="read-ef4ed3b7625241"></a> `Sunday[2].index() == 2`。该模板的必要谓词：`Sunday[2].index()` 必须等于 `2`。 [operator_index.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/operator_index.pass.cpp#L37)

<a id="read-84ccde6f35aec8"></a> `Sunday[2].weekday() == Sunday`。该模板的必要谓词：`Sunday[2].weekday()` 必须等于 `Sunday`。 [operator_index.pass.cpp 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/operator_index.pass.cpp#L36)

<a id="read-81b6fa9e1ec2dd"></a> `THRUST_MAJOR_VERSION == CCCL_MAJOR_VERSION`。该模板的必要谓词：`THRUST_MAJOR_VERSION` 必须等于 `CCCL_MAJOR_VERSION`。 [version.h 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/version.h#L78)

<a id="read-feaf1daabbe23a"></a> `THRUST_MINOR_VERSION == CCCL_MINOR_VERSION`。该模板的必要谓词：`THRUST_MINOR_VERSION` 必须等于 `CCCL_MINOR_VERSION`。 [version.h 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/version.h#L79)

<a id="read-058a44188360e3"></a> `THRUST_SUBMINOR_VERSION == CCCL_PATCH_VERSION`。该模板的必要谓词：`THRUST_SUBMINOR_VERSION` 必须等于 `CCCL_PATCH_VERSION`。 [version.h 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/version.h#L80)

<a id="read-ea1924629c8aa6"></a> `ThreadMap::Iterations::kContiguous == 1`。该模板的必要谓词：`ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L109)

<a id="read-82e4f9204ceaa4"></a> `ThreadMap::Iterations::kContiguous == 1`。该模板的必要谓词：`ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h 第 109 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L109)

<a id="read-4b3d4357ec8dbd"></a> `ThreadMap::Iterations::kContiguous == 1`。该模板的必要谓词：`ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L97)

<a id="read-2ac44c1fc403de"></a> `ThreadMap::Iterations::kContiguous == 1`。该模板的必要谓词：`ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h 第 97 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L97)

<a id="read-2ddbf129cd70fc"></a> `ThreadMap::Iterations::kContiguous == 1`。该模板的必要谓词：`ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L97)

<a id="read-d734115b7216d5"></a> `ThreadMap::Iterations::kContiguous == 1`。该模板的必要谓词：`ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L109)

<a id="read-d1a68793f778ca"></a> `Trait<First>::value == Expect`。该模板的必要谓词：`Trait<First>::value` 必须等于 `Expect`。 [poisoned_hash_helper.h 第 235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/poisoned_hash_helper.h#L235)

<a id="read-174765c97c8f70"></a> `UINT16_MAX == 65535`。该模板的必要谓词：`UINT16_MAX` 必须等于 `65535`。 [cstdint.pass.cpp 第 129 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L129)

<a id="read-46f1752398a397"></a> `UINT32_MAX == 4294967295U`。该模板的必要谓词：`UINT32_MAX` 必须等于 `4294967295U`。 [cstdint.pass.cpp 第 130 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L130)

<a id="read-e5f84aa07f91fe"></a> `UINT64_MAX == 18446744073709551615ULL`。该模板的必要谓词：`UINT64_MAX` 必须等于 `18446744073709551615ULL`。 [cstdint.pass.cpp 第 131 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L131)

<a id="read-a9dbea880424ca"></a> `UINT8_MAX == 255`。该模板的必要谓词：`UINT8_MAX` 必须等于 `255`。 [cstdint.pass.cpp 第 128 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L128)

<a id="read-03c119b5ee1333"></a> `UINTMAX_MAX == cuda::std::numeric_limits<cuda::std::uintmax_t>::max()`。该模板的必要谓词：`UINTMAX_MAX` 必须等于 `cuda::std::numeric_limits<cuda::std::uintmax_t>::max()`。 [cstdint.pass.cpp 第 185 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L185)

<a id="read-35e6ae60bfc894"></a> `UINTPTR_MAX == cuda::std::numeric_limits<cuda::std::uintptr_t>::max()`。该模板的必要谓词：`UINTPTR_MAX` 必须等于 `cuda::std::numeric_limits<cuda::std::uintptr_t>::max()`。 [cstdint.pass.cpp 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L176)

<a id="read-35ac6fa762a5eb"></a> `UINT_FAST16_MAX >= 65535`。该模板的必要谓词：`UINT_FAST16_MAX` 最小为 `65535`。 [cstdint.pass.cpp 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L147)

<a id="read-736cf868fa460a"></a> `UINT_FAST32_MAX >= 4294967295U`。该模板的必要谓词：`UINT_FAST32_MAX` 最小为 `4294967295U`。 [cstdint.pass.cpp 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L148)

<a id="read-d43c8c392c6686"></a> `UINT_FAST64_MAX >= 18446744073709551615ULL`。该模板的必要谓词：`UINT_FAST64_MAX` 最小为 `18446744073709551615ULL`。 [cstdint.pass.cpp 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L149)

<a id="read-7f3b3dbf47cbb4"></a> `UINT_FAST8_MAX >= 255`。该模板的必要谓词：`UINT_FAST8_MAX` 最小为 `255`。 [cstdint.pass.cpp 第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L146)

<a id="read-870291ba75ef68"></a> `WARPS_M == 1 &#124;&#124; CTAS_PER_ROW == 1`。该模板的必要谓词：以下任选一项：（`WARPS_M` 必须等于 `1`）；（`CTAS_PER_ROW` 必须等于 `1`）。 [ln_kernel_traits.h 第 137 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L137)

<a id="read-7cd1a56fa07d9a"></a> `WIDTH_CONTEXT_RE.search(context)`。当 `WIDTH_CONTEXT_RE.search(context)` 成立时，转到局部返回分支。 [anonymize.py 第 166 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/opt-trace-mining/scripts/anonymize.py#L166)

<a id="read-a4b329e92a0307"></a> `WarpCount::kCount == kNumWarpsPerBlock`。该模板的必要谓词：`WarpCount::kCount` 必须等于 `kNumWarpsPerBlock`。 [default_fmha_grouped.h 第 267 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L267)

<a id="read-ccf8d9162066b1"></a> `WarpCount::kCount == kNumWarpsPerBlock`。该模板的必要谓词：`WarpCount::kCount` 必须等于 `kNumWarpsPerBlock`。 [default_fmha_grouped.h 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L267)

<a id="read-2e209904659084"></a> `_5::value == 5`。该模板的必要谓词：`_5::value` 必须等于 `5`。 [integral_constant.pass.cpp 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/integral_constant.pass.cpp#L21)

<a id="read-2a79f7dbf9cf20"></a> `_5{}() == 5`。该模板的必要谓词：`_5{}()` 必须等于 `5`。 [integral_constant.pass.cpp 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/integral_constant.pass.cpp#L27)

<a id="read-5f5f2a9a9522df"></a> `_Align >= alignof(_Tp)`。该模板的必要谓词：`_Align` 最小为 `alignof(_Tp)`。 [assume_aligned.h 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__memory/assume_aligned.h#L38)

<a id="read-c29c006fdfab87"></a> `_Alignment >= alignof(_Tp)`。该模板的必要谓词：`_Alignment` 最小为 `alignof(_Tp)`。 [memcpy_async.h 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L109)

<a id="read-4974231b9173fa"></a> `_CCCL_CHAR_IS_UNSIGNED() == cuda::std::is_unsigned_v<char>`。该模板的必要谓词：`_CCCL_CHAR_IS_UNSIGNED()` 必须等于 `cuda::std::is_unsigned_v<char>`。 [climits.pass.cpp 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/c.limits/climits.pass.cpp#L95)

<a id="read-4d39e336d62440"></a> `_CCCL_OS(ANDROID) + _CCCL_OS(QNX) + _CCCL_OS(LINUX) == 0`。该模板的必要谓词：`_CCCL_OS(ANDROID) + _CCCL_OS(QNX) + _CCCL_OS(LINUX)` 必须等于 `0`。 [os.compile.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/macros/os.compile.pass.cpp#L41)

<a id="read-02ee7106982766"></a> `_CCCL_OS(ANDROID) + _CCCL_OS(QNX) == 1`。该模板的必要谓词：`_CCCL_OS(ANDROID) + _CCCL_OS(QNX)` 必须等于 `1`。 [os.compile.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/macros/os.compile.pass.cpp#L35)

<a id="read-d1cc3e62afc89b"></a> `_CCCL_OS(LINUX) == 1`。该模板的必要谓词：`_CCCL_OS(LINUX)` 必须等于 `1`。 [os.compile.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/macros/os.compile.pass.cpp#L34)

<a id="read-5fc7eb9aa84a39"></a> `_CCCL_OS(WINDOWS) + _CCCL_OS(LINUX) == 1`。该模板的必要谓词：`_CCCL_OS(WINDOWS) + _CCCL_OS(LINUX)` 必须等于 `1`。 [os.compile.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/macros/os.compile.pass.cpp#L32)

<a id="read-1c78e68b4a6db9"></a> `_CCCL_OS(WINDOWS) == 0`。该模板的必要谓词：`_CCCL_OS(WINDOWS)` 必须等于 `0`。 [os.compile.pass.cpp 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/macros/os.compile.pass.cpp#L38)

<a id="read-db0a2ad21a65fb"></a> `_CCCL_TYPEID_CONSTEXPR(const int) == _CCCL_TYPEID_CONSTEXPR(int)`。该模板的必要谓词：`_CCCL_TYPEID_CONSTEXPR(const int)` 必须等于 `_CCCL_TYPEID_CONSTEXPR(int)`。 [typeid.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/typeid/typeid.pass.cpp#L53)

<a id="read-ee3b3ee5e6d9ed"></a> `_CCCL_TYPEID_CONSTEXPR(int&) != _CCCL_TYPEID_CONSTEXPR(int)`。该模板的必要谓词：`_CCCL_TYPEID_CONSTEXPR(int&)` 必须不同于 `_CCCL_TYPEID_CONSTEXPR(int)`。 [typeid.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/typeid/typeid.pass.cpp#L54)

<a id="read-42a72ad11d7bcf"></a> `_CCCL_TYPEID_CONSTEXPR(int) != _CCCL_TYPEID_CONSTEXPR(float)`。该模板的必要谓词：`_CCCL_TYPEID_CONSTEXPR(int)` 必须不同于 `_CCCL_TYPEID_CONSTEXPR(float)`。 [typeid.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/typeid/typeid.pass.cpp#L51)

<a id="read-f7cf7d568b52f7"></a> `_CCCL_TYPEID_CONSTEXPR(int) == _CCCL_TYPEID_CONSTEXPR(int)`。该模板的必要谓词：`_CCCL_TYPEID_CONSTEXPR(int)` 必须等于 `_CCCL_TYPEID_CONSTEXPR(int)`。 [typeid.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/typeid/typeid.pass.cpp#L49)

<a id="read-1565a2bb9dea0d"></a> `_Fmt != __fp_format::__fp8_nv_e8m0`。该模板的必要谓词：`_Fmt` 必须不同于 `__fp_format::__fp8_nv_e8m0`。 [constants.h 第 330 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__floating_point/constants.h#L330)

<a id="read-9eba83119adc1d"></a> `_Fmt != __fp_format::__invalid`。该模板的必要谓词：`_Fmt` 必须不同于 `__fp_format::__invalid`。 [cccl_fp.h 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__floating_point/cccl_fp.h#L39)

<a id="read-33cdd19eefc105"></a> `_Ip < sizeof...(_Types)`。该模板的必要谓词：`_Ip` 必须小于 `sizeof...(_Types)`。 [variant_traits.h 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__variant/variant_traits.h#L79)

<a id="read-5701c274cfe97a"></a> `_Ip < sizeof...(_Types)`。该模板的必要谓词：`_Ip` 必须小于 `sizeof...(_Types)`。 [get.h 第 66 行等 6 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__variant/get.h#L66)

<a id="read-e47385a639273d"></a> `_Ip < sizeof...(_Types)`。该模板的必要谓词：`_Ip` 必须小于 `sizeof...(_Types)`。 [tuple_element.h 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__tuple_dir/tuple_element.h#L63)

<a id="read-f758136bc5a4de"></a> `_LIBCUDACXX_CUDA_ABI_VERSION == 4`。该模板的必要谓词：`_LIBCUDACXX_CUDA_ABI_VERSION` 必须等于 `4`。 [namespaces.h 第 53 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__internal/namespaces.h#L53)

<a id="read-9970b197e7e394"></a> `_Sp <= _Ep`。该模板的必要谓词：`_Sp` 最大为 `_Ep`。 [make_tuple_types.h 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__tuple_dir/make_tuple_types.h#L95)

<a id="read-b3835bf38e3211"></a> `_WordCount == 2 &#124;&#124; _WordCount == 4`。该模板的必要谓词：以下任选一项：（`_WordCount` 必须等于 `2`）；（`_WordCount` 必须等于 `4`）。 [philox_engine.h 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__random/philox_engine.h#L96)

<a id="read-8f5e680a1e26a9"></a> `__COUNTER__ >= 1000`。该模板的必要谓词：`__COUNTER__` 最小为 `1000`。 [stress_test_variant_overloads_impl.sh.cpp 第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/stress_tests/stress_test_variant_overloads_impl.sh.cpp#L121)

<a id="read-697362cd30cc7c"></a> `__M == 0 &#124;&#124; __A < __M`。该模板的必要谓词：以下任选一项：（`__M` 必须等于 `0`）；（`__A` 必须小于 `__M`）。 [linear_congruential_engine.h 第 209 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__random/linear_congruential_engine.h#L209)

<a id="read-7c116b3e03069f"></a> `__M == 0 &#124;&#124; __C < __M`。该模板的必要谓词：以下任选一项：（`__M` 必须等于 `0`）；（`__C` 必须小于 `__M`）。 [linear_congruential_engine.h 第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__random/linear_congruential_engine.h#L210)

<a id="read-fd090b83c39431"></a> `__ThreadBlockRank >= 1 && __ThreadBlockRank <= 3`。该模板的必要谓词：同时满足：（`__ThreadBlockRank` 最小为 `1`）；（`__ThreadBlockRank` 最大为 `3`）。 [for_each_canceled.h 第 238 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/for_each_canceled.h#L238)

<a id="read-b1298ba7281d44"></a> `__arg != __fmt_arg_t::__none`。该模板的必要谓词：`__arg` 必须不同于 `__fmt_arg_t::__none`。 [format_arg_store.h 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__format/format_arg_store.h#L131)

<a id="read-de9d1bf603b8d1"></a> `__cccl_ptx_isa >= 840 && (sizeof(_Type) == 16)`。该模板的必要谓词：同时满足：（`__cccl_ptx_isa` 最小为 `840`）；（`_Type 的字节数` 必须等于 `16`）。 [exchange.h 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/codegen/generators/exchange.h#L64)

<a id="read-4337182e5d8f6e"></a> `__cccl_ptx_isa >= 840 && (sizeof(_Type) == 16)`。该模板的必要谓词：同时满足：（`__cccl_ptx_isa` 最小为 `840`）；（`_Type 的字节数` 必须等于 `16`）。 [compare_and_swap.h 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/codegen/generators/compare_and_swap.h#L66)

<a id="read-c990d1a2d4bd85"></a> `__cccl_ptx_isa >= 840 && (sizeof(_Type) == 16)`。该模板的必要谓词：同时满足：（`__cccl_ptx_isa` 最小为 `840`）；（`_Type 的字节数` 必须等于 `16`）。 [ld_st.h 第 82 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/codegen/generators/ld_st.h#L82)

<a id="read-9746004545491e"></a> `__cccl_ptx_isa >= 840 && (sizeof(_Type) == 16)`。该模板的必要谓词：同时满足：（`__cccl_ptx_isa` 最小为 `840`）；（`_Type 的字节数` 必须等于 `16`）。 [cuda_ptx_generated.h 第 701 行等 66 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__atomic/functions/cuda_ptx_generated.h#L701)

<a id="read-de0d87ea0f136b"></a> `__fp_format_of_v<_Tp> != __fp_format::__fp8_nv_e8m0`。该模板的必要谓词：`__fp_format_of_v<_Tp>` 必须不同于 `__fp_format::__fp8_nv_e8m0`。 [constants.h 第 337 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__floating_point/constants.h#L337)

<a id="read-a4fc7bd959bace"></a> `__least_max_value <= ::cuda::std::__atomic_semaphore<_Sco, __least_max_value>::max()`。该模板的必要谓词：`__least_max_value` 最大为 `::cuda::std::__atomic_semaphore<_Sco, __least_max_value>::max()`。 [counting_semaphore.h 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__semaphore/counting_semaphore.h#L34)

<a id="read-2a8a9c33d982dc"></a> `__least_max_value <= __atomic_semaphore<thread_scope_system, __least_max_value>::max()`。该模板的必要谓词：`__least_max_value` 最大为 `__atomic_semaphore<thread_scope_system, __least_max_value>::max()`。 [counting_semaphore.h 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__semaphore/counting_semaphore.h#L33)

<a id="read-49384242b0ca24"></a> `a.dtype != torch.bfloat16`。当 `a.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [gemm_bf16_fp4.py 第 45 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4.py#L45)

<a id="read-7201cd5151ddb8"></a> `a.dtype != torch.bfloat16 or b.dtype != torch.bfloat16`。当 （`a.dtype` 不等于 `torch.bfloat16`） 或 （`b.dtype` 不等于 `torch.bfloat16`） 成立时，拒绝或抛错。 [core.py 第 48 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L48)

<a id="read-8dc434eeba41ac"></a> `a.dtype != torch.float8_e4m3fn`。当 `a.dtype` 不等于 `torch.float8_e4m3fn` 成立时，拒绝或抛错。 [deep_gemm.py 第 1405 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1405)

<a id="read-11937def740b15"></a> `a.dtype != torch.float8_e4m3fn`。当 `a.dtype` 不等于 `torch.float8_e4m3fn` 成立时，拒绝或抛错。 [deep_gemm.py 第 1518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1518)

<a id="read-381bb6554fce1e"></a> `a.dtype == torch.bfloat16`。当 `a.dtype` 等于 `torch.bfloat16` 成立时，转到局部返回分支。 [reference_delta_rule.py 第 42 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/reference_delta_rule.py#L42)

<a id="read-f50e0950416244"></a> `a.dtype not in (torch.float16, torch.bfloat16)`。当 `a.dtype` 不属于 `(torch.float16, torch.bfloat16)` 成立时，拒绝或抛错。 [fp8_quantization.py 第 421 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L421)

<a id="read-71e2507f363f7c"></a> `a.dtype not in (torch.float4_e2m1fn_x2, torch.uint8)`。当 `a.dtype` 不属于 `(torch.float4_e2m1fn_x2, torch.uint8)` 成立时，拒绝或抛错。 [core.py 第 444 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L444)

<a id="read-ab68a40a8761d4"></a> `a.dtype not in (torch.float8_e4m3fn, torch.float8_e5m2)`。当 `a.dtype` 不属于 `(torch.float8_e4m3fn, torch.float8_e5m2)` 成立时，拒绝或抛错。 [core.py 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L166)

<a id="read-f557c58a31af7c"></a> `a.dtype not in (torch.float8_e4m3fn, torch.float8_e5m2)`。当 `a.dtype` 不属于 `(torch.float8_e4m3fn, torch.float8_e5m2)` 成立时，拒绝或抛错。 [core.py 第 301 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L301)

<a id="read-ee71885161baae"></a> `a.ndim != 2`。当 `a.ndim` 不等于 `2` 成立时，拒绝或抛错。 [core.py 第 54 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L54)

<a id="read-104cf8844ddcd9"></a> `a.ndim != 2`。当 `a.ndim` 不等于 `2` 成立时，拒绝或抛错。 [core.py 第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L174)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
