# SM120 primitives · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## builder · `Sm120BlockScaledMMAConfig`

<a id="gate-c5ac23d61fec358f"></a> `kNumMathWarps` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L343)

<a id="gate-67bf3936f64c6e69"></a> `kTileM` 最小为 `kNumMathWarpM * 16`。 [flashinfer@0cb2bc9b 第 344 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L344)

<a id="gate-320fe61ca2b8aab9"></a> 同时满足：（`kTileN` 最小为 `8`）；（`(kTileN % 8)` 必须等于 `0`）。 [flashinfer@0cb2bc9b 第 336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L336)

<a id="gate-119b3dcbd9b1c1c0"></a> `size<2>(typename MMA_Atom::Shape_MNK{})` 必须等于 `32`。 [flashinfer@0cb2bc9b 第 355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L355)

## builder · `Sm120BlockScaledSFConfig`

<a id="gate-001b631bba4cb55c"></a> `(AB_Stages & (AB_Stages - 1))` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L112)

<a id="gate-23ecff745b8f6b29"></a> 以下任选一项：（同时满足：（`kNumTileKPerPackSF` 最小为 `AB_Stages`）；（`kNumTileKPerPackSF` 可被 `AB_Stages` 整除））；（同时满足：（`AB_Stages` 必须大于 `kNumTileKPerPackSF`）；（`AB_Stages` 可被 `kNumTileKPerPackSF` 整除））。 [flashinfer@0cb2bc9b 第 109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L109)

<a id="gate-9715471a926b86d7"></a> 以下任选一项：（`kTileK` 可被 `kGranK` 整除）；（`kGranK` 可被 `kTileK` 整除）。 [flashinfer@0cb2bc9b 第 107 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L107)

<a id="gate-ccd84a610285842a"></a> `PACK_NK` 可被 `kTileK` 整除。 [flashinfer@0cb2bc9b 第 106 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L106)

<a id="gate-22b6c0db7056c823"></a> `kGranK` 可被 `MMA_K` 整除。 [flashinfer@0cb2bc9b 第 105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L105)

<a id="gate-67ac5ce037d03497"></a> `kTileK` 可被 `MMA_K` 整除。 [flashinfer@0cb2bc9b 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L104)

## builder · `Sm120BlockScaledSFConfig::thrfrg_SFA`

<a id="gate-61053ba398bacb14"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [flashinfer@0cb2bc9b 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L162)

## builder · `Sm120BlockScaledSFConfig::thrfrg_SFB`

<a id="gate-0f19de1fc1a2f6ca"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [flashinfer@0cb2bc9b 第 212 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L212)

## builder · `Sm120BlockScaledSFConfig::transform_fragment_for_qmma`

<a id="gate-6da197cd368762ce"></a> `tensor 的秩` 必须等于 `Int<3>{}`。 [flashinfer@0cb2bc9b 第 261 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L261)

<a id="gate-fa7aab1d115edcd6"></a> `size<2>(shape(tensor))` 必须等于 `Int<1>{}`。 [flashinfer@0cb2bc9b 第 262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L262)

## builder · `Sm120BlockScaledSwapABR2GStoreConfig`

<a id="gate-482b53074ebb5e18"></a> `kTileM` 必须等于 `128`。 [flashinfer@0cb2bc9b 第 499 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L499)

## builder · `Sm120BlockScaledSwapABTmaStoreConfig`

<a id="gate-b04cfc8e06f28960"></a> `kTileM` 必须等于 `128`。 [flashinfer@0cb2bc9b 第 459 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L459)

## mla_sm120 · `::Consumer::compute`

<a id="gate-0962c360cf9c5fe5"></a> `PartialResult::nbRowsPerChunk` 必须等于 `warpTile.y`。 [flashinfer@0cb2bc9b 第 1323 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1323)

## mla_sm120 · `::Consumer::storeOutput`

<a id="gate-b72557730628ad2a"></a> 同时满足：（`Dst::size` 必须等于 `WarpOutputTile::rows * 8`）；（`Dst::size` 可被 `WarpOutSwizzleBuf::rows` 整除）。 [flashinfer@0cb2bc9b 第 1437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1437)

<a id="gate-60b79f565721bf34"></a> `WarpOutSwizzleBuf::Elem 的字节数 * WarpOutSwizzleBuf::cols * 8` 可被 `1024` 整除。 [flashinfer@0cb2bc9b 第 1456 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1456)

<a id="gate-721f97a8338144ee"></a> `thrdsPerRow` 最大为 `32`。 [flashinfer@0cb2bc9b 第 1445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1445)

## mla_sm120 · `::KVTilePartLoader::loadData`

<a id="gate-e7c2175186bfcd3e"></a> 当 `编译分支 IS_MLA` 生效时，`nbTokens` 必须等于 `tokensPerTile`。 [flashinfer@0cb2bc9b 第 125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L125)

## mla_sm120 · `::compute`

<a id="gate-fd6828efd8febb52"></a> 当 `编译分支 USE_REG_Q` 生效时，`SharedMemA::regQParts` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 658 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L658)

## mla_sm120 · `::hashRegData`

<a id="gate-a274ace35ab0e900"></a> `T 的字节数` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 69 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cuh#L69)

## mla_sm120 · `::kernel_mha`

<a id="gate-aae3c644059345f9"></a> `multiBlockMinNbTiles` 最小为 `multiBlockMinNbTilesPerCta * 2`。 [flashinfer@0cb2bc9b 第 1674 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1674)

## mla_sm120 · `::launchMLA`

<a id="gate-23b787e310ec5f92"></a> 当 `编译分支 GENERATE_CUBIN，编译分支 IS_MLA，前项的 else 分支` 生效时，`usePagedKVCache` 必须为假。 [flashinfer@0cb2bc9b 第 1828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1828)

<a id="gate-6c5f7a5066bcf361"></a> 当 `编译分支 GENERATE_CUBIN，编译分支 IS_MLA` 生效时，同时满足：（`SLIDING_WINDOW` 必须等于 `0`）；（`LOW_PREC_OUTPUT` 必须等于 `0`）；（`USE_INPUT_KV` 必须等于 `0`）；（`USE_BEAM_SEARCH` 必须等于 `0`）。 [flashinfer@0cb2bc9b 第 1767 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1767)

## mla_sm120 · `::launchMLAFlashInfer`

<a id="gate-ae74ce090e486f78"></a> 当 `编译分支 GENERATE_CUBIN，编译分支 IS_MLA` 生效时，同时满足：（`SLIDING_WINDOW` 必须等于 `0`）；（`LOW_PREC_OUTPUT` 必须等于 `0`）；（`USE_INPUT_KV` 必须等于 `0`）；（`USE_BEAM_SEARCH` 必须等于 `0`）。 [flashinfer@0cb2bc9b 第 1891 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1891)

## mla_sm120 · `::loadQ`

<a id="gate-d79295341212ffc2"></a> 当 `编译分支 USE_REG_Q` 生效时，`SharedMemA::regQParts` 最大为 `SharedMemA::shmQParts`。 [flashinfer@0cb2bc9b 第 556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L556)

## mla_sm120 · `Consumer`

<a id="gate-ef08d3edcb16858e"></a> `SharedMemB::nbAccRowMaxSumCopies` 必须等于 `ctaShape.x`。 [flashinfer@0cb2bc9b 第 1026 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1026)

<a id="gate-39a71b862a24474a"></a> `WarpOutSwizzleBuf::rows` 可被 `8` 整除。 [flashinfer@0cb2bc9b 第 1037 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1037)

<a id="gate-cf9aa78c1ba64eb8"></a> `ctaShape.x * ctaShape.y` 必须等于 `nbMathWarps`。 [flashinfer@0cb2bc9b 第 1027 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1027)

<a id="gate-23868e38ed6e67a5"></a> `smemSize` 最大为 `kSmemLimitBytes`。 [flashinfer@0cb2bc9b 第 1719 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1719)

## mla_sm120 · `KVTilePartLoader`

<a id="gate-9ab412495db9d0e6"></a> 当 `编译分支 IS_MLA` 生效时，以下任选一项：（`tokensPerPage` 可被 `tokensPerTile` 整除）；（`tokensPerTile` 可被 `tokensPerPage` 整除）。 [flashinfer@0cb2bc9b 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L78)

## mla_sm120 · `Mat16x32Loader::Mat16x32Loader`

<a id="gate-ae3b5c4dd5861bfc"></a> 当 `编译分支 IS_MLA` 生效时，`(grainBytes * srcCols * kernelQmmaShape.m)` 可被 `1024` 整除。 [flashinfer@0cb2bc9b 第 171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L171)

## mla_sm120 · `SharedMemA::invalidateBarriers`

<a id="gate-a5c58262d3054f83"></a> 当 `编译分支 IS_MLA，编译分支 __CUDACC_RTC__` 生效时，`nbBars` 必须等于 `nbBarsRef`。 [flashinfer@0cb2bc9b 第 314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L314)

## mla_sm120 · `SharedMemB::getMultiBlockBufs`

<a id="gate-0a6e95def2062678"></a> 当 `编译分支 IS_MLA，编译分支 __CUDACC_RTC__` 生效时，`Vec<PartialResult::Chunk, nbMultiBlockBufs> 的字节数` 必须小于 `offsetof(SharedMemB, xBars)`。 [flashinfer@0cb2bc9b 第 388 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L388)

## mla_sm120 · `SharedMemB::invalidateBarriers`

<a id="gate-d13231cfa3b8e114"></a> 当 `编译分支 IS_MLA，编译分支 __CUDACC_RTC__` 生效时，`nbBars` 必须等于 `nbBarsRef`。 [flashinfer@0cb2bc9b 第 379 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L379)

## scheduler · `Scheduler`

<a id="gate-be08a58ff02f9dad"></a> 以下任选一项：（`kGemmType` 必须等于 `GemmType::Normal`）；（`kGemmType` 必须等于 `GemmType::Batched`）；（`kGemmType` 必须等于 `GemmType::MGroupedContiguous`）；（`kGemmType` 必须等于 `GemmType::MGroupedContiguousWithPsumLayout`）；（`kGemmType` 必须等于 `GemmType::MGroupedContiguousWithZeroPadding`）；（`kGemmType` 必须等于 `GemmType::MGroupedMasked`）。 [flashinfer@0cb2bc9b 第 59 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/scheduler.cuh#L59)

## sparse_mla_sm120_decode_dsv3_2 · `::launch_decode_dsv3_2_impl`

<a id="gate-7d0582455c18f125"></a> `KV::D_QK` 必须等于 `576`。 [flashinfer@0cb2bc9b 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv3_2.cu#L41)

## sparse_mla_sm120_prefill · `::dispatch_v32`

<a id="gate-22bedc5b29fe6e08"></a> `KVCacheTraits<MT>::D_QK` 必须等于 `576`。 [flashinfer@0cb2bc9b 第 219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_prefill.cu#L219)

## sparse_mla_sm120_prefill · `::launch_prefill_mg`

<a id="gate-9d5f1382c95808fb"></a> `NUM_HEADS` 可被 `MG_HEADS_PER_CTA_LOCAL` 整除。 [flashinfer@0cb2bc9b 第 110 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_prefill.cu#L110)

## sparse_mla_sm120_prefill · `::launch_prefill_mg_dual`

<a id="gate-cceab4f3fdf99b44"></a> `NUM_HEADS` 可被 `MG_HEADS_PER_CTA_LOCAL` 整除。 [flashinfer@0cb2bc9b 第 188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_prefill.cu#L188)

## sparse_mla_sm120_prefill · `::launch_prefill_mg_dual_fulltile`

<a id="gate-096668007d7199ba"></a> `NUM_HEADS` 可被 `MG_HEADS_PER_CTA_LOCAL` 整除。 [flashinfer@0cb2bc9b 第 146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_prefill.cu#L146)

## utils · `::epi_pred_stg`

<a id="gate-e64c2b73ec561d73"></a> 同时满足：（`KT::kFlat` 必须为假）；（`KT::kSwapAB` 必须为真）。 [flashinfer@0cb2bc9b 第 281 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L281)

## utils · `::epi_r2s`

<a id="gate-de9fbbcd59b5dced"></a> `KT::kUseTmaStore` 必须为真。 [flashinfer@0cb2bc9b 第 387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L387)

[返回SM120 primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
