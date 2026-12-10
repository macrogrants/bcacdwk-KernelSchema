# PORTABLE · 内核配置如何取值（20）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ffd2032aaa64c"></a> `base`。缩放项 `A_SCALE_VALUE` 取 `0.01`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/backends/base.py#L174)

<a id="rule-fd0d8e3919346"></a> `test_trtllm_gen_sparse_mla_dsv4`。缩放项 `KV_RANDOM_SCALE` 取 `0.05`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_sparse_mla_dsv4.py#L33)

<a id="rule-bd13bf9e3c8ac"></a> `fp4_kv_dequantization`。缩放项 `K_scales` 取 `K / NVFP4_BLOCK_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_dequantization.cu#L71)

<a id="rule-b2417e63f1d54"></a> `test_trtllm_gen_sparse_mla_dsv4`。缩放项 `QUERY_RANDOM_SCALE` 取 `0.05`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_sparse_mla_dsv4.py#L32)

<a id="rule-f409860ad71a3"></a> `test_trtllm_allreduce_fusion`。缩放项 `SCALE_FACTOR_RANGE` 取 `(-1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L24)

<a id="rule-8faa462978edd"></a> `test_trtllm_moe_allreduce_fusion`。缩放项 `SCALE_FACTOR_RANGE` 取 `(-1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L22)

<a id="rule-e4f710fb82792"></a> `test_trtllm_moe_allreduce_fusion_finalize`。缩放项 `SCALE_FACTOR_RANGE` 取 `(-1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion_finalize.py#L22)

<a id="rule-1c96ecf9a9ad0"></a> `test_trtllm_gen_sparse_mla_dsv4`。缩放项 `SINK_RANDOM_SCALE` 取 `0.05`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_sparse_mla_dsv4.py#L34)

<a id="rule-af485ba4ac7ec"></a> `gemma3_flashinfer_jax`。缩放项 `SM_SCALE` 取 `1.0 / math.sqrt(HEAD_DIM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/tutorials/jax_tvm_ffi/gemma3_flashinfer_jax.py#L301)

<a id="rule-29b4f46b4d9c3"></a> `test_modular_fmha_prefill`。缩放项 `SM_SCALE` 取 `1.0 / math.sqrt(HEAD_DIM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L204)

<a id="rule-402371d7a6bc5"></a> `core`。缩放项 `_CUDNN_MOE_BLOCK_SCALE_MIN_VERSION` 取 `92100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cudnn/core.py#L49)

<a id="rule-94262146254bb"></a> `__init__`。缩放项 `_DIT_LN_MODE_GATE_RESIDUAL_SCALE_SHIFT` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L794)

<a id="rule-5a8e4ce319e31"></a> `__init__`。缩放项 `_DIT_LN_MODE_RESIDUAL_SCALE_SHIFT` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L793)

<a id="rule-915c1b94cb19e"></a> `base`。缩放项 `_sglang_scaled_fp8_quant` 取 `None`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/backends/base.py#L74)

<a id="rule-b886583f809f2"></a> `fp4_kv_dequantization`。缩放项 `scale_idx_0` 取 `col / NVFP4_BLOCK_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_dequantization.cu#L98)

<a id="rule-972ea92ffb1bf"></a> `fp4_kv_dequantization`。缩放项 `scale_idx_1` 取 `(col + 2) / NVFP4_BLOCK_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_dequantization.cu#L99)

<a id="rule-6c3a2ab1b2341"></a> `example`。缩放项 `scale_val` 取 `1.0 / 448.0 / 6.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/example.py#L651)

<a id="rule-cae889381f5bd"></a> `query_wiki`。计数 `CROSS_ARCH_RANK_DISCOUNT` 取 `0.6`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/query_wiki.py#L169)

<a id="rule-a52828c92dd7f"></a> `recurrent_kda`。计数 `_VTILE_SPEC_D128_MAXRREGCOUNT` 取 `72`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1610)

<a id="rule-fef79f67d37bf"></a> `hgemm_mma_stage_tn_swizzle_x4`。访存 swizzle `BLOCK_SWIZZLE` 取 `true`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L697)

<a id="rule-6556c071c1149"></a> `hgemm_mma_stage_tn_swizzle_x4`。访存 swizzle `WARP_SWIZZLE` 取 `true`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L698)

<a id="rule-696e6d3901104"></a> `hgemm_mma_stage_tn_cute`。访存 swizzle `thread_block_swizzle_stride` 取 `2048`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L422)

<a id="rule-02a08c535a5ae"></a> `pytorch_benchmark_rmsnorm`。分支 `__name__ == '__main__'`。几何形状 `shape` 取 `(batch_size, sequence_length, hidden_features)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/pytorch_benchmark_rmsnorm.py#L382)

<a id="rule-0a819be42fe1d"></a> `pytorch_benchmark_rmsnorm_backward`。分支 `__name__ == '__main__'`。几何形状 `shape` 取 `(batch_size, sequence_length, hidden_features)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/pytorch_benchmark_rmsnorm_backward.py#L548)

<a id="rule-8c2b06c23e46e"></a> `bench_mixed_attention`。分支 `__name__ == '__main__'`。块配置 `page_block_size` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mixed_attention.py#L303)

<a id="rule-903c25c8105e6"></a> `pytorch_benchmark_rmsnorm`。分支 `__name__ == '__main__'`。数量 `num_benchmark_iterations` 取 `50`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/pytorch_benchmark_rmsnorm.py#L353)

<a id="rule-2ebc54606ee79"></a> `pytorch_benchmark_rmsnorm_backward`。分支 `__name__ == '__main__'`。数量 `num_benchmark_iterations` 取 `50`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/pytorch_benchmark_rmsnorm_backward.py#L518)

<a id="rule-350ca962f0dd4"></a> `pytorch_benchmark_rmsnorm`。分支 `__name__ == '__main__'`。数量 `num_warmup_iterations` 取 `20`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/pytorch_benchmark_rmsnorm.py#L354)

<a id="rule-adbda01c38f99"></a> `pytorch_benchmark_rmsnorm_backward`。分支 `__name__ == '__main__'`。数量 `num_warmup_iterations` 取 `20`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/pytorch_benchmark_rmsnorm_backward.py#L519)

<a id="rule-197492b278101"></a> `bench_flash_mla`。分支 `__name__ == '__main__'`。类型 `benchmark_type` 取 `'all' if args.all else f'{args.baseline}_vs_{args.target}' if args.compare else args.target`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/benchmark/bench_flash_mla.py#L506)

<a id="rule-8ce68d3641b2a"></a> `gemm`。分支 `args.element_c != 'int8'；args.bias；args.layout_c == 'RowMajor'`。尺寸 `tensor_c_size` 取 `args.batch * problem_size.n()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/gemm.py#L268)

<a id="rule-57bf7e4813bf6"></a> `gemm`。分支 `args.element_c != 'int8'；args.bias；args.layout_c == 'RowMajor'`。尺寸 `tensor_c_size` 取 `args.batch * problem_size.n()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/gemm.py#L268)

<a id="rule-9bf3b5dc8056b"></a> `gemm`。分支 `args.element_c != 'int8'；args.bias；args.layout_c == 'RowMajor'`。尺寸 `tensor_c_size` 取 `args.batch * problem_size.n()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/gemm.py#L268)

<a id="rule-4d25fa9f35a11"></a> `gemm`。分支 `args.element_c != 'int8'；args.bias；非（args.layout_c == 'RowMajor'）；args.layout_c == 'ColumnMajor'`。尺寸 `tensor_c_size` 取 `args.batch * problem_size.m()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/gemm.py#L270)

<a id="rule-9f3a5aa8fefd3"></a> `gemm`。分支 `args.element_c != 'int8'；args.bias；非（args.layout_c == 'RowMajor'）；args.layout_c == 'ColumnMajor'`。尺寸 `tensor_c_size` 取 `args.batch * problem_size.m()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/gemm.py#L270)

<a id="rule-0b853b45418c8"></a> `gemm`。分支 `args.element_c != 'int8'；args.bias；非（args.layout_c == 'RowMajor'）；args.layout_c == 'ColumnMajor'`。尺寸 `tensor_c_size` 取 `args.batch * problem_size.m()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/gemm.py#L270)

<a id="rule-95ca8e24b7404"></a> `gemm`。分支 `args.element_c != 'int8'；非（args.bias）`。尺寸 `tensor_c_size` 取 `args.batch * problem_size.m() * problem_size.n()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/gemm.py#L274)

<a id="rule-0df8b2091fe88"></a> `gemm`。分支 `args.element_c != 'int8'；非（args.bias）`。尺寸 `tensor_c_size` 取 `args.batch * problem_size.m() * problem_size.n()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/gemm.py#L274)

<a id="rule-77c6bd42d2faf"></a> `gemm`。分支 `args.element_c != 'int8'；非（args.bias）`。尺寸 `tensor_c_size` 取 `args.batch * problem_size.m() * problem_size.n()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/gemm.py#L274)

<a id="rule-1d28db72034f9"></a> `conv2d`。分支 `cc == 70`。几何形状 `instruction_shape` 取 `[8, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/conv2d.py#L93)

<a id="rule-61ed870687e58"></a> `conv2d`。分支 `cc == 70`。几何形状 `instruction_shape` 取 `[8, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/conv2d.py#L93)

<a id="rule-c85627ff88e7a"></a> `gemm`。分支 `cc == 70`。几何形状 `instruction_shape` 取 `[8, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L88)

<a id="rule-fdcc2353c04b8"></a> `gemm`。分支 `cc == 70`。几何形状 `instruction_shape` 取 `[8, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L88)

<a id="rule-8b9de5e15ea0f"></a> `gemm_grouped`。分支 `cc == 70`。几何形状 `instruction_shape` 取 `[8, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm_grouped.py#L81)

<a id="rule-f44fa69bc264e"></a> `gemm_grouped`。分支 `cc == 70`。几何形状 `instruction_shape` 取 `[8, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm_grouped.py#L81)

<a id="rule-c6bc54fcaccbc"></a> `conv2d`。分支 `非（cc == 70）；cc == 75`。几何形状 `instruction_shape` 取 `[16, 8, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/conv2d.py#L95)

<a id="rule-c07c6fb81a63c"></a> `conv2d`。分支 `非（cc == 70）；cc == 75`。几何形状 `instruction_shape` 取 `[16, 8, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/conv2d.py#L95)

<a id="rule-10ffe9a197582"></a> `gemm`。分支 `非（cc == 70）；cc == 75`。几何形状 `instruction_shape` 取 `[16, 8, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L90)

<a id="rule-3b051b894afdf"></a> `gemm`。分支 `非（cc == 70）；cc == 75`。几何形状 `instruction_shape` 取 `[16, 8, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L90)

<a id="rule-417096195e86a"></a> `gemm_grouped`。分支 `非（cc == 70）；cc == 75`。几何形状 `instruction_shape` 取 `[16, 8, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm_grouped.py#L83)

<a id="rule-d40235a04bb86"></a> `gemm_grouped`。分支 `非（cc == 70）；cc == 75`。几何形状 `instruction_shape` 取 `[16, 8, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm_grouped.py#L83)

<a id="rule-ca37e9416a2cb"></a> `conv2d`。分支 `非（cc == 70）；非（cc == 75）`。几何形状 `instruction_shape` 取 `[16, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/conv2d.py#L99)

<a id="rule-a3dbd1d08eb41"></a> `conv2d`。分支 `非（cc == 70）；非（cc == 75）`。几何形状 `instruction_shape` 取 `[16, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/conv2d.py#L99)

<a id="rule-00f9618e11eae"></a> `gemm`。分支 `非（cc == 70）；非（cc == 75）`。几何形状 `instruction_shape` 取 `[16, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L94)

<a id="rule-6d546cf10d997"></a> `gemm`。分支 `非（cc == 70）；非（cc == 75）`。几何形状 `instruction_shape` 取 `[16, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L94)

<a id="rule-585253ab24c7b"></a> `gemm_grouped`。分支 `非（cc == 70）；非（cc == 75）`。几何形状 `instruction_shape` 取 `[16, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm_grouped.py#L87)

<a id="rule-f936e4c047a4b"></a> `gemm_grouped`。分支 `非（cc == 70）；非（cc == 75）`。几何形状 `instruction_shape` 取 `[16, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm_grouped.py#L87)

<a id="rule-2d1e1f87bd5f4"></a> `setup`。分支 `非（not SKIP_CUDA_BUILD and (not IS_ROCM)）；not SKIP_CUDA_BUILD and IS_ROCM；ROCM_BACKEND == 'ck'；ck_tile_float_to_bfloat16_default is None`。tile 配置 `ck_tile_float_to_bfloat16_default` 取 `'0' if has_gfx11_target else '3'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L507)

<a id="rule-e3c9e01a96f20"></a> `setup`。分支 `非（not SKIP_CUDA_BUILD and (not IS_ROCM)）；not SKIP_CUDA_BUILD and IS_ROCM；ROCM_BACKEND == 'ck'；ck_tile_float_to_bfloat16_default is None`。tile 配置 `ck_tile_float_to_bfloat16_default` 取 `'0' if has_gfx11_target else '3'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L498)

<a id="rule-a0348958bc1fd"></a> `::384, 1) __global__ static void`。参与组或分组 `MathWarpGroupCountPersistent` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L206)

<a id="rule-94121e382be91"></a> `::384, 1) __global__ static void`。参与组或分组 `MathWarpGroupCountPersistent` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L206)

<a id="rule-00c3c9e2a23f7"></a> `::384, 1) __global__ static void`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L205)

<a id="rule-b831d2ab32b44"></a> `::384, 1) __global__ static void`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L205)

<a id="rule-4255e451d65ea"></a> `::384, 1) __global__ static void`。分支 `条件分支 (warp_group_idx == 0)，前项的 else 分支，条件分支 (warp_group_idx == 1)`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L178)

<a id="rule-d8b8af2919b1e"></a> `::384, 1) __global__ static void`。分支 `条件分支 (warp_group_idx == 0)，前项的 else 分支，条件分支 (warp_group_idx == 1)`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L178)

<a id="rule-a0943d76dcef1"></a> `::AgentReduceByKeyPolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce_by_key.cuh#L73)

<a id="rule-b1ee12c50fcfe"></a> `::AgentReduceByKeyPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce_by_key.cuh#L70)

<a id="rule-21ce720991fd0"></a> `::AgentRlePolicy`。warp 配置 `STORE_WARP_TIME_SLICING` 取 `StoreWarpTimeSlicing`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L89)

<a id="rule-57bd8780724b6"></a> `::AgentRlePolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L84)

<a id="rule-e3c3a276f5109"></a> `::AgentRlePolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L81)

<a id="rule-d4838dd627144"></a> `::AgentScanByKeyPolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L58)

<a id="rule-837f5080dbfd6"></a> `::AgentScanByKeyPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L57)

<a id="rule-022e7b0b76e8b"></a> `::AgentSelectIfPolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_select_if.cuh#L81)

<a id="rule-390ca584426ef"></a> `::AgentSelectIfPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_select_if.cuh#L78)

<a id="rule-16adf681fe823"></a> `::AgentThreeWayPartitionPolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L49)

<a id="rule-30d590973c50e"></a> `::AgentThreeWayPartitionPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L48)

<a id="rule-bce0c1945831c"></a> `::AgentUniqueByKeyPolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L50)

<a id="rule-8070960ced5c5"></a> `::AgentUniqueByKeyPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L49)

<a id="rule-3d22339beaee7"></a> `::AirTopPRenormRadixKernel`。分支 `条件分支 (__syncthreads_or(isLastBlock))`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L345)

<a id="rule-21ae25ded64d8"></a> `::AirTopPRenormRadixKernel`。分支 `条件分支 (__syncthreads_or(isLastBlock))`。计数 `WARP_COUNT` 取 `NUM_BUCKETS / WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L346)

<a id="rule-d52fcd61d9f51"></a> `::BatchDecodeWithPagedKVCacheDispatched`。分支 `编译分支 FLASHINFER_DECODE_CUH_`。尺寸 `tile_size_per_bdx` 取 `GROUP_SIZE == 1 ? (sizeof(DTypeKV) == 1 ? 2U : 4U) : 1U`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L762)

<a id="rule-60510a454254c"></a> `::BatchDecodeWithPagedKVCacheDispatched`。分支 `编译分支 FLASHINFER_DECODE_CUH_`。线程数 `num_threads` 取 `std::max(128U, bdx * bdy)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L760)

<a id="rule-53cf0ac9e78fc"></a> `::BatchDecodeWithPagedKVCacheDispatchedMLA`。分支 `编译分支 FLASHINFER_DECODE_CUH_`。块配置 `qo_heads_per_block` 取 `bdy * tile_size_qo_heads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L1115)

<a id="rule-8a518df7c9fb1"></a> `::BatchDecodeWithPagedKVCacheDispatchedMLA`。分支 `编译分支 FLASHINFER_DECODE_CUH_`。尺寸 `tile_size_qo_heads` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L1114)

<a id="rule-87c4b6a476074"></a> `::BatchDecodeWithPagedKVCacheDispatchedMLA`。分支 `编译分支 FLASHINFER_DECODE_CUH_`。线程数 `num_threads` 取 `std::max(128U, bdx * bdy)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L1116)

<a id="rule-502b7992d9843"></a> `::BatchDecodeWithPagedKVCacheKernelMLA`。分支 `编译分支 FLASHINFER_DECODE_CUH_`。tile 配置 `compute_qk_tile` 取 `bdy`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L941)

<a id="rule-0b5f2deebc24e"></a> `::BatchDecodeWithPagedKVCacheWorkEstimationDispatched`。分支 `编译分支 FLASHINFER_ATTENTION_SCHEDULER_CUH_`。尺寸 `tile_size_per_bdx` 取 `GROUP_SIZE == 1 ? (sizeof(DTypeKV) == 1 ? 2U : 4U) : 1U`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L165)

<a id="rule-e253dfa8a1996"></a> `::BatchDecodeWithPagedKVCacheWorkEstimationDispatched`。分支 `编译分支 FLASHINFER_ATTENTION_SCHEDULER_CUH_`。线程数 `num_threads` 取 `std::max(128U, bdx * bdy)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L163)

<a id="rule-dc305aed8ebec"></a> `::BatchDecodeWithPagedKVCacheWorkEstimationDispatchedMLA`。分支 `编译分支 FLASHINFER_ATTENTION_SCHEDULER_CUH_`。块配置 `qo_heads_per_block` 取 `bdy * tile_size_qo_heads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L229)

<a id="rule-875e239b04ef5"></a> `::BatchDecodeWithPagedKVCacheWorkEstimationDispatchedMLA`。分支 `编译分支 FLASHINFER_ATTENTION_SCHEDULER_CUH_`。尺寸 `tile_size_qo_heads` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L228)

<a id="rule-99d685895f70e"></a> `::BatchDecodeWithPagedKVCacheWorkEstimationDispatchedMLA`。分支 `编译分支 FLASHINFER_ATTENTION_SCHEDULER_CUH_`。线程数 `num_threads` 取 `std::max(128U, bdx * bdy)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L230)

<a id="rule-51934f9ee7cbb"></a> `::BatchMLAPagedAttentionKernel`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `KTraits::NUM_MMA_D_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L870)

<a id="rule-83d6f15ef223c"></a> `::BatchMLAPagedAttentionKernel`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L869)

<a id="rule-3bd8d058d0702"></a> `::BatchMLAPagedAttentionKernel`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L872)

<a id="rule-cdccf7e250d45"></a> `::BatchMLAPagedAttentionKernel`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。tile 配置 `CTA_TILE_Q` 取 `KTraits::CTA_TILE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L871)

<a id="rule-f83749f6691c0"></a> `::BatchMLAPagedAttentionKernel`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。流水级数 `NUM_STAGES` 取 `KTraits::NUM_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L873)

<a id="rule-a1bbbb8100487"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_`。MMA 组织 `NUM_MMA_D_QK` 取 `HEAD_DIM_QK / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L203)

<a id="rule-08867ad357a8a"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_`。MMA 组织 `NUM_MMA_D_VO` 取 `HEAD_DIM_VO / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L204)

<a id="rule-566c1d341fe12"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_`。MMA 组织 `NUM_MMA_Q_D` 取 `get_num_mma_q(CTA_TILE_Q_D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L211)

<a id="rule-1c1a170c05796"></a> `::BatchPODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_BATCH_POD_CUH_`。MMA 组织 `NUM_MMA_Q_P` 取 `get_num_mma_q(CTA_TILE_Q_P)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L193)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
