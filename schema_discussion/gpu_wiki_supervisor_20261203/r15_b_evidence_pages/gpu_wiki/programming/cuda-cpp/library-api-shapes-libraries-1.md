# 接口的参数、形状和实际转调（1）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-ad66c24f15b83a"></a> 入口 `main()` 转调 write_workflow_summary。静态转调只能确定调用链，不证明一次指定输入实际运行。 [prepare-execution-summary.py，369](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L369)

<a id="source-06480fadd6ed18"></a> `extract_jobs(workflow)`：该函数显式返回 jobs。 [prepare-execution-summary.py，40](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L40)

<a id="source-ffb599da9d8855"></a> 在本实现 `Type`。绑定 T（剩余模板参数见原行）。 [real.h，43](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/real.h#L43)

<a id="source-71fdda7df2555e"></a> `setup(self,spec)`：该函数显式返回 call_fn。 [hpcops.py，23](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/backends/hpcops.py#L23)

<a id="source-ba3df2187d46a0"></a> 入口 `call_fn()` 转调 invoke_fused_moe_kernel。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sglang.py，109](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/backends/sglang.py#L109)

<a id="source-91cb38fe5229f7"></a> 入口 `setup(self,spec)` 转调 set_global_server_args_for_scheduler, invoke_fused_moe_kernel。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sglang.py，26](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/backends/sglang.py#L26)

<a id="source-71f226126e1738"></a> `_import_vllm_apis()`：该函数显式返回 (fused_experts, fused_topk, fp8_w8a8_moe_quant_config)。 [vllm.py，17](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/backends/vllm.py#L17)

<a id="source-f881d7ca0cab93"></a> `setup(self,spec)`：该函数显式返回 call_fn。 [vllm.py，35](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/backends/vllm.py#L35)

<a id="source-d73806fe133e8b"></a> `resolve_roots(args)`：该函数显式返回 cli_val, env_val。 [benchmark_fuse_moe.py，104](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/benchmark_fuse_moe.py#L104)

<a id="source-484acafba624e0"></a> `_pick(cli_val,env_var,discover)`：该函数显式返回 cli_val, env_val。 [benchmark_fuse_moe.py，105](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/benchmark_fuse_moe.py#L105)

<a id="source-7202e4ac74f4c9"></a> `_candidate_roots()`：该函数显式返回 deduped。 [benchmark_fuse_moe.py，80](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/benchmark_fuse_moe.py#L80)

<a id="source-35a26d107a20a0"></a> 入口 `main()` 转调 run_method_c。静态转调只能确定调用链，不证明一次指定输入实际运行。 [worker.py，19](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/worker.py#L19)

<a id="source-f8552100f370a6"></a> `common_args(func)`：该函数显式返回 func。 [args.py，19](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/commands/args.py#L19)

<a id="source-d8dfd816af3f34"></a> `ctp_args(func)`：该函数显式返回 func。 [args.py，285](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/commands/args.py#L285)

<a id="source-4b44a812bc339d"></a> `cli_args(func)`：该函数显式返回 func。 [args.py，35](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/commands/args.py#L35)

<a id="source-746ab17e3f95cb"></a> `plan_args(func)`：该函数显式返回 func。 [args.py，59](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/commands/args.py#L59)

<a id="source-f61c293e244689"></a> `nixl_bench_args(func)`：该函数显式返回 func。 [args.py，70](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/commands/args.py#L70)

<a id="source-b5aa919dc14093"></a> 入口 `plan(self,format)` 转调 command_parts.append。静态转调只能确定调用链，不证明一次指定输入实际运行。 [nixlbench.py，405](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/commands/nixlbench.py#L405)

<a id="source-7ba70813b1ccd4"></a> 入口 `profile(self)` 转调 command_parts.append。静态转调只能确定调用链，不证明一次指定输入实际运行。 [nixlbench.py，445](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/commands/nixlbench.py#L445)

<a id="source-f17da5baab8b65"></a> `parse_size(nbytes)`：该函数显式返回 count。 [main.py，35](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/main.py#L35)

<a id="source-e63ae03c53e0cc"></a> 入口 `fn_torch_compiled(k,k_nope,k_rope)` 转调 torch.compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_concat_mla.py，57](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_concat_mla.py#L57)

<a id="source-946fcd5559b348"></a> 入口 `benchmark()` 转调 fn_torch_compiled。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_concat_mla.py，95](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_concat_mla.py#L95)

<a id="source-100e4c91555a91"></a> 入口 `run_cula_recompute_wu(k,v,beta,Akk,q,gk,cu_seqlens,chunk_indices,chunk_size,disable_recompute)` 转调 cula_cuda.recompute_w_u_cuda。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_recompute_wu.py，108](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_recompute_wu.py#L108)

<a id="source-a1baaa3c36a882"></a> 入口 `benchmark_recompute_wu_uniform()` 转调 run_fla_recompute_wu, run_cula_recompute_wu。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_recompute_wu.py，125](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_recompute_wu.py#L125)

<a id="source-b3c5e9230c10fc"></a> 入口 `benchmark_recompute_wu_varlen()` 转调 run_fla_recompute_wu, run_cula_recompute_wu。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_recompute_wu.py，192](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_recompute_wu.py#L192)

<a id="source-790a93a000bff8"></a> `prepare_recompute_wu_inputs(B,T,device,cu_seqlens,chunk_size)`：该函数显式返回 (q, k, v, g, beta, Akk, cu_seqlens, chunk_indices)。 [bench_recompute_wu.py，67](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_recompute_wu.py#L67)

<a id="source-0e5c58287b4fca"></a> 入口 `main()` 转调 run_recurrent_kda_benchmark。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_recurrent_kda.py，310](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_recurrent_kda.py#L310)

<a id="source-f62bbe24485029"></a> `recurrent_kda_flops(batch_size,num_q_heads,_num_k_heads,num_v_heads,head_size,seq_len)`：该函数显式返回 total_flops。 [bench_recurrent_kda.py，50](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_recurrent_kda.py#L50)

<a id="source-0013aabd3aeaef"></a> `_compute_inv_freq(self,base)`：该函数显式返回 inv_freq。 [bench_rope.py，45](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_rope.py#L45)

<a id="source-8fa19bb28bf0dc"></a> `_compute_cos_sin_cache(self)`：该函数显式返回 cache。 [bench_rope.py，54](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_rope.py#L54)

<a id="source-5bcd0c60a4da94"></a> `forward_cuda(self,positions,query,key,offsets)`：该函数显式返回 (query, key)。 [bench_rope.py，94](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_rope.py#L94)

<a id="source-872e1f21563843"></a> `benchmark_forward(fn)`：该函数显式返回 (t, m)。 [benchmark_gemm.py，12](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/benchmark_gemm.py#L12)

<a id="source-e8b959a1e2190a"></a> 入口 `main()` 转调 run_and_print。静态转调只能确定调用链，不证明一次指定输入实际运行。 [benchmark_hadamard.py，108](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_hadamard.py#L108)

<a id="source-e81b2c07b14fcd"></a> `_providers(include_torch_ref)`：该函数显式返回 providers。 [benchmark_hadamard.py，60](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_hadamard.py#L60)

<a id="source-a66700a1ebefd7"></a> 入口 `main()` 转调 run_and_print。静态转调只能确定调用链，不证明一次指定输入实际运行。 [benchmark_layernorm.py，79](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_layernorm.py#L79)

<a id="source-4dedfbaa19dd2f"></a> 入口 `main()` 转调 run_kda_fused_fwd_benchmarks。静态转调只能确定调用链，不证明一次指定输入实际运行。 [generate_benchmark_hopper_md.py，142](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/generate_benchmark_hopper_md.py#L142)

<a id="source-fc2002e2f649bc"></a> `run_kda_fused_fwd_benchmarks(has_init_state,heads,hv)`：该函数显式返回 (fixed_res, varlen_res)。 [generate_benchmark_hopper_md.py，58](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/generate_benchmark_hopper_md.py#L58)

<a id="source-35272fc9851879"></a> 入口 `run_lightning_attn_benchmarks()` 转调 la_run_suite。静态转调只能确定调用链，不证明一次指定输入实际运行。 [generate_benchmark_md.py，123](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/generate_benchmark_md.py#L123)

<a id="source-0c56d0cec3dfed"></a> 入口 `main()` 转调 run_kda_benchmarks, run_lightning_attn_benchmarks, run_la_decode_benchmarks。静态转调只能确定调用链，不证明一次指定输入实际运行。 [generate_benchmark_md.py，285](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/generate_benchmark_md.py#L285)

<a id="source-7efd9bcd4306b4"></a> `run_kda_benchmarks(heads,hv)`：该函数显式返回 (fixed_res, varlen_res)。 [generate_benchmark_md.py，81](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/generate_benchmark_md.py#L81)

<a id="source-4fbc0b6eb0c539"></a> `run_la_decode_benchmarks()`：该函数显式返回 results。 [generate_benchmark_md.py，99](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/generate_benchmark_md.py#L99)

<a id="source-8287807634baa2"></a> 入口 `get_all_kernels()` 转调 Kernel。静态转调只能确定调用链，不证明一次指定输入实际运行。 [generate_kernels.py，76](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/generate_kernels.py#L76)

<a id="source-2fc09e77a93a0e"></a> 入口 `main(output_dir)` 转调 get_all_kernels, write_kernel。静态转调只能确定调用链，不证明一次指定输入实际运行。 [generate_kernels.py，88](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/generate_kernels.py#L88)

<a id="source-b1310ea12f62d3"></a> 在本实现 `int8_t`。绑定 signed（剩余模板参数见原行）。 [nvrtc_std.cuh，22](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L22)

<a id="source-4ce6e512a64eb9"></a> 在本实现 `uint8_t`。绑定 unsigned（剩余模板参数见原行）。 [nvrtc_std.cuh，23](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L23)

<a id="source-0410a69fd4e94b"></a> 在本实现 `int16_t`。绑定 signed（剩余模板参数见原行）。 [nvrtc_std.cuh，24](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L24)

<a id="source-0e373e306cc81e"></a> 在本实现 `uint16_t`。绑定 unsigned（剩余模板参数见原行）。 [nvrtc_std.cuh，25](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L25)

<a id="source-c8e5cb64923d2f"></a> 在本实现 `int32_t`。绑定 signed（剩余模板参数见原行）。 [nvrtc_std.cuh，26](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L26)

<a id="source-a6c094a73676dc"></a> 在本实现 `uint32_t`。绑定 unsigned（剩余模板参数见原行）。 [nvrtc_std.cuh，27](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L27)

<a id="source-94e9abf2510e56"></a> 在本实现 `int64_t`。绑定 signed（剩余模板参数见原行）。 [nvrtc_std.cuh，28](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L28)

<a id="source-304241cfd42682"></a> 在本实现 `uint64_t`。绑定 unsigned（剩余模板参数见原行）。 [nvrtc_std.cuh，29](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L29)

<a id="source-fb4c931852e3b9"></a> 在本实现 `cuuint64_t`。绑定 unsigned（剩余模板参数见原行）。 [nvrtc_std.cuh，30](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L30)

<a id="source-b420e88aba1f3d"></a> 在本实现 `value_type`。绑定 T（剩余模板参数见原行）。 [nvrtc_std.cuh，36](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L36)

<a id="source-3c114cf3e52f2b"></a> 在本实现 `type`。绑定 integral_constant（剩余模板参数见原行）。 [nvrtc_std.cuh，37](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L37)

<a id="source-1c01f35322bba1"></a> 在本实现 `false_type`。绑定 integral_constant（剩余模板参数见原行）。 [nvrtc_std.cuh，44](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L44)

<a id="source-2d2ea2732108c3"></a> 在本实现 `true_type`。绑定 integral_constant（剩余模板参数见原行）。 [nvrtc_std.cuh，45](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_std.cuh#L45)

<a id="source-9a1e406bc5a091"></a> `chunk_kda_bwd_intra(q,k,g,beta,dAqk,dAkk,dq,dk,db,dg,cu_seqlens,chunk_indices,chunk_size,safe_gate)`：该函数显式返回 (dq, dk, db, dg)。 [chunk_intra.py，362](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_intra.py#L362)

<a id="source-b2983dc0a8d056"></a> `_find_cuda_home()`：该函数显式返回 cuda_home。 [__init__.py，104](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/__init__.py#L104)

<a id="source-fea6aad9685793"></a> 在本实现 `policy`。绑定 ChainedPolicy::ActivePolicy（剩余模板参数见原行）。 [device_scope.rst，104](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L104)

<a id="source-ad5b23632961e8"></a> 在本实现 `agent`。绑定 AgentAlgorithm（剩余模板参数见原行）。 [device_scope.rst，105](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L105)

<a id="source-a56a17f72c5cc2"></a> 在本实现 `ActivePolicy`。绑定 conditional_t（剩余模板参数见原行）。 [device_scope.rst，160](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L160)

<a id="source-81dd9728ac9bf8"></a> 在本实现 `MaxPolicy`。绑定 DispatchSegmentedReduce::MaxPolicy（剩余模板参数见原行）。 [device_scope.rst，183](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L183)

<a id="source-6be13d2a2e7c5f"></a> 在本实现 `policy`。绑定 ChainedPolicy::ActivePolicy::AlgorithmPolicy（剩余模板参数见原行）。 [device_scope.rst，197](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L197)

<a id="source-6c943711322848"></a> 在本实现 `agent`。绑定 AgentAlgorithm（剩余模板参数见原行）。 [device_scope.rst，198](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L198)

<a id="source-3a767b80fd9914"></a> 在本实现 `ActivePolicy`。绑定 ::cuda::std::conditional_t（剩余模板参数见原行）。 [device_scope.rst，243](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L243)

<a id="source-3c3347bcab876f"></a> 在本实现 `PrevPolicyT`。绑定 PrevPolicy（剩余模板参数见原行）。 [device_scope.rst，244](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L244)

<a id="source-171f91c8d929d1"></a> 在本实现 `PolicyT`。绑定 Policy（剩余模板参数见原行）。 [device_scope.rst，245](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L245)

<a id="source-476cd46575309b"></a> 在本实现 `ActivePolicy`。绑定 Policy（剩余模板参数见原行）。 [device_scope.rst，251](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L251)

<a id="source-604b6e26e8bdf7"></a> 在本实现 `PrevPolicyT`。绑定 Policy（剩余模板参数见原行）。 [device_scope.rst，252](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L252)

<a id="source-5b4a542f6da4be"></a> 在本实现 `PolicyT`。绑定 Policy（剩余模板参数见原行）。 [device_scope.rst，253](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L253)

<a id="source-61f2d074e58b63"></a> 在本实现 `MaxPolicy`。绑定 sm90（剩余模板参数见原行）。 [device_scope.rst，261](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L261)

<a id="source-9741def3ba3cbb"></a> 在本实现 `AlgorithmPolicy`。绑定 AgentAlgorithmPolicy（剩余模板参数见原行）。 [device_scope.rst，406](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L406)

<a id="source-235c0fb006760f"></a> 在本实现 `AlgorithmPolicy`。绑定 AgentAlgorithmPolicy（剩余模板参数见原行）。 [device_scope.rst，412](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L412)

<a id="source-dbdea9d7cd9107"></a> 在本实现 `MaxPolicy`。绑定 Policy600（剩余模板参数见原行）。 [device_scope.rst，415](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L415)

<a id="source-6fffd0fa427d29"></a> 在本实现 `tuning`。绑定 sm60_tuning（剩余模板参数见原行）。 [device_scope.rst，465](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L465)

<a id="source-61313def17d6cd"></a> 在本实现 `AlgorithmPolicy`。绑定 AgentAlgorithmPolicy（剩余模板参数见原行）。 [device_scope.rst，466](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L466)

<a id="source-77c42af9851cfa"></a> 在本实现 `ActivePolicy`。绑定 conditional_t（剩余模板参数见原行）。 [device_scope.rst，83](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L83)

<a id="source-d4e0e8daae8038"></a> 在本实现 `_TempStorage`。绑定 InternalWarpReduce::TempStorage（剩余模板参数见原行）。 [warp_level.rst，104](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/warp_level.rst#L104)

<a id="source-9a3ca65463b479"></a> 在本实现 `TempStorage`。绑定 BlockReduce::TempStorage（剩余模板参数见原行）。 [developer_overview.rst，114](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer_overview.rst#L114)

<a id="source-2f5612936b7a31"></a> 在本实现 `BlockRadixSortT`。绑定 cub::BlockRadixSort（剩余模板参数见原行）。 [index.rst，108](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/index.rst#L108)

<a id="source-e708a8a173cfa0"></a> 在本实现 `BlockScan`。绑定 cub::BlockScan（剩余模板参数见原行）。 [index.rst，288](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/index.rst#L288)

<a id="source-66b49371e70b8d"></a> 在本实现 `type`。绑定 c2h::custom_type_t（剩余模板参数见原行）。 [test_overview.rst，132](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/test_overview.rst#L132)

<a id="source-b3dd3faf141c06"></a> 在本实现 `types`。绑定 c2h::type_list（剩余模板参数见原行）。 [test_overview.rst，176](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/test_overview.rst#L176)

<a id="source-bd49eb3fd49759"></a> 在本实现 `type`。绑定 c2h::get（剩余模板参数见原行）。 [test_overview.rst，182](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/test_overview.rst#L182)

<a id="source-a91866f0a4b5b9"></a> 在本实现 `block_sizes`。绑定 c2h::enum_type_list（剩余模板参数见原行）。 [test_overview.rst，204](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/test_overview.rst#L204)

[返回接口的参数、形状和实际转调（1）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
