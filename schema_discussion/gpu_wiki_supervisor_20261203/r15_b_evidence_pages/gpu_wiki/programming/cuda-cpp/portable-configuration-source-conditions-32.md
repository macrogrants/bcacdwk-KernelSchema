# PORTABLE · 内核配置如何取值（32）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c1cf780441d51"></a> `::lanunch_hgemm_wgmma_m64n128k16_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN`。MMA 组织 `WGMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L318)

<a id="rule-9b0df25a7ac9d"></a> `::lanunch_hgemm_wgmma_m64n128k16_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN`。MMA 组织 `WGMMA_M` 取 `64`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L316)

<a id="rule-2062e13f8423b"></a> `::lanunch_hgemm_wgmma_m64n128k16_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN`。MMA 组织 `WGMMA_N` 取 `128`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L317)

<a id="rule-704903b29a3af"></a> `::lanunch_hgemm_wgmma_m64n128k16_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN`。线程数 `NUM_THREADS` 取 `256`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L322)

<a id="rule-c7a44d1f4002d"></a> `::launchCheckpointingSsuImpl`。分支 `编译分支 FLASHINFER_MAMBA_LAUNCH_CHECKPOINTING_SSU_CUH_`。warp 数 `NUM_WARPS` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/launch_checkpointing_ssu.cuh#L35)

<a id="rule-144ae2a1fcf36"></a> `::launchFP4QuantizationTma`。tile 配置 `TMA_COL_TILE` 取 `Traits::TMA_COL_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L445)

<a id="rule-b716ba0a3bf26"></a> `::launchFP4QuantizationTma`。tile 配置 `TMA_ROW_TILE` 取 `Traits::TMA_ROW_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L444)

<a id="rule-607528760da60"></a> `::launchFP4QuantizationTma`。warp 数 `NUM_CONSUMER_WARPS` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L446)

<a id="rule-319ee2713db80"></a> `::launch_blockwise_count_and_gather`。块配置 `kWarpPerBlock` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L550)

<a id="rule-1829af0f71177"></a> `::launch_blockwise_count_and_gather`。线程布局 `kGroupPerThread` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L429)

<a id="rule-616eceb824208"></a> `::launch_blockwise_count_and_gather`。线程布局 `kThreadPerBlock` 取 `256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L428)

<a id="rule-cb37ba861ea6b"></a> `::launch_build_two_task_maps`。块配置 `kBlockSize` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/build_task_map.cu#L128)

<a id="rule-77b677358b62b"></a> `::launch_count_and_build`。线程布局 `kGroupPerThread` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L366)

<a id="rule-63c1c8d8fda45"></a> `::launch_count_and_build`。线程布局 `kThreadPerBlock` 取 `256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L365)

<a id="rule-f116cc36dd412"></a> `::launch_count_and_gather`。tile 配置 `kTaskTileN` 取 `kUseW4Mma ? 64 : 128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L520)

<a id="rule-bc71410658f6f"></a> `::launch_count_and_gather`。块配置 `kWarpPerBlock` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L497)

<a id="rule-1052925f1c56f"></a> `::launch_count_and_gather`。线程布局 `kGroupPerThread` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L415)

<a id="rule-8597d0dc06d75"></a> `::launch_count_and_gather`。线程布局 `kThreadPerBlock` 取 `256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L414)

<a id="rule-27a334e2825c2"></a> `::launch_group_gemm_blockwise_fp8`。分支 `条件分支 (update_tma)`。线程布局 `kGroupPerThread` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L136)

<a id="rule-1057d97bbf75c"></a> `::launch_group_gemm_blockwise_fp8`。分支 `条件分支 (update_tma)`。线程布局 `kThreadPerBlock` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L137)

<a id="rule-49a8b507d8ebc"></a> `::launch_group_gemm_fp8`。分支 `条件分支 (update_tma)`。线程布局 `kGroupPerThread` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L49)

<a id="rule-fc4da40de334c"></a> `::launch_group_gemm_fp8`。分支 `条件分支 (update_tma)`。线程布局 `kThreadPerBlock` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L50)

<a id="rule-f790049d2f5b7"></a> `::launch_hgemm_wgmma_m64n128k16_f16acc_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN`。MMA 组织 `WGMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L295)

<a id="rule-c796c190b6cfe"></a> `::launch_hgemm_wgmma_m64n128k16_f16acc_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN`。MMA 组织 `WGMMA_M` 取 `64`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L293)

<a id="rule-042cda0d178df"></a> `::launch_hgemm_wgmma_m64n128k16_f16acc_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN`。MMA 组织 `WGMMA_N` 取 `128`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L294)

<a id="rule-9aa0df6c736b6"></a> `::launch_hgemm_wgmma_m64n128k16_f16acc_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN`。线程数 `NUM_THREADS` 取 `256`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L299)

<a id="rule-4f4000ad6a791"></a> `::launch_pipeline`。块配置 `n_blocks_per_row` 取 `pick_n_blocks_per_row(batch_size, ::hpc::get_sm_count(), kNmax)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L642)

<a id="rule-7df2f19de0419"></a> `::launch_pipeline`。线程数 `kThreadsPerBlock2` 取 `kNmax * kMaxTopK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L662)

<a id="rule-3f7084375aafb"></a> `::launch_rope_norm_store_kv`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L656)

<a id="rule-8475d562ddff8"></a> `::launch_rope_norm_store_kv`。warp 数 `kWarpsPerBlock` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L655)

<a id="rule-2d340899ebf17"></a> `::launch_rope_norm_store_kv_fp8`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L727)

<a id="rule-156654ce48533"></a> `::launch_rope_norm_store_kv_fp8`。warp 数 `kWarpsPerBlock` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L726)

<a id="rule-ecc29ddb86554"></a> `::launch_smoke_test`。块配置 `block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/launch/launch_smoke.cu#L169)

<a id="rule-84bff6ca48009"></a> `::launch_smoke_test`。分支 `编译分支 !_CCCL_CUDA_COMPILER(CLANG)`。块配置 `block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/launch_smoke.cu#L164)

<a id="rule-53494af3f5e00"></a> `::launch_stem_oam_gemm_dim128`。tile 配置 `kTileK` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L29)

<a id="rule-a6224736bb014"></a> `::launch_stem_oam_gemm_dim128`。tile 配置 `kTileM` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L27)

<a id="rule-7f276a76cf9fa"></a> `::launch_stem_oam_gemm_dim128`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L28)

<a id="rule-0e2f2d471ea9d"></a> `::launch_stem_oam_prep_paged_kv_qkpertoken_perhead_vperhead_dim128`。块配置 `kSamplePerBlock` 取 `kStemBlockSize / kStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_prep_paged_kv_dim128.cu#L93)

<a id="rule-4ade4c0c4b3ce"></a> `::launch_stem_oam_prep_paged_kv_qpertoken_perhead_kvpertensor_dim128`。块配置 `kSamplePerBlock` 取 `kStemBlockSize / kStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_prep_paged_kv_dim128.cu#L28)

<a id="rule-0e2b56dfc5b19"></a> `::launch_stem_oam_prep_varlen_q_dim128`。块配置 `kSamplePerBlock` 取 `kStemBlockSize / kStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_prep_varlen_q_dim128.cu#L18)

<a id="rule-f6fa0d753bf8a"></a> `::launch_tinygemm2`。参与组或分组 `SMEM_PER_STAGE_GROUP` 取 `4 * (16 * 64 + 8 * 64) * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L529)

<a id="rule-9e3de6577a633"></a> `::launch_warp_spec_with_kvcache_blocksparse_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L124)

<a id="rule-66daefcf3379b"></a> `::launch_warp_spec_with_kvcache_blocksparse_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileM` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L122)

<a id="rule-029172021440e"></a> `::launch_warp_spec_with_kvcache_blocksparse_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L123)

<a id="rule-237b6019a7691"></a> `::launch_warp_spec_with_kvcache_blocksparse_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileS` 取 `kTileK / sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L126)

<a id="rule-2d85d2aebc188"></a> `::launch_warp_spec_with_kvcache_blocksparse_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileV` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L125)

<a id="rule-e118f741b68e4"></a> `::launch_warp_spec_with_kvcache_blocksparse_qkpertoken_perhead_vperhead_fp8_dim128`。缩放项 `kScaleBlockSize` 取 `kBlockSize / kTileS`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L127)

<a id="rule-6ea2af939cc62"></a> `::launch_warp_spec_with_kvcache_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L120)

<a id="rule-14fc6bda009c6"></a> `::launch_warp_spec_with_kvcache_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileM` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L118)

<a id="rule-3ec5b67a86189"></a> `::launch_warp_spec_with_kvcache_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L119)

<a id="rule-bcc6081c5f55f"></a> `::launch_warp_spec_with_kvcache_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileS` 取 `kTileK / sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L122)

<a id="rule-aba9a306e64a9"></a> `::launch_warp_spec_with_kvcache_qkpertoken_perhead_vperhead_fp8_dim128`。tile 配置 `kTileV` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L121)

<a id="rule-1db0ace2c78c5"></a> `::launch_warp_spec_with_kvcache_qkpertoken_perhead_vperhead_fp8_dim128`。缩放项 `kScaleBlockSize` 取 `kBlockSize / kTileS`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L123)

<a id="rule-9415767bf5de7"></a> `::layernorm_mode_impl`。块配置 `block_size` 取 `384`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L801)

<a id="rule-36c29c9c3f56e"></a> `::ln_bwd_finalize_kernel`。步幅 `COL_STRIDE` 取 `Kernel_traits::CTAS * THREADS_PER_WARP`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L329)

<a id="rule-b650b71f0e255"></a> `::ln_fwd_kernel`。缩放项 `block_scale_size` 取 `isFP4Out ? nvfp4_block_size : mxfp8_block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_fwd_silu_kernel.cuh#L147)

<a id="rule-b80ade9373492"></a> `::ln_fwd_kernel`。分支 `条件分支 (USE_GAMMA_SMEM)`。共享内存配置 `SMEM_BYTES_GAMMA` 取 `THREADS_PER_ROW * BATCH_SIZE * LDGS * sizeof(Wvec)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_fwd_silu_kernel.cuh#L134)

<a id="rule-8f63a5ede870d"></a> `::ln_parallel_residual_bwd_finalize_kernel`。步幅 `COL_STRIDE` 取 `Kernel_traits::CTAS * THREADS_PER_WARP`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_bwd_kernels.cuh#L322)

<a id="rule-3e1e4d71d89ad"></a> `::loadIndicesForBeamSearchAsync`。线程数 `nbThreads` 取 `warp_size * nbWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L331)

<a id="rule-da0cc66d0bd8a"></a> `::load_data`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `SmemT::MAX_WINDOW_PAD_MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L753)

<a id="rule-c1e35a1cd7236"></a> `::load_data`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L751)

<a id="rule-7cd80bb9985bf"></a> `::load_data`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_N` 取 `SmemT::NPREDICTED_PAD_MMA_N`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L752)

<a id="rule-04b2448b6ffaf"></a> `::load_kv`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `KTraits::NUM_MMA_D_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L196)

<a id="rule-27d5741972f71"></a> `::load_kv`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_D_KPE` 取 `KTraits::NUM_MMA_D_KPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L197)

<a id="rule-b294568c5dcd0"></a> `::load_kv`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_CKV` 取 `KTraits::UPCAST_STRIDE_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L194)

<a id="rule-92d34e0e30849"></a> `::load_kv`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_KPE` 取 `KTraits::UPCAST_STRIDE_KPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L195)

<a id="rule-61ce55ad55b6c"></a> `::load_post_pdl_wait_data`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L675)

<a id="rule-c560d35aa6f08"></a> `::load_post_pdl_wait_data`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_N` 取 `SmemT::NPREDICTED_PAD_MMA_N`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L676)

<a id="rule-08de7c0c74979"></a> `::load_pre_pdl_wait_data`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `SmemT::MAX_WINDOW_PAD_MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L546)

<a id="rule-ec14ef1b290ea"></a> `::load_pre_pdl_wait_data`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L545)

<a id="rule-8db143cad541a"></a> `::load_q`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `KTraits::NUM_MMA_D_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L145)

<a id="rule-bfc4543c469cc"></a> `::load_q`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_D_KPE` 取 `KTraits::NUM_MMA_D_KPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L146)

<a id="rule-1d7a255b9bcb4"></a> `::load_q`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_Q_NOPE` 取 `KTraits::UPCAST_STRIDE_Q_NOPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L143)

<a id="rule-b40b76287cfc6"></a> `::load_q`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_Q_PE` 取 `KTraits::UPCAST_STRIDE_Q_PE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L144)

<a id="rule-ad6d4dbac6e60"></a> `::load_q_global_smem`。步幅 `UPCAST_STRIDE_Q` 取 `KTraits::UPCAST_STRIDE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L696)

<a id="rule-011d8a22f2ccc"></a> `::load_simple`。线程数 `num_threads` 取 `NUM_WARPS * warpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L134)

<a id="rule-106919211eaef"></a> `::load_state_per_warp`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。warp 配置 `DIM_PER_WARP` 取 `D_PER_CTA / NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L405)

<a id="rule-90be2047c0d10"></a> `::load_tile_async`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。线程布局 `VAL_COLS_PER_THREAD` 取 `Copy_prop::vec_bytes / sizeof(input_t)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L361)

<a id="rule-ed60b1021468a"></a> `::logits_mask`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1085)

<a id="rule-1840ea8e0e53d"></a> `::logits_mask`。MMA 组织 `NUM_MMA_Q` 取 `KTraits::NUM_MMA_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1084)

<a id="rule-fd0773d688527"></a> `::logits_mask_`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L343)

<a id="rule-3900936bc2db2"></a> `::logits_mask_multi_item_scoring`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1130)

<a id="rule-86c5e626f575c"></a> `::logits_mask_multi_item_scoring`。MMA 组织 `NUM_MMA_Q` 取 `KTraits::NUM_MMA_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1129)

<a id="rule-768b9c6d235cb"></a> `::loraAddBiasKernel`。线程布局 `LORA_ADD_BIAS_ELEM_PER_THREAD` 取 `128 / sizeof_bits<LoraType>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2452)

<a id="rule-fbbf8ce41e370"></a> `::loraReorderKernel`。线程布局 `LORA_REORDER_ELEM_PER_THREAD` 取 `128 / sizeof_bits<T>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2511)

<a id="rule-aa1177c4172b6"></a> `::main`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L690)

<a id="rule-260c9c081f684"></a> `::main`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L690)

<a id="rule-4bd0d399ca047"></a> `::main`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L690)

<a id="rule-adddeb56fd18e"></a> `::main`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/38_syr2k_grouped/syr2k_grouped.cu#L1350)

<a id="rule-3ab30a8493ae7"></a> `::main`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L1350)

<a id="rule-5df95c69f77c8"></a> `::main`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L691)

<a id="rule-5db6e68ecad3d"></a> `::main`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L691)

<a id="rule-cf13cfa12fed2"></a> `::main`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L691)

<a id="rule-5715a1a1bf879"></a> `::main`。B 的对齐常量 `kAlignmentB` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/38_syr2k_grouped/syr2k_grouped.cu#L1351)

<a id="rule-b0581a3653726"></a> `::main`。B 的对齐常量 `kAlignmentB` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L1351)

<a id="rule-c093663b83f7e"></a> `::main`。块配置 `blocks` 取 `prop.multiProcessorCount`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L892)

<a id="rule-f0b4c0d9aeaac"></a> `::main`。流水级数 `kStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/38_syr2k_grouped/syr2k_grouped.cu#L1375)

<a id="rule-184175684c0c5"></a> `::main`。流水级数 `kStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L1375)

<a id="rule-6f98e7d49ddf1"></a> `::main`。流水级数 `kStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L697)

<a id="rule-9e091c2de97ab"></a> `::main`。流水级数 `kStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L697)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
