# PORTABLE gemm · 编译时的形状与类型条件（21）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## numeric_conversion · `NumericArrayConverterPacked4Element`

<a id="gate-25cad536ea1242c8"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 1472 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1472)

<a id="gate-22ce47269c3ab817"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@f3fde583 第 2002 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2002)

<a id="gate-2f7a4c294119ed05"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 2002 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2002)

## numeric_conversion · `NumericConverter<integer_subbyte<Bits, /* Signed = */ false>, float, Round>::convert`

<a id="gate-6080b26a5adc26c8"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@f3fde583 第 354 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L354)

<a id="gate-231edc98f37dba90"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@df18f5e4 第 354 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L354)

## numeric_conversion · `NumericConverter<integer_subbyte<Bits, /* Signed = */ true>, float, Round>::convert`

<a id="gate-a5a864578b64a6f8"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@f3fde583 第 327 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L327)

<a id="gate-92f831778b0d88a4"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@df18f5e4 第 327 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L327)

## numeric_conversion · `PackPredicates`

<a id="gate-edf864ae6cfc817f"></a> `N` 可被 `4` 整除。 [cute-gemm@37f3a01e 第 3692 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3692)

<a id="gate-301b4e72de5c5d3d"></a> `N` 可被 `4` 整除。 [cutlass@f3fde583 第 7072 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L7072)

<a id="gate-4f6ae54a9adaf900"></a> `N` 可被 `4` 整除。 [cutlass@df18f5e4 第 6956 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6956)

## numeric_conversion · `UnpackPredicates`

<a id="gate-81d1435df54e5ee9"></a> `N` 可被 `4` 整除。 [cute-gemm@37f3a01e 第 3720 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3720)

<a id="gate-4cf9a34c1426c31b"></a> `N` 可被 `4` 整除。 [cutlass@f3fde583 第 7100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L7100)

<a id="gate-a800bf5244b32606"></a> `N` 可被 `4` 整除。 [cutlass@df18f5e4 第 6984 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6984)

## numeric_conversion · `VectorizedConverter::convert_helper`

<a id="gate-62412956910c2343"></a> 同时满足：（`Offset` 最小为 `0`）；（`Offset` 最大为 `ArrayConverter::result_type::kElements`）。 [cute-gemm@37f3a01e 第 2537 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2537)

<a id="gate-eb3bf2b565013f20"></a> 同时满足：（`Offset` 最小为 `0`）；（`Offset` 最大为 `ArrayConverter::result_type::kElements`）。 [cutlass@f3fde583 第 4331 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4331)

<a id="gate-6a08e261a3a1346a"></a> 同时满足：（`Offset` 最小为 `0`）；（`Offset` 最大为 `ArrayConverter::result_type::kElements`）。 [cutlass@df18f5e4 第 4332 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4332)

<a id="gate-5ab196907d9929aa"></a> 以下任选一项：（`ParentWidth` 必须等于 `0`）；（`ParentWidth` 必须大于 `ResultVectorArray::kElements`）。 [cute-gemm@37f3a01e 第 2539 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2539)

<a id="gate-2a4f4fb4eac99847"></a> 以下任选一项：（`ParentWidth` 必须等于 `0`）；（`ParentWidth` 必须大于 `ResultVectorArray::kElements`）。 [cutlass@f3fde583 第 4333 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4333)

<a id="gate-befe0ab9ac7db256"></a> 以下任选一项：（`ParentWidth` 必须等于 `0`）；（`ParentWidth` 必须大于 `ResultVectorArray::kElements`）。 [cutlass@df18f5e4 第 4334 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4334)

<a id="gate-807a79f59c14186a"></a> `ResultVectorArray::kElements` 必须等于 `SourceVectorArray::kElements`。 [cute-gemm@37f3a01e 第 2532 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2532)

<a id="gate-69c06d7f72df7e4b"></a> `ResultVectorArray::kElements` 必须等于 `SourceVectorArray::kElements`。 [cutlass@f3fde583 第 4326 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4326)

<a id="gate-50a5e7f050a73171"></a> `ResultVectorArray::kElements` 必须等于 `SourceVectorArray::kElements`。 [cutlass@df18f5e4 第 4327 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4327)

<a id="gate-d4d12e94152f23e5"></a> `typename ArrayConverter::result_type::Element`、`typename ResultVectorArray::Element` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 2533 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2533)

<a id="gate-e581eb9fa2b81d7f"></a> `typename ArrayConverter::result_type::Element`、`typename ResultVectorArray::Element` 必须满足“类型相同”。 [cutlass@f3fde583 第 4327 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4327)

<a id="gate-088394772cb8402c"></a> `typename ArrayConverter::result_type::Element`、`typename ResultVectorArray::Element` 必须满足“类型相同”。 [cutlass@df18f5e4 第 4328 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4328)

<a id="gate-2b2801aa52b30a38"></a> `typename ArrayConverter::source_type::Element`、`typename SourceVectorArray::Element` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 2535 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2535)

<a id="gate-64e4c5f4e273861b"></a> `typename ArrayConverter::source_type::Element`、`typename SourceVectorArray::Element` 必须满足“类型相同”。 [cutlass@f3fde583 第 4329 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4329)

<a id="gate-387055afb1966966"></a> `typename ArrayConverter::source_type::Element`、`typename SourceVectorArray::Element` 必须满足“类型相同”。 [cutlass@df18f5e4 第 4330 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4330)

<a id="gate-1efc38dd16f96360"></a> `remainder == (total_elements` 可被 `ParentWidth` 整除。 [cute-gemm@37f3a01e 第 2519 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2519)

<a id="gate-4798e97db5d34f44"></a> `remainder == (total_elements` 可被 `ParentWidth` 整除。 [cutlass@f3fde583 第 4313 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4313)

<a id="gate-a67c8a75292f966c"></a> `remainder == (total_elements` 可被 `ParentWidth` 整除。 [cutlass@df18f5e4 第 4314 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4314)

<a id="gate-7cab1954f092a9cb"></a> `sizeof...(OtherVectorArrays)` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 2531 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2531)

<a id="gate-1131db31aa6943a0"></a> `sizeof...(OtherVectorArrays)` 可被 `2` 整除。 [cutlass@f3fde583 第 4325 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4325)

<a id="gate-ce68b1b0839d1ec9"></a> `sizeof...(OtherVectorArrays)` 可被 `2` 整除。 [cutlass@df18f5e4 第 4326 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4326)

<a id="gate-8054c5352dcc1f07"></a> `vector_bits_res` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 2550 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2550)

<a id="gate-b5b7f8d28ebd013b"></a> `vector_bits_res` 可被 `8` 整除。 [cutlass@f3fde583 第 4344 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4344)

<a id="gate-9e085d22b7fec6e0"></a> `vector_bits_res` 可被 `8` 整除。 [cutlass@df18f5e4 第 4345 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4345)

<a id="gate-7dff1756e5f4827b"></a> `vector_bits_src` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 2551 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2551)

<a id="gate-efa9def8350513e5"></a> `vector_bits_src` 可被 `8` 整除。 [cutlass@f3fde583 第 4345 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4345)

<a id="gate-bb493c410ec1d5fb"></a> `vector_bits_src` 可被 `8` 整除。 [cutlass@df18f5e4 第 4346 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4346)

## nvrtc_contraction · `ifndef CUDA_INCLUDE_DIR`

<a id="gate-eb84ff7580ff4cd7"></a> 当 `编译分支 CUDA_INCLUDE_DIR` 生效时，`0` 必须为真。 [cutlass@f3fde583 第 43 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_contraction.cu#L43)

<a id="gate-53cb0d92b22f65bd"></a> 当 `编译分支 CUDA_INCLUDE_DIR` 生效时，`0` 必须为真。 [cutlass@df18f5e4 第 43 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/nvrtc/thread/nvrtc_contraction.cu#L43)

## packed_stride · `::cute::Stride<IntT, cute::Int<1>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-609fd96ab8d3812e"></a> `RankT_` 最小为 `3u`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L156)

<a id="gate-3002bda19f0e0d60"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 154 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L154)

## packed_stride · `::cute::Stride<IntT, cute::Int<1>, int64_t> make_cute_packed_stride`

<a id="gate-62e5d7249cb20c48"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L79)

## packed_stride · `::cute::Stride<IntT, cute::Int<1>> make_cute_packed_stride`

<a id="gate-2d064d0c4565a162"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 53 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L53)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT, IntT, IntT>> make_cute_packed_stride`

<a id="gate-219ec3c8e1562351"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 279 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L279)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT, IntT>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-a8124d1ebed1b17c"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 470 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L470)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT, IntT>> make_cute_packed_stride`

<a id="gate-a9d1a6b0cf0b8317"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 259 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L259)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-c51e6c57390c773a"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 451 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L451)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT>> make_cute_packed_stride`

<a id="gate-069912a84ead7fd4"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L241)

## packed_stride · `::cute::Stride<StrideIntT, cute::Int<1>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-7966b368e9e9a315"></a> `StrideIntT` 必须满足整型条件。 [cutlass@f3fde583 第 119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L119)

## packed_stride · `::cute::Stride<cute::Int<1>, IntT, int64_t> make_cute_packed_stride`

<a id="gate-c199a2a296f712ef"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L97)

## packed_stride · `::cute::Stride<cute::Int<1>, IntT> make_cute_packed_stride`

<a id="gate-f348cd7954c731cb"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L64)

<a id="gate-b117c2737d006c0b"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 393 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L393)

<a id="gate-f8e3f55cc2cd90c1"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 410 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L410)

<a id="gate-12d21876cef4ea2c"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 427 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L427)

## packed_stride · `::cute::Stride<cute::Int<1>, StrideIntT, cute::Int<0>> make_cute_packed_stride`

<a id="gate-0e9e3a12a331d609"></a> `StrideIntT` 必须满足整型条件。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L130)

## packed_stride · `::cute::Stride<cute::Int<1>, cute::Stride<IntT, IntT, IntT, IntT>> make_cute_packed_stride`

<a id="gate-3aa6fa65fee07ebc"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 361 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L361)

## packed_stride · `::cute::Stride<cute::Int<1>, cute::Stride<IntT, IntT, IntT>> make_cute_packed_stride`

<a id="gate-45be635f1ab8f0e2"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 332 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L332)

## packed_stride · `::cute::Stride<cute::Int<1>, cute::Stride<IntT, IntT>> make_cute_packed_stride`

<a id="gate-fcfdec7e04c007e5"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 306 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L306)

## packed_stride · `::cute::Stride<cute::Stride<IntT, IntT, IntT, IntT>, cute::Int<1>> make_cute_packed_stride`

<a id="gate-28af19648575ac2e"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L218)

## packed_stride · `::cute::Stride<cute::Stride<IntT, IntT, IntT>, cute::Int<1>> make_cute_packed_stride`

<a id="gate-655f52cabd624dfc"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L200)

## packed_stride · `::cute::Stride<cute::Stride<IntT, IntT>, cute::Int<1>> make_cute_packed_stride`

<a id="gate-9dac27de76404a8c"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 183 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L183)

## packed_stride · `::cute::Stride<cute::Stride<cute::Int<1>, IntT, IntT>, IntT, cute::Int<0>> make_cute_packed_stride`

<a id="gate-6bd6e887e394033b"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 536 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L536)

## packed_stride · `::cute::Stride<cute::Stride<cute::Int<1>, IntT>, IntT, cute::Int<0>> make_cute_packed_stride`

<a id="gate-cc7e5c1d20ff73bc"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 517 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L517)

## packed_stride · `packed_stride`

<a id="gate-33595d0e47a62a88"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 491 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L491)

<a id="gate-66b8d07f4fb42117"></a> `IntT` 必须满足整型条件。 [cutlass@f3fde583 第 557 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/packed_stride.hpp#L557)

## pipeline_tma_async_warp_specialized · `::384, 1) __global__ static void`

<a id="gate-ffa8b28039db033a"></a> 当 `条件分支 (warp_group_idx == 0)，前项的 else 分支，条件分支 (warp_group_idx == 1)` 生效时，`K_PIPE_MMAS` 必须小于 `Stages`。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L179)

## pipeline_tma_async_warp_specialized_persistent · `CollectiveSimulation::math_wg_simulation`

<a id="gate-f112042f2194bff8"></a> `K_PIPE_MMAS` 必须小于 `Stages`。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L126)

## platform · `::CUTLASS_HOST_DEVICE bit_cast`

<a id="gate-0e02ab418ef633e9"></a> `To 的字节数` 必须等于 `From 的字节数`。 [cute-gemm@37f3a01e 第 658 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/platform/platform.h#L658)

<a id="gate-59f455f898f0f481"></a> `To 的字节数` 必须等于 `From 的字节数`。 [cutlass@f3fde583 第 550 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/platform/platform.h#L550)

<a id="gate-28d58af928b34f19"></a> `To 的字节数` 必须等于 `From 的字节数`。 [cutlass@df18f5e4 第 551 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/platform/platform.h#L551)

## pointer · `::TEST`

<a id="gate-b1b85eec16b61c2d"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 54 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/pointer.cpp#L54)

<a id="gate-6ad7a9f56f5dfcbe"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 67 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/pointer.cpp#L67)

<a id="gate-10fe0ca39b4472c5"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/pointer.cpp#L82)

<a id="gate-5924552e2cf5cd04"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/pointer.cpp#L90)

<a id="gate-cc50407c480aa8d3"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/pointer.cpp#L99)

<a id="gate-66cc9ed0a8e375bb"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/pointer.cpp#L106)

<a id="gate-5cff7d9ee47b49d9"></a> `CuTe_core / Pointer`。 `decltype(gmem_p1)`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 58 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/pointer.cpp#L58)

<a id="gate-e8a021cc14e9e438"></a> `CuTe_core / Pointer`。 `decltype(gmem_p1)`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/pointer.cpp#L71)

## pointer · `tmem_ptr::operator*`

<a id="gate-b69d01a2d292e5ed"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 301 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer.hpp#L301)

<a id="gate-37fd972483f17c8b"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 317 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer.hpp#L317)

## pointer_flagged · `::as_position_independent_swizzle_tensor`

<a id="gate-ad6da9190baccb80"></a> `remove_cvref_t<Tensor>` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 105 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer_flagged.hpp#L105)

<a id="gate-49178dda3b248f43"></a> `remove_cvref_t<Tensor>` 必须满足共享内存条件。 [cutlass@f3fde583 第 103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L103)

<a id="gate-484ec9060cacd7dd"></a> `remove_cvref_t<Tensor>` 必须满足共享内存条件。 [cutlass@df18f5e4 第 103 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L103)

## pointer_flagged · `::downcast`

<a id="gate-4ca45f770aa17938"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L163)

<a id="gate-070d77bfd3c49177"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 163 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L163)

## pointer_flagged · `::make_tensor`

<a id="gate-4a4184613fe9d851"></a> `B` 必须等于 `sizeof_bits<iter_value_t<Iterator>>::value`。 [cute-gemm@37f3a01e 第 66 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer_flagged.hpp#L66)

<a id="gate-e8581d7a0239e369"></a> `B` 必须等于 `sizeof_bits<iter_value_t<Iterator>>::value`。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L64)

<a id="gate-170f0f0e307b2c73"></a> `B` 必须等于 `sizeof_bits<iter_value_t<Iterator>>::value`。 [cutlass@df18f5e4 第 64 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L64)

<a id="gate-5daec071c1df249e"></a> `B` 必须等于 `sizeof_bits<typename iter_value_t<Iterator>::raw_type>::value`。 [cutlass@f3fde583 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L145)

<a id="gate-e97971f062e90af9"></a> `B` 必须等于 `sizeof_bits<typename iter_value_t<Iterator>::raw_type>::value`。 [cutlass@df18f5e4 第 145 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L145)

<a id="gate-100a249484466cfd"></a> `S` 必须等于 `iter_value_t<Iterator>::sparsity`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L144)

<a id="gate-aaf585dc42013ef2"></a> `S` 必须等于 `iter_value_t<Iterator>::sparsity`。 [cutlass@df18f5e4 第 144 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L144)

<a id="gate-236a05600c0cde63"></a> `Iterator` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 65 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer_flagged.hpp#L65)

<a id="gate-fa1a45996d830aac"></a> `Iterator` 必须满足共享内存条件。 [cutlass@f3fde583 第 63 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L63)

<a id="gate-1090974bb9cdde83"></a> `Iterator` 必须满足共享内存条件。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L141)

<a id="gate-791b4452c3e6790d"></a> `Iterator` 必须满足共享内存条件。 [cutlass@df18f5e4 第 63 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L63)

<a id="gate-5ca12046028dd3a7"></a> `Iterator` 必须满足共享内存条件。 [cutlass@df18f5e4 第 141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L141)

<a id="gate-8f50cb9806f19393"></a> `iter_value_t<Iterator>` 必须满足稀疏元素类型条件。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L143)

<a id="gate-6b85a51c2185e7e6"></a> `iter_value_t<Iterator>` 必须满足稀疏元素类型条件。 [cutlass@df18f5e4 第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L143)

## pointer_flagged · `::upcast`

<a id="gate-2be3937fe285d675"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L155)

<a id="gate-8d2f71755e2df209"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 155 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L155)

## pointer_sparse · `::recast_ptr`

<a id="gate-4db826f08bdea186"></a> `NewT` 必须排除稀疏元素类型条件。 [cutlass@f3fde583 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_sparse.hpp#L150)

## pointer_sparse · `sparse_ptr`

<a id="gate-a9241af4698b8917"></a> `Sparsity` 必须等于 `iter_value_t<Iterator>::sparsity`。 [cutlass@f3fde583 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_sparse.hpp#L109)

<a id="gate-9c9f7125c4885ba3"></a> `value_type` 必须满足稀疏元素类型条件。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_sparse.hpp#L108)

## predicated_tile_access_iterator_residual_last · `::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`

<a id="gate-6305f1088dc87c1b"></a> `ThreadMap::kElementsPerAccess` 可被 `AccessType::kElements` 整除。 [cutlass@f3fde583 第 134 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L134)

<a id="gate-64f0786a93cc09cb"></a> `ThreadMap::kElementsPerAccess` 可被 `AccessType::kElements` 整除。 [cutlass@f3fde583 第 940 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L940)

<a id="gate-75b2c2ad22b43a83"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L101)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
