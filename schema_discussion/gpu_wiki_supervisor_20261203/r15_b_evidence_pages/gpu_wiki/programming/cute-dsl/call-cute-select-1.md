# cute.select · 调用时的参数与作用域（1）

按 mode 序号选择子结构，顺序影响输出坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6c815d3ba9e7c9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`K_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 523 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L523)

<a id="args-c0b8a1caa72faa"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`QT_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 552 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L552)

<a id="args-39b0296960267b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`Q_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 543 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L543)

<a id="args-616e39d033d2db"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`V_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 533 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L533)

<a id="args-3db827b858cff1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`dOT_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 571 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L571)

<a id="args-ec6ca856083274"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`dO_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 562 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L562)

<a id="args-71e508ffc3c16c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`sdK_epi_layout`，`mode=[0, 1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 622 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L622)

<a id="args-3f8384e1e2c50c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`sdV_epi_layout`，`mode=[0, 1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 628 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L628)

<a id="args-a7cd7799423472"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`self.cta_tiler`，`mode=[1, 0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2521 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2521)

<a id="args-c5b22aff6299a4"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`self.KQ_mma_tiler`，`mode=[0, 1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1100 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1100)

<a id="args-3654d32663b81e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`self.PdO_mma_tiler`，`mode=[0, 1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1122 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1122)

<a id="args-4bc2b4114160e2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`self.VdO_mma_tiler`，`mode=[0, 1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1111 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1111)

<a id="args-589a3c1d807441"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`self.dSQ_mma_tiler`，`mode=[0, 1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1117 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1117)

<a id="args-7b67d0e0e8b62e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`blk_offset`，`mode=[0, 2, 3]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1816 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1816)

<a id="args-ebd34436c9c8e1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`blk_offset`，`mode=[1, 2, 3]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1814 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1814)

<a id="args-4e3b02734939aa"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`blk_offset`，`mode=[2, 0, 3]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1817 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1817)

<a id="args-437c743b689eb7"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`blk_offset_stats`，`mode=[0, 3]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1834 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1834)

<a id="args-4dc5f1ec6eb2dd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`self.KQ_mma_tiler`，`mode=[0, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1837 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1837)

<a id="args-b89d4ccdd90bc5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`self.KQ_mma_tiler`，`mode=[1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1838 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1838)

<a id="args-4c4e974d7552e9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`self.PdO_mma_tiler`，`mode=[1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1843 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1843)

<a id="args-181be41ba29be8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`self.VdO_mma_tiler`，`mode=[0, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1840 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1840)

<a id="args-e8cff3e5b129b0"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`self.VdO_mma_tiler`，`mode=[1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1841 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1841)

<a id="args-a82799cfff239c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`self.dSQ_mma_tiler`，`mode=[1, 2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1839 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1839)

<a id="args-d4047cb83d3480"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`do_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 435 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L435)

<a id="args-e4620ae75147cd"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`ds_tmem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 404 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L404)

<a id="args-1b21c36b96188a"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`k_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 425 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L425)

<a id="args-a5a3398ef87cf8"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`kt_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 455 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L455)

<a id="args-8d94f33a8f17a3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`q_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 415 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L415)

<a id="args-2b403f485fdb9f"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`sdQ_epi_layout`，`mode=[0, 1]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 492 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L492)

<a id="args-6bd0fda06a06a3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`v_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 445 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L445)

<a id="args-cd41d819bb4c14"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`block_offset`，`mode=[0, 2, 3]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 967 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L967)

<a id="args-93009723dd6668"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`block_offset`，`mode=[1, 2, 3]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 968 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L968)

<a id="args-8fd7a8b9652137"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`block_offset`，`mode=[2, 1, 3]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 973 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L973)

<a id="args-bd54d61806c611"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`block_offset_stats`，`mode=[0, 3]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 988 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L988)

<a id="args-5051639cb6703b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`self.dov_mma_tiler`，`mode=[0, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1024 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1024)

<a id="args-b45464541a5bb7"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`self.dov_mma_tiler`，`mode=[1, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1037 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1037)

<a id="args-7b87f78c0832f5"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`self.dsk_block_tiler`，`mode=[0, 1]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1990 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1990)

<a id="args-0924166d1ed576"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`self.dsk_mma_tiler`，`mode=[1, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1050 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1050)

<a id="args-000cd1a37a05a3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`self.qk_mma_tiler`，`mode=[0, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 998 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L998)

<a id="args-f8c39cb0d9ff07"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`self.qk_mma_tiler`，`mode=[1, 2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1010 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1010)

<a id="args-f8493add90435b"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`k_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_forward.py 第 467 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L467)

<a id="args-31f0e561d18092"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`p_tmem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_forward.py 第 446 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L446)

<a id="args-c407b455ce4211"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`q_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_forward.py 第 456 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L456)

<a id="args-d0591a6a14ebd5"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`v_smem_layout_staged`，`mode=[0, 1, 2]`。 [sm100_hd256_2cta_fmha_forward.py 第 477 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L477)

<a id="args-73e81a8da7bf18"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`block_offset`，`mode=[0, 2, 3]`。 [sm100_hd256_2cta_fmha_forward.py 第 849 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L849)

<a id="args-15041ad93bec92"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`block_offset`，`mode=[1, 2, 3]`。 [sm100_hd256_2cta_fmha_forward.py 第 870 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L870)

<a id="args-7c7eee72029a58"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`block_offset`，`mode=[2, 1, 3]`。 [sm100_hd256_2cta_fmha_forward.py 第 873 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L873)

<a id="args-24c545e4810913"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`block_offset_o`，`mode=[0, 2, 3]`。 [sm100_hd256_2cta_fmha_forward.py 第 1446 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1446)

<a id="args-87f5a3b1f42c03"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`self.pv_block_tiler`，`mode=[0, 1]`。 [sm100_hd256_2cta_fmha_forward.py 第 1451 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1451)

<a id="args-d647772a1509ac"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`self.pv_mma_tiler`，`mode=[1, 2]`。 [sm100_hd256_2cta_fmha_forward.py 第 887 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L887)

<a id="args-1c88741f83db8e"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`self.qk_mma_tiler`，`mode=[0, 2]`。 [sm100_hd256_2cta_fmha_forward.py 第 855 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L855)

<a id="args-be19fb170cfa41"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`self.qk_mma_tiler`，`mode=[1, 2]`。 [sm100_hd256_2cta_fmha_forward.py 第 876 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L876)

<a id="args-6b0af5a0a8e9b5"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`c_latent.layout`，`mode=[1, 0, 2]`。 [mla_decode_fp16.py 第 475 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L475)

<a id="args-1615f4154cbd26"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`kc_smem_layout_for_tma`，`mode=[0]`。 [mla_decode_fp16.py 第 602 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L602)

<a id="args-55155d32b3cd71"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`kc_smem_layout_staged`，`mode=[0, 1, 2]`。 [mla_decode_fp16.py 第 644 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L644)

<a id="args-029d411a1c7f4e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`q_latent_smem_layout_staged`，`mode=[0, 1, 2]`。 [mla_decode_fp16.py 第 583 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L583)

<a id="args-0af6d04a5be568"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`q_rope_smem_layout_staged`，`mode=[0, 1, 2]`。 [mla_decode_fp16.py 第 592 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L592)

<a id="args-bd94c47e54f1be"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`vc_smem_layout_for_tma`，`mode=[0]`。 [mla_decode_fp16.py 第 620 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L620)

<a id="args-b8e8cd696b44fc"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`vc_smem_layout_staged`，`mode=[0, 1, 2]`。 [mla_decode_fp16.py 第 647 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L647)

<a id="args-376b68e153069a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`cta_pv_tiler`，`mode=[0, 1]`。 [mla_decode_fp16.py 第 2951 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2951)

<a id="args-49530f8653d595"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`self.mma_pv_tiler`，`mode=[0, 1]`。 [mla_decode_fp16.py 第 2917 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2917)

<a id="args-8dfa6ea9b22e39"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`self.mma_qk_rope_tiler`，`mode=[0, 2]`。 [mla_decode_fp16.py 第 1672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1672)

<a id="args-a914566faa4769"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`self.mma_qk_tiler`，`mode=[0, 2]`。 [mla_decode_fp16.py 第 1670 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1670)

<a id="args-cd541fbbaf5636"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_paged_tiled_tma_atom`：`cta_v_map`，`mode=[0, 2]`。 [mla_decode_fp16.py 第 789 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L789)

<a id="args-37178d02736326"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_paged_tiled_tma_atom`：`cta_v_map`，`mode=[0]`。 [mla_decode_fp16.py 第 799 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L799)

[返回cute.select 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
