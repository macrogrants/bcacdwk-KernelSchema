# PORTABLE · 内核配置如何取值（16）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-68ef79236d066"></a> `catch2_test_block_load_to_shared`。尺寸 `tile_size` 取 `ItemsPerThread * ThreadsInBlock`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L164)

<a id="rule-65c6bd2d5b107"></a> `catch2_test_nvrtc`。尺寸 `tile_size` 取 `threads_in_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L311)

<a id="rule-87a9f72cbe324"></a> `test_cross_entropy`。尺寸 `torch._dynamo.config.accumulated_cache_size_limit` 取 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L10)

<a id="rule-a37c0ef2b4760"></a> `test_linear`。尺寸 `torch._dynamo.config.accumulated_cache_size_limit` 取 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L39)

<a id="rule-4cdbabc875344"></a> `test_rmsnorm`。尺寸 `torch._dynamo.config.accumulated_cache_size_limit` 取 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L20)

<a id="rule-23fa3313ef5f9"></a> `test_rotary`。尺寸 `torch._dynamo.config.accumulated_cache_size_limit` 取 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L10)

<a id="rule-eadcdb0721973"></a> `test_softmax`。尺寸 `torch._dynamo.config.accumulated_cache_size_limit` 取 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax.py#L12)

<a id="rule-4c579ebd21813"></a> `test_topk`。尺寸 `torch._dynamo.config.accumulated_cache_size_limit` 取 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_topk.py#L10)

<a id="rule-fdd975efd16ca"></a> `test_hadamard`。尺寸 `torch._dynamo.config.accumulated_cache_size_limit` 取 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/transform/test_hadamard.py#L14)

<a id="rule-5d46863527bea"></a> `trtllm_ar`。屏障 `BarrierFlagCount` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_ar.py#L549)

<a id="rule-0e1f0bd0fdc49"></a> `utils`。所选模式 `NON_GATED_ACTIVATION_SUPPORTED_QUANT_MODES` 取 `[QuantMode.FP4_NVFP4_NVFP4, QuantMode.FP8_BLOCK_SCALE_MXFP8, QuantMode.FP8_PER_TENSOR, QuantMode.BF16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/utils.py#L89)

<a id="rule-80c1670993965"></a> `__init__`。所选模式 `_DIT_LN_MODE_GATE_RESIDUAL_GAMMA_BETA` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L792)

<a id="rule-a8005c2b3b8fa"></a> `flashinfer_jax_tvm_ffi`。数据类型 `(DTYPE, HEAD_DIM)` 取 `('float16', 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/tutorials/jax_tvm_ffi/flashinfer_jax_tvm_ffi.py#L799)

<a id="rule-0a582a544a1f2"></a> `test_fp4_kv_quantization`。数据类型 `DTYPES` 取 `[torch.bfloat16, torch.float16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L76)

<a id="rule-9584eed76a17f"></a> `test_ffpa_bwd`。数据类型 `DTYPES` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L26)

<a id="rule-c0b5399cf512b"></a> `test_ffpa_compile`。数据类型 `DTYPES` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L42)

<a id="rule-1d4c65a4202b9"></a> `test_ffpa_fwd`。数据类型 `DTYPES` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L24)

<a id="rule-b61a2d660c05f"></a> `test_fp4_quantize`。数据类型 `DTYPES` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L49)

<a id="rule-cbaeab87c589c"></a> `test_fp4_quantize_padding`。数据类型 `DTYPES` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L18)

<a id="rule-ed048550d7625"></a> `test_group_gemm`。数据类型 `DTYPES` 取 `[torch.float16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L28)

<a id="rule-012d5979bdebc"></a> `flashinfer_jax_tvm_ffi`。数据类型 `DTYPE_CPP` 取 `{'float16': 'half', 'bfloat16': 'nv_bfloat16', 'float32': 'float'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/tutorials/jax_tvm_ffi/flashinfer_jax_tvm_ffi.py#L727)

<a id="rule-7bc60b2099405"></a> `test_binary_search`。数据类型 `DTYPE_LIST` 取 `[np.int32, np.int64, np.uint32, np.uint64, np.float32, np.float64]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_binary_search.py#L10)

<a id="rule-76db3396f9ab8"></a> `test_segmented_sort`。数据类型 `DTYPE_LIST` 取 `[np.uint8, np.int16, np.uint32, np.int64, np.float16, np.float32, np.float64]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_sort.py#L14)

<a id="rule-f5742448214e9"></a> `test_histogram`。数据类型 `DTYPE_LIST` 取 `[np.uint8, np.uint16, np.uint32, np.uint64, np.int8, np.int16, np.int32, np.int64, np.float16, np.float32, np.float64]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_histogram.py#L15)

<a id="rule-a163920bb7910"></a> `test_merge_sort`。数据类型 `DTYPE_LIST` 取 `[np.uint8, np.uint16, np.uint32, np.uint64, np.int8, np.int16, np.int32, np.int64, np.float16, np.float32, np.float64]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_merge_sort.py#L19)

<a id="rule-d4520c54f65c5"></a> `test_radix_sort`。数据类型 `DTYPE_LIST` 取 `[np.uint8, np.uint16, np.uint32, np.uint64, np.int8, np.int16, np.int32, np.int64, np.float16, np.float32, np.float64]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_radix_sort.py#L26)

<a id="rule-7153a9d028032"></a> `test_select`。数据类型 `DTYPE_LIST` 取 `[np.uint8, np.uint16, np.uint32, np.uint64, np.int8, np.int16, np.int32, np.int64, np.float16, np.float32, np.float64]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_select.py#L13)

<a id="rule-59554b8cce472"></a> `test_three_way_partition`。数据类型 `DTYPE_LIST` 取 `[np.uint8, np.uint16, np.uint32, np.uint64, np.int8, np.int16, np.int32, np.int64, np.float16, np.float32, np.float64]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_three_way_partition.py#L12)

<a id="rule-ffd9dee7cafc0"></a> `test_unique_by_key`。数据类型 `DTYPE_LIST` 取 `[np.uint8, np.uint16, np.uint32, np.uint64, np.int8, np.int16, np.int32, np.int64, np.float16, np.float32, np.float64]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_unique_by_key.py#L19)

<a id="rule-33b3e668a0be4"></a> `benchmark_cross_entropy`。数据类型 `DTYPE_MAP` 取 `{'bfloat16': cutlass.BFloat16, 'float16': cutlass.Float16, 'float32': cutlass.Float32}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_cross_entropy.py#L31)

<a id="rule-d199df8b919d4"></a> `benchmark_softmax`。数据类型 `DTYPE_MAP` 取 `{'bfloat16': cutlass.BFloat16, 'float16': cutlass.Float16, 'float32': cutlass.Float32}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_softmax.py#L38)

<a id="rule-390dc14e0ab4b"></a> `benchmark_hadamard`。数据类型 `DTYPE_MAP` 取 `{'bfloat16': torch.bfloat16, 'float16': torch.float16, 'float32': torch.float32}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_hadamard.py#L31)

<a id="rule-4c6af16651d21"></a> `benchmark_layernorm`。数据类型 `DTYPE_MAP` 取 `{'bfloat16': torch.bfloat16, 'float16': torch.float16, 'float32': torch.float32}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_layernorm.py#L27)

<a id="rule-b38aa900f6746"></a> `benchmark_rmsnorm`。数据类型 `DTYPE_MAP` 取 `{'bfloat16': torch.bfloat16, 'float16': torch.float16, 'float32': torch.float32}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_rmsnorm.py#L39)

<a id="rule-ed766adcc03d7"></a> `benchmark_topk`。数据类型 `DTYPE_MAP` 取 `{'bfloat16': torch.bfloat16, 'float16': torch.float16, 'float32': torch.float32}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_topk.py#L23)

<a id="rule-07b315d2d1a9b"></a> `generate_kernels`。数据类型 `DTYPE_MAP` 取 `{'fp16': 'cutlass::half_t', 'bf16': 'cutlass::bfloat16_t'}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/generate_kernels.py#L7)

<a id="rule-247ecc662ed9d"></a> `test_trtllm_gen_attention_decode`。数据类型 `DTYPE_MAP` 取 `{'fp16': torch.float16, 'bf16': torch.bfloat16, 'fp8': torch.float8_e4m3fn, 'nvfp4': 'nvfp4'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L19)

<a id="rule-1d43c289d4808"></a> `test_xqa_batch_decode`。数据类型 `DTYPE_MAP` 取 `{'fp16': torch.float16, 'bf16': torch.bfloat16, 'fp8': torch.float8_e4m3fn}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L13)

<a id="rule-3d00192ed654c"></a> `_bench`。数据类型 `DTYPE_ORDER` 取 `['fp16', 'bf16']`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L85)

<a id="rule-6d628c529b679"></a> `flashinfer_jax_tvm_ffi`。数据类型 `DTYPE_SAFE` 取 `{'float16': 'f16', 'bfloat16': 'bf16', 'float32': 'f32'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/tutorials/jax_tvm_ffi/flashinfer_jax_tvm_ffi.py#L728)

<a id="rule-9669d917e50e4"></a> `trtllm_gen_fused_moe_utils`。数据类型 `RENORMALIZE_ROUTING_LOGITS_DTYPES` 取 `[pytest.param(torch.bfloat16, id='BF16_logits')]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L3139)

<a id="rule-fae79a2d248ef"></a> `bench_checkpointing_ssu`。数据类型 `_PHILOX_STATE_DTYPES` 取 `(torch.float16, torch.int8, torch.float8_e4m3fn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L110)

<a id="rule-525b4f8ad1a20"></a> `test_checkpointing_ssu`。数据类型 `_QUANT_MAX_BY_DTYPE` 取 `{torch.int8: 127.0, torch.int16: 32767.0, torch.float8_e4m3fn: 448.0}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2894)

<a id="rule-9a7e606d63028"></a> `utils`。数据类型 `_TORCH_DTYPE_TO_STR_MAP` 取 `{torch.float16: 'float16', torch.bfloat16: 'bfloat16', torch.float32: 'float32', torch.float8_e4m3fn: 'float8_e4m3fn'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L711)

<a id="rule-b93259750168d"></a> `gemm_base`。数据类型 `_TORCH_TO_CUTLASS_DTYPE_ATTR` 取 `{torch.bfloat16: 'BFloat16', torch.float16: 'Float16'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L119)

<a id="rule-19f3743379d7d"></a> `nvshmem_allreduce`。数据类型 `_TORCH_TO_NVSHMEM_DTYPE` 取 `{torch.float16: 'half', torch.bfloat16: 'bfloat16', torch.float32: 'float'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/nvshmem_allreduce.py#L29)

<a id="rule-d1291d2281d00"></a> `selective_state_update`。数据类型 `_dtype_map` 取 `{torch.float16: 'half', torch.bfloat16: 'nv_bfloat16', torch.float32: 'float', torch.int16: 'int16_t', torch.int32: 'int32_t', torch.int64: 'int64_t'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/mamba/selective_state_update.py#L29)

<a id="rule-9fefd207e7089"></a> `bench_ssu_sweep_mtp`。数据类型 `_dtype_name_to_torch` 取 `{'bf16': torch.bfloat16, 'f16': torch.float16, 'f32': torch.float32}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_ssu_sweep_mtp.py#L339)

<a id="rule-453e96cb8f2d7"></a> `bench_ssu_sweep_sol`。数据类型 `_dtype_name_to_torch` 取 `{'bf16': torch.bfloat16, 'f16': torch.float16, 'f32': torch.float32}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_ssu_sweep_sol.py#L451)

<a id="rule-3253e201730aa"></a> `selective_state_update`。数据类型 `_filename_safe_dtype_map` 取 `{torch.float16: 'f16', torch.bfloat16: 'bf16', torch.float32: 'f32', torch.int16: 'i16', torch.int32: 'i32', torch.int64: 'i64'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/mamba/selective_state_update.py#L39)

<a id="rule-8460f70b69ead"></a> `utils`。数据类型 `dtype2OutputType` 取 `{'int8': 'int8_t', 'fp16': 'fp16_t', 'fp16_fp32': 'fp16_t', 'bf16': 'bf16_t', 'e4m3': 'e4m3_t', 'e4m3_fp32': 'e4m3_t', 'e4m3_fp16': 'e4m3_t'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L47)

<a id="rule-e6939989253ff"></a> `utils`。数据类型 `dtype2bytes` 取 `{'int8': 1, 'fp16': 2, 'fp16_fp32': 2, 'bf16': 2, 'e4m3': 1, 'e4m3_fp32': 1, 'e4m3_fp16': 1}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L57)

<a id="rule-218b33103d720"></a> `uniformity.pass`。数量 `num_samples` 取 `10000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/uniformity.pass.cpp#L78)

<a id="rule-adef281a5faac"></a> `catch2_test_functional_placeholders_logical`。数量 `num_samples` 取 `10000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_functional_placeholders_logical.cu#L8)

<a id="rule-529ba4ac93f82"></a> `histogram_even_basic`。数量 `num_samples` 取 `10`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/histogram/histogram_even_basic.py#L16)

<a id="rule-0dc69ef0fe270"></a> `bench_warp_reduce`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/benchmarks/coop/bench_warp_reduce.py#L20)

<a id="rule-77ec6bfe1b554"></a> `reduce`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/reduce.py#L15)

<a id="rule-36ab919c8c896"></a> `scan`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L15)

<a id="rule-77512d3c5e458"></a> `reduce`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/warp/reduce.py#L15)

<a id="rule-0bdfeae4083c3"></a> `test_block_exchange`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L28)

<a id="rule-b83590bf284c3"></a> `test_block_load`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load.py#L15)

<a id="rule-8d8005154d7ef"></a> `test_block_load_store_api`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load_store_api.py#L14)

<a id="rule-d8169c4198826"></a> `test_block_merge_sort`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L16)

<a id="rule-5fbf9b0301d32"></a> `test_block_merge_sort_api`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort_api.py#L12)

<a id="rule-58b1ccfd8552b"></a> `test_block_radix_sort`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L15)

<a id="rule-51a5f7c6aaba1"></a> `test_block_radix_sort_api`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort_api.py#L12)

<a id="rule-34795300eb0b0"></a> `test_block_reduce`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L22)

<a id="rule-b968b1bd72cec"></a> `test_block_reduce_api`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce_api.py#L12)

<a id="rule-f771d10f67061"></a> `test_block_scan`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L43)

<a id="rule-d6353257d7e38"></a> `test_block_scan_api`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan_api.py#L12)

<a id="rule-3e75b114290d1"></a> `test_block_store`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_store.py#L15)

<a id="rule-1802530b3a475"></a> `test_warp_merge_sort`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L12)

<a id="rule-0f35f94b7fb5a"></a> `test_warp_reduce`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_reduce.py#L13)

<a id="rule-622bd10052192"></a> `test_warp_reduce_api`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_reduce_api.py#L12)

<a id="rule-efda2b4238148"></a> `test_warp_scan`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_scan.py#L13)

<a id="rule-2879a94d212d2"></a> `test_warp_scan_api`。数量 `numba.config.CUDA_LOW_OCCUPANCY_WARNINGS` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_scan_api.py#L12)

<a id="rule-61ced32755be5"></a> `global_memory_coalescing`。步幅 `DEFAULT_FAR_STRIDE_BYTES` 取 `4 * 1024 * 1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L302)

<a id="rule-b30f6d36cef1f"></a> `global_memory_coalescing`。步幅 `DEFAULT_PAGE_STRIDE_BYTES` 取 `4 * 1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L304)

<a id="rule-10bcd2a05353b"></a> `global_memory_coalescing`。步幅 `DEFAULT_REGION_STRIDE_BYTES` 取 `4 * 1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L303)

<a id="rule-257e8dae501d7"></a> `ncu_utils`。步幅 `INSTRUCTION_STRIDE` 取 `16`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L460)

<a id="rule-31d62f97236b0"></a> `test_stem_qkpertoken_perhead_vperhead`。步幅 `STEM_STRIDE` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L32)

<a id="rule-8b5ed6eddf1af"></a> `test_stem_qpertoken_perhead_kvpertensor`。步幅 `STEM_STRIDE` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L28)

<a id="rule-ce936796bfe68"></a> `mat_transpose`。步幅 `STRIDE` 取 `WARP_SIZE_S / 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L153)

<a id="rule-e7a8c9f2a77b6"></a> `mat_transpose`。步幅 `STRIDE` 取 `WARP_SIZE_S / 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L193)

<a id="rule-f5f3f3c512321"></a> `mat_transpose`。步幅 `STRIDE` 取 `WARP_SIZE_S / 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L233)

<a id="rule-4de1ad349add3"></a> `mat_transpose`。步幅 `STRIDE` 取 `WARP_SIZE_S / 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L274)

<a id="rule-18ffe446b8686"></a> `cutlass_library`。步幅 `StrideSupportNames` 取 `{StrideSupport.Strided: '', StrideSupport.Unity: 'unity_stride', StrideSupport.Fixed: 'fixed_stride'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L1204)

<a id="rule-5a77939f0fc3f"></a> `library`。步幅 `StrideSupportNames` 取 `{StrideSupport.Strided: '', StrideSupport.Unity: 'unity_stride', StrideSupport.Fixed: 'fixed_stride'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L1057)

<a id="rule-c012be5901407"></a> `library`。步幅 `StrideSupportNames` 取 `{StrideSupport.Strided: '', StrideSupport.Unity: 'unity_stride', StrideSupport.Fixed: 'fixed_stride'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1313)

<a id="rule-09c5becd8b641"></a> `library`。步幅 `StrideSupportNames` 取 `{StrideSupport.Strided: '', StrideSupport.Unity: 'unity_stride', StrideSupport.Fixed: 'fixed_stride'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1398)

<a id="rule-e4b3001e96b83"></a> `library`。步幅 `StrideSupportNames` 取 `{StrideSupport.Strided: '', StrideSupport.Unity: 'unity_stride', StrideSupport.Fixed: 'fixed_stride'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1398)

<a id="rule-39947347d4f39"></a> `library`。步幅 `StrideSupportNames` 取 `{StrideSupport.Strided: '', StrideSupport.Unity: 'unity_stride', StrideSupport.Fixed: 'fixed_stride'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1422)

<a id="rule-82434be1c6ca3"></a> `test_decode_pretranspose_noncontiguous_pool`。步幅 `_BF16_TIGHT_SLOT_STRIDE` 取 `32 * 128 * 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L320)

<a id="rule-f830a6ff61bb5"></a> `test_norm`。步幅 `_INT64_STRIDE` 取 `2 ** 31`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L360)

<a id="rule-45caf45cea08b"></a> `test_decode_pretranspose_noncontiguous_pool`。步幅 `_PADDED_SLOT_STRIDE` 取 `540672`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L145)

<a id="rule-74bdbec30f5a1"></a> `test_norm`。步幅 `_STRIDE_BUF_BYTES` 取 `(_INT64_STRIDE + 128) * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L361)

<a id="rule-4eda9235da21b"></a> `dlpack_to_mdspan`。步幅 `__is_layout_stride` 取 `::cuda::std::is_same_v<_LayoutPolicy, ::cuda::std::layout_stride>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L147)

<a id="rule-aa1f054361ae3"></a> `make_tma_descriptor`。步幅 `__max_allowed_stride_bytes` 取 `int64_t{1} << 40`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__tma/make_tma_descriptor.h#L410)

<a id="rule-1f77110c015c3"></a> `cp_async_shared_global`。步幅 `__stride` 取 `__group_size * __copy_size`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/cp_async_shared_global.h#L135)

<a id="rule-442d123c72568"></a> `fp4Op`。步幅 `columnGroupStride` 取 `kColumnGroup0Size * kRowGroup1Size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp4Op.cpp#L118)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
