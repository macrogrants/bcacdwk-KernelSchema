# PORTABLE · 内核配置如何取值（88）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-49ee9383c53a2"></a> `MixedInputUtils::dequantize_A_kblock`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L864)

<a id="rule-a000ad386cb1c"></a> `MixedInputUtils::dequantize_A_kblock`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L864)

<a id="rule-2353c5c21216f"></a> `MixedInputUtils::dequantize_A_kblock`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L864)

<a id="rule-f0b6ea3a54e8a"></a> `MixedInputUtils::dequantize_A_kblock`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L783)

<a id="rule-5ba80ff262b53"></a> `MixedInputUtils::dequantize_A_kblock_for_transform`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L993)

<a id="rule-f1de46bba51a3"></a> `MixedInputUtils::dequantize_A_kblock_for_transform`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L993)

<a id="rule-3b125eac9d7dd"></a> `MixedInputUtils::dequantize_A_kblock_for_transform`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1010)

<a id="rule-dc44b76ed7786"></a> `MixedInputUtils::dequantize_A_kblock_for_transform`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L993)

<a id="rule-973d6eaf39e43"></a> `MixedInputUtilsSM100`。所选模式 `KernelConversionMode` 取 `Collective::KernelConversionMode`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L714)

<a id="rule-abfd2c91af4c7"></a> `MixedInputUtilsSM100::dequantize_A_kblock_for_transform`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L747)

<a id="rule-75de0a574238e"></a> `MmaMultistageBlockwise::operator()`。缩放项 `kScaleBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_multistage_blockwise.h#L417)

<a id="rule-e7ae3941fb6fa"></a> `MmaMultistageFromSharedMemory`。缩放项 `ScaleOperandA` 取 `ScaleOperandA_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L751)

<a id="rule-dabc4629470a0"></a> `MmaMultistageFromSharedMemory`。缩放项 `ScaleOperandA` 取 `ScaleOperandA_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L751)

<a id="rule-9adb5bb59f7cc"></a> `MmaMultistageFromSharedMemory`。缩放项 `ScaleOperandA` 取 `ScaleOperandA_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L751)

<a id="rule-d357d9c676e61"></a> `MmaPipelinedFromSharedMemory`。缩放项 `ScaleOperandA` 取 `ScaleOperandA_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L384)

<a id="rule-4491ae434f165"></a> `MmaPipelinedFromSharedMemory`。缩放项 `ScaleOperandA` 取 `ScaleOperandA_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L384)

<a id="rule-2c40cc05d3cee"></a> `MmaPipelinedFromSharedMemory`。缩放项 `ScaleOperandA` 取 `ScaleOperandA_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L384)

<a id="rule-60cebf013df11"></a> `MmaSimtTileIterator`。参与组或分组 `kGroupPerTile` 取 `PartitionGroupSize / Shape::kColumn`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1486)

<a id="rule-12acfbe6695a0"></a> `MmaSimtTileIterator`。参与组或分组 `kGroupPerTile` 取 `PartitionGroupSize / Shape::kColumn`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1486)

<a id="rule-236c269fe4e20"></a> `MmaSimtTileIterator`。参与组或分组 `kGroupPerTile` 取 `PartitionGroupSize / Shape::kColumn`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1486)

<a id="rule-667c427713018"></a> `MmaSimtTileIterator`。参与组或分组 `kGroupPerTile` 取 `PartitionGroupSize / Shape::kRow`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1712)

<a id="rule-ce89fde6b0e7f"></a> `MmaSimtTileIterator`。参与组或分组 `kGroupPerTile` 取 `PartitionGroupSize / Shape::kRow`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1712)

<a id="rule-cf39c5e5ff40e"></a> `MmaSimtTileIterator`。参与组或分组 `kGroupPerTile` 取 `PartitionGroupSize / Shape::kRow`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1712)

<a id="rule-808f0a06c75ca"></a> `MmaTensorOpDequantizer`。线程布局 `kColsPerMmaPerThread` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L103)

<a id="rule-e137db42424fc"></a> `MmaTensorOpDequantizer`。线程布局 `kColsPerMmaPerThread` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L287)

<a id="rule-8f1f658163f10"></a> `MnnvlMemory.close_mnnvl_memory`。分支 `MnnvlMemory.address_refcnt[start_address] == 0；start_address == MnnvlMemory.current_start_address`。步幅 `MnnvlMemory.current_rank_stride` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L644)

<a id="rule-5fbe618ac0e6c"></a> `MnnvlMemory.new_mnnvl_memory_address`。步幅 `current_rank_stride` 取 `page_count * MnnvlMemory.fabric_page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L473)

<a id="rule-ef3a686806ba8"></a> `MoeAlltoAll.get_moe_workspace_size_per_rank`。尺寸 `element_size` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_moe_alltoall.py#L628)

<a id="rule-3d9da26f07739"></a> `MoeShrinkKernelConfig`。tile 配置 `rank_tile` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/kernel_config.h#L17)

<a id="rule-2d30a98e2086f"></a> `MoeShrinkKernelConfig`。块配置 `pairs_per_block_decode` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/kernel_config.h#L22)

<a id="rule-d69b54ef34bda"></a> `MoeShrinkKernelConfig`。块配置 `pairs_per_block_prefill` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/kernel_config.h#L21)

<a id="rule-bcab60b38b9be"></a> `MoeShrinkKernelConfig`。流水级数 `num_stages_default` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/kernel_config.h#L27)

<a id="rule-06b313c5d741c"></a> `MoeShrinkKernelConfig`。流水级数 `num_stages_extended` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/kernel_config.h#L28)

<a id="rule-21242380fb1a8"></a> `MulticastHandle.__init__.get_signal_size`。尺寸 `MAX_CUDA_P2P_DOMAIN_SIZE` 取 `72`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/multicast_handle.py#L29)

<a id="rule-12f961fa33855"></a> `MultistageLaunchPolicy`。块配置 `kMinBlocks` 取 `5`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L233)

<a id="rule-de62cb8edb7c9"></a> `MultistageLaunchPolicy<48, kTileK, kStage>`。块配置 `kMinBlocks` 取 `7`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L237)

<a id="rule-e2a114dcd8447"></a> `MxInt4BlockScaleMoe.prepare_static_weights_for_kernel`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L753)

<a id="rule-56c12e1547f60"></a> `MxInt4BlockScaleMoe.prepare_static_weights_for_kernel`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L817)

<a id="rule-3d24b53e17c66"></a> `MxInt4BlockScaleMoe.prepare_static_weights_for_kernel`。缩放项 `gemm1_scales_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L755)

<a id="rule-1239d22e3d617"></a> `MxInt4BlockScaleMoe.prepare_static_weights_for_kernel`。缩放项 `gemm2_scales_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L757)

<a id="rule-5f37a267d3778"></a> `NCCLLibrary.ncclEpCreateHandle`。分支 `local_tensors is None or len(local_tensors) == 0`。数量 `num_local_tensors` 取 `0`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/python/nccl_ep/nccl_wrapper.py#L473)

<a id="rule-43bd95b96d1a2"></a> `NIXLBench.plan`。MMA 组织 `command_parts` 取 `['nixlbench']`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/commands/nixlbench.py#L417)

<a id="rule-77ba67b5ef071"></a> `NIXLBench.profile`。MMA 组织 `command_parts` 取 `['nixlbench']`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/commands/nixlbench.py#L458)

<a id="rule-e0176b20822ab"></a> `NVFP4QuantizeLinearKernel.__call__`。线程数 `threads_per_block` 取 `self.WARPS_PER_BLOCK * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L196)

<a id="rule-a846bc7f15231"></a> `NVFP4QuantizeLinearKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `K // NVFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L182)

<a id="rule-2c76cdc3ce6a9"></a> `NVFP4QuantizeLinearKernel.kernel`。步幅 `stride` 取 `grid_dim_x * sf_blocks_per_tb`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L236)

<a id="rule-b6d3df4e522d8"></a> `NVFP4QuantizePerTokenKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `K // NVFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L626)

<a id="rule-e39a32e1771f4"></a> `NVFP4QuantizePerTokenKernel._row_scales`。分支 `非（cutlass.const_expr(self.disable_fp4_quant_fast_math)）；非（row_amax == Float32(0.0)）`。缩放项 `per_token_scale` 取 `row_amax * global_scale_inv`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L675)

<a id="rule-615cc984c09fd"></a> `NVFP4QuantizeSwizzledKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `K // NVFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L338)

<a id="rule-285ad5863d8ca"></a> `NVFP4QuantizeSwizzledKernel.__init__`。分支 `self.threads_per_row <= self.num_threads`。块配置 `self.rows_per_block` 取 `self.num_threads // self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L347)

<a id="rule-93a052e925090"></a> `NVFP4QuantizeSwizzledKernel.__init__`。分支 `非（self.threads_per_row <= self.num_threads）`。块配置 `self.rows_per_block` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L350)

<a id="rule-c995554b2a5cb"></a> `NVFP4QuantizeSwizzledKernel.kernel`。分支 `非（cutlass.const_expr(self.needs_col_loop)）`。块配置 `row_in_block` 取 `tidx // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L496)

<a id="rule-6f9dafe41df5b"></a> `NVFP4QuantizeTMAKernel.__call__`。tile 配置 `cta_tiler` 取 `(_TMA_ROW_TILE, _TMA_NUM_CONSUMER_WARPS, _TMA_COL_TILE)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1003)

<a id="rule-4cad27fbd1e1c"></a> `NVFP4QuantizeTMAKernel.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L870)

<a id="rule-826d61da7c07b"></a> `NVFP4QuantizeTMAKernel.__init__`。warp 配置 `self.ROWS_PER_WARP` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L875)

<a id="rule-560635eb82675"></a> `NVFP4QuantizeTMAKernel.__init__`。warp 配置 `self.producer_warp_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L866)

<a id="rule-dde6cf7c872b4"></a> `NVFP4QuantizeTMAKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `K // NVFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L854)

<a id="rule-dd2d73a07bc7b"></a> `NVFP4QuantizeTMAKernel.__init__`。线程数 `self.THREADS_PER_ROW` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L874)

<a id="rule-0cb02ecec231e"></a> `NVFP4QuantizeTMAKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * (self.num_consumer_warps + 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L867)

<a id="rule-1246d003ff1d8"></a> `NVFP4QuantizeTMAKernel._quantize_sf_block`。分支 `global_row < padded_M；非（is_padding_row）；非（cutlass.const_expr(self.disable_fp4_quant_fast_math)）`。缩放项 `scale_float` 取 `global_scale * (block_max * fp4_max_rcp)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L937)

<a id="rule-5397af71c3922"></a> `NVFP4QuantizeTMAKernel.kernel`。分支 `warp_idx == self.producer_warp_id`。tile 配置 `row_tile_idx` 取 `row_tile_idx + grid_dim_x`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1172)

<a id="rule-8117e162c7500"></a> `NVFP4QuantizeTMAKernel.kernel`。分支 `warp_idx > 0`。tile 配置 `row_tile_idx` 取 `row_tile_idx + grid_dim_x`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1319)

<a id="rule-b7a8e6cae2c6a"></a> `NVFP4QuantizeTMAKernel.kernel`。分支 `warp_idx > 0`。warp 配置 `consumer_warp_idx` 取 `warp_idx - Int32(1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1183)

<a id="rule-2405885ccf027"></a> `NVFP4QuantizeTMAKernel.kernel`。分支 `warp_idx > 0`。warp 配置 `warp_tile_base` 取 `consumer_warp_idx * Int32(warp_tile_elems)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1189)

<a id="rule-c860878b36371"></a> `NVFP4QuantizeTMAKernel.kernel`。分支 `warp_idx > 0`。warp 配置 `warp_tile_elems` 取 `_TMA_ROW_TILE * _TMA_COL_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1188)

<a id="rule-7d889bd163622"></a> `NVSHMEMNDAlloc`。块配置 `BLOCK_SIZE_Y` 取 `block_size_y`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mixed_comm.cu#L197)

<a id="rule-919fce20c0845"></a> `NamedBarrierManager`。线程布局 `ThreadCount` 取 `ThreadCount_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L235)

<a id="rule-3f3b75a9dc30f"></a> `NamedBarrierManager`。线程布局 `ThreadCount` 取 `ThreadCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L235)

<a id="rule-9d87ee66dc3ba"></a> `NamedBarrierManager`。线程布局 `ThreadCount` 取 `ThreadCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L235)

<a id="rule-3012138e33f49"></a> `NcclBuffer.__init__`。流配置 `self.stream_ptr` 取 `-1 if stream is None else get_stream_ptr(stream)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/buffer.py#L131)

<a id="rule-29ce97f34cee0"></a> `NoOpPostprocess`。块配置 `kSupportsBlockPerToken` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L288)

<a id="rule-06e0b2775b87b"></a> `NoOpPreprocess`。块配置 `kSupportsBlockPerToken` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L56)

<a id="rule-65c2f395c7d1e"></a> `NoScaling`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程布局 `ITEMS_PER_THREAD` 取 `Nominal4ByteItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L171)

<a id="rule-e46a4b0e7beab"></a> `NoScaling`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程数 `BLOCK_THREADS` 取 `Nominal4ByteBlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L172)

<a id="rule-bf3198502edbf"></a> `NodeBase.shape_propagation`。几何形状 `shape` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L201)

<a id="rule-d10183ebc30dd"></a> `NodeBase.shape_propagation`。几何形状 `shape` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L214)

<a id="rule-25d450f95e8e3"></a> `NodeBase.shape_propagation`。几何形状 `shape` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L214)

<a id="rule-adeb419b4129e"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）`。几何形状 `broadcasted_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L214)

<a id="rule-c4e751f58b1b8"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）`。几何形状 `broadcasted_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L227)

<a id="rule-c466074eccc44"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）`。几何形状 `broadcasted_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L227)

<a id="rule-aba0c09421017"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；len_difference > 0`。几何形状 `src_shape` 取 `[1] + list(src_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L210)

<a id="rule-692ecf420f002"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；len_difference > 0`。几何形状 `src_shape` 取 `[1] + list(src_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L223)

<a id="rule-78d484b061540"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；len_difference > 0`。几何形状 `src_shape` 取 `[1] + list(src_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L223)

<a id="rule-bf730a7060339"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；shape_dim == 1`。几何形状 `broadcasted_shape` 取 `[src_dim] + list(broadcasted_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L218)

<a id="rule-45b5203317e1d"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；shape_dim == 1`。几何形状 `broadcasted_shape` 取 `[src_dim] + list(broadcasted_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L231)

<a id="rule-6ef76ed58cb7c"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；shape_dim == 1`。几何形状 `broadcasted_shape` 取 `[src_dim] + list(broadcasted_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L231)

<a id="rule-d540ac8551e4b"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；非（len_difference > 0）；len_difference < 0`。几何形状 `shape` 取 `[1] + list(shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L213)

<a id="rule-6bb1dfd5fa79c"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；非（len_difference > 0）；len_difference < 0`。几何形状 `shape` 取 `[1] + list(shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L226)

<a id="rule-43b942b8378c5"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；非（len_difference > 0）；len_difference < 0`。几何形状 `shape` 取 `[1] + list(shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L226)

<a id="rule-9dea507400c97"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；非（shape_dim == 1）；src_dim == 1`。几何形状 `broadcasted_shape` 取 `[shape_dim] + list(broadcasted_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L220)

<a id="rule-9e0f7833884cc"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；非（shape_dim == 1）；src_dim == 1`。几何形状 `broadcasted_shape` 取 `[shape_dim] + list(broadcasted_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L233)

<a id="rule-4709a468fb4de"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；非（shape_dim == 1）；src_dim == 1`。几何形状 `broadcasted_shape` 取 `[shape_dim] + list(broadcasted_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L233)

<a id="rule-d7a79b8c3b10c"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；非（shape_dim == 1）；非（src_dim == 1）；shape_dim == src_dim`。几何形状 `broadcasted_shape` 取 `[shape_dim] + list(broadcasted_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L222)

<a id="rule-2cef928be8a70"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；非（shape_dim == 1）；非（src_dim == 1）；shape_dim == src_dim`。几何形状 `broadcasted_shape` 取 `[shape_dim] + list(broadcasted_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L235)

<a id="rule-a3dc2f71f2b3e"></a> `NodeBase.shape_propagation`。分支 `非（shape is None）；非（shape_dim == 1）；非（src_dim == 1）；shape_dim == src_dim`。几何形状 `broadcasted_shape` 取 `[shape_dim] + list(broadcasted_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L235)

<a id="rule-b31402a3d3022"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6603)

<a id="rule-2ece4b7209e3f"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5556)

<a id="rule-38ae684961b12"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5672)

<a id="rule-58eaea5dc7a2e"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5672)

<a id="rule-f6dcb26db0910"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6622)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
