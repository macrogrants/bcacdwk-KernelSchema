# SM100 · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-6505eb0e890565"></a> `ChunkDeltaRuleFwdH.__init__`。该输入/中间配置 `self.acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L149)

<a id="body-529edf89a93507"></a> `ChunkDeltaRuleFwdH.__init__`。该输入/中间配置 `self.gk_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L153)

<a id="body-d7a7721a691291"></a> `ChunkDeltaRuleFwdH.__init__`。该输入/中间配置 `self.h_out_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L147)

<a id="body-2e8cbea28e2e50"></a> `ChunkDeltaRuleFwdH.__init__`。该输入/中间配置 `self.k_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L144)

<a id="body-a999e020278cdd"></a> `ChunkDeltaRuleFwdH.__init__`。该输入/中间配置 `self.u_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L146)

<a id="body-1537ac667974ec"></a> `ChunkDeltaRuleFwdH.__init__`。该输入/中间配置 `self.vnew_store_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L148)

<a id="body-2a6f92f906e503"></a> `ChunkDeltaRuleFwdH.__init__`。该输入/中间配置 `self.w_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L145)

<a id="body-38b80750a7e49a"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.a_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L187)

<a id="body-281b3c50d8b091"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.a_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L174)

<a id="body-6b0292e6b835d0"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L167)

<a id="body-42e2ba997de016"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.g_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L171)

<a id="body-804db1e07bd304"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.g_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L184)

<a id="body-b15957689ce6b3"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.h_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L185)

<a id="body-7718fc6b28f58f"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.h_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L172)

<a id="body-0055cc9243e309"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.o_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L166)

<a id="body-3d293411c38230"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.q_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L183)

<a id="body-46599dc6b34f9f"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.q_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L170)

<a id="body-13aa75199f2725"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.v_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L186)

<a id="body-ab0e9b5caa3c5d"></a> `ChunkGlaFwdO.__init__`。该输入/中间配置 `self.v_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L173)

<a id="body-4ae4c84e9a866e"></a> `ChunkKdaBwdWyDqkgFused.__init__`。该输入/中间配置 `self.a_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L417)

<a id="body-4b7c1fef1491c9"></a> `ChunkKdaBwdWyDqkgFused.__init__`。该输入/中间配置 `self.kloop_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L416)

<a id="body-e6694e7c395591"></a> `ChunkKdaBwdWyDqkgFused.__init__`。该输入/中间配置 `self.vloop_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L415)

<a id="body-88000c997b3b58"></a> `ChunkKdaBwdWyDqkgFused.kernel`。该输入/中间配置 `a_stage_idx` 从 `(a_stage_idx + 1) % self.a_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2707)

<a id="body-30830464b09265"></a> `ChunkKdaBwdWyDqkgFused.kernel`。该输入/中间配置 `a_stage_idx` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2424)

<a id="body-5872200ba48fe2"></a> `ChunkKdaBwdWyDqkgFused.kernel`。该输入/中间配置 `vloop_stage_idx` 从 `(vloop_stage_idx + 1) % self.vloop_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1800)

<a id="body-875fcaa89b88ef"></a> `ChunkKdaBwdWyDqkgFused.kernel`。该输入/中间配置 `vloop_stage_idx` 从 `(vloop_stage_idx + 1) % self.vloop_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2349)

<a id="body-3bee70a4044c18"></a> `ChunkKdaBwdWyDqkgFused.kernel`。该输入/中间配置 `vloop_stage_idx` 从 `(vloop_stage_idx + 1) % self.vloop_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2627)

<a id="body-307fee0410246d"></a> `ChunkKdaBwdWyDqkgFused.kernel`。该输入/中间配置 `vloop_stage_idx` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1674)

<a id="body-bcd240a9fdb6b2"></a> `ChunkKdaBwdWyDqkgFused.kernel`。该输入/中间配置 `vloop_stage_idx` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2193)

<a id="body-9d5084369fb22f"></a> `ChunkKdaBwdWyDqkgFused.kernel`。该输入/中间配置 `vloop_stage_idx` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2423)

<a id="body-003fa83088e4ed"></a> `KDAChunkwise.__init__`。该输入/中间配置 `self.mv_acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L154)

<a id="body-44883675400889"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.acc_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L334)

<a id="body-cb1bfb25b61c99"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.beta_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L330)

<a id="body-b90d3b581277d6"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.epi_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L333)

<a id="body-078b5a10a5a805"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.g_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L329)

<a id="body-3819fdf2c1c7ab"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.k_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L326)

<a id="body-8b5a4af6ed1be8"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.ks_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L335)

<a id="body-277cc16102912b"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.o_inter_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L336)

<a id="body-52f9b2e697e9cb"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.o_intra_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L337)

<a id="body-ecbb0465b97317"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.o_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L328)

<a id="body-64ce485ac4b240"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.q_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L325)

<a id="body-f1a655fa47a797"></a> `KDAChunkwise._setup_attributes`。该输入/中间配置 `self.v_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L327)

<a id="body-6259f035b83449"></a> `LinearAttentionChunkwise._setup_attributes`。该输入/中间配置 `self.acc_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L253)

<a id="body-b703ae1cf0840a"></a> `LinearAttentionChunkwise._setup_attributes`。该输入/中间配置 `self.epi_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L252)

<a id="body-9b036c5ff329d7"></a> `LinearAttentionChunkwise._setup_attributes`。该输入/中间配置 `self.k_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L249)

<a id="body-c8dc327fc3ba48"></a> `LinearAttentionChunkwise._setup_attributes`。该输入/中间配置 `self.o_inter_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L254)

<a id="body-5e37709cbf9224"></a> `LinearAttentionChunkwise._setup_attributes`。该输入/中间配置 `self.o_intra_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L255)

<a id="body-12e7484776f86f"></a> `LinearAttentionChunkwise._setup_attributes`。该输入/中间配置 `self.o_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L251)

<a id="body-f9927a95ccab01"></a> `LinearAttentionChunkwise._setup_attributes`。该输入/中间配置 `self.q_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L248)

<a id="body-127b5fd7154ec5"></a> `LinearAttentionChunkwise._setup_attributes`。该输入/中间配置 `self.v_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L250)

<a id="body-a9cb7c564503ff"></a> `LinearAttentionChunkwiseDecay._setup_attributes`。该输入/中间配置 `self.acc_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L308)

<a id="body-a838f3df419684"></a> `LinearAttentionChunkwiseDecay._setup_attributes`。该输入/中间配置 `self.epi_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L307)

<a id="body-d64a0e595e43a9"></a> `LinearAttentionChunkwiseDecay._setup_attributes`。该输入/中间配置 `self.k_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L304)

<a id="body-6b0529c7d9c9e1"></a> `LinearAttentionChunkwiseDecay._setup_attributes`。该输入/中间配置 `self.kv_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L311)

<a id="body-0203e2069ee0b6"></a> `LinearAttentionChunkwiseDecay._setup_attributes`。该输入/中间配置 `self.o_inter_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L309)

<a id="body-fc5a48a9b376a9"></a> `LinearAttentionChunkwiseDecay._setup_attributes`。该输入/中间配置 `self.o_intra_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L310)

<a id="body-679651b9956258"></a> `LinearAttentionChunkwiseDecay._setup_attributes`。该输入/中间配置 `self.o_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L306)

<a id="body-c285d5220096e5"></a> `LinearAttentionChunkwiseDecay._setup_attributes`。该输入/中间配置 `self.q_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L303)

<a id="body-8bf96c42bdaec8"></a> `LinearAttentionChunkwiseDecay._setup_attributes`。该输入/中间配置 `self.v_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L305)

<a id="body-11a1a5229c38b1"></a> `LinearAttentionChunkwiseDecay.kernel`。该输入/中间配置 `k_stage_idx` 从 `(idx + k_stage_offset) % 2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1822)

<a id="body-36c3c45bc26ae4"></a> `LinearAttentionChunkwiseDecay.kernel`。该输入/中间配置 `k_stage_offset` 从 `k_stage_offset + num_chunks_wu` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1972)

<a id="body-82fb56e178689d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。该输入/中间配置 `acc_stage_index` 从 `acc_producer_state.phase ^ 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1155)

<a id="body-e31b8bdcfed861"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。该输入/中间配置 `s2t_stage_coord` 从 `(None, None, None, None, ab_consumer_state.index)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1221)

<a id="body-1e6fdd2e3b7691"></a> `Sm100CollectiveEpilogue.__init__`。该输入/中间配置 `(self.cta_tile_mnk, _)` 从 `to_blackwell_threadblock_shape(tile_description, tile_description.cluster_shape, kernel_schedule)` 得到。若变更 shape 或 stride，须按本次逻辑坐标重新核验。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm100_emitter.py#L52)

<a id="body-8192cf904aa26f"></a> `Sm100CollectiveEpilogue.__init__`。该输入/中间配置 `(self.cta_tile_mnk, _)` 从 `to_blackwell_threadblock_shape(tile_description, tile_description.cluster_shape, kernel_schedule)` 得到。若变更 shape 或 stride，须按本次逻辑坐标重新核验。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm100_emitter.py#L52)

[返回SM100 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
