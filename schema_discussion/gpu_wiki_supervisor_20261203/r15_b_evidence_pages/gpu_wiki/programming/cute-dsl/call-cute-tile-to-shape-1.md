# cute.tile_to_shape · 调用时的参数与作用域（1）

将已有布局按目标逻辑形状重复铺开，存储大小由最终映射决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-2d286a804c658a"></a> `CPDeltaRuleFixupSm90.__call__`：原布局为 `smem_layout_atom`，目标形状为 `(self.D, self.D, self.m_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 2024 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2024)

<a id="args-09530b5177aa5f"></a> `CPDeltaRuleFixupSm90.__call__`：原布局为 `smem_layout_atom`，目标形状为 `(self.rows_per_cta, self.D, self.n_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 2027 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2027)

<a id="args-7782a806b39174"></a> `CPDeltaRuleFixupSm90.kernel`：原布局为 `smem_layout_atom`，目标形状为 `(self.D, self.D, self.m_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 2114 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2114)

<a id="args-c3fc1a5851e581"></a> `CPDeltaRuleFixupSm90.kernel`：原布局为 `smem_layout_atom`，目标形状为 `(self.rows_per_cta, self.D, self.n_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 2117 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2117)

<a id="args-45184d9de3667d"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK, self.BLK, self.t_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 1214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1214)

<a id="args-e3757c166c8994"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK, self.D, self.k_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 1193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1193)

<a id="args-77039364401bcd"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK, self.D, self.v_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 1200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1200)

<a id="args-75c4b64249efec"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：原布局为 `x_smem_layout_atom`，目标形状为 `(self.BLK, self.D)`，mode 顺序为 `order=(0, 1)`。 [delta_rule_cp_sm90.py 第 1208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1208)

<a id="args-733b34016f8b9f"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK, self.BLK, self.t_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 1368 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1368)

<a id="args-1211b0bac0119e"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK, self.D, self.k_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 1349 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1349)

<a id="args-30294abd208039"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK, self.D, self.v_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 1355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1355)

<a id="args-1b2409d7757cc8"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：原布局为 `x_smem_layout_atom`，目标形状为 `(self.BLK, self.D)`，mode 顺序为 `order=(0, 1)`。 [delta_rule_cp_sm90.py 第 1362 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1362)

<a id="args-e5d05adcece09b"></a> `CPDeltaRulePrefillSm90.__call__`：原布局为 `o_smem_layout_atom`，目标形状为 `(self.D, self.BLK_Q, self.o_stage)`，mode 顺序为 `order=(1, 0, 2)`。 [delta_rule_cp_sm90.py 第 3080 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3080)

<a id="args-1ad447d4945e2c"></a> `CPDeltaRulePrefillSm90.__call__`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_KV, self.BLK_KV, self.kk_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3121)

<a id="args-d0a6c82a4b85b6"></a> `CPDeltaRulePrefillSm90.__call__`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_KV, self.BLK_KV, self.t_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3088 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3088)

<a id="args-c7ef9a606a8c13"></a> `CPDeltaRulePrefillSm90.__call__`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_Q, self.BLK_KV, self.qk_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3118 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3118)

<a id="args-3fd4dfb0c833c6"></a> `CPDeltaRulePrefillSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.k_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3057 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3057)

<a id="args-f6134ebefead17"></a> `CPDeltaRulePrefillSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.v_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3066 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3066)

<a id="args-34f28435562d21"></a> `CPDeltaRulePrefillSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_Q, self.D, self.q_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3048 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3048)

<a id="args-f86a079102c996"></a> `CPDeltaRulePrefillSm90.kernel`：原布局为 `o_smem_layout_atom`，目标形状为 `(self.D, self.BLK_Q, self.o_stage)`，mode 顺序为 `order=(1, 0, 2)`。 [delta_rule_cp_sm90.py 第 3361 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3361)

<a id="args-121de04bcb9b93"></a> `CPDeltaRulePrefillSm90.kernel`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_KV, self.BLK_KV, self.kk_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3346)

<a id="args-0220e2ff97b7ea"></a> `CPDeltaRulePrefillSm90.kernel`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_KV, self.BLK_KV, self.t_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3349 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3349)

<a id="args-cec4916ceff3e9"></a> `CPDeltaRulePrefillSm90.kernel`：原布局为 `qk_layout_atom`，目标形状为 `(self.BLK_Q, self.BLK_KV, self.qk_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3343)

<a id="args-46c4c0316e8455"></a> `CPDeltaRulePrefillSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.k_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3320 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3320)

<a id="args-0d56a1e488cfaa"></a> `CPDeltaRulePrefillSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_KV, self.D, self.v_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3332 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3332)

<a id="args-d7bc40af9c26a8"></a> `CPDeltaRulePrefillSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK_Q, self.D, self.q_stage)`，mode 顺序为 `order=(0, 1, 2)`。 [delta_rule_cp_sm90.py 第 3310 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3310)

<a id="args-53a268bb2524ce"></a> `CPDeltaRuleTPrecomputeSm90.__call__`：原布局为 `kk_layout_atom`，目标形状为 `(self.BLK, self.BLK)`，mode 顺序为 `order=(0, 1)`。 [delta_rule_cp_sm90.py 第 225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L225)

<a id="args-f593011e983164"></a> `CPDeltaRuleTPrecomputeSm90.__call__`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK, self.D)`，mode 顺序为 `order=(0, 1)`。 [delta_rule_cp_sm90.py 第 220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L220)

<a id="args-250d47527cd090"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：原布局为 `kk_layout_atom`，目标形状为 `(self.BLK, self.BLK)`，mode 顺序为 `order=(0, 1)`。 [delta_rule_cp_sm90.py 第 319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L319)

<a id="args-4ffe3479851327"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：原布局为 `qkv_smem_layout_atom`，目标形状为 `(self.BLK, self.D)`，mode 顺序为 `order=(0, 1)`。 [delta_rule_cp_sm90.py 第 314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L314)

<a id="args-433dccd1d81c3b"></a> `DenseGemmKernel._make_smem_layouts`：原布局为 `a_smem_layout_atom`，目标形状为 `cute.append(a_smem_shape, ab_stage)`，mode 顺序为 `order=(0, 1, 2) if a_is_k_major else (1, 0, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2239 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2239)

<a id="args-ae8b21a83b5cfc"></a> `DenseGemmKernel._make_smem_layouts`：原布局为 `b_smem_layout_atom`，目标形状为 `cute.append(b_smem_shape, ab_stage)`，mode 顺序为 `order=(0, 1, 2) if b_is_k_major else (1, 0, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2255)

<a id="args-7052bbbe8e0953"></a> `DenseGemmKernel._make_smem_layouts`：原布局为 `c_smem_layout_atom`，目标形状为 `cute.append(c_smem_shape, epi_stage)`，mode 顺序为 `order=(1, 0, 2) if c_layout.is_m_major_c() else (0, 1, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2284)

<a id="args-cb916492ef2d32"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：原布局为 `sK_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdim, self.num_stages_Q)`，mode 顺序为 `(0, 1, 2)`。 [_dkdv_generic_sm80.py 第 177 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L177)

<a id="args-146a96495b265a"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：原布局为 `sQ_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdim, self.num_stages_Q)`，mode 顺序为 `(0, 1, 2)`。 [_dkdv_generic_sm80.py 第 167 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L167)

<a id="args-03c99734560d8a"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：原布局为 `sQ_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdim, self.num_stages_dO)`，mode 顺序为 `(0, 1, 2)`。 [_dkdv_generic_sm80.py 第 172 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L172)

<a id="args-b78d74894823b6"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：原布局为 `sV_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdim, self.num_stages_dO)`，mode 顺序为 `(0, 1, 2)`。 [_dkdv_generic_sm80.py 第 182 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L182)

<a id="args-7ed628297c04a1"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：原布局为 `sK_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdim, self.num_stages_Q)`，mode 顺序为 `(0, 1, 2)`。 [_dq_generic_sm80.py 第 158 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L158)

<a id="args-69b8a6bda25381"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：原布局为 `sQ_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdim, self.num_stages_Q)`，mode 顺序为 `(0, 1, 2)`。 [_dq_generic_sm80.py 第 148 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L148)

<a id="args-bff21b943a1331"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：原布局为 `sQ_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdim, self.num_stages_dO)`，mode 顺序为 `(0, 1, 2)`。 [_dq_generic_sm80.py 第 153 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L153)

<a id="args-ce9550528286e7"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：原布局为 `sV_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdim, self.num_stages_dO)`，mode 顺序为 `(0, 1, 2)`。 [_dq_generic_sm80.py 第 163 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L163)

<a id="args-8256cf3feb7b64"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：原布局为 `sK_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdim, self.num_stages)`，mode 顺序为 `(0, 1, 2)`。 [_fwd_generic_sm80.py 第 220 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L220)

<a id="args-105a8c1b844608"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：原布局为 `sQ_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdim)`，mode 顺序为 `(0, 1)`。 [_fwd_generic_sm80.py 第 217 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L217)

<a id="args-9c5006b0774270"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：原布局为 `sV_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdimv)`，mode 顺序为 `(0, 1)`。 [_fwd_generic_sm80.py 第 227 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L227)

<a id="args-ba3a9a0b08d540"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：原布局为 `sV_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdimv, self.num_stages)`，mode 顺序为 `(0, 1, 2)`。 [_fwd_generic_sm80.py 第 223 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L223)

<a id="args-e4408ced95ee44"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：原布局为 `sK_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdim, self.num_stages)`，mode 顺序为 `(0, 1, 2)`。 [_fwd_generic_sm80.py 第 1110 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1110)

<a id="args-85e3a54cbf912e"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：原布局为 `sQ_layout_atom`，目标形状为 `(self.tile_m, self.head_dim)`，mode 顺序为 `(0, 1)`。 [_fwd_generic_sm80.py 第 1107 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1107)

<a id="args-870e23349fe2cb"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：原布局为 `sV_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdimv)`，mode 顺序为 `(0, 1)`。 [_fwd_generic_sm80.py 第 1117 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1117)

<a id="args-4fec1e2fa3ecd6"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：原布局为 `sV_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdimv, self.num_stages)`，mode 顺序为 `(0, 1, 2)`。 [_fwd_generic_sm80.py 第 1113 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1113)

<a id="args-1bbff67c8130b3"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：原布局为 `sdQ_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdim)`，mode 顺序为 `(0, 1)`。 [flash_bwd_postprocess.py 第 193 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L193)

<a id="args-60a8c98ea4db9b"></a> `FlashAttentionBackwardSm80._setup_attributes`：原布局为 `sK_layout_atom`，目标形状为 `(self.n_block_size, self.head_dim_padded)`，mode 顺序为 `(0, 1)`。 [flash_bwd.py 第 199 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L199)

<a id="args-4283336266b9fa"></a> `FlashAttentionBackwardSm80._setup_attributes`：原布局为 `sPdS_layout_atom`，目标形状为 `(self.m_block_size, self.n_block_size)`，mode 顺序为 `(0, 1)`。 [flash_bwd.py 第 212 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L212)

<a id="args-a045b0572eb6ee"></a> `FlashAttentionBackwardSm80._setup_attributes`：原布局为 `sQ_layout_atom`，目标形状为 `(self.m_block_size, self.head_dim_padded, self.num_stages_Q)`，mode 顺序为 `(0, 1, 2)`。 [flash_bwd.py 第 195 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L195)

<a id="args-52407f6cea152c"></a> `FlashAttentionBackwardSm80._setup_attributes`：原布局为 `sV_layout_atom`，目标形状为 `(self.n_block_size, self.head_dim_v_padded)`，mode 顺序为 `(0, 1)`。 [flash_bwd.py 第 203 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L203)

<a id="args-87c30f874f22dc"></a> `FlashAttentionBackwardSm80._setup_attributes`：原布局为 `sdO_layout_atom`，目标形状为 `(self.m_block_size, self.head_dim_v_padded, self.num_stages_dO)`，mode 顺序为 `(0, 1, 2)`。 [flash_bwd.py 第 207 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L207)

<a id="args-506a601d90e337"></a> `FlashAttentionForwardBase._setup_attributes`：原布局为 `sK_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdim, self.num_stages)`，mode 顺序为 `(0, 1, 2)`。 [flash_fwd.py 第 218 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L218)

<a id="args-1d8a1733f0a258"></a> `FlashAttentionForwardBase._setup_attributes`：原布局为 `sO_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdimv)`，mode 顺序为 `(0, 1)`。 [flash_fwd.py 第 228 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L228)

<a id="args-131b2ad0cfa787"></a> `FlashAttentionForwardBase._setup_attributes`：原布局为 `sP_layout_atom`，目标形状为 `(self.tile_m, self.tile_n)`，mode 顺序为 `(0, 1)`。 [flash_fwd.py 第 234 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L234)

<a id="args-a34369acf96d0d"></a> `FlashAttentionForwardBase._setup_attributes`：原布局为 `sQ_layout_atom`，目标形状为 `(self.tile_m, self.tile_hdim)`，mode 顺序为 `(0, 1)`。 [flash_fwd.py 第 213 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L213)

<a id="args-934816dcfdb07a"></a> `FlashAttentionForwardBase._setup_attributes`：原布局为 `sV_layout_atom`，目标形状为 `(self.tile_n, self.tile_hdimv, self.num_stages)`，mode 顺序为 `(0, 1, 2)`。 [flash_fwd.py 第 223 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L223)

<a id="args-df8f3e600e6048"></a> `FlashAttentionForwardCombine._setup_attributes`：原布局为 `smem_layout_atom_lse`，目标形状为 `(self.max_splits, self.tile_m)`，mode 顺序为 `(0, 1)`。 [flash_fwd_combine.py 第 181 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L181)

<a id="args-e4c4b97d7ce86a"></a> `GemmSm90._make_smem_layouts`：原布局为 `a_smem_layout_atom`，目标形状为 `cute.append(a_smem_shape, ab_stage)`，mode 顺序为 `order=(0, 1, 2) if a_is_k_major else (1, 0, 2)`。 [gemm_sm90.py 第 1397 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1397)

<a id="args-c592f73e31891c"></a> `GemmSm90._make_smem_layouts`：原布局为 `b_smem_layout_atom`，目标形状为 `cute.append(b_smem_shape, ab_stage)`，mode 顺序为 `order=(0, 1, 2) if b_is_k_major else (1, 0, 2)`。 [gemm_sm90.py 第 1410 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1410)

<a id="args-f22366c074629c"></a> `GroupedQueryAttentionDecode.__call__`：原布局为 `smem_layout_atom_o`，目标形状为 `(max(blk_tile_d, mma_tile_m), mma_tile_n)`，mode 顺序为 `order=(1, 0)`。 [gqa_decode.py 第 366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L366)

<a id="args-14fac67f401720"></a> `GroupedQueryAttentionDecodePaged.__call__`：原布局为 `smem_layout_atom_o`，目标形状为 `(max(blk_tile_d, mma_tile_m), mma_tile_n)`，mode 顺序为 `order=(1, 0)`。 [gqa_decode_paged.py 第 358 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L358)

[返回cute.tile_to_shape 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
