# cute.tile_to_shape · 调用时的参数与作用域（2）

将已有布局按目标逻辑形状重复铺开，存储大小由最终映射决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6795d44bdbdbe3"></a> `MoEMicroKernel._make_a_smem_layout`：原布局为 `a_smem_layout_atom`，目标形状为 `cute.append(self.sa_tile_shape_mk, ab_stage)`，mode 顺序为 `order=(0, 1, 2) if a_is_k_major else (1, 0, 2)`。 [moe_micro_kernel.py 第 445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L445)

<a id="args-32872abb348d3a"></a> `MoEStaticKernel._make_a_smem_layout`：原布局为 `a_smem_layout_atom`，目标形状为 `cute.append(self.sa_tile_shape_mk, ab_stage)`，mode 顺序为 `order=(0, 1, 2) if a_is_k_major else (1, 0, 2)`。 [moe_static_kernel.py 第 415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L415)

<a id="args-2ce1b82cd59f61"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：原布局为 `self.sf_atom`，目标形状为 `a_tensor.shape`，mode 顺序为 `(2, 1, 3)`。 [dense_blockscaled_gemm_sm103.py 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L367)

<a id="args-dca27d63a95466"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：原布局为 `self.sf_atom`，目标形状为 `b_tensor.shape`，mode 顺序为 `(2, 1, 3)`。 [dense_blockscaled_gemm_sm103.py 第 370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L370)

<a id="args-1025df6f4e887a"></a> `_FullyFusedDeltaRuleSm120.__call__`：原布局为 `o_smem_layout_atom`，目标形状为 `(self.D, self.BLK_Q, self.o_stage)`，mode 顺序为 `order=(1, 0, 2)`。 [delta_rule_sm120.py 第 1514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1514)

<a id="args-34bc414a2d00f4"></a> `_FullyFusedDeltaRuleSm120.__call__`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_KV, self.BLK_KV)`，mode 顺序为 `order=(1, 0)`。 [delta_rule_sm120.py 第 1546 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1546)

<a id="args-bd1fb60fcaf3c7"></a> `_FullyFusedDeltaRuleSm120.__call__`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_Q, self.BLK_KV)`，mode 顺序为 `order=(1, 0)`。 [delta_rule_sm120.py 第 1543 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1543)

<a id="args-0fc0d05c9c723a"></a> `_FullyFusedDeltaRuleSm120.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.k_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm120.py 第 1491 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1491)

<a id="args-48c69f96c33d98"></a> `_FullyFusedDeltaRuleSm120.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.v_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm120.py 第 1500 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1500)

<a id="args-8fc2cdaac63ee6"></a> `_FullyFusedDeltaRuleSm120.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_Q, self.D, self.q_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm120.py 第 1482 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1482)

<a id="args-7f583953875638"></a> `_FullyFusedDeltaRuleSm120.kernel`：原布局为 `o_smem_layout_atom`，目标形状为 `(self.D, self.BLK_Q, self.o_stage)`，mode 顺序为 `order=(1, 0, 2)`。 [delta_rule_sm120.py 第 1770 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1770)

<a id="args-3d2bdecc800689"></a> `_FullyFusedDeltaRuleSm120.kernel`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_KV, self.BLK_KV)`，mode 顺序为 `order=(1, 0)`。 [delta_rule_sm120.py 第 1759 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1759)

<a id="args-2d3f0619347ad5"></a> `_FullyFusedDeltaRuleSm120.kernel`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_Q, self.BLK_KV)`，mode 顺序为 `order=(1, 0)`。 [delta_rule_sm120.py 第 1754 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1754)

<a id="args-ff9bc66c5bad09"></a> `_FullyFusedDeltaRuleSm120.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.k_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm120.py 第 1731 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1731)

<a id="args-5ad48d249d0cde"></a> `_FullyFusedDeltaRuleSm120.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.v_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm120.py 第 1743 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1743)

<a id="args-a7637e6211cf7c"></a> `_FullyFusedDeltaRuleSm120.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_Q, self.D, self.q_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm120.py 第 1721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1721)

<a id="args-539cbafc6a10a4"></a> `_FullyFusedDeltaRuleSm90.__call__`：原布局为 `o_smem_layout_atom`，目标形状为 `(self.D, self.BLK_Q, self.o_stage)`，mode 顺序为 `order=(1, 0, 2)`。 [delta_rule_sm90.py 第 1795 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1795)

<a id="args-c5deab5ef5d3fb"></a> `_FullyFusedDeltaRuleSm90.__call__`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_KV, self.BLK_KV, self.kk_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 1827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1827)

<a id="args-31ab9b7246db6d"></a> `_FullyFusedDeltaRuleSm90.__call__`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_Q, self.BLK_KV, self.qk_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 1824 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1824)

<a id="args-4849397f596b4a"></a> `_FullyFusedDeltaRuleSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.k_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 1772 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1772)

<a id="args-80ce228ca22207"></a> `_FullyFusedDeltaRuleSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.v_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 1781 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1781)

<a id="args-9551b795080bca"></a> `_FullyFusedDeltaRuleSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_Q, self.D, self.q_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 1763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1763)

<a id="args-675d12f6464553"></a> `_FullyFusedDeltaRuleSm90.kernel`：原布局为 `o_smem_layout_atom`，目标形状为 `(self.D, self.BLK_Q, self.o_stage)`，mode 顺序为 `order=(1, 0, 2)`。 [delta_rule_sm90.py 第 2058 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2058)

<a id="args-a7f1c4091be63d"></a> `_FullyFusedDeltaRuleSm90.kernel`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_KV, self.BLK_KV, self.kk_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 2047 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2047)

<a id="args-cc4ca7193da0bd"></a> `_FullyFusedDeltaRuleSm90.kernel`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_Q, self.BLK_KV, self.qk_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 2042 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2042)

<a id="args-ea0a51e6388354"></a> `_FullyFusedDeltaRuleSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.k_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 2019 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2019)

<a id="args-cf097fcf22a84a"></a> `_FullyFusedDeltaRuleSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.v_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 2031 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2031)

<a id="args-f8ed0152691af7"></a> `_FullyFusedDeltaRuleSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_Q, self.D, self.q_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_sm90.py 第 2009 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2009)

<a id="args-77dde1b16e60bf"></a> `make_fused_smem_layout_epi`：原布局为 `c_smem_layout_atom`，目标形状为 `epilog_shape`，mode 顺序为 `order=(1, 0, 2) if not epi_layout.is_n_major_c() else (0, 1, 2)`，`loc=loc`，`ip=ip`。 [grouped_gemm_masked_blackwell.py 第 444 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L444)

<a id="args-ad392a0401a2c1"></a> `make_smem_layout`：原布局为 `smem_layout_atom`，目标形状为 `cute.append(shape, num_stages) if const_expr(num_stages is not None) else shape`，mode 顺序为 `order=order if const_expr(num_stages is not None) else order[:2]`。 [smem.py 第 146 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L146)

<a id="args-a40bc9eedc5496"></a> `make_smem_layout`：原布局为 `smem_layout_atom`，目标形状为 `cute.append(shape, stage) if const_expr(stage is not None) else shape`，mode 顺序为 `order=order if const_expr(stage is not None) else order[:2]`。 [sm90_utils.py 第 33 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L33)

<a id="args-f26e248c9a83e3"></a> `make_smem_layout_cpasync_a`：原布局为 `a_smem_layout_atom`，目标形状为 `cute.append(a_smem_shape_mn_k, num_stages, loc=loc, ip=ip)`，mode 顺序为 `order=(1, 0, 2) if not is_k_major else (0, 1, 2)`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 55 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L55)

<a id="args-93dae987488e81"></a> `make_smem_layout_tma_gather_a`：原布局为 `a_smem_layout_atom`，目标形状为 `cute.append(a_smem_shape_mn_k, num_stages, loc=loc, ip=ip)`，mode 顺序为 `order=(1, 0, 2) if not is_k_major else (0, 1, 2)`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 143 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L143)

[返回cute.tile_to_shape 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
