# cute.arch.make_warp_uniform · 调用时的参数与作用域（4）

将值以 warp 一致形式供后续运算使用。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f5733d178368d9"></a> `gemm_ptx_precomputed`：`smem_desc_start_a`。 [blackwell_helpers.py 第 892 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L892)

<a id="args-b4f8decc92712b"></a> `gemm_ptx_precomputed`：`smem_desc_start_a_lo`。 [blackwell_helpers.py 第 845 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L845)

<a id="args-1d41718c07d9cc"></a> `gemm_ptx_precomputed`：`smem_desc_start_b_lo`。 [blackwell_helpers.py 第 846 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L846)

<a id="args-b1c81e0a336015"></a> `gemm_ptx_precomputed_varname`：`acc_tmem_addr`。 [blackwell_helpers.py 第 1062 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L1062)

<a id="args-d13c7890b33622"></a> `gemm_ptx_precomputed_varname`：`smem_desc_start_b_lo`。 [blackwell_helpers.py 第 1060 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L1060)

<a id="args-59843f170c3f48"></a> `handle_block_sparse_empty_tile_correction_sm100`：`cute.arch.warp_idx()`。 [block_sparse_utils.py 第 790 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L790)

<a id="args-b76ae4982d2fc8"></a> `kernel`：`cute.arch.block_idx_in_cluster()`。 [dense_gemm_3.py 第 125 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L125)

<a id="args-3f3a4dc6b463d7"></a> `kernel`：`warp_idx`。 [dense_gemm_2.py 第 107 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L107)

<a id="args-49ead61afb6137"></a> `la_decode_kernel_big_batch_pretranspose`：`warp_idx`。 [la_decode.py 第 269 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L269)

<a id="args-5ea5aeb856999b"></a> `la_decode_kernel_small_batch_pretranspose`：`warp_idx`。 [la_decode.py 第 101 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L101)

<a id="args-800340c3c04f34"></a> `run_quack_trace.sample_quack_trace_kernel`：`cute.arch.warp_idx()`。 [examples.py 第 100 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/examples.py#L100)

<a id="args-c9d9cbe8c509ca"></a> `sample_trace_kernel`：`cute.arch.warp_idx()`。 [examples.py 第 26 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/examples.py#L26)

<a id="args-72066231892d83"></a> `sm100_4x4x1_kernel_builder.kernel`：`warp_idx`。 [dense_gemm_2sm.py 第 161 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L161)

<a id="args-708cc97d81c450"></a> `softmax_block_sparse_sm100`：`cute.arch.warp_idx()`。 [block_sparse_utils.py 第 881 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L881)

[返回cute.arch.make_warp_uniform 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
