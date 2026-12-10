# PORTABLE · 输入与测试条件（55）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f2f46bddc09f8"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `page_size` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L685)

<a id="rule-f952f3f639e44"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `workspace_size` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L691)

<a id="rule-d37284e171f1f"></a> `get_batch_prefill_module.paged_run`。分支 `非（backend == 'trtllm-gen'）；backend == 'fa2'`。断言要求 以下条件不成立（`is_float8(q)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L719)

<a id="rule-52f61b815de35"></a> `get_best_configs`。断言要求 `ab_dtype` 等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L472)

<a id="rule-8927a83fccadd"></a> `get_best_configs`。断言要求 `best_num_stages` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L574)

<a id="rule-b1319ba227309"></a> `get_best_configs`。断言要求 `best_smem_config` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L573)

<a id="rule-dcce12c724a8a"></a> `get_best_configs`。断言要求 `cd_dtype` 属于 `(torch.bfloat16, torch.float)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L473)

<a id="rule-ab681d048a228"></a> `get_best_configs`。断言要求 `num_min_sms` 不超过 `num_sms`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L587)

<a id="rule-1f46da7a1b79b"></a> `get_best_configs`。断言要求 （`best_block_m` 对象不同于 `None`） 且 （`best_block_n` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L533)

<a id="rule-3402b2c2b98c0"></a> `get_cc`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp4_quantize_backend_comparison.py#L69)

<a id="rule-b2f108536069f"></a> `get_cc`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp8_quantize_backend_comparison.py#L61)

<a id="rule-3a31d31c14919"></a> `get_cc`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L88)

<a id="rule-51b84c07dd03c"></a> `get_cc`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L25)

<a id="rule-4c4f7b2f1930e"></a> `get_col_major_tma_aligned_packed_tensor`。断言要求 （`x.dtype` 等于 `torch.float`） 且 （`x.dim()` 属于 `(2, 3)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L134)

<a id="rule-cc0aec6ddf653"></a> `get_compute_capability`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L71)

<a id="rule-b2ffacc1f2095"></a> `get_cutlass_fp4_gemm_module`。抛出 `ValueError` 的分支条件为 `(非（sm_major in [10, 11]）) and (非（sm_major == 12）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1468)

<a id="rule-816ff4d0a2000"></a> `get_cutlass_mxfp8_gemm_module`。抛出 `ValueError` 的分支条件为 `(非（sm_major in [10, 11]）) and (非（sm_major in [12]）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4170)

<a id="rule-c52377fbf02bd"></a> `get_default_recipe`。断言要求 `sfa_dtype` 属于 `(torch.float, torch.int)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L303)

<a id="rule-b1b8ac980df97"></a> `get_device_arch`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L279)

<a id="rule-4744755b05560"></a> `get_device_capability`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/flash_attn_mma.py#L78)

<a id="rule-9bde0933fd3df"></a> `get_device_capability`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/tools/utils.py#L16)

<a id="rule-fb5330e6be0d4"></a> `get_device_properties`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/test_helpers.py#L11)

<a id="rule-2a4f88797dabb"></a> `get_device_sm_count`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L247)

<a id="rule-9af57eb056d46"></a> `get_device_sm_count`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L724)

<a id="rule-ea61671b67ddf"></a> `get_device_sm_version`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L48)

<a id="rule-2974ebb07d736"></a> `get_effective_sm_and_name`。分支 `kspec.sm_mma in sm2name`。断言要求 `kspec.sm_mma` 不超过 `kspec.sm`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L430)

<a id="rule-95c610ebec610"></a> `get_file_content`。断言要求 `operations`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L320)

<a id="rule-3cb67495f2ec9"></a> `get_fmha_module`。抛出 `ValueError` 的分支条件为 `(非（is_sm100a_supported(device) or is_sm110a_supported(device)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L131)

<a id="rule-0a836b416c733"></a> `get_kda_fused_fwd`。抛出 `RuntimeError` 的分支条件为 `(非（major == 10 and minor in (0, 3)）) and (非（major == 9 and minor == 0）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L105)

<a id="rule-690a3c16d523e"></a> `get_kernel_code`。分支 `fp8_kernel and kspec.sage_block_sizes`。断言要求 `kspec.output_dtype` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L631)

<a id="rule-f12358532e37b"></a> `get_l2_cache_size`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L50)

<a id="rule-94bafa0b611a3"></a> `get_mm_bf16_cublaslt_module.cublaslt_bf16_gemm_runner.CublasltBf16GemmRunner.forward`。抛出 `RuntimeError` 的分支条件为 `count` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1210)

<a id="rule-872164d90e2a2"></a> `get_mm_bf16_cublaslt_module.cublaslt_bf16_gemm_runner.CublasltBf16GemmRunner.forward`。抛出 `ValueError` 的分支条件为 `tactic` 至少为 `count`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1217)

<a id="rule-02cb78311c66f"></a> `get_nvcc_version`。断言要求 `CUDA_HOME` 对象不同于 `None`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/setup.py#L86)

<a id="rule-9cf630c1c9378"></a> `get_package_version`。分支 `DG_USE_LOCAL_VERSION；status_output`。断言要求 `False`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/setup.py#L67)

<a id="rule-ba8ef8ce62753"></a> `get_platform`。抛出 `ValueError` 的分支条件为 `(非（sys.platform.startswith('linux')）) and (非（sys.platform == 'darwin'）) and (非（sys.platform == 'win32'）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L89)

<a id="rule-0cdb23f74e153"></a> `get_platform`。抛出 `ValueError` 的分支条件为 `(非（sys.platform.startswith('linux')）) and (非（sys.platform == 'darwin'）) and (非（sys.platform == 'win32'）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L88)

<a id="rule-75815b654f9bd"></a> `get_pre_scan`。抛出 `NotImplementedError` 的分支条件为 `(非（major == 10 and minor in (0, 3)）) and (major == 9 and minor == 0)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L129)

<a id="rule-e78b5eb9f4c52"></a> `get_pre_scan`。抛出 `RuntimeError` 的分支条件为 `(非（major == 10 and minor in (0, 3)）) and (非（major == 9 and minor == 0）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L131)

<a id="rule-1d2fbc38685b5"></a> `get_sf_aligned_block_sizes`。断言要求 `block_m % num_utccp_aligned_elems` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L376)

<a id="rule-c7d637d32cce0"></a> `get_shared_bytes_per_block_optin`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L312)

<a id="rule-ca507cb1c69df"></a> `get_shuffle_matrix_a_row_indices`。断言要求 `M % shuffle_block_size` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L851)

<a id="rule-ec9f82c4d11ba"></a> `get_shuffle_matrix_a_row_indices`。断言要求 `input_tensor.dim()` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L840)

<a id="rule-f9a8b96a4d0fb"></a> `get_shuffle_matrix_sf_a_row_indices`。断言要求 `M % 128` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L882)

<a id="rule-cf185463659f3"></a> `get_shuffle_matrix_sf_a_row_indices`。断言要求 `input_tensor.dim()` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L876)

<a id="rule-d9a7c91771450"></a> `get_shuffle_matrix_sf_a_row_indices`。断言要求 （`input_tensor.dtype` 等于 `torch.uint8`） 或 （`input_tensor.dtype` 等于 `torch.bfloat16`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L873)

<a id="rule-d012899b7c911"></a> `get_shuffle_matrix_sf_a_row_indices`。断言要求 （`num_elts_per_sf` 等于 `16`） 或 （`num_elts_per_sf` 等于 `32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L874)

<a id="rule-e681d09478d6f"></a> `get_smem_config`。断言要求 `major_d` 等于 `MajorTypeCD.NMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L404)

<a id="rule-43d15154aa6c8"></a> `get_tma_aligned_size`。断言要求 `tma_alignment_bytes % element_size` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L127)

<a id="rule-f232984e7ba9b"></a> `get_trtllm_gemm_module.TrtllmGemmRunner.get_valid_tactics`。断言要求 `a[1]` 等于 `b[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6903)

<a id="rule-120b8195b3b66"></a> `get_trtllm_gemm_module.trtllm_mxfp8_gemm_runner.TrtllmMxFp8GemmRunner.unpack_inputs`。断言要求 `out_dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6995)

<a id="rule-68718b8d44799"></a> `get_trtllm_gen_decode_module.paged_run`。断言要求 `block_tables` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2406)

<a id="rule-17a6bfcfcbbb4"></a> `get_trtllm_gen_decode_module.paged_run`。断言要求 `enable_pdl` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2410)

<a id="rule-4e2310bbe2d19"></a> `get_trtllm_gen_decode_module.paged_run`。断言要求 `kv_lens_buffer` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2407)

<a id="rule-89e0bdfa95af3"></a> `get_trtllm_gen_decode_module.paged_run`。断言要求 `max_kv_len` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2409)

<a id="rule-856502d8b43ca"></a> `get_trtllm_gen_decode_module.paged_run`。断言要求 `num_kv_heads` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2405)

<a id="rule-e0ae54a08212a"></a> `get_trtllm_gen_decode_module.paged_run`。断言要求 `num_qo_heads` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2404)

<a id="rule-940b822899f18"></a> `get_trtllm_gen_decode_module.paged_run`。断言要求 `page_size` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2408)

<a id="rule-f30b70d42fb8f"></a> `get_trtllm_gen_decode_module.paged_run`。断言要求 `paged_kv_cache` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2403)

<a id="rule-5be9168ea25a4"></a> `get_trtllm_gen_decode_module.paged_run`。断言要求 `workspace_size` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2411)

<a id="rule-192471f5f9efa"></a> `get_trtllm_gen_prefill_module._paged_run`。分支 `isinstance(bmm1_scale, torch.Tensor)`。断言要求 `bmm1_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L251)

<a id="rule-604520e520cfa"></a> `get_trtllm_gen_prefill_module._paged_run`。分支 `isinstance(bmm2_scale, torch.Tensor)`。断言要求 `bmm2_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L254)

<a id="rule-0b2d35aa71c4d"></a> `group_gemm_mxfp8_mxfp4_nt_groupwise`。抛出 `ValueError` 的分支条件为 `(非（is_sm12x_supported(a.device)）) and (非（is_sm100a_supported(a.device)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7563)

<a id="rule-e8100610175d7"></a> `has_sass`。返回 `True` 的分支条件为 `re.search(instruction + b'[^;\\r\\n]*;', raw)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/ncu_profile.py#L193)

<a id="rule-6b14b4801478d"></a> `head_dim_pairs`。抛出 `ValueError` 的分支条件为 `invalid_pairs`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L139)

<a id="rule-dcc32d24d6bf6"></a> `instantiate_operation_tma_warp_specialized`。分支 `非（operation.gemm_kind == GemmKind.Gemm）；operation.gemm_kind == GemmKind.Grouped；非（operation.act_type != operation.weight_type and (operation.act_type != DataType.e4m3 or operation.weight_type != e2m1)）`。断言要求 `operation.epi_fusion` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L262)

<a id="rule-72fe3d74bbd28"></a> `instantiate_operation_tma_warp_specialized`。分支 `非（operation.gemm_kind == GemmKind.Gemm）；operation.gemm_kind == GemmKind.Grouped；非（operation.act_type != operation.weight_type and (operation.act_type != DataType.e4m3 or operation.weight_type != e2m1)）`。断言要求 `operation.mainloop_schedule` 属于 `[KernelScheduleType.TmaWarpSpecializedCooperative, KernelScheduleType.TmaWarpSpecializedCooperativeFP8FastAccum]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L253)

<a id="rule-c5574aa3cf326"></a> `interleave_linear_and_gate`。断言要求 `sizes[dim] % (group_size * 2)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L628)

<a id="rule-fd421cbadaca5"></a> `is_additive`。返回 `False` 的分支条件为 （`m` 对象不同于 `None`） 且 （`st` 属于 `('pct', 'ratio', 'per_second')`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L702)

<a id="rule-1d40e6f3dd144"></a> `is_additive`。返回 `False` 的分支条件为 （`m` 对象不同于 `None`） 且 （`t` 属于 `('ratio', 'throughput')`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L704)

<a id="rule-ac06ccabc21c4"></a> `is_additive`。返回 `False` 的分支条件为 （`m` 对象不同于 `None`） 且 （`t` 等于 `'counter'`） 且 （`ru` 不等于 `'unknown'`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L709)

<a id="rule-23397a1c6eeb5"></a> `is_additive`。返回 `True` 的分支条件为 （`m` 对象不同于 `None`） 且 （`t` 等于 `'counter'`） 且 （`ru` 等于 `'sum'`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L707)

<a id="rule-8457100adb769"></a> `is_complex`。返回 `True` 的分支条件为 `data_type` 等于 `c`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L321)

<a id="rule-e02ef29a1fe6d"></a> `is_complex`。返回 `True` 的分支条件为 `data_type` 等于 `c`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L321)

<a id="rule-be20a219d342a"></a> `is_complex`。返回 `True` 的分支条件为 `data_type` 等于 `c`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L321)

<a id="rule-2e2bdab679afb"></a> `is_complex`。返回 `True` 的分支条件为 `data_type` 等于 `c`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L321)

<a id="rule-3fba6e52a6acb"></a> `is_complex`。返回 `True` 的分支条件为 `data_type` 等于 `c`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L321)

<a id="rule-87a9b9ee47876"></a> `is_cudnn_override_shape_available`。返回 `False` 的分支条件为 `backend_version` 小于 `92100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2199)

<a id="rule-61192d415d010"></a> `is_cudnn_override_shape_available`。返回 `False` 的分支条件为 以下条件不成立（`CUDNN_AVAILABLE`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2195)

<a id="rule-80364d3ad282c"></a> `is_cutlass_backend_supported`。返回 `False` 的分支条件为 `dtype_kv` 属于 `[torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L472)

<a id="rule-8530048d472bb"></a> `is_cutlass_backend_supported`。返回 `False` 的分支条件为 `dtype_q` 属于 `[torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L470)

<a id="rule-8604cdf356a68"></a> `is_cutlass_backend_supported`。返回 `False` 的分支条件为 `pos_encoding_mode` 不等于 `PosEncodingMode.NONE.value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L466)

<a id="rule-4771271b268d7"></a> `is_cutlass_backend_supported`。返回 `False` 的分支条件为 `use_custom_mask`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L464)

<a id="rule-b58bb934ec07a"></a> `is_cutlass_backend_supported`。返回 `False` 的分支条件为 `use_fp16_qk_reductions`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L468)

<a id="rule-b9730be4c8e7f"></a> `is_fa3_backend_supported`。返回 `False` 的分支条件为 `dtype_kv` 等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L431)

<a id="rule-e9538ff3f192e"></a> `is_fa3_backend_supported`。返回 `False` 的分支条件为 `pos_encoding_mode` 不等于 `PosEncodingMode.NONE.value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L420)

<a id="rule-6becc61a9f5ad"></a> `is_fa3_backend_supported`。返回 `False` 的分支条件为 `use_custom_mask`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L418)

<a id="rule-8f86c4f865e4f"></a> `is_fa3_backend_supported`。返回 `False` 的分支条件为 `use_fp16_qk_reductions`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L422)

<a id="rule-bedcdff7b1fc3"></a> `is_fa3_backend_supported`。返回 `False` 的分支条件为 （`dtype_kv` 属于 `{torch.float8_e4m3fn, torch.float8_e5m2}`） 且 （`dtype_q` 不属于 `{torch.float8_e4m3fn, torch.float8_e5m2}`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L428)

<a id="rule-61ea19eb02476"></a> `is_gemm_op_valid`。返回 `True` 的分支条件为 （`cga_m` 等于 `1`） 且 （`cga_n` 等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L445)

<a id="rule-fa9742834987a"></a> `is_gemm_op_valid`。返回 `True` 的分支条件为 （`cga_m` 等于 `1`） 且 （`cga_n` 等于 `2`） 且 （`tile_n` 至少为 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L451)

<a id="rule-35431680bf8d4"></a> `is_gemm_op_valid`。返回 `True` 的分支条件为 （`cga_m` 等于 `2`） 且 （`cga_n` 等于 `1`） 且 （`tile_m` 至少为 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L448)

<a id="rule-02a759768b101"></a> `is_gemm_op_valid`。返回 `True` 的分支条件为 （`cga_m` 等于 `2`） 且 （`cga_n` 等于 `2`） 且 （`tile_m` 至少为 `128`） 且 （`tile_n` 至少为 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L454)

<a id="rule-c048e552b9fb1"></a> `is_gemm_op_valid_sm100`。返回 `False` 的分支条件为 `tile_m` 不属于 `[64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L397)

<a id="rule-ca811683b448d"></a> `is_gemm_op_valid_sm100`。返回 `False` 的分支条件为 （`cga_m % 2` 等于 `0`） 且 （`tile_n % 64` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L435)

<a id="rule-bbf88153a8193"></a> `is_gemm_op_valid_sm100`。返回 `False` 的分支条件为 （`cga_m` 大于 `2`） 或 （`cga_n` 不等于 `1`） 或 （`cga_k` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L384)

<a id="rule-39c2d8ac5deef"></a> `is_gemm_op_valid_sm100`。返回 `False` 的分支条件为 （`op.epi_fusion` 等于 `TrtLlm_EpilogueFusion.epilogue_fusion_finalize`） 且 （`op.epi_schedule` 不等于 `EpilogueScheduleType.PtrArrayTmaWarpSpecialized1Sm`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L380)

<a id="rule-f3fc16664f982"></a> `is_gemm_op_valid_sm100`。返回 `False` 的分支条件为 （`op.is_mx_fpx`） 且 （（`op.arch` 等于 `100`） 且 （`op.epi_schedule` 等于 `EpilogueScheduleType.PtrArrayNoSmemWarpSpecialized1Sm`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L418)

<a id="rule-258dd4deed439"></a> `is_gemm_op_valid_sm100`。返回 `False` 的分支条件为 （`op.is_mx_fpx`） 且 （（`tile_n` 不属于 `[64, 128, 256]`） 或 （`tile_m` 不等于 `128`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L413)

<a id="rule-3164b77210cc7"></a> `is_gemm_op_valid_sm100`。返回 `False` 的分支条件为 （`tile_n % 32` 不等于 `0`） 或 （`tile_n` 小于 `32`） 或 （`tile_n` 大于 `256`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L431)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
