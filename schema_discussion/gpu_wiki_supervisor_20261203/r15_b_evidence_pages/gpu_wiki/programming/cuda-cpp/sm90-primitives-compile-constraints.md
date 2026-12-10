# SM90 primitives · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## batch_prefill_fp8_sm90 · `::BatchPrefillWithPagedKVCacheSM90Run`

<a id="gate-74cd817cb6fb8aa0"></a> `HEAD_DIM_QK` 必须等于 `HEAD_DIM_VO`。 [flashinfer@0cb2bc9b 第 268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill_fp8_sm90.cu#L268)

<a id="gate-8b7b8bcc3dd4ac0b"></a> `DTypeQ`、`DTypeKV` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill_fp8_sm90.cu#L270)

## batch_prefill_fp8_sm90 · `::BatchPrefillWithRaggedKVCacheSM90Run`

<a id="gate-c91bb0a5da880e6e"></a> `HEAD_DIM_QK` 必须等于 `HEAD_DIM_VO`。 [flashinfer@0cb2bc9b 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill_fp8_sm90.cu#L156)

<a id="gate-1708928b5d8c76f7"></a> `DTypeQ`、`DTypeKV` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill_fp8_sm90.cu#L158)

## config · `KernelTemplate`

<a id="gate-ef4f6f09438a3ae0"></a> 以下任选一项：（`NUM_HEADS` 必须等于 `64`）；（`NUM_HEADS` 必须等于 `128`）。 [FlashMLA@9241ae3e 第 19 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L19)

## dequant · `::load_128b_from_gmem`

<a id="gate-1f25ab8dd89368b1"></a> `T 的字节数` 必须等于 `128/8`。 [FlashMLA@9241ae3e 第 56 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/components/dequant.h#L56)

## dequant · `::load_64b_from_gmem`

<a id="gate-2674c23762738e93"></a> `T 的字节数` 必须等于 `64/8`。 [FlashMLA@9241ae3e 第 95 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/components/dequant.h#L95)

## helpers · `::gemm_rs`

<a id="gate-0c03c8afc32fcc1c"></a> `rA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [FlashMLA@9241ae3e 第 120 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/helpers.h#L120)

## helpers · `::gemm_ss`

<a id="gate-a4362eab7231f1e3"></a> `sA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [FlashMLA@9241ae3e 第 102 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/helpers.h#L102)

## helpers · `::wgmma_rs`

<a id="gate-9e68f5892ac2b932"></a> `rA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [FlashMLA@9241ae3e 第 95 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm90/helpers.cuh#L95)

<a id="gate-215f35407947c45d"></a> `rA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [cuLA@6cacc37f 第 136 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm90/helpers.cuh#L136)

## helpers · `::wgmma_ss`

<a id="gate-83a6f93848bea034"></a> `sA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [FlashMLA@9241ae3e 第 76 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm90/helpers.cuh#L76)

<a id="gate-8d0138d789a6db3b"></a> `sA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [cuLA@6cacc37f 第 117 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm90/helpers.cuh#L117)

## intrinsics · `::st_async`

<a id="gate-962c31b445fb9ffe"></a> `T 的字节数` 必须等于 `16`。 [FlashMLA@9241ae3e 第 11 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm90/intrinsics.cuh#L11)

## mha_sm90 · `::F16QToF8Converter<nbThrds, beamWidth>::load`

<a id="gate-e72a2c06b8e06d75"></a> 当 `编译分支 !(IS_MLA)，编译分支 CACHE_ELEM_ENUM == 0 &#124;&#124; CACHE_ELEM_ENUM == 2，编译分支 SPEC_DEC` 生效时，`beamWidth` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1628 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1628)

<a id="gate-b98ae3ce1c6bf588"></a> 当 `编译分支 !(IS_MLA)，编译分支 CACHE_ELEM_ENUM == 0 &#124;&#124; CACHE_ELEM_ENUM == 2` 生效时，`inputElemSize` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 1646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1646)

## mha_sm90 · `::F16QToF8Converter<nbThrds, beamWidth>::store`

<a id="gate-ad30a1be26a73866"></a> 当 `编译分支 !(IS_MLA)，编译分支 CACHE_ELEM_ENUM == 0 &#124;&#124; CACHE_ELEM_ENUM == 2，编译分支 CACHE_ELEM_ENUM == 0` 生效时，`inputElemSize` 必须等于 `cacheElemSize`。 [flashinfer@0cb2bc9b 第 1667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1667)

## mha_sm90 · `::KVTilePartLoader::loadData`

<a id="gate-824f0f3e943f5a7d"></a> 当 `编译分支 !(IS_MLA)` 生效时，`nbTokens` 必须等于 `gemm0CtaTileNbTokens`。 [flashinfer@0cb2bc9b 第 1713 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1713)

## mha_sm90 · `::RegColWiseVec loadGmemColWiseVecWithDup`

<a id="gate-2cb8c8daa542adba"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB` 生效时，`nbThrdsPerInstNBase * RegColWiseVec::size` 必须等于 `exactDiv(ShmQWiseVec::size, GmmaAccCoreMat::cols)`。 [flashinfer@0cb2bc9b 第 1881 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1881)

## mha_sm90 · `::RegColWiseVec loadShmColWiseVecWithDup`

<a id="gate-927ed1aa7ce2d86d"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB` 生效时，`nbThrdsPerInstNBase * RegColWiseVec::size` 必须等于 `exactDiv(ShmQWiseVec::size, GmmaAccCoreMat::cols)`。 [flashinfer@0cb2bc9b 第 1865 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1865)

## mha_sm90 · `::Vec<RegMatAFrag, gemm1NbGmmaInstM> loadVTileTransposed`

<a id="gate-fa2a6d1d42024953"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB` 生效时，`exactDiv(gmma::instM, gmmaWarpsPerGrp)` 必须等于 `grainBytes`。 [flashinfer@0cb2bc9b 第 2286 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2286)

## mha_sm90 · `::Vec<Vec<DstElem, 2>, ropeNbPairsPerThrd<nbThrds>> loadHead`

<a id="gate-a5d53eb4181567d6"></a> 当 `编译分支 !(IS_MLA)` 生效时，`nbPairs` 可被 `nbPairsPerThrd` 整除。 [flashinfer@0cb2bc9b 第 2766 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2766)

## mha_sm90 · `::finalizeAndWriteOut_sync`

<a id="gate-7db814df5e449778"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，前项的 else 分支` 生效时，`SwizzleBuf::cols` 必须等于 `exactDiv(Gemm1Acc::cols, 2)`。 [flashinfer@0cb2bc9b 第 2691 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2691)

<a id="gate-9bd5d0ea0c654b3b"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，前项的 else 分支，条件分支 (wholeHeads &#124;&#124; cGrain < grainsPerDstHead)，编译分支 SPEC_DEC` 生效时，`beamWidth` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 2742 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2742)

<a id="gate-130a87a290d09397"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，前项的 else 分支` 生效时，`SwizzleBuf 的字节数` 最大为 `swizzleBuf 的字节数`。 [flashinfer@0cb2bc9b 第 2684 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2684)

## mha_sm90 · `::kernel_mha`

<a id="gate-d5092a6120fd1bc1"></a> 当 `编译分支 !(IS_MLA)，条件分支 (wid < nbMathWarps)，前项的 else 分支，条件分支 (wid < nbMathWarps + MultiBlockSMem::nbIOWarps)` 生效时，`MultiBlockSMem::nbIOWarps` 最大为 `MultiBlockSMem::nbBuf`。 [flashinfer@0cb2bc9b 第 1536 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1536)

<a id="gate-7a854deac51a8c87"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (warpIdx.z == 1)，前项的 else 分支，条件分支 (warpIdx.x < nbQLdWarps)，前项的 else 分支，条件分支 (warpIdx.x == nbQLdWarps)，前项的 else 分支，条件分支 (warpIdx.x == nbQLdWarps + 1)，编译分支 USE_INPUT_KV &#124;&#124; ENABLE_PDL == 2，条件分支 (anyNewTokens)，编译分支 USE_INPUT_KV` 生效时，`SPEC_DEC` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 1392 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1392)

<a id="gate-7679d91702ce0427"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)` 生效时，`SharedMem::KBuffer::rows` 可被 `8` 整除。 [flashinfer@0cb2bc9b 第 815 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L815)

<a id="gate-a41874bc36b69074"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (warpIdx.z == 1)，前项的 else 分支` 生效时，`beamWidth` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1237)

<a id="gate-06a1baf943789be7"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (warpIdx.z == 1)，前项的 else 分支，条件分支 (warpIdx.x < nbQLdWarps)` 生效时，`beamWidth` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1250)

<a id="gate-fd28ff9d41f92d0a"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (warpIdx.z == 1)，前项的 else 分支，条件分支 (warpIdx.x < nbQLdWarps)，前项的 else 分支，条件分支 (warpIdx.x == nbQLdWarps)，编译分支 USE_INPUT_KV &#124;&#124; ENABLE_PDL == 2，条件分支 (anyNewTokens)，编译分支 USE_INPUT_KV` 生效时，`beamWidth` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1320 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1320)

<a id="gate-bdbfefd6dd4fbf90"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (warpIdx.z == 1)，前项的 else 分支，条件分支 (warpIdx.x < nbQLdWarps)，前项的 else 分支，条件分支 (warpIdx.x == nbQLdWarps)，前项的 else 分支，条件分支 (warpIdx.x == nbQLdWarps + 1)，编译分支 USE_INPUT_KV &#124;&#124; ENABLE_PDL == 2，条件分支 (anyNewTokens)，编译分支 USE_INPUT_KV` 生效时，`beamWidth` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1379 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1379)

<a id="gate-6d7af76296f96ed3"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)` 生效时，`cacheHeadNbParts` 必须等于 `nbQParts`。 [flashinfer@0cb2bc9b 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L809)

<a id="gate-06bb6b306be96211"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (warpIdx.z == 1)，条件分支 (idxIter == nbIters - 1)，条件分支 (isMultiBlockMode)` 生效时，`ctaNbValidQHeads` 最大为 `gmmaWarpsPerGrp * warp_size`。 [flashinfer@0cb2bc9b 第 1188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1188)

<a id="gate-ed4f3a06ef4c3af4"></a> 当 `编译分支 !(IS_MLA)` 生效时，`gemm0CtaTileNbTokens` 必须等于 `gemm1CtaTileNbTokens`。 [flashinfer@0cb2bc9b 第 662 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L662)

<a id="gate-35407770ee3d3bc1"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (warpIdx.z == 1)` 生效时，`gemm0CtaTileNbTokens` 必须等于 `gemm1CtaTileNbTokens`。 [flashinfer@0cb2bc9b 第 976 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L976)

<a id="gate-a6ec00a4fa588590"></a> 当 `编译分支 !(IS_MLA)，条件分支 (wid < nbMathWarps)，前项的 else 分支，条件分支 (wid < nbMathWarps + MultiBlockSMem::nbIOWarps)，条件分支 (isHeadPadded)` 生效时，`grainsPerPaddedInputHead` 最大为 `warp_size`。 [flashinfer@0cb2bc9b 第 1560 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1560)

<a id="gate-6ccd6de200fe5f58"></a> 当 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (warpIdx.z == 1)，前项的 else 分支，条件分支 (warpIdx.x < nbQLdWarps)，前项的 else 分支，条件分支 (warpIdx.x == nbQLdWarps)，编译分支 USE_INPUT_KV &#124;&#124; ENABLE_PDL == 2，条件分支 (anyNewTokens)，编译分支 USE_INPUT_KV` 生效时，`inputSeqLen` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1346)

<a id="gate-86e753cf35b5160a"></a> 当 `编译分支 !(IS_MLA)` 生效时，`multiBlockMinNbTiles` 最小为 `multiBlockMinNbTilesPerCta * 2`。 [flashinfer@0cb2bc9b 第 720 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L720)

<a id="gate-7a4a23ba882f2ee8"></a> 当 `编译分支 !(IS_MLA)` 生效时，同时满足：（`nbBuffers` 必须等于 `SharedMem::nbKBuf`）；（`nbBuffers` 必须等于 `SharedMem::nbVBuf`）；（`nbBuffers` 必须等于 `SharedMem::nbXBuf`）。 [flashinfer@0cb2bc9b 第 737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L737)

<a id="gate-3b9318a14cfa1cf7"></a> 当 `编译分支 !(IS_MLA)` 生效时，`nbWarps` 最小为 `MultiBlockSMem::nbBuf`。 [flashinfer@0cb2bc9b 第 1446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1446)

## mha_sm90 · `::saveTransposedOutput`

<a id="gate-4d4b33c9436e9a6b"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，编译分支 CACHE_ELEM_ENUM == 0，编译分支 CACHE_ELEM_ENUM == 2` 生效时，同时满足：（`GmmaAccCoreMat::cols` 必须等于 `2`）；（`InputElem 的字节数` 必须等于 `2`）。 [flashinfer@0cb2bc9b 第 2593 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2593)

## mha_sm90 · `::storeGemm0AccToShm`

<a id="gate-367642efb8656353"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，编译分支 CACHE_ELEM_ENUM == 0` 生效时，以下任选一项：（`Gemm0Acc::size` 必须等于 `1`）；（`Gemm0Acc::size` 可被 `2` 整除）。 [flashinfer@0cb2bc9b 第 1974 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1974)

<a id="gate-c92f1dd26ac20cc1"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，前项的 else 分支` 生效时，`decltype(fp8Data)::size` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 2270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2270)

<a id="gate-750ec747e6441c8b"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，编译分支 CACHE_ELEM_ENUM == 0，编译分支 CACHE_ELEM_ENUM == 2` 生效时，`MathElem`、`__nv_fp8_e4m3` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 2019 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2019)

<a id="gate-65cd831335e06dce"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，编译分支 CACHE_ELEM_ENUM == 0` 生效时，`MathElem 的字节数 * gemm0CtaTileNbTokens` 必须等于 `xPartBytes`。 [flashinfer@0cb2bc9b 第 1987 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1987)

## mha_sm90 · `::storeRotatedPairsForKV`

<a id="gate-81c330be12470d9d"></a> 当 `编译分支 !(IS_MLA)` 生效时，`nbPairs` 可被 `nbPairsPerThrd` 整除。 [flashinfer@0cb2bc9b 第 2836 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2836)

## mha_sm90 · `::storeRotatedPairsForQ`

<a id="gate-68eca7c6fe2f7577"></a> 当 `编译分支 !(IS_MLA)，条件分支 (isWorkingThrd)，条件分支 (forNeox)，前项的 else 分支` 生效时，同时满足：（`cacheElemSize * 2 * nbPairsPerThrd` 最大为 `grainBytes`）；（`grainBytes % (cacheElemSize * 2 * nbPairsPerThrd)` 必须等于 `0`）。 [flashinfer@0cb2bc9b 第 2885 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2885)

<a id="gate-ca6eb030fa6a4ec5"></a> 当 `编译分支 !(IS_MLA)，条件分支 (isWorkingThrd)，条件分支 (forNeox)` 生效时，同时满足：（`cacheElemSize * nbPairsPerThrd` 最大为 `grainBytes`）；（`grainBytes % (cacheElemSize * nbPairsPerThrd)` 必须等于 `0`）。 [flashinfer@0cb2bc9b 第 2873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2873)

<a id="gate-62176f83bb2eea03"></a> 当 `编译分支 !(IS_MLA)` 生效时，`nbPairs` 可被 `nbPairsPerThrd` 整除。 [flashinfer@0cb2bc9b 第 2860 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2860)

<a id="gate-44bc8057499a5995"></a> 当 `编译分支 !(IS_MLA)` 生效时，`validElemsPerHead` 可被 `16` 整除。 [flashinfer@0cb2bc9b 第 2891 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2891)

<a id="gate-e678f778e16a81e6"></a> 当 `编译分支 !(IS_MLA)，条件分支 (validElemsPerHead < headElems)` 生效时，`validElemsPerHead` 最小为 `headElems - exactDiv(headElems, nbQParts)`。 [flashinfer@0cb2bc9b 第 2894 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2894)

## mha_sm90 · `::transposeVTile`

<a id="gate-17f94610ee0dbcd6"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，前项的 else 分支` 生效时，`cacheHeadPartElems` 最小为 `gmma::instM`。 [flashinfer@0cb2bc9b 第 2319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2319)

## mha_sm90 · `::warpGrpApplyMask`

<a id="gate-2488210fe9dcb890"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，编译分支 SPEC_DEC` 生效时，`SPEC_Q_SEQ_LEN` 最大为 `MaskType 的字节数 * 8`。 [flashinfer@0cb2bc9b 第 1761 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1761)

<a id="gate-ba61060f84ee1e3d"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，前项的 else 分支，编译分支 SPEC_DEC` 生效时，`tileSize` 必须等于 `64`。 [flashinfer@0cb2bc9b 第 2127 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2127)

<a id="gate-116e3b8cf838c5e9"></a> 当 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，前项的 else 分支，编译分支 SPEC_DEC` 生效时，`tileSize` 必须等于 `fullMask 的字节数 * 8`。 [flashinfer@0cb2bc9b 第 2106 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2106)

## mha_sm90 · `F16QToF8Converter`

<a id="gate-f9e914aa6465c819"></a> 当 `编译分支 !(IS_MLA)，编译分支 CACHE_ELEM_ENUM == 0 &#124;&#124; CACHE_ELEM_ENUM == 2，编译分支 !(SPEC_DEC)，前项的 else 分支` 生效时，`beamWidth` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 259 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L259)

<a id="gate-38cb21babdeee2ae"></a> 当 `编译分支 !(IS_MLA)，编译分支 CACHE_ELEM_ENUM == 0 &#124;&#124; CACHE_ELEM_ENUM == 2` 生效时，`inputElemSize` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L245)

## mha_sm90 · `KVTilePartLoader`

<a id="gate-a6150842583291b4"></a> 当 `编译分支 !(IS_MLA)` 生效时，以下任选一项：（`gemm0CtaTileNbTokens` 可被 `tokensPerPage` 整除）；（`tokensPerPage` 可被 `gemm0CtaTileNbTokens` 整除）。 [flashinfer@0cb2bc9b 第 277 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L277)

## mha_sm90 · `SharedMem`

<a id="gate-56aac5a1609ea25e"></a> 当 `编译分支 !(IS_MLA)` 生效时，`nbXBuf` 必须等于 `nbVBuf`。 [flashinfer@0cb2bc9b 第 163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L163)

<a id="gate-6b641923d1885dfc"></a> 当 `编译分支 !(IS_MLA)` 生效时，`OutSwizzleBuf 的字节数` 最大为 `SharedMem::ReusedXVOutSwizzleBuf::XV 的字节数`。 [flashinfer@0cb2bc9b 第 178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L178)

## mha_sm90 · `XV`

<a id="gate-b538617faf9856c2"></a> 当 `编译分支 !(IS_MLA)，编译分支 __CUDA_ARCH__` 生效时，`smemSize` 必须小于 `kMAX_SMEM_SIZE`。 [flashinfer@0cb2bc9b 第 236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L236)

## mha_sm90 · `if !(IS_MLA)`

<a id="gate-6ca45675a2d41b69"></a> 当 `编译分支 !(IS_MLA)` 生效时，以下任选一项：（同时满足：（`inputElemSize` 必须等于 `cacheElemSize`）；（`InputElem`、`CacheElem` 必须满足“类型相同”））；（`inputElemSize` 必须大于 `cacheElemSize`）。 [flashinfer@0cb2bc9b 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L60)

<a id="gate-69a7666e97f05c9a"></a> 当 `编译分支 !(IS_MLA)` 生效时，以下任选一项：（`needInputCvt` 必须为真）；（`needCacheCvt` 必须为真）；（`InputElem`、`CacheElem` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L116)

<a id="gate-56691e39b73b6cd4"></a> 当 `编译分支 !(IS_MLA)` 生效时，以下任选一项：（`swizzleBytes` 必须等于 `128`）；（`swizzleBytes` 必须等于 `64`）；（`swizzleBytes` 必须等于 `32`）。 [flashinfer@0cb2bc9b 第 111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L111)

## mha_sm90 · `if !(IS_MLA) & alternate(if SPEC_DEC && !SWAP_AB) elif SPEC_DEC && SWAP_AB`

<a id="gate-6e806d73dbf60e7b"></a> 当 `编译分支 !(IS_MLA)，编译分支 SPEC_DEC && !SWAP_AB，编译分支 SPEC_DEC && SWAP_AB` 生效时，`ctaNbValidQHeads` 最大为 `32`。 [flashinfer@0cb2bc9b 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L79)

## mha_sm90 · `if !(IS_MLA) & ifdef SPEC_Q_SEQ_LEN`

<a id="gate-d2c08b99edc6d1f4"></a> 当 `编译分支 !(IS_MLA)，编译分支 SPEC_Q_SEQ_LEN` 生效时，`SPEC_DEC` 必须为真。 [flashinfer@0cb2bc9b 第 45 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L45)

<a id="gate-ad8fa89456ff442d"></a> 当 `编译分支 !(IS_MLA)，编译分支 SPEC_Q_SEQ_LEN` 生效时，`specDecQLen * headGrpSize` 最大为 `32`。 [flashinfer@0cb2bc9b 第 47 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L47)

## prefill_kernel_kda_fwd_sm90 · `::launch_kda_fwd_prefill_kernel_gbai`

<a id="gate-1007e1f1d4a296d4"></a> 当 `条件分支 (HopperSupported)` 生效时，`TQKV`、`TO` 必须满足“类型相同”。 [cuLA@6cacc37f 第 69 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/prefill_kernel_kda_fwd_sm90.cuh#L69)

## single_prefill_fp8_sm90 · `::single_prefill_with_kv_cache_sm90`

<a id="gate-ef2bbb2165e5c583"></a> `HEAD_DIM_QK` 必须等于 `HEAD_DIM_VO`。 [flashinfer@0cb2bc9b 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/single_prefill_fp8_sm90.cu#L89)

<a id="gate-e23d8e895bf4c200"></a> `DTypeQ`、`DTypeKV` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 91 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/single_prefill_fp8_sm90.cu#L91)

## splitkv_mla · `::KernelTemplate<MODEL_TYPE, NUM_HEADS>::devfunc`

<a id="gate-bea7d207942115dd"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支` 生效时，以下任选一项：（`CLUSTER_SIZE` 必须等于 `1`）；（`CLUSTER_SIZE` 必须等于 `2`）。 [FlashMLA@9241ae3e 第 458 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L458)

<a id="gate-057ec650970aa362"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支，条件分支 (MODEL_TYPE == ModelType::V32)` 生效时，`NUM_SCALES` 必须等于 `4`。 [FlashMLA@9241ae3e 第 544 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L544)

<a id="gate-73dc53caf4630900"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支，条件分支 (MODEL_TYPE == ModelType::V32)，前项的 else 分支` 生效时，`NUM_SCALES` 必须等于 `8`。 [FlashMLA@9241ae3e 第 553 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L553)

## splitkv_mla · `::warpgroup_cooperative_qkt_gemm`

<a id="gate-849608f4224e7bd8"></a> 当 `条件分支 (PHASE_IDX == 0)，前项的 else 分支，条件分支 (PHASE_IDX == 1)，前项的 else 分支` 生效时，`PHASE_IDX` 必须等于 `2`。 [FlashMLA@9241ae3e 第 244 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L244)

## traits · `Traits`

<a id="gate-6d588cc1ec7631bb"></a> 以下任选一项：（`InputT`、`cutlass::bfloat16_t` 必须满足“类型相同”）；（`InputT`、`cutlass::half_t` 必须满足“类型相同”）。 [FlashMLA@9241ae3e 第 24 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L24)

[返回SM90 primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
