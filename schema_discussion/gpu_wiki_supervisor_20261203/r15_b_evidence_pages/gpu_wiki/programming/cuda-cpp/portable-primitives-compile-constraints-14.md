# PORTABLE primitives · 编译时的形状与类型条件（14）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mha · `::smemQKPartGemm`

<a id="gate-20cfaeb7508c6699"></a> 当 `编译分支 !ENABLE_4BIT_KV_CACHE` 生效时，以下任选一项：（`KElemType`、`half` 必须满足“类型相同”）；（`KElemType`、`__nv_bfloat16` 必须满足“类型相同”）；（`KElemType`、`int8_t` 必须满足“类型相同”）；（`KElemType`、`__nv_fp8_e4m3` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 987 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L987)

<a id="gate-37497eab96f78ccf"></a> 当 `编译分支 ENABLE_4BIT_KV_CACHE` 生效时，`gemmKSplit` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 1010 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1010)

<a id="gate-790c3ec8b3f269c4"></a> 当 `编译分支 ENABLE_4BIT_KV_CACHE` 生效时，`kExK` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1008 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1008)

<a id="gate-ffdcd73f2a5e4a20"></a> 以下任选一项：（`InputElem`、`half` 必须满足“类型相同”）；（`InputElem`、`__nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 984 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L984)

<a id="gate-fa9e05c642690dae"></a> 当 `编译分支 !ENABLE_4BIT_KV_CACHE，前项的 else 分支` 生效时，`KElemType`、`__nv_fp4_e2m1` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 991 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L991)

## mha · `::smemRotateInplace`

<a id="gate-547a4439e04b1049"></a> 当 `编译分支 0，条件分支 (cols <= warp_size)，前项的 else 分支` 生效时，`cols` 最大为 `warp_size`。 [flashinfer@0cb2bc9b 第 455 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L455)

<a id="gate-8ba11cc98644a769"></a> 当 `编译分支 0` 生效时，`inputSeqLen` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L417)

<a id="gate-0c0d6f683d74c237"></a> 当 `编译分支 0` 生效时，`InputElem`、`half` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L422)

<a id="gate-44ce32b41ef734ea"></a> 当 `编译分支 0` 生效时，`nbParts` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 420 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L420)

<a id="gate-5d3e3a521c3a0818"></a> 当 `编译分支 0，条件分支 (cols <= warp_size)` 生效时，`warp_size` 可被 `cols` 整除。 [flashinfer@0cb2bc9b 第 424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L424)

<a id="gate-e215bc953d53be7c"></a> 当 `编译分支 0，条件分支 (cols <= warp_size)` 生效时，`warp_size` 可被 `thrdGrpSize` 整除。 [flashinfer@0cb2bc9b 第 429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L429)

## mha · `::smemXVPartGemm`

<a id="gate-bbbb1ea5e61ecacf"></a> 以下任选一项：（`grpLoadV` 必须为假）；（`SharedMem::VSmemBuffer::Elem 的字节数 / cacheElemSize * SharedMem::VSmemBuffer::cols` 必须等于 `headElems`）。 [flashinfer@0cb2bc9b 第 1144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1144)

<a id="gate-4f3504f98b933dbc"></a> 当 `编译分支 !ENABLE_4BIT_KV_CACHE` 生效时，以下任选一项：（`VElemType`、`half` 必须满足“类型相同”）；（`VElemType`、`__nv_bfloat16` 必须满足“类型相同”）；（`VElemType`、`int8_t` 必须满足“类型相同”）；（`VElemType`、`__nv_fp8_e4m3` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 1130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1130)

<a id="gate-d2ff942422365820"></a> `SharedMem::XSmemBuffer::rows` 必须等于 `8 * InstAcc::rows * WarpAcc::rows`。 [flashinfer@0cb2bc9b 第 1140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1140)

<a id="gate-1c3f3b2b61b766e5"></a> 以下任选一项：（`grpLoadV` 必须为真）；（`SharedMem::VSmemBuffer::Elem 的字节数 / cacheElemSize * SharedMem::VSmemBuffer::cols` 必须等于 `warpTile.x`）。 [flashinfer@0cb2bc9b 第 1141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1141)

<a id="gate-0b5d02934e6ac4d0"></a> 当 `编译分支 ENABLE_4BIT_KV_CACHE` 生效时，`kEx` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 1234 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1234)

<a id="gate-72c2a102d382615c"></a> 以下任选一项：（`InputElem`、`half` 必须满足“类型相同”）；（`InputElem`、`__nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 1127 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1127)

<a id="gate-74c87046995e38cc"></a> 当 `编译分支 !ENABLE_4BIT_KV_CACHE，前项的 else 分支` 生效时，`VElemType`、`__nv_fp4_e2m1` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 1134 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1134)

<a id="gate-764a75c200751fd5"></a> 当 `编译分支 ENABLE_4BIT_KV_CACHE` 生效时，`mnEx` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 1232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1232)

<a id="gate-c3d01ca22d4bd9ce"></a> 当 `条件分支 (!enableMicroFastPath &#124;&#124; !skipXRowRescale)` 生效时，`xRowScalesF16 的字节数` 必须等于 `ThrdRegRowMax 的字节数`。 [flashinfer@0cb2bc9b 第 1163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1163)

<a id="gate-1683b36c9541e589"></a> 当 `编译分支 ENABLE_4BIT_KV_CACHE` 生效时，`vSliceCols` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 1231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1231)

## mha · `::storeOrderedGemmOutTile`

<a id="gate-d1c983d53f4c406f"></a> `dst 的字节数` 必须等于 `src 的字节数 * warp_size`。 [flashinfer@0cb2bc9b 第 664 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L664)

<a id="gate-fa2ab06dd6204b34"></a> 当 `编译分支 __CUDA_ARCH__ >= 900` 生效时，`storeUnits.x * storeUnits.y` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 668 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L668)

## mha · `::storeReorderedXTile`

<a id="gate-ee38f7b53e955854"></a> `dst 的字节数` 必须等于 `src 的字节数 * warp_size`。 [flashinfer@0cb2bc9b 第 708 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L708)

## mha · `InstInMat`

<a id="gate-12fdadf4f1971f3b"></a> 当 `条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (isMultiBlock)` 生效时，`ctaShapeInWarps.y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 2569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2569)

<a id="gate-dbcaf9f2d67f5194"></a> 当 `编译分支 GRP_LOAD_V` 生效时，`ctaSize` 最小为 `gemm1NbWarpGrps * nbVBuffers`。 [flashinfer@0cb2bc9b 第 1653 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1653)

<a id="gate-4df0f3619a539bb2"></a> 当 `编译分支 CTA_ROW_MAX_BACKWARD_METHOD != 0` 生效时，`ctaSize` 最小为 `smem.ctaRowMax 的字节数 / float 的字节数`。 [flashinfer@0cb2bc9b 第 1647 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1647)

<a id="gate-22fb6003119ecf54"></a> 当 `编译分支 CTA_ROW_MAX_BACKWARD_METHOD == 3` 生效时，`ctaSize` 最小为 `smem.ctaRowMaxBwdBarriers 的字节数 / SharedMem::Barrier 的字节数`。 [flashinfer@0cb2bc9b 第 1641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1641)

<a id="gate-1444781eeab56687"></a> `ctaSize` 最小为 `uint32_t(smem.xBarriers 的字节数 / CtaBarrierPair 的字节数)`。 [flashinfer@0cb2bc9b 第 1635 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1635)

<a id="gate-ba6d965a63893596"></a> 当 `条件分支 (warpIdx.z == 0)，前项的 else 分支，编译分支 BEAM_WIDTH == 1，前项的 else 分支，编译分支 ENABLE_4BIT_KV_CACHE` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 2118 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2118)

<a id="gate-12b089676b104ff4"></a> 当 `编译分支 SPEC_DEC，条件分支 (warpIdx.z == 0)` 生效时，`nbQBuffers` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1690 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1690)

<a id="gate-903efedb7a26ddf6"></a> 当 `编译分支 SPEC_DEC，前项的 else 分支，条件分支 (warpIdx.z == 0)` 生效时，`nbQBuffers` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1728 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1728)

<a id="gate-819d88577a82b29f"></a> 当 `编译分支 SPEC_DEC，条件分支 (warpIdx.z == 0)` 生效时，`nbValidRows` 最大为 `warpTile.y`。 [flashinfer@0cb2bc9b 第 1684 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1684)

<a id="gate-aff6027a963e3b5e"></a> 当 `编译分支 SPEC_DEC，前项的 else 分支，条件分支 (warpIdx.z == 0)` 生效时，`nbValidRows` 最大为 `warpTile.y`。 [flashinfer@0cb2bc9b 第 1721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1721)

<a id="gate-78e44a7c7508af28"></a> 当 `条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (needMergeGlobal)` 生效时，`nbXTilesPerXIter * nbWarpGrpsPerXTile` 必须等于 `gemm1NbWarpGrps`。 [flashinfer@0cb2bc9b 第 2495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2495)

<a id="gate-a5da3b91e2f897f7"></a> 同时满足：（`persistentQ` 必须为真）；（`ctaShapeInWarps.y` 必须等于 `1`）。 [flashinfer@0cb2bc9b 第 1623 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1623)

<a id="gate-e81a0deaa7f2a38b"></a> 当 `条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (gemm1NbWarpGrps == 1)，前项的 else 分支` 生效时，`PostProcSMem 的字节数` 最大为 `smemSize`。 [flashinfer@0cb2bc9b 第 2549 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2549)

<a id="gate-107b11de1e649342"></a> `warpTile.x` 最小为 `cacheVTileSeqLen`。 [flashinfer@0cb2bc9b 第 1634 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1634)

## mha · `MBBuf`

<a id="gate-f310c4a823a02eda"></a> 当 `条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (isMultiBlock)` 生效时，`MultiBlockSMem 的字节数` 最大为 `smemSize`。 [flashinfer@0cb2bc9b 第 2619 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2619)

## mha · `SharedMem`

<a id="gate-ba348e35de7ac667"></a> `nbXBuffers` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 344 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L344)

## mha · `alignas`

<a id="gate-20035f3ebed7d895"></a> `ctaShapeInWarps.y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L317)

<a id="gate-5c0a7e3867e8a47b"></a> 当 `编译分支 SPEC_DEC，前项的 else 分支` 生效时，`nbValidRows` 最大为 `SharedMem::XSmemBuffer::rows`。 [flashinfer@0cb2bc9b 第 839 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L839)

<a id="gate-fb1c086a93ca9e1e"></a> `PaddedInputHead 的字节数` 必须等于 `grainBytes * SharedMem::XSmemBuffer::cols * gemm1WarpsPerGrp`。 [flashinfer@0cb2bc9b 第 834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L834)

<a id="gate-07cb82425ecf90bc"></a> 当 `编译分支 __CUDA_ARCH__` 生效时，`smemSize` 必须小于 `kMAX_SMEM_SIZE`。 [flashinfer@0cb2bc9b 第 411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L411)

<a id="gate-9a9202de9c5c0b86"></a> 当 `编译分支 SPEC_DEC` 生效时，`warpTile.y` 最大为 `SharedMem::XSmemBuffer::rows`。 [flashinfer@0cb2bc9b 第 837 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L837)

## mha · `if !(IS_MLA)`

<a id="gate-99af5219964366fe"></a> `ctaShapeInWarps.z` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L78)

<a id="gate-7e36ea4510377442"></a> `inputElemSize` 最小为 `cacheElemSize`。 [flashinfer@0cb2bc9b 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L58)

<a id="gate-739f1a86a863e593"></a> `nbValidRows` 最大为 `warpTile.y`。 [flashinfer@0cb2bc9b 第 90 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L90)

<a id="gate-13711f45ac6e1cec"></a> `persistentQ` 必须为真。 [flashinfer@0cb2bc9b 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L121)

## mha · `if !(IS_MLA) & if SPEC_DEC`

<a id="gate-002e8e9d8335c6aa"></a> 当 `编译分支 SPEC_DEC` 生效时，`nbValidRows` 最大为 `32u`。 [flashinfer@0cb2bc9b 第 85 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L85)

## mha · `if IS_MLA`

<a id="gate-fa822a79971ebb0a"></a> 当 `编译分支 IS_MLA` 生效时，`lowPrecOutput` 必须等于 `false`。 [flashinfer@0cb2bc9b 第 72 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.h#L72)

## mha · `mha`

<a id="gate-48faf8b5a1b125f5"></a> 同时满足：（以下任选一项：（`isMLA` 必须为真）；（`validElemsPerHead` 最大为 `256`））；（`(CacheElem 的字节数 * validElemsPerHead)` 可被 `16` 整除）。 [flashinfer@0cb2bc9b 第 31 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.h#L31)

<a id="gate-89e1788018bd7ad0"></a> 以下任选一项：（`headElems` 必须等于 `64`）；（`headElems` 必须等于 `128`）；（`headElems` 必须等于 `256`）；（`headElems` 必须等于 `576`）。 [flashinfer@0cb2bc9b 第 35 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.h#L35)

## mhaUtils · `::copyPartialHeadsAsync`

<a id="gate-a2f6a68ea6d7fedf"></a> `maxNbCopiedHeads` 最大为 `dstNbHeads`。 [flashinfer@0cb2bc9b 第 112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L112)

<a id="gate-49f45be0e02667c3"></a> `thrdLdBytes` 最小为 `grainBytesSmem`。 [flashinfer@0cb2bc9b 第 122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L122)

<a id="gate-304a4980aca80d4f"></a> 同时满足：（`thrdsPerSeg` 必须大于 `0`）；（`thrdsPerSeg` 最大为 `warp_size`）。 [flashinfer@0cb2bc9b 第 125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L125)

## mhaUtils · `::loadPagesForBeamSearchAsync`

<a id="gate-6000d67dd3b9e75f"></a> `beamWidth` 必须小于 `warp_size`。 [flashinfer@0cb2bc9b 第 309 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L309)

<a id="gate-6fc1e6589268ef94"></a> `warp_size * nbWarps` 最小为 `beamWidth * nbLoadedPages`。 [flashinfer@0cb2bc9b 第 313 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L313)

## mhaUtils · `::reorder16bQHeadsToMatch8bKCache`

<a id="gate-ee7218b253b77218"></a> `cols` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L211)

<a id="gate-bde2bdf86ed85e33"></a> `cols` 可被 `iterCols` 整除。 [flashinfer@0cb2bc9b 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L214)

<a id="gate-20011b4ccb345804"></a> `nbIters` 必须等于 `exactDiv(nbWarpIters, nbWorkingWarps)`。 [flashinfer@0cb2bc9b 第 217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L217)

## mhaUtils · `HeadPtr`

<a id="gate-70792d03dff381ec"></a> 同时满足：（`tokensPerPage` 必须不同于 `0`）；（`nbPages` 必须不同于 `0`）。 [flashinfer@0cb2bc9b 第 69 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L69)

## mhaUtils · `IndexedHeadPtrImpl`

<a id="gate-7ded32acd76e6b46"></a> 同时满足：（`tokensPerPage` 必须不同于 `0`）；（`nbPages` 必须不同于 `0`）。 [flashinfer@0cb2bc9b 第 26 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L26)

## mha_stdheaders · `::declval`

<a id="gate-e0ebf315148dd6cb"></a> 当 `编译分支 GENERATE_CUBIN，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_stdheaders.cuh#L159)

## mha_stdheaders · `alternate(ifndef GENERATE_CUBIN) else`

<a id="gate-80084d7763daa104"></a> 当 `编译分支 GENERATE_CUBIN，前项的 else 分支` 生效时，`int32_t 的字节数` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 57 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_stdheaders.cuh#L57)

<a id="gate-948736520445e1e2"></a> 当 `编译分支 GENERATE_CUBIN，前项的 else 分支` 生效时，`int8_t 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 54 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_stdheaders.cuh#L54)

<a id="gate-e1fe4526cdcff282"></a> 当 `编译分支 GENERATE_CUBIN，前项的 else 分支` 生效时，`uint16_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 55 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_stdheaders.cuh#L55)

<a id="gate-4c80d30725d76d4d"></a> 当 `编译分支 GENERATE_CUBIN，前项的 else 分支` 生效时，`uint32_t 的字节数` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 56 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_stdheaders.cuh#L56)

<a id="gate-d91422a0b36c0195"></a> 当 `编译分支 GENERATE_CUBIN，前项的 else 分支` 生效时，`uint64_t 的字节数` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_stdheaders.cuh#L58)

<a id="gate-f23ca4bce4c82375"></a> 当 `编译分支 GENERATE_CUBIN，前项的 else 分支` 生效时，`uint8_t 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 53 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_stdheaders.cuh#L53)

## mhc_post · `::launch_vec_plan`

<a id="gate-3efc2bd335c1c8f2"></a> 当 `条件分支 (StaticH != 0)` 生效时，`(StaticH % kVecWidth)` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 467 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L467)

## mhc_post · `::mhc_post_bf16_hc4_persistent_split_vec_kernel`

<a id="gate-55bce1625fffe445"></a> `(StaticH % TileElems)` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 385 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L385)

<a id="gate-733d0c93a6d378a9"></a> `(TileElems % kVecWidth)` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L386)

<a id="gate-fdcebe95237c484f"></a> `StaticH` 必须不同于 `0`。 [flashinfer@0cb2bc9b 第 384 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L384)

<a id="gate-aade6808209434fa"></a> `Threads * kVecWidth` 必须等于 `TileElems`。 [flashinfer@0cb2bc9b 第 387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L387)

## mhc_post · `::mhc_post_bf16_hc4_token_vec_kernel`

<a id="gate-caa738ac67ca19e0"></a> `kThreads` 可被 `TokensPerBlock` 整除。 [flashinfer@0cb2bc9b 第 315 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L315)

## mhc_pre_big_fuse · `::mhc_pre_big_fuse_kernel`

<a id="gate-7c5eab92961ee965"></a> 以下任选一项：（`NUM_SPLITS` 必须等于 `1`）；（`COMPUTE_SQRSUM` 必须为假）。 [flashinfer@0cb2bc9b 第 209 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L209)

## minimum.pass · `::test_op`

<a id="gate-3653e9122647d100"></a> `decltype(OpT{}(lhs`、`rhs)), Result` 必须满足“类型相同”。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/minimum.pass.cpp#L24)

## mixed_comm · `::allgather_unicast_multi`

<a id="gate-5fcb9ce1e6256d2a"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1718 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1718)

## mixed_comm · `::allgather_unicast_single`

<a id="gate-5e6a6ed2c19dc6c3"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1525 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1525)

## mixed_comm · `::allreduce_opt_bytes1_unicast_multi`

<a id="gate-8c224aa557fd96bb"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 826 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L826)

## mixed_comm · `::allreduce_opt_bytes1_unicast_single`

<a id="gate-3db9467c7bd379b8"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L590)

## mixed_comm · `::allreduce_opt_bytes2_unicast`

<a id="gate-042fca157ba4907e"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1194)

## mixed_comm · `::allreduce_opt_waits_multi`

<a id="gate-28d2c8af444959cd"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 394 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L394)

## mixed_comm · `::allreduce_opt_waits_single`

<a id="gate-5566706890cad9f5"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L329)

## mixed_comm · `::convert_dtype`

<a id="gate-bf1113f4e042076f"></a> `T_in`、`T_out` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L101)

<a id="gate-da63f0a14e82c3e6"></a> `elems_per_thd` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L102)

<a id="gate-19b0df36a72ee25e"></a> 当 `条件分支 (std::is_same_v<T_in, float>)，前项的 else 分支，条件分支 (std::is_same_v<T_in, nv_half>)，前项的 else 分支` 生效时，`T_in`、`nv_bfloat16` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L123)

<a id="gate-f982ba33e58091fa"></a> 当 `条件分支 (std::is_same_v<T_in, float>)，前项的 else 分支` 生效时，`T_out`、`float` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L116)

<a id="gate-f91e54f9f4b901cc"></a> 当 `条件分支 (std::is_same_v<T_in, float>)，条件分支 (std::is_same_v<T_out, nv_half>)，前项的 else 分支` 生效时，`T_out`、`nv_bfloat16` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 110 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L110)

## mixed_comm · `::fused_allreduce_allgather_opt_bytes1_unicast_single`

<a id="gate-4366a9cddb07fae4"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 2744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2744)

## mixed_comm · `::fused_allreduce_allgather_opt_waits_multi`

<a id="gate-a53ad5e380b74ade"></a> 当 `条件分支 (local_dp_size == 1)` 生效时，`block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 2383 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2383)

## mixed_comm · `::fused_reducescatter_allreduce_opt_bytes1_unicast_single`

<a id="gate-00752c76728395a7"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 3954 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3954)

## mixed_comm · `::fused_reducescatter_allreduce_opt_waits_multi`

<a id="gate-c0479cc77e2b4242"></a> 当 `条件分支 (local_dp_size == 1)` 生效时，`block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 3529 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3529)

## mixed_comm · `::multicast_load_reduce`

<a id="gate-6fcaa73024dec21e"></a> 当 `条件分支 (std::is_same_v<T, nv_half>)，前项的 else 分支` 生效时，`T`、`nv_bfloat16` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 62 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L62)

## mixed_comm · `::reducescatter_unicast_multi`

<a id="gate-8f8ffe6272376c34"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 2152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2152)

## mixed_comm · `::reducescatter_unicast_single`

<a id="gate-0f662c1aace4f10e"></a> `block_size_y` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1947 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1947)

## mixed_comm_decl · `::fill_neg_zero`

<a id="gate-d60d492bd5a0439f"></a> 以下任选一项：（`T`、`nv_half` 必须满足“类型相同”）；（`T`、`nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm_decl.cuh#L203)

## mixed_comm_decl · `::has_neg_zero`

<a id="gate-66e4df8ed441d3cd"></a> 以下任选一项：（`T`、`nv_half` 必须满足“类型相同”）；（`T`、`nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm_decl.cuh#L185)

## mixed_comm_decl · `::is_valid_op`

<a id="gate-0ce3c83777bd89e4"></a> 当 `条件分支 (use_mixed)，前项的 else 分支，条件分支 (use_tp)，前项的 else 分支` 生效时，`use_dp` 必须为真。 [flashinfer@0cb2bc9b 第 90 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm_decl.cuh#L90)

## mixed_comm_decl · `::replace_neg_zero`

<a id="gate-02e0e8cbfea6414f"></a> 以下任选一项：（`T`、`nv_half` 必须满足“类型相同”）；（`T`、`nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm_decl.cuh#L193)

## mixed_comm_decl · `MixedCommArgs`

<a id="gate-2391c0d10954936e"></a> `local_size` 必须大于 `1`。 [flashinfer@0cb2bc9b 第 309 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm_decl.cuh#L309)

## mixed_dtype_utils · `::compute_memory_reordering_atom`

<a id="gate-aa0b81e10d99e5ed"></a> `AtomLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L416)

<a id="gate-2be5b0464a22226a"></a> `AtomLayout` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 357 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L357)

<a id="gate-b99d273f3178bba0"></a> `ValLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L415)

<a id="gate-4b0e13e0ece220d7"></a> `ValLayout` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 356 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L356)

<a id="gate-3e267659044c4f60"></a> `tv_layout_mma 的 mode 1 长度 % size(val_layout)` 必须等于 `0`。 [cutlass@e8ecfad7 第 424 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L424)

<a id="gate-0e913fc4119ab458"></a> `tv_layout_mma 的 mode 1 长度 % size(val_layout)` 必须等于 `0`。 [cutlass@147f5673 第 365 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L365)

## mixed_dtype_utils · `::reorder_tensor`

<a id="gate-1c8e557ff5249534"></a> `remove_const_t<typename EngineSrc::value_type>`、`T` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 473 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L473)

<a id="gate-6e0b980d1cdc5299"></a> `remove_const_t<typename EngineSrc::value_type>`、`T` 必须满足“类型相同”。 [cutlass@147f5673 第 414 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L414)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
