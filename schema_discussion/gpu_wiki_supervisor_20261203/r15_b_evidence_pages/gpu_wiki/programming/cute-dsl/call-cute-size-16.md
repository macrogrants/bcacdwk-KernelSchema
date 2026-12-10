# cute.size · 调用时的参数与作用域（16）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-5b86d9be5e8755"></a> `score_mod_causal_vectorized`：`mask.shape`。 [score_mod_definitions.py 第 34 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L34)

<a id="args-ba32ffc5f2b4b5"></a> `score_mod_rel_bias_vectorized`：`kv_idx.shape`。 [score_mod_definitions.py 第 53 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L53)

<a id="args-51149b999979c8"></a> `score_mod_rel_bias_x2_vectorized`：`kv_idx.shape`。 [score_mod_definitions.py 第 75 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L75)

<a id="args-d92daedb940a6c"></a> `sgemm_kernel`：`tAgA`，`mode=[3]`。 [mma_atom.py 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L77)

<a id="args-ffe997f89dfb76"></a> `sgemm_kernel`：`tAsA`，`mode=[3]`。 [pipelining.py 第 66 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L66)

<a id="args-302e60c2224e35"></a> `sgemm_kernel`：`tCrA`，`mode=[2]`。 [mma_atom.py 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L78)

<a id="args-c7267a910974e4"></a> `shuffle_sync`：`val_i32`。 [utils.py 第 543 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L543)

<a id="args-99a84a552bb7fe"></a> `sm100_4x4x1_kernel_builder.kernel`：`acc_epi_div_tiled.shape`，`mode=[3]`。 [dense_gemm_2sm.py 第 452 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L452)

<a id="args-60423e853e3f23"></a> `sm100_4x4x1_kernel_builder.kernel`：`cluster_layout_vmnk.shape[0]`。 [dense_gemm_2sm.py 第 167 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L167)

<a id="args-218d716a4a9bd4"></a> `sm100_4x4x1_kernel_builder.kernel`：`gA`，`mode=[1, 1]`。 [dense_gemm_2sm.py 第 353 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L353)

<a id="args-7edbe027d4130e"></a> `sm100_4x4x1_kernel_builder.kernel`：`tiled_mma.thr_id.shape`。 [dense_gemm_2sm.py 第 165 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L165)

<a id="args-d6a757ccf6e246"></a> `split_wg`：`t`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 56 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L56)

<a id="args-f261b7fbb0ad8d"></a> `split_wg`：`t`，`mode=[3]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 69 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L69)

<a id="args-c498424047334d"></a> `store_scale_to_smem`：`row_scale`。 [softmax.py 第 214 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L214)

<a id="args-9db0634c9e39f4"></a> `sum_swap_shuffle`：`X`。 [reduce.py 第 322 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L322)

<a id="args-84b3db228061aa"></a> `sum_swap_shuffle`：`X`，`mode=[1]`。 [reduce.py 第 315 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L315)

<a id="args-1dbb666859ae2b"></a> `sum_swap_shuffle`：`frg_A`。 [reduce.py 第 332 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L332)

<a id="args-da6eca2ebd3530"></a> `test_tmem_store_shapes`：`reg_partition`，`mode=[0, 0]`。 [minimal_tmem_shape.py 第 78 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L78)

<a id="args-b6ce90d2b68980"></a> `test_tmem_store_shapes`：`reg_partition`，`mode=[0, 1]`。 [minimal_tmem_shape.py 第 79 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L79)

<a id="args-ae33f1853b10e0"></a> `test_tmem_store_shapes`：`tmem_partition`，`mode=[0, 0]`。 [minimal_tmem_shape.py 第 73 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L73)

<a id="args-173a3995e6fd16"></a> `test_tmem_store_shapes`：`tmem_partition`，`mode=[0, 1]`。 [minimal_tmem_shape.py 第 74 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L74)

<a id="args-a5291ab81756d3"></a> `vec_multiply`：`tDrColVec`。 [epi_ops.py 第 704 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L704)

<a id="args-f186e5fbd5967b"></a> `vec_multiply`：`tDrRowVec`。 [epi_ops.py 第 714 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L714)

<a id="args-1f61e48a34f070"></a> `vec_multiply`：`tRS_rD`。 [epi_ops.py 第 707 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L707)

<a id="args-dc36bde5aad168"></a> `vec_op`：`tCrC_f32_mn`，`mode=[0]`。 [broadcast_utils.py 第 20 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/broadcast_utils.py#L20)

<a id="args-a4e677e868dc7c"></a> `vec_op`：`tCrC_f32_mn`，`mode=[1]`。 [broadcast_utils.py 第 24 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/broadcast_utils.py#L24)

<a id="args-180f31f363a47c"></a> `warp_reduce`：`val.shape`。 [utils.py 第 405 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L405)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
