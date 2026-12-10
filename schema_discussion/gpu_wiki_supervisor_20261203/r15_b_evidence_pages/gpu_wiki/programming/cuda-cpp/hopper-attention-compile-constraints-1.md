# HOPPER attention · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## 51_hopper_gett · `::main`

<a id="gate-364f893214ce119d"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(BatModeStridesA{})` 必须等于 `rank(BatModeStridesC{})`。 [cutlass@71275920 第 196 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/51_hopper_gett/51_hopper_gett.cu#L196)

<a id="gate-d3da5cbc32e28342"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(BatModeStridesB{})` 必须等于 `rank(BatModeStridesC{})`。 [cutlass@71275920 第 197 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/51_hopper_gett/51_hopper_gett.cu#L197)

<a id="gate-dce3db51fef4209b"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(ColModeStridesB{})` 必须等于 `rank(RowModeStridesC{})`。 [cutlass@71275920 第 194 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/51_hopper_gett/51_hopper_gett.cu#L194)

<a id="gate-cb3750b627a1101f"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(RedModeStridesA{})` 必须等于 `rank(RedModeStridesB{})`。 [cutlass@71275920 第 195 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/51_hopper_gett/51_hopper_gett.cu#L195)

<a id="gate-cb60268dbe85a158"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(RowModeStridesA{})` 必须等于 `rank(RowModeStridesC{})`。 [cutlass@71275920 第 193 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/51_hopper_gett/51_hopper_gett.cu#L193)

## 51_hopper_gett · `::make_stride_tuple`

<a id="gate-c825058edf03e7d3"></a> `Rank` 必须大于 `1`。 [cutlass@71275920 第 117 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/51_hopper_gett/51_hopper_gett.cu#L117)

## 52_hopper_gather_scatter_fusion · `ExampleRunner`

<a id="gate-cea39de188a6a3b5"></a> 以下任选一项：（同时满足：（`GatherModeM` 必须为真）；（`GatherModeN` 必须为假）；（`GatherModeK` 必须为假））；（同时满足：（`GatherModeM` 必须为假）；（`GatherModeN` 必须为真）；（`GatherModeK` 必须为假））；（同时满足：（`GatherModeM` 必须为假）；（`GatherModeN` 必须为假）；（`GatherModeK` 必须为真））。 [cutlass@71275920 第 245 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L245)

## attention_updater · `::apply_exp2`

<a id="gate-ffe19257d2bf152d"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`Layout0::rank` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L111)

<a id="gate-4e934ae6e7cfd830"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`Layout1::rank` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L112)

<a id="gate-e328c6f30d9a51b9"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`max 的 mode 0 长度` 必须等于 `tensor 的 mode 0 长度`。 [flashinfer@0cb2bc9b 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L113)

## attention_updater · `::quad_allreduce_`

<a id="gate-52ce9e8bcb72b94e"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`size(dst)` 必须等于 `size(src)`。 [flashinfer@0cb2bc9b 第 75 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L75)

## attention_updater · `::scale_apply_exp2`

<a id="gate-9af4247fc80affce"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`Layout0::rank` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 128 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L128)

<a id="gate-45eedc7bdc10aaa2"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`Layout1::rank` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L129)

<a id="gate-1844f8581743c474"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`max 的 mode 0 长度` 必须等于 `tensor 的 mode 0 长度`。 [flashinfer@0cb2bc9b 第 130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L130)

## attention_updater · `::thread_reduce_`

<a id="gate-91b667ac8e2a8ad2"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`Layout0::rank` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 59 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L59)

<a id="gate-cc0a212056f908d5"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`Layout1::rank` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L60)

<a id="gate-c77c3d208097b287"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`summary 的 mode 0 长度` 必须等于 `tensor 的 mode 0 长度`。 [flashinfer@0cb2bc9b 第 61 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L61)

## attention_updater · `Allreduce`

<a id="gate-78798abbe3aaa8a2"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，以下任选一项：（`THREADS` 必须等于 `32`）；（`THREADS` 必须等于 `16`）；（`THREADS` 必须等于 `8`）；（`THREADS` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 37 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L37)

## attention_updater · `OnlineSoftmax::finalize`

<a id="gate-9910cf0010e14064"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`decltype(scores 的 mode 0 长度)::value` 必须等于 `NUM_ROWS_PER_THREAD`。 [flashinfer@0cb2bc9b 第 225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L225)

## attention_updater · `OnlineSoftmax::rescale_o`

<a id="gate-e72124ba41b8c6c1"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`decltype(acc_o_rowcol 的 mode 0 长度)::value` 必须等于 `NUM_ROWS_PER_THREAD`。 [flashinfer@0cb2bc9b 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L245)

## attention_updater · `OnlineSoftmax::update`

<a id="gate-03d29b4d840b7e55"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_ATTENTION_UPDATER_CUH_` 生效时，`decltype(scores 的 mode 0 长度)::value` 必须等于 `NUM_ROWS_PER_THREAD`。 [flashinfer@0cb2bc9b 第 184 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L184)

## flash_bwd_postprocess_kernel · `FlashAttnBwdPostprocessConvertdQ`

<a id="gate-75bb174ae283f894"></a> 以下任选一项：（`IsSm90` 必须为假）；（`kNThreads` 可被 `cutlass::NumThreadsPerWarpGroup` 整除）。 [flash-attention@6f644f9e 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L39)

<a id="gate-c9b9595cb71bb706"></a> `ArchTag::kMinComputeCapability` 最小为 `75`。 [flash-attention@6f644f9e 第 31 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L31)

<a id="gate-8fe06bae1d805755"></a> 以下任选一项：（`IsSm90` 必须为真）；（`(kBlockM * kHeadDim) % (kNThreads * 4)` 必须等于 `0`）。 [flash-attention@6f644f9e 第 53 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L53)

<a id="gate-7e007d91fb3e6482"></a> `MaxThreadsPerBlock` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 89 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L89)

<a id="gate-fc7b611e8aa953ef"></a> `kHeadDim` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 87 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L87)

## flash_bwd_postprocess_kernel · `FlashAttnBwdPostprocessConvertdQ::operator()`

<a id="gate-415f94735b670861"></a> `size(taccdQrdQaccum)` 必须等于 `size(tdQsdQaccum)`。 [flash-attention@6f644f9e 第 209 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L209)

## flash_bwd_preprocess_kernel · `FlashAttnBwdPreprocess`

<a id="gate-24588686f61a7b39"></a> `(kBlockM * kHeadDim / kGmemElemsPerLoadAccum)` 可被 `MaxThreadsPerBlock` 整除。 [flash-attention@6f644f9e 第 55 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L55)

<a id="gate-088f9d0de19dc84b"></a> `MaxThreadsPerBlock` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 46 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L46)

<a id="gate-d8edf57eb45c8363"></a> `get<1>(TileShape_MK{})` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L39)

<a id="gate-07fe6290aa96d32b"></a> 以下任选一项：（同时满足：（`Element`、`cutlass::half_t` 必须满足“类型相同”）；（`ArchTag::kMinComputeCapability` 最小为 `75`））；（同时满足：（`Element`、`cutlass::bfloat16_t` 必须满足“类型相同”）；（`ArchTag::kMinComputeCapability` 最小为 `80`））；（同时满足：（`Element`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`ArchTag::kMinComputeCapability` 最小为 `89`））。 [flash-attention@6f644f9e 第 30 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L30)

## flash_bwd_preprocess_kernel · `FlashAttnBwdPreprocess::operator()`

<a id="gate-aba9bfb6ef7fdb9a"></a> `kBlockM` 最大为 `MaxThreadsPerBlock`。 [flash-attention@6f644f9e 第 166 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L166)

## flash_fwd_combine_kernel · `FlashAttnFwdCombine`

<a id="gate-c25a050a0c59966f"></a> `(kBlockM * kMaxSplits * AlignmentLSE)` 可被 `kNThreads` 整除。 [flash-attention@6f644f9e 第 90 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L90)

<a id="gate-3fa16b621f9aabf0"></a> `AlignmentLSE` 最小为 `1`。 [flash-attention@6f644f9e 第 35 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L35)

<a id="gate-d04d2485261ebcb5"></a> `ArchTag::kMinComputeCapability` 最小为 `75`。 [flash-attention@6f644f9e 第 38 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L38)

<a id="gate-85a8ca0247d4e304"></a> `MaxThreadsPerBlock` 可被 `kBlockMSmem` 整除。 [flash-attention@6f644f9e 第 110 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L110)

<a id="gate-fa065b4262a197b1"></a> `MaxThreadsPerBlock` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L51)

<a id="gate-c193cf6c9ebb2b05"></a> `MaxThreadsPerBlock` 可被 `kGmemThreadsPerRowLSE` 整除。 [flash-attention@6f644f9e 第 75 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L75)

<a id="gate-b848d008c7676727"></a> `cutlass::NumThreadsPerWarp` 可被 `kSmemThreadsPerColLSEt` 整除。 [flash-attention@6f644f9e 第 112 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L112)

<a id="gate-efffb94ceb33beb3"></a> `kBlockK` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 48 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L48)

<a id="gate-877c126d51cf94b9"></a> `kBlockM` 可被 `8` 整除。 [flash-attention@6f644f9e 第 72 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L72)

<a id="gate-981df0a282917c23"></a> `kBlockM % CUTE_STATIC_V(shape<0>(GmemLayoutAtom{}))` 必须等于 `0`。 [flash-attention@6f644f9e 第 59 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L59)

<a id="gate-62b59a0b93f0f7f3"></a> `kBlockM` 可被 `kGmemElemsPerLoadLSE` 整除。 [flash-attention@6f644f9e 第 71 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L71)

<a id="gate-1b07f66f307cfdda"></a> `kMaxSplits % CUTE_STATIC_V(shape<0>(GmemLayoutAtomLSE{}))` 必须等于 `0`。 [flash-attention@6f644f9e 第 78 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L78)

## flash_fwd_combine_kernel · `FlashAttnFwdCombine::operator()`

<a id="gate-011cd1af51059b3b"></a> `CUTE_STATIC_V(ts2rrLSE 的 mode 0 长度)` 必须等于 `1`。 [flash-attention@6f644f9e 第 350 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L350)

## flash_fwd_combine_launch_template · `::run_mha_fwd_combine_`

<a id="gate-284553086d1dae5a"></a> `kBlockK` 可被 `32` 整除。 [flash-attention@6f644f9e 第 59 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L59)

## flash_fwd_launch_template · `::run_mha_fwd_`

<a id="gate-25b262c601bb1ed8"></a> 以下任选一项：（`T 的字节数` 必须等于 `2`）；（`T 的字节数` 必须等于 `1`）。 [flash-attention@6f644f9e 第 203 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L203)

## flash_prepare_scheduler · `::prepare_varlen_num_blocks_kernel`

<a id="gate-553e06ed5e803ca8"></a> `BLOCK_DIM_X * ITEMS_PER_THREAD` 必须等于 `NumWarps * 32`。 [flash-attention@6f644f9e 第 64 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_prepare_scheduler.cu#L64)

## kernel_traits · `AttentionKernelTraits`

<a id="gate-aebc211d865721a1"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_KERNEL_TRAITS_CUH_` 生效时，`CTA_Q` 可被 `64` 整除。 [flashinfer@0cb2bc9b 第 55 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L55)

<a id="gate-7857be5cab9ff40c"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_KERNEL_TRAITS_CUH_` 生效时，`HEAD_DIM_QK` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 59 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L59)

<a id="gate-6cfaeb5c3b7a5263"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_KERNEL_TRAITS_CUH_` 生效时，`HEAD_DIM_VO` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L60)

## kernel_traits · `FP8AttentionKernelTraits`

<a id="gate-36276509810fcd18"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_` 生效时，`CTA_Q` 可被 `64` 整除。 [flashinfer@0cb2bc9b 第 179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L179)

<a id="gate-c0ff6d4861c9610e"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_` 生效时，`HEAD_DIM` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L182)

## kernel_traits · `SmemTransposeFP8_64x64`

<a id="gate-8bd0006f0ee7b7b6"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_` 生效时，`cutlass::sizeof_bits_v<Element>` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L102)

## kernel_traits · `TranposeTraits_64x64`

<a id="gate-42361a8d319a4f4d"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_` 生效时，`cutlass::sizeof_bits_v<TransElement>` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 57 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L57)

## mask · `Mask::apply`

<a id="gate-36f512628807dc84"></a> 当 `条件分支 (!Causal_mask && !Local_mask)，前项的 else 分支，条件分支 (!SwapAB)` 生效时，以下任选一项：（`PackGQA` 必须为假）；（`CUTE_STATIC_V(tSrS_rowcol 的 mode 0 长度)` 最大为 `kMmaThreadsPerRow`）。 [flash-attention@6f644f9e 第 82 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mask.h#L82)

<a id="gate-663a5a6fd8fe9216"></a> `Layout::rank` 必须等于 `3`。 [flash-attention@6f644f9e 第 49 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mask.h#L49)

<a id="gate-23832d8efda7c04b"></a> 当 `条件分支 (!Causal_mask && !Local_mask)，前项的 else 分支，条件分支 (!SwapAB)` 生效时，`cutlass::NumThreadsPerWarp` 可被 `kMmaThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 81 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mask.h#L81)

## mla_hopper · `::repack_fp8_kv_to_bf16`

<a id="gate-cf1c494d73900e5a"></a> 当 `编译分支 FLASHINFER_MLA_HOPPER_CUH_` 生效时，`DTypeKV`、`__nv_fp8_e4m3` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 354 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L354)

## mla_hopper · `HopperKernelTraits`

<a id="gate-0ccb8261b5194e55"></a> 当 `编译分支 FLASHINFER_MLA_HOPPER_CUH_` 生效时，以下任选一项：（`USE_KV_REPACK` 必须为假）；（`HEAD_DIM_CKV_` 必须等于 `512`）。 [flashinfer@0cb2bc9b 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L140)

<a id="gate-256c65526be5c39c"></a> 当 `编译分支 FLASHINFER_MLA_HOPPER_CUH_` 生效时，以下任选一项：（`USE_KV_REPACK` 必须为假）；（`HEAD_DIM_KPE_` 必须等于 `64`）。 [flashinfer@0cb2bc9b 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L142)

## named_barrier · `::get_next_consumer_warp_group_idx`

<a id="gate-83ea85545e2634e2"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_NAMED_BARRIERS_CUH_` 生效时，以下任选一项：（`num_consumer_warp_groups` 必须等于 `2`）；（`num_consumer_warp_groups` 必须等于 `3`）。 [flashinfer@0cb2bc9b 第 35 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/named_barrier.cuh#L35)

## named_barrier · `::get_prev_consumer_warp_group_idx`

<a id="gate-e8233b2ed8871f6d"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_NAMED_BARRIERS_CUH_` 生效时，以下任选一项：（`num_consumer_warp_groups` 必须等于 `2`）；（`num_consumer_warp_groups` 必须等于 `3`）。 [flashinfer@0cb2bc9b 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/named_barrier.cuh#L49)

## named_barrier · `WarpScheduler::barrier_arrive`

<a id="gate-8b0ffd22e3f3636c"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_NAMED_BARRIERS_CUH_` 生效时，以下任选一项：（`NUM_MMA_THREADS` 必须等于 `2 * cutlass::NumThreadsPerWarpGroup`）；（`NUM_MMA_THREADS` 必须等于 `3 * cutlass::NumThreadsPerWarpGroup`）。 [flashinfer@0cb2bc9b 第 75 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/named_barrier.cuh#L75)

## named_barrier · `WarpScheduler::mma_init`

<a id="gate-6962deec5f6225f2"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_NAMED_BARRIERS_CUH_` 生效时，以下任选一项：（`NUM_MMA_THREADS` 必须等于 `2 * cutlass::NumThreadsPerWarpGroup`）；（`NUM_MMA_THREADS` 必须等于 `3 * cutlass::NumThreadsPerWarpGroup`）。 [flashinfer@0cb2bc9b 第 95 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/named_barrier.cuh#L95)

## pack_gqa · `PackGQAManager`

<a id="gate-8ea64a2fb7b8b0a6"></a> `NumThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 29 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L29)

<a id="gate-4775fb9bc374cebd"></a> `cutlass::NumThreadsPerWarp` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 32 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L32)

<a id="gate-55e1d274a7dd312d"></a> `kHeadDim` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 22 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L22)

## pack_gqa · `PackGQAManager::store_LSE`

<a id="gate-8490c46119532a99"></a> `CUTE_STATIC_V(size(tLSErLSE))` 最大为 `kMmaThreadsPerRow`。 [flash-attention@6f644f9e 第 143 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L143)

<a id="gate-3de6c58f0837fa24"></a> `CUTE_STATIC_V(size(tPrLSEPtr))` 必须等于 `1`。 [flash-attention@6f644f9e 第 147 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L147)

<a id="gate-4ca88100d073ea21"></a> `CUTE_STATIC_V(size(taccOcO_row))` 最大为 `kMmaThreadsPerRow`。 [flash-attention@6f644f9e 第 144 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L144)

<a id="gate-30782d53d6f9545e"></a> `cutlass::NumThreadsPerWarp` 可被 `kMmaThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 142 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L142)

<a id="gate-ba8605033250abce"></a> `size(tLSErLSE)` 必须等于 `size(taccOcO_row)`。 [flash-attention@6f644f9e 第 138 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L138)

## pack_gqa · `PackGQAManager::store_O_direct`

<a id="gate-b428d920df4c4a70"></a> `CUTE_STATIC_V(size(tPrOPtr))` 必须等于 `1`。 [flash-attention@6f644f9e 第 232 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L232)

<a id="gate-b888d3fef84a3b13"></a> `CUTE_STATIC_V(size(taccOcO_row))` 最大为 `kMmaThreadsPerRow`。 [flash-attention@6f644f9e 第 226 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L226)

<a id="gate-0268f5fccd7757f6"></a> `cutlass::NumThreadsPerWarp` 可被 `kMmaThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 225 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L225)

## paged_kv · `PagedKVManager`

<a id="gate-7467d645a0d5ea1c"></a> `CUTE_STATIC_V(size<1>(TensortKcK{}))` 必须等于 `CUTE_STATIC_V(size<1>(TensortVcV{}))`。 [flash-attention@6f644f9e 第 74 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L74)

<a id="gate-5fe25e2ffc418f6f"></a> `NumThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L39)

<a id="gate-07331bda6d69d8a7"></a> `cutlass::NumThreadsPerWarp` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 42 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L42)

<a id="gate-9e7183bec3c7297e"></a> `kHeadDimGCD` 可被 `LoadsPerRow_LB` 整除。 [flash-attention@6f644f9e 第 35 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L35)

<a id="gate-58e81184abd5456c"></a> `kHeadDimGCD` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 31 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L31)

## rotary · `::apply_K_contiguous`

<a id="gate-2bc529af272cbe84"></a> 当 `条件分支 (PagedKVNonTMA)` 生效时，`decltype(size(tPrKPtr))::value` 必须等于 `ceil_div(tKcK 的 mode 1 长度, kGmemThreadsPerRow)`。 [flash-attention@6f644f9e 第 443 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L443)

<a id="gate-184a4e95a90951ea"></a> `decltype(tRrCosCont 的 mode 0 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 441 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L441)

<a id="gate-c71332ce708e97ed"></a> `tKcK 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 432 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L432)

<a id="gate-5736a13b2afa96c5"></a> `tRrCosCont 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 433 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L433)

<a id="gate-e05afc5c36f8948b"></a> `tRrSinCont 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 434 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L434)

<a id="gate-97c42df17b85838c"></a> `tKcK 的 mode 0 长度` 必须等于 `tRrCosCont 的 mode 0 长度`。 [flash-attention@6f644f9e 第 440 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L440)

<a id="gate-8e170adc5a199652"></a> `tRrCosCont 的 mode 0 长度` 必须等于 `tRrSinCont 的 mode 0 长度`。 [flash-attention@6f644f9e 第 439 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L439)

<a id="gate-9c0c5d0944080616"></a> `tKcK 的 mode 1 长度` 必须等于 `tRrCosCont 的 mode 1 长度`。 [flash-attention@6f644f9e 第 435 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L435)

<a id="gate-5af32bbb84f4dbe4"></a> `tKcK 的 mode 1 长度` 必须等于 `tRrSinCont 的 mode 1 长度`。 [flash-attention@6f644f9e 第 437 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L437)

<a id="gate-b0d69ec78203054b"></a> `tKcK 的 mode 2 长度` 必须等于 `tRrCosCont 的 mode 2 长度`。 [flash-attention@6f644f9e 第 436 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L436)

<a id="gate-ad94537ea59d4ef2"></a> `tKcK 的 mode 2 长度` 必须等于 `tRrSinCont 的 mode 2 长度`。 [flash-attention@6f644f9e 第 438 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L438)

## rotary · `::apply_K_interleaved`

<a id="gate-77ff9c010965e9f3"></a> 当 `条件分支 (PagedKVNonTMA)` 生效时，`decltype(size(tPrKPtr))::value` 必须等于 `ceil_div(tKcK 的 mode 1 长度, kGmemThreadsPerRow)`。 [flash-attention@6f644f9e 第 381 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L381)

<a id="gate-6d5e5dbef44b51cc"></a> `decltype(tKsK 的 mode 0 长度)::value` 必须等于 `decltype(tRrCos 的 mode 0 长度)::value * 2`。 [flash-attention@6f644f9e 第 378 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L378)

<a id="gate-af52f49dc676978f"></a> `decltype(tRrCos 的 mode 0 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 379 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L379)

<a id="gate-0f939bd30e1a9295"></a> `tKsK 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 370 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L370)

<a id="gate-e67622f2946d6889"></a> `tRrCos 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 371 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L371)

<a id="gate-747dc55a6637de80"></a> `tRrSin 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 372 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L372)

<a id="gate-f9c65569c626e89a"></a> `tRrCos 的 mode 0 长度` 必须等于 `tRrSin 的 mode 0 长度`。 [flash-attention@6f644f9e 第 377 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L377)

<a id="gate-7ce598f2c272c180"></a> `tKsK 的 mode 1 长度` 必须等于 `tRrCos 的 mode 1 长度`。 [flash-attention@6f644f9e 第 373 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L373)

<a id="gate-4b993f445aa04787"></a> `tKsK 的 mode 1 长度` 必须等于 `tRrSin 的 mode 1 长度`。 [flash-attention@6f644f9e 第 375 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L375)

<a id="gate-3a5e955ef3cb65dc"></a> `tKsK 的 mode 2 长度` 必须等于 `tRrCos 的 mode 2 长度`。 [flash-attention@6f644f9e 第 374 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L374)

<a id="gate-2144d8193aed51da"></a> `tKsK 的 mode 2 长度` 必须等于 `tRrSin 的 mode 2 长度`。 [flash-attention@6f644f9e 第 376 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L376)

## rotary · `::apply_Q_contiguous`

<a id="gate-94bad58440805160"></a> `decltype(tRrCosCont 的 mode 0 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 328 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L328)

<a id="gate-a7394c343a8ea3ca"></a> `tQcQ 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 319 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L319)

<a id="gate-15387f254febfa15"></a> `tRrCosCont 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 320 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L320)

<a id="gate-6e8c8a6d69caa716"></a> `tRrSinCont 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 321 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L321)

<a id="gate-90d5716b801b2b69"></a> `tQcQ 的 mode 0 长度` 必须等于 `tRrCosCont 的 mode 0 长度`。 [flash-attention@6f644f9e 第 327 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L327)

<a id="gate-45439290148e4a47"></a> `tRrCosCont 的 mode 0 长度` 必须等于 `tRrSinCont 的 mode 0 长度`。 [flash-attention@6f644f9e 第 326 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L326)

<a id="gate-904483f4add85675"></a> `tQcQ 的 mode 1 长度` 必须等于 `tRrCosCont 的 mode 1 长度`。 [flash-attention@6f644f9e 第 322 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L322)

[返回HOPPER attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-12878772f)
