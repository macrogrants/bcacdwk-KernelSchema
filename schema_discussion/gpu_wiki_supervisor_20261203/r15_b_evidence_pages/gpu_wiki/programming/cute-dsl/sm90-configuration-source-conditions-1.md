# SM90 · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ff9a177968ad1"></a> `sm90_config_search`。线程数 `THREADS_PER_WG` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm90_config_search.py#L17)

<a id="rule-13b7e290a1b14"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * math.log2(math.e)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L445)

<a id="rule-b9d3458cb10de"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。MMA 组织 `self.mma_dkv_is_rs` 取 `False`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L144)

<a id="rule-320331408ff8b"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。MMA 组织 `self.num_wg_mma_SdP` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L118)

<a id="rule-ceaff37603a36"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。MMA 组织 `self.num_wg_mma_dKV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L119)

<a id="rule-fb0f7bbfc7fc4"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。MMA 组织 `self.num_wg_mma` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L120)

<a id="rule-066a523c091bf"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。坐标布局 `self.AtomLayoutMSdP` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L142)

<a id="rule-cfca988b3ffcd"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。坐标布局 `self.AtomLayoutNdKV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L143)

<a id="rule-5a6d37b0eacb9"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。寄存器数 `self.num_mma_regs_wg1` 取 `224`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L125)

<a id="rule-efa6bb64f15aa"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。寄存器数 `self.num_mma_regs_wg2` 取 `224`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L126)

<a id="rule-b4230b4a61fe7"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。线程数 `self.num_mma_threads` 取 `256`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L124)

<a id="rule-99c3c03f786e4"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。线程数 `self.num_producer_threads` 取 `32`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L123)

<a id="rule-408c2139bc42c"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L122)

<a id="rule-9bf9d8030e796"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。线程数 `self.num_threads` 取 `384`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L121)

<a id="rule-539dd10f5c984"></a> `FFPAAttnBwdDKDVSm90SplitD._get_tiled_mma`。tile 配置 `tiler_mn_SdP` 取 `(self.tile_m // atom_layout_SdP[0], self.tile_n // atom_layout_SdP[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L205)

<a id="rule-4eddceebe0536"></a> `FFPAAttnBwdDKDVSm90SplitD._get_tiled_mma`。tile 配置 `tiler_mn_dK` 取 `(self.tile_n // atom_layout_dKV[0], self.d_chunk // atom_layout_dKV[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L237)

<a id="rule-cec62af749439"></a> `FFPAAttnBwdDKDVSm90SplitD._get_tiled_mma`。tile 配置 `tiler_mn_dV` 取 `(self.tile_n // atom_layout_dKV[0], self.d_chunk // atom_layout_dKV[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L224)

<a id="rule-93d78c765c35c"></a> `FFPAAttnBwdDKDVSm90SplitD._get_tiled_mma`。坐标布局 `atom_layout_SdP` 取 `(self.AtomLayoutMSdP, self.num_wg_mma // self.AtomLayoutMSdP, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L202)

<a id="rule-861dc7ca9a38d"></a> `FFPAAttnBwdDKDVSm90SplitD._get_tiled_mma`。坐标布局 `atom_layout_dKV` 取 `(self.AtomLayoutNdKV, self.num_wg_mma // self.AtomLayoutNdKV, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L220)

<a id="rule-9822261a9c394"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg1`。几何形状 `shape_mnk_SdP` 取 `(self.tile_m, self.tile_n, self.d_chunk)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1013)

<a id="rule-ca8fa9647f12a"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg1`。几何形状 `shape_mnk_dV` 取 `(self.tile_n, self.d_chunk, self.tile_m)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1021)

<a id="rule-730be150249c6"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg2`。几何形状 `shape_mnk_SdP` 取 `(self.tile_m, self.tile_n, self.d_chunk)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1289)

<a id="rule-ea2ecc12aa35c"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg2`。几何形状 `shape_mnk_dK` 取 `(self.tile_n, self.d_chunk, self.tile_m)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1297)

<a id="rule-36fc0e77f93bf"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * math.log2(math.e)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L601)

<a id="rule-6c7b9a54bb915"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。MMA 组织 `self.mma_dkv_is_rs` 取 `False`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L154)

<a id="rule-75143ef3dbf0a"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。MMA 组织 `self.num_wg_mma_SdP` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L128)

<a id="rule-fc737c073cfb1"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。MMA 组织 `self.num_wg_mma_dKV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L129)

<a id="rule-3483b2856972a"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。MMA 组织 `self.num_wg_mma` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L130)

<a id="rule-622101920f6ed"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。tile 配置 `self.tile_hdim` 取 `384`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L105)

<a id="rule-be10ce5ee6864"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。tile 配置 `self.tile_hdimv` 取 `384`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L106)

<a id="rule-e4faf669d2360"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。坐标布局 `self.AtomLayoutMSdP` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L152)

<a id="rule-d6471145d35e2"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。坐标布局 `self.AtomLayoutNdKV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L153)

<a id="rule-a37a721a87858"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。寄存器数 `self.num_mma_regs_wg1` 取 `224`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L135)

<a id="rule-86a1814df71e0"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。寄存器数 `self.num_mma_regs_wg2` 取 `224`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L136)

<a id="rule-ed209dcb3c2e5"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。线程数 `self.num_mma_threads` 取 `256`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L134)

<a id="rule-e1b3b6f5481dd"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。线程数 `self.num_producer_threads` 取 `32`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L133)

<a id="rule-ccd5a60a410e3"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L132)

<a id="rule-6414a9c8b385b"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。线程数 `self.num_threads` 取 `384`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L131)

<a id="rule-1e84b237a09b0"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_tiled_mma`。tile 配置 `tiler_mn_SdP` 取 `(self.tile_m // atom_layout_SdP[0], self.tile_n // atom_layout_SdP[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L277)

<a id="rule-6e5c2d4480575"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_tiled_mma`。tile 配置 `tiler_mn_dK_tail` 取 `(self.tile_n // atom_layout_dKV[0], self.d_chunk_tail // atom_layout_dKV[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L333)

<a id="rule-bbd77443124b8"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_tiled_mma`。tile 配置 `tiler_mn_dK` 取 `(self.tile_n // atom_layout_dKV[0], self.d_chunk // atom_layout_dKV[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L309)

<a id="rule-cbe8cad41d682"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_tiled_mma`。tile 配置 `tiler_mn_dV_tail` 取 `(self.tile_n // atom_layout_dKV[0], self.d_chunk_tail // atom_layout_dKV[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L321)

<a id="rule-a5b44f7ea3bfa"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_tiled_mma`。tile 配置 `tiler_mn_dV` 取 `(self.tile_n // atom_layout_dKV[0], self.d_chunk // atom_layout_dKV[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L296)

<a id="rule-129427934d069"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_tiled_mma`。坐标布局 `atom_layout_SdP` 取 `(self.AtomLayoutMSdP, self.num_wg_mma // self.AtomLayoutMSdP, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L274)

<a id="rule-d53f0c4c4cf51"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_tiled_mma`。坐标布局 `atom_layout_dKV` 取 `(self.AtomLayoutNdKV, self.num_wg_mma // self.AtomLayoutNdKV, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L292)

<a id="rule-70d83a0136201"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg1`。几何形状 `shape_mnk_SdP_tail` 取 `(self.tile_m, self.tile_n, self.d_chunk_tail)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1392)

<a id="rule-1dfdba8733476"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg1`。几何形状 `shape_mnk_SdP` 取 `(self.tile_m, self.tile_n, self.d_chunk)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1388)

<a id="rule-e9aa454ea054c"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg1`。几何形状 `shape_mnk_dV_tail` 取 `(self.tile_n, self.d_chunk_tail, self.tile_m)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1414)

<a id="rule-721aa745718ac"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg1`。几何形状 `shape_mnk_dV` 取 `(self.tile_n, self.d_chunk, self.tile_m)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1406)

<a id="rule-1d788c7c85815"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`。几何形状 `shape_mnk_SdP_tail` 取 `(self.tile_m, self.tile_n, self.d_chunk_tail)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1744)

<a id="rule-69d25ee92abd1"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`。几何形状 `shape_mnk_SdP` 取 `(self.tile_m, self.tile_n, self.d_chunk)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1740)

<a id="rule-7230dd9a9d168"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`。几何形状 `shape_mnk_dK_tail` 取 `(self.tile_n, self.d_chunk_tail, self.tile_m)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1766)

<a id="rule-d9454c02678a6"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`。几何形状 `shape_mnk_dK` 取 `(self.tile_n, self.d_chunk, self.tile_m)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1758)

<a id="rule-8cb6b3970fc85"></a> `FFPAAttnBwdDQSm90SplitD.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * math.log2(math.e)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L456)

<a id="rule-1de5a5a9cf22b"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。MMA 组织 `self.num_wg_mma_SdP` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L135)

<a id="rule-de0bf0e2ce386"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。MMA 组织 `self.num_wg_mma_dQ` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L136)

<a id="rule-849848447e6fc"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。MMA 组织 `self.num_wg_mma` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L137)

<a id="rule-e4b0c0bf9ff0c"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。坐标布局 `self.AtomLayoutMSdP` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L159)

<a id="rule-35aec7ce35d21"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。坐标布局 `self.AtomLayoutMdQ` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L160)

<a id="rule-1e2ddcd5e0699"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。寄存器数 `self.num_mma_regs_wg1` 取 `216`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L144)

<a id="rule-4b47b7b9a0cd0"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。寄存器数 `self.num_mma_regs_wg2` 取 `216`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L145)

<a id="rule-416bfbaf117c2"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。线程数 `self.num_mma_threads` 取 `256`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L142)

<a id="rule-a9b731b53e350"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。线程数 `self.num_producer_threads` 取 `32`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L141)

<a id="rule-e197e404fa073"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L140)

<a id="rule-de236102f5ee7"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。线程数 `self.num_threads` 取 `384`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L139)

<a id="rule-257170651f2f0"></a> `FFPAAttnBwdDQSm90SplitD._get_tiled_mma`。tile 配置 `tiler_mn_SdP` 取 `(self.tile_m // atom_layout_SdP[0], self.tile_n // atom_layout_SdP[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L226)

<a id="rule-148ecbfff5383"></a> `FFPAAttnBwdDQSm90SplitD._get_tiled_mma`。tile 配置 `tiler_mn_dQ` 取 `(self.tile_m // atom_layout_dQ[0], self.dQ_n_half // atom_layout_dQ[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L244)

<a id="rule-b78f260e072e8"></a> `FFPAAttnBwdDQSm90SplitD._get_tiled_mma`。坐标布局 `atom_layout_SdP` 取 `(self.AtomLayoutMSdP, self.num_wg_mma // self.AtomLayoutMSdP, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L223)

<a id="rule-680e2867d1533"></a> `FFPAAttnBwdDQSm90SplitD._get_tiled_mma`。坐标布局 `atom_layout_dQ` 取 `(self.AtomLayoutMdQ, self.num_wg_mma // self.AtomLayoutMdQ, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L241)

<a id="rule-546905002172e"></a> `FFPAAttnBwdDQSm90SplitD.epilogue_dQ_half_slice`。tile 配置 `half_tile_idx` 取 `2 * d_pass + const_expr(0 if is_front_wg else 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1793)

<a id="rule-e405196d26344"></a> `FFPAAttnBwdDQSm90SplitD.load`。块配置 `n_block` 取 `n_block_max - 1 - i_n`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L822)

<a id="rule-1ec209c7d0e90"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`。几何形状 `shape_mnk_SdP` 取 `(self.tile_m, self.tile_n, self.d_chunk)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1036)

<a id="rule-399021c7ba204"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`。几何形状 `shape_mnk_dQ_half` 取 `(self.tile_m, self.dQ_n_half, self.tile_n)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1044)

<a id="rule-501d8bec99d8c"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`。块配置 `n_block` 取 `n_block_max - 1 - i_n`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1103)

<a id="rule-baa0565d7f07a"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`。几何形状 `shape_mnk_SdP` 取 `(self.tile_m, self.tile_n, self.d_chunk)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1363)

<a id="rule-a19dd6f482088"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`。几何形状 `shape_mnk_dQ_half` 取 `(self.tile_m, self.dQ_n_half, self.tile_n)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1371)

<a id="rule-9814e333b0979"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`。块配置 `n_block` 取 `n_block_max - 1 - i_n`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1435)

<a id="rule-ded5e5a59d0c0"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * math.log2(math.e)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L531)

<a id="rule-f0a37434fc8d6"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。MMA 组织 `self.num_wg_mma_SdP` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L136)

<a id="rule-8fd47a47b5c67"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。MMA 组织 `self.num_wg_mma_dQ` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L137)

<a id="rule-845c71206e549"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。MMA 组织 `self.num_wg_mma` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L138)

<a id="rule-3c3dc5e05510b"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。tile 配置 `self.tile_hdim` 取 `384`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L111)

<a id="rule-416854a659f33"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。tile 配置 `self.tile_hdimv` 取 `384`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L112)

<a id="rule-2c854d8e419cb"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。坐标布局 `self.AtomLayoutMSdP` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L160)

<a id="rule-fbd73c81c8866"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。坐标布局 `self.AtomLayoutMdQ` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L161)

<a id="rule-8cd8bbda0346f"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。寄存器数 `self.num_mma_regs_wg1` 取 `216`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L145)

<a id="rule-3603df54e727c"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。寄存器数 `self.num_mma_regs_wg2` 取 `216`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L146)

<a id="rule-3591703fc4a7d"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。线程数 `self.num_mma_threads` 取 `256`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L143)

<a id="rule-e43ac734454a9"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。线程数 `self.num_producer_threads` 取 `32`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L142)

<a id="rule-7c8444714f31e"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L141)

<a id="rule-81c5283008ad0"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。线程数 `self.num_threads` 取 `384`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L140)

<a id="rule-4857d5c0446c7"></a> `FFPAAttnBwdDQSm90SplitDD384._get_tiled_mma`。tile 配置 `tiler_mn_SdP` 取 `(self.tile_m // atom_layout_SdP[0], self.tile_n // atom_layout_SdP[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L267)

<a id="rule-d19e5ff4dd791"></a> `FFPAAttnBwdDQSm90SplitDD384._get_tiled_mma`。tile 配置 `tiler_mn_dQ` 取 `(self.tile_m // atom_layout_dQ[0], self.dQ_n_half // atom_layout_dQ[1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L285)

<a id="rule-3b1800728b3e8"></a> `FFPAAttnBwdDQSm90SplitDD384._get_tiled_mma`。坐标布局 `atom_layout_SdP` 取 `(self.AtomLayoutMSdP, self.num_wg_mma // self.AtomLayoutMSdP, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L264)

<a id="rule-fc754b511166f"></a> `FFPAAttnBwdDQSm90SplitDD384._get_tiled_mma`。坐标布局 `atom_layout_dQ` 取 `(self.AtomLayoutMdQ, self.num_wg_mma // self.AtomLayoutMdQ, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L282)

<a id="rule-b8bb3b6dc8f2a"></a> `FFPAAttnBwdDQSm90SplitDD384.load`。块配置 `n_block` 取 `n_block_max - 1 - i_n`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L956)

<a id="rule-ee36efd81cb56"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`。几何形状 `shape_mnk_SdP_tail` 取 `(self.tile_m, self.tile_n, self.d_chunk_tail)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1216)

<a id="rule-519d9f2a94482"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`。几何形状 `shape_mnk_SdP` 取 `(self.tile_m, self.tile_n, self.d_chunk)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1212)

<a id="rule-2b79cdbce5e54"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`。几何形状 `shape_mnk_dQ_half` 取 `(self.tile_m, self.dQ_n_half, self.tile_n)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1224)

<a id="rule-1f92549c22cf3"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`。块配置 `n_block` 取 `n_block_max - 1 - i_n`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1283)

[返回SM90 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-907c823e8)
