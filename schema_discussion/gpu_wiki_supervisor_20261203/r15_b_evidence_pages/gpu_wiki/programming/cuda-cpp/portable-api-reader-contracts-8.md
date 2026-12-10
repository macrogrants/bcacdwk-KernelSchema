# PORTABLE · 读具名调用的输入（8）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-45ab1642a26e3f"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, rdma_tail_idx, i`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, num_tokens_to_send, dst_rdma_rank`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, ld_acquire_cta(const_cast<const int*>(rdma_send_channel_tail + dst_rdma_rank)), 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, last_issued_tail, dst_rdma_rank`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffffu, ld_volatile_global(nvl_channel_head.buffer()), 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, num_tokens_to_recv_from_rdma, src_rdma_rank`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, cached_rdma_channel_tail > cached_rdma_channel_head, src_rdma_rank`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, cached_rdma_channel_head, src_rdma_rank`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, cached_rdma_channel_tail, src_rdma_rank`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, ld_acquire_sys_global(nvl_channel_tail.buffer()), 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, total_offset, meta.src_rdma_rank`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, is_token_in_rank, i`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, head_idx, i`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, (token_start_idx >= token_end_idx) or (not is_lane_ready), current_rdma_idx`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, token_start_idx, current_rdma_idx`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, min(num_max_nvl_chunked_send_tokens, token_end_idx - token_start_idx), current_rdma_idx`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, dst_slot_idx, current_rdma_idx`。 [nixl_ep_ht.cu 第 706 行等 17 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L706)

<a id="read-902a07d20133fc"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, send_int_values[i], src_lane_idx`。 [utils.cuh 第 425 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L425)

<a id="read-b5fd99d63c4f8d"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, send_int_values[i], src_lane_idx`。 [device_primitives.cuh 第 456 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L456)

<a id="read-8b4c1537885966"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, send_int_values[i], static_cast<int>(src_lane_idx)`。 [utils.cuh 第 38 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/utils.cuh#L38)

<a id="read-40320550e57ffd"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 128 - 1, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, float(value), 0`。 [fp8_blockscale_gemm_kernel.cuh 第 343 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L343)

<a id="read-6107b50d4b55cc"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 128, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, (threadIdx.x / 32) % 4, 0`。 [pipeline_tma_async_warp_specialized.cu 第 91 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L91)

<a id="read-b03ffc8ca90bba"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 128, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, (threadIdx.x / 32) % 4, 0`。 [pipeline_tma_async_warp_specialized.cu 第 91 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L91)

<a id="read-8876612b8b9477"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [implicit_gemm_convolution_with_absmax.h 第 344 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L344)

<a id="read-9461651b263c3d"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [pipeline_async.cu 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L82)

<a id="read-74115c9c6c5230"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [ell_gemm.h 第 233 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/ell_gemm.h#L233)

<a id="read-86768b2cd5d9eb"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [smxx_clean_logits.cuh 第 17 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/smxx_clean_logits.cuh#L17)

<a id="read-06053919dd5e61"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [dual_gemm.h 第 367 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/kernel/dual_gemm.h#L367)

<a id="read-5ca12b708e1a63"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_universal_streamk.h 第 1140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_universal_streamk.h#L1140)

<a id="read-f4bd3058a8385a"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_with_epilogue_visitor.h 第 450 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L450)

<a id="read-fd68c5aa319680"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_universal_with_visitor_streamk.h 第 868 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_universal_with_visitor_streamk.h#L868)

<a id="read-a8dee2d0333abd"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [pipeline_tma_async.cu 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L83)

<a id="read-dfbe613d899ae7"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [implicit_gemm_convolution_with_absmax.h 第 344 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L344)

<a id="read-ff5d16935cf3a0"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [ell_gemm.h 第 233 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/ell_gemm.h#L233)

<a id="read-ccdf87824356bb"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_streamk_with_fused_epilogue.h 第 1228 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_streamk_with_fused_epilogue.h#L1228)

<a id="read-b6601ad64e4d1a"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_with_fused_epilogue.h 第 522 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_with_fused_epilogue.h#L522)

<a id="read-c3ef63e13bba1b"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_universal_streamk.h 第 1140 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/gemm_universal_streamk.h#L1140)

<a id="read-77da901c5213a9"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [b2b_gemm.h 第 653 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L653)

<a id="read-79820f6bb57bba"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_with_epilogue_visitor.h 第 365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_epilogue_visitor.h#L365)

<a id="read-b649dbaeac7507"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [moe_cutlass_kernel.h 第 537 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cutlass_kernel.h#L537)

<a id="read-2956e12b27b351"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [b2b_gemm.h 第 653 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L653)

<a id="read-3d61f99462ff71"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_with_fused_epilogue.h 第 522 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_with_fused_epilogue.h#L522)

<a id="read-93d23352802090"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [b2b_implicit_gemm_convolution.h 第 371 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L371)

<a id="read-9ef3c250b97fcb"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_universal_with_visitor_streamk.h 第 868 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_universal_with_visitor_streamk.h#L868)

<a id="read-c72eb31920469c"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [ell_gemm.h 第 237 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/ell_gemm.h#L237)

<a id="read-f81982d9be5691"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [pipeline_async.cu 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L82)

<a id="read-ab43d0802d05e7"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [direct_convolution.h 第 426 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/direct_convolution.h#L426)

<a id="read-f1bd68d193242e"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_with_epilogue_visitor.h 第 365 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_epilogue_visitor.h#L365)

<a id="read-dc853ad86baa06"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_universal_streamk.h 第 1142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_universal_streamk.h#L1142)

<a id="read-9d2db0e6f81c9d"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [direct_convolution.h 第 426 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/direct_convolution.h#L426)

<a id="read-63f59c7f4c8112"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_streamk_with_fused_epilogue.h 第 1238 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_streamk_with_fused_epilogue.h#L1238)

<a id="read-8fe6a66f9af238"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [direct_convolution.h 第 425 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/direct_convolution.h#L425)

<a id="read-caf3e1f7f9f681"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_streamk_with_fused_epilogue.h 第 1228 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_streamk_with_fused_epilogue.h#L1228)

<a id="read-19dbc54d652d8e"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_with_fused_epilogue.h 第 522 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_with_fused_epilogue.h#L522)

<a id="read-906a31a071f45e"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_universal_with_visitor_streamk.h 第 868 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_universal_with_visitor_streamk.h#L868)

<a id="read-dd1c087bf40f9d"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_universal_streamk.h 第 1151 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_universal_streamk.h#L1151)

<a id="read-f7079c343ea376"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_layernorm_mainloop_fusion.h 第 628 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_layernorm_mainloop_fusion.h#L628)

<a id="read-0f7d92f4200d29"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [dual_gemm.h 第 367 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/kernel/dual_gemm.h#L367)

<a id="read-804910fabf6ba8"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_layernorm_mainloop_fusion.h 第 635 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_layernorm_mainloop_fusion.h#L635)

<a id="read-65cf0148b9a76e"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_layernorm_mainloop_fusion.h 第 628 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_layernorm_mainloop_fusion.h#L628)

<a id="read-56ae034bdeb9ec"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [b2b_gemm.h 第 653 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L653)

<a id="read-613e63de51748c"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [pipeline_tma_async.cu 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L83)

<a id="read-a6d22d247c477e"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [b2b_implicit_gemm_convolution.h 第 371 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L371)

<a id="read-32a26c5790fa19"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_grouped_softmax_mainloop_fusion.h 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_grouped_softmax_mainloop_fusion.h#L397)

<a id="read-ac40794250c2fe"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_with_epilogue_visitor.h 第 450 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L450)

<a id="read-ed773de3c9cef0"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_grouped_softmax_mainloop_fusion.h 第 426 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_grouped_softmax_mainloop_fusion.h#L426)

<a id="read-362d2455df1137"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 [gemm_grouped_softmax_mainloop_fusion.h 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_grouped_softmax_mainloop_fusion.h#L397)

<a id="read-ccc14cc650a3b7"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / 32, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / kNumMathThreadsPerGroup, 0`。 [fp8_gemm_impl.cuh 第 39 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L39)

<a id="read-f5ee8443746d9b"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarp, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarpGroup, 0`。 [cutlass.h 第 129 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cutlass.h#L129)

<a id="read-08527c6bd99c08"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarp, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarpGroup, 0`。 [cutlass.h 第 133 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/cutlass.h#L133)

<a id="read-ee6adfe5c6d97e"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarp, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarpGroup, 0`。 [cutlass.h 第 137 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cutlass.h#L137)

<a id="read-a81f4ec67d8a22"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarp, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarpGroup, 0`。 [cutlass.h 第 133 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cutlass.h#L133)

<a id="read-4f4535b76bc152"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarp, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / NumThreadsPerWarpGroup, 0`。 [cutlass.h 第 128 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cutlass.h#L128)

<a id="read-5b6b822671ce3a"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / WARP_SIZE, 0`。 [noAuxTcKernels.cu 第 55 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/noAuxTcKernels.cu#L55)

<a id="read-1dfd9214e1d7e3"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / WarpSize, 0`。 [trtllm_fused_moe_routing_deepseek.cu 第 142 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_deepseek.cu#L142)

<a id="read-3beb7a7ea98b26"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / WarpSize, 0`。 [trtllm_fused_moe_routing_llama4.cu 第 334 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L334)

<a id="read-f079f98480a2e3"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / WarpSize, 0`。 [RoutingKernel.cuh 第 660 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L660)

<a id="read-4c92dc9007fa00"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.x / WarpSize, 0`。 [trtllm_fused_moe_routing_custom.cu 第 63 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L63)

<a id="read-77165e092046e1"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.y, 0`。 [mma_multistage_sparse_testbed.h 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L111)

<a id="read-fb06ba6cc150c4"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.y, 0`。 [mma_multistage_testbed_slicedk.h 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L107)

<a id="read-be1be73531552f"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.y, 0`。 [mma_multistage_testbed.h 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed.h#L99)

<a id="read-ecd7550d2482bc"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.y, 0`。 [mma_multistage_sparse_testbed.h 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L111)

<a id="read-bd85fdec24f5c8"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.y, 0`。 [mma_multistage_testbed.h 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed.h#L99)

<a id="read-5046e024b36983"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, threadIdx.y, 0`。 [mma_multistage_testbed_slicedk.h 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L107)

<a id="read-6178106f860955"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, thread_exclusive_prefix_sum, threadIdx.x &#124; 0xffffffff`。 [sampling.cuh 第 204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L204)

<a id="read-2f076cf4cc365f"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, value, 0, 32`。 [softmax.cu 第 82 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L82)

<a id="read-8c88fa915497b8"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, value, 0, 32`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, RC[i][j][0], lane_id + 1`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, RC[i][j][0], lane_id + 2`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, RC[i][j][0], lane_id + 3`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, RC[i][j][1], lane_id + 1`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, RC[i][j][1], lane_id + 2`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, RC[i][j][1], lane_id + 3`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, R_D[i][j][0], lane_id + 1, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, R_D[i][j][0], lane_id + 2, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, R_D[i][j][0], lane_id + 3, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, R_D[i][j][1], lane_id + 1, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, R_D[i][j][1], lane_id + 2, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, R_D[i][j][1], lane_id + 3, 4`。 [notes-v2.cu 第 226 行等 14 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L226)

<a id="read-97126f81d1e2cd"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, w_logit[0], 0`。 [fused_sampler.cu 第 418 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L418)

<a id="read-e04421dfe685b9"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, x, threadIdx.x & ~0x3u`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, x, (threadIdx.x & ~0x3u) + 1`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, x, src_thrd`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, x, src_thrd + 8u`。 [frag_layout_swizzle.cuh 第 44 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/frag_layout_swizzle.cuh#L44)

<a id="read-117aa85cc751bc"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `UINT32_MAX, local_max, lane_member_0`。 [ssu_mtp_common.cuh 第 195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/ssu_mtp_common.cuh#L195)

<a id="read-066b58de48ec34"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `UINT32_MAX, new_state_max, 0`。 [kernel_selective_state_update_stp.cuh 第 256 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L256)

<a id="read-bdd2ff564107ca"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `WARP_MASK, num_writes, last_lane`。 [agent_radix_sort_onesweep.cuh 第 555 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L555)

<a id="read-2b83cf7ee20001"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `WARP_MASK, threadIdx.y, 0`。 [helixAllToAll.cu 第 293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/helixAllToAll.cu#L293)

<a id="read-baf7b77d3fd956"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `WARP_MASK, warp_offset, leader`。 [block_radix_rank.cuh 第 1078 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L1078)

<a id="read-ae946c8c72bf3e"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `__active, __token, __leader`。 [barrier_block_scope.h 第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_block_scope.h#L182)

<a id="read-bc704eead2c7de"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 2`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 6`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 8`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 10`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 12`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 14`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 16`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, coeff, 18`。 [mhc_post.cu 第 116 行等 10 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L116)

<a id="read-3086b517a4b16b"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, data, i, Value`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask2, data, i, Value`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, data, i`。 [warp_shuffle.pass.cpp 第 31 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L31)

<a id="read-86b43dae72c57d"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, var, srcLane`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `mask, *reinterpret_cast<double*>(&var), srcLane`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `uint32_t(-1), m_a, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `uint32_t(-1), m2_a, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, sf, group_id * GROUP_SIZE`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, sf, jt * GROUP_SIZE`。 [ln_silu_headers.cuh 第 444 行等 10 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L444)

<a id="read-d797c7f01cd70e"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `member_mask, (unsigned int) input_alias[0], src_lane, LOGICAL_WARP_THREADS`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `member_mask, (unsigned int) input_alias[WORD], src_lane, LOGICAL_WARP_THREADS`。 [util_ptx.cuh 第 377 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_ptx.cuh#L377)

<a id="read-f8f7e904687675"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `ncclCoopGetLaneMask(coalesced), index, source`。 [core__funcs.h 第 181 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/core__funcs.h#L181)

<a id="read-65213fd47150d9"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `uint32_t(-1), m_a, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `uint32_t(-1), m2_a, 0`。 [ln_utils.cuh 第 597 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L597)

<a id="read-0a569c2da64ce9"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0, warp_id, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0, __warp_id, 0`。 [elect_one.h 第 45 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/elect_one.h#L45)

<a id="read-dcefb57c8c9159"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0U, src[i], quadPerWarp * j + laneId() / 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0U, src[i], laneId() / 4 * 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0U, src[i * 4 + j], 4 * idxRow`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0U, acc(i, 0)(m, 0), laneId() / 4 * 4`。 [mha_components.cuh 第 51 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_components.cuh#L51)

<a id="read-9567cec08b3c2c"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0U, val, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `grpMask, x, i, grpSize`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0U, reinterpret_cast<uint64_t const&>(row), 8*idxMat+r`。 [utils.cuh 第 265 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L265)

<a id="read-53e6eac395da06"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0u, lane_rank_prefix, rank`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0, temp_scan, WARP_SIZE - 1`。 [hybrid_ep.cuh 第 4180 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4180)

<a id="read-204741e4a06663"></a> `__shfl_xor_sync`。在参与 mask 和 width 指定的分区内从与 lane id 按位异或后的 lane取寄存器值。实际传入 `0xFFFFFFFF, sum_, i`。 在参与 mask 和 width 指定的分区内从与 lane id 按位异或后的 lane取寄存器值。实际传入 `0xFFFFFFFF, max_, i`。 [epilogue_visitor_with_softmax.h 第 437 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L437)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
