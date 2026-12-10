# SM120 epilogue · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## epilogue · `::copy_with_bounds_check`

<a id="gate-50cc6ee33a0379e0"></a> `D 的秩` 必须等于 `Int<3>{}`。 [flashinfer@0cb2bc9b 第 42 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L42)

<a id="gate-7fc3ef2cdf0b875e"></a> `S 的秩` 必须等于 `Int<3>{}`。 [flashinfer@0cb2bc9b 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L41)

<a id="gate-8af608d00029c1c8"></a> `S 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`。 [flashinfer@0cb2bc9b 第 43 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L43)

<a id="gate-9aee0a785421ad14"></a> `S 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 44 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L44)

<a id="gate-041bd20ef8fda8ce"></a> `S 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 45 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L45)

## epilogue · `CollectiveEpilogueFwd`

<a id="gate-a4d9a2740f567f20"></a> `NumMmaThreads` 可被 `kGmemThreadsPerRow` 整除。 [flashinfer@0cb2bc9b 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L83)

<a id="gate-8bf9436488662043"></a> `kHeadDim` 可被 `kGmemElemsPerLoad` 整除。 [flashinfer@0cb2bc9b 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L80)

## epilogue · `CollectiveEpilogueFwd::store_zero`

<a id="gate-b7a75a7e980fd9a6"></a> `kBlockM` 最大为 `NumMmaThreads`。 [flashinfer@0cb2bc9b 第 210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L210)

## lse_writer · `LSEWriter::write_lse`

<a id="gate-20875aeefe1ab68f"></a> `decltype(taccOcO 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L58)

<a id="gate-a0541e0b41925cb5"></a> `decltype(taccOcO 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 59 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L59)

<a id="gate-f389821be6ef2f6d"></a> `size(row_max)` 必须等于 `size(taccOcO_row)`。 [flashinfer@0cb2bc9b 第 62 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L62)

## lse_writer · `LSEWriter::write_lse_infinity`

<a id="gate-0394badf4ee627c9"></a> `kBlockM` 最大为 `NumMmaThreads`。 [flashinfer@0cb2bc9b 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L94)

## output_writer · `OutputWriter::copy_with_predicate`

<a id="gate-d695b4d250635d48"></a> `dst 的秩` 必须等于 `Int<3>{}`。 [flashinfer@0cb2bc9b 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L164)

<a id="gate-52a0887ffb336f35"></a> `src 的秩` 必须等于 `Int<3>{}`。 [flashinfer@0cb2bc9b 第 163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L163)

<a id="gate-5165ac73876be43f"></a> `src 的 mode 0 长度` 必须等于 `dst 的 mode 0 长度`。 [flashinfer@0cb2bc9b 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L165)

<a id="gate-b0c03d49e8ffbc43"></a> `src 的 mode 1 长度` 必须等于 `dst 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L166)

<a id="gate-caa54e2cb6f3f836"></a> `src 的 mode 2 长度` 必须等于 `dst 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L167)

## output_writer · `OutputWriter::store_zero`

<a id="gate-52228b33c8115157"></a> `NumMmaThreads` 可被 `kGmemThreadsPerRow` 整除。 [flashinfer@0cb2bc9b 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L126)

<a id="gate-09b9e6468d370539"></a> `kHeadDim` 可被 `kGmemElemsPerLoad` 整除。 [flashinfer@0cb2bc9b 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L123)

## sm120_builder · `::sm120_compute_tile_shape_or_override`

<a id="gate-828bb7eedf1850d0"></a> 以下任选一项：（`IsFP6` 必须为假）；（同时满足：（`CTA_M` 可被 `128` 整除）；（`IsColMajorD` 必须为真））；（同时满足：（`CTA_N` 可被 `128` 整除）；（`IsRowMajorD` 必须为真））。 [cutlass@e8ecfad7 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L158)

<a id="gate-29a50535e6a1dd69"></a> 以下任选一项：（`IsFP6` 必须为假）；（同时满足：（`CTA_M` 可被 `128` 整除）；（`IsColMajorD` 必须为真））；（同时满足：（`CTA_N` 可被 `128` 整除）；（`IsRowMajorD` 必须为真））。 [hpc-ops@383b07ad 第 158 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L158)

<a id="gate-299504596099ca77"></a> 以下任选一项：（`IsFP6` 必须为假）；（同时满足：（`CTA_M` 可被 `128` 整除）；（`IsColMajorD` 必须为真））；（同时满足：（`CTA_N` 可被 `128` 整除）；（`IsRowMajorD` 必须为真））。 [cutlass@f3fde583 第 158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L158)

<a id="gate-f672c3aa4df3e12d"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，以下任选一项：（`IsFP6` 必须为假）；（同时满足：（`M` 可被 `128` 整除）；（`IsColMajorD` 必须为真））；（同时满足：（`N` 可被 `128` 整除）；（`IsRowMajorD` 必须为真））。 [cutlass@e8ecfad7 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L207)

<a id="gate-c363db4c12a9ecdc"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，以下任选一项：（`IsFP6` 必须为假）；（同时满足：（`M` 可被 `128` 整除）；（`IsColMajorD` 必须为真））；（同时满足：（`N` 可被 `128` 整除）；（`IsRowMajorD` 必须为真））。 [hpc-ops@383b07ad 第 205 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L205)

<a id="gate-1946ab2c3e73f0bd"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，以下任选一项：（`IsFP6` 必须为假）；（同时满足：（`M` 可被 `128` 整除）；（`IsColMajorD` 必须为真））；（同时满足：（`N` 可被 `128` 整除）；（`IsRowMajorD` 必须为真））。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L205)

<a id="gate-e02ea312adea04e0"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`EpilogueTileType` 必须排除布局类型条件。 [cutlass@e8ecfad7 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L201)

<a id="gate-9ae92b796e8cb494"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`EpilogueTileType` 必须排除布局类型条件。 [hpc-ops@383b07ad 第 199 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L199)

<a id="gate-c870d25b67d3b8e8"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`EpilogueTileType` 必须排除布局类型条件。 [cutlass@f3fde583 第 199 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L199)

<a id="gate-566e2b4a9a3ebc3f"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，同时满足：（`CTA_M` 可被 `M` 整除）；（`CTA_N` 可被 `N` 整除）。 [cutlass@e8ecfad7 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L212)

<a id="gate-ddcc8a8094db8c3d"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，同时满足：（`CTA_M` 可被 `M` 整除）；（`CTA_N` 可被 `N` 整除）。 [hpc-ops@383b07ad 第 210 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L210)

<a id="gate-02c132c9bbc3e8e7"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，同时满足：（`CTA_M` 可被 `M` 整除）；（`CTA_N` 可被 `N` 整除）。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L210)

<a id="gate-ba1a84c07021e6b8"></a> 以下任选一项：（`IsColMajorD` 必须为真）；（`IsRowMajorD` 必须为真）。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L156)

<a id="gate-67470f30f3fdd701"></a> 以下任选一项：（`IsColMajorD` 必须为真）；（`IsRowMajorD` 必须为真）。 [hpc-ops@383b07ad 第 156 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L156)

<a id="gate-57a4470cab788519"></a> 以下任选一项：（`IsColMajorD` 必须为真）；（`IsRowMajorD` 必须为真）。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L156)

<a id="gate-bf5238edf88170b2"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L217)

<a id="gate-f7555411560866f5"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 215 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L215)

<a id="gate-d174f22d842cefed"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L215)

## sm120_builder · `::sm120_get_epilogue_smem_swizzle_layout_atom`

<a id="gate-f0f9f33f31cb4673"></a> 当 `条件分支 (cutlass::gemm::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L141)

<a id="gate-aaf2ea19eae75676"></a> 当 `条件分支 (cutlass::gemm::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L141)

<a id="gate-31a40c1e65dd3481"></a> 当 `条件分支 (cutlass::gemm::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L141)

## sm120_builder · `::sm120_get_register_transform_op`

<a id="gate-919dea8f3eaf2b0f"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@e8ecfad7 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L228)

<a id="gate-289c4bd33fb63887"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [hpc-ops@383b07ad 第 226 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L226)

<a id="gate-00b369d28239e79d"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@f3fde583 第 226 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L226)

## sm120_visitor_store_tma_warpspecialized · `Sm120BlockScaleFactorColStore`

<a id="gate-5c354961672f3009"></a> `size<0>(EpilogueTile{})` 可被 `SFVecSize` 整除。 [cutlass@e8ecfad7 第 526 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L526)

<a id="gate-11a2501bfec4ccc5"></a> `size<0>(EpilogueTile{})` 可被 `SFVecSize` 整除。 [cutlass@f3fde583 第 526 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L526)

<a id="gate-6a18fc190b29ec10"></a> 以下任选一项：（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `1`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `2`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `4`）。 [cutlass@e8ecfad7 第 527 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L527)

<a id="gate-43f65e1625d494f5"></a> 以下任选一项：（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `1`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `2`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `4`）。 [cutlass@f3fde583 第 527 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L527)

## sm120_visitor_store_tma_warpspecialized · `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks`

<a id="gate-5341c6083f5fff13"></a> `NumCollaboratingThreads` 可被 `NumThreadsPerWarpGroup` 整除。 [cutlass@e8ecfad7 第 658 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L658)

<a id="gate-2bcaf74e6d0a2d2c"></a> `NumCollaboratingThreads` 可被 `NumThreadsPerWarpGroup` 整除。 [cutlass@f3fde583 第 658 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L658)

<a id="gate-abb0000138bb0918"></a> `NumCollaboratingWarpGroups` 必须等于 `2`。 [cutlass@e8ecfad7 第 660 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L660)

<a id="gate-3994098a15d17456"></a> `NumCollaboratingWarpGroups` 必须等于 `2`。 [cutlass@f3fde583 第 660 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L660)

<a id="gate-c95ccd41994adc48"></a> 以下任选一项：（`SFVecSize` 必须等于 `16`）；（`SFVecSize` 必须等于 `32`）；（`SFVecSize` 必须等于 `64`）。 [cutlass@e8ecfad7 第 662 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L662)

<a id="gate-7a5630789b479eb8"></a> 以下任选一项：（`SFVecSize` 必须等于 `16`）；（`SFVecSize` 必须等于 `32`）；（`SFVecSize` 必须等于 `64`）。 [cutlass@f3fde583 第 662 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L662)

<a id="gate-25b62d4ac92207e6"></a> `ElementType`、`ElementCompute` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 646 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L646)

<a id="gate-877e928a9bb98ff7"></a> `ElementType`、`ElementCompute` 必须满足“类型相同”。 [cutlass@f3fde583 第 646 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L646)

## sm120_visitor_store_tma_warpspecialized · `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks::reduce`

<a id="gate-389c22bc49b7483b"></a> `FragmentSize` 必须等于 `(ColsPerThreadAccFrag * RowsPerThreadAccFrag)`。 [cutlass@e8ecfad7 第 712 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L712)

<a id="gate-bc363f11dc4549db"></a> `FragmentSize` 必须等于 `(ColsPerThreadAccFrag * RowsPerThreadAccFrag)`。 [cutlass@f3fde583 第 712 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L712)

<a id="gate-77758a89013fc2bc"></a> 以下任选一项：（`WarpsPerSF` 必须等于 `1`）；（`WarpsPerSF` 必须等于 `2`）；（`WarpsPerSF` 必须等于 `4`）。 [cutlass@e8ecfad7 第 716 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L716)

<a id="gate-07ec42739bb00466"></a> 以下任选一项：（`WarpsPerSF` 必须等于 `1`）；（`WarpsPerSF` 必须等于 `2`）；（`WarpsPerSF` 必须等于 `4`）。 [cutlass@f3fde583 第 716 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L716)

## sm120_visitor_store_tma_warpspecialized · `Sm120BlockScaleFactorRowStore`

<a id="gate-7a0ba991033110b5"></a> `size<1>(EpilogueTile{})` 可被 `SFVecSize` 整除。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L72)

<a id="gate-9f85b02c3240eb7f"></a> `size<1>(EpilogueTile{})` 可被 `SFVecSize` 整除。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L72)

<a id="gate-d7f66372c53c3e87"></a> 以下任选一项：（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `1`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `2`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `4`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `8`）。 [cutlass@e8ecfad7 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L73)

<a id="gate-7b5f39786455d344"></a> 以下任选一项：（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `1`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `2`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `4`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `8`）。 [cutlass@f3fde583 第 73 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L73)

## sm120_visitor_store_tma_warpspecialized · `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks`

<a id="gate-f6f932df3f0eec94"></a> `NumCollaboratingThreads` 可被 `NumThreadsPerWarpGroup` 整除。 [cutlass@e8ecfad7 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L204)

<a id="gate-61b826fa8013a8c6"></a> `NumCollaboratingThreads` 可被 `NumThreadsPerWarpGroup` 整除。 [cutlass@f3fde583 第 204 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L204)

<a id="gate-56c0624d90b97098"></a> 以下任选一项：（`NumCollaboratingWarpGroups` 必须等于 `1`）；（`NumCollaboratingWarpGroups` 必须等于 `2`）。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L206)

<a id="gate-e9cefb9d511719a0"></a> 以下任选一项：（`NumCollaboratingWarpGroups` 必须等于 `1`）；（`NumCollaboratingWarpGroups` 必须等于 `2`）。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L206)

<a id="gate-a23ffd2dc7d34e71"></a> `ElementType`、`ElementCompute` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L192)

<a id="gate-c474911081b49db7"></a> `ElementType`、`ElementCompute` 必须满足“类型相同”。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L192)

## sm120_visitor_store_tma_warpspecialized · `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`

<a id="gate-bf989bc7122bcb60"></a> `FragmentSize` 必须等于 `(ColsPerThreadAccFrag * RowsPerThreadAccFrag)`。 [cutlass@e8ecfad7 第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L289)

<a id="gate-8357944e2b967d95"></a> `FragmentSize` 必须等于 `(ColsPerThreadAccFrag * RowsPerThreadAccFrag)`。 [cutlass@f3fde583 第 289 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L289)

<a id="gate-61563736ea3abfd8"></a> 以下任选一项：（`SFVecSize` 必须等于 `16`）；（`SFVecSize` 必须等于 `32`）；（`SFVecSize` 必须等于 `64`）。 [cutlass@e8ecfad7 第 293 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L293)

<a id="gate-aa9715e6de23bab5"></a> 以下任选一项：（`SFVecSize` 必须等于 `16`）；（`SFVecSize` 必须等于 `32`）；（`SFVecSize` 必须等于 `64`）。 [cutlass@f3fde583 第 293 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L293)

<a id="gate-380574fecbb77c74"></a> 以下任选一项：（`WarpsPerSF` 必须等于 `1`）；（`WarpsPerSF` 必须等于 `2`）；（`WarpsPerSF` 必须等于 `4`）。 [cutlass@e8ecfad7 第 296 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L296)

<a id="gate-e22e85e89fe2b6f9"></a> 以下任选一项：（`WarpsPerSF` 必须等于 `1`）；（`WarpsPerSF` 必须等于 `2`）；（`WarpsPerSF` 必须等于 `4`）。 [cutlass@f3fde583 第 296 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L296)

<a id="gate-05e63d5ff795d10d"></a> 当 `条件分支 (IsInterWarpReductionNeeded)，条件分支 (WarpsPerSF == 4)，条件分支 (NumCollaboratingWarpGroups == 2)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 379 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L379)

<a id="gate-97a86efb74885594"></a> 当 `条件分支 (IsInterWarpReductionNeeded)，条件分支 (WarpsPerSF == 4)，条件分支 (NumCollaboratingWarpGroups == 2)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 379 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L379)

<a id="gate-9f005a1a0259af74"></a> `visit_results 的 mode 2 长度` 可被 `AccFragsPerSF` 整除。 [cutlass@e8ecfad7 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L302)

<a id="gate-573b0804377e331e"></a> `visit_results 的 mode 2 长度` 可被 `AccFragsPerSF` 整除。 [cutlass@f3fde583 第 302 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L302)

[返回SM120 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
