# PORTABLE · 内核配置如何取值（104）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2ac8a1287b1c0"></a> `build_fi_trace_fn.fi_trace`。分支 `dtype.startswith('from_input:')`。数据类型 `dtype` 取 `_dtype_str(t.dtype) if t is not None else 'unknown'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fi_trace.py#L193)

<a id="rule-946bd97e60bff"></a> `build_fi_trace_fn.fi_trace`。分支 `inp.is_scalar`。数据类型 `dtype` 取 `_dtype_str(val.dtype) if isinstance(val, torch.Tensor) else 'float32'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fi_trace.py#L169)

<a id="rule-fbb0cb87124e4"></a> `build_inputs`。tile 配置 `tiles` 取 `(seqlens + 63) // 64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_cp_async.py#L32)

<a id="rule-92533114ed974"></a> `build_summary`。MMA 组织 `summary` 取 `{'projects': {}}`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L110)

<a id="rule-ca86419c14e26"></a> `calc_shape_mnk_sm100_grouped_gemm`。几何形状 `cta_shape_k` 取 `max_k_bits // GetDataTypeBits(dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L749)

<a id="rule-4ebc7862d5014"></a> `calc_shape_mnk_sm100_grouped_gemm`。分支 `dtype == DataType.e4m3 and cta_shape_mn[1] == 8`。几何形状 `cta_shape_k` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L751)

<a id="rule-04f9bd5eae250"></a> `calculate_fp4_global_scale`。分支 `非（tensor_amax == 0.0）`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L97)

<a id="rule-32d14b5a231ec"></a> `calculate_smem_usage_per_stage`。分支 `operation_kind == OperationKind.Gemm`。屏障 `stage_barrier_bytes` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L60)

<a id="rule-f1b6c610ef16c"></a> `calculate_smem_usage_per_stage`。分支 `operation_kind == OperationKind.Gemm`。屏障 `stage_barrier_bytes` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L62)

<a id="rule-6e1c097b3f838"></a> `calculate_smem_usage_per_stage`。分支 `operation_kind == OperationKind.Gemm`。屏障 `stage_barrier_bytes` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L62)

<a id="rule-cf123e58a7ad8"></a> `canonicalization_`。分支 `isinstance(shapes, tuple)`。几何形状 `c_shapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L305)

<a id="rule-b2069c0f35716"></a> `canonicalization_`。分支 `isinstance(shapes, tuple)`。几何形状 `c_shapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L305)

<a id="rule-381f7f02fca8e"></a> `canonicalization_`。分支 `isinstance(shapes, tuple)`。几何形状 `c_shapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L305)

<a id="rule-0732cad1b7244"></a> `canonicalization_`。分支 `isinstance(shapes, tuple)`。步幅 `c_strides` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L306)

<a id="rule-9ea347e105de3"></a> `canonicalization_`。分支 `isinstance(shapes, tuple)`。步幅 `c_strides` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L306)

<a id="rule-ef7b7c21dc01a"></a> `canonicalization_`。分支 `isinstance(shapes, tuple)`。步幅 `c_strides` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L306)

<a id="rule-b8fc3e8ad3a30"></a> `cast_from_fp4`。几何形状 `new_shape` 取 `c.shape[:-2] + (c.shape[-2] * c.shape[-1],)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L46)

<a id="rule-de26a97900b80"></a> `cg`。cluster 配置 `NumBlocksPerCluster` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L45)

<a id="rule-f7a335c98b455"></a> `cg`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L68)

<a id="rule-5dd74d751980b"></a> `cg`。warp 大小 `kLOG2_WARP_SIZE` 取 `5U`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L602)

<a id="rule-3a3b30940a693"></a> `cg`。warp 大小 `kWARP_SIZE` 取 `32U`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L601)

<a id="rule-3df786ccd5f87"></a> `cg`。warp 数 `WarpSize` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L44)

<a id="rule-fa2446dbdaf52"></a> `cg`。warp 数 `WarpSize` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernelTopK.cuh#L33)

<a id="rule-4ca8fd7548849"></a> `cg`。线程布局 `NumEltsPerOffsetTilePerThread` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L47)

<a id="rule-9f98314bcb3da"></a> `cg`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/group_memcpy_async.h#L22)

<a id="rule-18490d7f8ac06"></a> `cg`。分支 `编译分支 TRTLLM_MOETOPKFUNCS_CUH_H`。warp 大小 `kWARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/moeTopKFuncs.cuh#L32)

<a id="rule-dabce2cf079e1"></a> `check_determinism`。缩放项 `(scale, init_state, lower_bound)` 取 `(inputs['scale'], inputs['init_state'], inputs['lower_bound'])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L109)

<a id="rule-f84225fe99c02"></a> `check_determinism`。缩放项 `(scale, init_state, lower_bound)` 取 `(inputs['scale'], inputs['init_state'], inputs['lower_bound'])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fwd_bwd_e2e.py#L171)

<a id="rule-53be32a2b56a4"></a> `checkpointing_ssu`。数据类型 `_quantized_state_dtypes` 取 `(torch.int8, torch.float8_e4m3fn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L325)

<a id="rule-a2956c101432a"></a> `checkpointing_ssu`。数据类型 `weight_dtype` 取 `D.dtype if D is not None else dt_bias.dtype if dt_bias is not None else dt.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L451)

<a id="rule-c6aef2db919bf"></a> `chunk_delta_rule_pre_scan`。tile 配置 `num_v_tiles` 取 `(V + BV - 1) // BV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L1101)

<a id="rule-a6d9e1809f5c7"></a> `chunk_gated_delta_rule`。缩放项 `_scale` 取 `scale if scale is not None and scale != 0.0 else 1.0 / math.sqrt(head_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_prefill.py#L300)

<a id="rule-65448db579320"></a> `chunk_gated_delta_rule`。分支 `checkpoint_every_n_tokens > 0`。几何形状 `expected_shape` 取 `(state_checkpoints.size(0), num_sab_heads, head_size, head_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_prefill.py#L278)

<a id="rule-3ab646e804e69"></a> `chunk_kda`。分支 `scale is None`。缩放项 `scale` 取 `k.shape[-1] ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk.py#L396)

<a id="rule-75f831f5038d3"></a> `cluster_reduce_multirow`。分支 `warp_idx == 0`。warp 数 `num_warps` 取 `rows_per_block * warps_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L513)

<a id="rule-c417fbf3147a4"></a> `compare_a`。块配置 `block_size` 取 `64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/benchmark/bench_flash_mla.py#L468)

<a id="rule-3e42801b498ea"></a> `compare_ab`。块配置 `block_size` 取 `64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/benchmark/bench_flash_mla.py#L430)

<a id="rule-fa82d07c95dd1"></a> `compute_bandwidth_tb_per_sec`。数据类型 `input_dtype_bytes` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp4_quantize_backend_comparison.py#L279)

<a id="rule-ef455962d606b"></a> `compute_bandwidth_tb_per_sec`。数据类型 `input_dtype_bytes` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp8_quantize_backend_comparison.py#L219)

<a id="rule-0ae6ae7eff68f"></a> `compute_bandwidth_tb_per_sec`。数据类型 `input_dtype_bytes` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L310)

<a id="rule-b23db5c7db866"></a> `compute_bandwidth_tb_per_sec`。数量 `num_elements` 取 `m * k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp4_quantize_backend_comparison.py#L281)

<a id="rule-bebcad36139b1"></a> `compute_bandwidth_tb_per_sec`。数量 `num_elements` 取 `m * k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp8_quantize_backend_comparison.py#L221)

<a id="rule-470ac7a80bfaf"></a> `compute_bandwidth_tb_per_sec`。数量 `num_elements` 取 `m * k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L312)

<a id="rule-b6cff60934c97"></a> `compute_bandwidth_tb_per_sec`。缩放项 `num_scale_factors` 取 `num_elements // NVFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L313)

<a id="rule-d15a2c11ef1bc"></a> `compute_bandwidth_tb_per_sec`。缩放项 `num_scale_factors` 取 `num_elements // SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp4_quantize_backend_comparison.py#L282)

<a id="rule-7788cb6719c42"></a> `compute_bandwidth_tb_per_sec`。缩放项 `num_scale_factors` 取 `num_elements // SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp8_quantize_backend_comparison.py#L222)

<a id="rule-bbd0c14894d40"></a> `compute_element_size`。数据类型 `dtype_sizes` 取 `{'fp64': 8, 'float64': 8, 'fp32': 4, 'float32': 4, 'tf32': 4, 'fp16': 2, 'float16': 2, 'bf16': 2, 'bfloat16': 2, 'fp8': 1, 'float8': 1, 'int8': 1}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/measure_bandwidth_ceiling.py#L47)

<a id="rule-6b80462ad5eec"></a> `compute_optimal_vec_size`。线程数 `threads_needed` 取 `H // vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L663)

<a id="rule-44b031ab5788f"></a> `compute_theoretical_ceiling`。分支 `arithmetic_intensity >= ridge_point`。tile 配置 `tile_time_min_s` 取 `tile_flops / (peak_tflops * 1000000000000.0)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L375)

<a id="rule-cfa403f43b183"></a> `compute_theoretical_ceiling`。分支 `arithmetic_intensity >= ridge_point`。tile 配置 `tile_time_min_s` 取 `tile_flops / (peak_tflops * 1000000000000.0)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L375)

<a id="rule-be8ae9df42a77"></a> `compute_theoretical_ceiling`。分支 `非（arithmetic_intensity >= ridge_point）`。tile 配置 `tile_time_min_s` 取 `tile_bytes / (bandwidth_ceiling_tb_s * 1000000000000.0)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L378)

<a id="rule-0165da8fc9531"></a> `compute_theoretical_ceiling`。分支 `非（arithmetic_intensity >= ridge_point）`。tile 配置 `tile_time_min_s` 取 `tile_bytes / (bandwidth_ceiling_tb_s * 1000000000000.0)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L378)

<a id="rule-7b49332afadc6"></a> `compute_threads_per_row`。线程数 `threads_needed` 取 `(H + vec_size - 1) // vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L672)

<a id="rule-ef1bd463c4226"></a> `compute_threads_per_row`。线程数 `threads` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L674)

<a id="rule-754f5906ec79f"></a> `compute_with_experts`。分支 `非（activation_type == ActivationType.SwigluStep）；alpha is not None and limit is not None and (beta is not None)`。缩放项 `x1_scaled` 取 `x1 * torch.sigmoid(alpha * x1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L352)

<a id="rule-1d95af15e3ba7"></a> `construct_backend_td`。cluster 配置 `cluster_shape` 取 `td.cluster_shape if hasattr(td, 'cluster_shape') else [1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/datatypes.py#L319)

<a id="rule-cba251e876dc3"></a> `construct_backend_td`。cluster 配置 `cluster_shape` 取 `td.cluster_shape if hasattr(td, 'cluster_shape') else [1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/datatypes.py#L319)

<a id="rule-6d2a478155862"></a> `construct_backend_td`。cluster 配置 `cluster_shape` 取 `td.cluster_shape if hasattr(td, 'cluster_shape') else [1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/datatypes.py#L319)

<a id="rule-4e9266b56f94f"></a> `convert_swizzled_to_linear`。tile 配置 `k_tiles` 取 `(k + f - 1) // f`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L78)

<a id="rule-5a62f79488f15"></a> `convert_swizzled_to_linear`。tile 配置 `m_tiles` 取 `(m + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L76)

<a id="rule-2a0dd7d79e04f"></a> `count_down`。线程布局 `threadcount` 取 `N`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/latch.pass.cpp#L23)

<a id="rule-732a9ad3e5eb9"></a> `create_3d_rotary_embeddings_neox`。线程布局 `numElemsPerThread` 取 `head_dim // 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_qk_rmsnorm_rope.py#L145)

<a id="rule-e76f981dba531"></a> `create_dlpack_capsule`。几何形状 `ShapeArrayType` 取 `c_int64 * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/dlpack_utils.py#L153)

<a id="rule-73480f052bcad"></a> `create_green_ctx_streams`。流配置 `streams` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/green_ctx.py#L106)

<a id="rule-5531206ad3c96"></a> `create_kv_cache`。缩放项 `k_global_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L150)

<a id="rule-3f6919f3ad9f1"></a> `create_kv_cache`。缩放项 `v_global_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L151)

<a id="rule-214af96865c49"></a> `create_mixer_cls`。缩放项 `attn_scale_power` 取 `0.5 if not getattr(config, 'mup_scale_qk_dot_by_d', False) else 1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L65)

<a id="rule-8102fe4d188e2"></a> `create_mixer_cls`。缩放项 `softmax_scale` 取 `1.0 if not config.scale_attn_weights else head_dim ** (-attn_scale_power)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L66)

<a id="rule-23c30bd9cb5b0"></a> `create_nvfp4_kv`。几何形状 `sf_shape` 取 `(*shape[:-1], shape[-1] // 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L473)

<a id="rule-fc3c2b52a914b"></a> `create_output`。数据类型 `out_dtype` 取 `DTYPE_MAP[o_dtype] if create_out_dtype else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L421)

<a id="rule-7e3b2e1717b3e"></a> `create_output`。缩放项 `o_sf_scale` 取 `300 if o_dtype == 'nvfp4' else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L390)

<a id="rule-f3ab76c488999"></a> `create_output`。分支 `create_out_tensor；o_dtype == 'nvfp4'`。几何形状 `fp4_out_scale_shape` 取 `(round_up(q.shape[0] + extra_size, 128), round_up(q.shape[1] * q.shape[2] // o_sf_vec_size, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L401)

<a id="rule-fcde8f446d04b"></a> `create_output`。分支 `create_out_tensor；o_dtype == 'nvfp4'`。几何形状 `fp4_out_shape` 取 `q.shape[:-1] + (ceil_div(q.shape[-1], 2),)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L397)

<a id="rule-4d4757f0790bd"></a> `create_output`。分支 `o_dtype == 'fp8'`。缩放项 `o_scale` 取 `torch.rand(1).item() * 0.5 + 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L387)

<a id="rule-dcebe1dd0dd07"></a> `create_output`。分支 `o_dtype == 'fp8'`。缩放项 `o_scale` 取 `torch.rand(1).item() * 0.5 + 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L316)

<a id="rule-75df54e96f074"></a> `create_output`。分支 `非（o_dtype == 'fp8'）`。缩放项 `o_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L389)

<a id="rule-2883a11591256"></a> `create_output`。分支 `非（o_dtype == 'fp8'）`。缩放项 `o_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L319)

<a id="rule-1dd32506f09a1"></a> `create_query_tensor`。分支 `非（q_dtype == 'fp8'）`。缩放项 `q_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L146)

<a id="rule-426a53070bd82"></a> `create_query_tensor`。分支 `非（q_dtype == 'fp8'）`。缩放项 `q_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L86)

<a id="rule-68c917d1efa70"></a> `create_test_inputs`。步幅 `contiguous_batch_stride` 取 `nheads * dim * dstate`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/utils.py#L104)

<a id="rule-ec99b26765aed"></a> `create_test_inputs`。分支 `state_dtype == torch.int16`。缩放项 `state_scale` 取 `1.0 / encode_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/utils.py#L136)

<a id="rule-b482b25388492"></a> `create_test_inputs`。分支 `非（state_dtype == torch.int16）`。缩放项 `state_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/utils.py#L150)

<a id="rule-fb461f6c6d4f2"></a> `create_trtllm_moe_test_data`。分支 `moe_kernel_type == 'fp8_block_scale'`。数据类型 `routing_dtype` 取 `torch.float32 if routing_method_type == 2 else torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L384)

<a id="rule-9753b5aba7075"></a> `create_trtllm_moe_test_data`。分支 `非（moe_kernel_type == 'fp8_block_scale'）；moe_kernel_type == 'fp8_per_tensor'`。数据类型 `routing_dtype` 取 `torch.bfloat16 if routing_method_type == 3 else torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L392)

<a id="rule-5c44c625c3265"></a> `create_trtllm_moe_test_data`。分支 `非（moe_kernel_type == 'fp8_block_scale'）；非（moe_kernel_type == 'fp8_per_tensor'）；moe_kernel_type == 'fp4_block_scale'`。数据类型 `routing_dtype` 取 `torch.float32 if routing_method_type == 2 else torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L398)

<a id="rule-d741bfa633b36"></a> `cub_api_example_t`。线程数 `threads_in_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_launch_wrapper.cu#L37)

<a id="rule-14406df192924"></a> `cub_api_example_t::cudaError_t invoke`。块配置 `blocks_in_grid` 取 `(num_items + threads_in_block - 1) / threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_launch_wrapper.cu#L72)

<a id="rule-87ab86e844079"></a> `cudax`。数量 `numElements` 取 `50000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/async_buffer_add.cu#L32)

<a id="rule-13fd3c70a62af"></a> `cudnn_batch_prefill_with_kv_cache`。分支 `out is None`。几何形状 `out_shape` 取 `(num_tokens, h_qo, d_vo)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L713)

<a id="rule-c81fc57a7a96c"></a> `custom_reduce_example`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/reduce.py#L24)

<a id="rule-4560a5f55f693"></a> `cutlass`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cutlass.h#L106)

<a id="rule-1a29e0f743fa7"></a> `cutlass`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cutlass.h#L98)

<a id="rule-eef0d74fc0623"></a> `cutlass`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/cutlass.h#L102)

<a id="rule-c3531669b15e9"></a> `cutlass`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cutlass.h#L102)

<a id="rule-4a216d5c25469"></a> `cutlass`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cutlass.h#L97)

<a id="rule-140c70299e0f2"></a> `cutlass`。对齐要求 `MinWorkspaceAlignment` 取 `16`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/workspace.h#L60)

<a id="rule-1502ec5c0db57"></a> `cutlass`。对齐要求 `MinWorkspaceAlignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/workspace.h#L51)

<a id="rule-cc67b61e06b35"></a> `cutlass`。对齐要求 `MinWorkspaceAlignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/workspace.h#L51)

<a id="rule-5b0792d54b171"></a> `cutlass`。对齐要求 `MinWorkspaceAlignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/workspace.h#L51)

<a id="rule-ad1199c564f2f"></a> `cutlass`。对齐要求 `MinWorkspaceAlignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/workspace.h#L51)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
