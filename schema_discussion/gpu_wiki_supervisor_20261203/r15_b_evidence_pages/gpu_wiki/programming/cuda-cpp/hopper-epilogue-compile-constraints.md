# HOPPER epilogue · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## epilogue · `CollectiveEpilogue`

<a id="gate-4f208f477f48bf98"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_` 生效时，`HEAD_DIM_VO` 可被 `VEC_SIZE` 整除。 [flashinfer@0cb2bc9b 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L103)

<a id="gate-43dfd2140bb0706b"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_` 生效时，`NUM_MMA_THREADS` 可被 `NUM_THREADS_PER_ROW` 整除。 [flashinfer@0cb2bc9b 第 105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L105)

## epilogue · `CollectiveEpilogue::store`

<a id="gate-148de344d7089a16"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_` 生效时，`decltype(tOcO 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L180)

<a id="gate-2652d0ae4fbe6aac"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_` 生效时，`decltype(tOcO 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L181)

<a id="gate-c01da83954040f26"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_` 生效时，`size(lse)` 必须等于 `size(tOcO_row)`。 [flashinfer@0cb2bc9b 第 184 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L184)

## epilogue · `CollectiveEpilogue::store_zero`

<a id="gate-1b4f4270db0ad8e9"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_` 生效时，`CTA_Q` 最大为 `NUM_MMA_THREADS`。 [flashinfer@0cb2bc9b 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L247)

## epilogue · `FP8CollectiveEpilogue`

<a id="gate-e708b6f8f957ffe0"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_` 生效时，`HEAD_DIM` 可被 `VEC_SIZE` 整除。 [flashinfer@0cb2bc9b 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L60)

<a id="gate-92737becb9cb7134"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_` 生效时，`NUM_MMA_THREADS` 可被 `NUM_THREADS_PER_ROW` 整除。 [flashinfer@0cb2bc9b 第 62 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L62)

## epilogue · `FP8CollectiveEpilogue::store`

<a id="gate-5f6a25077e97fcdd"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_` 生效时，`decltype(taccOcO 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 137 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L137)

<a id="gate-b9cbd80bb7b4553d"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_` 生效时，`decltype(taccOcO 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L138)

<a id="gate-e7f4f2ae7174a785"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_` 生效时，`size(lse)` 必须等于 `size(taccOcO_row)`。 [flashinfer@0cb2bc9b 第 141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L141)

## epilogue · `FP8CollectiveEpilogue::store_zero`

<a id="gate-50b7441d336aeeb4"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_` 生效时，`CTA_Q` 最大为 `NUM_MMA_THREADS`。 [flashinfer@0cb2bc9b 第 205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L205)

## epilogue_bwd · `CollectiveEpilogueBwd`

<a id="gate-eece7f8da28eaa37"></a> `ArchTag::kMinComputeCapability` 最小为 `80`。 [flash-attention@6f644f9e 第 33 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L33)

<a id="gate-69e97c86515659f6"></a> `NumEpilogueThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 42 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L42)

<a id="gate-0acc8a78ad902554"></a> `SmemAlignmentdKV` 最小为 `128`。 [flash-attention@6f644f9e 第 83 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L83)

<a id="gate-09b95e61309a8f80"></a> `get<2>(TileShape_MNK{})` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L39)

## epilogue_bwd · `CollectiveEpilogueBwdGQA`

<a id="gate-88fe31f4f30d4735"></a> `ArchTag::kMinComputeCapability` 最小为 `80`。 [flash-attention@6f644f9e 第 332 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L332)

<a id="gate-6e667746799b9615"></a> `NumEpilogueThreads` 可被 `cutlass::NumThreadsPerWarp` 整除。 [flash-attention@6f644f9e 第 336 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L336)

## epilogue_bwd · `CollectiveEpilogueBwdGQA::store`

<a id="gate-8c6d8bf6a2263949"></a> 当 `条件分支 (Use_TMA)，前项的 else 分支` 生效时，`CUTE_STATIC_V(size(tdKrdK_atomic))` 必须等于 `CUTE_STATIC_V(size(tdKgdK_atomic))`。 [flash-attention@6f644f9e 第 509 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L509)

<a id="gate-f28f502deeddb336"></a> 当 `条件分支 (Use_TMA)，前项的 else 分支` 生效时，`CUTE_STATIC_V(size(tdVrdV_atomic))` 必须等于 `CUTE_STATIC_V(size(tdVgdV_atomic))`。 [flash-attention@6f644f9e 第 478 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L478)

## epilogue_fwd · `CollectiveEpilogueFwd`

<a id="gate-9fcaa0e678b1ed66"></a> `ArchTag::kMinComputeCapability` 最小为 `80`。 [flash-attention@6f644f9e 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L39)

<a id="gate-f41196754fce3a10"></a> 以下任选一项：（`ArchTag::kMinComputeCapability` 最小为 `90`）；（`CUTE_STATIC_V(size(ClusterShape{}))` 必须等于 `1`）。 [flash-attention@6f644f9e 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L40)

<a id="gate-04730ecd59790751"></a> `NumEpilogueThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 61 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L61)

<a id="gate-c261f8f19f160a52"></a> `cutlass::NumThreadsPerWarp` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 60 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L60)

<a id="gate-d43b0503703ebb1b"></a> `kBlockM % CUTE_STATIC_V(shape<0>(GmemLayoutAtom{}))` 必须等于 `0`。 [flash-attention@6f644f9e 第 64 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L64)

<a id="gate-435cafd0fed795ba"></a> `kHeadDimV` 可被 `kGmemElemsPerStore` 整除。 [flash-attention@6f644f9e 第 52 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L52)

<a id="gate-7b7d8230734fb9a2"></a> `Element 的字节数` 最大为 `2`。 [flash-attention@6f644f9e 第 41 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L41)

## epilogue_fwd · `CollectiveEpilogueFwd::store`

<a id="gate-f659985d79e2c32d"></a> `decltype(taccOcO 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 285 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L285)

<a id="gate-c2c1a48d539df303"></a> `decltype(taccOcO 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 286 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L286)

<a id="gate-f19e4e2b91a8b6b8"></a> `size(lse)` 必须等于 `size(taccOcO_row)`。 [flash-attention@6f644f9e 第 289 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L289)

## epilogue_fwd · `CollectiveEpilogueFwd::store_zero`

<a id="gate-b2e7dbf39f08db5d"></a> `kBlockM` 最大为 `NumEpilogueThreads`。 [flash-attention@6f644f9e 第 437 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L437)

## scatter_epilogue · `EpilogueGatherScatter`

<a id="gate-f7f0db3bf9897d2e"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L89)

<a id="gate-3e6ad1d5766db9c1"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L89)

<a id="gate-82fc2c91b719ac58"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L90)

<a id="gate-3e96cf3efe1f4e84"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L90)

## scatter_epilogue · `EpilogueGatherScatter::operator()`

<a id="gate-b5e10f4251bb942a"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L157)

<a id="gate-ba9088ba19b99e7c"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L157)

<a id="gate-7339c555a04c3486"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L156)

<a id="gate-512f8d5be8010d07"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L156)

<a id="gate-e6d2cc70a2033486"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L154)

<a id="gate-7a7a7a97a9b5ee05"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 154 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L154)

<a id="gate-2f3a5c067bad1413"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L155)

<a id="gate-b2fccb4a064dfa8d"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L155)

<a id="gate-b75e271dc1224c2b"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L187)

<a id="gate-ae6858e538fce0b5"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 187 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L187)

<a id="gate-6ce8b5d9fef3bf46"></a> `size(tCgC)` 必须等于 `size(tCgD)`。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L188)

<a id="gate-452113238e9e23f2"></a> `size(tCgC)` 必须等于 `size(tCgD)`。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L188)

<a id="gate-8012dbad8783886c"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cutlass@e8ecfad7 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L190)

<a id="gate-f992a0a29d6694a2"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cutlass@f3fde583 第 190 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L190)

[返回HOPPER epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-12878772f)
