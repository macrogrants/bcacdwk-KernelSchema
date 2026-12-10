# cute.make_layout · 调用时的参数与作用域（4）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0e2e17b8440770"></a> `ChunkDeltaRuleFwdH.__call__`：`(K, T, (HV, data_B))`，`stride=(1, HV * K, (K, T * HV * K))`。 [chunk_delta_h_sm100.py 第 296 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L296)

<a id="args-9880a6e7afbff3"></a> `ChunkDeltaRuleFwdH.__call__`：`(K, V, (HV, B))`，`stride=(V, 1, (K * V, HV * K * V))`。 [chunk_delta_h_sm100.py 第 289 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L289)

<a id="args-ffb6662d380095"></a> `ChunkDeltaRuleFwdH.__call__`：`(T, K, (HV, data_B))`，`stride=(HV * K, 1, (K, T * HV * K))`。 [chunk_delta_h_sm100.py 第 273 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L273)

<a id="args-757795c78a92fb"></a> `ChunkDeltaRuleFwdH.__call__`：`(T, V, (HV, data_B))`，`stride=(HV * V, 1, (V, T * HV * V))`。 [chunk_delta_h_sm100.py 第 276 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L276)

<a id="args-dd38dc215fdcba"></a> `ChunkDeltaRuleFwdH.__call__`：`(V, K, (HV, B))`，`stride=(1, V, (K * V, HV * K * V))`。 [chunk_delta_h_sm100.py 第 292 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L292)

<a id="args-3fdbd3b38044ec"></a> `ChunkDeltaRuleFwdH.__call__`：`(V, K, (NT, HV, data_B))`，`stride=(1, V, (HV * K * V, K * V, NT * HV * K * V))`。 [chunk_delta_h_sm100.py 第 282 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L282)

<a id="args-c0a612c012bf0e"></a> `ChunkDeltaRuleFwdH.__call__`：`(V, T, (HV, data_B))`，`stride=(1, HV * V, (V, T * HV * V))`。 [chunk_delta_h_sm100.py 第 300 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L300)

<a id="args-94c41bd2c5fdf1"></a> `ChunkDeltaRuleFwdH.__call__`：`(async_copy_elems, 1)`。 [chunk_delta_h_sm100.py 第 483 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L483)

<a id="args-6b3ca2dab35e1a"></a> `ChunkDeltaRuleFwdH.__call__`：`(self.BK, 1)`。 [chunk_delta_h_sm100.py 第 491 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L491)

<a id="args-885be738284598"></a> `ChunkDeltaRuleFwdH.__call__`：`(self.BK, self.BV)`，`stride=(self.BV, 1)`。 [chunk_delta_h_sm100.py 第 502 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L502)

<a id="args-22df1687ca1bdb"></a> `ChunkDeltaRuleFwdH.__call__`：`self.cluster_shape_mnk`。 [chunk_delta_h_sm100.py 第 402 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L402)

<a id="args-1ebea2923a5d78"></a> `ChunkDeltaRuleFwdH._epilog_partition`：`1`。 [chunk_delta_h_sm100.py 第 1720 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1720)

<a id="args-b6656d971671c0"></a> `ChunkDeltaRuleFwdH._tma_partition_B`：`1`。 [chunk_delta_h_sm100.py 第 1705 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1705)

<a id="args-ea913188781425"></a> `ChunkDeltaRuleFwdH.kernel`：`(2,)`。 [chunk_delta_h_sm100.py 第 880 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L880)

<a id="args-f9770e277424e8"></a> `ChunkDeltaRuleFwdH.kernel`：`(self.BK, 1, self.gk_stage)`，`stride=(1, self.BK, self.BK)`。 [chunk_delta_h_sm100.py 第 675 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L675)

<a id="args-a24bf146912fa4"></a> `ChunkDeltaRuleFwdH.kernel`：`(self.BK, self.BV, 1)`，`stride=(self.BV, 1, self.BK * self.BV)`。 [chunk_delta_h_sm100.py 第 799 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L799)

<a id="args-408b0873be3981"></a> `ChunkDeltaRuleFwdH.kernel`：`(self.BK, self.gk_stage)`。 [chunk_delta_h_sm100.py 第 673 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L673)

<a id="args-1932b66342e3c0"></a> `ChunkDeltaRuleFwdH.kernel`：`(self.BV, self.BT)`，`stride=(1, vnew_stride_t)`。 [chunk_delta_h_sm100.py 第 1617 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1617)

<a id="args-000dc2ff9ae428"></a> `ChunkDeltaRuleMerge.__call__`：`(1, _VEC)`。 [merge.py 第 187 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L187)

<a id="args-19b6e5d4c1070d"></a> `ChunkDeltaRuleMerge.__call__`：`(_M_THR, _N_THR)`，`stride=(_N_THR, 1)`。 [merge.py 第 186 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L186)

<a id="args-55021030458d6b"></a> `ChunkDeltaRuleMerge.__call__`：`(self.K, self.BV)`，`stride=(self.BV + _PAD, 1)`。 [merge.py 第 160 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L160)

<a id="args-a3b8e8a2b07027"></a> `ChunkDeltaRuleMerge.__call__`：`(self.K, self.K)`，`stride=(self.K + _PAD, 1)`。 [merge.py 第 159 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L159)

<a id="args-bfb0d255281cf0"></a> `ChunkDeltaRuleMerge.kernel`：`(M_TILES, 4)`。 [merge.py 第 352 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L352)

<a id="args-508ce36d2f7990"></a> `ChunkDeltaRuleMerge.kernel`：`(M_TILES, N_TILES, 4)`。 [merge.py 第 335 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L335)

<a id="args-95b5de656e4029"></a> `ChunkDeltaRuleMerge.kernel`：`(N_TILES, 2)`。 [merge.py 第 356 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L356)

<a id="args-d29e26d505ed0a"></a> `ChunkDeltaRulePreScanFused.__call__`：`(K, K, (H, S_split))`，`stride=(V + K, 1, (K * (V + K), H * K * (V + K)))`。 [pre_scan.py 第 259 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L259)

<a id="args-dbbb15d7b897c4"></a> `ChunkDeltaRulePreScanFused.__call__`：`(K, T_gk, (H, Int32(1)))`，`stride=(1, H * K, (K, T_gk * H * K))`。 [pre_scan.py 第 248 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L248)

<a id="args-b3c721390da782"></a> `ChunkDeltaRulePreScanFused.__call__`：`(K, T_total, (H, Int32(1)))`，`stride=(1, H * K, (K, T_total * H * K))`。 [pre_scan.py 第 230 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L230)

<a id="args-edea731017e8b0"></a> `ChunkDeltaRulePreScanFused.__call__`：`(K, V, (H, S_split))`，`stride=(V + K, 1, (K * (V + K), H * K * (V + K)))`。 [pre_scan.py 第 252 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L252)

<a id="args-b04e1f88d88a64"></a> `ChunkDeltaRulePreScanFused.__call__`：`(S_split + 1,)`。 [pre_scan.py 第 266 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L266)

<a id="args-afa2690477b2b2"></a> `ChunkDeltaRulePreScanFused.__call__`：`(T_total, K, (H, Int32(1)))`，`stride=(H * K, 1, (K, T_total * H * K))`。 [pre_scan.py 第 234 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L234)

<a id="args-bcdfe07a7a09af"></a> `ChunkDeltaRulePreScanFused.__call__`：`(T_total, V, H)`，`stride=(H * V, 1, V)`。 [pre_scan.py 第 242 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L242)

<a id="args-0dd6ea6bb4f494"></a> `ChunkDeltaRulePreScanFused.__call__`：`(V, T_total, (H, Int32(1)))`，`stride=(1, H * V, (V, T_total * H * V))`。 [pre_scan.py 第 238 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L238)

<a id="args-cca0bc39719ef4"></a> `ChunkDeltaRulePreScanFused.__call__`：`(self.BK, 1)`。 [pre_scan.py 第 371 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L371)

<a id="args-073a8450e1af5a"></a> `ChunkDeltaRulePreScanFused.__call__`：`self.cluster_shape_mnk`。 [pre_scan.py 第 342 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L342)

<a id="args-c9a463363db718"></a> `ChunkDeltaRulePreScanFused._epilog_partition`：`1`。 [pre_scan.py 第 179 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L179)

<a id="args-abdff00a7a5bdb"></a> `ChunkDeltaRulePreScanFused._tma_partition_B`：`1`。 [pre_scan.py 第 164 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L164)

<a id="args-4133d80c4393bb"></a> `ChunkDeltaRulePreScanFused.kernel`：`(self.BK, 1, self.gk_stage)`，`stride=(1, self.BK, self.BK)`。 [pre_scan.py 第 521 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L521)

<a id="args-c1446c420e5112"></a> `ChunkDeltaRulePreScanFused.kernel`：`(self.BK, self.gk_stage)`。 [pre_scan.py 第 520 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L520)

<a id="args-fa8df6ce57d230"></a> `ChunkGlaFwdO.__call__`：`(1, async_copy_elems)`。 [fwd_o_sm100.py 第 600 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L600)

<a id="args-e6e951a0f1b733"></a> `ChunkGlaFwdO.__call__`：`(B + 1,)`。 [fwd_o_sm100.py 第 576 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L576)

<a id="args-1cd5f0188b13a7"></a> `ChunkGlaFwdO.__call__`：`(T, BT, (HV, data_B))`，`stride=(HV * BT, 1, (BT, T * HV * BT))`。 [fwd_o_sm100.py 第 346 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L346)

<a id="args-f5b3e7702972b5"></a> `ChunkGlaFwdO.__call__`：`(T, K, (H, data_B))`，`stride=(H * K, 1, (K, T * H * K))`。 [fwd_o_sm100.py 第 300 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L300)

<a id="args-d33cf8c097eb2b"></a> `ChunkGlaFwdO.__call__`：`(T, K, (HV, data_B))`，`stride=(HV * K, 1, (K, T * HV * K))`。 [fwd_o_sm100.py 第 307 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L307)

<a id="args-2164efa136b4b2"></a> `ChunkGlaFwdO.__call__`：`(T, V, (HV, data_B))`，`stride=(HV * V, 1, (V, T * HV * V))`。 [fwd_o_sm100.py 第 314 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L314)

<a id="args-f5c4b0d43376f2"></a> `ChunkGlaFwdO.__call__`：`(V, K, (h_nt_total, HV))`，`stride=(1, V, (HV * K * V, K * V))`。 [fwd_o_sm100.py 第 339 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L339)

<a id="args-997ebe6bfe96b6"></a> `ChunkGlaFwdO.__call__`：`(V, T, (data_B, HV))`，`stride=(1, HV * V, (T * HV * V, V))`。 [fwd_o_sm100.py 第 325 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L325)

<a id="args-3abf9db6ad3165"></a> `ChunkGlaFwdO.__call__`：`(total_nt, 2)`，`stride=(2, 1)`。 [fwd_o_sm100.py 第 577 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L577)

<a id="args-3e44eb63f77356"></a> `ChunkGlaFwdO.__call__`：`self.cluster_shape_mnk`。 [fwd_o_sm100.py 第 453 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L453)

<a id="args-a2cdf7214c66b0"></a> `ChunkGlaFwdO._epilog_partition`：`1`。 [fwd_o_sm100.py 第 1412 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1412)

<a id="args-c82b924039609c"></a> `ChunkGlaFwdO._epilog_partition_3d`：`1`。 [fwd_o_sm100.py 第 1390 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1390)

<a id="args-0ec6ba23da6b73"></a> `ChunkGlaFwdO._epilog_partition_varlen`：`1`。 [fwd_o_sm100.py 第 1437 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1437)

<a id="args-2b1db5830e116e"></a> `ChunkGlaFwdO._tma_partition_B`：`1`。 [fwd_o_sm100.py 第 1355 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1355)

<a id="args-2002c79502f982"></a> `ChunkGlaFwdO.kernel`：`(self.BT, self.BV)`，`stride=(o_stride_bt, 1)`。 [fwd_o_sm100.py 第 1020 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1020)

<a id="args-d99bb8149c8c75"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`(B + 1,)`。 [chunk_wy_dqkg_sm100.py 第 1035 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1035)

<a id="args-c18c069dd2e0b6"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`(BT, T, (HV, data_B))`，`stride=(1, HV * BT, (BT, T * HV * BT))`。 [chunk_wy_dqkg_sm100.py 第 565 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L565)

<a id="args-4c47f07687a4da"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`(K, V, (h_nt_total, HV))`，`stride=(V, 1, (HV * K * V, K * V))`。 [chunk_wy_dqkg_sm100.py 第 595 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L595)

<a id="args-bb31c357f022a6"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`(T, (HV, data_B))`，`stride=(HV, (1, T * HV))`。 [chunk_wy_dqkg_sm100.py 第 557 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L557)

<a id="args-64577fce9d154c"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`(T, BT, (HV, data_B))`，`stride=(HV * BT, 1, (BT, T * HV * BT))`。 [chunk_wy_dqkg_sm100.py 第 586 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L586)

<a id="args-3e8dd46f6f6a29"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`(T, K, (H, data_B))`，`stride=(H * K, 1, (K, T * H * K))`。 [chunk_wy_dqkg_sm100.py 第 531 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L531)

<a id="args-4f4572087f98d0"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`(T, K, (HV, data_B))`，`stride=(HV * K, 1, (K, T * HV * K))`。 [chunk_wy_dqkg_sm100.py 第 550 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L550)

<a id="args-3a4711b1efb05b"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`(T, V, (HV, data_B))`，`stride=(HV * V, 1, (V, T * HV * V))`。 [chunk_wy_dqkg_sm100.py 第 539 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L539)

<a id="args-3847cc0df056d2"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`(total_nt, 2)`，`stride=(2, 1)`。 [chunk_wy_dqkg_sm100.py 第 1036 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1036)

<a id="args-8d7dbf116aa662"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`self.cluster_shape_mnk`。 [chunk_wy_dqkg_sm100.py 第 807 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L807)

<a id="args-4a71316e213782"></a> `ChunkKdaBwdWyDqkgFused._epilog_partition_varlen`：`1`。 [chunk_wy_dqkg_sm100.py 第 2867 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2867)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
