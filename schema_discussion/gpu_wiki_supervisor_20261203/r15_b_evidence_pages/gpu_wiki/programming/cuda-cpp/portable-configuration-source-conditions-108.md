# PORTABLE · 内核配置如何取值（108）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0a12a1e90557b"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。缩放项 `sm103_block_scaled_data_type` 取 `['ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2', 'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L431)

<a id="rule-3be47e9d5f15f"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。缩放项 `sm103_block_scaled_data_type` 取 `['ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2', 'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L431)

<a id="rule-0498f50e7addc"></a> `empty`。分支 `isinstance(shape, int)`。几何形状 `shape` 取 `(shape,)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/cupy.py#L211)

<a id="rule-f219d10271db7"></a> `enable_tma_store`。数据类型 `output_dtype` 取 `kspec.output_dtype if kspec.output_dtype is not None else kspec.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L381)

<a id="rule-fac2b7ecb68b1"></a> `encode_name`。缩放项 `scale_max_tag` 取 `'_scale_max' if kernel_spec.has_scale_max else ''`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L264)

<a id="rule-29b1c227299d2"></a> `enumerate_k_grouped_contiguous`。分支 `dtype == torch.bfloat16`。对齐要求 `k_alignment_options` 取 `[(128, 128)] if get_arch_major() == 9 else [(32, 32), (128, 128), (192, 192)]`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/generators.py#L192)

<a id="rule-31453fc3be3d3"></a> `enumerate_k_grouped_contiguous`。分支 `非（dtype == torch.bfloat16）`。对齐要求 `k_alignment_options` 取 `[(128, 128)] if get_arch_major() == 9 else [(32, 32), (32, 128), (32, 160), (32, 224), (128, 128), (128, 160), (128, 224)]`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/generators.py#L194)

<a id="rule-277d5aea2d61e"></a> `enumerate_k_grouped_psum_sf_layout`。对齐要求 `k_alignment_list` 取 `(32, 128, 160, 224)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/generators.py#L253)

<a id="rule-6a99aa5d73534"></a> `enumerate_normal`。数据类型 `out_dtype` 取 `torch.bfloat16 if i < len(bf16_output_nk) else torch.float`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/generators.py#L138)

<a id="rule-ab87e29f721d7"></a> `environment`。分支 `request.get('counters')`。MMA 组织 `commands` 取 `{'ncu': ['ncu', '--query-metrics'], 'rocprofv3': ['rocprofv3', '--list-avail'], 'acu': ['/usr/local/PPU_SDK/asight/bin/acu', '--query-metrics']}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/ssh/environment.py#L75)

<a id="rule-5fc7452af36d9"></a> `exclusive_sum_multiple_items_example`。尺寸 `tile_size` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L43)

<a id="rule-b3279ae49813b"></a> `exclusive_sum_multiple_items_example`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L20)

<a id="rule-b6e66df52fc78"></a> `exclusive_sum_multiple_items_example`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L21)

<a id="rule-09a3794feafff"></a> `exclusive_sum_single_item_example`。线程布局 `items_per_thread` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L60)

<a id="rule-0c406c5de5b9f"></a> `exclusive_sum_single_item_example`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L61)

<a id="rule-348e192a0340b"></a> `exclusive_sum_single_item_example.kernel`。线程布局 `thread_data` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L72)

<a id="rule-66b5d37f1bc60"></a> `execute_cudnn_bf16_fp4_graph_override_shape`。几何形状 `a_shape` 取 `(batch, m, k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L297)

<a id="rule-39e0642fa42fa"></a> `execute_cudnn_bf16_fp4_graph_override_shape`。几何形状 `b_shape` 取 `(batch, k, n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L299)

<a id="rule-4fc0761e1456b"></a> `execute_cudnn_bf16_fp4_graph_override_shape`。几何形状 `out_shape` 取 `(batch, m, n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L304)

<a id="rule-bcc658cf39c30"></a> `execute_cudnn_bf16_fp4_graph_override_shape`。几何形状 `override_shapes` 取 `[a_shape, b_shape, b_descale_shape, out_shape]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L315)

<a id="rule-f89f34d764f5c"></a> `execute_cudnn_bf16_fp4_graph_override_shape`。步幅 `a_stride` 取 `(m * k, k, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L298)

<a id="rule-95634d2637f3c"></a> `execute_cudnn_bf16_fp4_graph_override_shape`。步幅 `b_stride` 取 `(k * n, 1, k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L300)

<a id="rule-37926380c5f9c"></a> `execute_cudnn_bf16_fp4_graph_override_shape`。步幅 `out_stride` 取 `(m * n, n, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L305)

<a id="rule-9a2057a9beaeb"></a> `execute_cudnn_bf16_fp4_graph_override_shape`。步幅 `override_strides` 取 `[a_stride, b_stride, b_descale_stride, out_stride]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L316)

<a id="rule-0bc9dc593e3a8"></a> `execute_cudnn_gemm_bf16_graph_override_shape`。分支 `bias is not None`。几何形状 `override_shapes` 取 `[list(a_shape), list(b_shape), list(bias_shape), list(c_shape)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3677)

<a id="rule-cbdd230bca64c"></a> `execute_cudnn_gemm_bf16_graph_override_shape`。分支 `bias is not None`。步幅 `override_strides` 取 `[list(a_stride), list(b_stride), list(bias_stride), list(c_stride)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3683)

<a id="rule-e3be48398ae65"></a> `execute_cudnn_gemm_bf16_graph_override_shape`。分支 `非（bias is not None）`。几何形状 `override_shapes` 取 `[list(a_shape), list(b_shape), list(c_shape)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3697)

<a id="rule-bb2b413fea8f6"></a> `execute_cudnn_gemm_bf16_graph_override_shape`。分支 `非（bias is not None）`。步幅 `override_strides` 取 `[list(a_stride), list(b_stride), list(c_stride)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3698)

<a id="rule-3098a9aa4e9a7"></a> `execute_cudnn_gemm_fp4_graph_override_shape`。几何形状 `override_shapes` 取 `[real_a_shape, real_b_shape, expanded_a_descale_shape, expanded_b_descale_shape, c_shape]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2698)

<a id="rule-988789ce24502"></a> `execute_cudnn_gemm_fp4_graph_override_shape`。步幅 `override_strides` 取 `[real_a_stride, real_b_stride, expanded_a_descale_stride, expanded_b_descale_stride, c_stride]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2705)

<a id="rule-c9cdd0bb91418"></a> `execute_cudnn_gemm_fp8_graph_override_shape`。几何形状 `override_shapes` 取 `[list(a.shape), list(b.shape), list(c_final.shape)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3243)

<a id="rule-ca6c88793bf74"></a> `execute_cudnn_gemm_fp8_graph_override_shape`。步幅 `override_strides` 取 `[list(a.stride()), list(b.stride()), list(c_final.stride())]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3244)

<a id="rule-d113b6187f485"></a> `execute_cudnn_gemm_mxfp8_graph_override_shape`。几何形状 `a_descale_override_shape` 取 `[batch, block_scale_dim_m, block_scale_dim_k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2932)

<a id="rule-fec9bc07b4c27"></a> `execute_cudnn_gemm_mxfp8_graph_override_shape`。几何形状 `b_descale_override_shape` 取 `[batch, block_scale_dim_k, block_scale_dim_n]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2938)

<a id="rule-540058deb91b3"></a> `execute_cudnn_gemm_mxfp8_graph_override_shape`。几何形状 `override_shapes` 取 `[list(a.shape), list(b.shape), a_descale_override_shape, b_descale_override_shape, list(c_final.shape)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2952)

<a id="rule-99f57278392ed"></a> `execute_cudnn_gemm_mxfp8_graph_override_shape`。步幅 `a_descale_override_stride` 取 `[block_scale_dim_m * block_scale_dim_k, block_scale_dim_k, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2933)

<a id="rule-68d44a0fa672c"></a> `execute_cudnn_gemm_mxfp8_graph_override_shape`。步幅 `b_descale_override_stride` 取 `[block_scale_dim_n * block_scale_dim_k, 1, block_scale_dim_k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2939)

<a id="rule-1bbad41945612"></a> `execute_cudnn_gemm_mxfp8_graph_override_shape`。步幅 `override_strides` 取 `[list(a.stride()), list(b.stride()), a_descale_override_stride, b_descale_override_stride, list(c_final.stride())]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2959)

<a id="rule-5e88e6df60780"></a> `export_compile_commands_cmd`。MMA 组织 `all_compile_commands` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/__main__.py#L363)

<a id="rule-17beae8112328"></a> `fake_moe`。缩放项 `scale` 取 `(expert_id + 1.0) / num_experts + 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L832)

<a id="rule-e38798f9110ac"></a> `fake_moe`。缩放项 `scale` 取 `(expert_id + 1.0) / num_experts + 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L617)

<a id="rule-e33f69c44f5c9"></a> `fake_nccl_ep_module._Tags`。缩放项 `NCCL_EP_TENSOR_TAG_SCALES` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_fleet_mock.py#L98)

<a id="rule-17abfb9c750e1"></a> `fake_nccl_ep_module._Tags`。计数 `NCCL_EP_TENSOR_TAG_RECV_EXPERT_COUNTER_DEVICE` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_fleet_mock.py#L99)

<a id="rule-1c49cf9e8224f"></a> `fake_nccl_ep_module._Tags`。计数 `NCCL_EP_TENSOR_TAG_RECV_EXPERT_COUNTER_HOST` 取 `6`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_fleet_mock.py#L100)

<a id="rule-5090fd47469ed"></a> `fi_throughput`。对齐要求 `kCachelineAlignment` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_moe_alltoall.cu#L48)

<a id="rule-6dc1cdef368d4"></a> `fill_w_ptr`。步幅 `expert_stride_bytes` 取 `weights.stride(1) * weights.element_size()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/bgmv_moe.py#L159)

<a id="rule-5ff70fc5e5ea3"></a> `flash_attn_with_kvcache`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L1594)

<a id="rule-c89eeb7664adb"></a> `flash_attn_with_kvcache`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L1597)

<a id="rule-cb825da16332b"></a> `flash_mla_with_kvcache`。块配置 `extra_k_page_block_size` 取 `extra_k_cache.shape[1] if extra_k_cache is not None else None`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L110)

<a id="rule-9bede648dd9f2"></a> `flash_mla_with_kvcache`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L113)

<a id="rule-dcc32e5fed5f6"></a> `flashinfer`。线程数 `kThreads` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L30)

<a id="rule-a59f0870efbbe"></a> `flashinfer`。线程数 `kWarpThreads` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L27)

<a id="rule-2eb1f97fa4baa"></a> `flashinfer`。分支 `编译分支 FLASHINFER_MAMBA_COMMON_CUH_`。warp 数 `warpSize` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/common.cuh#L29)

<a id="rule-e429115e51330"></a> `flashinfer`。分支 `编译分支 FLASHINFER_PROFILER_CUH_`。参与组或分组 `BLOCK_GROUP_IDX_MASK` 取 `0xFFFFF`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/profiler.cuh#L33)

<a id="rule-a2b276cf8809b"></a> `flashinfer`。分支 `编译分支 FLASHINFER_PROFILER_CUH_`。参与组或分组 `BLOCK_GROUP_IDX_SHIFT` 取 `12`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/profiler.cuh#L38)

<a id="rule-d73112d06b984"></a> `fmha_v2_prefill_deepseek`。缩放项 `scale_bmm1` 取 `scale_bmm1 if scale_bmm1 is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4495)

<a id="rule-b4c9a1e8e08d1"></a> `fmha_v2_prefill_deepseek`。缩放项 `scale_bmm2` 取 `scale_bmm2 if scale_bmm2 is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4496)

<a id="rule-d2f007b5b96db"></a> `fmha_v2_prefill_deepseek`。缩放项 `scale_softmax` 取 `scale_softmax if scale_softmax is not None else 1.0 if is_e4m3 else 0.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4492)

<a id="rule-8f45af9b2f7f6"></a> `fmha_varlen`。分支 `k_scale is None`。缩放项 `k_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3760)

<a id="rule-5a701b33ed3dd"></a> `fmha_varlen`。分支 `o_scale is None`。缩放项 `o_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3764)

<a id="rule-ee58c53c80673"></a> `fmha_varlen`。分支 `out is None`。数据类型 `out_dtype` 取 `torch.bfloat16 if q.dtype.itemsize == 1 else q.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3784)

<a id="rule-4a717d3dd0bc5"></a> `fmha_varlen`。分支 `q_scale is None`。缩放项 `q_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3758)

<a id="rule-d1ad1dcc07491"></a> `fmha_varlen`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim_qk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3756)

<a id="rule-eb86101104cc8"></a> `fmha_varlen`。分支 `v_scale is None`。缩放项 `v_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3762)

<a id="rule-6c77cb71f9533"></a> `fn`。块配置 `target_block_size` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_env.cu#L60)

<a id="rule-ef97ab02d2364"></a> `fn`。分支 `编译分支 TEST_LAUNCH == 0`。块配置 `target_block_size` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env.cu#L138)

<a id="rule-1e0bc06298c0d"></a> `fn`。分支 `编译分支 TEST_LAUNCH == 0`。块配置 `target_block_size` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env.cu#L156)

<a id="rule-f58eb1900346f"></a> `fn`。分支 `编译分支 TEST_LAUNCH == 0`。块配置 `target_block_size` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L168)

<a id="rule-596e8afbd59ee"></a> `fn`。分支 `编译分支 TEST_LAUNCH == 0`。块配置 `target_block_size` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L190)

<a id="rule-ce474d53b3620"></a> `fp8_blockscale_gemm_sm90`。块配置 `BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8263)

<a id="rule-319078b17622e"></a> `fp8_blockscale_gemm_sm90`。分支 `weight_is_fp8`。几何形状 `expected_per_block_shape` 取 `((N + BLOCK_SIZE - 1) // BLOCK_SIZE, K // BLOCK_SIZE)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8311)

<a id="rule-0d3fb4a4fd1b1"></a> `fp8_blockscale_gemm_sm90`。分支 `weight_is_fp8`。几何形状 `expected_per_token_shape` 取 `(N, K // BLOCK_SIZE)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8310)

<a id="rule-6925c6d29d0c6"></a> `fp8_quantize`。缩放项 `scale` 取 `FLOAT8_E4M3_MAX / max`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_fused_moe_autotuner.py#L43)

<a id="rule-90e914ca9375b"></a> `fuse_moe_cp_async`。tile 配置 `kGemmTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/fuse_moe.cu#L14)

<a id="rule-cef5cef9c9d61"></a> `fused_qk_rmsnorm_rope`。数据类型 `out_dtype` 取 `torch.float8_e4m3fn if output_fp8 else torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1634)

<a id="rule-5f3a2fc1f99b4"></a> `fused_qk_rmsnorm_rope`。分支 `qkv.ndim == 3`。几何形状 `out_shape_k` 取 `(batch_size, seq_len, num_heads_k, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1644)

<a id="rule-a3148a59ec971"></a> `fused_qk_rmsnorm_rope`。分支 `qkv.ndim == 3`。几何形状 `out_shape_q` 取 `(batch_size, seq_len, num_heads_q, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1643)

<a id="rule-af4d87d5b51fa"></a> `fused_qk_rmsnorm_rope`。分支 `qkv.ndim == 3`。几何形状 `out_shape_v` 取 `(batch_size, seq_len, num_heads_v, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1645)

<a id="rule-0f6c3cb3c60b7"></a> `fused_qk_rmsnorm_rope`。分支 `非（qkv.ndim == 3）`。几何形状 `out_shape_k` 取 `(num_tokens, num_heads_k, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1649)

<a id="rule-f6f51923a9fe8"></a> `fused_qk_rmsnorm_rope`。分支 `非（qkv.ndim == 3）`。几何形状 `out_shape_q` 取 `(num_tokens, num_heads_q, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1648)

<a id="rule-a1d91c74130e8"></a> `fused_qk_rmsnorm_rope`。分支 `非（qkv.ndim == 3）`。几何形状 `out_shape_v` 取 `(num_tokens, num_heads_v, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1650)

<a id="rule-ae0140f52e518"></a> `fused_rmsnorm_silu`。分支 `output_dtype_str == 'nvfp4'`。块配置 `num_blocks` 取 `C // 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L752)

<a id="rule-95b0740c10b70"></a> `fused_rmsnorm_silu`。分支 `output_dtype_str == 'nvfp4'；非（block_scale is None）`。几何形状 `expected_shape` 取 `(num_tokens, num_blocks)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L758)

<a id="rule-eae6565986795"></a> `fused_rmsnorm_silu`。分支 `非（output_dtype_str in ('bf16', 'fp8')）；output_dtype_str == 'nvfp4'`。几何形状 `expected_shape` 取 `(num_tokens, C // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L705)

<a id="rule-70832c8b9d5a5"></a> `fused_sampler_kernels`。线程布局 `kItemsPerThread` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L35)

<a id="rule-8b6eede54182e"></a> `fused_sampler_kernels`。线程数 `kThreadsPerBlock` 取 `1024`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L34)

<a id="rule-394bd0c84d29e"></a> `gated_delta_rule`。分支 `scale is None`。缩放项 `scale` 取 `1.0 / math.sqrt(K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2772)

<a id="rule-997f45d8c6c7e"></a> `gated_delta_rule`。分支 `wv_tile_v is not None and wv_tile_v < 64`。tile 配置 `wv_tile_v` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2789)

<a id="rule-501a3e332db0a"></a> `gated_delta_rule_decode`。数据类型 `target_dtype` 取 `output.dtype if output_provided else q.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L565)

<a id="rule-35b2c1070771a"></a> `gated_delta_rule_decode`。分支 `scale is None`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L561)

<a id="rule-a0309c425252b"></a> `gated_delta_rule_decode_pretranspose`。数据类型 `state_dtype` 取 `initial_state.dtype if use_pool else state.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L265)

<a id="rule-b71589b5eaa00"></a> `gated_delta_rule_decode_pretranspose`。数据类型 `target_dtype` 取 `output.dtype if output_provided else q.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L404)

<a id="rule-d378326443236"></a> `gated_delta_rule_decode_pretranspose`。分支 `scale is None`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L399)

<a id="rule-75f742580d057"></a> `gated_delta_rule_decode_pretranspose`。分支 `use_bf16_state`。数据类型 `target_dtype` 取 `output.dtype if output is not None else q.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L290)

<a id="rule-07c3907f23c25"></a> `gated_delta_rule_decode_pretranspose`。分支 `use_bf16_state`。缩放项 `scale_val` 取 `K ** (-0.5) if scale is None else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L277)

<a id="rule-447eefc8a4d4f"></a> `gated_delta_rule_mtp`。tile 配置 `wv_tile_v` 取 `_select_wide_vec_tile_v(B, HV) if T >= 2 else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3694)

<a id="rule-de7cf3e5c8e36"></a> `gated_delta_rule_mtp`。数据类型 `target_dtype` 取 `output.dtype if output_provided else q.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L772)

<a id="rule-b709503e42c97"></a> `gated_delta_rule_mtp`。分支 `recovery_steps > 0；recovery_steps == 1；wv_tile_v == 128 and B <= 32`。tile 配置 `wv_tile_v` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3713)

<a id="rule-106e7535106db"></a> `gated_delta_rule_mtp`。分支 `recovery_steps > 0；recovery_steps == 1；非（wv_tile_v == 128 and B <= 32）；wv_tile_v == 64 and B <= 8`。tile 配置 `wv_tile_v` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3715)

<a id="rule-d4e868a9bdc7c"></a> `gated_delta_rule_mtp`。分支 `scale is None`。缩放项 `scale` 取 `1.0 / math.sqrt(K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3609)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
