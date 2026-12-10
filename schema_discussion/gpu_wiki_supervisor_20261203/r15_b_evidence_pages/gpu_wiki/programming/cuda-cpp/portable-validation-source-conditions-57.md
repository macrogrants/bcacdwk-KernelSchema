# PORTABLE · 输入与测试条件（57）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8ed89dc9468a2"></a> `mm_mxfp8`。断言要求 `a_descale.ndim` 属于 `(1, 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5011)

<a id="rule-5a012d5c8c534"></a> `mm_mxfp8`。断言要求 `b.ndim` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5006)

<a id="rule-e5bcea5afc4fb"></a> `mm_mxfp8`。断言要求 `b_descale.ndim` 属于 `(1, 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5015)

<a id="rule-4dbc8e7ec4da8"></a> `multi_process_parallel`。断言要求 `procs[i].exitcode` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L69)

<a id="rule-df2e9d66d9bd5"></a> `multi_process_parallel`。断言要求 `procs[i].exitcode` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L459)

<a id="rule-d52411816da3a"></a> `multi_process_parallel`。断言要求 `procs[i].exitcode` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L443)

<a id="rule-902c4721fda52"></a> `multi_process_parallel`。断言要求 `procs[i].exitcode` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion_finalize.py#L284)

<a id="rule-d3c9cf3047370"></a> `multi_process_parallel`。断言要求 `procs[i].exitcode` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L223)

<a id="rule-5e1c09f512bde"></a> `mxfp4_quantize_cute_dsl`。断言要求 `input.dtype` 属于 `(torch.float16, torch.bfloat16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L908)

<a id="rule-b16805ee056e3"></a> `mxfp4_quantize_cute_dsl`。断言要求 `input.is_cuda`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L911)

<a id="rule-80a7a9afcac8e"></a> `mxfp4_quantize_cute_dsl`。断言要求 `k % MXFP4_SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L922)

<a id="rule-1ca67f1ffdfdd"></a> `mxfp4_quantize_cute_dsl`。断言要求 `sf_layout` 属于 `_valid_sf_layouts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L905)

<a id="rule-0af14c0fcc776"></a> `mxfp8_gemm_sm100`。断言要求 `runners`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8688)

<a id="rule-8e82d7bee2182"></a> `mxfp8_quantize_cute_dsl`。断言要求 `alignment % SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L894)

<a id="rule-9903a902bc5fb"></a> `mxfp8_quantize_cute_dsl`。断言要求 `input.dtype` 属于 `(torch.float16, torch.bfloat16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L890)

<a id="rule-0a18dd7e4b565"></a> `mxfp8_quantize_cute_dsl`。断言要求 `input.is_cuda`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L893)

<a id="rule-9d44aabfa5fb3"></a> `mxfp8_quantize_cute_dsl`。断言要求 `k % SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L909)

<a id="rule-badefcc7e6726"></a> `ncu_mode`。断言要求 （`args.batch` 对象不同于 `None`） 且 （`args.nchunks` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mamba_ssd_combined.py#L456)

<a id="rule-670a2f6903929"></a> `normalize_lengths`。抛出 `ValueError` 的分支条件为 `total_tokens` 小于 `len(weights)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L174)

<a id="rule-420c6017f3549"></a> `nvfp4_quantize_cute_dsl`。抛出 `ValueError` 的分支条件为 （`nvfp4_4over6_config` 对象不同于 `None`） 且 （`input.dtype` 等于 `torch.float8_e4m3fn`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1658)

<a id="rule-de8bbfd601aea"></a> `nvfp4_quantize_cute_dsl`。断言要求 `input.dtype` 属于 `_supported_dtypes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1613)

<a id="rule-790ad97fa8ce7"></a> `nvfp4_quantize_cute_dsl`。断言要求 `input.is_cuda`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1616)

<a id="rule-46b1b7dd907bf"></a> `nvfp4_quantize_cute_dsl`。断言要求 `k % NVFP4_SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1627)

<a id="rule-9287ff6407eae"></a> `nvfp4_quantize_cute_dsl`。断言要求 `sf_layout` 属于 `_valid_sf_layouts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1609)

<a id="rule-fafe64e864d5f"></a> `nvfp4_quantize_per_token_cute_dsl`。断言要求 `input.dim()` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1857)

<a id="rule-5a2dfccea0579"></a> `nvfp4_quantize_per_token_cute_dsl`。断言要求 `input.dtype` 属于 `_supported_dtypes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1853)

<a id="rule-bd68bf46222d7"></a> `nvfp4_quantize_per_token_cute_dsl`。断言要求 `input.is_cuda`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1856)

<a id="rule-cf5f2821ad25d"></a> `nvfp4_quantize_per_token_cute_dsl`。断言要求 `k % NVFP4_SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1862)

<a id="rule-3281b1ce41fac"></a> `nvfp4_quantize_per_token_cute_dsl`。断言要求 `sf_layout` 属于 `_valid_sf_layouts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1849)

<a id="rule-23da01cba4b90"></a> `pack_topk_for_routed_moe`。断言要求 `topk_indices.shape` 等于 `topk_weights.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L76)

<a id="rule-aee7051d3707f"></a> `parse_moe_comm_args`。分支 `args.real_math`。断言要求 `args.intermediate_size` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L264)

<a id="rule-4cc6183871899"></a> `parse_moe_comm_args`。分支 `args.real_math`。断言要求 `args.quant_dtype` 属于 `['nvfp4', 'fp8_block_scale']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L269)

<a id="rule-3bd901019933e"></a> `per_block_cast_to_fp8`。断言要求 `x.dim()` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L251)

<a id="rule-978a7078abd55"></a> `per_token_cast_to_fp8`。断言要求 （`x.dim()` 等于 `2`） 且 （`x.size(1) % 128` 等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L241)

<a id="rule-019babad46d92"></a> `plot_speedup`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`has_forward`）） 且 （以下条件不成立（`has_backward`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L896)

<a id="rule-5c9fed38e71c2"></a> `prepare_intra_inputs`。断言要求 （`HV` 至少为 `H`） 且 （`HV % H` 等于 `0`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/utils.py#L500)

<a id="rule-a408d4eb6ae88"></a> `prepare_safe_gate_inputs`。断言要求 （`HV` 至少为 `H`） 且 （`HV % H` 等于 `0`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/utils.py#L439)

<a id="rule-05eae91b0d1e9"></a> `preview_command`。返回 `False` 的分支条件为 `measurement` 对象是 `None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/cli_adapter.py#L57)

<a id="rule-219a97fa3864e"></a> `preview_command`。返回 `True` 的分支条件为 （以下条件不成立（`isinstance(context, dict)`）） 或 （`'measurement'` 不属于 `context`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/cli_adapter.py#L54)

<a id="rule-5f590ed92b949"></a> `profile_mode`。断言要求 （`args.batch` 对象不同于 `None`） 且 （`args.nchunks` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mamba_ssd_combined.py#L511)

<a id="rule-fcdbb68bfe2da"></a> `pytest_collection_modifyitems`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/conftest.py#L178)

<a id="rule-247c4b3244716"></a> `pytest_runtest_call`。抛出 `既有异常` 的分支条件为 `(非（isinstance(e, torch.cuda.OutOfMemoryError) or is_cuda_oom_error_str(str(e))）) and (非（isinstance(e, MissingJITCacheError)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/conftest.py#L228)

<a id="rule-43f78e92cf41f"></a> `pytorch`。抛出 `Exception` 的分支条件为 `(非（isinstance(op, GemmOperationUniversal)）) and (非（isinstance(op, GemmOperationGrouped)）) and (非（isinstance(op, Conv2dOperation)）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/emit/pytorch.py#L934)

<a id="rule-51794005728b0"></a> `pytorch`。抛出 `Exception` 的分支条件为 `(非（isinstance(op, GemmOperationUniversal)）) and (非（isinstance(op, GemmOperationGrouped)）) and (非（isinstance(op, Conv2dOperation)）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/emit/pytorch.py#L934)

<a id="rule-7bde24c3077a8"></a> `pytorch`。抛出 `Exception` 的分支条件为 `(非（isinstance(op, GemmOperationUniversal)）) and (非（isinstance(op, GemmOperationGrouped)）) and (非（isinstance(op, Conv2dOperation)）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/emit/pytorch.py#L934)

<a id="rule-0049a98b6af18"></a> `qk_rmsnorm_cute`。断言要求 `len(shape)` 等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1341)

<a id="rule-576a69067caf9"></a> `quantize_fp8`。断言要求 `ndim` 属于 `[2, 3]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L283)

<a id="rule-848cc5ebedfae"></a> `quantize_fp8`。断言要求 `ndim` 等于 `len(scale_shape)` 等于 `len(tile_shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L284)

<a id="rule-9924b104689d8"></a> `remove_dispatch_job_from_container`。返回 `True` 的分支条件为 `compare_dispatch_jobs(job, job2)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L721)

<a id="rule-63c0437a74639"></a> `resolve_disable_flag`。返回 `False` 的分支条件为 `os.getenv('CULA_BUILD_ALL_ARCHS', '0')` 等于 `'1'`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/setup.py#L54)

<a id="rule-a8331c560258e"></a> `resolve_seqlen_q_list`。抛出 `ValueError` 的分支条件为 `len(seqlen_q_arg)` 不等于 `len(seqlen_list)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/benchmark_attn.py#L356)

<a id="rule-5fa69c90e9c42"></a> `rmsnorm_bwd_runner`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_rmsnorm.py#L236)

<a id="rule-48f24b623c766"></a> `routing_reference`。断言要求 `topK` 不超过 `numExperts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1867)

<a id="rule-8a67ee5cdc548"></a> `run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1942)

<a id="rule-2b44ae0f99ec2"></a> `run`。抛出 `testing.CantImplementError` 的分支条件为 以下条件不成立（`can_implement`）。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1935)

<a id="rule-3cccec578790c"></a> `run_block_permute_one`。抛出 `ValueError` 的分支条件为 `tile_count` 不超过 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1676)

<a id="rule-34b02c0c41fa8"></a> `run_block_permute_one`。抛出 `ValueError` 的分支条件为 （`cache_mode` 等于 `'streaming'`） 且 （`tile_count` 小于 `2 * num_blocks`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1679)

<a id="rule-86ebcc1ef4972"></a> `run_config`。断言要求 `best` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L509)

<a id="rule-eb02cbbd61f45"></a> `run_fa4_benchmark`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4_benchmark.py#L190)

<a id="rule-2b872768bb12a"></a> `run_moe_dequant`。分支 `args.use_routing_scales_on_input`。断言要求 `args.top_k` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2411)

<a id="rule-258e6efc2dd6a"></a> `run_moe_dequant`。分支 `is_gated_activation(args.activation_type)；args.gemm1_alpha is not None or args.gemm1_beta is not None or args.gemm1_clamp_limit is not None`。断言要求 `int(args.activation_type)` 等于 `int(ActivationType.Swiglu)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2457)

<a id="rule-2285a8f084163"></a> `run_moe_reference_dsfp8.dequant_reference_dsfp8`。断言要求 `m % m_tile` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2680)

<a id="rule-07b00dd3e8b98"></a> `run_moe_reference_dsfp8.dequant_reference_dsfp8`。断言要求 `n % n_tile` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2681)

<a id="rule-26acd181a959a"></a> `run_moe_reference_dsfp8.dequant_reference_dsfp8`。断言要求 `scale.shape` 等于 `(m // m_tile, n // n_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2682)

<a id="rule-5c85a72d428ce"></a> `run_moe_test`。断言要求 `top_k` 不超过 `num_experts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L3195)

<a id="rule-26fa05c6825d3"></a> `run_moe_test`。分支 `top_k_groups is not None and n_groups is not None and (n_groups > 0)`。断言要求 `num_experts % 4` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L3200)

<a id="rule-570279dc7da12"></a> `run_moe_test`。分支 `top_k_groups is not None and n_groups is not None and (n_groups > 0)`。断言要求 `num_experts % n_groups` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L3199)

<a id="rule-453a987ac6939"></a> `run_moe_test`。分支 `top_k_groups is not None and n_groups is not None and (n_groups > 0)`。断言要求 `num_experts` 大于 `n_groups`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L3198)

<a id="rule-34a65041bb248"></a> `run_moe_test`。分支 `top_k_groups is not None and n_groups is not None and (n_groups > 0)`。断言要求 `top_k_groups` 不超过 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L3197)

<a id="rule-3330392b0088d"></a> `run_moe_test`。分支 `top_k_groups is not None and n_groups is not None and (n_groups > 0)`。断言要求 `top_k` 小于 `top_k_groups * num_experts / n_groups`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L3201)

<a id="rule-a83e36db9e325"></a> `run_mtp_decode`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2611)

<a id="rule-f4f249556a599"></a> `run_one`。抛出 `ValueError` 的分支条件为 （（以下条件不成立（`mem_mode.endswith('_scalar4')`）） 且 （`any((addr % VEC_BYTES != 0 for _lane, addr in addrs))`）） 且 （`misaligned_vector` 等于 `'error'`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1568)

<a id="rule-2f93c7ad5cd6a"></a> `run_profile`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L708)

<a id="rule-819b70a7ab9fd"></a> `run_profile`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_all_gather_matmul.py#L125)

<a id="rule-513d6e1a0ec63"></a> `run_recurrent_kda`。抛出 `TypeError` 的分支条件为 `tensor.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1989)

<a id="rule-34d87cd1b8934"></a> `run_recurrent_kda`。抛出 `TypeError` 的分支条件为 （`dt_bias` 对象不同于 `None`） 且 （`dt_bias.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1999)

<a id="rule-0bdd153194072"></a> `run_recurrent_kda`。抛出 `TypeError` 的分支条件为 （`use_gate_in_kernel`） 且 （`A_log.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1997)

<a id="rule-9cd6df38ea3b1"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 `(非（cu_seqlens is not None）) and (T != 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2123)

<a id="rule-fdbc22b20588e"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 `(非（cu_seqlens is not None）) and (initial_state is not None and (not initial_state.is_contiguous()))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2128)

<a id="rule-22e700d76c49d"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 `K` 不属于 `(64, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1986)

<a id="rule-2a8adc2de531a"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 `K` 不等于 `V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1984)

<a id="rule-91bb1a28ec82b"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`HV` 小于 `H`） 或 （`HV % H` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1991)

<a id="rule-64eac6b47f9ce"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`cu_seqlens` 对象不同于 `None`） 且 （`B` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2057)

<a id="rule-08603923426fb"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`cu_seqlens` 对象不同于 `None`） 且 （`num_spec_tokens` 对象不同于 `None`） 且 （`num_spec_tokens` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2061)

<a id="rule-d0a1fbf410f44"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`cu_seqlens` 对象不同于 `None`） 且 （`num_spec_tokens` 对象不同于 `None`） 且 （`ssm_state_indices.shape[0]` 不等于 `N`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2073)

<a id="rule-6022db5593d65"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`cu_seqlens` 对象不同于 `None`） 且 （`num_spec_tokens` 对象不同于 `None`） 且 （（`initial_state` 对象不同于 `None`） 且 （`initial_state.shape[0]` 等于 `0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2078)

<a id="rule-d3dfb58329fc0"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`cu_seqlens` 对象不同于 `None`） 且 （`num_spec_tokens` 对象不同于 `None`） 且 （（`ssm_state_indices.ndim` 不等于 `2`） 或 （`ssm_state_indices.shape[1]` 不等于 `NUM_TOKENS`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2068)

<a id="rule-076a2221d107d"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`lower_bound` 对象不同于 `None`） 且 （`lower_bound` 至少为 `0.0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2004)

<a id="rule-bdabd2d97e26f"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`lower_bound` 对象不同于 `None`） 且 （以下条件不成立（`use_gate_in_kernel`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2002)

<a id="rule-49ebf174f61aa"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`num_spec_tokens` 对象不同于 `None`） 且 （`cu_seqlens` 对象不同于 `None`） 且 （`ssm_state_indices` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2011)

<a id="rule-c18cf9c0b2d49"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （`use_gate_in_kernel`） 且 （`A_log` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1995)

<a id="rule-1d500013af8c3"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （（`num_spec_tokens` 对象不同于 `None`） 且 （`cu_seqlens` 对象是 `None`）） 且 （`T_spec` 不等于 `T`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2020)

<a id="rule-805b81e12903c"></a> `run_recurrent_kda`。抛出 `ValueError` 的分支条件为 （（`num_spec_tokens` 对象不同于 `None`） 且 （`cu_seqlens` 对象是 `None`）） 且 （（`initial_state` 对象不同于 `None`） 且 （`ssm_state_indices` 对象是 `None`） 且 （`initial_state.shape[0]` 小于 `B * T_spec`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2029)

<a id="rule-d0c7781bdd02a"></a> `run_single_case`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`fake_tensor`）） 且 （以下条件不成立（`torch.cuda.is_available()`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L641)

<a id="rule-96d6d7b976271"></a> `sample`。分支 `非（top_k == 1）；top_p > 0.0`。断言要求 `top_p` 不超过 `1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L78)

<a id="rule-f86d476cb43ae"></a> `sample_speculative`。断言要求 `logits_draft.shape` 等于 `(batch, seqlen, vocab_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L227)

<a id="rule-41d538a35cfef"></a> `sample_speculative`。断言要求 `tokens_draft.dtype` 属于 `[torch.int64, torch.int32]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L229)

<a id="rule-0df7dd546e18a"></a> `sample_speculative`。断言要求 `tokens_draft.shape` 等于 `(batch, seqlen)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L228)

<a id="rule-665b525967374"></a> `sample_speculative`。分支 `top_p > 0.0`。断言要求 `top_p` 不超过 `1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L232)

<a id="rule-5aaf0ac1bd74c"></a> `setup_test_environment`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_alltoall.py#L39)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
