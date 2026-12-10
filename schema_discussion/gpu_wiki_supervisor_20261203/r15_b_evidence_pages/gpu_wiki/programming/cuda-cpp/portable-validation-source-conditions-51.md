# PORTABLE · 输入与测试条件（51）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-567c708ba5503"></a> `_normalize_dsv4_sparse_mla_kv_cache`。抛出 `ValueError` 的分支条件为 （`kv_cache.ndim` 等于 `3`） 且 （`kv_layout` 等于 `'NHD'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L708)

<a id="rule-8ef62f833150b"></a> `_normalize_dsv4_sparse_mla_kv_cache`。抛出 `ValueError` 的分支条件为 （`kv_layout` 等于 `'HND'`） 且 （`kv_cache.size(1)` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L719)

<a id="rule-c7d183625d995"></a> `_normalize_dsv4_sparse_mla_kv_cache`。抛出 `ValueError` 的分支条件为 （`kv_layout` 等于 `'NHD'`） 且 （`kv_cache.size(2)` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L724)

<a id="rule-343963c72c863"></a> `_normalize_dsv4_topk_lens`。抛出 `ValueError` 的分支条件为 `topk_lens.device` 不等于 `device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L768)

<a id="rule-62fb89c805d27"></a> `_normalize_dsv4_topk_lens`。抛出 `ValueError` 的分支条件为 `topk_lens.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L766)

<a id="rule-75b4e0c02a1c8"></a> `_normalize_dsv4_topk_lens`。抛出 `ValueError` 的分支条件为 `topk_lens.ndim` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L770)

<a id="rule-c39bf7d6b04d8"></a> `_normalize_dsv4_topk_lens`。抛出 `ValueError` 的分支条件为 `topk_lens.size(0)` 不等于 `sum_seq_q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L772)

<a id="rule-7e375c8765777"></a> `_normalize_dt_bias`。抛出 `ValueError` 的分支条件为 `dt_bias.numel()` 不等于 `HV * K`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1679)

<a id="rule-0f0f0bdf7e395"></a> `_normalize_kda_a`。抛出 `ValueError` 的分支条件为 `(非（is_varlen_decode）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1732)

<a id="rule-339e57aeb72e0"></a> `_normalize_kda_a`。抛出 `ValueError` 的分支条件为 `is_varlen_decode`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1721)

<a id="rule-09c8390489684"></a> `_normalize_optional_mla_sink`。抛出 `ValueError` 的分支条件为 （`isinstance(sinks, (list, tuple))`） 且 （`len(sinks)` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L164)

<a id="rule-c58e04f0ef3c3"></a> `_normalize_sm120_sparse_v32_topk_length`。抛出 `ValueError` 的分支条件为 `seq_lens.device` 不等于 `device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L502)

<a id="rule-31b454d5b6e73"></a> `_normalize_sm120_sparse_v32_topk_length`。抛出 `ValueError` 的分支条件为 `seq_lens.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L500)

<a id="rule-c73edb8bb9b82"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 `(非（indices.ndim == 3）) and (indices.ndim == 2) and (tuple(indices.shape) != expected_shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L197)

<a id="rule-d7c37f5f09385"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 `(非（indices.ndim == 3）) and (非（indices.ndim == 2）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L202)

<a id="rule-503a483897fc8"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 `(非（lens.ndim == 2）) and (lens.ndim == 1) and (tuple(lens.shape) != expected_lens_shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L227)

<a id="rule-b780e1c3e84d4"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 `(非（lens.ndim == 2）) and (非（lens.ndim == 1）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L232)

<a id="rule-bedb133bd12f1"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 `indices.device` 不等于 `device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L208)

<a id="rule-b7ca53a3585b1"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 `indices.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L206)

<a id="rule-949d4e9db597e"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 `lens.device` 不等于 `device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L215)

<a id="rule-96c0d5d6dada6"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 `lens.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L213)

<a id="rule-e3bbba48ff756"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 `sparse_topk` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L204)

<a id="rule-3b6863da31071"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 （`indices.ndim` 等于 `3`） 且 （`tuple(indices.shape)` 不等于 `expected_shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L189)

<a id="rule-5c4eed76d9ee1"></a> `_normalize_sparse_mla_indices_and_lens`。抛出 `ValueError` 的分支条件为 （`lens.ndim` 等于 `2`） 且 （`tuple(lens.shape)` 不等于 `expected_lens_shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L219)

<a id="rule-25d27d6589d65"></a> `_normalize_sparse_mla_segments`。抛出 `NotImplementedError` 的分支条件为 `len(sparse_mla_segments)` 大于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L246)

<a id="rule-96d7b6bbe3e3f"></a> `_normalize_sparse_mla_segments`。抛出 `TypeError` 的分支条件为 以下条件不成立（`isinstance(segment, _SparseMLASegment)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L253)

<a id="rule-252091ea9bf19"></a> `_normalize_sparse_mla_segments`。抛出 `ValueError` 的分支条件为 以下条件不成立（`sparse_mla_segments`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L244)

<a id="rule-6c2d827659a00"></a> `_normalize_sparse_mla_segments`。抛出 `ValueError` 的分支条件为 （`i` 大于 `0`） 且 （`segment.kv_cache.device` 不等于 `device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L269)

<a id="rule-187ea318988a4"></a> `_normalize_sparse_mla_segments`。抛出 `ValueError` 的分支条件为 （`i` 大于 `0`） 且 （`segment.kv_cache` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L264)

<a id="rule-a47a1eb7d1a9d"></a> `_normalize_sparse_mla_segments`。抛出 `ValueError` 的分支条件为 （`i` 等于 `0`） 且 （`segment.kv_cache` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L258)

<a id="rule-694673599ef21"></a> `_normalize_state_indices`。抛出 `ValueError` 的分支条件为 `indices.numel()` 不等于 `N`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1776)

<a id="rule-8d3d96f62155e"></a> `_normalize_state_indices`。抛出 `ValueError` 的分支条件为 （`initial_state_indices` 对象是 `None`） 且 （`pool_size` 小于 `N`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1771)

<a id="rule-afb07a74e2604"></a> `_normalize_state_source`。抛出 `ValueError` 的分支条件为 `initial_state_source.dim()` 不等于 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1745)

<a id="rule-124f55cde83e3"></a> `_normalize_state_source`。抛出 `ValueError` 的分支条件为 `initial_state_source.shape[1]` 不等于 `HV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1748)

<a id="rule-23f100ddde2b7"></a> `_normalize_state_source`。抛出 `ValueError` 的分支条件为 `initial_state_source.shape[2:]` 不等于 `(K, V)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1758)

<a id="rule-1f43d2e761c34"></a> `_normalize_state_source`。抛出 `ValueError` 的分支条件为 （`state_layout` 等于 `'vk'`） 且 （`initial_state_source.shape[2:]` 不等于 `(V, K)`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1752)

<a id="rule-38477e62d5797"></a> `_parse_tasks_arg`。抛出 `SystemExit` 的分支条件为 `invalid`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L396)

<a id="rule-b516c1bfddaf4"></a> `_prepare_output_tensor`。抛出 `ValueError` 的分支条件为 `out.device` 不等于 `q.device`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1786)

<a id="rule-f60f11246ccd6"></a> `_prepare_output_tensor`。抛出 `ValueError` 的分支条件为 `out.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1788)

<a id="rule-eb0e6cdffd1b5"></a> `_prepare_output_tensor`。抛出 `ValueError` 的分支条件为 `out.shape` 不等于 `shape`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1784)

<a id="rule-126ccfea8782a"></a> `_prepare_output_tensor`。抛出 `ValueError` 的分支条件为 以下条件不成立（`out.is_contiguous()`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1790)

<a id="rule-a34c98680db62"></a> `_probe_nixl_ep`。返回 `False` 的分支条件为 以下条件不成立（`libs.is_dir()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/moe_ep/__init__.py#L133)

<a id="rule-dd6b0a01a03e0"></a> `_pytorch_grouped_gemm`。抛出 `Exception` 的分支条件为 `op.api` 不等于 `ApiVersion.v2x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/emit/pytorch.py#L802)

<a id="rule-70d29e00c3767"></a> `_pytorch_grouped_gemm`。抛出 `Exception` 的分支条件为 `op.api` 不等于 `ApiVersion.v2x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/emit/pytorch.py#L802)

<a id="rule-9efe1999cbc0a"></a> `_pytorch_grouped_gemm`。抛出 `Exception` 的分支条件为 `op.api` 不等于 `ApiVersion.v2x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/emit/pytorch.py#L802)

<a id="rule-f0a071d8d64ce"></a> `_require_cute_device`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L456)

<a id="rule-d3adad0f50251"></a> `_require_cute_device`。抛出 `SystemExit` 的分支条件为 以下条件不成立（`cute_forward_available(device)`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L457)

<a id="rule-d1d430b69d4ed"></a> `_require_cute_device`。抛出 `SystemExit` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L451)

<a id="rule-ed90f4ee41394"></a> `_resolve_backend_pair`。断言要求 `backward_backend.backward`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L265)

<a id="rule-cd6e1ec127c05"></a> `_resolve_backend_pair`。断言要求 `forward_backend.forward`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L264)

<a id="rule-bd2138540beb8"></a> `_resolve_cute_backends`。抛出 `SystemExit` 的分支条件为 （（`bwd` 等于 `CUTEDSL_BACKEND`） 且 （`fwd` 不等于 `CUTEDSL_BACKEND`）） 且 （`fwd` 不等于 `'triton'`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L550)

<a id="rule-831a576bf5f54"></a> `_resolve_cute_backends`。抛出 `SystemExit` 的分支条件为 （（`fwd` 等于 `CUTEDSL_BACKEND`） 且 （`bwd` 不等于 `CUTEDSL_BACKEND`）） 且 （`bwd` 不等于 `'triton'`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L544)

<a id="rule-4856a42dd4891"></a> `_resolve_cute_backends`。返回 `False` 的分支条件为 `CUTEDSL_BACKEND` 不属于 `{fwd, bwd}`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L541)

<a id="rule-afb59b338e46c"></a> `_resolve_directional_cli_flags`。抛出 `SystemExit` 的分支条件为 （`args.enable_persist_dkdv`） 且 （以下条件不成立（`args.enable_bwd_tma`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L374)

<a id="rule-eb0996760d13c"></a> `_result_record`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_epilogues.py#L102)

<a id="rule-c1039e7a11824"></a> `_run_benchmark`。断言要求 `args.ngroups % args.tp_size` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L1230)

<a id="rule-baf472c3b6e5d"></a> `_run_benchmark`。断言要求 `args.nheads % args.tp_size` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L1227)

<a id="rule-626e8b6eb88da"></a> `_run_benchmark`。断言要求 `max_window` 至少为 `max(mtp_lengths)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L1239)

<a id="rule-ad3691bb49591"></a> `_run_correctness_worker`。断言要求 `HIDDEN_SIZE % SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L93)

<a id="rule-440394ad75b9c"></a> `_run_correctness_worker`。断言要求 `hidden_dim % SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L147)

<a id="rule-74fa6c22fd6d9"></a> `_run_graph_buffer_ipc_meta_worker`。断言要求 `all((isinstance(o, int) and o >= 0 for o in offsets))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L162)

<a id="rule-59df94d081033"></a> `_run_graph_buffer_ipc_meta_worker`。断言要求 `all((len(off) == expected_num_buffers for off in all_offsets))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L174)

<a id="rule-d6a407fe3cefa"></a> `_run_graph_buffer_ipc_meta_worker`。断言要求 `len(handle_bytes)` 等于 `ipc_handle_size * expected_num_buffers`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L159)

<a id="rule-e2c3b79299751"></a> `_run_graph_buffer_ipc_meta_worker`。断言要求 `len(offsets)` 等于 `expected_num_buffers`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L156)

<a id="rule-0fd3637003e3d"></a> `_run_graph_buffer_ipc_meta_worker`。断言要求 （`len(handle_bytes)` 等于 `0`） 且 （`len(offsets)` 等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L132)

<a id="rule-4349a79156ec4"></a> `_run_ipc_test`。断言要求 `ord(host_data[i])` 等于 `cur_rank`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_create_ipc_buffer.py#L53)

<a id="rule-05dfa93abdc2a"></a> `_run_moe_finalize_unified_worker`。断言要求 `result.data_ptr()` 等于 `norm_out.data_ptr()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L181)

<a id="rule-a798c9cefcfe8"></a> `_run_moe_reduction_unified_worker`。断言要求 `result` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L384)

<a id="rule-a872db50c1e36"></a> `_run_moe_reduction_unified_worker`。断言要求 `torch.isfinite(norm_out).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L385)

<a id="rule-88da097edd151"></a> `_run_moe_reduction_unified_worker`。断言要求 `torch.isfinite(residual_out).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L386)

<a id="rule-12cb57ac6417b"></a> `_select_rotation_count`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mhc_pre_big_fuse.py#L137)

<a id="rule-4c57a5cd9da6f"></a> `_should_dump_function`。返回 `False` 的分支条件为 （`_DUMP_EXCLUDE_PATTERNS`） 且 （`any((fnmatch.fnmatch(func_name, pat) for pat in _DUMP_EXCLUDE_PATTERNS))`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L382)

<a id="rule-dfe4db38cae63"></a> `_should_dump_function`。返回 `False` 的分支条件为 （`_DUMP_INCLUDE_PATTERNS`） 且 （以下条件不成立（`any((fnmatch.fnmatch(func_name, pat) for pat in _DUMP_INCLUDE_PATTERNS))`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L377)

<a id="rule-6c423708b54fe"></a> `_should_use_tma`。返回 `False` 的分支条件为 `dtype` 等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1496)

<a id="rule-4abf1c34205c8"></a> `_should_use_tma`。返回 `False` 的分支条件为 `k % _TMA_COLS_PER_STAGE` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1498)

<a id="rule-491edba490557"></a> `_should_use_tma`。返回 `False` 的分支条件为 `m` 小于 `_TMA_MIN_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1500)

<a id="rule-95beecd6789b2"></a> `_skip_if_unsupported_sm`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L236)

<a id="rule-ed1d0f335ec04"></a> `_tgv_gemm_requirement`。抛出 `ValueError` 的分支条件为 `out_dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L359)

<a id="rule-88fce0881ebd4"></a> `_tinygemm_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `a.dim()` 不等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L406)

<a id="rule-22ea04ddf112b"></a> `_tinygemm_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `b.dim()` 不等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L408)

<a id="rule-62594df3be332"></a> `_tinygemm_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `b.shape[1] % 16` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L417)

<a id="rule-ac85368ef0fa8"></a> `_tinygemm_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `out_dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L404)

<a id="rule-6a85d967352c7"></a> `_tinygemm_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 以下条件不成立（`a.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L410)

<a id="rule-95d1c4ecb52f4"></a> `_tinygemm_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 以下条件不成立（`b.transpose(-2, -1).is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L412)

<a id="rule-6d5731c94dfd4"></a> `_tinygemm_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 （`bias` 对象不同于 `None`） 且 （以下条件不成立（`bias.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L423)

<a id="rule-8b579868fdeea"></a> `_tinygemm_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （以下条件不成立（`out.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L421)

<a id="rule-4cceccdd2e121"></a> `_torch_data_type_to_cudnn_data_type`。抛出 `ValueError` 的分支条件为 `(非（dtype == torch.bfloat16）) and (非（dtype == torch.float16）) and (非（dtype == torch.float32）) and (非（dtype == torch.float8_e4m3fn）) and (非（dtype == torch.float8_e5m2）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3278)

<a id="rule-a854853142e60"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `(extra_sparse_indices is not None) and (非（compressed_kv_cache.dtype == torch.uint8）) and (compressed_kv_cache.dtype != query.dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1104)

<a id="rule-00c57330e2f29"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `(extra_sparse_indices is not None) and (非（compressed_kv_cache.dtype == torch.uint8）) and (非（compressed_kv_cache.dtype != query.dtype）) and (compressed_kv_cache.size(-1) != 512)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1109)

<a id="rule-e3ca9316db1fd"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `(非（query.ndim in (3, 4)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1044)

<a id="rule-f6543062dd353"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `(非（swa_kv_cache.dtype == torch.uint8）) and (swa_kv_cache.dtype != query.dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1069)

<a id="rule-d8342bb0cf6bb"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `(非（swa_kv_cache.dtype == torch.uint8）) and (非（swa_kv_cache.dtype != query.dtype）) and (swa_kv_cache.size(-1) != 512)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1074)

<a id="rule-2737da596e83f"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `bmm2_scale` 不等于 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1040)

<a id="rule-8b5b5fe9eec47"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `extra_sparse_indices is None` 不等于 `extra_sparse_topk_lens is None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1079)

<a id="rule-80a00670ee938"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `head_dim` 不等于 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1050)

<a id="rule-b0c5087c7a233"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `num_heads` 不属于 `(8, 16, 32, 64, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1052)

<a id="rule-df58d2aeb436c"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `query.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1046)

<a id="rule-fff0ab8d446e3"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 `swa_topk_lens` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1057)

<a id="rule-5a992d36f9e6b"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 （`extra_sparse_indices` 对象不同于 `None`） 且 （`compressed_kv_cache.dtype` 等于 `torch.uint8`） 且 （`compressed_kv_cache.size(-1)` 不等于 `584`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1099)

<a id="rule-23b4bee14f300"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 （`extra_sparse_indices` 对象不同于 `None`） 且 （`compressed_kv_cache` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1091)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
