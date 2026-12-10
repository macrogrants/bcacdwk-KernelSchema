# PORTABLE attention · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## 91_fp4_gemv · `::run_fp4_gemv_device`

<a id="gate-d66b15ea71f57b6d"></a> `kVectorSize` 必须等于 `ThreadShape::kM`。 [cutlass@71275920 第 823 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L823)

## 91_fp4_gemv · `TestbedGemvFp4SFDBase`

<a id="gate-7582c229c261aa5c"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@71275920 第 160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L160)

<a id="gate-1f9fa79c5baeaad4"></a> `ElementCompute`、`float` 必须满足“类型相同”。 [cutlass@71275920 第 174 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L174)

<a id="gate-bf9ea9fcd27b4d22"></a> `LayoutA`、`cutlass::layout::RowMajor` 必须满足“类型相同”。 [cutlass@71275920 第 154 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L154)

<a id="gate-aed0fea80e1428ee"></a> `LayoutC`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@71275920 第 163 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L163)

<a id="gate-a3c6658bb332f4f3"></a> `LayoutD`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@71275920 第 166 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L166)

<a id="gate-f602c155d2250d42"></a> `LayoutSFD`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@71275920 第 169 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L169)

<a id="gate-d7b29519fe7010f0"></a> `cutlass::sizeof_bits<ElementSFA>::value` 必须等于 `8`。 [cutlass@71275920 第 155 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L155)

<a id="gate-e29393141c70d014"></a> `cutlass::sizeof_bits<ElementSFB>::value` 必须等于 `8`。 [cutlass@71275920 第 161 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L161)

<a id="gate-9c721314379577f9"></a> `kVectorSize` 必须等于 `16`。 [cutlass@71275920 第 177 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L177)

## alibi · `Alibi::apply_alibi`

<a id="gate-eb86e6938e1a5747"></a> `Layout::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 36 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/alibi.h#L36)

## alignment · `::is_byte_aligned`

<a id="gate-b2adfb66bea7dfd0"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@71275920 第 47 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/alignment.hpp#L47)

## arithmetic_tuple · `::ArithmeticTuple<T...> operator+`

<a id="gate-f3118db27aa79874"></a> `u` 必须等于 `0`。 [cutlass@71275920 第 158 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/arithmetic_tuple.hpp#L158)

## arithmetic_tuple · `::ArithmeticTuple<T...> operator-`

<a id="gate-6da13f38c8658abc"></a> `u` 必须等于 `0`。 [cutlass@71275920 第 174 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/arithmetic_tuple.hpp#L174)

## arithmetic_tuple · `::ArithmeticTuple<U...> operator+`

<a id="gate-e4651205ea8f61fd"></a> `t` 必须等于 `0`。 [cutlass@71275920 第 150 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/arithmetic_tuple.hpp#L150)

## arithmetic_tuple · `::ArithmeticTuple<U...> operator-`

<a id="gate-46acf6c6a78ececb"></a> `t` 必须等于 `0`。 [cutlass@71275920 第 166 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/arithmetic_tuple.hpp#L166)

## arithmetic_tuple · `::operator+`

<a id="gate-d16330abdb301f63"></a> 当 `条件分支 (sizeof...(Ms) == 0)，前项的 else 分支` 生效时，`t` 必须等于 `0`。 [cutlass@71275920 第 440 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/arithmetic_tuple.hpp#L440)

<a id="gate-0362568a649836c1"></a> 当 `条件分支 (sizeof...(Ns) == 0)，前项的 else 分支` 生效时，`u` 必须等于 `0`。 [cutlass@71275920 第 453 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/arithmetic_tuple.hpp#L453)

## array · `::get`

<a id="gate-a9e0923ab0321665"></a> `I` 必须小于 `N`。 [cutlass@71275920 第 408 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array.hpp#L408)

<a id="gate-de4ddf07d47b86a4"></a> `I` 必须小于 `N`。 [cutlass@71275920 第 416 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array.hpp#L416)

<a id="gate-27ceb927fec77220"></a> `I` 必须小于 `N`。 [cutlass@71275920 第 424 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array.hpp#L424)

## array_subbyte · `::get`

<a id="gate-7c8291dce2eaddf7"></a> `I` 必须小于 `N`。 [cutlass@71275920 第 572 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L572)

<a id="gate-c9e1447f4d347931"></a> `I` 必须小于 `N`。 [cutlass@71275920 第 580 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L580)

<a id="gate-0f3b1fda4cbacb85"></a> `I` 必须小于 `N`。 [cutlass@71275920 第 588 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L588)

## array_subbyte · `array_subbyte`

<a id="gate-92d0e740b6ca7347"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@71275920 第 404 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L404)

## array_subbyte · `subbyte_iterator`

<a id="gate-b6d0f2bc3205b41d"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@71275920 第 227 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L227)

<a id="gate-fdaa36b1cda51c7d"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@71275920 第 225 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L225)

## array_subbyte · `subbyte_reference`

<a id="gate-6c5b28fd55d1e0f5"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@71275920 第 75 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L75)

<a id="gate-0e423adeca7e1c6c"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@71275920 第 73 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L73)

## array_subbyte · `subbyte_reference::enable_if_t<!is_const_v<T_>, subbyte_reference&> operator=`

<a id="gate-399200707fdbc62d"></a> `T_`、`element_type` 必须满足“类型相同”。 [cutlass@71275920 第 128 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L128)

## b2b_conv2d_run · `B2bNonFusedConv2dRun`

<a id="gate-49ebe95b10cb5d91"></a> `kConvolutionalOperator` 必须等于 `Conv2d1::kConvolutionalOperator`。 [cutlass@71275920 第 78 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L78)

## b2b_interleaved_conv2d_run · `B2bInterleavedNonFusedConv2dRun`

<a id="gate-d0d832c304b30b6b"></a> `kConvolutionalOperator` 必须等于 `Conv2d1::kConvolutionalOperator`。 [cutlass@71275920 第 79 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L79)

## barrier · `NamedBarrierManager`

<a id="gate-c7b7e8e93f073935"></a> `MaxNumNamedBarriers + Offset` 最大为 `arch::NamedBarrier::HardwareMaxNumNamedBarriers`。 [cutlass@71275920 第 232 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/barrier.h#L232)

<a id="gate-78d4438c0ead1742"></a> `MaxNumNamedBarriers` 最大为 `arch::NamedBarrier::HardwareMaxNumNamedBarriers`。 [cutlass@71275920 第 231 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/barrier.h#L231)

## batch_pod · `::BatchPODWithKVCacheTensorDispatched`

<a id="gate-5572ddfe2078acb4"></a> 当 `编译分支 FLASHINFER_BATCH_POD_CUH_` 生效时，`typename PrefillParams::DTypeKV`、`typename DecodeParams::DTypeKV` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L172)

<a id="gate-8afff9c16d5f7e2c"></a> 当 `编译分支 FLASHINFER_BATCH_POD_CUH_` 生效时，`typename PrefillParams::DTypeO`、`typename DecodeParams::DTypeO` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L174)

<a id="gate-7c608c10ce228e52"></a> 当 `编译分支 FLASHINFER_BATCH_POD_CUH_` 生效时，`typename PrefillParams::DTypeQ`、`typename DecodeParams::DTypeQ` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L171)

## bfloat16 · `bfloat16_t::bfloat16_t`

<a id="gate-74852471e456c707"></a> 同时满足：（`T` 必须满足整型条件）；（`T 的字节数` 必须等于 `4`）。 [cutlass@71275920 第 85 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L85)

## bit_field · `bit_field`

<a id="gate-fd0245602b34b8c8"></a> 同时满足：（`0` 必须小于 `NumBits`）；（`NumBits` 最大为 `64`）。 [cutlass@71275920 第 50 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/bit_field.hpp#L50)

<a id="gate-1b707d683e5a9675"></a> 以下任选一项：（`OtherValueType 的字节数` 必须等于 `value_type 的字节数`）；（`OtherValueType`、`dummy_type` 必须满足“类型相同”）。 [cutlass@71275920 第 63 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/bit_field.hpp#L63)

## blockwise_scale_layout · `Sm1xxBlockwiseScaleConfig::smem_atom_layoutSFA`

<a id="gate-cba86cbb90657f19"></a> `CtaShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 78 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/blockwise_scale_layout.hpp#L78)

## blockwise_scale_layout · `Sm1xxBlockwiseScaleConfig::smem_atom_layoutSFB`

<a id="gate-094ecda95914baf0"></a> `CtaShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 108 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/blockwise_scale_layout.hpp#L108)

## cluster_launch · `tag_t`

<a id="gate-1c01d0d7b2830e29"></a> 当 `编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)` 生效时，`OverloadedOperatorAmpersand 的字节数` 必须等于 `4 * int 的字节数`。 [cutlass@71275920 第 187 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cluster_launch/cluster_launch.cu#L187)

## coalesce · `::test_coalesce`

<a id="gate-84199112179c480d"></a> `depth(coalesce_layout)` 最大为 `Int<1>{}`。 [cutlass@71275920 第 48 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/coalesce.cpp#L48)

## compact_xmajor · `::TEST`

<a id="gate-df51c63efbb20b83"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(1)` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 46 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L46)

<a id="gate-5ed71931dc16998c"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(8)` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 47 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L47)

<a id="gate-d62232e0f568fe48"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<1>{})` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 41 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L41)

<a id="gate-24cfafea81b0b3ea"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 42 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L42)

<a id="gate-e4b1bfdaeab8f3bd"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<8>{})` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 43 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L43)

<a id="gate-1a293daa02598f43"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`。 [cutlass@71275920 第 44 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L44)

<a id="gate-630f6195daeca242"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@71275920 第 52 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L52)

<a id="gate-974d5272b11c9bbe"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@71275920 第 58 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L58)

<a id="gate-60534f739f1bcee1"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@71275920 第 64 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L64)

<a id="gate-b04f8194aae561e4"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@71275920 第 70 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L70)

<a id="gate-528f8a43278f71f6"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@71275920 第 76 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L76)

<a id="gate-32bfe98e243f0c03"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L82)

<a id="gate-f527b0f85987af84"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(1)` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 144 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L144)

<a id="gate-ab2ccc2e9b84c923"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(8)` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 145 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L145)

<a id="gate-5507595e78ec580b"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<1>{})` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 139 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L139)

<a id="gate-c5d05c983bd8ca38"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 140 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L140)

<a id="gate-e90e81078d91527a"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<8>{})` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 141 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L141)

<a id="gate-f28432b45747a04e"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`。 [cutlass@71275920 第 142 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L142)

<a id="gate-099d6a01d419fed5"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@71275920 第 150 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L150)

<a id="gate-017286f68f078a74"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@71275920 第 156 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L156)

<a id="gate-06ce7eef14c3827b"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@71275920 第 162 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L162)

<a id="gate-f853fc1858d3537b"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@71275920 第 168 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L168)

<a id="gate-7bdc1f3af8bc039b"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@71275920 第 174 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L174)

<a id="gate-17a698a474583251"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@71275920 第 180 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/compact_xmajor.cpp#L180)

## complex · `::TEST`

<a id="gate-54b709dfea6ffe95"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_d)`、`double` 必须满足“类型相同”。 [cutlass@71275920 第 136 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L136)

<a id="gate-2d6fa5789f1a8b09"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_f)`、`float` 必须满足“类型相同”。 [cutlass@71275920 第 152 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L152)

<a id="gate-04c67ab95c5f90ec"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@71275920 第 167 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L167)

<a id="gate-5c94a63955fa55cc"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_d)`、`double` 必须满足“类型相同”。 [cutlass@71275920 第 144 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L144)

<a id="gate-26f5469000e5ff04"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_d)`、`double` 必须满足“类型相同”。 [cutlass@71275920 第 200 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L200)

<a id="gate-50decca3ba775af7"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_f)`、`float` 必须满足“类型相同”。 [cutlass@71275920 第 160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L160)

<a id="gate-8eb43cc2d8549a8e"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_f)`、`float` 必须满足“类型相同”。 [cutlass@71275920 第 212 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L212)

<a id="gate-91f8cf47ec659ee5"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_i)`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 188 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L188)

<a id="gate-fd0aa859131219e9"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_i)`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 236 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L236)

<a id="gate-9ac61de77e5d580b"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@71275920 第 175 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L175)

<a id="gate-07725786f3e3edf2"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@71275920 第 224 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L224)

<a id="gate-8ca46a80edcc5401"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_d)`、`double` 必须满足“类型相同”。 [cutlass@71275920 第 140 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L140)

<a id="gate-6db4ea0aa4bad49e"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_d)`、`double` 必须满足“类型相同”。 [cutlass@71275920 第 196 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L196)

<a id="gate-9180e73b61a2132d"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_f)`、`float` 必须满足“类型相同”。 [cutlass@71275920 第 156 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L156)

<a id="gate-e867bcddbee4354d"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_f)`、`float` 必须满足“类型相同”。 [cutlass@71275920 第 208 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L208)

<a id="gate-4e3f47739b19abf9"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_i)`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 184 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L184)

<a id="gate-55d95ea474d44820"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_i)`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 232 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L232)

<a id="gate-6e1c08121259dc7e"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@71275920 第 171 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L171)

<a id="gate-56638752c4921e8f"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@71275920 第 220 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L220)

<a id="gate-d5b813b5c27865c6"></a> `complex / real_and_imag_with_custom_types`。 `decltype(x_i)`、`FakeReal` 必须满足“类型相同”。 [cutlass@71275920 第 346 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L346)

<a id="gate-1431aaf99748471b"></a> `complex / real_and_imag_with_custom_types`。 `decltype(x_r)`、`FakeReal` 必须满足“类型相同”。 [cutlass@71275920 第 343 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L343)

<a id="gate-58c64be70c6013a1"></a> `complex / real_and_imag_with_custom_types`。 `decltype(z_i)`、`FakeReal` 必须满足“类型相同”。 [cutlass@71275920 第 356 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L356)

<a id="gate-054012149b718a81"></a> `complex / real_and_imag_with_custom_types`。 `decltype(z_r)`、`FakeReal` 必须满足“类型相同”。 [cutlass@71275920 第 353 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L353)

## complex · `::conj_tester`

<a id="gate-2bbd98c7acf2365f"></a> `decltype(z_c)`、`T` 必须满足“类型相同”。 [cutlass@71275920 第 368 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L368)

<a id="gate-78dc9a0779d78174"></a> `decltype(z_c2)`、`T` 必须满足“类型相同”。 [cutlass@71275920 第 380 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L380)

## constants · `::TEST`

<a id="gate-886b494c8dfd743c"></a> `CuTe_core / MakeIntegerSequence`。 `c_type`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 43 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L43)

<a id="gate-1f9064d8bb2f091f"></a> `CuTe_core / MakeIntegerSequence`。 `c_type`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 54 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L54)

<a id="gate-cf79f8b15786571f"></a> `CuTe_core / MakeIntegerSequence`。 `typename c_type::value_type`、`int64_t` 必须满足“类型相同”。 [cutlass@71275920 第 55 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L55)

<a id="gate-7bd9654d13996cee"></a> `CuTe_core / MakeIntegerSequence`。 `typename c_type::value_type`、`uint32_t` 必须满足“类型相同”。 [cutlass@71275920 第 44 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L44)

## contraction · `ContractionKernel::make_stride_tuple`

<a id="gate-83eb9cd8feb9dc32"></a> `Rank` 必须大于 `1`。 [cutlass@71275920 第 71 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/nvrtc/kernel/thread/contraction.hpp#L71)

## conv · `ConvReferenceImpl::ConvReferenceImpl`

<a id="gate-fdc8f4e87038f10a"></a> `rank(ShapePadding{})` 必须等于 `rank(ShapeDilation{})`。 [cutlass@71275920 第 186 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/conv.hpp#L186)

<a id="gate-e0b542fbc4ac3bc2"></a> `rank(ShapePadding{})` 必须等于 `rank(StrideTraversal{})`。 [cutlass@71275920 第 187 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/conv.hpp#L187)

## conv3d_dgrad_output_gradient_tile_access_iterator_optimized · `Conv3dDgradOutputGradientTileAccessIteratorOptimized`

<a id="gate-86f91acbb8be7e0e"></a> `StrideSupport_` 必须等于 `conv::StrideSupport::kUnity`。 [cutlass@71275920 第 74 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L74)

<a id="gate-00a93168922c7100"></a> `ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [cutlass@71275920 第 101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L101)

## conv3d_fprop_activation_tile_access_iterator_optimized · `Conv3dFpropActivationTileAccessIteratorOptimized`

<a id="gate-70552cf176f107f9"></a> `ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [cutlass@71275920 第 97 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_optimized.h#L97)

## conv_operation_3x · `::coord_to_array_strides`

<a id="gate-ddbabd09845f3b0f"></a> `Rank` 最小为 `0`。 [cutlass@71275920 第 84 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/conv_operation_3x.hpp#L84)

## conv_operation_3x · `::vector_to_array_strides`

<a id="gate-1be744586c44f408"></a> `Size` 必须不同于 `0`。 [cutlass@71275920 第 66 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/conv_operation_3x.hpp#L66)

## conv_operation_3x · `ConvOperation3x`

<a id="gate-301abfb3873f7f5b"></a> 以下任选一项：（`Operator::NumSpatialDimensions` 必须等于 `2`）；（`Operator::NumSpatialDimensions` 必须等于 `3`）。 [cutlass@71275920 第 98 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/conv_operation_3x.hpp#L98)

## conv_operation_3x · `ConvOperation3x::ConvOperation3x`

<a id="gate-4d025e669cf08bad"></a> 当 `条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (Operator::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/conv_operation_3x.hpp#L130)

## conv_operation_3x · `ConvOperation3x::set_last_successful_config`

<a id="gate-77dbd69d2c7a2738"></a> 当 `条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (Operator::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 404 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/conv_operation_3x.hpp#L404)

## conv_operation_3x · `ConvOperation3x::update_operator_arguments_from_configuration`

<a id="gate-cadc88fab63505e2"></a> 当 `条件分支 (num_spatial_dims != 3)，前项的 else 分支` 生效时，`Stride`、`cutlass::Coord<4>` 必须满足“类型相同”。 [cutlass@71275920 第 789 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/conv_operation_3x.hpp#L789)

## conv_operation_3x · `ConvOperation3x::update_operator_arguments_from_configuration_2d_or_3d`

<a id="gate-d4c382ce77474e84"></a> 当 `条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (Operator::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 210 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/conv_operation_3x.hpp#L210)

[返回PORTABLE attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
