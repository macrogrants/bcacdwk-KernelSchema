# PORTABLE · 内核配置如何取值（52）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b63f4adaf578c"></a> `EpilogueWithAbsMax::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L786)

<a id="rule-f9f7de6f97e27"></a> `EpilogueWithAbsMax::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L785)

<a id="rule-21e2ac45edceb"></a> `EpilogueWithBroadcast`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L313)

<a id="rule-11426efc605dc"></a> `EpilogueWithBroadcast`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1085)

<a id="rule-a1654c50c16fb"></a> `EpilogueWithBroadcast`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L313)

<a id="rule-2c01e14681b07"></a> `EpilogueWithBroadcast`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1085)

<a id="rule-fbb26a5034be7"></a> `EpilogueWithBroadcast`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L312)

<a id="rule-e3e8cae36c5c4"></a> `EpilogueWithBroadcast`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1084)

<a id="rule-d435ec9839465"></a> `EpilogueWithBroadcast`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L312)

<a id="rule-e9835eede089a"></a> `EpilogueWithBroadcast`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1084)

<a id="rule-a0c6547b8804e"></a> `EpilogueWithReduction::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L609)

<a id="rule-04fefb92ff934"></a> `EpilogueWithReduction::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L605)

<a id="rule-b4ee5a7cd52f6"></a> `EpilogueWithReduction::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L605)

<a id="rule-aa0a077e832b8"></a> `EpilogueWithReduction::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L605)

<a id="rule-8ed103449ad52"></a> `EpilogueWithReduction::compute_source_not_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L503)

<a id="rule-515cc06bb37fa"></a> `EpilogueWithReduction::compute_source_not_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L499)

<a id="rule-32d4f3aabd00c"></a> `EpilogueWithReduction::compute_source_not_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L499)

<a id="rule-52a35968dd9fe"></a> `EpilogueWithReduction::compute_source_not_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L499)

<a id="rule-84e00ce39c7df"></a> `EpilogueWithVisitor`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L221)

<a id="rule-544dc8e2d846e"></a> `EpilogueWithVisitor`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L221)

<a id="rule-4f17bc7485c6b"></a> `EpilogueWithVisitor`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L221)

<a id="rule-187989eff5a84"></a> `EpilogueWithVisitorCallbacks`。共享内存配置 `kSmemStageOffset` 取 `sizeof(Base::SharedStorage) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L143)

<a id="rule-40d5d1c38ea62"></a> `EpilogueWithVisitorCallbacks`。共享内存配置 `kSmemStageOffset` 取 `sizeof(Base::SharedStorage) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L143)

<a id="rule-c1b4b87d178d1"></a> `EpilogueWithVisitorCallbacks`。共享内存配置 `kSmemStageOffset` 取 `sizeof(Base::SharedStorage) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L143)

<a id="rule-e6cb4e0dfc827"></a> `EpilogueWithVisitorCallbacks`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L138)

<a id="rule-e42f36a7e2258"></a> `EpilogueWithVisitorCallbacks`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L138)

<a id="rule-e87c36581edff"></a> `EpilogueWithVisitorCallbacks`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L138)

<a id="rule-128187c2a02cb"></a> `EpilogueWithVisitorCallbacks`。计数 `kAccumulatorFragmentCount` 取 `AccumulatorTile::kElements / (kIterations * AccumulatorAccessType::kElements) / kPartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L144)

<a id="rule-4d7d4201607e7"></a> `EpilogueWithVisitorCallbacks`。计数 `kAccumulatorFragmentCount` 取 `AccumulatorTile::kElements / (kIterations * AccumulatorAccessType::kElements) / kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L144)

<a id="rule-23c100dc93a80"></a> `EpilogueWithVisitorCallbacks`。计数 `kAccumulatorFragmentCount` 取 `AccumulatorTile::kElements / (kIterations * AccumulatorAccessType::kElements) / kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L144)

<a id="rule-41e7b0c755247"></a> `FFPAAttnMeta.normalize_inputs`。分支 `scale is None`。缩放项 `self.attn_meta.scale` 取 `1.0 / math.sqrt(query.size(-1))`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L622)

<a id="rule-259fa1b2c7026"></a> `FMHAGrouped::iterative_softmax`。warp 配置 `kLinesPerWarp` 取 `kQueriesPerBlock / kNumWarpsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L904)

<a id="rule-1e48687633a5e"></a> `FMHAGrouped::iterative_softmax`。warp 配置 `kLinesPerWarp` 取 `kQueriesPerBlock / kNumWarpsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L904)

<a id="rule-6e0e884730fad"></a> `FP4Converter`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_`。线程布局 `ELTS_PER_THREAD` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L299)

<a id="rule-ce9cb9256e3bc"></a> `FP4Converter`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_`。线程数 `NUM_THREADS_PER_SF` 取 `SF_VEC_SIZE / ELTS_PER_THREAD_T`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L325)

<a id="rule-d1be7d4f0fcf8"></a> `FP4Converter`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_`。线程数 `THREADS_PER_WARP` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L301)

<a id="rule-c5288ee9bc345"></a> `FP4Moe.prepare_static_weights_for_kernel`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L431)

<a id="rule-46a58ca50a3b1"></a> `FP4Moe.prepare_static_weights_for_kernel`。缩放项 `gemm1_scales_fp4_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L465)

<a id="rule-d21a4a1aea922"></a> `FP4Moe.prepare_static_weights_for_kernel`。缩放项 `gemm2_scales_fp4_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L467)

<a id="rule-e72d2142f75de"></a> `FP4Moe.prepare_static_weights_for_kernel`。缩放项 `scale_c_fc2` 取 `1.0 / args_dequant.c_global_sf * (1.0 / args.gemm2_scales_global)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L597)

<a id="rule-a61eaf469572d"></a> `FP4Moe.prepare_static_weights_for_kernel`。缩放项 `scale_gate_fc1` 取 `1.0 / args.gemm1_scales_global * (1.0 / args.hidden_states_scale_global)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L594)

<a id="rule-ce3403a4368ff"></a> `FP4Moe.prepare_static_weights_for_kernel`。分支 `is_gated_activation(args.activation_type)`。缩放项 `scale_c_fc1` 取 `args_dequant.c_global_sf * (1.0 / args.gemm1_scales_global) * (1.0 / args.hidden_states_scale_global)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L585)

<a id="rule-c3374a148c977"></a> `FP4Moe.quantize_weights`。分支 `非（self.quant_mode == QuantMode.FP4_NVFP4_NVFP4）`。缩放项 `hidden_states_scale_global` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L358)

<a id="rule-ac0f3899e625e"></a> `FP8BlockScaleMoe.prepare_static_weights_for_kernel`。分支 `use_shuffled_weight`。tile 配置 `epilogue_tile_m` 取 `64 if self.fp8_quantization_type == QuantMode.FP8_BLOCK_SCALE_DEEPSEEK else 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1100)

<a id="rule-bd240e22387de"></a> `FP8BlockScaleMoe.prepare_static_weights_for_kernel`。分支 `use_shuffled_weight`。缩放项 `gemm1_scales_fp8_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1143)

<a id="rule-9a5a1f8c1bd06"></a> `FP8BlockScaleMoe.prepare_static_weights_for_kernel`。分支 `use_shuffled_weight`。缩放项 `gemm2_scales_fp8_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1144)

<a id="rule-a546883b7aff0"></a> `FP8BlockScaleMoe.prepare_static_weights_for_kernel`。分支 `use_shuffled_weight；self.fp8_quantization_type == QuantMode.FP8_BLOCK_SCALE_MXFP8`。缩放项 `gemm1_scales_fp8_interleaved` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1115)

<a id="rule-a2d5c4f430341"></a> `FP8BlockScaleMoe.prepare_static_weights_for_kernel`。分支 `use_shuffled_weight；weight_layout == WeightLayout.BlockMajorK`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1167)

<a id="rule-4a8a3e88ea598"></a> `FP8BlockScaleMoe.quantize_inputs.to_float8_blockwise`。tile 配置 `m_tile` 取 `block_size_m if is_blockm else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1019)

<a id="rule-c0f0c7745f0fc"></a> `FP8BlockScaleMoe.quantize_inputs.to_float8_blockwise`。tile 配置 `n_tile` 取 `block_size_n if is_blockn else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1020)

<a id="rule-69f6e4ee44437"></a> `FP8BlockScaleMoe.quantize_inputs.to_float8_blockwise`。块配置 `num_blocks_m` 取 `m // m_tile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1021)

<a id="rule-25625faaf1c49"></a> `FP8BlockScaleMoe.quantize_inputs.to_float8_blockwise`。块配置 `num_blocks_n` 取 `n // n_tile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1022)

<a id="rule-cc436153b47b7"></a> `FP8BlockScaleMoe.quantize_inputs.to_float8_blockwise`。缩放项 `scale` 取 `finfo.max / amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1044)

<a id="rule-c24a4e9dd961d"></a> `FP8BlockScaleMoe.quantize_weights`。分支 `self.fp8_quantization_type == QuantMode.FP8_BLOCK_SCALE_DEEPSEEK`。缩放项 `gemm1_scales` 取 `2 * torch.rand((num_experts, intermediate_size_factor * intermediate_size // 128, hidden_size // 128), device='cuda').to(torch.float)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L961)

<a id="rule-0f7fe145f899c"></a> `FP8BlockScaleMoe.quantize_weights`。分支 `self.fp8_quantization_type == QuantMode.FP8_BLOCK_SCALE_DEEPSEEK`。缩放项 `gemm2_scales` 取 `2 * torch.rand((num_experts, hidden_size // 128, intermediate_size // 128), device='cuda').to(torch.float)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L971)

<a id="rule-31c9f20535f69"></a> `FP8Converter`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_`。线程布局 `ELTS_PER_THREAD` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L392)

<a id="rule-be13ad7e5c484"></a> `FP8Converter`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_`。线程数 `NUM_THREADS_PER_SF` 取 `SF_VEC_SIZE / ELTS_PER_THREAD_T`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L415)

<a id="rule-a66386e33b113"></a> `FP8Converter`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_`。线程数 `THREADS_PER_WARP` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L394)

<a id="rule-7a7212c1e99ad"></a> `FP8GemmConfig`。tile 配置 `kTileK` 取 `kTileK_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L41)

<a id="rule-4e12b5b25c5bf"></a> `FP8GemmConfig`。tile 配置 `kTileM` 取 `kTileM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L39)

<a id="rule-221339fe7f1a6"></a> `FP8GemmConfig`。tile 配置 `kTileN` 取 `kTileN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L40)

<a id="rule-23df2e88fa6cc"></a> `FP8PerTensorMoe.prepare_static_weights_for_kernel`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1403)

<a id="rule-9531762b74b50"></a> `FP8PerTensorMoe.prepare_static_weights_for_kernel`。缩放项 `scale_c_fc2` 取 `1.0 / args_dequant.c_global_sf * (1.0 / args.gemm2_scales_global)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1461)

<a id="rule-5eabdb9500922"></a> `FP8PerTensorMoe.prepare_static_weights_for_kernel`。缩放项 `scale_gate_fc1` 取 `1.0 / args.gemm1_scales_global * (1.0 / args.hidden_states_scale_global)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1458)

<a id="rule-ca19b32049a6d"></a> `FP8PerTensorMoe.prepare_static_weights_for_kernel`。分支 `is_gated_activation(args.activation_type)`。缩放项 `scale_c_fc1` 取 `args_dequant.c_global_sf * (1.0 / args.gemm1_scales_global) * (1.0 / args.hidden_states_scale_global)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1449)

<a id="rule-e7987a1a4f8da"></a> `FilteredTopKTraits`。分支 `编译分支 FLASHINFER_TOPK_CUH_`。线程数 `FILTERED_TOPK_BLOCK_THREADS` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L2308)

<a id="rule-e2417dd888f0b"></a> `FineGrainedScaleZeroIterator<Shape_, Element_, layout::RowMajor, 0, Alignment_>`。线程数 `THREADS_PER_ROW` 取 `Shape::kColumn / kAlignment`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/transform/threadblock/fine_grained_scale_zero_iterator.h#L149)

<a id="rule-035c77ae207f2"></a> `FlashAttnConfig`。warp 数 `NWarpsPerSM` 取 `NWarpsPerSM_`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L29)

<a id="rule-a303b699bb3b8"></a> `FlashAttnConfig`。块配置 `BlockKV` 取 `BlockKV_`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L33)

<a id="rule-c429bbfc46b10"></a> `FlashAttnConfig`。块配置 `BlockQO` 取 `BlockQO_`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L32)

<a id="rule-a19328facc674"></a> `FlashAttnConfig`。线程数 `NumThreads` 取 `NWarpsPerSM * 32`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L30)

<a id="rule-722a9f4aab8b4"></a> `FlashAttnFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L846)

<a id="rule-53b774839adee"></a> `FlashAttnFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L849)

<a id="rule-5c8db46290aaa"></a> `FlashAttnKVPackedFunc.backward`。几何形状 `kv_shape` 取 `k.shape[:-2] + (2, *k.shape[-2:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L690)

<a id="rule-106622b160602"></a> `FlashAttnKVPackedFunc.backward`。几何形状 `kv_shape` 取 `k.shape[:-2] + (2, *k.shape[-2:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L693)

<a id="rule-6ffd32206d823"></a> `FlashAttnKVPackedFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L654)

<a id="rule-cb6680eba843f"></a> `FlashAttnKVPackedFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L657)

<a id="rule-5131f8b66bf03"></a> `FlashAttnQKVPackedFunc.backward`。几何形状 `qkv_shape` 取 `q.shape[:-2] + (3, *q.shape[-2:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L510)

<a id="rule-3e516ad8e2188"></a> `FlashAttnQKVPackedFunc.backward`。几何形状 `qkv_shape` 取 `q.shape[:-2] + (3, *q.shape[-2:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L513)

<a id="rule-40ca42b943b71"></a> `FlashAttnQKVPackedFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `qkv.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L475)

<a id="rule-0bc09ec022466"></a> `FlashAttnQKVPackedFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `qkv.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L478)

<a id="rule-eeb78c57b8124"></a> `FlashAttnVarlenFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L937)

<a id="rule-425d8121caeda"></a> `FlashAttnVarlenFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L940)

<a id="rule-65227f5697024"></a> `FlashAttnVarlenKVPackedFunc.backward`。几何形状 `kv_shape` 取 `k.shape[:-2] + (2, *k.shape[-2:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L790)

<a id="rule-b088369192888"></a> `FlashAttnVarlenKVPackedFunc.backward`。几何形状 `kv_shape` 取 `k.shape[:-2] + (2, *k.shape[-2:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L793)

<a id="rule-a7be8de578f86"></a> `FlashAttnVarlenKVPackedFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L745)

<a id="rule-69716b6e9057c"></a> `FlashAttnVarlenKVPackedFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L748)

<a id="rule-e305949d16d1b"></a> `FlashAttnVarlenQKVPackedFunc.backward`。几何形状 `qkv_shape` 取 `q.shape[:-2] + (3, *q.shape[-2:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L600)

<a id="rule-8eff923632dbd"></a> `FlashAttnVarlenQKVPackedFunc.backward`。几何形状 `qkv_shape` 取 `q.shape[:-2] + (3, *q.shape[-2:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L603)

<a id="rule-0857378e38b65"></a> `FlashAttnVarlenQKVPackedFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `qkv.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L559)

<a id="rule-29310dce27a63"></a> `FlashAttnVarlenQKVPackedFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `qkv.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L562)

<a id="rule-2a752558c0a97"></a> `FlashBlocksparseAttnFun.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `qkv.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_blocksparse_attn_interface.py#L92)

<a id="rule-f2c5fb2888cb3"></a> `FlashBlocksparseAttnFunWithS.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `qkv.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_blocksparse_attn_interface.py#L143)

<a id="rule-fc0926229fb38"></a> `Flash_bwd_kernel_traits`。warp 数 `kNWarps` 取 `kNWarps_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L179)

<a id="rule-973cb888b2bb2"></a> `Flash_bwd_kernel_traits`。坐标布局 `AtomLayoutMSdP` 取 `AtomLayoutMSdP_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L190)

<a id="rule-876ad09c1cfae"></a> `Flash_bwd_kernel_traits`。块配置 `kBlockKGmem` 取 `kHeadDim % 128 == 0 ? 128 : (kHeadDim % 64 == 0 ? 64 : 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L187)

<a id="rule-36a3428c563ab"></a> `Flash_bwd_kernel_traits`。块配置 `kBlockKSmem` 取 `kHeadDim % 64 == 0 ? 64 : 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L186)

<a id="rule-4f66b42deb2b6"></a> `Flash_bwd_kernel_traits`。块配置 `kBlockM` 取 `kBlockM_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L182)

<a id="rule-caf6c2a3bb2df"></a> `Flash_bwd_kernel_traits`。块配置 `kBlockN` 取 `kBlockN_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L183)

<a id="rule-d7fe7e0483f88"></a> `Flash_bwd_kernel_traits`。块配置 `kPBlockN` 取 `kBlockN >= 64 ? 64 : 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L238)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
