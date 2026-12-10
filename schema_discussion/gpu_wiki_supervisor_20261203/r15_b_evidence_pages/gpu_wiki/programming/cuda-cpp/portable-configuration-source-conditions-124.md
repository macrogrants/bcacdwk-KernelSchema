# PORTABLE · 内核配置如何取值（124）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b044f5a915e48"></a> `testRmsnormFp4quant`。分支 `num_heads is not None`。几何形状 `input_shape` 取 `(batch_size, num_heads, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1312)

<a id="rule-351a042ff0229"></a> `testRmsnormFp4quant`。分支 `out_dtype == 'nvfp4'`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1281)

<a id="rule-58e1cc6c9a4ab"></a> `testRmsnormFp4quant`。分支 `非（num_heads is not None）`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1314)

<a id="rule-377b709aa05e1"></a> `testRmsnormFp4quant`。分支 `非（out_dtype == 'nvfp4'）；out_dtype == 'mxfp4'`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1283)

<a id="rule-de9a2d03d4049"></a> `testRmsnormQuant`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L896)

<a id="rule-b1e5c7bd43ca7"></a> `testTrtllmFp4BlockScaleMoe`。分支 `fp4_mode == 'mxfp4_bf16'`。缩放项 `hidden_states_scale_linear_fp4` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L611)

<a id="rule-3190f549879e5"></a> `testTrtllmFp4BlockScaleMoe`。分支 `非（fp4_mode == 'mxfp4_bf16'）；非（fp4_mode == 'mxfp4_mxfp8'）`。缩放项 `expected_scale_elems` 取 `num_tokens * hidden_size // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L635)

<a id="rule-a0fbeea30338a"></a> `testTrtllmFp8BlockScaleMoe`。缩放项 `gemm1_weights_scale` 取 `2.0 * torch.ones((num_experts, 2 * intermediate_size // 128, hidden_size // 128), device=device, dtype=torch.float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L2038)

<a id="rule-27b0655187a3e"></a> `testTrtllmFp8BlockScaleMoe`。缩放项 `gemm2_weights_scale` 取 `2.0 * torch.ones((num_experts, hidden_size // 128, intermediate_size // 128), device=device, dtype=torch.float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L2043)

<a id="rule-fae3f80ace12f"></a> `testTrtllmFp8BlockScaleMoe`。缩放项 `hidden_states_scale` 取 `2.0 * torch.ones((hidden_size // 128, num_tokens), device=device, dtype=torch.float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L2035)

<a id="rule-0d4d9e3a46fff"></a> `test_act_mul_and_quant`。缩放项 `scale` 取 `torch.rand((1,), dtype=torch.float32, device='cuda') + 1.0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L49)

<a id="rule-5437d1b7a9381"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L328)

<a id="rule-26e035d8c9184"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L328)

<a id="rule-fc2074e523e0a"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L328)

<a id="rule-725703c9f1608"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt；A_is_s8 and B_is_s8 and (operation.A.layout == LayoutType.RowMajor or operation.B.layout == LayoutType.ColumnMajor)`。对齐要求 `alignment_k` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L346)

<a id="rule-d4b78798c219e"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt；A_is_s8 and B_is_s8 and (operation.A.layout == LayoutType.RowMajor or operation.B.layout == LayoutType.ColumnMajor)`。对齐要求 `alignment_k` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L346)

<a id="rule-203cecc1aa72b"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt；A_is_s8 and B_is_s8 and (operation.A.layout == LayoutType.RowMajor or operation.B.layout == LayoutType.ColumnMajor)`。对齐要求 `alignment_k` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L346)

<a id="rule-a17c096d88e4c"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt；A_is_s8 and operation.A.layout == LayoutType.ColumnMajor`。对齐要求 `alignment_m` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L342)

<a id="rule-bb542d4808922"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt；A_is_s8 and operation.A.layout == LayoutType.ColumnMajor`。对齐要求 `alignment_m` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L342)

<a id="rule-09391cb3d0867"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt；A_is_s8 and operation.A.layout == LayoutType.ColumnMajor`。对齐要求 `alignment_m` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L342)

<a id="rule-7834d5d8f8b0c"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt；B_is_s8 == DataType.s8 and operation.A.layout == LayoutType.RowMajor`。对齐要求 `alignment_n` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L344)

<a id="rule-2b55c3db4c41a"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt；B_is_s8 == DataType.s8 and operation.A.layout == LayoutType.RowMajor`。对齐要求 `alignment_n` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L344)

<a id="rule-2adc075ed36e2"></a> `test_all_gemm`。分支 `opcode_class == OpcodeClass.Simt；B_is_s8 == DataType.s8 and operation.A.layout == LayoutType.RowMajor`。对齐要求 `alignment_n` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L344)

<a id="rule-1f383fe6905a8"></a> `test_all_gemm`。分支 `非（opcode_class == OpcodeClass.Simt）`。对齐要求 `alignment` 取 `128 // minimum_operand_element_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L330)

<a id="rule-58a2fa77162f1"></a> `test_all_gemm`。分支 `非（opcode_class == OpcodeClass.Simt）`。对齐要求 `alignment` 取 `128 // minimum_operand_element_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L330)

<a id="rule-979ca8f01594f"></a> `test_all_gemm`。分支 `非（opcode_class == OpcodeClass.Simt）`。对齐要求 `alignment` 取 `128 // minimum_operand_element_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L330)

<a id="rule-a17366bc4c109"></a> `test_all_gemm`。分支 `非（testcase == 'multistage'）；operation.tile_description.stages is None`。流水级数 `stages_for_k_calc` 取 `7`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L375)

<a id="rule-e2aa7ca98603f"></a> `test_all_gemm`。分支 `非（testcase == 'multistage'）；operation.tile_description.stages is None`。流水级数 `stages_for_k_calc` 取 `7`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L375)

<a id="rule-31bcfab44d95d"></a> `test_all_gemm`。分支 `非（testcase == 'multistage'）；operation.tile_description.stages is None`。流水级数 `stages_for_k_calc` 取 `7`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L375)

<a id="rule-104af6915fdaf"></a> `test_attention_decode_bf16`。块配置 `cu_blocks` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L119)

<a id="rule-beb533c77ae33"></a> `test_attention_decode_bf16`。块配置 `nblocks` 取 `(num_seq_kvcache + num_seq_q + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L107)

<a id="rule-a35bee4e570fa"></a> `test_attention_prefill_head_dim_64`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L935)

<a id="rule-25d9d63f07913"></a> `test_attention_prefill_sigmoid_bias`。缩放项 `scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L520)

<a id="rule-a19a462ece411"></a> `test_attention_prefill_sigmoid_tanh_bias`。缩放项 `scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L630)

<a id="rule-1a95e4cda817b"></a> `test_attention_sink`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L183)

<a id="rule-260755dfd3e75"></a> `test_attention_sink_chunk_prefill`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L657)

<a id="rule-daf1697d7d609"></a> `test_attention_sink_incremental_generation`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L379)

<a id="rule-13c5f766a73fc"></a> `test_attention_sink_varlen`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L913)

<a id="rule-a10f50d48f939"></a> `test_attention_with_kvcache_prefill_bf16`。块配置 `cu_blocks` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L140)

<a id="rule-9fa83d19c4d82"></a> `test_attention_with_kvcache_prefill_bf16`。块配置 `kvcache_blocks` 取 `(seqlens_kvcache + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L129)

<a id="rule-0f3d2c526d2b4"></a> `test_attention_with_kvcache_prefill_bf16`。块配置 `max_num_blocks` 取 `num_batch * (num_seq_kv + block_size - 1) // block_size * 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L128)

<a id="rule-33175ecf4ac6a"></a> `test_attention_with_kvcache_prefill_fp8`。块配置 `cu_blocks` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L173)

<a id="rule-6fff393885fd3"></a> `test_attention_with_kvcache_prefill_fp8`。块配置 `kvcache_blocks` 取 `(seqlens_kvcache + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L156)

<a id="rule-a5265b5278afb"></a> `test_attention_with_kvcache_prefill_fp8`。块配置 `max_num_blocks` 取 `num_batch * (num_seq_kv + block_size - 1) // block_size * 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L155)

<a id="rule-2196bedbe738a"></a> `test_attention_with_kvcache_prefill_fp8`。缩放项 `kscale` 取 `torch.randn(1, dtype=torch.float32, device='cuda').abs() * 10`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L142)

<a id="rule-adcf3720def98"></a> `test_attention_with_kvcache_prefill_fp8`。缩放项 `qscale` 取 `torch.abs(torch.randn((num_batch, num_head_q, num_seq_q_pad), dtype=torch.float32, device='cuda')) / 10`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L135)

<a id="rule-321108023a778"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。块配置 `cu_blocks` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L187)

<a id="rule-55f501ce7401b"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。块配置 `kvcache_blocks` 取 `(seqlens_kvcache + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L170)

<a id="rule-1cef9c5510336"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。块配置 `max_num_blocks` 取 `num_batch * (num_seq_kv + block_size - 1) // block_size * 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L169)

<a id="rule-ff44b0db8fdad"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。缩放项 `qscale` 取 `torch.abs(torch.randn((num_batch, num_head_q, num_seq_q_pad), dtype=torch.float32, device='cuda')) / 10`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L149)

<a id="rule-f9ab91ba0fd13"></a> `test_autotune_context_custom_buckets`。几何形状 `profiled_shapes` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L632)

<a id="rule-9e73565b9cad2"></a> `test_batch_attention_nvfp4`。几何形状 `kv_shape` 取 `(total_num_pages, page_size, num_kv_heads, head_dim // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L351)

<a id="rule-4acd826d7bf8f"></a> `test_batch_attention_with_noncontiguous_q`。块配置 `page_block_size` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L219)

<a id="rule-f8cf06f3b6fba"></a> `test_batch_attention_with_noncontiguous_q`。缩放项 `v_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L227)

<a id="rule-d053b05a66fd5"></a> `test_batch_decode_flash_sigmoid`。缩放项 `logits_scale` 取 `1.0 / math.sqrt(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L310)

<a id="rule-810df2e108dce"></a> `test_batch_decode_jit_wellknown_alibi_buffer`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L836)

<a id="rule-27e75a83f5c02"></a> `test_batch_decode_with_paged_kv_cache`。分支 `kv_layout == 'HND'`。几何形状 `kv_shape` 取 `[total_num_pages, 2, num_kv_heads, page_size, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L106)

<a id="rule-ea8ffce3a77ce"></a> `test_batch_decode_with_paged_kv_cache`。分支 `非（kv_layout == 'HND'）`。几何形状 `kv_shape` 取 `[total_num_pages, 2, page_size, num_kv_heads, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L108)

<a id="rule-31a6faeedfe4d"></a> `test_batch_decode_with_paged_kv_cache_nvfp4`。几何形状 `kv_shape` 取 `(total_num_pages, page_size, num_kv_heads, head_dim // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L739)

<a id="rule-ce59299f8e394"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。分支 `kv_layout == 'HND'`。几何形状 `kv_shape` 取 `[total_num_pages, 2, num_kv_heads, page_size, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L253)

<a id="rule-9c586bdbf83f0"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。分支 `非（kv_layout == 'HND'）`。几何形状 `kv_shape` 取 `[total_num_pages, 2, page_size, num_kv_heads, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L255)

<a id="rule-62f6827ca10ed"></a> `test_batch_decode_with_tuple_paged_kv_cache`。分支 `kv_layout == 'HND'`。几何形状 `kv_shape` 取 `[total_num_pages, num_kv_heads, page_size, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L402)

<a id="rule-31cb7f047df52"></a> `test_batch_decode_with_tuple_paged_kv_cache`。分支 `非（kv_layout == 'HND'）`。几何形状 `kv_shape` 取 `[total_num_pages, page_size, num_kv_heads, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L404)

<a id="rule-7ed1f055a218e"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。缩放项 `o_scale` 取 `o_bf16.abs().max().item() + 1e-06`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L915)

<a id="rule-a8b23ce7a645d"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM_CKV + HEAD_DIM_KPE)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L870)

<a id="rule-5c1f556644df8"></a> `test_batch_mla_fp8_kv_scale_sensitivity`。缩放项 `o_scale_val` 取 `o_bf16.abs().max().item() + 1e-06`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L1034)

<a id="rule-276a3cc9bd382"></a> `test_batch_mla_fp8_kv_scale_sensitivity`。缩放项 `q_scale` 取 `0.1 / max_kv_mag`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L949)

<a id="rule-c45eea9539961"></a> `test_batch_mla_fp8_kv_scale_sensitivity`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM_CKV + HEAD_DIM_KPE)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L993)

<a id="rule-7cb773ef8448c"></a> `test_batch_mla_fp8_kv_zero_kv_gives_zero_output`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM_CKV + HEAD_DIM_KPE)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L1100)

<a id="rule-cf43879374550"></a> `test_batch_mla_oob_kv_nan`。缩放项 `sm_scale` 取 `1.0 / (128 + 64) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L456)

<a id="rule-240790e298dfc"></a> `test_batch_mla_page_attention`。缩放项 `sm_scale` 取 `1.0 / (128 + 64) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L548)

<a id="rule-c45650f8c8ad4"></a> `test_batch_mla_varlen_page_attention`。缩放项 `sm_scale` 取 `1.0 / (128 + 64) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L348)

<a id="rule-2eaf202588e59"></a> `test_batch_prefill_flash_sigmoid`。缩放项 `logits_scale` 取 `1.0 / math.sqrt(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L411)

<a id="rule-4f8a8a60a1769"></a> `test_batch_prefill_sm90_flash_sigmoid`。缩放项 `logits_scale` 取 `1.0 / math.sqrt(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L533)

<a id="rule-6a20aa3b11044"></a> `test_batch_prefill_with_paged_kv_cache`。分支 `kv_layout == 'HND'`。几何形状 `kv_shape` 取 `[total_num_pages, 2, num_kv_heads, page_size, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L98)

<a id="rule-736700c3afb47"></a> `test_batch_prefill_with_paged_kv_cache`。分支 `非（kv_layout == 'HND'）`。几何形状 `kv_shape` 取 `[total_num_pages, 2, page_size, num_kv_heads, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L100)

<a id="rule-804c16c3abf63"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。分支 `kv_layout == 'HND'`。几何形状 `kv_shape` 取 `[total_num_pages, 2, num_kv_heads, page_size, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L563)

<a id="rule-dc9ceef2b3d80"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。分支 `非（kv_layout == 'HND'）`。几何形状 `kv_shape` 取 `[total_num_pages, 2, page_size, num_kv_heads, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L565)

<a id="rule-d19e44f87878c"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。缩放项 `k_scale` 取 `k_data.amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L97)

<a id="rule-1427f1836fd7b"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。缩放项 `v_scale` 取 `v_data.amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L98)

<a id="rule-54ccaadfa89d7"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。几何形状 `kv_shape` 取 `(total_num_pages, page_size, num_kv_heads, head_dim // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1083)

<a id="rule-67d2636c176aa"></a> `test_batch_prefill_with_ragged_kv_cache`。缩放项 `sm_scale` 取 `1.0 / head_dim_qk ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L247)

<a id="rule-d8261f2ab8f6e"></a> `test_batch_prefill_with_ragged_kv_cache_nvfp4`。几何形状 `kv_shape` 取 `(total_kv_tokens, num_kv_heads, head_dim // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1214)

<a id="rule-08a619016d4d4"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。分支 `kv_layout == 'HND'`。几何形状 `kv_shape` 取 `[total_num_pages, num_kv_heads, page_size, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L338)

<a id="rule-8906be0845653"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。分支 `非（kv_layout == 'HND'）`。几何形状 `kv_shape` 取 `[total_num_pages, page_size, num_kv_heads, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L340)

<a id="rule-377ebe2d7b6c2"></a> `test_bert_dense_seq_output`。batch 维 `labels[torch.rand(batch_size, max_seqlen, device='cuda') > 0.15]` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bert.py#L252)

<a id="rule-08dc381ac5034"></a> `test_bf16_moe_all_supported_tile_n_inference_succeed`。tile 配置 `supported_tile_n_values` 取 `[8, 16, 32, 64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L221)

<a id="rule-1632022f47f78"></a> `test_bf16_moe_swiglu_oa_activation_params`。数量 `routing_logits[torch.arange(num_tokens, device='cuda'), selected_experts]` 取 `80.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1449)

<a id="rule-525f5651e82e4"></a> `test_big_batch_non_identity_offsets`。缩放项 `decay_scales` 取 `0.3 * torch.arange(H, device='cuda', dtype=torch.float32) / H`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L238)

<a id="rule-be76fb42e88a5"></a> `test_big_batch_non_identity_offsets`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L237)

<a id="rule-7a1c0fab4dbc7"></a> `test_block_exclusive_sum`。尺寸 `tile_size` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan_api.py#L43)

<a id="rule-662b0afb2d003"></a> `test_block_exclusive_sum`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan_api.py#L18)

<a id="rule-3a296a821042a"></a> `test_block_exclusive_sum`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan_api.py#L19)

<a id="rule-6ac49ed8a3a3d"></a> `test_block_exclusive_sum_single_input_per_thread`。线程布局 `items_per_thread` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan_api.py#L55)

<a id="rule-a04be02fce4f1"></a> `test_block_exclusive_sum_single_input_per_thread`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan_api.py#L56)

<a id="rule-54a897a3388c2"></a> `test_block_exclusive_sum_single_input_per_thread.kernel`。线程布局 `thread_data` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan_api.py#L67)

<a id="rule-6df4683b5be40"></a> `test_block_load`。tile 配置 `items_per_tile` 取 `num_threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load.py#L62)

<a id="rule-9c3cebeb5832a"></a> `test_block_load`。线程数 `num_threads_per_block` 取 `threads_per_block if type(threads_per_block) is int else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load.py#L36)

<a id="rule-85db7cac81c80"></a> `test_block_load_store`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load_store_api.py#L20)

<a id="rule-2755dfe80c8e7"></a> `test_block_load_store`。线程数 `threads_per_block` 取 `32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load_store_api.py#L19)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
