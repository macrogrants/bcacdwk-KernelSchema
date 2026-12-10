# PORTABLE · 内核配置如何取值（96）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-945669c22e087"></a> `_dump_function_outputs`。分支 `metadata is not None`。尺寸 `metadata['tensor_info']['total_size_mb']` 取 `metadata['tensor_info']['total_size_bytes'] / (1024 * 1024)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L1017)

<a id="rule-def14fd34703e"></a> `_estimate_ctas_per_row`。寄存器项 `ldgs_to_cause_register_spill` 取 `64 // num_elts if num_elts > 0 else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/rmsnorm_silu.py#L293)

<a id="rule-1cb04e690afe0"></a> `_expand_block_scale_tensor_shape`。分支 `len(block_scale_shape) == 2`。几何形状 `block_scale_shape[expand_dim]` 取 `block_scale_shape[expand_dim] // batch_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3952)

<a id="rule-8d4264447ae48"></a> `_expand_block_scale_tensor_shape`。分支 `len(block_scale_shape) == 2`。步幅 `block_scale_stride[0]` 取 `block_scale_stride[expand_dim] * block_scale_shape[expand_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3953)

<a id="rule-72eadae99f93e"></a> `_flash_attn_varlen_backward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `head_dim_qk ** (-0.5)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L288)

<a id="rule-077e744625211"></a> `_flash_attn_varlen_forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `head_dim_qk ** (-0.5)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L233)

<a id="rule-9a62672b97158"></a> `_fp8_moe_run_experts`。块配置 `BLOCK` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L54)

<a id="rule-0184658104769"></a> `_gdn_decode_reference`。分支 `scale is None or scale == 0.0`。缩放项 `scale` 取 `1.0 / math.sqrt(K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gdn.py#L49)

<a id="rule-485ff9e8d2402"></a> `_gdn_mtp_reference`。分支 `scale is None or scale == 0.0`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gdn.py#L540)

<a id="rule-d665ae46db907"></a> `_gdn_prefill_reference`。分支 `scale is None or scale == 0.0`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gdn.py#L272)

<a id="rule-8763e6ee14b13"></a> `_gen_module`。缩放项 `state_scale_type` 取 `_dtype_map[state_scale_dtype] if state_scale_dtype is not None else 'void'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/mamba/selective_state_update.py#L103)

<a id="rule-89475aac3cd14"></a> `_generate_block_kvcache`。块配置 `num_blocks` 取 `math.ceil(seqlen_k / paged_kv_block_size) * batch_size * 3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2144)

<a id="rule-461c5b23c86cb"></a> `_generate_block_kvcache`。块配置 `num_blocks` 取 `math.ceil(seqlen_k / paged_kv_block_size) * batch_size * 3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2144)

<a id="rule-a829ee83ca130"></a> `_generate_conv2d_problem`。分支 `conv_kind == 'fprop'`。尺寸 `tensor_A_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L104)

<a id="rule-a3a059b4cb8c5"></a> `_generate_conv2d_problem`。分支 `conv_kind == 'fprop'`。尺寸 `tensor_A_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L104)

<a id="rule-d071263b39d33"></a> `_generate_conv2d_problem`。分支 `conv_kind == 'fprop'`。尺寸 `tensor_A_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L104)

<a id="rule-987f791582087"></a> `_generate_conv2d_problem`。分支 `conv_kind == 'fprop'`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L105)

<a id="rule-0fb08eb20e96e"></a> `_generate_conv2d_problem`。分支 `conv_kind == 'fprop'`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L105)

<a id="rule-b7d363f1f4e53"></a> `_generate_conv2d_problem`。分支 `conv_kind == 'fprop'`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L105)

<a id="rule-38fb19c6ee1fb"></a> `_generate_conv2d_problem`。分支 `conv_kind == 'fprop'`。尺寸 `tensor_C_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L106)

<a id="rule-0e1fcce0b91b8"></a> `_generate_conv2d_problem`。分支 `conv_kind == 'fprop'`。尺寸 `tensor_C_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L106)

<a id="rule-d442ea34f3352"></a> `_generate_conv2d_problem`。分支 `conv_kind == 'fprop'`。尺寸 `tensor_C_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L106)

<a id="rule-b074787772636"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；conv_kind == 'dgrad'`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L108)

<a id="rule-de8809ba53ff9"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；conv_kind == 'dgrad'`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L108)

<a id="rule-3044583b1c9c9"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；conv_kind == 'dgrad'`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L108)

<a id="rule-6c01f0343c8df"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；conv_kind == 'dgrad'`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L109)

<a id="rule-a367ddc1ae157"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；conv_kind == 'dgrad'`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L109)

<a id="rule-5fded71ec2aac"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；conv_kind == 'dgrad'`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L109)

<a id="rule-b312d1fee7f1a"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；conv_kind == 'dgrad'`。尺寸 `tensor_C_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L110)

<a id="rule-4f89d5453d472"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；conv_kind == 'dgrad'`。尺寸 `tensor_C_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L110)

<a id="rule-3b6ef6d7ff1d0"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；conv_kind == 'dgrad'`。尺寸 `tensor_C_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L110)

<a id="rule-a44905b50d94d"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；非（conv_kind == 'dgrad'）`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L112)

<a id="rule-11ebca8706a1a"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；非（conv_kind == 'dgrad'）`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L112)

<a id="rule-fec19829fc9ce"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；非（conv_kind == 'dgrad'）`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L112)

<a id="rule-dbda15e7a2f76"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；非（conv_kind == 'dgrad'）`。尺寸 `tensor_B_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L113)

<a id="rule-fd9898bc20914"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；非（conv_kind == 'dgrad'）`。尺寸 `tensor_B_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L113)

<a id="rule-177310b2e8850"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；非（conv_kind == 'dgrad'）`。尺寸 `tensor_B_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L113)

<a id="rule-d2c8187d7290e"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；非（conv_kind == 'dgrad'）`。尺寸 `tensor_C_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L114)

<a id="rule-8c4376975385c"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；非（conv_kind == 'dgrad'）`。尺寸 `tensor_C_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L114)

<a id="rule-33855646806a2"></a> `_generate_conv2d_problem`。分支 `非（conv_kind == 'fprop'）；非（conv_kind == 'dgrad'）`。尺寸 `tensor_C_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L114)

<a id="rule-db0c66161cbdc"></a> `_get_3d_shape_stride_from_vector`。几何形状 `shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3427)

<a id="rule-d0ddc9a6552ca"></a> `_get_3d_shape_stride_from_vector`。步幅 `stride` 取 `[1, 1, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3428)

<a id="rule-a93ccf9acf8ba"></a> `_get_compiled_kernel_mxfp4`。数据类型 `cutlass_dtype` 取 `cutlass.BFloat16 if is_bfloat16 else cutlass.Float16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L808)

<a id="rule-55c4d55dfb3df"></a> `_get_compiled_kernel_mxfp8_linear`。数据类型 `cutlass_dtype` 取 `cutlass.BFloat16 if is_bfloat16 else cutlass.Float16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L756)

<a id="rule-e6de434c5a3df"></a> `_get_compiled_kernel_mxfp8_swizzled`。数据类型 `cutlass_dtype` 取 `cutlass.BFloat16 if is_bfloat16 else cutlass.Float16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L807)

<a id="rule-8a0b23cbaca22"></a> `_get_compiled_kernel_nvfp4`。数据类型 `_dtype_map` 取 `{'float16': cutlass.Float16, 'bfloat16': cutlass.BFloat16, 'float8_e4m3fn': cutlass.Float8E4M3FN}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1352)

<a id="rule-195f0187425e3"></a> `_get_compiled_kernel_nvfp4_per_token`。数据类型 `_dtype_map` 取 `{'float16': cutlass.Float16, 'bfloat16': cutlass.BFloat16}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1436)

<a id="rule-6112f50c56a69"></a> `_get_compiled_kernel_nvfp4_tma`。数据类型 `_dtype_map` 取 `{'float16': cutlass.Float16, 'bfloat16': cutlass.BFloat16}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1518)

<a id="rule-9697ad96a2688"></a> `_get_compiled_vtile_kernel`。tile 配置 `NUM_V_TILES` 取 `HEAD_DIM // V_TILE_ROWS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1720)

<a id="rule-886f31d3b0c6e"></a> `_get_compiled_vtile_spec_decode_d128_kernel`。tile 配置 `NUM_V_TILES` 取 `HEAD_DIM // V_TILE_ROWS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1796)

<a id="rule-a808fb9d88464"></a> `_infer_merge`。几何形状 `merged_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L76)

<a id="rule-12404255a0f1d"></a> `_infer_merge`。几何形状 `merged_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L76)

<a id="rule-cc525cdef8fae"></a> `_infer_merge`。几何形状 `merged_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L76)

<a id="rule-f97a06cba3b61"></a> `_init_moe_weights`。分支 `quant_dtype == 'nvfp4'`。访存 swizzle `is_sf_swizzled_layout` 取 `True`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L345)

<a id="rule-48d686730433a"></a> `_init_moe_weights`。分支 `非（quant_dtype == 'nvfp4'）；quant_dtype == 'fp8_block_scale'`。缩放项 `weights['gemm1_weights_scale']` 取 `2.0 * torch.ones((num_experts_local, 2 * intermediate_size // 128, hidden_size // 128), device=device, dtype=torch.float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L440)

<a id="rule-49fbcb0f218e5"></a> `_init_moe_weights`。分支 `非（quant_dtype == 'nvfp4'）；quant_dtype == 'fp8_block_scale'`。缩放项 `weights['gemm2_weights_scale']` 取 `2.0 * torch.ones((num_experts_local, hidden_size // 128, intermediate_size // 128), device=device, dtype=torch.float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L445)

<a id="rule-9c52365482316"></a> `_kv_prep_reference`。块配置 `max_num_stem_blocks` 取 `max_kv_padded // stem_block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L199)

<a id="rule-e3786e7e58d78"></a> `_kv_prep_reference`。块配置 `nblock` 取 `(seqlen_b + stem_block_size - 1) // stem_block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L237)

<a id="rule-79959d5465605"></a> `_kv_prep_reference`。块配置 `nblock` 取 `k_padded // stem_block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L256)

<a id="rule-751f3020af781"></a> `_kv_prep_reference`。块配置 `nblock` 取 `k_padded // stem_block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L280)

<a id="rule-1f5da424354e0"></a> `_kv_prep_reference`。块配置 `sample_per_block` 取 `stem_block_size // stem_stride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L195)

<a id="rule-c5cc848148735"></a> `_kv_prep_reference`。缩放项 `K_scaled` 取 `K_dense * kscale_per_token.unsqueeze(-1)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L224)

<a id="rule-fe9b95c42fb6f"></a> `_kv_prep_reference`。分支 `row < seqlen_b`。缩放项 `v_scaled` 取 `V_dense[b, :, row, :] * vscale.unsqueeze(-1)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L265)

<a id="rule-f8ea1d29fff7b"></a> `_make_common_inputs`。缩放项 `mhc_scale` 取 `torch.randn((3,), dtype=torch.float32, device='cuda') * 0.1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mhc/test_mhc_pre_big_fuse.py#L105)

<a id="rule-1d7ca79a1521d"></a> `_make_struct_type.tuple_to_struct_cast`。分支 `isinstance(fromty, types.UniTuple)`。类型 `element_types` 取 `[fromty.dtype] * tuple_size`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L220)

<a id="rule-fa4fd21e912a9"></a> `_make_tensors`。几何形状 `shape_kv` 取 `(batch, task.nheads_kv, task.seqlen_k, task.headdim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/autotune.py#L361)

<a id="rule-68a79657b3b26"></a> `_make_tensors`。几何形状 `shape_q` 取 `(batch, task.nheads_q, task.seqlen_q, task.headdim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/autotune.py#L360)

<a id="rule-bb53c8be347db"></a> `_metadata_shape_latency_us`。几何形状 `shape` 取 `shapes.get(shape_id) if isinstance(shapes, dict) else None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L275)

<a id="rule-142fbcc9884ff"></a> `_metrics`。几何形状 `shapes` 取 `shapes if isinstance(shapes, dict) and mode != 'correctness_only' else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/tool_results.py#L170)

<a id="rule-aea501d026903"></a> `_mla_attn`。块配置 `BLOCK_H` 取 `16`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/benchmark/bench_flash_mla.py#L238)

<a id="rule-2c47dec4ea5dc"></a> `_mla_attn`。块配置 `BLOCK_N` 取 `64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/benchmark/bench_flash_mla.py#L239)

<a id="rule-110fc6b144f5a"></a> `_mm_bf16_fp4_cute_dsl_reference`。tile 配置 `(k_tiles, n_tiles)` 取 `(k // 16, n // 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L515)

<a id="rule-526eadfc65f14"></a> `_mm_bf16_fp4_cute_dsl_reference`。tile 配置 `k_half_in_tile` 取 `(lane % 4)[:, None] + torch.tensor([0, 4, 0, 4], device=device, dtype=torch.long)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L521)

<a id="rule-6fbf38625dcb2"></a> `_mm_bf16_fp4_cute_dsl_reference`。tile 配置 `n_in_tile` 取 `base_n[:, None] + torch.tensor([[0, 0, 16, 16], [32, 32, 48, 48]], device=device, dtype=torch.long)[u32_pos % 2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L524)

<a id="rule-167bbff2ac3ce"></a> `_mm_fp4_reference`。缩放项 `A_scaled` 取 `A_fp32 * a_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L175)

<a id="rule-3cfb4d8196f3d"></a> `_mm_fp4_reference`。缩放项 `B_scaled` 取 `B_fp32 * b_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L176)

<a id="rule-809ea331ce4d2"></a> `_mm_mxfp8_reference`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L144)

<a id="rule-c1b23daaf7ffb"></a> `_mm_mxfp8_reference`。缩放项 `A_scaled` 取 `A_fp32 * a_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L150)

<a id="rule-2003cc22f9053"></a> `_mm_mxfp8_reference`。缩放项 `B_scaled` 取 `B_fp32 * b_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L151)

<a id="rule-d5fed08a0a034"></a> `_moe_fp4_block_scale_init`。缩放项 `(gemm1_weights_chunks, gemm1_scale_chunks)` 取 `([], [])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1671)

<a id="rule-930117643406c"></a> `_moe_fp4_block_scale_init`。缩放项 `(gemm2_weights_chunks, gemm2_scale_chunks)` 取 `([], [])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1694)

<a id="rule-83e36d92ec90d"></a> `_mxfp8_swizzled_scale_len`。分支 `swizzle_layout == SfLayout.layout_128x4`。tile 配置 `num_k_tiles` 取 `_pad_up(k, 128) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6115)

<a id="rule-53c17409d4c1d"></a> `_mxfp8_swizzled_scale_len`。分支 `非（swizzle_layout == SfLayout.layout_128x4）；swizzle_layout == SfLayout.layout_8x4`。tile 配置 `num_k_tiles` 取 `_pad_up(k, 128) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6119)

<a id="rule-1b30056142cf0"></a> `_normalize_sparse_mla_indices_and_lens`。分支 `非（indices.ndim == 3）；indices.ndim == 2`。几何形状 `expected_shape` 取 `(batch_size * q_len_per_request, sparse_topk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L195)

<a id="rule-67d4f2328a571"></a> `_normalize_sparse_mla_indices_and_lens`。分支 `非（lens.ndim == 2）；lens.ndim == 1`。几何形状 `expected_lens_shape` 取 `(batch_size * q_len_per_request,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L225)

<a id="rule-7db2c9657b85c"></a> `_optimizer_result_from_eval`。几何形状 `correctness_shapes` 取 `correctness_shapes if isinstance(correctness_shapes, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/transport_results.py#L297)

<a id="rule-bc01a5f50a9cc"></a> `_optimizer_result_from_eval`。几何形状 `shape_result` 取 `shape_result if isinstance(shape_result, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/transport_results.py#L316)

<a id="rule-e942abe2210a7"></a> `_optimizer_result_from_eval`。分支 `require_performance`。几何形状 `latency_by_shape[shape_id]` 取 `statistics.median(sample_ms) * 1000.0`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/transport_results.py#L362)

<a id="rule-9cda68243ae3c"></a> `_optimizer_result_from_eval`。分支 `require_performance`。几何形状 `performance_shapes` 取 `performance_shapes if isinstance(performance_shapes, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/transport_results.py#L339)

<a id="rule-2f87daedb9b82"></a> `_optimizer_result_from_eval`。分支 `require_performance`。几何形状 `shape_result` 取 `shape_result if isinstance(shape_result, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/transport_results.py#L346)

<a id="rule-54f3c468ff819"></a> `_pad_inner`。几何形状 `pad_shape[dim]` 取 `shape[dim] + pad`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4306)

<a id="rule-e5700b724bcdc"></a> `_pad_outer`。几何形状 `pad_shape[1]` 取 `shape[1] + pad`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4295)

<a id="rule-c42a7b073b3a7"></a> `_parsed_command_parts`。MMA 组织 `command` 取 `parts[1:] if parts and parts[0] == '--' else list(parts)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_syntax.py#L12)

<a id="rule-c1b50756071a1"></a> `_per_tensor_symmetric_quant_fp8`。缩放项 `scale` 取 `amax / fp8_max if amax > 0 else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L752)

<a id="rule-d079b0fcc44e7"></a> `_profile_measurement_scope`。线程布局 `_profile_measurement_thread_local.active` 取 `True`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L701)

<a id="rule-71e60d07795a8"></a> `_quantize_fp4_block_scale`。缩放项 `block_scale` 取 `amax / 6.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/quantize.py#L82)

<a id="rule-e38b48032a9e4"></a> `_quantize_fp4_block_scale`。分支 `global_scale is not None`。缩放项 `block_scale` 取 `block_scale * gs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/quantize.py#L86)

<a id="rule-a284b8bc52436"></a> `_quantize_fp4_block_scale`。分支 `global_scale is not None`。缩放项 `scaled` 取 `blocks * global_scale.to(torch.float32).reshape(()) / actual_scale.unsqueeze(-1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/quantize.py#L108)

<a id="rule-e3a9489daa189"></a> `_quantize_fp4_block_scale`。分支 `非（global_scale is not None）`。缩放项 `scaled` 取 `blocks / actual_scale.unsqueeze(-1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/quantize.py#L114)

<a id="rule-debfe0d2a3ff8"></a> `_quantize_mxfp8`。缩放项 `block_scale` 取 `amax / 448.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/quantize.py#L132)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
