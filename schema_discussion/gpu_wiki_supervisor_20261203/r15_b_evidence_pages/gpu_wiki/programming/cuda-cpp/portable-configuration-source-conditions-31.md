# PORTABLE · 内核配置如何取值（31）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8e33e46e8b2c2"></a> `::group_gemm_fp8_multistage_kernel`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L42)

<a id="rule-05be5792bcd4a"></a> `::group_gemm_fp8_multistage_kernel`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L40)

<a id="rule-8f745df7f9ce1"></a> `::group_gemm_fp8_multistage_kernel`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L41)

<a id="rule-f60679a09937c"></a> `::group_gemm_fp8_scatter_async`。tile 配置 `kTileM` 取 `decltype(tile_m_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L341)

<a id="rule-a65c711dffb28"></a> `::group_gemm_fp8_scatter_async`。tile 配置 `kTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L334)

<a id="rule-25e90bd883a3c"></a> `::group_gemm_fp8_scatter_async`。分支 `条件分支 (k % 128 == 0)`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L406)

<a id="rule-c99cb4ea32e8f"></a> `::group_gemm_fp8_scatter_async`。分支 `条件分支 (k % 128 == 0)，前项的 else 分支，条件分支 (k % 64 == 0)`。tile 配置 `kTileK` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L410)

<a id="rule-311fe963519ad"></a> `::group_gemm_fp8_scatter_kernel`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L92)

<a id="rule-6f696025ebd6b"></a> `::group_gemm_fp8_scatter_kernel`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L90)

<a id="rule-fe0693ff6cb22"></a> `::group_gemm_fp8_scatter_kernel`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L91)

<a id="rule-90f7909ebbafc"></a> `::group_gemm_fp8_scatter_kernel`。tile 配置 `token_base_for_tile` 取 `start_token + itile_m * kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L201)

<a id="rule-b22ba87ed0710"></a> `::grouped_gemm_dispatch`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1470)

<a id="rule-4afd4ea90f76a"></a> `::groupnorm`。步幅 `s_group_stride` 取 `last_dim / num_groups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L343)

<a id="rule-c5a5c936a80a4"></a> `::groupnorm`。步幅 `s_group_stride` 取 `last_dim / num_groups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L343)

<a id="rule-1346ec8de309f"></a> `::groupnorm`。分支 `条件分支 (s_group_stride % 2 == 0)`。线程布局 `TVec_PER_THREAD` 取 `(s_reduce_elements / T_PER_TVec + threadblock_size - 1) / threadblock_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L354)

<a id="rule-51804616e6fae"></a> `::groupnorm`。分支 `条件分支 (s_group_stride % 2 == 0)`。线程布局 `TVec_PER_THREAD` 取 `(s_reduce_elements / T_PER_TVec + threadblock_size - 1) / threadblock_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L354)

<a id="rule-a14ea6e96b24b"></a> `::groupnorm`。分支 `条件分支 (s_group_stride % 2 == 0)，前项的 else 分支`。线程布局 `TVec_PER_THREAD` 取 `(s_reduce_elements / T_PER_TVec + threadblock_size - 1) / threadblock_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L388)

<a id="rule-8da7cf6862e58"></a> `::groupnorm`。分支 `条件分支 (s_group_stride % 2 == 0)，前项的 else 分支`。线程布局 `TVec_PER_THREAD` 取 `(s_reduce_elements / T_PER_TVec + threadblock_size - 1) / threadblock_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L388)

<a id="rule-ce79338084757"></a> `::groupnorm_twopass_multiple_load`。参与组或分组 `gamma_offset_of_group` 取 `gid * v_group_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L280)

<a id="rule-9d42102c7b0d8"></a> `::groupnorm_twopass_multiple_load`。参与组或分组 `gamma_offset_of_group` 取 `gid * v_group_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L280)

<a id="rule-384d07574ef8d"></a> `::groupnorm_twopass_multiple_load`。步幅 `s_group_stride` 取 `last_dim / num_groups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L212)

<a id="rule-aad1c97d58ef6"></a> `::groupnorm_twopass_multiple_load`。步幅 `s_group_stride` 取 `last_dim / num_groups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L212)

<a id="rule-8a4621ebd4d38"></a> `::groupnorm_twopass_multiple_load`。步幅 `v_group_stride` 取 `s_group_stride / T_PER_TVec`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L213)

<a id="rule-4b081d7a0c880"></a> `::groupnorm_twopass_multiple_load`。步幅 `v_group_stride` 取 `s_group_stride / T_PER_TVec`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L213)

<a id="rule-6f93879c8a5ea"></a> `::groupnorm_twopass_multiple_load`。分支 `条件分支 (current_load_start_idx < s_reduce_elements)`。参与组或分组 `gamma_offset_in_group` 取 `(current_load_start_idx % s_group_stride) / T_PER_TVec`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L290)

<a id="rule-bf2ff9a5b07c7"></a> `::groupnorm_twopass_multiple_load`。分支 `条件分支 (current_load_start_idx < s_reduce_elements)`。参与组或分组 `gamma_offset_in_group` 取 `(current_load_start_idx % s_group_stride) / T_PER_TVec`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L290)

<a id="rule-3e36aa842bf88"></a> `::groupnorm_twopass_store_locally`。参与组或分组 `gamma_offset_in_group` 取 `(current_load_start_idx % s_group_stride) / T_PER_TVec`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L163)

<a id="rule-be87b20a6b89e"></a> `::groupnorm_twopass_store_locally`。参与组或分组 `gamma_offset_in_group` 取 `(current_load_start_idx % s_group_stride) / T_PER_TVec`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L163)

<a id="rule-457259b4d8ebc"></a> `::groupnorm_twopass_store_locally`。参与组或分组 `gamma_offset_of_group` 取 `gid * v_group_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L154)

<a id="rule-24bef4de354f4"></a> `::groupnorm_twopass_store_locally`。参与组或分组 `gamma_offset_of_group` 取 `gid * v_group_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L154)

<a id="rule-9f068f621cffc"></a> `::groupnorm_twopass_store_locally`。步幅 `s_group_stride` 取 `last_dim / num_groups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L86)

<a id="rule-71c6931b6f748"></a> `::groupnorm_twopass_store_locally`。步幅 `s_group_stride` 取 `last_dim / num_groups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L86)

<a id="rule-88a867888be2f"></a> `::groupnorm_twopass_store_locally`。步幅 `v_group_stride` 取 `s_group_stride / T_PER_TVec`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L87)

<a id="rule-514e2f5aba579"></a> `::groupnorm_twopass_store_locally`。步幅 `v_group_stride` 取 `s_group_stride / T_PER_TVec`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L87)

<a id="rule-dbfb5e6906db5"></a> `::hgemm_mma_stages_tn`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, BK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L1293)

<a id="rule-8cec8d71a2ee8"></a> `::hgemm_mma_stages_tn`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L1245)

<a id="rule-d5aa4ab84ccd5"></a> `::hgemm_mma_stages_tn`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L1247)

<a id="rule-a41de8216b967"></a> `::hgemm_mma_stages_tn`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L1248)

<a id="rule-0ade788579fc5"></a> `::hgemm_wgmma_m64n128k16_f16acc_stages_tma_ws_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN，前项的 else 分支`。MMA 组织 `WGMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L479)

<a id="rule-369a58f38bddf"></a> `::hgemm_wgmma_m64n128k16_f16acc_stages_tma_ws_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN，前项的 else 分支`。MMA 组织 `WGMMA_M` 取 `64`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L477)

<a id="rule-b4b96bc62e6ed"></a> `::hgemm_wgmma_m64n128k16_f16acc_stages_tma_ws_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN，前项的 else 分支`。MMA 组织 `WGMMA_N` 取 `128`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L478)

<a id="rule-d1553db016576"></a> `::hgemm_wgmma_m64n128k16_f16acc_stages_tma_ws_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN，前项的 else 分支`。线程数 `NUM_THREADS` 取 `256`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L483)

<a id="rule-43972e9fcce15"></a> `::hgemm_wgmma_m64n128k16_f16acc_stages_tma_ws_tn_kernel`。块配置 `num_blocks_k` 取 `K / BK`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L160)

<a id="rule-5420dd60a7fa5"></a> `::hgemm_wgmma_m64n128k16_f16acc_stages_tma_ws_tn_kernel`。分支 `条件分支 (wg_idx == 0)，前项的 else 分支`。warp 配置 `warp` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L239)

<a id="rule-047e51cdb879f"></a> `::hgemm_wgmma_m64n128k16_stages_tma_ws_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN，前项的 else 分支`。MMA 组织 `WGMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L497)

<a id="rule-282992b34f2fc"></a> `::hgemm_wgmma_m64n128k16_stages_tma_ws_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN，前项的 else 分支`。MMA 组织 `WGMMA_M` 取 `64`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L495)

<a id="rule-dc14f24f45c75"></a> `::hgemm_wgmma_m64n128k16_stages_tma_ws_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN，前项的 else 分支`。MMA 组织 `WGMMA_N` 取 `128`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L496)

<a id="rule-4158c14fb184c"></a> `::hgemm_wgmma_m64n128k16_stages_tma_ws_tn`。分支 `编译分支 NO_WGMMA_HGEMM_BIN，前项的 else 分支`。线程数 `NUM_THREADS` 取 `256`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L501)

<a id="rule-88f0f336562a1"></a> `::hgemm_wgmma_m64n128k16_stages_tma_ws_tn_kernel`。块配置 `num_blocks_k` 取 `K / BK`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L172)

<a id="rule-02a2d7ee0be1e"></a> `::hgemm_wgmma_m64n128k16_stages_tma_ws_tn_kernel`。分支 `条件分支 (wg_idx == 0)，前项的 else 分支`。warp 配置 `warp` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L258)

<a id="rule-bce497eb851e2"></a> `::hgemm_wgmma_stages_tn`。块配置 `num_blocks_k` 取 `K / BK`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L1764)

<a id="rule-f80bf817cd398"></a> `::hgemm_wgmma_stages_tn`。分支 `条件分支 (wg_idx == 0)，前项的 else 分支`。warp 配置 `warp` 取 `tid / 32`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2009)

<a id="rule-824313ddadbeb"></a> `::init_hybridep_internode`。对齐要求 `GIN_ALIGNMENT` 取 `4096`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L690)

<a id="rule-b6fe9641b9457"></a> `::inter_node_G2S_warp_group_device_function`。流水级数 `NUM_OF_STAGES_G2S_PER_WARP` 取 `NUM_OF_STAGES_G2S / INTER_NODE_G2S_GROUP::warp_size()`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2455)

<a id="rule-ddd7bab75e06d"></a> `::inter_node_G2S_warp_group_device_function`。分支 `条件分支 (NUM_LSA_TEAMS == 1)`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2496)

<a id="rule-decaa9d680e36"></a> `::inter_node_G2S_warp_group_device_function`。分支 `条件分支 (NUM_LSA_TEAMS == 1)，前项的 else 分支`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2619)

<a id="rule-2273703e7fc4f"></a> `::inter_node_N2N_warp_group_device_function`。流配置 `STREAMING_BATCH` 取 `HYBRIDEP_COMBINE_RDMA_STREAMING_BATCH`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2265)

<a id="rule-8e676efc233a1"></a> `::inter_node_red_warp_group_device_function`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2908)

<a id="rule-7f373357a89e0"></a> `::inter_node_red_warp_group_device_function`。数量 `NUM_OF_BF16X2_ELEMENTS_PER_TOKEN` 取 `HIDDEN_DIM / 2`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2926)

<a id="rule-37882e50c4525"></a> `::inter_node_red_warp_group_device_function`。注意力头配置 `REG_HEAD_BF16X2_ELEMENTS_PER_TOKEN` 取 `COMBINE_REG_HEAD_HIDDEN_DIM / 2`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2925)

<a id="rule-ab29115276be5"></a> `::inter_node_red_warp_group_device_function`。流水模式 `NUM_OF_STAGES_G2S_PER_PIPELINE` 取 `NUM_OF_STAGES_G2S / NUM_OF_DATA_PIPELINE_PER_BLOCK`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2913)

<a id="rule-e4a29707b45a0"></a> `::inter_node_red_warp_group_device_function`。流水模式 `NUM_OF_STAGES_S2G_PER_PIPELINE` 取 `NUM_OF_STAGES_S2G / NUM_OF_DATA_PIPELINE_PER_BLOCK`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2916)

<a id="rule-786f586248b2c"></a> `::inter_node_red_warp_group_device_function`。流水模式 `NUM_OF_THREADS_PER_PIPELINE` 取 `(INTER_NODE_RED_GROUP::warp_size() / NUM_OF_DATA_PIPELINE_PER_BLOCK) * WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2909)

<a id="rule-e0d677a50e6e7"></a> `::inter_node_red_warp_group_device_function`。流水模式 `thread_rank_within_pipeline` 取 `INTER_NODE_RED_GROUP::thread_rank() % NUM_OF_THREADS_PER_PIPELINE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2964)

<a id="rule-06a41dc05e684"></a> `::inter_node_red_warp_group_device_function`。流水模式 `warp_rank_within_pipeline` 取 `thread_rank_within_pipeline / WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2965)

<a id="rule-2a94261fb052e"></a> `::intra_node_G2S_warp_group_device_function`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1525)

<a id="rule-04162e23c178d"></a> `::intra_node_red_warp_group_device_function`。数量 `NUM_OF_BF16X2_ELEMENTS_PER_TOKEN` 取 `HIDDEN_DIM / 2`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1678)

<a id="rule-72eec1f3bba73"></a> `::intra_node_red_warp_group_device_function`。注意力头配置 `REG_HEAD_BF16X2_ELEMENTS_PER_TOKEN` 取 `COMBINE_REG_HEAD_HIDDEN_DIM / 2`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1680)

<a id="rule-14c3d28a6637c"></a> `::intra_node_red_warp_group_device_function`。流配置 `STREAMING_BATCH` 取 `HYBRIDEP_COMBINE_RDMA_STREAMING_BATCH`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1716)

<a id="rule-6e424bd378794"></a> `::intra_node_red_warp_group_device_function`。线程布局 `MAX_NUM_OF_PROB_VEC_ELEMENT_PER_THREAD` 取 `((NUM_MAX_LOCAL_EXPERTS * LSA_TEAM_SIZE - 1) / INTRA_NODE_RED_GROUP::size()) + 1`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1694)

<a id="rule-24dd6f65c6105"></a> `::intra_warp_row_reduce`。线程数 `kHalfThreads` 取 `kThreads >> 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L195)

<a id="rule-1500066c3ce4e"></a> `::intra_warp_row_reduce`。线程数 `kHalfThreads` 取 `kThreads >> 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L201)

<a id="rule-f9179b9fd6726"></a> `::intra_warp_row_reduce`。线程数 `kHalfThreads` 取 `kThreads >> 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L201)

<a id="rule-2946dc19c9a49"></a> `::invokeNvfp4QuantAndPerTokenScale`。块配置 `BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L360)

<a id="rule-417ea23dba62f"></a> `::invokeNvfp4QuantAndPerTokenScale`。线程布局 `ELTS_PER_THREAD` 取 `std::is_same_v<T, float> ? 8 : 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L359)

<a id="rule-4b8fbf38602f4"></a> `::invokeRouterGemm`。块配置 `kBlockSize` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/dsv3_router_gemm.cu#L12)

<a id="rule-b21b7e4cd2236"></a> `::invokeSelectiveStateUpdate`。缩放项 `scaleState` 取 `!std::is_same_v<state_scale_t, void>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1192)

<a id="rule-d96c21baf3d03"></a> `::invokeSelectiveStateUpdate`。分支 `条件分支 (algo == SSUAlgorithm::kSimple)`。warp 数 `numWarps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1241)

<a id="rule-0e33ecb7ef6ff"></a> `::invokeSelectiveStateUpdate`。分支 `条件分支 (algo == SSUAlgorithm::kSimple)`。块配置 `ROWS_PER_BLOCK` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1242)

<a id="rule-e7e022905173c"></a> `::invokeSelectiveStateUpdate`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。warp 数 `numWarps` 取 `1 + numConsumers`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1266)

<a id="rule-23ce7cfbe4e67"></a> `::invokeSelectiveStateUpdate`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。warp 数 `numWarps` 取 `numProducers + numConsumers`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1306)

<a id="rule-c170bffcb68c7"></a> `::invokeSelectiveStateUpdate`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。流水级数 `numStages` 取 `(totalStages >= 4) ? 4 : totalStages`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1312)

<a id="rule-357653018d3a8"></a> `::invokeSelectiveStateUpdate`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。流水级数 `numStages` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1267)

<a id="rule-ef6deb1bdc9ea"></a> `::invokeSelectiveStateUpdate`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。流水级数 `totalStages` 取 `DSTATE / stageCols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1311)

<a id="rule-fa2bb7944e8ae"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_`。warp 数 `NUM_WARPS` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L251)

<a id="rule-d337e9cb1390b"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_`。块配置 `kBlocksPerSM` 取 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L263)

<a id="rule-a4615aac4976f"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_`。流水级数 `kStateStages` 取 `(kNumPasses == 1) ? 1 : 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L278)

<a id="rule-7a6616e78324a"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_`。缩放项 `scaleState` 取 `!std::is_same_v<state_scale_t, void>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L46)

<a id="rule-9e73166c7f805"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_，编译分支 FLASHINFER_MAMBA_ENABLE_SM100，条件分支 (algorithm == SSUAlgorithm::kHorizontal)`。流水级数 `NUM_IN_STAGES` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L172)

<a id="rule-be996d6e1356f"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_，编译分支 FLASHINFER_MAMBA_ENABLE_SM100，条件分支 (algorithm == SSUAlgorithm::kVertical)`。对齐要求 `kVerticalDimAlignment` 取 `warpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L102)

<a id="rule-cfefdf008b06e"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_，编译分支 FLASHINFER_MAMBA_ENABLE_SM100，条件分支 (algorithm == SSUAlgorithm::kVertical)`。流水级数 `NUM_IN_STAGES` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L112)

<a id="rule-9c57b5a2f8bb1"></a> `::invoke_passes`。块配置 `max_blocks` 取 `reduce_device_occupancy * detail::subscription_factor`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L640)

<a id="rule-e12281161820a"></a> `::invoke_prefetch_or_vectorized_algorithm`。尺寸 `tile_size` 取 `block_threads * ipt.value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_transform.cuh#L410)

<a id="rule-64a9d4c824a4e"></a> `::is_valid_split_k_factor`。tile 配置 `k_tile` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/cutlass_heuristic.cpp#L86)

<a id="rule-97e8148fa50db"></a> `::iterative_softmax`。warp 配置 `kLinesPerWarp` 取 `kQueriesPerBlock / kNumWarpsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L1189)

<a id="rule-ccac2a7a8781f"></a> `::iterative_softmax`。warp 配置 `kLinesPerWarp` 取 `kQueriesPerBlock / kNumWarpsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L1189)

<a id="rule-f75117d8d2f25"></a> `::k_grouped_fp8_gemm_tn_contiguous`。分支 `编译分支 DG_TENSORMAP_COMPATIBLE`。对齐要求 `k_alignment` 取 `heuristics_runtime->get_mk_alignment_for_contiguous_layout()`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/gemm.hpp#L313)

<a id="rule-15780f3aae70c"></a> `::k_smem_inplace_apply_rotary`。步幅 `UPCAST_STRIDE_K` 取 `KTraits::UPCAST_STRIDE_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L805)

<a id="rule-2846a5cf0095a"></a> `::kernel`。warp 配置 `warp_id` 取 `tid / LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L130)

<a id="rule-410e2dfba2680"></a> `::kernel`。尺寸 `tile_size` 取 `ITEMS_PER_THREAD * LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L124)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
