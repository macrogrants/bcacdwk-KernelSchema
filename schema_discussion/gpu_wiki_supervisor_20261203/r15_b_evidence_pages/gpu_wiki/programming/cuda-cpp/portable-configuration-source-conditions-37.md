# PORTABLE · 内核配置如何取值（37）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5ff9d6cca1ced"></a> `::sm90_generic_mixed_moe_gemm_kernelLauncher`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L125)

<a id="rule-901ac89a31a12"></a> `::sm90_generic_mixed_moe_gemm_kernelLauncher`。缩放项 `PackedScalesNum` 取 `get<2>(CTAShape{}) / group_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L108)

<a id="rule-90275b349fa0c"></a> `::smxx_clean_logits`。对齐要求 `kAlignment` 取 `16 / sizeof(logits_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/smxx_clean_logits.cuh#L19)

<a id="rule-41eec72c3690b"></a> `::stage2_kernel`。线程数 `kThreadsPerBlock2` 取 `kNmax * kMaxTopK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L307)

<a id="rule-4805a9d02ead2"></a> `::static_kernel`。tile 配置 `items_per_tile` 取 `active_policy_t::items_per_thread * block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_for_each.cuh#L120)

<a id="rule-3e7ea7d58c3f5"></a> `::static_kernel`。线程数 `block_threads` 取 `active_policy_t::block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_for_each.cuh#L119)

<a id="rule-c2fda6a1abbf3"></a> `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint4, uint64_t> cvt_warp_fp16_to_mxfp8`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。线程数 `CVT_NUM_THREADS_PER_SF` 取 `SF_VEC_SIZE / CVT_ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L868)

<a id="rule-1bf29d9c91150"></a> `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint64_t, uint32_t> cvt_warp_fp16_to_fp4`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。线程数 `CVT_NUM_THREADS_PER_SF` 取 `SF_VEC_SIZE / CVT_ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L456)

<a id="rule-68475fbb84c3f"></a> `::stem_oam_gemm_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `kSamplePerBlock` 取 `kStemBlockSize / kStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L713)

<a id="rule-a065f118de850"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。warp 配置 `iwarp` 取 `threadIdx.x / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L198)

<a id="rule-96718a8133c0c"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `kSamplePerBlock` 取 `kStemBlockSize / kStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L178)

<a id="rule-67967972b468a"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `num_stem_blocks_req` 取 `k_padded_len / kStemBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L203)

<a id="rule-31f2530b1a9d5"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `physical_block_number` 取 `block_ids[ibatch * max_blocks_per_req + page_idx]`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L251)

<a id="rule-60516e14e08a4"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `physical_block_number` 取 `block_ids[ibatch * max_blocks_per_req + page_idx]`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L293)

<a id="rule-fc1817939ee18"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `stem_block_idx` 取 `blockIdx.x`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L195)

<a id="rule-a6575dd9417f7"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。线程布局 `kElemsPerThread_K` 取 `kDimQK / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L179)

<a id="rule-53c8223d96bb1"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。线程布局 `kElemsPerThread_V` 取 `kDimV / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L180)

<a id="rule-bf7518a969c9f"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。缩放项 `kRowsPerScaleChunk` 取 `kDimV / static_cast<int>(sizeof(float))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L184)

<a id="rule-f53eb1cc7014b"></a> `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_，条件分支 (global_row < kv_len)`。块配置 `phys_block` 取 `block_ids[ibatch * max_blocks_per_req + page_idx]`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L221)

<a id="rule-be722d68c807b"></a> `::stem_prep_paged_kv_qpertoken_perhead_kvpertensor_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。warp 配置 `iwarp` 取 `threadIdx.x / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L54)

<a id="rule-76c8140de263d"></a> `::stem_prep_paged_kv_qpertoken_perhead_kvpertensor_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `kSamplePerBlock` 取 `kStemBlockSize / kStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L40)

<a id="rule-b6ef46be0174a"></a> `::stem_prep_paged_kv_qpertoken_perhead_kvpertensor_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `num_stem_blocks_req` 取 `k_padded_len / kStemBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L59)

<a id="rule-c699a18112ab5"></a> `::stem_prep_paged_kv_qpertoken_perhead_kvpertensor_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `physical_block_number` 取 `block_ids[ibatch * max_blocks_per_req + page_idx]`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L85)

<a id="rule-590e7cd4bf15d"></a> `::stem_prep_paged_kv_qpertoken_perhead_kvpertensor_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `physical_block_number` 取 `block_ids[ibatch * max_blocks_per_req + page_idx]`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L131)

<a id="rule-babade08f9ea0"></a> `::stem_prep_paged_kv_qpertoken_perhead_kvpertensor_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `stem_block_idx` 取 `blockIdx.x`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L51)

<a id="rule-d2caa207ba3ab"></a> `::stem_prep_paged_kv_qpertoken_perhead_kvpertensor_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。线程布局 `kElemsPerThread_K` 取 `kDimQK / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L41)

<a id="rule-c93444a958e8e"></a> `::stem_prep_paged_kv_qpertoken_perhead_kvpertensor_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。线程布局 `kElemsPerThread_V` 取 `kDimV / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L42)

<a id="rule-1f7df8deda97d"></a> `::stem_prep_varlen_kv_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。warp 配置 `iwarp` 取 `threadIdx.x / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L349)

<a id="rule-b997fda2a3328"></a> `::stem_prep_varlen_kv_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `kSamplePerBlock` 取 `kStemBlockSize / kStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L336)

<a id="rule-50f472f47cac6"></a> `::stem_prep_varlen_kv_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `num_stem_blocks_req` 取 `k_padded_len / kStemBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L354)

<a id="rule-f356c2c7df329"></a> `::stem_prep_varlen_kv_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `stem_block_idx` 取 `blockIdx.x`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L346)

<a id="rule-0cd5c16bf9a22"></a> `::stem_prep_varlen_kv_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。线程布局 `kElemsPerThread_K` 取 `kDimQK / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L337)

<a id="rule-82078a0a87c92"></a> `::stem_prep_varlen_kv_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。线程布局 `kElemsPerThread_V` 取 `kDimV / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L338)

<a id="rule-dc92984fd61d1"></a> `::stem_prep_varlen_q_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。warp 配置 `iwarp` 取 `threadIdx.x / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L581)

<a id="rule-654980e756b00"></a> `::stem_prep_varlen_q_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `kSamplePerBlock` 取 `kStemBlockSize / kStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L568)

<a id="rule-1c60eb73bdf48"></a> `::stem_prep_varlen_q_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `num_q_blocks_req` 取 `q_padded_len / kStemBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L586)

<a id="rule-a3f609441c944"></a> `::stem_prep_varlen_q_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `q_block_idx` 取 `blockIdx.x`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L578)

<a id="rule-9f250683e0ce2"></a> `::stem_prep_varlen_q_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。线程布局 `kElemsPerThread` 取 `kDimQK / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L569)

<a id="rule-a16b80d68b804"></a> `::stem_prep_varlen_q_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_，条件分支 (kIsPerTensorQscale)，前项的 else 分支`。块配置 `block_start_idx` 取 `q_block_idx * kStemBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L599)

<a id="rule-43a34c25470cc"></a> `::stem_tpd_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。warp 配置 `iwarp` 取 `threadIdx.x / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1148)

<a id="rule-3491cd768db1d"></a> `::stem_tpd_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。参与组或分组 `warp_in_group` 取 `(kWPR == 1) ? 0 : (iwarp % kWPR)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1152)

<a id="rule-d6a7e92c0aa55"></a> `::stem_tpd_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `ki_blocks` 取 `(kv_seq_lens[ireq] + block_size - 1) / block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1160)

<a id="rule-b65ae4957acb5"></a> `::stem_tpd_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `prompt_kv_blocks` 取 `(num_prompt_tokens[ireq] + block_size - 1) / block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1161)

<a id="rule-9e9d4a0f28d26"></a> `::stem_tpd_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `qi_blocks` 取 `(q_seq_lens[ireq] + block_size - 1) / block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1159)

<a id="rule-57e0eb282defb"></a> `::stem_tpd_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。线程数 `kThreadsPerRow` 取 `kWPR * 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1144)

<a id="rule-a2e8c184ceb61"></a> `::store_old_B`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_N` 取 `SmemT::NPREDICTED_PAD_MMA_N`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1624)

<a id="rule-c09ebba18c2d3"></a> `::store_old_x`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1555)

<a id="rule-3cfc8963a8a22"></a> `::strided_batch_gemm_dispatch`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1574)

<a id="rule-f81e704cb4d14"></a> `::strided_batch_gemm_dispatch_sm89`。流水级数 `Stages` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1605)

<a id="rule-4ef274fe4951c"></a> `::strided_batch_gemm_dispatch_sm89`。线程布局 `kThreadCount` 取 `KT::kThreadCount`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1613)

<a id="rule-073fbf3d7337c"></a> `::sync_fetch_qkv_frags_s2r`。分支 `条件分支 (kTrans)`。warp 配置 `warp_smem_d` 取 `warp_tile_id * kMmaAtomN`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L235)

<a id="rule-a1a58c3db65c4"></a> `::sync_fetch_qkv_frags_s2r`。分支 `条件分支 (kTrans)，前项的 else 分支，条件分支 (kNumRegs == 4)`。warp 配置 `warp_smem_Br` 取 `mma_tile_id * (kMmaAtomM)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L253)

<a id="rule-e019d78aaf0f5"></a> `::sync_fetch_qkv_frags_s2r`。分支 `条件分支 (kTrans)，前项的 else 分支，条件分支 (kNumRegs == 4)，前项的 else 分支`。warp 配置 `warp_smem_Bc` 取 `warp_tile_id * kMmaAtomN`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L271)

<a id="rule-801e03ff271a9"></a> `::sync_store_lse_r2g`。分支 `条件分支 (lane_id % 4 == 0)`。warp 配置 `row_in_warp` 取 `lane_id / 4`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L1066)

<a id="rule-4e426bc92c245"></a> `::sync_store_o_r2g`。分支 `条件分支 (lane_id % 4 == 0)`。warp 配置 `store_warp_regs_O_Br` 取 `mma_tile_id * (kMmaAtomM)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L1134)

<a id="rule-98c9e50787407"></a> `::sync_store_o_r2g`。分支 `条件分支 (lane_id % 4 == 0)`。warp 配置 `store_warp_regs_O_d` 取 `j * kMmaAtomN`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L1140)

<a id="rule-8124f1d4b63b9"></a> `::test`。线程数 `block_threads` 取 `nominal_block_threads / sizeof(int)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/tune.pass.cpp#L66)

<a id="rule-4f6f26322b3be"></a> `::test`。线程数 `nominal_block_threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/tune.pass.cpp#L65)

<a id="rule-c1c0e2ebee2a2"></a> `::test_context_resources`。流配置 `num_stream_resources` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/context/context_resource_test.cu#L117)

<a id="rule-9600ca11051fe"></a> `::test_flash_attn`。MMA 组织 `kMmaAtomM` 取 `16, kMmaAtomN = 8, kMmaAtomK = 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3701)

<a id="rule-e7a4a6bfd91e2"></a> `::test_flash_attn`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3705)

<a id="rule-b3da1411b56dc"></a> `::test_flash_attn`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3703)

<a id="rule-80bb47cdb095e"></a> `::test_flash_attn`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3704)

<a id="rule-396c23814f02a"></a> `::test_flash_attn`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3702)

<a id="rule-1ffce368779f7"></a> `::test_flash_attn`。tile 配置 `kValTileHeadDimV` 取 `kHeadDim / (8 * kMmaTileHeadDimV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3709)

<a id="rule-927193e9e07c4"></a> `::test_flash_attn`。tile 配置 `kValTileSeqLenK` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3707)

<a id="rule-b1d21cd4b08fd"></a> `::test_flash_attn`。tile 配置 `kValTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3708)

<a id="rule-3ff7e967dc47d"></a> `::test_flash_attn`。tile 配置 `kValTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3706)

<a id="rule-605ca18ac3206"></a> `::test_mmd`。数量 `num_samples` 取 `1000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/uniformity.pass.cpp#L246)

<a id="rule-9c77c01bce30c"></a> `::test_select_pipeline`。流水级数 `stages_count` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_thread_scope_generic.h#L91)

<a id="rule-0c8ac2f533abe"></a> `::test_softmax`。线程数 `NUM_THREADS` 取 `256`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2929)

<a id="rule-900990f1ce83b"></a> `::transform_kernel_ldgsts`。尺寸 `tile_size` 取 `block_threads * num_elem_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L583)

<a id="rule-d92b99187844d"></a> `::transform_kernel_prefetch`。尺寸 `tile_size` 取 `block_threads * num_elem_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L118)

<a id="rule-3636b65fda6aa"></a> `::transform_kernel_prefetch`。线程数 `block_threads` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L117)

<a id="rule-10621086b9f34"></a> `::transform_kernel_ublkcp`。tile 配置 `tile_padding` 取 `::cuda::std::max(bulk_copy_alignment, max_alignment)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L736)

<a id="rule-da6b041338669"></a> `::transform_kernel_ublkcp`。尺寸 `tile_size` 取 `block_threads * num_elem_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L780)

<a id="rule-807204e82ed9f"></a> `::transform_kernel_vectorized`。对齐要求 `output_array_alignment` 取 `can_vectorize_store ? sizeof(output_t) * vec_size : alignof(result_t)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L266)

<a id="rule-5c03ae987f334"></a> `::transform_kernel_vectorized`。尺寸 `tile_size` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L232)

<a id="rule-b7f34e0bc39fe"></a> `::transpose_and_pack_fp32_into_ue8m0`。坐标布局 `kNumPsumLayoutElems` 取 `kUsePsumLayout ? math::constexpr_align(kNumPsumGroups * 2, 4u) : 0`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/smxx_layout.cuh#L69)

<a id="rule-26dfa4c0371fb"></a> `::twoshotAllreduceKernel`。线程布局 `kELTS_PER_THREAD` 取 `sizeof(PackedType) / sizeof(T)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L1123)

<a id="rule-2a38327de4e7e"></a> `::twoshotAllreduceKernel`。线程布局 `kELTS_PER_THREAD` 取 `sizeof(PackedType) / sizeof(T)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.cu#L20)

<a id="rule-3458be39c0238"></a> `::update_grouped_tma`。分支 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_，条件分支 (kAssignTask)，条件分支 (kTileM == 8)，条件分支 (igroup > num_group)`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L113)

<a id="rule-54e8d8c15bb2f"></a> `::update_mask_buffer`。线程数 `kNumThreads` 取 `32`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1104)

<a id="rule-4c154d04eeb81"></a> `::update_state_async_horizontal`。tile 配置 `elemsPerTileMember` 取 `sramReadsPerThreadPerTile * stateValuesPerBank`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L159)

<a id="rule-1bf64effcc483"></a> `::update_state_async_horizontal`。tile 配置 `elemsPerTile` 取 `elemsPerTileMember * lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L160)

<a id="rule-5273d466c2c2c"></a> `::update_state_async_horizontal`。tile 配置 `numTiles` 取 `stateValuesPerThread / elemsPerTileMember`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L161)

<a id="rule-55ad0fbb600f9"></a> `::update_state_async_horizontal`。tile 配置 `pairsPerTileMember` 取 `elemsPerTileMember / 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L167)

<a id="rule-14ffa588b9897"></a> `::update_state_async_horizontal`。warp 配置 `rowsPerWarp` 取 `async_horiz::ROWS_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L150)

<a id="rule-cff80cb16ff9c"></a> `::update_state_async_horizontal`。线程布局 `sramReadsPerThreadPerTile` 取 `numBanks / lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L158)

<a id="rule-1df484586f8b9"></a> `::update_state_async_horizontal`。线程布局 `stateValuesPerThread` 取 `DSTATE_PADDED / lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L153)

<a id="rule-3d803d2cc8c7d"></a> `::update_state_async_horizontal`。分支 `条件分支 (DIM_PER_CTA >= warpSize)`。线程布局 `elemsPerThreadEpilogue` 取 `DIM_PER_CTA / warpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L330)

<a id="rule-35d73324ca7e4"></a> `::update_state_simple`。tile 配置 `elemsPerTileMember` 取 `sramReadsPerThreadPerTile * stateValuesPerBank`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L294)

<a id="rule-be37d8e4d3336"></a> `::update_state_simple`。tile 配置 `elemsPerTile` 取 `elemsPerTileMember * lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L295)

<a id="rule-7782dd2298ac9"></a> `::update_state_simple`。tile 配置 `numTiles` 取 `stateValuesPerThread / elemsPerTileMember`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L296)

<a id="rule-afa0dc8df9909"></a> `::update_state_simple`。tile 配置 `pairsPerTileMember` 取 `elemsPerTileMember / 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L302)

<a id="rule-1d7bf6a68c0b5"></a> `::update_state_simple`。warp 配置 `rowsPerWarp` 取 `simple_horiz::ROWS_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L285)

<a id="rule-28cccecaae0fe"></a> `::update_state_simple`。流水级数 `STATE_STAGES` 取 `(numPasses == 1) ? 1 : 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L348)

<a id="rule-559eb58a7c09b"></a> `::update_state_simple`。线程布局 `sramReadsPerThreadPerTile` 取 `numBanks / lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L293)

<a id="rule-72340bd361118"></a> `::update_state_simple`。线程布局 `stateValuesPerThread` 取 `DSTATE_PADDED / lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L288)

<a id="rule-46762594e0049"></a> `::update_state_simple`。缩放项 `scaleState` 取 `!std::is_same_v<state_scale_t, void>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L283)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
