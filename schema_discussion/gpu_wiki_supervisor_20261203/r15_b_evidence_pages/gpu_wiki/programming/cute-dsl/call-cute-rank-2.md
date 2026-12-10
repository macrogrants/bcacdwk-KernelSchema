# cute.rank · 调用时的参数与作用域（2）

取得所选层级的 mode 数。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1bb784a9a41230"></a> `_as_bshkrd_tensor`：`tensor.layout`。 [sm100_hd256_2cta_fmha_backward.py 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L51)

<a id="args-bba6bc45340df1"></a> `_as_shhb_tensor`：`tensor.layout`。 [sm100_hd256_2cta_fmha_backward.py 第 87 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L87)

<a id="args-f0d2aaf2e4aa08"></a> `_make_tiled_tma_atom_from_cta_v_map`：`cta_v_map`。 [tma.py 第 54 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L54)

<a id="args-c211dcbe8f3213"></a> `_make_tiled_tma_atom_from_cta_v_map`：`smem_layout`。 [tma.py 第 53 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L53)

<a id="args-1b8336d9b126d2"></a> `_sm100_smem_tile_shape`：`smem_layout`。 [smem.py 第 114 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L114)

<a id="args-99dd25651b5d31"></a> `convert_layout_zero_stride`：`layout_flat`。 [layout_utils.py 第 262 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L262)

<a id="args-f1164f7eb5ba04"></a> `copy_partition_D_vec`：`sVec`。 [layout_utils.py 第 334 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L334)

<a id="args-dc84f2b5e568f7"></a> `copy_partition_S_vec`：`sVec`。 [layout_utils.py 第 317 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L317)

<a id="args-7bf972ab21fb26"></a> `cpasync_bulk_get_copy_fn`：`dst_tensor`。 [copy_utils.py 第 922 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L922)

<a id="args-9837e582c27f03"></a> `cpasync_bulk_get_copy_fn`：`src_tensor`。 [copy_utils.py 第 921 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L921)

<a id="args-d54a644048afd9"></a> `create_ragged_tensor_for_tma`：`T`。 [copy_utils.py 第 350 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L350)

<a id="args-22099079ace905"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tTR_tAcc`。 [flash_bwd_mla_dk_sm100.py 第 1074 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1074)

<a id="args-05e98ad9eaa87e"></a> `dQdQvGemmKernel.kernel`：`bSG_gdQ`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1079 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1079)

<a id="args-b6944217938896"></a> `dQdQvGemmKernel.kernel`：`bSG_gdQv`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1068 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1068)

<a id="args-f037602a249044"></a> `dQdQvGemmKernel.kernel`：`tTR_dQtAcc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1078 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1078)

<a id="args-5fe691b49ef1a3"></a> `dQdQvGemmKernel.kernel`：`tTR_dQvtAcc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1067 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1067)

<a id="args-2dc8bfdcbdd34c"></a> `kernel`：`bSG_gC`。 [dense_gemm_5.py 第 360 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L360)

<a id="args-228a589a496fc9"></a> `kernel`：`bSG_gC_tile`。 [dense_gemm_7.py 第 577 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L577)

<a id="args-41f5058c8e4a83"></a> `kernel`：`tDgC`。 [dense_gemm_4.py 第 397 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L397)

<a id="args-ebef05acac32d2"></a> `kernel`：`tDtC`。 [dense_gemm_4.py 第 396 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L396)

<a id="args-df3b6c63a352e8"></a> `kernel`：`tTR_tAcc`。 [dense_gemm_5.py 第 326 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L326)

<a id="args-dc1a60a66d2d65"></a> `kernel`：`tTRgC_tile`。 [dense_gemm_1.py 第 409 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L409)

<a id="args-a36288c29d03fb"></a> `kernel`：`tTRtC`。 [dense_gemm_1.py 第 305 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L305)

<a id="args-e19548e7715ae2"></a> `make_cotiled_copy`：`flat_data_shape`。 [utils.py 第 908 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L908)

<a id="args-3f354b9600caae"></a> `make_packgqa_tiled_tma_atom`：`gmem_tensor`。 [pack_gqa.py 第 57 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L57)

<a id="args-0308c71e1eea01"></a> `mask_r2p_lambda`：`X`。 [mask.py 第 87 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L87)

<a id="args-e2caadc9ce1448"></a> `mma_partition_A_vec`：`sVec`。 [layout_utils.py 第 300 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L300)

<a id="args-ea630e5b6f19cb"></a> `mma_partition_C_vec`：`sVec`。 [layout_utils.py 第 283 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L283)

<a id="args-c6fad065f18f53"></a> `offset_ragged_tensor`：`T`。 [copy_utils.py 第 386 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L386)

<a id="args-b7509a926884f4"></a> `r2s_partition_from_t2r`：`tRS_s.shape`。 [copy_utils.py 第 1137 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1137)

<a id="args-a0db9df1639728"></a> `setup_epi_tensor`：`tensor`。 [epi_utils.py 第 60 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_utils.py#L60)

<a id="args-db394629bb9969"></a> `tma_get_copy_fn`：`gmem_tensor`。 [copy_utils.py 第 999 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L999)

<a id="args-6c3ae0faef3fb0"></a> `tma_get_copy_fn`：`smem_tensor`。 [copy_utils.py 第 998 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L998)

<a id="args-76a4a7458094db"></a> `tmem_reg_frag`：`partitioned.shape`。 [copy_utils.py 第 1100 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1100)

<a id="args-51bee9b810b2e2"></a> `transpose_view`：`a`。 [layout_utils.py 第 13 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L13)

[返回cute.rank 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
