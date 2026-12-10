# PORTABLE · 内核配置如何取值（113）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-40d0f3f823010"></a> `hyperloglog_ref`。分支 `编译分支 _CUDAX___CUCO_HYPERLOGLOG_REF_CUH`。线程布局 `thread_scope` 取 `__impl_type::__thread_scope`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/hyperloglog_ref.cuh#L59)

<a id="rule-0b3c9fe181aa8"></a> `import_baseline`。tile 配置 `(deep_ep, tilelang_ops, do_bench, is_legacy_loaded)` 取 `(None, None, None, False)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_mega_moe.py#L17)

<a id="rule-0e7f9aa22d69b"></a> `initialize`。分支 `len(batch) > 0 and prod(batch) > 1`。几何形状 `reshape_vals` 取 `batch + (rows, cols)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_batched.py#L85)

<a id="rule-08112414fe658"></a> `initialize`。分支 `len(batch) > 0 and prod(batch) > 1`。几何形状 `reshape_vals` 取 `batch + (rows, cols)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_batched.py#L85)

<a id="rule-8e38b679b8bbf"></a> `initialize`。分支 `len(batch) > 0 and prod(batch) > 1`。几何形状 `reshape_vals` 取 `batch + (rows, cols)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_batched.py#L85)

<a id="rule-26be003efb415"></a> `interpret_payloads`。几何形状 `(by_shape, measured)` 取 `({}, [])`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L330)

<a id="rule-c704ca72dc476"></a> `is_close_stats`。数量 `num_different_elements` 取 `num_elements - close_tensor.sum().item()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/flashinfer_benchmark_utils.py#L320)

<a id="rule-d1fbfff8fbbf4"></a> `is_same`。线程数 `THREADS_PER_WARP` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L103)

<a id="rule-5530c706056d1"></a> `kda_decode`。坐标布局 `state_layout_is_kv` 取 `False`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1949)

<a id="rule-86a7b610e7b05"></a> `kda_decode`。分支 `h0_source is None；state_layout == 'vk'`。坐标布局 `state_layout_is_kv` 取 `False`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1956)

<a id="rule-410740d7ac3e9"></a> `kda_decode`。分支 `h0_source is None；非（state_layout == 'vk'）`。坐标布局 `state_layout_is_kv` 取 `True`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1959)

<a id="rule-afd63643220c3"></a> `kda_decode`。分支 `scale is None`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1891)

<a id="rule-0fadd698f6d15"></a> `kda_decode`。分支 `非（h0_source is None）；h0_source.dim() == 4 and h0_source.shape[1] == HV；state_layout == 'kv'`。坐标布局 `state_layout_is_kv` 取 `True`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1969)

<a id="rule-bd497547307dc"></a> `kernel`。warp 配置 `(warp, lane)` 取 `(tidx // 32, tidx % 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L29)

<a id="rule-4eb8059e72164"></a> `kernel`。warp 配置 `(warp, lane)` 取 `(tidx // 32, tidx % 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L29)

<a id="rule-8b265550c6fa7"></a> `kernels`。块配置 `kMaxItersPerBlock` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L342)

<a id="rule-17a030d887585"></a> `kernels`。步幅 `kStride` 取 `kThreadsPerBlock * kItemsPerThread`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L338)

<a id="rule-1c8e0f649fe31"></a> `kernels`。线程布局 `kItemsPerThread` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L337)

<a id="rule-2dcb0dac6cd4b"></a> `kernels`。线程数 `kThreadsPerBlock` 取 `256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L336)

<a id="rule-5fa067731b856"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1989)

<a id="rule-e16960cd97976"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2564)

<a id="rule-6d72ae5cce992"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1987)

<a id="rule-ad4f368f27d52"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2562)

<a id="rule-6b2aa102b06a3"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1988)

<a id="rule-cc320c4f42369"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2563)

<a id="rule-8e45db3909ea1"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileV` 取 `Config::kTileV`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1990)

<a id="rule-b64b8491f2f76"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileV` 取 `Config::kTileV`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2565)

<a id="rule-59a625cf67c45"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kBlockSize` 取 `Config::kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1992)

<a id="rule-aa80cff26a3d5"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kBlockSize` 取 `Config::kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2567)

<a id="rule-02d7273a2cd9e"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kNumBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2118)

<a id="rule-96ed6ed18d69c"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kNumBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2702)

<a id="rule-cca28bdeb920d"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。缩放项 `kScaleBlockSize` 取 `Config::kScaleBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2568)

<a id="rule-f1be25c098ade"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。tile 配置 `kTileTransN` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2292)

<a id="rule-08077855717a6"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。tile 配置 `kTileTransN` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2878)

<a id="rule-52f56061fa33b"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。tile 配置 `kTileTransV` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2291)

<a id="rule-0a0cc72ed2a02"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。tile 配置 `kTileTransV` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2877)

<a id="rule-1bc0f63bee249"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。warp 配置 `kNumTilePerWarp` 取 `32 / kTileTransN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2448)

<a id="rule-a3fee93bd0a33"></a> `kernels`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。warp 配置 `kNumTilePerWarp` 取 `32 / kTileTransN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3039)

<a id="rule-5e00bc6d418de"></a> `la_decode_kernel_big_batch_pretranspose`。tile 配置 `next_v_tiles` 取 `v_tiles + prefetch_count`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L346)

<a id="rule-9772ef04c04bd"></a> `la_decode_kernel_small_batch_pretranspose`。tile 配置 `end_v_tiles` 取 `start_v_tiles + num_v_tiles_per_block`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L171)

<a id="rule-53d49ea734fd0"></a> `la_decode_kernel_small_batch_pretranspose`。tile 配置 `next_v_tiles` 取 `v_tiles + prefetch_count`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L180)

<a id="rule-67d1f451a9135"></a> `la_decode_kernel_small_batch_pretranspose`。tile 配置 `start_v_tiles` 取 `batch_inner * num_v_tiles_per_block`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L143)

<a id="rule-2327adba99d1e"></a> `la_decode_kernel_small_batch_pretranspose`。块配置 `num_v_tiles_per_block` 取 `num_v_tiles // NUM_BLOCKS_PER_STATE`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L105)

<a id="rule-13d49b4cc1c60"></a> `latest_gateway_result`。几何形状 `shape_count` 取 `len(latencies) if isinstance(latencies, dict) else None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/experiment/frontier.py#L240)

<a id="rule-b658899bc89e7"></a> `launch_identity`。块配置 `block` 取 `(_i('launch__block_dim_x'), _i('launch__block_dim_y'), _i('launch__block_dim_z'))`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L760)

<a id="rule-f6356fbe51aea"></a> `legacy_identities`。几何形状 `full_shapes` 取 `tuple((str(value) for value in json.loads(shape_path.read_text()))) if shape_path.is_file() else ()`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/measurement.py#L119)

<a id="rule-06ccefdd2974c"></a> `legacy_identities`。几何形状 `shape_path` 取 `reference / 'shapes.json'`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/measurement.py#L118)

<a id="rule-9cde8260c4d07"></a> `legacy_identities`。分支 `非（request.mode == 'abba'）`。几何形状 `shapes` 取 `tuple(sorted(request.expected_shape_ids)) if request.expected_shape_ids is not None else full_shapes or (None,)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/measurement.py#L141)

<a id="rule-d60e3b03d415b"></a> `linear_attention_decode`。块配置 `k_dim_block` 取 `HEAD_DIM // K_SPLIT_DIM`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L627)

<a id="rule-80c57c2f758ac"></a> `main`。几何形状 `ckv_page_shape` 取 `(page_len, model.ckv_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_append_paged_mla_kv_cache.py#L50)

<a id="rule-a0ee58436e63b"></a> `main`。几何形状 `gemm_shapes` 取 `[('QKV proj', batch, qkv_dim, dim), ('Attn out', batch, dim, dim), ('FFN down', batch, dim, ffn)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_autotuned.py#L427)

<a id="rule-1d8e51240ae8a"></a> `main`。几何形状 `kpe_page_shape` 取 `(page_len, model.kpe_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_append_paged_mla_kv_cache.py#L51)

<a id="rule-afa5c54c461f9"></a> `main`。几何形状 `page_shape` 取 `(2, page_len, model.num_kv_heads, model.head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_append_paged_kv_cache.py#L72)

<a id="rule-5f6c6150dabfe"></a> `main`。几何形状 `shapes` 取 `[(args.M, args.K, args.L), (2048, 2048, 1), (4096, 4096, 1), (8192, 8192, 1), (4096, 4096, 4)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_symmetric.py#L87)

<a id="rule-0c1a7720d16ab"></a> `main`。几何形状 `unique_shapes` 取 `[]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_symmetric.py#L96)

<a id="rule-45d3604e84834"></a> `main`。数据类型 `dtype_bytes` 取 `1 if dtype == torch.float8_e4m3fn else 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/benchmark_attn.py#L545)

<a id="rule-4f8416b0bc6b6"></a> `main`。数据类型 `dtype_gen` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/benchmarks/benchmark_attn.py#L317)

<a id="rule-eb5923965e919"></a> `main`。数据类型 `dtype_gen` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/benchmark_attn.py#L396)

<a id="rule-b58cd9e62d3eb"></a> `main`。数据类型 `dtype_map` 取 `{'float16': torch.float16, 'bfloat16': torch.bfloat16}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_recurrent_kda.py#L357)

<a id="rule-4155603556508"></a> `main`。数据类型 `dtype` 取 `torch.bfloat16 if args.dtype == 'bf16' else torch.float16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mamba_ssd_combined.py#L625)

<a id="rule-90cbeaf8806da"></a> `main`。数据类型 `dtype` 取 `torch.float16 if args.dtype == 'float16' else torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp4_quantize_backend_comparison.py#L741)

<a id="rule-032b18db6311d"></a> `main`。数据类型 `dtype` 取 `torch.float16 if args.dtype == 'float16' else torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp8_quantize_backend_comparison.py#L674)

<a id="rule-78aac568b190f"></a> `main`。数据类型 `dtype` 取 `torch.float16 if args.dtype == 'float16' else torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L750)

<a id="rule-794efbbeef0a7"></a> `main`。数据类型 `dtype` 取 `torch.float16 if args.dtype == 'fp16' else torch.bfloat16`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/autotune/verify_persistent_autotune.py#L315)

<a id="rule-52dbf18984e66"></a> `main`。数据类型 `dtypes` 取 `CUTEDSL_DTYPES if is_cutedsl else (torch.float16, torch.bfloat16)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L1460)

<a id="rule-bda3aa035706f"></a> `main`。数量 `num_iterations` 取 `100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_logging_overhead.py#L243)

<a id="rule-fbf364f065416"></a> `main`。线程数 `threads` 取 `warps_per_block * WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1885)

<a id="rule-d51a5e32d6291"></a> `main`。缩放项 `dispatch_config.round_scales` 取 `0`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L351)

<a id="rule-6bfde5c54eb79"></a> `main`。计数 `local_tensor_recv_count` 取 `None`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L384)

<a id="rule-15ef2ac409261"></a> `main`。分支 `args.low_occupancy`。warp 数 `warps_per_block` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1879)

<a id="rule-ce6c9e468f363"></a> `main`。分支 `args.low_occupancy`。块配置 `num_blocks` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1878)

<a id="rule-cef99a4114284"></a> `main`。分支 `args.test in ('benchmark', 'both')`。块配置 `BLOCK_SIZE_FLA` 取 `32 if K <= 64 else 64`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L1287)

<a id="rule-996801c90f7ba"></a> `main`。分支 `grid_blocks is not None and grid_blocks > 0`。tile 配置 `per_tile_time_ms` 取 `time_ms / grid_blocks`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L702)

<a id="rule-80ce3a1d609d1"></a> `main`。分支 `grid_blocks is not None and grid_blocks > 0`。tile 配置 `per_tile_time_ms` 取 `time_ms / grid_blocks`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L702)

<a id="rule-8d59a0b5ea428"></a> `main`。分支 `非（args.low_occupancy）`。块配置 `num_blocks` 取 `args.blocks if args.blocks > 0 else props.multi_processor_count * args.blocks_per_sm`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1881)

<a id="rule-c8a5e28572233"></a> `make_block_swizzle_stride`。访存 swizzle `swizzle_stride` 取 `swizzle_stride if swizzle_stride >= 256 else 1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/hgemm.py#L206)

<a id="rule-1b9a5ef4e5e7f"></a> `make_dims_and_alignments_triple`。对齐要求 `bit_alignment_required_by_tma` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9507)

<a id="rule-e7e60a692a2dc"></a> `make_dims_and_alignments_triple`。对齐要求 `bit_alignment_required_by_tma` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10876)

<a id="rule-87f899bfdc50d"></a> `make_dims_and_alignments_triple`。对齐要求 `bit_alignment_required_by_tma` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10602)

<a id="rule-69be71fd4d7e5"></a> `make_dims_and_alignments_triple`。对齐要求 `bit_alignment_required_by_tma` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10853)

<a id="rule-5dec1a2bb176a"></a> `make_dims_and_alignments_triple`。对齐要求 `bit_alignment_required_by_tma` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10602)

<a id="rule-b9af6f2e21855"></a> `make_dims_and_alignments_triple`。对齐要求 `bit_alignment_required_by_tma` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10853)

<a id="rule-642e64646abb0"></a> `make_inputs`。块配置 `max_num_blocks` 取 `int(nblocks.sum().item() * 1.2) + num_batch + 8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/attention_decode/bench_attention_decode_fp8.py#L160)

<a id="rule-fbff9e264fe08"></a> `make_inputs`。块配置 `nblocks` 取 `(kv_lens + BLOCK_SIZE - 1) // BLOCK_SIZE`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/attention_decode/bench_attention_decode_fp8.py#L159)

<a id="rule-205d28dae9549"></a> `make_inputs`。分支 `非（quant_name == 'qpertoken_perhead_kvpertensor'）`。缩放项 `scale_rows` 取 `BLOCK_SIZE * 4 // head_dim`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/attention_decode/bench_attention_decode_fp8.py#L181)

<a id="rule-e516d25bfc60c"></a> `make_spec_decode_inputs`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L934)

<a id="rule-37020a82e98f9"></a> `make_tma_2d_desc`。步幅 `gmem_strides` 取 `(cbd.cuuint64_t(gmem_outer_stride * t.element_size()),)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L672)

<a id="rule-abb4ae6432bb3"></a> `make_tma_cd_desc`。坐标布局 `layout_ad_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L750)

<a id="rule-8178f08dcb3d9"></a> `make_tv_layout`。几何形状 `shape` 取 `((threads_per_row, 1), (vec_size, num_vec_blocks))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L694)

<a id="rule-51eb864637b78"></a> `make_tv_layout`。步幅 `stride` 取 `((vec_size, 1), (1, vec_size * threads_per_row))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L698)

<a id="rule-1b7996ad96118"></a> `make_varlen_inputs`。tile 配置 `tile_state` 取 `torch.empty(tile_state_bytes, dtype=torch.uint8, device='cuda') if tile_state_bytes > 0 else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mamba_ssd_combined.py#L145)

<a id="rule-17171b6b3e522"></a> `match_environment`。数量 `dimensions['num_gpus']` 取 `'unsupported' if type(max_gpus) is int and query.num_gpus > max_gpus else 'supported' if type(max_gpus) is int or query.num_gpus == 1 else 'unknown'`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/environment_query.py#L233)

<a id="rule-17e572c5c1623"></a> `measure_bandwidth_ceiling`。数据类型 `torch_dtype_map` 取 `{1: torch.int8, 2: torch.float16, 4: torch.float32, 8: torch.float64}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/measure_bandwidth_ceiling.py#L134)

<a id="rule-948b88617d79f"></a> `measure_memcpy_bw`。数量 `num_elements` 取 `num_bytes // 2`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/bench_bandwidth.py#L37)

<a id="rule-01c1023c432fe"></a> `merge_init_value_scan_op_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L366)

<a id="rule-a2c25aca7e87f"></a> `merge_init_value_scan_op_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L427)

<a id="rule-227e3fa11e85f"></a> `merge_init_value_scan_op_t`。尺寸 `tile_size` 取 `logical_warp_threads * total_warps`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L367)

<a id="rule-501032adda88f"></a> `merge_init_value_scan_op_t`。尺寸 `tile_size` 取 `logical_warp_threads * total_warps`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L428)

<a id="rule-6830db9d5a66d"></a> `merge_init_value_scan_op_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::logical_warp_threads - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L227)

<a id="rule-dc01d0402d735"></a> `merge_init_value_scan_op_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::logical_warp_threads - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L336)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
