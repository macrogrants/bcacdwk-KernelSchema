# 接口的参数、形状和实际转调（7）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-430c263378988a"></a> `linear_fwd_convert_type()`：该函数显式返回 tensors。 [linear.py，24](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear.py#L24)

<a id="source-df8540411ce381"></a> 入口 `linear_bwd_compute_weight_grad(ctx,dout,x,weight_og,matmul_fn,matmul_inplace_fn)` 转调 torch.compiler.is_compiling。静态转调只能确定调用链，不证明一次指定输入实际运行。 [linear.py，48](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear.py#L48)

<a id="source-4483992a858023"></a> 入口 `backward(ctx,dloss)` 转调 gemm, gemm_add_inplace, gemm_add。静态转调只能确定调用链，不证明一次指定输入实际运行。 [linear_cross_entropy.py，149](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear_cross_entropy.py#L149)

<a id="source-11508454e9e0fc"></a> 入口 `_compute_weight_grad(ctx,dout,x,weight_og,matmul_fn,matmul_inplace_fn,needs_grad)` 转调 torch.compiler.is_compiling。静态转调只能确定调用链，不证明一次指定输入实际运行。 [mlp.py，196](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/mlp.py#L196)

<a id="source-12286f9d9578cf"></a> `calculate_network_stats(layers)`：该函数显式返回 (depth, total_comparisons, network_size)。 [generate_sorting_networks.py，135](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/generate_sorting_networks.py#L135)

<a id="source-e433d4daaa6530"></a> `generate_sorting_networks_file(max_size)`：该函数显式返回 sizes。 [generate_sorting_networks.py，236](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/generate_sorting_networks.py#L236)

<a id="source-86d8f65a7bd5fb"></a> `parse_network_string(network_str)`：该函数显式返回 layers。 [generate_sorting_networks.py，96](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/generate_sorting_networks.py#L96)

<a id="source-f878581186ae2f"></a> `prune_configs(self,kwargs)`：该函数显式返回 pruned_configs。 [autotuner.py，273](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/ref/autotuner.py#L273)

<a id="source-971191a50469c4"></a> 入口 `_get_torch_cuda_major()` 转调 _torch_cuda_ver.split。静态转调只能确定调用链，不证明一次指定输入实际运行。 [__init__.py，21](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/bindings/python/nixl-meta/nixl/__init__.py#L21)

<a id="source-25c49421c1be72"></a> `required_cuda(coll,redop,ty,algo,proto)`：该函数显式返回 (cudart, arch)。 [generate.py，110](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/generate.py#L110)

<a id="source-78f2a8bfba10cf"></a> `equivalent_primary(coll,redop,ty,algo,proto)`：该函数显式返回 (coll, redop, ty, algo, proto)。 [generate.py，138](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/generate.py#L138)

<a id="source-29a57e9c043274"></a> `best_kernel(coll,redop,ty,algo,proto)`：该函数显式返回 kfn。 [generate.py，151](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/generate.py#L151)

<a id="source-cdc519456473c7"></a> 入口 `is_built(coll,redop,ty,algo,proto)` 转调 required_cuda。静态转调只能确定调用链，不证明一次指定输入实际运行。 [generate.py，182](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/generate.py#L182)

<a id="source-30ead3a514251c"></a> 入口 `validate(coll,redop,ty,algo,proto)` 转调 required_cuda。静态转调只能确定调用链，不证明一次指定输入实际运行。 [generate.py，190](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/generate.py#L190)

<a id="source-91eae1e4c07776"></a> 入口 `_submit_task(worker,task,args)` 转调 worker.run_task.remote。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_autotune_engine.py，34](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/ray/_autotune_engine.py#L34)

<a id="source-91394b8075738a"></a> `run_ray_autotune(tasks,args)`：该函数显式返回 all_entries。 [_autotune_engine.py，54](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/ray/_autotune_engine.py#L54)

<a id="source-09a7f15c522ba2"></a> `run_git(cmd,fallback)`：该函数显式返回 fallback。 [generate_git_version.py，30](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/generate_git_version.py#L30)

<a id="source-5596f88441cbb7"></a> 入口 `main(output_path)` 转调 run_git。静态转调只能确定调用链，不证明一次指定输入实际运行。 [generate_git_version.py，37](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/generate_git_version.py#L37)

<a id="source-6d429bd9dfc5b2"></a> 接口字段 `axes/nnz_kv` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-514d65623ab151"></a> 接口字段 `axes/num_kv_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-4f8bccdd8f686d"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-e60f4ff592d706"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-24f5e44da635b7"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-078a4fcd12122c"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-1bfd54330c222e"></a> 接口字段 `axes/batch_size_plus_1` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-b8cca42a3e91a5"></a> 接口字段 `axes/num_kv_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-2871e534cfd1ed"></a> 接口字段 `inputs/append_key` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz_kv', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-7a8ee33dee7155"></a> 接口字段 `inputs/append_value` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz_kv', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-66a085ff1ce450"></a> 接口字段 `inputs/batch_indices` 采用的 dtype、形状或元素类型为 int32 | ['nnz_kv']。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-596463a55cb48d"></a> 接口字段 `inputs/positions` 采用的 dtype、形状或元素类型为 int32 | ['nnz_kv']。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-e748dd9cb9dfa3"></a> 接口字段 `inputs/paged_kv_cache` 采用的 dtype、形状或元素类型为 unknown | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-53f71e2d70e022"></a> 接口字段 `inputs/kv_indices` 采用的 dtype、形状或元素类型为 int32 | ['num_kv_indices']。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-0b15e669892106"></a> 接口字段 `inputs/kv_indptr` 采用的 dtype、形状或元素类型为 int32 | ['batch_size_plus_1']。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-0ae91c4c9b73b4"></a> 接口字段 `inputs/kv_last_page_len` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-82f267ec2be0be"></a> 接口字段 `outputs/paged_kv_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [append_paged_kv_cache_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/append_paged_kv_cache_kv8_d128.json#L1)

<a id="source-ab6fba4ec10796"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [chain_speculative_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/chain_speculative_sampling_v32000.json#L1)

<a id="source-c12332cb8f90d9"></a> 接口字段 `axes/num_speculative` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [chain_speculative_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/chain_speculative_sampling_v32000.json#L1)

<a id="source-1e8c3fa5ace6c4"></a> 接口字段 `axes/num_speculative_plus_1` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [chain_speculative_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/chain_speculative_sampling_v32000.json#L1)

<a id="source-d629a7f5803100"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [chain_speculative_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/chain_speculative_sampling_v32000.json#L1)

<a id="source-f8bd128f8056af"></a> 接口字段 `inputs/draft_probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'num_speculative', 'vocab_size']。这是此接口声明的返回或输入表示。 [chain_speculative_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/chain_speculative_sampling_v32000.json#L1)

<a id="source-66341830e53d0a"></a> 接口字段 `inputs/draft_token_ids` 采用的 dtype、形状或元素类型为 int32 | ['batch_size', 'num_speculative']。这是此接口声明的返回或输入表示。 [chain_speculative_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/chain_speculative_sampling_v32000.json#L1)

<a id="source-e69caf7def0156"></a> 接口字段 `outputs/accepted_token_ids` 采用的 dtype、形状或元素类型为 int32 | ['batch_size', 'num_speculative_plus_1']。这是此接口声明的返回或输入表示。 [chain_speculative_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/chain_speculative_sampling_v32000.json#L1)

<a id="source-02211e7e692609"></a> 接口字段 `axes/num_tokens` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-787c132a0fb0f3"></a> 接口字段 `axes/num_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-6703b2922943f9"></a> 接口字段 `axes/nope_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-396df6fa8b3e6b"></a> 接口字段 `axes/rope_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-36eac460dd4348"></a> 接口字段 `axes/total_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-97c8baa7719c73"></a> 接口字段 `axes/num_heads_broadcast` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-2ae27e5f1a5492"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'num_heads', 'total_dim']。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-8e5f5cea082597"></a> 接口字段 `inputs/k_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'num_heads', 'nope_dim']。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-5c992c83e8413a"></a> 接口字段 `inputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'num_heads_broadcast', 'rope_dim']。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-5410292cb71d60"></a> 接口字段 `outputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'num_heads', 'total_dim']。这是此接口声明的返回或输入表示。 [concat_mla_k_h128_nope128_rope64_d192.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/concat_mla_k_h128_nope128_rope64_d192.json#L1)

<a id="source-89e5d5320e10c4"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [fp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k4096.json#L1)

<a id="source-61b365490b6d44"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [fp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k4096.json#L1)

<a id="source-016666eb7d19e6"></a> 接口字段 `axes/K_packed` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [fp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k4096.json#L1)

<a id="source-1cd8076ccba259"></a> 接口字段 `axes/one` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [fp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k4096.json#L1)

<a id="source-57b18902ea6008"></a> 接口字段 `inputs/input` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'K']。这是此接口声明的返回或输入表示。 [fp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k4096.json#L1)

<a id="source-ce6a2641d407ee"></a> 接口字段 `inputs/sf_vec_size` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [fp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k4096.json#L1)

<a id="source-c32796b6199467"></a> 接口字段 `outputs/quantized` 采用的 dtype、形状或元素类型为 uint8 | ['M', 'K_packed']。这是此接口声明的返回或输入表示。 [fp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k4096.json#L1)

<a id="source-35e65e29a2bbe9"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [fp4_quantize_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k7168.json#L1)

<a id="source-f7f8a45e96b45a"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [fp4_quantize_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k7168.json#L1)

<a id="source-7816c2eb9b5272"></a> 接口字段 `axes/K_packed` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [fp4_quantize_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k7168.json#L1)

<a id="source-7711f880ab1b64"></a> 接口字段 `axes/one` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [fp4_quantize_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k7168.json#L1)

<a id="source-bddcddddd7620b"></a> 接口字段 `inputs/input` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'K']。这是此接口声明的返回或输入表示。 [fp4_quantize_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k7168.json#L1)

<a id="source-99f7bca85026d7"></a> 接口字段 `inputs/sf_vec_size` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [fp4_quantize_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k7168.json#L1)

<a id="source-cad329faf54f70"></a> 接口字段 `outputs/quantized` 采用的 dtype、形状或元素类型为 uint8 | ['M', 'K_packed']。这是此接口声明的返回或输入表示。 [fp4_quantize_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fp4_quantize_k7168.json#L1)

<a id="source-94a910759b4873"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_h5120.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_h5120.json#L1)

<a id="source-70b23b2d4913e7"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_h5120.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_h5120.json#L1)

<a id="source-1483e15d993ea1"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_h5120.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_h5120.json#L1)

<a id="source-c29de593d7b211"></a> 接口字段 `inputs/residual` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_h5120.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_h5120.json#L1)

<a id="source-a4173307ae2f59"></a> 接口字段 `inputs/weight` 采用的 dtype、形状或元素类型为 bfloat16 | ['hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_h5120.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_h5120.json#L1)

<a id="source-7b22526d95f087"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_h5120.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_h5120.json#L1)

<a id="source-8287930a340e74"></a> 接口字段 `outputs/residual` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_h5120.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_h5120.json#L1)

<a id="source-24435e63765a78"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_quant_h7168.json#L1)

<a id="source-602e47be1f8ab8"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_quant_h7168.json#L1)

<a id="source-85f52ba7552dc2"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_quant_h7168.json#L1)

<a id="source-15d95192027bd6"></a> 接口字段 `inputs/residual` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_quant_h7168.json#L1)

<a id="source-0099512c3fbfca"></a> 接口字段 `inputs/weight` 采用的 dtype、形状或元素类型为 bfloat16 | ['hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_quant_h7168.json#L1)

<a id="source-e1ac093ea52b0a"></a> 接口字段 `outputs/out` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_quant_h7168.json#L1)

<a id="source-849b7be9152b7d"></a> 接口字段 `outputs/residual` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [fused_add_rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/fused_add_rmsnorm_quant_h7168.json#L1)

<a id="source-42e4389e0d054c"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-84cc87ce3d5882"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-2c90a1a3e921e3"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-32bdecfef25fbe"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-a03a3b23d83067"></a> 接口字段 `axes/num_v_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

[返回接口的参数、形状和实际转调（7）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
