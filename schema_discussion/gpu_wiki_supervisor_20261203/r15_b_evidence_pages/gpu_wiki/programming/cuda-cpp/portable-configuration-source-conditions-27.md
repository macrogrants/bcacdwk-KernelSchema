# PORTABLE · 内核配置如何取值（27）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-49604249b54f1"></a> `::combine_attn_seqk_parallel`。块配置 `kBlockN` 取 `kNThreads / kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1222)

<a id="rule-70bab2a75a8a4"></a> `::combine_attn_seqk_parallel`。线程布局 `kNLsePerThread` 取 `(kMaxSplits * kBlockM + kNThreads - 1) / kNThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1152)

<a id="rule-18f89afdef78e"></a> `::combine_attn_seqk_parallel`。线程数 `kNThreads` 取 `Kernel_traits::kNThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1117)

<a id="rule-f60d955304e10"></a> `::combine_token`。数据类型 `kDtypePerInt4` 取 `sizeof(int4) / sizeof(dtype_t)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L1608)

<a id="rule-b6bcf9291dd97"></a> `::combine_token`。分支 `条件分支 (kUseTMA)`。缓冲区 `kNumTMABufferBytesPerStage` 取 `kNumTMALoadBytes * (NUM_MAX_NVL_PEERS + 1) + 16`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L1626)

<a id="rule-02b1f254bb59a"></a> `::compute_CB_old_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `SmemT::MAX_WINDOW_PAD_MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L983)

<a id="rule-4dfc8b095a125"></a> `::compute_CB_old_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L982)

<a id="rule-f916643b32c51"></a> `::compute_CB_old_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `CB_OLD_TILE_BASE` 取 `NPREDICTED_PAD_MMA_M / N_HALF`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1062)

<a id="rule-f05919f303bea"></a> `::compute_CB_old_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `K_TILE` 取 `MMA_prop::K_BIG`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1013)

<a id="rule-41fb439a9afa7"></a> `::compute_CB_old_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `NUM_K_TILES` 取 `DSTATE / K_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1041)

<a id="rule-6f7e2af8664e4"></a> `::compute_CB_old_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。步幅 `CB_ROW_STRIDE` 取 `SmemT::CB_ROW_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L984)

<a id="rule-65532f734100d"></a> `::compute_CB_scaled_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L839)

<a id="rule-75f6efd24b084"></a> `::compute_CB_scaled_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_N` 取 `SmemT::NPREDICTED_PAD_MMA_N`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L840)

<a id="rule-0e76eb3c23a54"></a> `::compute_CB_scaled_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `K_TILE` 取 `MMA_prop::K_BIG`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L894)

<a id="rule-1b45e8a22743d"></a> `::compute_CB_scaled_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `NUM_K_TILES` 取 `DSTATE / K_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L926)

<a id="rule-ef13b07fb6fc4"></a> `::compute_CB_scaled_2warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。步幅 `CB_ROW_STRIDE` 取 `SmemT::CB_ROW_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L853)

<a id="rule-6f20081d3eaae"></a> `::compute_and_store_output`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L509)

<a id="rule-d682eb563593c"></a> `::compute_and_store_output`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。tile 配置 `NUM_N_TILES` 取 `D_PER_CTA / N_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L586)

<a id="rule-8455307ecf1cf"></a> `::compute_and_store_output`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。tile 配置 `N_TILE` 取 `cute::tile_size<1>(decltype(tiled_mma){})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L563)

<a id="rule-8e47d38a4ba3c"></a> `::compute_and_store_output`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。步幅 `CB_ROW_STRIDE` 取 `SmemT::CB_ROW_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L552)

<a id="rule-93eff7d561af0"></a> `::compute_attn`。块配置 `m_block` 取 `blockIdx.x`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1077)

<a id="rule-50aee90003c54"></a> `::compute_attn_1rowblock`。warp 数 `kNWarps` 取 `Kernel_traits::kNWarps`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L67)

<a id="rule-8474b8ca43ad5"></a> `::compute_attn_1rowblock`。块配置 `kBlockM` 取 `Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L64)

<a id="rule-c10e626b35460"></a> `::compute_attn_1rowblock`。块配置 `kBlockN` 取 `Kernel_traits::kBlockN`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L65)

<a id="rule-eefda6455e8cf"></a> `::compute_attn_1rowblock`。块配置 `n_block_min` 取 `!Is_local ? 0 : std::max(0, (m_block * kBlockM + binfo.actual_seqlen_k - binfo.actual_seqlen_q - params.window_size_left) / kBlockN)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L83)

<a id="rule-65be42a09308b"></a> `::compute_attn_1rowblock_splitkv`。warp 数 `kNWarps` 取 `Kernel_traits::kNWarps`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L514)

<a id="rule-9db1df39dff11"></a> `::compute_attn_1rowblock_splitkv`。块配置 `block_table_idx` 取 `block_table == nullptr ? 0 : (n_block_max - 1) * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L585)

<a id="rule-06e9ac57bf88d"></a> `::compute_attn_1rowblock_splitkv`。块配置 `block_table_offset` 取 `block_table == nullptr ? 0 : (n_block_max - 1) * kBlockN - block_table_idx * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L586)

<a id="rule-36b9e8bfe8ffa"></a> `::compute_attn_1rowblock_splitkv`。块配置 `kBlockM` 取 `Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L511)

<a id="rule-c47ab1f2407b8"></a> `::compute_attn_1rowblock_splitkv`。块配置 `kBlockN` 取 `Kernel_traits::kBlockN`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L512)

<a id="rule-73e0ca47ab712"></a> `::compute_attn_1rowblock_splitkv`。块配置 `n_blocks_per_split` 取 `((params.seqlen_k + kBlockN - 1) / kBlockN + num_n_splits - 1) / num_n_splits`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L528)

<a id="rule-53a3e4f2375cc"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (Append_KV)`。块配置 `n_block_copy_min` 取 `std::max(n_block_min, binfo.seqlen_k_cache / kBlockN)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L730)

<a id="rule-f56e26aa520f3"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (Append_KV)，条件分支 (block_table == nullptr)，前项的 else 分支，条件分支 (n_block > n_block_copy_min)`。块配置 `block_table_idx_cur` 取 `n_block * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L768)

<a id="rule-7a3826dc837ad"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (Append_KV)，条件分支 (block_table == nullptr)，前项的 else 分支，条件分支 (n_block > n_block_copy_min)`。块配置 `block_table_idx_next` 取 `(n_block - 1) * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L770)

<a id="rule-17938494d227b"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (Append_KV)，条件分支 (block_table == nullptr)，前项的 else 分支，条件分支 (n_block > n_block_copy_min)`。块配置 `block_table_offset_cur` 取 `n_block * kBlockN - block_table_idx_cur * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L769)

<a id="rule-1c2c02489f22e"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (Append_KV)，条件分支 (block_table == nullptr)，前项的 else 分支，条件分支 (n_block > n_block_copy_min)`。块配置 `block_table_offset_next` 取 `(n_block - 1) * kBlockN - block_table_idx_next * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L771)

<a id="rule-2a6b9a4f76f37"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_idx_cur` 取 `(n_block + 1) * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L946)

<a id="rule-963417042f577"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_idx_next` 取 `n_block * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L948)

<a id="rule-39512002cbd96"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_offset_cur` 取 `(n_block + 1) * kBlockN - block_table_idx_cur * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L947)

<a id="rule-f516ee9ba92d9"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_offset_next` 取 `n_block * kBlockN - block_table_idx_next * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L949)

<a id="rule-aa6f60108e3f9"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (masking_step > 0)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_idx_cur` 取 `(n_block + 1) * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L864)

<a id="rule-65ee27a26fc4b"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (masking_step > 0)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_idx_next` 取 `n_block * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L866)

<a id="rule-3663c36193cde"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (masking_step > 0)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_offset_cur` 取 `(n_block + 1) * kBlockN - block_table_idx_cur * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L865)

<a id="rule-366a7191f6846"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (masking_step > 0)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_offset_next` 取 `n_block * kBlockN - block_table_idx_next * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L867)

<a id="rule-d748388885d77"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (n_block > n_block_min)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_idx_cur` 取 `n_block * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L903)

<a id="rule-5c69f48741d4a"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (n_block > n_block_min)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_idx_cur` 取 `n_block * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L970)

<a id="rule-0296515365c43"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (n_block > n_block_min)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_idx_next` 取 `(n_block - 1) * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L905)

<a id="rule-ad80e4ff43e14"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (n_block > n_block_min)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_idx_next` 取 `(n_block - 1) * kBlockN / params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L972)

<a id="rule-0f6613139f89c"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (n_block > n_block_min)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_offset_cur` 取 `n_block * kBlockN - block_table_idx_cur * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L904)

<a id="rule-5f186b7f2225f"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (n_block > n_block_min)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_offset_cur` 取 `n_block * kBlockN - block_table_idx_cur * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L971)

<a id="rule-804e0596815d4"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (n_block > n_block_min)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_offset_next` 取 `(n_block - 1) * kBlockN - block_table_idx_next * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L906)

<a id="rule-7bdb7ccd7a404"></a> `::compute_attn_1rowblock_splitkv`。分支 `条件分支 (n_block > n_block_min)，条件分支 (block_table == nullptr)，前项的 else 分支`。块配置 `block_table_offset_next` 取 `(n_block - 1) * kBlockN - block_table_idx_next * params.page_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L973)

<a id="rule-4a9f05046b7c7"></a> `::compute_attn_splitkv`。块配置 `m_block` 取 `blockIdx.x`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1098)

<a id="rule-f8fe0fdb03d00"></a> `::compute_carveout_from_epi`。对齐要求 `pipeline_alignment` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L419)

<a id="rule-5751ea3dc4a6b"></a> `::compute_carveout_from_epi`。对齐要求 `pipeline_alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L419)

<a id="rule-30cf94307d274"></a> `::compute_carveout_from_epi`。对齐要求 `pipeline_alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L419)

<a id="rule-04ff0e0da7c2d"></a> `::compute_carveout_from_epi`。对齐要求 `pipeline_alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L419)

<a id="rule-214134a0011ea"></a> `::compute_carveout_from_epi`。对齐要求 `tensor_alignment` 取 `cutlass::const_max(128, cute::alignment_of_v<typename CollectiveEpilogue::TensorStorage>)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L418)

<a id="rule-2c20185e85b0b"></a> `::compute_carveout_from_epi`。对齐要求 `tensor_alignment` 取 `cutlass::const_max(128, cute::alignment_of_v<typename CollectiveEpilogue::TensorStorage>)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L418)

<a id="rule-470a204682363"></a> `::compute_carveout_from_epi`。对齐要求 `tensor_alignment` 取 `cutlass::const_max(128, cute::alignment_of_v<typename CollectiveEpilogue::TensorStorage>)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L418)

<a id="rule-2d220d1683baf"></a> `::compute_carveout_from_epi`。对齐要求 `tensor_alignment` 取 `cutlass::const_max(128, cute::alignment_of_v<typename CollectiveEpilogue::TensorStorage>)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L418)

<a id="rule-8d298c98b7afc"></a> `::compute_dot_do_o`。块配置 `kBlockM` 取 `Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L71)

<a id="rule-fbb78f53c1b5a"></a> `::compute_dot_do_o`。块配置 `m_block` 取 `blockIdx.x`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L63)

<a id="rule-eb359e3e3872a"></a> `::compute_dq_dk_dv`。块配置 `n_block_max` 取 `(params.seqlen_k + Kernel_traits::kBlockN - 1) / Kernel_traits::kBlockN`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L811)

<a id="rule-6b6f5fc3c9310"></a> `::compute_dq_dk_dv_1colblock`。MMA 组织 `MMA_N_SdP` 取 `kBlockN / decltype(typename Kernel_traits::TiledMmaSdP{}.template tile_size_mnk<1>())::value`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L96)

<a id="rule-43d4d86250a3c"></a> `::compute_dq_dk_dv_1colblock`。坐标布局 `AtomLayoutMS` 取 `Kernel_traits::AtomLayoutMSdP`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L97)

<a id="rule-5bbf58f8076f0"></a> `::compute_dq_dk_dv_1colblock`。块配置 `kBlockM` 取 `Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L93)

<a id="rule-71b48a8953a81"></a> `::compute_dq_dk_dv_1colblock`。块配置 `kBlockN` 取 `Kernel_traits::kBlockN`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L94)

<a id="rule-694d74b6f23d0"></a> `::compute_host_reference`。warp 配置 `warp_data_begin` 取 `tile_size * warp_id`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L209)

<a id="rule-b24e40775a153"></a> `::compute_host_reference`。warp 配置 `warp_data_end` 取 `warp_data_begin + tile_size`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L210)

<a id="rule-2ef45f110cbc1"></a> `::compute_mla_pv`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `KTraits::NUM_MMA_D_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L506)

<a id="rule-a1400ab3429a3"></a> `::compute_mla_pv`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L505)

<a id="rule-059840de8c47e"></a> `::compute_mla_pv`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_CKV` 取 `KTraits::UPCAST_STRIDE_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L507)

<a id="rule-54c31338bd462"></a> `::compute_mla_pv`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_，条件分支 (KTraits::QK_SHARD)`。步幅 `UPCAST_STRIDE_P` 取 `KTraits::UPCAST_STRIDE_P`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L522)

<a id="rule-a1ca620a090ea"></a> `::compute_mla_qk`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L486)

<a id="rule-ea0f7f0580043"></a> `::compute_mla_qk`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_CKV` 取 `KTraits::UPCAST_STRIDE_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L484)

<a id="rule-eee8371f106c8"></a> `::compute_mla_qk`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_KPE` 取 `KTraits::UPCAST_STRIDE_KPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L485)

<a id="rule-4112f0d4683d1"></a> `::compute_mla_qk`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_Q_NOPE` 取 `KTraits::UPCAST_STRIDE_Q_NOPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L482)

<a id="rule-bf5dc1b2fa328"></a> `::compute_mla_qk`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_Q_PE` 取 `KTraits::UPCAST_STRIDE_Q_PE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L483)

<a id="rule-f9432c767846e"></a> `::compute_no_write_output`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `SmemT::MAX_WINDOW_PAD_MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L696)

<a id="rule-730c0aa263e5c"></a> `::compute_no_write_output`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L695)

<a id="rule-23693024559ec"></a> `::compute_no_write_output`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。tile 配置 `NUM_N_TILES` 取 `D_PER_CTA / N_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L797)

<a id="rule-67f241a61f540"></a> `::compute_no_write_output`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。tile 配置 `N_TILE` 取 `cute::tile_size<1>(decltype(tiled_mma){})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L777)

<a id="rule-b9508e7d7bb19"></a> `::compute_no_write_output`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。步幅 `CB_ROW_STRIDE` 取 `SmemT::CB_ROW_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L698)

<a id="rule-27614e58b782f"></a> `::compute_no_write_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `SmemT::MAX_WINDOW_PAD_MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1057)

<a id="rule-6cd087dcccf73"></a> `::compute_no_write_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1056)

<a id="rule-c9043e9167029"></a> `::compute_no_write_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。tile 配置 `NUM_N_TILES` 取 `D_PER_CTA / N_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1150)

<a id="rule-0b62ff923b389"></a> `::compute_no_write_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。tile 配置 `N_TILE` 取 `cute::tile_size<1>(decltype(tiled_mma){})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1134)

<a id="rule-aeb5ff7f968cb"></a> `::compute_no_write_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。步幅 `CB_ROW_STRIDE` 取 `SmemT::CB_ROW_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1059)

<a id="rule-ba09ceeb7e5e8"></a> `::compute_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L758)

<a id="rule-6737f72cf8181"></a> `::compute_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。warp 配置 `M_PER_WARP` 取 `D_PER_CTA / NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L761)

<a id="rule-7639f49e6ec97"></a> `::compute_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。参与组或分组 `kDGroupsPerWarp` 取 `M_PER_WARP / kElsPerSTG`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L896)

<a id="rule-07cc85fc9ad10"></a> `::compute_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。步幅 `CB_ROW_STRIDE` 取 `SmemT::CB_ROW_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L760)

<a id="rule-763a779ff471b"></a> `::compute_output_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。步幅 `kSmemRowStride` 取 `SmemT::OUTPUT_TRANSPOSE_ROW_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L873)

<a id="rule-106749e3f4374"></a> `::compute_qk`。步幅 `KV_STRIDE` 取 `REPACK_BF16 ? KTraits::REPACK_STRIDE_QK : UPCAST_STRIDE_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L921)

<a id="rule-5ade0a2473fff"></a> `::compute_qk`。步幅 `UPCAST_STRIDE_K` 取 `KTraits::UPCAST_STRIDE_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L918)

<a id="rule-2586b5338b569"></a> `::compute_qk`。步幅 `UPCAST_STRIDE_Q` 取 `KTraits::UPCAST_STRIDE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L917)

<a id="rule-72e36d3ce35e6"></a> `::compute_reference`。尺寸 `tile_size` 取 `LOGICAL_WARP_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L91)

<a id="rule-c3bbe9e058584"></a> `::compute_sfm_v`。步幅 `UPCAST_STRIDE_V` 取 `KTraits::UPCAST_STRIDE_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1286)

<a id="rule-824e07f46d893"></a> `::compute_sfm_v`。步幅 `VV_STRIDE` 取 `REPACK_BF16 ? KTraits::REPACK_STRIDE_VO : UPCAST_STRIDE_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1288)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
