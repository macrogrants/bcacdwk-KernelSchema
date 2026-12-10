# PORTABLE · 内核配置如何取值（21）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-961a866f69a48"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_`。warp 数 `NUM_WARPS_KV_D` 取 `get_num_warps_kv(CTA_TILE_Q_D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L213)

<a id="rule-0289bbacbc6da"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_`。warp 数 `NUM_WARPS_KV_P` 取 `get_num_warps_kv(CTA_TILE_Q_P)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L195)

<a id="rule-ba677c1cb03fc"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_`。warp 数 `NUM_WARPS_Q_D` 取 `get_num_warps_q(CTA_TILE_Q_D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L212)

<a id="rule-372c3b3f5b346"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_`。warp 数 `NUM_WARPS_Q_P` 取 `get_num_warps_q(CTA_TILE_Q_P)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L194)

<a id="rule-24c9f987ff3a3"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_`。线程布局 `max_smem_per_threadblock` 取 `max_smem_per_sm / num_ctas_per_sm`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L224)

<a id="rule-fa7028f11b779"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_，条件分支 (KTraits_P::IsInvalid())，前项的 else 分支，条件分支 (KTraits_D::IsInvalid())，前项的 else 分支`。线程数 `num_threads_p` 取 `(NUM_WARPS_Q_P * NUM_WARPS_KV_P) * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L287)

<a id="rule-d5987ee13804f"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_D_QK` 取 `HEAD_DIM_QK / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L655)

<a id="rule-31e6b4f11f7b7"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_D_VO` 取 `HEAD_DIM_VO / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L656)

<a id="rule-2f917dae8b189"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_KV_1` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L654)

<a id="rule-b74fd847f00e7"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_KV_2` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L663)

<a id="rule-2e9f3990dbda7"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_Q_1` 取 `get_num_mma_q(CTA_TILE_Q_1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L653)

<a id="rule-2fe9ab3a5793f"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_Q_2` 取 `get_num_mma_q(CTA_TILE_Q_2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L662)

<a id="rule-7600cd254ea0f"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `NUM_WARPS_KV_1` 取 `get_num_warps_kv(CTA_TILE_Q_1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L652)

<a id="rule-ea868b17f4280"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `NUM_WARPS_KV_2` 取 `get_num_warps_kv(CTA_TILE_Q_2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L661)

<a id="rule-e5c96f2f438a7"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `NUM_WARPS_Q_1` 取 `get_num_warps_q(CTA_TILE_Q_1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L651)

<a id="rule-88b04b6ca68bd"></a> `::BatchPagedAttentionPersistent`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `NUM_WARPS_Q_2` 取 `get_num_warps_q(CTA_TILE_Q_2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L660)

<a id="rule-5b27ab5173abb"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_D_QK` 取 `KTraits::NUM_MMA_D_QK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2863)

<a id="rule-6c6b83d763a6f"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_D_VO` 取 `KTraits::NUM_MMA_D_VO`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2864)

<a id="rule-a703820fec2e3"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2862)

<a id="rule-37968bf5d4398"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_Q` 取 `KTraits::NUM_MMA_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2861)

<a id="rule-441ce5945a769"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2876)

<a id="rule-04956ba6c91ae"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。tile 配置 `CTA_TILE_Q` 取 `KTraits::CTA_TILE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2875)

<a id="rule-484e3a292013c"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。warp 数 `NUM_WARPS_KV` 取 `KTraits::NUM_WARPS_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2872)

<a id="rule-0e150d73f03cb"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。warp 数 `NUM_WARPS_Q` 取 `KTraits::NUM_WARPS_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2871)

<a id="rule-9660db05b194e"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。坐标布局 `KV_THR_LAYOUT_COL` 取 `KTraits::KV_THR_LAYOUT_COL`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2878)

<a id="rule-76f07e6c8f584"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。坐标布局 `KV_THR_LAYOUT_ROW` 取 `KTraits::KV_THR_LAYOUT_ROW`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2877)

<a id="rule-b11a12aebcdf0"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_K` 取 `KTraits::UPCAST_STRIDE_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2868)

<a id="rule-9725f1becb3d7"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_O` 取 `KTraits::UPCAST_STRIDE_O`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2870)

<a id="rule-a13bed6347c4e"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_Q` 取 `KTraits::UPCAST_STRIDE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2867)

<a id="rule-eb85849222a29"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_V` 取 `KTraits::UPCAST_STRIDE_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2869)

<a id="rule-799b94cf102e8"></a> `::BatchPrefillWithPagedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_D_QK` 取 `HEAD_DIM_QK / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3631)

<a id="rule-2c0c799e41092"></a> `::BatchPrefillWithPagedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_D_VO` 取 `HEAD_DIM_VO / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3632)

<a id="rule-fde8c1b0dec21"></a> `::BatchPrefillWithPagedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_Q` 取 `kBf16VOSplit ? 1 : get_num_mma_q(CTA_TILE_Q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3618)

<a id="rule-45f6b64c1d6e6"></a> `::BatchPrefillWithPagedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。warp 数 `NUM_WARPS_KV` 取 `kBf16VOSplit ? 2 : get_num_warps_kv(CTA_TILE_Q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3620)

<a id="rule-a18e1b4a86fa8"></a> `::BatchPrefillWithPagedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。warp 数 `NUM_WARPS_Q` 取 `kBf16VOSplit ? 2 : get_num_warps_q(CTA_TILE_Q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3619)

<a id="rule-c1239a6715c64"></a> `::BatchPrefillWithRaggedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_D_QK` 取 `HEAD_DIM_QK / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3446)

<a id="rule-345a842864943"></a> `::BatchPrefillWithRaggedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_D_VO` 取 `HEAD_DIM_VO / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3447)

<a id="rule-612f1c9ecf92f"></a> `::BatchPrefillWithRaggedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_Q` 取 `kBf16VOSplit ? 1 : get_num_mma_q(CTA_TILE_Q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3434)

<a id="rule-414dcd0e9d693"></a> `::BatchPrefillWithRaggedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。warp 数 `NUM_WARPS_KV` 取 `kBf16VOSplit ? 2 : get_num_warps_kv(CTA_TILE_Q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3436)

<a id="rule-d34680893d0e9"></a> `::BatchPrefillWithRaggedKVCacheDispatched`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。warp 数 `NUM_WARPS_Q` 取 `kBf16VOSplit ? 2 : get_num_warps_q(CTA_TILE_Q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3435)

<a id="rule-65b8f8fbaed16"></a> `::ConcatMLAK`。分支 `编译分支 FLASHINFER_CONCAT_MLA_CUH_`。warp 数 `num_warps_per_block` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/concat_mla.cuh#L240)

<a id="rule-133cc70d2c413"></a> `::ConcatMLAK`。分支 `编译分支 FLASHINFER_CONCAT_MLA_CUH_`。块配置 `block_size` 取 `num_warps_per_block * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/concat_mla.cuh#L242)

<a id="rule-f213789644495"></a> `::ConcatMLAKKernel`。分支 `编译分支 FLASHINFER_CONCAT_MLA_CUH_`。warp 配置 `flat_warp_id` 取 `(blockIdx.x * blockDim.x + threadIdx.x) / 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/concat_mla.cuh#L152)

<a id="rule-e6c9788479f83"></a> `::ConcatMLAKKernel`。分支 `编译分支 FLASHINFER_CONCAT_MLA_CUH_`。步幅 `nope_dst_stride_v` 取 `(k_stride_1 >> 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/concat_mla.cuh#L181)

<a id="rule-215b0be27a1b9"></a> `::ConcatMLAKKernel`。分支 `编译分支 FLASHINFER_CONCAT_MLA_CUH_`。步幅 `nope_src_stride_v` 取 `(k_nope_stride_1 >> 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/concat_mla.cuh#L180)

<a id="rule-a6f4c51355103"></a> `::ConcatMLAKKernel`。分支 `编译分支 FLASHINFER_CONCAT_MLA_CUH_`。步幅 `rope_dst_stride_v` 取 `(k_stride_1 >> 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/concat_mla.cuh#L182)

<a id="rule-136d576919f50"></a> `::ConsumeRange`。tile 配置 `tile_idx` 取 `blockIdx.x`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L554)

<a id="rule-d15ec2ef5f4bc"></a> `::DeterministicContiguousCollect`。分支 `编译分支 FLASHINFER_TOPK_CUH_`。线程布局 `ITEMS_PER_THREAD` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L311)

<a id="rule-e6b8ca5206f77"></a> `::DeterministicDeviceReduceKernel`。线程布局 `items_per_thread` 取 `reduce_policy_t::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_reduce.cuh#L328)

<a id="rule-4c26e2e3ee39f"></a> `::DeterministicDeviceReduceKernel`。线程数 `block_threads` 取 `reduce_policy_t::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_reduce.cuh#L329)

<a id="rule-612e5fac765a9"></a> `::DeterministicDeviceReduceSingleTileKernel`。线程数 `block_threads` 取 `single_tile_policy_t::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_reduce.cuh#L461)

<a id="rule-7ae77338ffd27"></a> `::DeviceAdjacentDifferenceInitKernel`。tile 配置 `tile_idx` 取 `static_cast<int>(blockIdx.x * blockDim.x + threadIdx.x)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_adjacent_difference.cuh#L38)

<a id="rule-25065f3811d44"></a> `::DeviceFixedSizeSegmentedReduceKernel`。tile 配置 `medium_items_per_tile` 取 `ActivePolicyT::MediumReducePolicy::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_reduce.cuh#L230)

<a id="rule-1b72f41efa299"></a> `::DeviceFixedSizeSegmentedReduceKernel`。tile 配置 `small_items_per_tile` 取 `ActivePolicyT::SmallReducePolicy::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_reduce.cuh#L234)

<a id="rule-632d837a0e91e"></a> `::DeviceFixedSizeSegmentedReduceKernel`。块配置 `segments_per_medium_block` 取 `ActivePolicyT::MediumReducePolicy::SEGMENTS_PER_BLOCK`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_reduce.cuh#L228)

<a id="rule-2da5ab2eb080f"></a> `::DeviceFixedSizeSegmentedReduceKernel`。块配置 `segments_per_small_block` 取 `ActivePolicyT::SmallReducePolicy::SEGMENTS_PER_BLOCK`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_reduce.cuh#L232)

<a id="rule-957533b12455e"></a> `::DeviceFixedSizeSegmentedReduceKernel`。线程数 `medium_threads_per_warp` 取 `ActivePolicyT::MediumReducePolicy::WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_reduce.cuh#L229)

<a id="rule-05d178d949496"></a> `::DeviceFixedSizeSegmentedReduceKernel`。线程数 `small_threads_per_warp` 取 `ActivePolicyT::SmallReducePolicy::WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_reduce.cuh#L233)

<a id="rule-0469628374ad7"></a> `::DeviceFixedSizeSegmentedReduceKernel`。分支 `条件分支 (segment_size <= small_items_per_tile)`。块配置 `sid_within_block` 取 `tid / small_threads_per_warp`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_reduce.cuh#L249)

<a id="rule-a48df8e716b17"></a> `::DeviceFixedSizeSegmentedReduceKernel`。分支 `条件分支 (segment_size <= small_items_per_tile)，前项的 else 分支，条件分支 (segment_size <= medium_items_per_tile)`。块配置 `sid_within_block` 取 `tid / medium_threads_per_warp`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_reduce.cuh#L279)

<a id="rule-c999174e3d984"></a> `::DeviceRadixSortExclusiveSumKernel`。线程布局 `BINS_PER_THREAD` 取 `(RADIX_DIGITS + BLOCK_THREADS - 1) / BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_radix_sort.cuh#L545)

<a id="rule-a9dd0fd170fd3"></a> `::DeviceRadixSortExclusiveSumKernel`。线程数 `BLOCK_THREADS` 取 `policy.block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_radix_sort.cuh#L544)

<a id="rule-7d6fc365f0c3a"></a> `::DeviceRadixSortSingleTileKernel`。线程布局 `ITEMS_PER_THREAD` 取 `policy.single_tile.items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_radix_sort.cuh#L350)

<a id="rule-c6bc156c787f0"></a> `::DeviceRadixSortSingleTileKernel`。线程数 `BLOCK_THREADS` 取 `policy.single_tile.block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_radix_sort.cuh#L349)

<a id="rule-4936e90bff810"></a> `::DeviceSegmentedRadixSortKernel`。线程布局 `BINS_TRACKED_PER_THREAD` 取 `BlockDownsweepT::BINS_TRACKED_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_radix_sort.cuh#L135)

<a id="rule-c15e24b4e4280"></a> `::DeviceSegmentedRadixSortKernel`。线程数 `BLOCK_THREADS` 取 `SegmentedPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_radix_sort.cuh#L120)

<a id="rule-ea6caa64f315b"></a> `::DeviceSegmentedSortFallbackKernel`。尺寸 `cacheable_tile_size` 取 `LargeSegmentPolicyT::BLOCK_THREADS * LargeSegmentPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L174)

<a id="rule-32855108cfbd6"></a> `::DeviceSegmentedSortKernelLarge`。尺寸 `small_tile_size` 取 `LargeSegmentPolicyT::BLOCK_THREADS * LargeSegmentPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L442)

<a id="rule-0c6f1aa37dafc"></a> `::DeviceSegmentedSortKernelSmall`。块配置 `segments_per_medium_block` 取 `static_cast<local_segment_index_t>(MediumPolicyT::SEGMENTS_PER_BLOCK)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L337)

<a id="rule-3e57dd81a3494"></a> `::DeviceSegmentedSortKernelSmall`。块配置 `segments_per_small_block` 取 `static_cast<local_segment_index_t>(SmallPolicyT::SEGMENTS_PER_BLOCK)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L339)

<a id="rule-ae1141af096be"></a> `::DeviceSegmentedSortKernelSmall`。线程数 `threads_per_medium_segment` 取 `static_cast<local_segment_index_t>(MediumPolicyT::WARP_THREADS)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L328)

<a id="rule-50843a63eda73"></a> `::DeviceSegmentedSortKernelSmall`。线程数 `threads_per_small_segment` 取 `static_cast<local_segment_index_t>(SmallPolicyT::WARP_THREADS)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L329)

<a id="rule-0132b630a6d35"></a> `::FilteredTopKUnifiedKernel`。分支 `编译分支 FLASHINFER_TOPK_CUH_`。块配置 `BLOCK_SIZE` 取 `FILTERED_TOPK_BLOCK_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L2340)

<a id="rule-4c4bb65caf7a6"></a> `::FlagT`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_adjacent_difference.cuh#L105)

<a id="rule-3d4814a58d910"></a> `::FlagT`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_discontinuity.cuh#L107)

<a id="rule-b82ec95c9aa8c"></a> `::FusedAddRMSNormKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_`。warp 大小 `warp_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L393)

<a id="rule-aa8988165f527"></a> `::FusedAddRMSNormQuantKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_`。warp 大小 `warp_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L525)

<a id="rule-45f82f840002a"></a> `::G2S_warp_group_device_function`。流水模式 `STAGES_PER_PIPELINE` 取 `NUM_OF_STAGES / NUM_PIPELINES`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1080)

<a id="rule-fe25a73efc6cb"></a> `::G2S_warp_group_device_function`。分支 `条件分支 (cuda::ptx::elect_sync(~0))，条件分支 (node_id != node_rank)`。warp 数 `N2N_WARPS` 取 `(NUM_LSA_TEAMS == 1) ? 1 : HYBRIDEP_DISPATCH_N2N_WARPS`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1115)

<a id="rule-d8242db9a7dd7"></a> `::GemmOperationProfiler::initialize_configuration`。分支 `条件分支 (is_mixed_input)`。缩放项 `scale_k` 取 `(problem_.k + options_g - 1) / options_g`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/profiler/src/gemm_operation_profiler.cu#L526)

<a id="rule-c631612fcf34c"></a> `::GemmOperationProfiler::initialize_configuration`。分支 `条件分支 (is_sm90_mixed_dtype_operation)`。缩放项 `scale_k` 取 `(problem_.k + options_g - 1) / options_g`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/gemm_operation_profiler.cu#L578)

<a id="rule-6356ffd18afb0"></a> `::GemmOperationProfiler::initialize_configuration`。分支 `条件分支 (is_sm90_mixed_dtype_operation)`。缩放项 `scale_k` 取 `(problem_.k + options_g - 1) / options_g`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/gemm_operation_profiler.cu#L578)

<a id="rule-ae9fa8f6daa5c"></a> `::GemmOperationProfiler::initialize_configuration`。分支 `条件分支 (is_sm90_mixed_dtype_operation)`。缩放项 `scale_k` 取 `(problem_.k + options_g - 1) / options_g`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/profiler/src/gemm_operation_profiler.cu#L578)

<a id="rule-df3611dc27fe4"></a> `::Gett`。块配置 `kBlockM` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L496)

<a id="rule-ae30240e43868"></a> `::Gett`。块配置 `kBlockM` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L496)

<a id="rule-61934480832fb"></a> `::Gett`。块配置 `kBlockM` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L496)

<a id="rule-a4f187d81054f"></a> `::Gett`。块配置 `kBlockN` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L497)

<a id="rule-cccb3e3db6a94"></a> `::Gett`。块配置 `kBlockN` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L497)

<a id="rule-7d7f2e9a2e125"></a> `::Gett`。块配置 `kBlockN` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L497)

<a id="rule-5fb1de0b49cd3"></a> `::MLAPlan`。分支 `编译分支 FLASHINFER_ATTENTION_SCHEDULER_CUH_`。tile 配置 `cta_tile_q` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L1480)

<a id="rule-fb997dbbb04e7"></a> `::MLAPlan`。分支 `编译分支 FLASHINFER_ATTENTION_SCHEDULER_CUH_`。数据类型 `sizeof_dtype_o` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L1699)

<a id="rule-980bf3a41407d"></a> `::MergeStates`。分支 `编译分支 FLASHINFER_CASCADE_CUH_，条件分支 (num_index_sets >= seq_len)`。流水级数 `num_smem_stages` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L649)

<a id="rule-46b52fe427eb0"></a> `::MergeStates`。分支 `编译分支 FLASHINFER_CASCADE_CUH_，条件分支 (num_index_sets >= seq_len)`。线程数 `num_threads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L645)

<a id="rule-f8466613ed58e"></a> `::MultiBlockBatchMemcpyKernel`。线程布局 `ITEMS_PER_THREAD` 取 `ActivePolicyT::BYTES_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L105)

<a id="rule-d883ee7deb79b"></a> `::MultiBlockBatchMemcpyKernel`。线程数 `BLOCK_THREADS` 取 `ActivePolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L104)

<a id="rule-321f1d7c03dff"></a> `::N2N_warp_group_device_function`。warp 数 `N2N_WARPS` 取 `INTER_NODE_GROUP::size() / 32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L943)

<a id="rule-a594d06d35363"></a> `::OnlineSoftmaxFusedKernel`。分支 `编译分支 FLASHINFER_SAMPLING_CUH_，条件分支 (CACHE_INPUT)`。对齐要求 `vec_alignment` 取 `alignof(vec_t<DType, VEC_SIZE>)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L305)

<a id="rule-51b552deeb168"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。MMA 组织 `NUM_MMA_D_QK` 取 `HEAD_DIM_QK / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L206)

<a id="rule-40bec41ee2918"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。MMA 组织 `NUM_MMA_D_VO` 取 `HEAD_DIM_VO / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L207)

<a id="rule-f6be0063b5aef"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。MMA 组织 `NUM_MMA_Q_D` 取 `get_num_mma_q(CTA_TILE_Q_D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L235)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
