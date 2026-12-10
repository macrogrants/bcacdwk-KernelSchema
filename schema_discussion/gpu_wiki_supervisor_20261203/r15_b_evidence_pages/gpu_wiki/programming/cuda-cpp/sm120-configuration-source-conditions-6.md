# SM120 · 内核配置如何取值（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-95c06f62c02d6"></a> `::mma`。块配置 `N_BLOCK_MAX` 取 `size<1>(tCrB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1181)

<a id="rule-f51a0a645a302"></a> `::mma`。块配置 `N_BLOCK_MAX` 取 `size<1>(tCrB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L856)

<a id="rule-544694e4a41db"></a> `::mma`。块配置 `N_BLOCK_MAX` 取 `size<1>(tCrB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L856)

<a id="rule-2558dac8289cb"></a> `::mma`。块配置 `N_BLOCK_MAX` 取 `size<1>(tCrB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L856)

<a id="rule-ab44b7a07831a"></a> `::mxfp8_gemm_sm120_impl`。对齐要求 `alignment` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mxfp8_gemm_cutlass_sm120.cu#L161)

<a id="rule-b38dcf59456a7"></a> `::prefill_mg_impl`。tile 配置 `h_tile` 取 `blockIdx.x % REPLICATE_H`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L687)

<a id="rule-ebc85e422cfad"></a> `::prefill_mg_impl`。warp 配置 `warp_rank` 取 `threadIdx.x / 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L721)

<a id="rule-456005e2aed6a"></a> `::prefill_mg_impl`。分支 `条件分支 (wy == 2)，前项的 else 分支`。warp 配置 `mwarp` 取 `warp_rank`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L834)

<a id="rule-180822dab8759"></a> `::prefill_mg_impl`。分支 `条件分支 (wy == 2)，前项的 else 分支`。步幅 `BF16_STAGING_STRIDE` 取 `D_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L1547)

<a id="rule-0ee283a9c094a"></a> `::prefill_mg_impl`。分支 `条件分支 (wy == 2)，前项的 else 分支`。步幅 `h_stride` 取 `D_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L1548)

<a id="rule-5e8b0985f17c2"></a> `::prefill_mg_impl`。分支 `条件分支 (wy == 2)，前项的 else 分支`。步幅 `token_stride` 取 `(size_t)NUM_HEADS * D_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L1549)

<a id="rule-d67d5d7eed309"></a> `::run_mha_fwd_`。分支 `条件分支 (Headdim == 64 &#124;&#124; Headdim == 128)`。块配置 `kBlockN` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/api/launcher.h#L135)

<a id="rule-950f34c328f3c"></a> `::run_mha_fwd_`。分支 `条件分支 (Headdim == 64 &#124;&#124; Headdim == 128)`。流水级数 `kStages` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/api/launcher.h#L134)

<a id="rule-b4e76306a1364"></a> `::scaled_fp4_quant`。块配置 `BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L361)

<a id="rule-e9bae97f37431"></a> `::scaled_fp4_quant`。步幅 `stride_bz_input` 取 `input.stride(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L381)

<a id="rule-e8d7bb5fe0c05"></a> `::scaled_fp4_quant`。步幅 `stride_bz_output_sf` 取 `output_sf.stride(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L383)

<a id="rule-e1da89285447b"></a> `::scaled_fp4_quant`。步幅 `stride_bz_output` 取 `output.stride(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L382)

<a id="rule-be10fd57969bf"></a> `::scaled_fp4_quant_kernel`。块配置 `token_block_id` 取 `blockIdx.x`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L119)

<a id="rule-bee154f4a5e75"></a> `::scaled_fp4_quant_kernel`。线程数 `NUM_THREADS_PER_TOKEN` 取 `head_dim / CVT_FP4_ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L126)

<a id="rule-892de541433c5"></a> `::scaled_fp4_quant_permute`。块配置 `BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L434)

<a id="rule-89d039a17b051"></a> `::scaled_fp4_quant_permute`。块配置 `BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L497)

<a id="rule-beac7110a551c"></a> `::scaled_fp4_quant_permute`。步幅 `stride_bz_input` 取 `input.stride(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L454)

<a id="rule-196b57c666d0f"></a> `::scaled_fp4_quant_permute`。步幅 `stride_bz_output_sf` 取 `output_sf.stride(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L456)

<a id="rule-e558dc2bc7910"></a> `::scaled_fp4_quant_permute`。步幅 `stride_bz_output` 取 `output.stride(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L455)

<a id="rule-a7efdc2f3a1a5"></a> `::scaled_fp4_quant_trans`。块配置 `BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L513)

<a id="rule-1e0ea3cbb7804"></a> `::scaled_fp4_quant_trans`。步幅 `stride_bz_input` 取 `input.stride(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L533)

<a id="rule-b3724c8b0bd4f"></a> `::scaled_fp4_quant_trans`。步幅 `stride_bz_output_sf` 取 `output_sf.stride(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L535)

<a id="rule-ff14454948a23"></a> `::scaled_fp4_quant_trans`。步幅 `stride_bz_output` 取 `output.stride(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L534)

<a id="rule-f4b4a02b085ea"></a> `::scaled_fp4_quant_trans_kernel`。块配置 `token_block_id` 取 `blockIdx.x`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L240)

<a id="rule-a4d4a79f5070e"></a> `::scaled_fp4_quant_trans_kernel`。线程数 `NUM_THREADS_PER_SEQ` 取 `BLOCK_SIZE / CVT_FP4_ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L248)

<a id="rule-871778aaa49ee"></a> `::scaled_fp4_quant_trans_kernel`。线程数 `NUM_THREADS_PER_TOKEN` 取 `head_dim / CVT_FP4_ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L247)

<a id="rule-bbafd38f9128c"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L88)

<a id="rule-591e9064bd2e5"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L88)

<a id="rule-5c5fed0245131"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L88)

<a id="rule-016524168df2c"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L89)

<a id="rule-e94107d7a897c"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L89)

<a id="rule-644418c56faee"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L89)

<a id="rule-b638eb2aac980"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(cutlass::arch::ClusterBarrier) * 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L82)

<a id="rule-46b4fa4c9de55"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(cutlass::arch::ClusterBarrier) * 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L82)

<a id="rule-ceb452729aaa4"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(cutlass::arch::ClusterBarrier) * 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L82)

<a id="rule-423ba2e3684dc"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。流水级数 `stages_b15` 取 `(CapacityBytes - carveout_bytes) / stage_bytes_b15`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L115)

<a id="rule-1fbcd748d3485"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。流水级数 `stages_b15` 取 `(CapacityBytes - carveout_bytes) / stage_bytes_b15`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L115)

<a id="rule-0fedc9ce3e846"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。流水级数 `stages_b15` 取 `(CapacityBytes - carveout_bytes) / stage_bytes_b15`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L115)

<a id="rule-0758dea3a1c94"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。流水级数 `stages` 取 `(CapacityBytes - carveout_bytes) / stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L98)

<a id="rule-e036de4287a5f"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。流水级数 `stages` 取 `(CapacityBytes - carveout_bytes) / stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L98)

<a id="rule-ce11b5500e262"></a> `::sm120_compute_stage_count_or_override_blockscaled_sparse`。流水级数 `stages` 取 `(CapacityBytes - carveout_bytes) / stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L98)

<a id="rule-c8ec7faf10095"></a> `::sm120_compute_stage_count_or_override_blockwise`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(MainloopPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L78)

<a id="rule-9e60256d3fdf0"></a> `::sm120_compute_stage_count_or_override_blockwise`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(MainloopPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L78)

<a id="rule-33eaa8910a798"></a> `::sm120_compute_stage_count_or_override_blockwise`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementScalar>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L77)

<a id="rule-02c3cad439d88"></a> `::sm120_compute_stage_count_or_override_blockwise`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementScalar>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L77)

<a id="rule-2d67441a80dac"></a> `::sm120_compute_stage_count_or_override_sparse`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(cutlass::arch::ClusterBarrier) * 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L79)

<a id="rule-ab873e6cdbdde"></a> `::sm120_compute_stage_count_or_override_sparse`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(cutlass::arch::ClusterBarrier) * 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L79)

<a id="rule-fb3ed5cc2c266"></a> `::sm120_compute_stage_count_or_override_sparse`。流水级数 `stages_b15` 取 `(CapacityBytes - carveout_bytes) / stage_bytes_b15`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L109)

<a id="rule-a48f6e6b65ab4"></a> `::sm120_compute_stage_count_or_override_sparse`。流水级数 `stages_b15` 取 `(CapacityBytes - carveout_bytes) / stage_bytes_b15`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L109)

<a id="rule-a26fffbe595cf"></a> `::sm120_compute_stage_count_or_override_sparse`。流水级数 `stages` 取 `(CapacityBytes - carveout_bytes) / stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L92)

<a id="rule-53cf035a48d33"></a> `::sm120_compute_stage_count_or_override_sparse`。流水级数 `stages` 取 `(CapacityBytes - carveout_bytes) / stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L92)

<a id="rule-bf423cdad2753"></a> `::sm120_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(TileShapeMNK{}), EpilogueTileMN{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L83)

<a id="rule-4b23b894dfbe8"></a> `::sm120_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(TileShapeMNK{}), EpilogueTileMN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L83)

<a id="rule-2c3e763b30be5"></a> `::sm120_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(TileShapeMNK{}), EpilogueTileMN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L83)

<a id="rule-4a8d26802050b"></a> `::sm120_get_tma_dispatch_policy`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L86)

<a id="rule-3cc154d9a284e"></a> `::sm120_get_tma_dispatch_policy`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L86)

<a id="rule-46ba381428fab"></a> `::sm120_get_tma_dispatch_policy`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L86)

<a id="rule-db3f11663991a"></a> `::sm120_get_tma_dispatch_policy`。参与组或分组 `NumEpilogueWarpGroups` 取 `GetNumEpilogueWarpGroups<Schedule>::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L105)

<a id="rule-030759c966f09"></a> `::sm120_get_tma_dispatch_policy`。参与组或分组 `NumEpilogueWarpGroups` 取 `GetNumEpilogueWarpGroups<Schedule>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L105)

<a id="rule-06646479f2526"></a> `::sm120_get_tma_dispatch_policy`。参与组或分组 `NumEpilogueWarpGroups` 取 `GetNumEpilogueWarpGroups<Schedule>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L105)

<a id="rule-16a5db50dc731"></a> `::sm120_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `(IsFP6 && IsRowMajorD) ? 1 : cute::min(EpiTiles, 2)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L99)

<a id="rule-da0047e36562e"></a> `::sm120_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `(IsFP6 && IsRowMajorD) ? 1 : cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L99)

<a id="rule-5db347280cbe3"></a> `::sm120_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `(IsFP6 && IsRowMajorD) ? 1 : cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L99)

<a id="rule-928c63285288d"></a> `::sparse_mla_decode_dsv3_2_kernel`。tile 配置 `QUANT_TILE` 取 `KV::QUANT_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L134)

<a id="rule-995a2ac01ecfa"></a> `::sparse_mla_decode_dsv3_2_kernel`。warp 配置 `NT_PER_WARP_XV` 取 `V_CHUNK / 8 / DSV3_2_N_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L180)

<a id="rule-a3b52873baeee"></a> `::sparse_mla_decode_dsv3_2_kernel`。warp 配置 `warp_first_cand_xv` 取 `warp_id * DSV3_2_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L527)

<a id="rule-65d8cac8ef124"></a> `::sparse_mla_decode_dsv3_2_kernel`。warp 配置 `warp_first_cand_xv` 取 `warp_id * DSV3_2_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L562)

<a id="rule-45ce29d8deb63"></a> `::sparse_mla_decode_dsv3_2_kernel`。warp 配置 `warp_first_cand` 取 `warp_id * DSV3_2_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L316)

<a id="rule-0125f0d7c31e2"></a> `::sparse_mla_decode_dsv3_2_kernel`。warp 配置 `warp_first_cand` 取 `warp_id * DSV3_2_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L353)

<a id="rule-e619f27dda318"></a> `::sparse_mla_decode_dsv3_2_kernel`。warp 配置 `warp_first_cand` 取 `warp_id * DSV3_2_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L379)

<a id="rule-4bd80922e3e45"></a> `::sparse_mla_decode_dsv3_2_kernel`。warp 配置 `warp_id` 取 `threadIdx.x / 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L163)

<a id="rule-e031500560e3a"></a> `::sparse_mla_decode_dsv3_2_kernel`。块配置 `block_idx_g` 取 `idx / pbs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L244)

<a id="rule-7b23ed8775a3c"></a> `::sparse_mla_decode_dsv3_2_kernel`。块配置 `h_block_idx` 取 `blockIdx.y`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L150)

<a id="rule-6bbc4039789ea"></a> `::sparse_mla_decode_dsv3_2_kernel`。步幅 `KV_SMEM_STRIDE` 取 `KV::KV_SMEM_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L137)

<a id="rule-9086a851f8fcc"></a> `::sparse_mla_decode_dsv3_2_kernel`。步幅 `Q_NOPE_STRIDE` 取 `KV::Q_NOPE_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L136)

<a id="rule-7f576e12d34fe"></a> `::sparse_mla_decode_dsv3_2_kernel`。步幅 `W_FP8_STRIDE` 取 `DSV3_2_BI + 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L182)

<a id="rule-c8b61b0bcbde4"></a> `::sparse_mla_decode_dsv3_2_kernel`。缩放项 `NUM_SCALES` 取 `KV::NUM_SCALES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L135)

<a id="rule-5f3f8cbecb740"></a> `::sparse_mla_decode_dsv3_2_kernel`。缩放项 `SCALE_BYTES_PER_TOKEN` 取 `KV::SCALE_BYTES_PER_TOKEN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L138)

<a id="rule-981abeea87401"></a> `::sparse_mla_decode_dsv4_kernel`。tile 配置 `QUANT_TILE` 取 `KV::QUANT_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L143)

<a id="rule-56e232fea76d1"></a> `::sparse_mla_decode_dsv4_kernel`。tile 配置 `ROPE_N_TILES` 取 `ROPE_DIMS_PER_WARP / 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L199)

<a id="rule-d4c0cc97af3cf"></a> `::sparse_mla_decode_dsv4_kernel`。warp 配置 `NT_PER_WARP_XV` 取 `V_CHUNK / 8 / DSV4_N_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L195)

<a id="rule-317b564881eec"></a> `::sparse_mla_decode_dsv4_kernel`。warp 配置 `ROPE_DIMS_PER_WARP` 取 `D_ROPE_C / DSV4_N_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L198)

<a id="rule-6e0d2e26d92eb"></a> `::sparse_mla_decode_dsv4_kernel`。warp 配置 `warp_first_cand_xv` 取 `warp_id * DSV4_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L600)

<a id="rule-77c17da848b31"></a> `::sparse_mla_decode_dsv4_kernel`。warp 配置 `warp_first_cand_xv` 取 `warp_id * DSV4_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L630)

<a id="rule-fd731f77c1131"></a> `::sparse_mla_decode_dsv4_kernel`。warp 配置 `warp_first_cand` 取 `warp_id * DSV4_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L378)

<a id="rule-7cacdf24efae8"></a> `::sparse_mla_decode_dsv4_kernel`。warp 配置 `warp_first_cand` 取 `warp_id * DSV4_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L408)

<a id="rule-ddb326c940462"></a> `::sparse_mla_decode_dsv4_kernel`。warp 配置 `warp_first_cand` 取 `warp_id * DSV4_ENTRIES_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L436)

<a id="rule-c41677ef11366"></a> `::sparse_mla_decode_dsv4_kernel`。warp 配置 `warp_id` 取 `threadIdx.x / 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L178)

<a id="rule-15dd68876293c"></a> `::sparse_mla_decode_dsv4_kernel`。块配置 `block_idx_g` 取 `idx / section_pbs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L300)

<a id="rule-d8e6c9791cd0f"></a> `::sparse_mla_decode_dsv4_kernel`。块配置 `h_block_idx` 取 `blockIdx.y`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L155)

<a id="rule-9ecaf98839224"></a> `::sparse_mla_decode_dsv4_kernel`。步幅 `IO_STRIDE` 取 `D_NOPE + D_ROPE_C * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L148)

<a id="rule-1d6178d570aea"></a> `::sparse_mla_decode_dsv4_kernel`。步幅 `KV_SMEM_STRIDE` 取 `KV::KV_SMEM_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L146)

<a id="rule-7ccc1fadbca83"></a> `::sparse_mla_decode_dsv4_kernel`。步幅 `Q_NOPE_STRIDE` 取 `KV::Q_NOPE_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L145)

<a id="rule-5e92e8799f773"></a> `::sparse_mla_decode_dsv4_kernel`。步幅 `W_FP8_STRIDE` 取 `DSV4_BI + 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L197)

<a id="rule-62af5ff9747eb"></a> `::sparse_mla_decode_dsv4_kernel`。缩放项 `NUM_SCALES` 取 `KV::NUM_SCALES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L144)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
