# PORTABLE · 内核配置如何取值（112）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-fb43df15c978d"></a> `get_fp4_quantization_module.silu_and_mul_scaled_nvfp4_experts_quantize_sm100`。缩放项 `scale_k` 取 `k // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L588)

<a id="rule-aa5b47682f5e1"></a> `get_fp4_shape`。几何形状 `scale_shape` 取 `round_up(m, 128) * round_up(input_shape[-1] // sf_vec_size, 4) if is_swizzled_layout else m * (input_shape[-1] // sf_vec_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/utils.py#L402)

<a id="rule-e13bff529c3e3"></a> `get_gemm_bf16xfp32_workspace`。tile 配置 `min_tile_m` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/gemm.py#L9)

<a id="rule-b137b2be41105"></a> `get_gemm_bf16xfp32_workspace`。tile 配置 `min_tile_n` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/gemm.py#L10)

<a id="rule-ede87f03f756e"></a> `get_gemm_configs`。数据类型 `dtype_list` 取 `[dtype_a.lower(), dtype_b.lower(), dtype_acc.lower(), dtype_c.lower() if dtype_c is not None else dtype_d.lower(), dtype_d.lower()]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics.py#L182)

<a id="rule-7f9b5422b7517"></a> `get_gemm_configs`。数据类型 `dtype_list` 取 `[dtype_a.lower(), dtype_b.lower(), dtype_acc.lower(), dtype_c.lower() if dtype_c is not None else dtype_d.lower(), dtype_d.lower()]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics.py#L182)

<a id="rule-ebc96bbb75b35"></a> `get_gemm_sm120_module_cutlass_fp8.cutlass_fp8_gemm_runner.CutlassFp8GemmRunner.forward`。缩放项 `scale_gran_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L901)

<a id="rule-60bb0f2a606f5"></a> `get_gemm_sm120_module_cutlass_fp8.cutlass_fp8_gemm_runner.CutlassFp8GemmRunner.forward`。缩放项 `scale_gran_m` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L899)

<a id="rule-642d3cdefec83"></a> `get_gemm_sm120_module_cutlass_fp8.cutlass_fp8_gemm_runner.CutlassFp8GemmRunner.forward`。缩放项 `scale_gran_n` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L900)

<a id="rule-efb9f296acb86"></a> `get_gemm_sm120_module_cutlass_fp8.cutlass_fp8_gemm_runner.CutlassFp8GemmRunner.forward`。分支 `scale_a.numel() == 1`。缩放项 `scale_k_count` 取 `(k_padded + scale_gran_k - 1) // scale_gran_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L969)

<a id="rule-92cb1d339336f"></a> `get_gemm_sm120_module_cutlass_fp8.cutlass_fp8_gemm_runner.CutlassFp8GemmRunner.forward`。分支 `scale_a.numel() == 1`。缩放项 `scale_m_count` 取 `(batch_size * m_dim + scale_gran_m - 1) // scale_gran_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L966)

<a id="rule-8917092c88618"></a> `get_gemm_sm120_module_cutlass_fp8.cutlass_fp8_gemm_runner.CutlassFp8GemmRunner.forward`。分支 `scale_b.numel() == 1`。缩放项 `scale_k_count` 取 `(k_padded + scale_gran_k - 1) // scale_gran_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L982)

<a id="rule-7c7e21101683e"></a> `get_gemm_sm120_module_cutlass_fp8.cutlass_fp8_gemm_runner.CutlassFp8GemmRunner.forward`。分支 `scale_b.numel() == 1`。缩放项 `scale_n_count` 取 `(batch_size * n_padded + scale_gran_n - 1) // scale_gran_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L979)

<a id="rule-07638bb1e8181"></a> `get_kernel_code`。块配置 `sage_block_size_k` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L628)

<a id="rule-23f41c2c027be"></a> `get_kernel_code`。块配置 `sage_block_size_q` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L627)

<a id="rule-50334c96e7ef9"></a> `get_kernel_code`。块配置 `sage_block_size_v` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L629)

<a id="rule-9bf520e767b04"></a> `get_kernel_code`。注意力头配置 `kernel_traits_header` 取 `'fmha::ws::Kernel_traits_Hopper_qgmma_e4m3_fp32<' if fp8_kernel else f'fmha::ws::Kernel_traits<fmha::{instruction_traits},'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L617)

<a id="rule-d7f155ceb8b33"></a> `get_kernel_features`。缩放项 `scale_factor_D_type` 取 `operation.ScaleFactorD.element if hasattr(operation, 'ScaleFactorD') else DataType.void`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L135)

<a id="rule-a45ffc72c464c"></a> `get_kernel_features`。缩放项 `scale_factor_D_type` 取 `operation.ScaleFactorD.element if hasattr(operation, 'ScaleFactorD') else DataType.void`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L139)

<a id="rule-85ec685db40d9"></a> `get_kernel_features`。缩放项 `scale_factor_D_type` 取 `operation.ScaleFactorD.element if hasattr(operation, 'ScaleFactorD') else DataType.void`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L135)

<a id="rule-405c3f1caf88b"></a> `get_kernel_features`。缩放项 `scale_factor_D_type` 取 `operation.ScaleFactorD.element if hasattr(operation, 'ScaleFactorD') else DataType.void`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L134)

<a id="rule-2ce5b0b4fdafa"></a> `get_kernel_features`。缩放项 `scale_factor_D_type` 取 `operation.ScaleFactorD.element if hasattr(operation, 'ScaleFactorD') else DataType.void`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L134)

<a id="rule-2b2644804710d"></a> `get_kernel_features`。缩放项 `scale_factor_D_type` 取 `operation.ScaleFactorD.element if hasattr(operation, 'ScaleFactorD') else DataType.void`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L134)

<a id="rule-fececc32ee733"></a> `get_mtp_config`。分支 `work_units <= 64`。共享内存配置 `(tile_v, ilp_rows, use_smem_v)` 取 `(8, 2, False)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L94)

<a id="rule-1ce8a36c8bc65"></a> `get_mtp_config`。分支 `非（work_units <= 64）；work_units <= 128`。共享内存配置 `(tile_v, ilp_rows, use_smem_v)` 取 `(16, 4, False)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L96)

<a id="rule-bf995f63e9e97"></a> `get_mtp_config`。分支 `非（work_units <= 64）；非（work_units <= 128）；work_units <= 448；seq_len <= 2`。共享内存配置 `(tile_v, ilp_rows, use_smem_v)` 取 `(16, 2, False)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L99)

<a id="rule-bb40848d17da8"></a> `get_mtp_config`。分支 `非（work_units <= 64）；非（work_units <= 128）；work_units <= 448；非（seq_len <= 2）`。共享内存配置 `(tile_v, ilp_rows, use_smem_v)` 取 `(32, 4, False)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L101)

<a id="rule-2f7fe2e2691b6"></a> `get_mtp_config`。分支 `非（work_units <= 64）；非（work_units <= 128）；非（work_units <= 448）；work_units <= 1024`。共享内存配置 `(tile_v, ilp_rows, use_smem_v)` 取 `(32, 4, False)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L103)

<a id="rule-44519b15509f1"></a> `get_mtp_config`。分支 `非（work_units <= 64）；非（work_units <= 128）；非（work_units <= 448）；非（work_units <= 1024）`。tile 配置 `tile_v` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L106)

<a id="rule-741a8d5df012c"></a> `get_mxfp8_grouped_quantization_module._fake_mxfp8_grouped_quantize`。缩放项 `scale_k` 取 `padded_k // 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L356)

<a id="rule-e3662ae316a32"></a> `get_mxfp8_grouped_quantization_module.mxfp8_grouped_quantize_impl`。缩放项 `blockscale_offsets` 取 `group_ids * padded_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L330)

<a id="rule-3810d265f8576"></a> `get_mxfp8_grouped_quantization_module.mxfp8_grouped_quantize_impl`。缩放项 `scale_k` 取 `padded_k // 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L305)

<a id="rule-dd5d669c50f83"></a> `get_num_cached_for_topk`。共享内存配置 `shared_per_block` 取 `get_shared_bytes_per_block_optin(device) // blocks_per_sm`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/topk.py#L378)

<a id="rule-681771f95ca30"></a> `get_num_cached_for_topk`。块配置 `blocks_per_sm` 取 `65536 // (threads_per_block * regs_per_thread)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/topk.py#L376)

<a id="rule-c1e65573d47aa"></a> `get_num_cached_for_topk`。线程布局 `regs_per_thread` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/topk.py#L374)

<a id="rule-167ae45e3ec7b"></a> `get_num_cached_for_topk`。线程数 `threads_per_block` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/topk.py#L375)

<a id="rule-939d0215f5f26"></a> `get_operator_class`。缩放项 `is_block_scaled_op` 取 `IsBlockScaledTensorOp<TiledMma>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/mma.hpp#L64)

<a id="rule-ceb8d53a943fb"></a> `get_operator_class`。缩放项 `is_block_scaled_op` 取 `IsBlockScaledTensorOp<TiledMma>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/mma.hpp#L64)

<a id="rule-4817857afc27f"></a> `get_sampling_module._fake_min_p_sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L399)

<a id="rule-68a4f33156e44"></a> `get_sampling_module._fake_sampling_from_logits`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L149)

<a id="rule-09267271e9389"></a> `get_sampling_module._fake_sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L203)

<a id="rule-f90946faaf775"></a> `get_sampling_module._fake_top_k_sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L333)

<a id="rule-3d9f64336c602"></a> `get_sampling_module._fake_top_k_top_p_sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L471)

<a id="rule-0265790e2a8e9"></a> `get_sampling_module._fake_top_p_sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L269)

<a id="rule-ad133d6c1a313"></a> `get_sampling_module.min_p_sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L361)

<a id="rule-98e2d48cba4b1"></a> `get_sampling_module.sampling_from_logits`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L118)

<a id="rule-5ce358689a126"></a> `get_sampling_module.sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L167)

<a id="rule-43bda1104262c"></a> `get_sampling_module.top_k_sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L295)

<a id="rule-becc50a0eeea7"></a> `get_sampling_module.top_k_top_p_sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L429)

<a id="rule-ce5326a8d888d"></a> `get_sampling_module.top_p_sampling_from_probs`。数据类型 `out_dtype` 取 `indices.dtype if indices is not None else torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L231)

<a id="rule-560b147b2abca"></a> `get_shuffle_block_size`。块配置 `shuffle_block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L826)

<a id="rule-3d0064a051e0b"></a> `get_shuffle_block_size`。分支 `epilogue_tile_m % 128 == 0`。块配置 `shuffle_block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L828)

<a id="rule-011879a1236e2"></a> `get_smem_config`。共享内存配置 `smem_a_per_stage` 取 `load_block_m * block_k * ab_elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L427)

<a id="rule-29ed716151bce"></a> `get_smem_config`。共享内存配置 `smem_b_per_stage` 取 `load_block_n * block_k * ab_elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L428)

<a id="rule-9decc83534fc7"></a> `get_smem_config`。坐标布局 `layout_ad_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L423)

<a id="rule-9af1280d5ca14"></a> `get_smem_config`。屏障 `smem_barrier` 取 `num_stages * 8 * 3 + 2 * 8 * 2 + 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L440)

<a id="rule-bcd9dad1fa18b"></a> `get_smem_config`。缩放项 `smem_scales_a_per_stage` 取 `sf_block_m * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L433)

<a id="rule-6541d97a08cac"></a> `get_smem_config`。缩放项 `smem_scales_b_per_stage` 取 `sf_block_n * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L434)

<a id="rule-52bfb139ee5b2"></a> `get_tile_scheduler_arguments_3x`。分支 `非（tile_scheduler in [TileSchedulerType.Default, TileSchedulerType.Persistent]）；tile_scheduler == TileSchedulerType.StreamK`。所选模式 `reduction_mode` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/c_types.py#L148)

<a id="rule-32aec1a739139"></a> `get_tile_scheduler_arguments_3x`。分支 `非（tile_scheduler in [TileSchedulerType.Default, TileSchedulerType.Persistent]）；tile_scheduler == TileSchedulerType.StreamK`。所选模式 `reduction_mode` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/c_types.py#L148)

<a id="rule-e20d45e10b36b"></a> `get_tile_scheduler_arguments_3x`。分支 `非（tile_scheduler in [TileSchedulerType.Default, TileSchedulerType.Persistent]）；tile_scheduler == TileSchedulerType.StreamK`。所选模式 `reduction_mode` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/c_types.py#L148)

<a id="rule-109dcb1f7a136"></a> `get_tma_aligned_size`。对齐要求 `alignment` 取 `tma_alignment_bytes // element_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L128)

<a id="rule-ea2804ae36a8b"></a> `get_tma_aligned_size`。对齐要求 `tma_alignment_bytes` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L126)

<a id="rule-24b466a34aa75"></a> `get_trtllm_gen_prefill_module._paged_run`。分支 `isinstance(bmm1_scale, torch.Tensor)`。缩放项 `bmm1_scale` 取 `bmm1_scale * log2e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L252)

<a id="rule-af081d5f1b7cd"></a> `get_trtllm_gen_prefill_module._paged_run`。分支 `非（lse is not None）`。步幅 `lse_stride_heads` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L263)

<a id="rule-7a7467fb5d928"></a> `get_trtllm_gen_prefill_module._paged_run`。分支 `非（lse is not None）`。步幅 `lse_stride_tokens` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L262)

<a id="rule-986e499ec4835"></a> `get_trtllm_moe_sm100_module.MoERunner.forward`。缩放项 `hidden_states_scale` 取 `moe_inputs.hidden_states_scale if trtllm_gen_dtype_has_scale(self.dtype_act) else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L1341)

<a id="rule-8dffbe2e9fdff"></a> `get_trtllm_moe_sm100_module.trtllm_fp8_block_scale_moe_op`。数据类型 `dtype_act` 取 `DtypeTrtllmGen.E4m3 if fp8_quantization_type == Fp8QuantizationType.DeepSeekFp8 else DtypeTrtllmGen.MxE4m3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L2086)

<a id="rule-5cd03e4df6228"></a> `get_trtllm_moe_sm100_module.trtllm_fp8_block_scale_moe_op`。数据类型 `dtype_weights` 取 `DtypeTrtllmGen.E4m3 if fp8_quantization_type == Fp8QuantizationType.DeepSeekFp8 else DtypeTrtllmGen.MxE4m3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L2091)

<a id="rule-c606f24ea4014"></a> `git_files`。MMA 组织 `command` 取 `['git', 'ls-tree', '-r', '-z', revision]`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/common.py#L104)

<a id="rule-52f68960fc81d"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GEMM_GROUP_GEMM_CUH_`。流水级数 `NUM_STAGES` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm.cuh#L42)

<a id="rule-16ffe566a4df7"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GEMM_GROUP_GEMM_CUH_`。流水级数 `NUM_STAGES` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm.cuh#L39)

<a id="rule-8687c9d26f2f1"></a> `group_gemm_cp_async`。tile 配置 `kTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L33)

<a id="rule-a8ce606be8e61"></a> `group_gemm_fp8_nt_groupwise`。几何形状 `out_shape` 取 `(a.shape[0], n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7274)

<a id="rule-091e1ec7b9e1f"></a> `group_gemm_mxfp8_mxfp4_nt_groupwise`。几何形状 `out_shape` 取 `(a.shape[0], n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7522)

<a id="rule-8473b59c46b40"></a> `group_gemm_nvfp4_nt_groupwise`。几何形状 `out_shape` 取 `(a.shape[0], n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7774)

<a id="rule-6a5d935cf2433"></a> `hadamard_runner`。缩放项 `scale` 取 `1.0 / math.sqrt(1 << (N - 1).bit_length())`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_hadamard.py#L87)

<a id="rule-93721ad8e2329"></a> `hd_displot`。tile 配置 `quartiles_of_interest` 取 `[0.25, 0.5, 0.75]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/benchmarks/scripts/analyze.py#L618)

<a id="rule-ea325a5a99d08"></a> `hd_quantiles`。tile 配置 `hd_quantiles` 取 `[min_sample] + list(hdquantiles(samples, quantiles)) + [max_sample]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/benchmarks/scripts/analyze.py#L517)

<a id="rule-67c9718377972"></a> `heft_scheduler`。数量 `num_samples` 取 `5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/scheduler.cuh#L424)

<a id="rule-dd22da423d07f"></a> `horiz`。warp 数 `NUM_TMA_WARPS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L51)

<a id="rule-dbf7732e7618a"></a> `horiz`。warp 数 `NUM_WARPS` 取 `NUM_COMPUTE_WARPS_PER_GROUP + NUM_TMA_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L52)

<a id="rule-af73b9390cff2"></a> `horiz`。warp 配置 `ROWS_PER_WARP` 取 `warpSize / LANES_PER_ROW`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L54)

<a id="rule-1547d060d0f41"></a> `horiz`。参与组或分组 `NUM_COMPUTE_WARPS_PER_GROUP` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L50)

<a id="rule-ab455906acb00"></a> `host_segmented_sort`。分支 `vals is None；order is cuda.compute.SortOrder.DESCENDING`。数据类型 `signed_dtype` 取 `np.dtype(keys.dtype.name.replace('uint', 'int')) if np.issubdtype(keys.dtype, np.unsignedinteger) else keys.dtype`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_sort.py#L83)

<a id="rule-3e740d7d97aa0"></a> `hybrid_ep::combine`。参与组或分组 `INTER_NODE_G2S_GROUP_WARPS` 取 `multinode_layout ? 1 : 2`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4566)

<a id="rule-5b62d8965a31e"></a> `hybrid_ep::combine`。参与组或分组 `INTER_NODE_RDMA_GROUP_WARPS` 取 `multinode_layout ? 1 : 0`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4568)

<a id="rule-c2731ad6f4221"></a> `hybrid_ep::combine`。参与组或分组 `INTER_NODE_RED_GROUP_WARPS` 取 `4`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4562)

<a id="rule-c959df155b92f"></a> `hybrid_ep::combine`。参与组或分组 `INTRA_NODE_G2S_GROUP_WARPS` 取 `multinode_layout ? 1 : 0`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4564)

<a id="rule-00247f441e30f"></a> `hybrid_ep::combine`。参与组或分组 `INTRA_NODE_RED_GROUP_WARPS` 取 `multinode_layout ? 4 : 0`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4560)

<a id="rule-2b922aa8d3052"></a> `hybrid_ep::combine`。坐标布局 `multinode_layout` 取 `(NUM_LSA_TEAMS != 1)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4559)

<a id="rule-b9516444c87ef"></a> `hybrid_ep::combine`。流水模式 `NUM_OF_DATA_PIPELINE_PER_BLOCK` 取 `multinode_layout ? 1 : 2`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4575)

<a id="rule-0147e5ca4806e"></a> `hybrid_ep::dispatch`。参与组或分组 `INTER_NODE_GROUP_WARPS` 取 `multinode_layout ? HYBRIDEP_DISPATCH_N2N_WARPS : 0`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4449)

<a id="rule-3c0dbdb503c21"></a> `hybrid_ep::dispatch`。参与组或分组 `INTRA_NODE_G2S_GROUP_WARPS` 取 `NUM_PIPELINES`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4451)

<a id="rule-02b38bc91d3f4"></a> `hybrid_ep::dispatch`。参与组或分组 `INTRA_NODE_S2G_GROUP_WARPS` 取 `NUM_PIPELINES`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4453)

<a id="rule-c10147ce59c59"></a> `hybrid_ep::dispatch`。坐标布局 `multinode_layout` 取 `(NUM_LSA_TEAMS != 1)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4447)

<a id="rule-820916ed9a6a7"></a> `hybrid_ep::dispatch`。块配置 `BLOCK_DIM` 取 `INTER_NODE_GROUP::size() + INTRA_NODE_G2S_GROUP::size() + INTRA_NODE_S2G_GROUP::size()`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4495)

<a id="rule-a644324ab6742"></a> `hybrid_ep::dispatch`。分支 `编译分支 HYBRIDEP_ENABLE_WARP_TIMING`。warp 数 `WT_WARPS_PER_BLOCK` 取 `BLOCK_DIM / 32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4498)

<a id="rule-d7ba79774119e"></a> `hybrid_ep::metadata_preprocessing`。warp 数 `NUM_OF_WARPS_PER_BLOCK_SCAN` 取 `NUM_THREADS_PER_BLOCK / 32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4409)

<a id="rule-e576017fab543"></a> `hyperloglog`。分支 `编译分支 _CUDAX___CUCO_HYPERLOGLOG_CUH`。线程布局 `thread_scope` 取 `_Scope`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/hyperloglog.cuh#L58)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
