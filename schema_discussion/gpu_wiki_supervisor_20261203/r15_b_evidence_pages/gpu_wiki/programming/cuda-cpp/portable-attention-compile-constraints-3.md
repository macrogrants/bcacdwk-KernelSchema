# PORTABLE attention · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## integral_ratio · `R`

<a id="gate-9280713a33fca2b7"></a> `d` 必须不同于 `0`。 [cutlass@71275920 第 55 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/integral_ratio.hpp#L55)

## kernelUtils · `::convertAndStoreToGmem`

<a id="gate-48a99306699c89ea"></a> `Dtype 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 81 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/kernelUtils.h#L81)

<a id="gate-0fb3e94053907870"></a> `Dtype 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/kernelUtils.h#L87)

## kernelUtils · `::convertToFloatAndAccumulate`

<a id="gate-37bdc979f83dbbd7"></a> `Dtype 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/kernelUtils.h#L123)

## kernel_backward · `AttentionBackwardKernel`

<a id="gate-075033417fc66fcc"></a> 以下任选一项：（`kPreload` 必须为假）；（同时满足：（`kIsHalf` 必须为真）；（`ArchTag::kMinComputeCapability` 最小为 `80`）；（`kOutputInRF` 必须为真））。 [cutlass@e8ecfad7 第 279 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L279)

<a id="gate-6829830202547adf"></a> 以下任选一项：（`kPreload` 必须为假）；（同时满足：（`kIsHalf` 必须为真）；（`ArchTag::kMinComputeCapability` 最小为 `80`）；（`kOutputInRF` 必须为真））。 [cutlass@71275920 第 279 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_backward.h#L279)

## kernel_backward · `GmemTile`

<a id="gate-d0c5c9823c9a262b"></a> `FragmentType::kElements` 可被 `AccessType::kElements` 整除。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L139)

<a id="gate-fdd0933b7c02cd04"></a> `FragmentType::kElements` 可被 `AccessType::kElements` 整除。 [cutlass@71275920 第 139 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_backward.h#L139)

## kernel_backward · `SharedStorageNoPrologue::computeDelta`

<a id="gate-37007043994ce4f3"></a> `kNumThreads` 最小为 `kBlockSizeI`。 [cutlass@e8ecfad7 第 2450 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L2450)

<a id="gate-9320e5a59ce498c0"></a> `kNumThreads` 最小为 `kBlockSizeI`。 [cutlass@71275920 第 2450 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_backward.h#L2450)

<a id="gate-c706aaeb614f88d2"></a> 以下任选一项：（`kNumThreadsPerLine` 必须等于 `1`）；（`kNumThreadsPerLine` 必须等于 `2`）；（`kNumThreadsPerLine` 必须等于 `4`）。 [cutlass@e8ecfad7 第 2527 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L2527)

<a id="gate-3c1e6cb4d138ed5b"></a> 以下任选一项：（`kNumThreadsPerLine` 必须等于 `1`）；（`kNumThreadsPerLine` 必须等于 `2`）；（`kNumThreadsPerLine` 必须等于 `4`）。 [cutlass@71275920 第 2527 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_backward.h#L2527)

## kernel_backward · `SharedStorageNoPrologue::zfillGradKV`

<a id="gate-73bef0b52807961d"></a> `kBlockSizeJ` 可被 `kParallelKeys` 整除。 [cutlass@e8ecfad7 第 1410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L1410)

<a id="gate-7faaa1cc5c75f3b2"></a> `kBlockSizeJ` 可被 `kParallelKeys` 整除。 [cutlass@71275920 第 1410 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_backward.h#L1410)

## kernel_forward · `::iterative_softmax`

<a id="gate-0ae0afcbc23f7d8b"></a> `kQueriesPerBlock` 可被 `kNumWarpsPerBlock` 整除。 [cutlass@e8ecfad7 第 1188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L1188)

<a id="gate-68b9b613f2889b1a"></a> `kQueriesPerBlock` 可被 `kNumWarpsPerBlock` 整除。 [cutlass@71275920 第 1188 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_forward.h#L1188)

## kernel_forward · `AttentionKernel`

<a id="gate-aa4aab75cfe738a7"></a> `kKeysPerBlock` 可被 `32` 整除。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L160)

<a id="gate-8afd989a3210682b"></a> `kKeysPerBlock` 可被 `32` 整除。 [cutlass@71275920 第 160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_forward.h#L160)

<a id="gate-c0f0e5fa430ba8fc"></a> `kQueriesPerBlock` 可被 `32` 整除。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L159)

<a id="gate-3ef9f1b5e40da373"></a> `kQueriesPerBlock` 可被 `32` 整除。 [cutlass@71275920 第 159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_forward.h#L159)

## kernel_forward · `MM0`

<a id="gate-8c14aa0c7ae798e7"></a> `MmaCore::WarpCount::kM * MmaCore::WarpCount::kN * MmaCore::WarpCount::kK` 必须等于 `kNumWarpsPerBlock`。 [cutlass@e8ecfad7 第 445 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L445)

<a id="gate-9595f67c92cbd52f"></a> `MmaCore::WarpCount::kM * MmaCore::WarpCount::kN * MmaCore::WarpCount::kK` 必须等于 `kNumWarpsPerBlock`。 [cutlass@71275920 第 445 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_forward.h#L445)

## kernel_forward · `MM1`

<a id="gate-f8a6a3fa2576a110"></a> `WarpCount::kM * WarpCount::kN * WarpCount::kK` 必须等于 `kNumWarpsPerBlock`。 [cutlass@e8ecfad7 第 534 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L534)

<a id="gate-66d12090c4906f35"></a> `WarpCount::kM * WarpCount::kN * WarpCount::kK` 必须等于 `kNumWarpsPerBlock`。 [cutlass@71275920 第 534 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_forward.h#L534)

## kernel_forward · `SharedStorageAfterMM0`

<a id="gate-787a8ae24d006598"></a> `kQueriesPerBlock` 必须小于 `kNumWarpsPerBlock * kWarpSize`。 [cutlass@e8ecfad7 第 665 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L665)

<a id="gate-7da6ffcba17dc586"></a> `kQueriesPerBlock` 必须小于 `kNumWarpsPerBlock * kWarpSize`。 [cutlass@e8ecfad7 第 1138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L1138)

<a id="gate-2bfbccd1b7114844"></a> `kQueriesPerBlock` 必须小于 `kNumWarpsPerBlock * kWarpSize`。 [cutlass@71275920 第 665 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_forward.h#L665)

<a id="gate-e83b47c73d0e1e0d"></a> `kQueriesPerBlock` 必须小于 `kNumWarpsPerBlock * kWarpSize`。 [cutlass@71275920 第 1138 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/kernel_forward.h#L1138)

## kernel_traits · `Flash_bwd_kernel_traits`

<a id="gate-39958e9d31fc261d"></a> `kBlockN` 最小为 `32`。 [flash-attention@6f644f9e 第 236 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L236)

<a id="gate-b55c190b2f3f85d5"></a> `kHeadDim` 可被 `32` 整除。 [flash-attention@6f644f9e 第 185 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L185)

<a id="gate-4cb08d6008b777b5"></a> `kHeadDim` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 293 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L293)

<a id="gate-a8b4e18c350cebc6"></a> `kNThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 297 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L297)

<a id="gate-ba4b71132f934e7e"></a> `kNWarps` 可被 `AtomLayoutMSdP` 整除。 [flash-attention@6f644f9e 第 191 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L191)

<a id="gate-7ed234c1de5ab3b7"></a> `kNWarps` 可被 `AtomLayoutMdQ` 整除。 [flash-attention@6f644f9e 第 193 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L193)

<a id="gate-5de0fec67e8e97f6"></a> `kNWarps` 可被 `AtomLayoutNdKV` 整除。 [flash-attention@6f644f9e 第 192 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L192)

<a id="gate-efc905edf349aab8"></a> 以下任选一项：（`kPBlockN` 必须等于 `16`）；（`kPBlockN` 必须等于 `32`）；（`kPBlockN` 必须等于 `64`）。 [flash-attention@6f644f9e 第 239 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L239)

## kernel_traits · `Flash_fwd_kernel_traits`

<a id="gate-a546d2651e3a99ca"></a> `kHeadDim` 可被 `32` 整除。 [flash-attention@6f644f9e 第 69 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L69)

<a id="gate-2a78fc673ee00247"></a> `kHeadDim` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 112 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L112)

<a id="gate-07b920b4ca85a0a4"></a> `kNThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 119 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L119)

## layout · `::alignment_for_swizzle`

<a id="gate-4282806b8f82db78"></a> 同时满足：（`B` 最小为 `0`）；（`M` 最小为 `0`）。 [cutlass@71275920 第 421 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/layout.hpp#L421)

## layout · `::coalesce`

<a id="gate-0ed6024e20e69ad3"></a> 以下任选一项：（`Shape` 必须满足整型条件）；（`Shape` 必须满足元组类型条件）。 [cutlass@71275920 第 900 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L900)

<a id="gate-83380b66b800b7c7"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@71275920 第 883 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L883)

## layout · `::coalesce_x`

<a id="gate-5f83f5835a2a7ff3"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@71275920 第 848 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L848)

## layout · `::complement`

<a id="gate-143021f288f8195f"></a> 当 `条件分支 (is_constant<0, Stride>::value)，前项的 else 分支` 生效时，以下任选一项：（`R` 必须等于 `1`）；（`Stride` 必须满足编译期静态形状或布局条件）。 [cutlass@71275920 第 1188 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1188)

## layout · `::composition`

<a id="gate-8ca4ef8ee22fc404"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@71275920 第 1150 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1150)

## layout · `::composition_impl`

<a id="gate-604b851e438a2b08"></a> 当 `条件分支 (is_tuple<RShape>::value)，前项的 else 分支，条件分支 (is_scaled_basis<RStride>::value)，前项的 else 分支，条件分支 (is_constant<0, RStride>::value)，前项的 else 分支，条件分支 (is_integral<LShape>::value)，前项的 else 分支，条件分支 (is_constant<1, decltype(next_shape)>::value or is_constant<1, decltype(rest_shape)>::value)，前项的 else 分支，条件分支 (is_static<decltype(new_shape)>::value and is_static<decltype(rest_shape)>::value)` 生效时，`(rest_shape % new_shape)` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 1101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1101)

<a id="gate-e079c675b0273cf9"></a> 当 `条件分支 (is_tuple<RShape>::value)，前项的 else 分支，条件分支 (is_scaled_basis<RStride>::value)，前项的 else 分支，条件分支 (is_constant<0, RStride>::value)，前项的 else 分支，条件分支 (is_integral<LShape>::value)，前项的 else 分支，条件分支 (is_static<decltype(curr_shape)>::value and is_static<decltype(rest_stride)>::value)` 生效时，以下任选一项：（`(rest_stride % curr_shape)` 必须等于 `Int<0>{}`）；（`rest_stride` 必须小于 `curr_shape`）。 [cutlass@71275920 第 1077 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1077)

## layout · `::domain_distribute`

<a id="gate-bda9de9c0a8e0d02"></a> `ShapeB` 必须满足整型条件。 [cutlass@71275920 第 1453 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1453)

<a id="gate-acc24520bc430f78"></a> `ShapeB` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 1454 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1454)

<a id="gate-44bb5161a0ac75b8"></a> `decltype(flat_shape_a)` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 1458 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1458)

## layout · `::filter`

<a id="gate-bfcf04102d7b5c49"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@71275920 第 948 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L948)

## layout · `::left_inverse`

<a id="gate-d2840ef6378a5707"></a> 当 `条件分支 (is_constant<0, decltype(istride)>::value)，前项的 else 分支` 生效时，`(istride % size(result_shape))` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 1350 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1350)

<a id="gate-1514ab97c6778f0b"></a> `decltype(lstride)` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 1335 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1335)

## layout · `::logical_divide`

<a id="gate-d2706d605ccff1bf"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@71275920 第 1572 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1572)

## layout · `::logical_product`

<a id="gate-57b26f39e06e0046"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@71275920 第 1666 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1666)

## layout · `::make_layout`

<a id="gate-e411ad9f57f2603d"></a> 以下任选一项：（`Shape` 必须满足元组类型条件）；（`Shape` 必须满足整型条件）。 [cutlass@71275920 第 337 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L337)

<a id="gate-0652e2a848ce370d"></a> 以下任选一项：（`Shape` 必须满足元组类型条件）；（`Shape` 必须满足整型条件）。 [cutlass@71275920 第 347 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L347)

<a id="gate-7689d8b3ec92ffa2"></a> 以下任选一项：（`Stride` 必须满足元组类型条件）；（`Stride` 必须满足整型条件）。 [cutlass@71275920 第 338 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L338)

## layout · `::take`

<a id="gate-11e1aeb694b09573"></a> 同时满足：（`0` 最大为 `B`）；（`E` 最大为 `Layout<Shape,Stride>::rank`）。 [cutlass@71275920 第 512 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L512)

<a id="gate-97ea399205a56c5c"></a> `B` 必须小于 `E`。 [cutlass@71275920 第 511 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L511)

## layout · `::tile_to_shape`

<a id="gate-d39ab1b6a16761c0"></a> 当 `条件分支 (is_static<decltype(target_shape)>::value)` 生效时，前一形状须能按后一 tiler 整分，传入 `target_shape, block_shape`。 [cutlass@71275920 第 1792 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1792)

<a id="gate-61019810894ba6a7"></a> `block 的秩` 最大为 `trg_shape 的秩`。 [cutlass@71275920 第 1782 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1782)

## layout · `::upcast`

<a id="gate-7926f539ab1d23c9"></a> 当 `条件分支 (is_tuple<Shape>::value)，前项的 else 分支，条件分支 (is_constant<0, Stride>::value)，前项的 else 分支，条件分支 (is_static<Stride>::value)` 生效时，以下任选一项：（`Stride::value` 可被 `N` 整除）；（`N` 可被 `Stride::value` 整除）。 [cutlass@71275920 第 1816 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1816)

## layout_composed · `::composition`

<a id="gate-6c40f5a398193d14"></a> `b.offset()` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 386 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout_composed.hpp#L386)

## ln_bwd_kernels · `::ln_bwd_kernel`

<a id="gate-739f8a9d1583d820"></a> `COLS` 必须等于 `THREADS_PER_ROW * LDGS * NUM_ELTS * CTAS_PER_ROW`。 [flash-attention@6f644f9e 第 55 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L55)

<a id="gate-63508f2b98a006f1"></a> 当 `条件分支 ( WARPS_M == 1 )，前项的 else 分支` 生效时，`NUM_RES * Ktraits::THREADS_PER_CTA` 必须等于 `COLS`。 [flash-attention@6f644f9e 第 229 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L229)

<a id="gate-81e58b88c5163daf"></a> 当 `条件分支 ( WARPS_M == 1 )，前项的 else 分支` 生效时，以下任选一项：（`WARPS_M` 必须等于 `1`）；（`Ktraits::CTAS_PER_ROW` 必须等于 `1`）。 [flash-attention@6f644f9e 第 223 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L223)

## ln_fwd_kernels · `::ln_fwd_kernel`

<a id="gate-8f54839a1922683f"></a> `CTAS_PER_ROW` 必须等于 `1`。 [flash-attention@6f644f9e 第 144 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_fwd_kernels.cuh#L144)

## ln_parallel_residual_bwd_kernels · `::ln_parallel_residual_bwd_kernel`

<a id="gate-424fb03a5c33338c"></a> `COLS` 必须等于 `THREADS_PER_ROW * LDGS * NUM_ELTS * CTAS_PER_ROW`。 [flash-attention@6f644f9e 第 57 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_bwd_kernels.cuh#L57)

<a id="gate-090ac29de52dbf21"></a> 当 `条件分支 ( WARPS_M == 1 )，前项的 else 分支` 生效时，`NUM_RES * Ktraits::THREADS_PER_CTA` 必须等于 `COLS`。 [flash-attention@6f644f9e 第 204 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_bwd_kernels.cuh#L204)

<a id="gate-a69fb15588941319"></a> 当 `条件分支 ( WARPS_M == 1 )，前项的 else 分支` 生效时，以下任选一项：（`WARPS_M` 必须等于 `1`）；（`Ktraits::CTAS_PER_ROW` 必须等于 `1`）。 [flash-attention@6f644f9e 第 198 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_bwd_kernels.cuh#L198)

## ln_parallel_residual_fwd_kernels · `::ln_parallel_residual_fwd_kernel`

<a id="gate-8786116f4dfd9b3c"></a> `CTAS_PER_ROW` 必须等于 `1`。 [flash-attention@6f644f9e 第 152 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_fwd_kernels.cuh#L152)

## ln_utils · `BytesToType<16>`

<a id="gate-64e59288a5a05cc7"></a> `Type 的字节数` 必须等于 `16`。 [flash-attention@6f644f9e 第 183 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L183)

## ln_utils · `BytesToType<1>`

<a id="gate-d78b1aff19b0f0ba"></a> `Type 的字节数` 必须等于 `1`。 [flash-attention@6f644f9e 第 207 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L207)

## ln_utils · `BytesToType<2>`

<a id="gate-2b3fc499db1a65fc"></a> `Type 的字节数` 必须等于 `2`。 [flash-attention@6f644f9e 第 201 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L201)

## ln_utils · `BytesToType<32>`

<a id="gate-b16271960718f857"></a> `Type 的字节数` 必须等于 `32`。 [flash-attention@6f644f9e 第 177 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L177)

## ln_utils · `BytesToType<4>`

<a id="gate-eed525e90b186e35"></a> `Type 的字节数` 必须等于 `4`。 [flash-attention@6f644f9e 第 195 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L195)

## ln_utils · `BytesToType<64>`

<a id="gate-dace694bfa99d1e8"></a> `Type 的字节数` 必须等于 `64`。 [flash-attention@6f644f9e 第 171 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L171)

## ln_utils · `BytesToType<8>`

<a id="gate-2ce3be6c85fe524a"></a> `Type 的字节数` 必须等于 `8`。 [flash-attention@6f644f9e 第 189 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L189)

## ln_utils · `Reducer`

<a id="gate-b995a99f56cfb8e4"></a> `CTAS_PER_ROW` 最大为 `32`。 [flash-attention@6f644f9e 第 443 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L443)

## ln_utils · `Stats`

<a id="gate-ae36122ef0eb5fc6"></a> `WARPS_N` 最大为 `32`。 [flash-attention@6f644f9e 第 714 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L714)

## ln_utils · `Stats::compute`

<a id="gate-3b30c2cf65fdec83"></a> `CTAS_PER_ROW` 最大为 `32`。 [flash-attention@6f644f9e 第 646 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L646)

## mask · `::apply_mask`

<a id="gate-7e7232487ec5bc4b"></a> `Layout::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 18 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/mask.h#L18)

## mask · `::apply_mask_causal_w_idx`

<a id="gate-ed2a72c12833d172"></a> `Layout0::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 90 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/mask.h#L90)

<a id="gate-7c77f01def71117e"></a> `Layout1::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 91 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/mask.h#L91)

<a id="gate-01f708b5ab6f1f7c"></a> `tensor 的 mode 0 长度` 必须等于 `idx_rowcol 的 mode 0 长度`。 [flash-attention@6f644f9e 第 92 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/mask.h#L92)

<a id="gate-0e86773be05de33c"></a> `tensor 的 mode 1 长度` 必须等于 `idx_rowcol 的 mode 1 长度`。 [flash-attention@6f644f9e 第 93 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/mask.h#L93)

## mask · `::apply_mask_local`

<a id="gate-3810b15c414a2372"></a> `Layout::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 44 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/mask.h#L44)

## mask · `Mask::apply_mask`

<a id="gate-dbff960f50b405f6"></a> `Layout::rank` 必须等于 `3`。 [flash-attention@6f644f9e 第 135 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/mask.h#L135)

<a id="gate-382377b761519e2d"></a> `decltype(tensor_ 的 mode 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 136 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/mask.h#L136)

## math · `::TEST`

<a id="gate-eea7ecefdb1caee6"></a> `CuTe_core / gcd_returns_common_type`。 `decltype(fifteen)::value_type`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 54 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L54)

<a id="gate-6c56debe244cca4e"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(fifteen)::value_type`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 97 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L97)

<a id="gate-919410db5acb567b"></a> `CuTe_core / gcd_returns_common_type`。 `decltype(forty_two)::value_type`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 58 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L58)

<a id="gate-6e3e5665bb41aea5"></a> `CuTe_core / gcd_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 67 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L67)

<a id="gate-27643e272ddb763e"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L106)

<a id="gate-5991c619e7a165e7"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 113 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L113)

<a id="gate-aefd5b936214db19"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 118 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L118)

<a id="gate-ac5debecca05718f"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(six)::value_type`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 93 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L93)

<a id="gate-8e61bfc8863d6b4b"></a> `CuTe_core / max_alignment`。 `max_alignment(swizzle)` 必须等于 `1 << 4`。 [cutlass@71275920 第 133 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L133)

<a id="gate-9489523eebf6fa9a"></a> `CuTe_core / gcd_returns_common_type`。 `int(fifteen)` 必须等于 `15`。 [cutlass@71275920 第 55 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L55)

<a id="gate-4036ed877aa9af42"></a> `CuTe_core / lcm_returns_common_type`。 `int(fifteen)` 必须等于 `15`。 [cutlass@71275920 第 98 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L98)

<a id="gate-de2b763735641f56"></a> `CuTe_core / gcd_returns_common_type`。 `int(forty_two)` 必须等于 `42`。 [cutlass@71275920 第 59 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L59)

<a id="gate-c336870798d14ea1"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@71275920 第 74 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L74)

<a id="gate-11a040326a2a2c96"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@71275920 第 78 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L78)

<a id="gate-289ccbf67d69c313"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@71275920 第 84 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L84)

<a id="gate-7484892d4ea515b4"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@71275920 第 125 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L125)

<a id="gate-c7326cce3e832e46"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `3`。 [cutlass@71275920 第 68 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L68)

<a id="gate-6e18bd1ccd7f4f03"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `30`。 [cutlass@71275920 第 107 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L107)

<a id="gate-a9d488a9089b7444"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `6`。 [cutlass@71275920 第 114 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L114)

<a id="gate-dbe0aea1788dd187"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `6`。 [cutlass@71275920 第 119 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L119)

[返回PORTABLE attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
