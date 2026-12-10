# PORTABLE · 内核配置如何取值（123）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ada2f6cfbe2af"></a> `ssd_combined_fwd`。数据类型 `state_dtype` 取 `initial_states.dtype if initial_states is not None else x.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_chunk_scan_combined.py#L50)

<a id="rule-6b55eb04a7d42"></a> `sum_reduce_example`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/reduce.py#L53)

<a id="rule-e990591111942"></a> `swizzle_sf`。tile 配置 `num_k_tiles` 取 `padded_col // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L104)

<a id="rule-52b9d0940091d"></a> `swizzle_sf`。tile 配置 `num_m_tiles` 取 `padded_row // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L103)

<a id="rule-e59afd2c81deb"></a> `tensorrt_llm`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/noAuxTcKernels.cu#L18)

<a id="rule-9a9016d2bff09"></a> `tensorrt_llm`。所选模式 `QUANT_MODE` 取 `MoeA2ACombineQuantMode::MXFP4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L143)

<a id="rule-46d5b1cbcaca1"></a> `tensorrt_llm`。所选模式 `QUANT_MODE` 取 `MoeA2ACombineQuantMode::MXFP8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L133)

<a id="rule-e5208f8433869"></a> `tensorrt_llm`。所选模式 `QUANT_MODE` 取 `MoeA2ACombineQuantMode::NONE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L128)

<a id="rule-ef1858ca51ab9"></a> `tensorrt_llm`。所选模式 `QUANT_MODE` 取 `MoeA2ACombineQuantMode::NONE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L155)

<a id="rule-c775ec1a6ab58"></a> `tensorrt_llm`。所选模式 `QUANT_MODE` 取 `MoeA2ACombineQuantMode::NVFP4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L138)

<a id="rule-56441ba87da02"></a> `tensorrt_llm`。线程布局 `CVT_ELTS_PER_THREAD` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L76)

<a id="rule-c36d29644bbea"></a> `test`。线程布局 `one_thread_dims` 取 `cuda::make_config(cuda::block_dims<1>(), cuda::grid_dims<1>())`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/common/utility.cuh#L32)

<a id="rule-ec64486bd8f7d"></a> `testAddRmsnormFp4quant`。缩放项 `global_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1513)

<a id="rule-6f3bdee2279a3"></a> `testAddRmsnormFp4quant`。分支 `len(backend_times[backend]) > 0`。缩放项 `num_scale_elements` 取 `num_elements // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1569)

<a id="rule-1ecedce8d2a36"></a> `testAddRmsnormFp4quant`。分支 `num_heads is not None`。几何形状 `input_shape` 取 `(batch_size, num_heads, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1503)

<a id="rule-e4687c91d0506"></a> `testAddRmsnormFp4quant`。分支 `out_dtype == 'nvfp4'`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1474)

<a id="rule-cbcf6f5cbd275"></a> `testAddRmsnormFp4quant`。分支 `非（num_heads is not None）`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1505)

<a id="rule-4130361a53b90"></a> `testAddRmsnormFp4quant`。分支 `非（out_dtype == 'nvfp4'）；out_dtype == 'mxfp4'`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1476)

<a id="rule-059e54f8bd2eb"></a> `testBatchDecodeWithPagedKVCacheWrapper`。几何形状 `kv_cache_shape` 取 `(total_num_pages, 2, num_kv_heads, page_size, head_dim_qk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L473)

<a id="rule-854178f45669a"></a> `testBatchDecodeWithPagedKVCacheWrapper`。缩放项 `(k_scale, v_scale)` 取 `(None, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L622)

<a id="rule-317e5ec757f7a"></a> `testBatchDecodeWithPagedKVCacheWrapper`。分支 `非（is_nvfp4_kv）；kv_dtype in [torch.float8_e4m3fn, torch.float8_e5m2]`。缩放项 `k_scale` 取 `k_data.amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L637)

<a id="rule-267b9024006e6"></a> `testBatchDecodeWithPagedKVCacheWrapper`。分支 `非（is_nvfp4_kv）；kv_dtype in [torch.float8_e4m3fn, torch.float8_e5m2]`。缩放项 `v_scale` 取 `v_data.amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L638)

<a id="rule-c552f8b3f99e6"></a> `testBatchMLAPagedAttentionWrapper`。几何形状 `ckv_cache_shape` 取 `(total_num_pages, page_size, head_dim_ckv)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2431)

<a id="rule-fa97dfc71ccdb"></a> `testBatchMLAPagedAttentionWrapper`。几何形状 `kpe_cache_shape` 取 `(total_num_pages, page_size, head_dim_kpe)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2438)

<a id="rule-01901697d128e"></a> `testBatchMLAPagedAttentionWrapper`。缩放项 `sm_scale` 取 `1.0 / (128 + 64) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2467)

<a id="rule-38c56da8cfad2"></a> `testBatchPrefillWithPagedKVCacheWrapper`。几何形状 `kv_cache_shape` 取 `(total_num_pages, 2, num_kv_heads, page_size, head_dim_qk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1051)

<a id="rule-46b43df1f89b6"></a> `testBatchPrefillWithPagedKVCacheWrapper`。缩放项 `(q_scale, k_scale, v_scale)` 取 `(None, None, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1183)

<a id="rule-188b752684921"></a> `testBatchPrefillWithPagedKVCacheWrapper`。缩放项 `(q_scale_tensor, k_scale_tensor, v_scale_tensor)` 取 `(None, None, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1184)

<a id="rule-1d4303071df4b"></a> `testBatchPrefillWithPagedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['fa2', 'fa3', 'auto', 'trtllm-gen']）；非（backend == 'cudnn'）；backend == 'trtllm-native'`。缩放项 `_k_scale` 取 `k_scale if k_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1330)

<a id="rule-5790a945c548d"></a> `testBatchPrefillWithPagedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['fa2', 'fa3', 'auto', 'trtllm-gen']）；非（backend == 'cudnn'）；backend == 'trtllm-native'`。缩放项 `_q_scale` 取 `q_scale if q_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1329)

<a id="rule-2228fd9aee686"></a> `testBatchPrefillWithPagedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['fa2', 'fa3', 'auto', 'trtllm-gen']）；非（backend == 'cudnn'）；backend == 'trtllm-native'`。缩放项 `_v_scale` 取 `v_scale if v_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1331)

<a id="rule-b97271cabec25"></a> `testBatchPrefillWithPagedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['fa2', 'fa3', 'auto', 'trtllm-gen']）；非（backend == 'cudnn'）；backend == 'trtllm-native'`。缩放项 `bmm1_scale` 取 `_q_scale * _k_scale * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1332)

<a id="rule-1c52361f757e2"></a> `testBatchPrefillWithPagedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['fa2', 'fa3', 'auto', 'trtllm-gen']）；非（backend == 'cudnn'）；非（backend == 'trtllm-native'）；非（backend == 'cudnn-native'）；backend == 'trtllm-fmha-v2'`。缩放项 `_fmha_v2_bmm2_scale` 取 `v_scale if v_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1377)

<a id="rule-fe53447f0ef07"></a> `testBatchPrefillWithPagedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['fa2', 'fa3', 'auto', 'trtllm-gen']）；非（backend == 'cudnn'）；非（backend == 'trtllm-native'）；非（backend == 'cudnn-native'）；backend == 'trtllm-fmha-v2'`。缩放项 `_k_scale` 取 `k_scale if k_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1376)

<a id="rule-c906a33d36376"></a> `testBatchPrefillWithPagedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['fa2', 'fa3', 'auto', 'trtllm-gen']）；非（backend == 'cudnn'）；非（backend == 'trtllm-native'）；非（backend == 'cudnn-native'）；backend == 'trtllm-fmha-v2'`。缩放项 `_q_scale` 取 `q_scale if q_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1375)

<a id="rule-bf7d5caacee4f"></a> `testBatchPrefillWithPagedKVCacheWrapper.to_float8`。缩放项 `scale` 取 `finfo.max / amax * 0.1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1178)

<a id="rule-eb50d31b69c8c"></a> `testBatchPrefillWithRaggedKVCacheWrapper`。坐标布局 `fmha_v2_layout` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1695)

<a id="rule-34d1dc617b456"></a> `testBatchPrefillWithRaggedKVCacheWrapper`。块配置 `block_tables` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1799)

<a id="rule-5a6cef7adcb62"></a> `testBatchPrefillWithRaggedKVCacheWrapper`。数据类型 `out_dtype` 取 `dtype_str_to_torch_dtype(args.out_dtype) if args.out_dtype else q_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1612)

<a id="rule-53b5b60251451"></a> `testBatchPrefillWithRaggedKVCacheWrapper`。缩放项 `(q_scale, k_scale, v_scale)` 取 `(None, None, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1944)

<a id="rule-44032198d33a4"></a> `testBatchPrefillWithRaggedKVCacheWrapper`。分支 `kv_dtype in [torch.float8_e4m3fn, torch.float8_e5m2]`。缩放项 `k_scale` 取 `k.abs().amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1949)

<a id="rule-017ae9c16ed56"></a> `testBatchPrefillWithRaggedKVCacheWrapper`。分支 `kv_dtype in [torch.float8_e4m3fn, torch.float8_e5m2]`。缩放项 `v_scale` 取 `v.abs().amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1950)

<a id="rule-cd5aba5246017"></a> `testBatchPrefillWithRaggedKVCacheWrapper`。分支 `q_dtype in [torch.float8_e4m3fn, torch.float8_e5m2]`。缩放项 `q_scale` 取 `q.abs().amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1946)

<a id="rule-5b121813d1fe3"></a> `testBatchPrefillWithRaggedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['cutlass', 'fa2', 'fa3', 'trtllm-gen']）；backend == 'cute-dsl'`。缩放项 `_k_scale` 取 `k_scale if k_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1999)

<a id="rule-38ad06422c398"></a> `testBatchPrefillWithRaggedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['cutlass', 'fa2', 'fa3', 'trtllm-gen']）；backend == 'cute-dsl'`。缩放项 `_q_scale` 取 `q_scale if q_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1998)

<a id="rule-cfc8cb6245a9c"></a> `testBatchPrefillWithRaggedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['cutlass', 'fa2', 'fa3', 'trtllm-gen']）；backend == 'cute-dsl'`。缩放项 `_v_scale` 取 `v_scale if v_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2000)

<a id="rule-1949be2756471"></a> `testBatchPrefillWithRaggedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['cutlass', 'fa2', 'fa3', 'trtllm-gen']）；非（backend == 'cute-dsl'）；非（backend == 'cudnn'）；非（backend == 'cudnn-native'）；backend == 'trtllm-native'`。缩放项 `_k_scale` 取 `k_scale if k_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2050)

<a id="rule-237bb7b43995c"></a> `testBatchPrefillWithRaggedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['cutlass', 'fa2', 'fa3', 'trtllm-gen']）；非（backend == 'cute-dsl'）；非（backend == 'cudnn'）；非（backend == 'cudnn-native'）；backend == 'trtllm-native'`。缩放项 `_q_scale` 取 `q_scale if q_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2049)

<a id="rule-72b7debb9fe86"></a> `testBatchPrefillWithRaggedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['cutlass', 'fa2', 'fa3', 'trtllm-gen']）；非（backend == 'cute-dsl'）；非（backend == 'cudnn'）；非（backend == 'cudnn-native'）；backend == 'trtllm-native'`。缩放项 `_v_scale` 取 `v_scale if v_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2051)

<a id="rule-ff786541650cb"></a> `testBatchPrefillWithRaggedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['cutlass', 'fa2', 'fa3', 'trtllm-gen']）；非（backend == 'cute-dsl'）；非（backend == 'cudnn'）；非（backend == 'cudnn-native'）；非（backend == 'trtllm-native'）；backend == 'trtllm-fmha-v2'`。缩放项 `_fmha_v2_bmm2_scale` 取 `v_scale if v_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2075)

<a id="rule-b0c4cf5d017b3"></a> `testBatchPrefillWithRaggedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['cutlass', 'fa2', 'fa3', 'trtllm-gen']）；非（backend == 'cute-dsl'）；非（backend == 'cudnn'）；非（backend == 'cudnn-native'）；非（backend == 'trtllm-native'）；backend == 'trtllm-fmha-v2'`。缩放项 `_k_scale` 取 `k_scale if k_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2074)

<a id="rule-36b6aae19e51f"></a> `testBatchPrefillWithRaggedKVCacheWrapper.run_backend_wrapper`。分支 `非（backend in ['cutlass', 'fa2', 'fa3', 'trtllm-gen']）；非（backend == 'cute-dsl'）；非（backend == 'cudnn'）；非（backend == 'cudnn-native'）；非（backend == 'trtllm-native'）；backend == 'trtllm-fmha-v2'`。缩放项 `_q_scale` 取 `q_scale if q_scale is not None else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2073)

<a id="rule-de7009dd8d846"></a> `testBgmvMoe`。步幅 `lora_stride_a` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L2803)

<a id="rule-ea51c1ec2ad99"></a> `testBgmvMoe`。步幅 `lora_stride_b` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L2808)

<a id="rule-689f9de72d5ac"></a> `testChunkGatedDeltaRule`。缩放项 `scale` 取 `head_size ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gdn.py#L885)

<a id="rule-f5d1f1a4ac5a8"></a> `testCutlassFusedMoe`。分支 `args.output_path is not None`。坐标布局 `cur_res['weight_layout']` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1219)

<a id="rule-50ed964ac2205"></a> `testCutlassFusedMoe`。分支 `args.output_path is not None`。缩放项 `cur_res['use_routing_scales_on_input']` 取 `False`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1220)

<a id="rule-3e51b540367df"></a> `testCutlassFusedMoe`。分支 `非（variant == 'base'）；variant == 'fp8'`。缩放项 `quant_scales` 取 `[(w1_scales * hidden_states_scale_scalar).float().squeeze(), one_const, w2_scales.squeeze().float(), hidden_states_scale_scalar]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1014)

<a id="rule-62bcea48b3a62"></a> `testCutlassFusedMoe`。分支 `非（variant == 'base'）；非（variant == 'fp8'）；variant == 'nvfp4'`。块配置 `quant_blocksize` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1064)

<a id="rule-270601c9f7164"></a> `testCutlassFusedMoe`。分支 `非（variant == 'base'）；非（variant == 'fp8'）；variant == 'nvfp4'`。缩放项 `quant_scales` 取 `[a1_gs, w1_blockscale.view(torch.int32), 1.0 / (a1_gs * w1_gs), a2_gs, w2_blockscale.view(torch.int32), 1.0 / (a2_gs * w2_gs)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1103)

<a id="rule-a72db62e0cab8"></a> `testFusedAddRmsnorm`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L408)

<a id="rule-eac5ee23429f8"></a> `testFusedAddRmsnormQuant`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1085)

<a id="rule-7d864d764ab3c"></a> `testFusedRmsnormSilu`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1649)

<a id="rule-01caf84e327ee"></a> `testGemmFp8NtGroupwise`。几何形状 `a_tile_shape` 取 `(1, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L306)

<a id="rule-4e5d3df09c4c2"></a> `testGemmFp8NtGroupwise`。几何形状 `b_tile_shape` 取 `(tile_size, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L307)

<a id="rule-8bb9e689f3fd5"></a> `testGemmFp8NtGroupwise`。分支 `scale_major_mode == 'K'`。几何形状 `a_scale_shape` 取 `(m, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L300)

<a id="rule-6bfc363b34ef2"></a> `testGemmFp8NtGroupwise`。分支 `scale_major_mode == 'K'`。几何形状 `b_scale_shape` 取 `(n // tile_size, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L301)

<a id="rule-78165c3c7d921"></a> `testGemmFp8NtGroupwise`。分支 `非（scale_major_mode == 'K'）`。几何形状 `a_scale_shape` 取 `(k // tile_size, m)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L303)

<a id="rule-c4d36e84793ef"></a> `testGemmFp8NtGroupwise`。分支 `非（scale_major_mode == 'K'）`。几何形状 `b_scale_shape` 取 `(k // tile_size, n // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L304)

<a id="rule-c387606ea3908"></a> `testGemmaFusedAddRmsnorm`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L711)

<a id="rule-193442d6980ed"></a> `testGemmaRmsnorm`。分支 `num_heads is not None`。几何形状 `input_shape` 取 `(batch_size, num_heads, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L567)

<a id="rule-b6a9a3dc297d6"></a> `testGemmaRmsnorm`。分支 `非（num_heads is not None）`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L569)

<a id="rule-9fc5944c1bee8"></a> `testGroupGemmFp8NtGroupwise`。几何形状 `a_tile_shape` 取 `(1, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L481)

<a id="rule-05c21a3ed844e"></a> `testGroupGemmFp8NtGroupwise`。几何形状 `b_tile_shape` 取 `(1, tile_size, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L482)

<a id="rule-fc8952ae4405a"></a> `testGroupGemmFp8NtGroupwise`。分支 `scale_major_mode == 'K'`。几何形状 `a_scale_shape` 取 `(group_size * m, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L475)

<a id="rule-59ff285261064"></a> `testGroupGemmFp8NtGroupwise`。分支 `scale_major_mode == 'K'`。几何形状 `b_scale_shape` 取 `(group_size, n // tile_size, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L476)

<a id="rule-f2f93dd6d8621"></a> `testGroupGemmFp8NtGroupwise`。分支 `非（scale_major_mode == 'K'）`。几何形状 `a_scale_shape` 取 `(k // tile_size, m * group_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L478)

<a id="rule-4d0d0ee6bb6ff"></a> `testGroupGemmFp8NtGroupwise`。分支 `非（scale_major_mode == 'K'）`。几何形状 `b_scale_shape` 取 `(group_size, k // tile_size, n // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L479)

<a id="rule-7dd767b81dce7"></a> `testMmFp4`。坐标布局 `a_sf_layout` 取 `flashinfer.SfLayout.layout_128x4 if use_128x4_sf_layout else flashinfer.SfLayout.layout_8x4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L1106)

<a id="rule-3b6f2472d6fee"></a> `testMmFp4`。块配置 `block_size` 取 `16 if use_nvfp4 else 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L1151)

<a id="rule-79e96c2bf0235"></a> `testMxfp4Quantize`。几何形状 `input_shape` 取 `(m, k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L451)

<a id="rule-8d3a5ff6809bf"></a> `testMxfp4Quantize`。分支 `len(backend_times[backend]) > 0`。数量 `num_elements` 取 `m * k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L543)

<a id="rule-f3eac660ffded"></a> `testMxfp4Quantize`。分支 `len(backend_times[backend]) > 0`。缩放项 `num_scale_factors` 取 `num_elements // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L545)

<a id="rule-7cef03e89ab2a"></a> `testMxfp8Quantize`。几何形状 `input_shape` 取 `(m, k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L257)

<a id="rule-2c8e7d1e8c6d9"></a> `testMxfp8Quantize`。分支 `len(backend_times[backend]) > 0`。数量 `num_elements` 取 `m * k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L361)

<a id="rule-98a7045b933f5"></a> `testMxfp8Quantize`。分支 `len(backend_times[backend]) > 0`。缩放项 `num_scale_factors` 取 `num_elements // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L362)

<a id="rule-3a71257980431"></a> `testNvfp4BatchedQuantize`。几何形状 `input_shape` 取 `(batch_size, m, k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L879)

<a id="rule-b652055356111"></a> `testNvfp4BatchedQuantize`。分支 `len(backend_times[backend]) > 0`。数量 `num_elements` 取 `batch_size * m * k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L941)

<a id="rule-251b6932750f8"></a> `testNvfp4BatchedQuantize`。分支 `len(backend_times[backend]) > 0`。缩放项 `num_scale_factors` 取 `num_elements // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L942)

<a id="rule-081d34b8e629e"></a> `testNvfp4BatchedQuantize`。分支 `len(tested_backends) > 0；run_refcheck`。几何形状 `expected_shape` 取 `(batch_size, m, k // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L927)

<a id="rule-4c3fd24160565"></a> `testNvfp4Quantize`。几何形状 `input_shape` 取 `(m, k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L655)

<a id="rule-f0cb8d46da68e"></a> `testNvfp4Quantize`。坐标布局 `sf_layout_map` 取 `{'128x4': SfLayout.layout_128x4, '8x4': SfLayout.layout_8x4, 'linear': SfLayout.layout_linear}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L627)

<a id="rule-f81c1a82bedcb"></a> `testNvfp4Quantize`。分支 `len(backend_times[backend]) > 0`。数量 `num_elements` 取 `m * k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L769)

<a id="rule-38d8512f5c897"></a> `testNvfp4Quantize`。分支 `len(backend_times[backend]) > 0`。缩放项 `num_scale_factors` 取 `num_elements // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L770)

<a id="rule-396fcfeadf63d"></a> `testNvfp4Quantize`。分支 `len(tested_backends) > 0；run_refcheck`。几何形状 `expected_shape` 取 `(m, k // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L739)

<a id="rule-25fe84366fdf0"></a> `testNvfp4Quantize`。分支 `len(tested_backends) > 0；run_refcheck；非（per_token_activation）`。缩放项 `per_token_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L725)

<a id="rule-e7fee43469cfd"></a> `testRmsnorm`。分支 `num_heads is not None`。几何形状 `input_shape` 取 `(batch_size, num_heads, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L258)

<a id="rule-8ebe599ff9c55"></a> `testRmsnorm`。分支 `非（num_heads is not None）`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L260)

<a id="rule-1bee6a041463f"></a> `testRmsnormFp4quant`。缩放项 `global_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1321)

<a id="rule-789c88fb02d91"></a> `testRmsnormFp4quant`。分支 `len(backend_times[backend]) > 0`。缩放项 `num_scale_elements` 取 `num_elements // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1381)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
