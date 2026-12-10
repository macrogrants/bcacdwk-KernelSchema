# PORTABLE · 算法实参和分发对象（27）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-9007336993ed8f2"></a> `_get_compiled_kernel_nvfp4`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1376)

<a id="operand-c21a9a249fe981d"></a> `_get_compiled_kernel_nvfp4_per_token`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1460)

<a id="operand-7a72849490a3d75"></a> `_get_compiled_kernel_nvfp4_tma`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1547)

<a id="operand-4cbb4eb7bc1d6e3"></a> `_get_compiled_layernorm_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_m, H), (sym_row_stride_y, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L279)

<a id="operand-821a0c1780bfcc2"></a> `_get_compiled_layernorm_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_m, H), (sym_row_stride_x, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L282)

<a id="operand-a4e833d3b24be55"></a> `_get_compiled_layernorm_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L292)

<a id="operand-254276fbbb1611d"></a> `_get_compiled_qk_rmsnorm_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_b, sym_n, head_dim), (sym_batch_stride_x, sym_head_stride_x, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1182)

<a id="operand-fc76a6d3f2af712"></a> `_get_compiled_qk_rmsnorm_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_b, sym_n, head_dim), (sym_batch_stride_y, sym_head_stride_y, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1188)

<a id="operand-543f0ddab9e6234"></a> `_get_compiled_qk_rmsnorm_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1196)

<a id="operand-ef5a4922bb2f2b7"></a> `_get_compiled_rmsnorm_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_m, H), (sym_row_stride_x, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1137)

<a id="operand-cd8390a6a042f03"></a> `_get_compiled_rmsnorm_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_m, H), (sym_row_stride_y, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1140)

<a id="operand-cd298bf5e62f64f"></a> `_get_compiled_rmsnorm_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1146)

<a id="operand-353f58df77512ff"></a> `_get_compiled_rmsnorm_quant_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_m, H), (sym_row_stride_x, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1250)

<a id="operand-774c311b147a4b2"></a> `_get_compiled_rmsnorm_quant_kernel`。为编译或测试构造张量描述。实参 `out_dtype, (sym_m, H), (sym_row_stride_y, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1253)

<a id="operand-be366e14482cc9e"></a> `_get_compiled_rmsnorm_quant_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1260)

<a id="operand-a96fa9ca6e2f896"></a> `_get_compiled_ssd_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L222)

<a id="operand-0828157ee488de0"></a> `_get_compiled_vtile_kernel`。为编译或测试构造张量描述。实参 `cute.BFloat16, shape=(N, HV_state, V, K), stride=(S_batch, V * K, K, 1), assumed_align=32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1735)

<a id="operand-0ded5a87c4b1dca"></a> `_get_compiled_vtile_kernel`。为编译或测试构造张量描述。实参 `cute.BFloat16, shape=(B, T_dim, HV, K), stride=(G_batch_stride, G_token_stride, K, 1), assumed_align=32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1744)

<a id="operand-7f57158e6468843"></a> `_get_compiled_vtile_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1768)

<a id="operand-a7aafaa203fdc32"></a> `_get_compiled_vtile_spec_decode_d128_kernel`。为编译或测试构造张量描述。实参 `cute.BFloat16, shape=(N, HV_state, V, K), stride=(S_batch, V * K, K, 1), assumed_align=32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1811)

<a id="operand-089b758137d0346"></a> `_get_compiled_vtile_spec_decode_d128_kernel`。为编译或测试构造张量描述。实参 `cute.BFloat16, shape=(B, T_dim, HV, K), stride=(G_batch_stride, G_token_stride, K, 1), assumed_align=32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1820)

<a id="operand-f681ceccf16e3f3"></a> `_get_compiled_vtile_spec_decode_d128_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1848)

<a id="operand-b69614197e64d02"></a> `_make_equal_seqs`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `chunk_indices, dtype=torch.int32, device='cuda'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_seq_chunk_cumsum.py#L58)

<a id="operand-473218582aadb55"></a> `_make_equal_seqs`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `chunk_offsets, dtype=torch.int32, device='cuda'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_seq_chunk_cumsum.py#L59)

<a id="operand-64071e90783370b"></a> `_make_variable_seqs`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `chunk_indices, dtype=torch.int32, device='cuda'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_seq_chunk_cumsum.py#L84)

<a id="operand-300f1fdf724e45f"></a> `_make_variable_seqs`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `chunk_offsets, dtype=torch.int32, device='cuda'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_seq_chunk_cumsum.py#L85)

<a id="operand-e98373c789af677"></a> `_process_v_chunk`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(h_chunk[i], h_chunk[i + 1]), src_b=(k_sh[k_base + i], k_sh[k_base + i + 1]), src_c=(pred, pred2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L569)

<a id="operand-f54e7116bd1d625"></a> `_process_v_chunk`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(k_sh[k_base + i], k_sh[k_base + i + 1]), src_b=(v_val, v_val), src_c=(h_chunk[i], h_chunk[i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L595)

<a id="operand-c718954b0b97953"></a> `_process_v_chunk`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(h_chunk[i], h_chunk[i + 1]), src_b=(q_sh[k_base + i], q_sh[k_base + i + 1]), src_c=(out, out2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L600)

<a id="operand-d738c0138b9cf30"></a> `_run_correctness_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `all_reduce_out.to(torch.float32), ref_allreduce_out, atol=tolerance, rtol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L367)

<a id="operand-9324208948009ac"></a> `_run_correctness_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `residual_out.to(torch.float32), ref_residual_out, atol=tolerance, rtol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L379)

<a id="operand-b5970ab9cd6afb1"></a> `_run_correctness_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `norm_out.to(torch.float32), ref_norm_out, atol=tolerance, rtol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L386)

<a id="operand-54f7ed69e289eed"></a> `_run_correctness_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `moe_allreduce_out.to(torch.float32), moe_allreduce_ref, atol=tolerance, rtol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L315)

<a id="operand-beeb16c4e75b74c"></a> `_run_correctness_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `residual_out.to(torch.float32), ref_residual_out, atol=tolerance, rtol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L356)

<a id="operand-06a564b6a0e908b"></a> `_run_correctness_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `norm_out.to(torch.float32), ref_norm_out, atol=tolerance, rtol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L391)

<a id="operand-ba60ef87ae84833"></a> `_run_correctness_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `residual_out.to(torch.float32), torch_residual.to(torch.float32), rtol=0.2, atol=0.2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion_finalize.py#L228)

<a id="operand-aa34f897cc5bf24"></a> `_run_correctness_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `norm_out.to(torch.float32), torch_output_hidden_states.to(torch.float32), rtol=0.2, atol=0.2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion_finalize.py#L234)

<a id="operand-2cfb8b11e6e406e"></a> `_run_correctness_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out1, inp1_ref`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L87)

<a id="operand-22f153b09245eda"></a> `_run_graph_buffer_ipc_meta_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out1, inp1_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L196)

<a id="operand-a9f28c1ceacc460"></a> `_run_graph_buffer_ipc_meta_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out2, inp2_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L197)

<a id="operand-45ea91d75fed826"></a> `_run_moe_finalize_unified_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `residual_out.cpu().float(), torch_residual.float(), rtol=0.2, atol=0.2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L169)

<a id="operand-b4734cc2ed840d3"></a> `_run_moe_finalize_unified_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `norm_out.cpu().float(), torch_norm.cpu().float(), rtol=0.2, atol=0.2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L175)

<a id="operand-16f28aff314493f"></a> `_run_moe_finalize_unified_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `residual_out.cpu().float(), torch_residual.float(), rtol=0.2, atol=0.2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L228)

<a id="operand-28d5facd01332d1"></a> `_run_moe_finalize_unified_worker`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `norm_out.cpu().float(), torch_norm.cpu().float(), rtol=0.2, atol=0.2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L234)

<a id="operand-145e0e889baab12"></a> `_run_oneshot`。为编译或测试构造张量描述。实参 `Complex64, (n_outputs,), stride=(1,), assumed_align=8`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L243)

<a id="operand-d88c814515aaf56"></a> `_run_oneshot`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L247)

<a id="operand-888d4b9222f3603"></a> `_spot_check_rows`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y_actual[r:r + 1].float(), row_ref.float(), rtol=rtol, atol=atol`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L514)

<a id="operand-e656b644110cc8c"></a> `_todevice`。API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。实参 `dev_ptr_wrapper.ptr, host_data.__array_interface__['data'][0], nbytes, cudart.cudaMemcpyKind.cudaMemcpyHostToDevice`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/memory_manager.py#L80)

<a id="operand-db4abaa6f690458"></a> `_todevice`。API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。实参 `dev_ptr_wrapper.ptr, host_data.__array_interface__['data'][0], nbytes, cudart.cudaMemcpyKind.cudaMemcpyHostToDevice`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/memory_manager.py#L81)

<a id="operand-5c4cf942db5b128"></a> `_todevice`。API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。实参 `dev_ptr_wrapper.ptr, host_data.__array_interface__['data'][0], nbytes, cudart.cudaMemcpyKind.cudaMemcpyHostToDevice`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/memory_manager.py#L81)

<a id="operand-8a63262e1789c41"></a> `_validate_moe_a2a`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `output_tensor, expected_local, atol=atol, rtol=rtol`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L1051)

<a id="operand-4061a2c56542f0a"></a> `a`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `unsigned int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/link_a.cu#L7)

<a id="operand-beab46156edf0dd"></a> `a`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `cub::NullType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/link_a.cu#L8)

<a id="operand-99ebc420c235bc3"></a> `activationTypeToEltwiseActType`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `false, "Unsupported eltwise activation type ", serializeActivationType(actType), " of enum ", static_cast<int64_t>(actType)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L346)

<a id="operand-cce8a0752c3250d"></a> `activationTypeToGatedActType`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `false, "Unsupported gated activation type ", serializeActivationType(actType), " of enum ", static_cast<int64_t>(actType)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L332)

<a id="operand-e3a72773cd0338f"></a> `add_relaxed_device_non_volatile`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/atomic_codegen/atomic_add_non_volatile.cu#L5)

<a id="operand-9af88d126e1f06f"></a> `address_is_pinned`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaPointerGetAttributes(&attr, p)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L252)

<a id="operand-f6a31b6d8c7687f"></a> `adjacent_difference`。计算相邻输入的差。实参 `select_system(system1, system2), first, last, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/adjacent_difference.inl#L76)

<a id="operand-008043ec30ae91d"></a> `adjacent_difference`。计算相邻输入的差。实参 `select_system(system1, system2), first, last, result, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/adjacent_difference.inl#L92)

<a id="operand-36db51e556084d4"></a> `alias_temporaries`。向上对齐到给定粒度后再分配或切块。实参 `allocation_sizes[i], +align_bytes`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_temporary_storage.cuh#L63)

<a id="operand-f8c97562c1a007b"></a> `align_down(_Tp* __ptr, ::cuda::std::size_t __alignment) noexcept`。在断言启用情况下检查传入布尔条件。实参 `::cuda::is_power_of_two(__alignment), "alignment must be a power of two"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/align_down.h#L47)

<a id="operand-e0009b6c0931577"></a> `align_down(_Tp* __ptr, ::cuda::std::size_t __alignment) noexcept`。在断言启用情况下检查传入布尔条件。实参 `__alignment >= alignof(_Tp), "wrong alignment"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/align_down.h#L50)

<a id="operand-18305947d8d1252"></a> `align_down(_Tp* __ptr, ::cuda::std::size_t __alignment) noexcept`。在断言启用情况下检查传入布尔条件。实参 `reinterpret_cast<uintptr_t>(__ptr) % alignof(_Tp) == 0, "ptr is not aligned"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/align_down.h#L51)

<a id="operand-62b1ed6b947d1ce"></a> `align_up(_Tp* __ptr, ::cuda::std::size_t __alignment) noexcept`。在断言启用情况下检查传入布尔条件。实参 `::cuda::is_power_of_two(__alignment), "alignment must be a power of two"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/align_up.h#L48)

<a id="operand-28389956587e25d"></a> `align_up(_Tp* __ptr, ::cuda::std::size_t __alignment) noexcept`。在断言启用情况下检查传入布尔条件。实参 `__alignment >= alignof(_Tp), "wrong alignment"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/align_up.h#L51)

<a id="operand-199356313d2466e"></a> `align_up(_Tp* __ptr, ::cuda::std::size_t __alignment) noexcept`。在断言启用情况下检查传入布尔条件。实参 `reinterpret_cast<uintptr_t>(__ptr) % alignof(_Tp) == 0, "ptr is not aligned"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/align_up.h#L52)

<a id="operand-d03be5f9308eb52"></a> `all_of`。要求范围内全部元素满足谓词。实参 `select_system(system), first, last, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/logical.inl#L83)

<a id="operand-edede6794069a95"></a> `all_reduce_item`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `value, device=device`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/training/src/utils/distributed.py#L94)

<a id="operand-321c7c993e65431"></a> `allocate(size_t bytes, size_t /* alignment */)`。在断言启用情况下检查传入布尔条件。实参 `ptr != nullptr, "allocate failed to allocate with cudaMallocAsync"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/device_memory_resource.cuh#L41)

<a id="operand-392d937038b4503"></a> `allocateArgs`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&newPool, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L210)

<a id="operand-92a6d43d48c5598"></a> `allocateHostMemory(size_t sz)`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaFreeHost(entry.second)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L81)

<a id="operand-be488ba25eba05f"></a> `allocateHostMemory(size_t sz)`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaMallocHost(&result, sz)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L85)

<a id="operand-e2294389a554f06"></a> `allocateManagedMemory(size_t sz)`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaFree(entry.second)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L111)

<a id="operand-7e7b9a6cb4800de"></a> `allocateManagedMemory(size_t sz)`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaMallocManaged(&result, sz)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L115)

<a id="operand-b726e1c6dfd6455"></a> `allocate_torch_buffer`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `tuple(header), dtype=torch.uint8`。 [源中调用或条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/adapter.py#L97)

<a id="operand-97f629e324ac331"></a> `alltoallDcpNativeOp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `workspace`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L65)

<a id="operand-7699498a8cb26d6"></a> `alltoallDcpNativeOp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `-2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L81)

<a id="operand-f5da87e13db269f"></a> `alltoallDcpNativeOp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `-1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L83)

<a id="operand-082fb20772d44e2"></a> `alltoallDcpNativeOp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `-1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L85)

<a id="operand-df785ef4e6631de"></a> `alltoallDcpNativeOp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `i`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L88)

<a id="operand-0d999bcd58555cd"></a> `alltoallDcpNativeOp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `i`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L110)

<a id="operand-49600e85fd6058f"></a> `alltoallDcpNativeOp`。选择库的 device 系统策略。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L116)

<a id="operand-3e7b55c3be3c94e"></a> `alltoallDcpNativeOp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `-1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L118)

<a id="operand-0db7421bc2ef143"></a> `any_of`。检查是否至少有一项满足谓词。实参 `select_system(system), first, last, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/logical.inl#L96)

<a id="operand-a412bcff465b4ff"></a> `apply_llama31_rope`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `q`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L171)

<a id="operand-36908e31f4249b2"></a> `apply_llama31_rope`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `k`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L172)

<a id="operand-586bf613249d62e"></a> `apply_llama31_rope_pos_ids`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `q`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L223)

<a id="operand-3981fb58e930ac3"></a> `apply_llama31_rope_pos_ids`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `k`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L224)

<a id="operand-4dea30e3e6c64d7"></a> `apply_permutation`。按索引从源范围收集并依次写出。实参 `permutation.begin(), permutation.end(), temp.begin(), keys.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/lexicographical_sort.cu#L35)

<a id="operand-1c8010624dec217"></a> `async_contract_fulfillment __defer`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `::cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_completion.h#L59)

<a id="operand-3fe91942b828c2b"></a> `async_contract_fulfillment __defer`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_completion.h#L104)

<a id="operand-a9a2197250cf817"></a> `async_contract_fulfillment __defer_non_smem_barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_completion.h#L111)

<a id="operand-45bafe47bd5c813"></a> `async_contract_fulfillment __memcpy_async_barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async_barrier.h#L59)

<a id="operand-71bdf7d6a3834cb"></a> `async_contract_fulfillment memcpy_async`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L116)

<a id="operand-fd700a49fedd507"></a> `async_contract_fulfillment memcpy_async`。在断言启用情况下检查传入布尔条件。实参 `::cuda::__memcpy_async_check_pre(__destination, __source, __size), "memcpy_async preconditions unmet"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L118)

<a id="operand-aae4dc1c02a7d77"></a> `async_contract_fulfillment memcpy_async`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L128)

<a id="operand-f977191c32cc39a"></a> `async_contract_fulfillment memcpy_async`。在断言启用情况下检查传入布尔条件。实参 `::cuda::__memcpy_async_check_pre(__destination, __source, __size), "memcpy_async preconditions unmet"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L130)

<a id="operand-9d4eabe7faec8a5"></a> `async_contract_fulfillment memcpy_async`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L140)

<a id="operand-310d4d20218d82f"></a> `async_contract_fulfillment memcpy_async`。在断言启用情况下检查传入布尔条件。实参 `::cuda::__memcpy_async_check_pre(__destination, __source, __size), "memcpy_async preconditions unmet"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L142)

<a id="operand-2aad8899b6077da"></a> `async_contract_fulfillment memcpy_async`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L153)

<a id="operand-1070019fd8c6344"></a> `async_contract_fulfillment memcpy_async`。在断言启用情况下检查传入布尔条件。实参 `::cuda::__memcpy_async_check_pre(__destination, __source, __size), "memcpy_async preconditions unmet"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L155)

<a id="operand-da6ef30fe03651f"></a> `async_contract_fulfillment memcpy_async`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L162)

<a id="operand-411646af9be5cd0"></a> `async_contract_fulfillment memcpy_async`。在断言启用情况下检查传入布尔条件。实参 `::cuda::__memcpy_async_check_pre(__destination, __source, __size), "memcpy_async preconditions unmet"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L164)

<a id="operand-8e76ccae14c2949"></a> `b`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `unsigned int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/link_b.cu#L7)

<a id="operand-b88dfabbd7f2b9e"></a> `b`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `cub::NullType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/link_b.cu#L8)

<a id="operand-c835763deed8791"></a> `barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/training/src/utils/distributed.py#L44)

<a id="operand-f4573042a1c6029"></a> `barrier<thread_scope_block>::arrival_token barrier_arrive_tx`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L41)

<a id="operand-bb8cf77461c3c3e"></a> `barrier<thread_scope_block>::arrival_token barrier_arrive_tx`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L42)

<a id="operand-2f4bcf6fa2ca1b0"></a> `barrier<thread_scope_block>::arrival_token barrier_arrive_tx`。在断言启用情况下检查传入布尔条件。实参 `::cuda::device::is_address_from(::cuda::device::barrier_native_handle(__b), ::cuda::device::address_space::shared), "Barrier must be located in local shared memory."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L46)

<a id="operand-e9c4340a31d08c4"></a> `barrier<thread_scope_block>::arrival_token barrier_arrive_tx`。在断言启用情况下检查传入布尔条件。实参 `1 <= __arrive_count_update, "Arrival count update must be at least one."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L49)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
