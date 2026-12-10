# BLACKWELL · 输入与测试条件（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5755fe185ba02"></a> `flash_kda_prefill`。断言要求 `q.shape[-1]` 等于 `k.shape[-1]` 等于 `v.shape[-1]` 等于 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L305)

<a id="rule-ecf9405a5439c"></a> `flash_kda_prefill`。断言要求 `q.shape` 等于 `k.shape`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L302)

<a id="rule-6d27dc43d348d"></a> `flash_kda_prefill`。断言要求 （`beta.dtype` 等于 `torch.bfloat16`） 或 （`beta.dtype` 等于 `torch.float32`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L304)

<a id="rule-2bbf914f57350"></a> `flash_kda_prefill`。断言要求 （`cu_seqlens` 对象是 `None`） 或 （`q.shape[0]` 等于 `1`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L275)

<a id="rule-ed61e01dbb02b"></a> `flash_kda_prefill`。分支 `initial_state is not None`。断言要求 `initial_state.dtype` 等于 `torch.float32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L288)

<a id="rule-e06b2f5fc6d64"></a> `flash_kda_prefill`。分支 `use_gate_in_kernel`。断言要求 `'A_log'` 属于 `kwargs`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L292)

<a id="rule-2c9f60231730e"></a> `get_cute_dsl_compiled_masked_gemm_kernel.get_cute_pointers`。分支 `非（input_tensors is None）`。断言要求 `enable_barrier_flag` 等于 `barrier_flag_local_tensor_gpu is not None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3234)

<a id="rule-f56d1042b4307"></a> `get_cute_dsl_compiled_masked_gemm_kernel.get_cute_pointers`。分支 `非（input_tensors is None）`。断言要求 `enable_dst_signals` 等于 `dst_signals_tensor_gpu is not None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3233)

<a id="rule-b29a14dd40546"></a> `grouped_gemm_nt_masked`。抛出 `ValueError` 的分支条件为 （`is_combine_fusion`） 且 （`missing`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3700)

<a id="rule-4d4b645388d10"></a> `grouped_gemm_nt_masked`。抛出 `ValueError` 的分支条件为 （`is_combine_fusion`） 且 （`mma_tiler_mn` 不等于 `(128, 128)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3710)

<a id="rule-1fbc7a873afef"></a> `grouped_gemm_nt_masked`。抛出 `ValueError` 的分支条件为 （`is_combine_fusion`） 且 （`num_ranks` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3705)

<a id="rule-52b1f9c213fe1"></a> `grouped_gemm_nt_masked`。抛出 `ValueError` 的分支条件为 （`is_combine_fusion`） 且 （以下条件不成立（`is_swap_ab`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3708)

<a id="rule-29f37164905ab"></a> `grouped_gemm_nt_masked`。抛出 `ValueError` 的分支条件为 （`major` 等于 `11`） 且 （`minor` 等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3687)

<a id="rule-3c134b0c25dbe"></a> `grouped_gemm_nt_masked`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`is_combine_fusion`）） 且 （（`out.dim()` 不等于 `3`） 或 （以下条件不成立（`out.permute(*_c_perm).is_contiguous()`）））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3656)

<a id="rule-588742b1bdaf1"></a> `grouped_gemm_nt_masked`。断言要求 `len(kwargs)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3683)

<a id="rule-7189d7dfbcdbb"></a> `parse_comma_separated_ints`。抛出 `argparse.ArgumentTypeError` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1753)

<a id="rule-cf410186eb726"></a> `parse_comma_separated_ints`。抛出 `argparse.ArgumentTypeError` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L661)

<a id="rule-46e1acbb5e2db"></a> `parse_comma_separated_ints`。抛出 `argparse.ArgumentTypeError` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L563)

<a id="rule-c71b21c254d6d"></a> `parse_comma_separated_ints`。抛出 `argparse.ArgumentTypeError` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L655)

<a id="rule-f301080bde2c9"></a> `parse_comma_separated_ints`。抛出 `argparse.ArgumentTypeError` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L726)

<a id="rule-7126e99ca1db8"></a> `parse_comma_separated_ints`。抛出 `argparse.ArgumentTypeError` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L831)

<a id="rule-4385f7a24def0"></a> `parse_comma_separated_ints`。抛出 `argparse.ArgumentTypeError` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L937)

<a id="rule-c671834ec2a78"></a> `parse_comma_separated_ints`。抛出 `argparse.ArgumentTypeError` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L999)

<a id="rule-1aff230de2e77"></a> `parse_comma_separated_ints`。抛出 `argparse.ArgumentTypeError` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1663)

<a id="rule-7a05da41ab2b9"></a> `run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1664)

<a id="rule-a94c1d66bb3b9"></a> `run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1592)

<a id="rule-64c1309f03a96"></a> `run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1941)

<a id="rule-ec7e8d4f295dc"></a> `run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1589)

<a id="rule-8b3ebb8fc3d0a"></a> `run`。抛出 `ValueError` 的分支条件为 以下条件不成立（`can_implement`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1696)

<a id="rule-dc97b0388a53d"></a> `run`。抛出 `ValueError` 的分支条件为 以下条件不成立（`can_implement`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1608)

<a id="rule-0e549901efc85"></a> `run`。抛出 `testing.CantImplementError` 的分支条件为 以下条件不成立（`can_implement`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1934)

<a id="rule-d9bf571a8d630"></a> `run_dense_gemm.make_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L559)

<a id="rule-9028e88ad0404"></a> `run_dense_gemm.make_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L425)

<a id="rule-5fe4c4adaaaa3"></a> `run_dense_gemm.make_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L517)

<a id="rule-f73f03cb75566"></a> `run_dense_gemm.make_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L588)

<a id="rule-18136fa4f262c"></a> `run_dense_gemm.make_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L723)

<a id="rule-0ac992d199664"></a> `run_dense_gemm.make_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L812)

<a id="rule-979d39794595e"></a> `run_dense_gemm.make_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L874)

<a id="rule-0077be06d7d96"></a> `run_dense_gemm.make_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L744)

<a id="rule-1bbe230ed6120"></a> `run_dense_gemm.make_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L791)

<a id="rule-18c88143f631d"></a> `test_blackwell_cutlass_fmha`。测试把 `'batch_size'` 轮换为 `[1, 2, 3, 9, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L88)

<a id="rule-884fd24f12145"></a> `test_blackwell_cutlass_fmha`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L101)

<a id="rule-4e0f543f0d9a0"></a> `test_blackwell_cutlass_fmha`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L102)

<a id="rule-1d7d1c4ed68f2"></a> `test_blackwell_cutlass_fmha`。测试把 `'head_dim_qk,head_dim_vo,sm_scale'` 轮换为 `[(192, 128, 1.0 / math.sqrt(192)), (128, 128, 1.0 / math.sqrt(128)), (64, 64, 1.0 / math.sqrt(64))]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L93)

<a id="rule-e64479a24eb8a"></a> `test_blackwell_cutlass_fmha`。测试把 `'kv_len'` 轮换为 `[1, 17, 544, 977, 1999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L90)

<a id="rule-cb45256df290c"></a> `test_blackwell_cutlass_fmha`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L92)

<a id="rule-bc97abd25332d"></a> `test_blackwell_cutlass_fmha`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L91)

<a id="rule-1e5d2b06ef16f"></a> `test_blackwell_cutlass_fmha`。测试把 `'qo_len'` 轮换为 `[1, 17, 177, 377, 977]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L89)

<a id="rule-3080694db7344"></a> `test_blackwell_cutlass_fmha_fp8`。测试把 `'batch_size'` 轮换为 `[1, 2, 9, 12]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L350)

<a id="rule-b07e03d971bdb"></a> `test_blackwell_cutlass_fmha_fp8`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L369)

<a id="rule-7b8debb8f1a7a"></a> `test_blackwell_cutlass_fmha_fp8`。测试把 `'head_dim_qk,head_dim_vo,sm_scale'` 轮换为 `[(192, 128, 1.0 / math.sqrt(192))]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L359)

<a id="rule-dba8733b7fa9e"></a> `test_blackwell_cutlass_fmha_fp8`。测试把 `'kv_len'` 轮换为 `[544, 977]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L352)

<a id="rule-3f36ace67afa9"></a> `test_blackwell_cutlass_fmha_fp8`。测试把 `'num_qo_heads,num_kv_heads'` 轮换为 `[(128, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L353)

<a id="rule-d41ed6a92feec"></a> `test_blackwell_cutlass_fmha_fp8`。测试把 `'qo_len'` 轮换为 `[177, 377]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L351)

<a id="rule-23c49fcc8c430"></a> `test_blackwell_cutlass_qo_kv_varlen`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L272)

<a id="rule-b0f0b83d73d1d"></a> `test_blackwell_cutlass_qo_kv_varlen`。测试把 `'head_dim_qk,head_dim_vo,sm_scale'` 轮换为 `[(192, 128, 1.0 / math.sqrt(192)), (128, 128, 1.0 / math.sqrt(128)), (64, 64, 1.0 / math.sqrt(64))]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L264)

<a id="rule-f3448d84c7308"></a> `test_blackwell_cutlass_qo_kv_varlen`。测试把 `'kv_indptr_list'` 轮换为 `[[0, 50, 50, 50, 50, 50, 50, 50]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L261)

<a id="rule-501ed344d9d26"></a> `test_blackwell_cutlass_qo_kv_varlen`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L263)

<a id="rule-581daae4bcb0f"></a> `test_blackwell_cutlass_qo_kv_varlen`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L262)

<a id="rule-72a3bea282d57"></a> `test_blackwell_cutlass_qo_kv_varlen`。测试把 `'qo_indptr_list'` 轮换为 `[[0, 10, 20, 30, 40, 50, 60, 100]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L260)

<a id="rule-7d051087e4a9f"></a> `test_blackwell_cutlass_varlen`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L185)

<a id="rule-7e022a94608b8"></a> `test_blackwell_cutlass_varlen`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L186)

<a id="rule-ff711eee5dc54"></a> `test_blackwell_cutlass_varlen`。测试把 `'head_dim_qk,head_dim_vo,sm_scale'` 轮换为 `[(192, 128, 1.0 / math.sqrt(192)), (128, 128, 1.0 / math.sqrt(128)), (64, 64, 1.0 / math.sqrt(64))]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L177)

<a id="rule-7c17d7f26dca4"></a> `test_blackwell_cutlass_varlen`。测试把 `'indptr'` 轮换为 `VARLEN_INDPTR_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L174)

<a id="rule-fb8e8059e8c64"></a> `test_blackwell_cutlass_varlen`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L176)

<a id="rule-3032df3deb219"></a> `test_blackwell_cutlass_varlen`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_blackwell_fmha.py#L175)

<a id="rule-a71c5acfcb159"></a> `test_blackwell_trtllm_gen_context_attention_sink`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L128)

<a id="rule-997298fa95b9a"></a> `test_blackwell_trtllm_gen_context_attention_sink`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L127)

<a id="rule-4d1dde8d9cb1f"></a> `test_blackwell_trtllm_gen_context_attention_sink`。测试把 `'head_dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L133)

<a id="rule-822528291d87b"></a> `test_blackwell_trtllm_gen_context_attention_sink`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L132)

<a id="rule-97a5c141c4aec"></a> `test_blackwell_trtllm_gen_context_attention_sink`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L131)

<a id="rule-b5323aa9358de"></a> `test_blackwell_trtllm_gen_context_attention_sink`。测试把 `'page_size'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L129)

<a id="rule-48c44ac2dd614"></a> `test_blackwell_trtllm_gen_context_attention_sink`。测试把 `'seq_len'` 轮换为 `[32, 128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L130)

<a id="rule-4d45e9673dc1e"></a> `test_blackwell_trtllm_gen_decode_attention_sink`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L27)

<a id="rule-e45884afad6fb"></a> `test_blackwell_trtllm_gen_decode_attention_sink`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L26)

<a id="rule-8c7df2adb3c50"></a> `test_blackwell_trtllm_gen_decode_attention_sink`。测试把 `'head_dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L32)

<a id="rule-8cce4c260a17a"></a> `test_blackwell_trtllm_gen_decode_attention_sink`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L31)

<a id="rule-fce08efff1251"></a> `test_blackwell_trtllm_gen_decode_attention_sink`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L30)

<a id="rule-d41aa47aa97f8"></a> `test_blackwell_trtllm_gen_decode_attention_sink`。测试把 `'page_size'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L28)

<a id="rule-9648fd3269811"></a> `test_blackwell_trtllm_gen_decode_attention_sink`。测试把 `'seq_len'` 轮换为 `[32, 128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L29)

<a id="rule-f190566078579"></a> `with_byte`。断言要求 `isinstance(obj, Uint64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L78)

[返回BLACKWELL 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2797aa103)
