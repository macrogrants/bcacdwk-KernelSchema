# PORTABLE · 内核配置如何取值（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-814b3ed30dc40"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1128)

<a id="rule-52cbd5901c37a"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1153)

<a id="rule-e5f5b59edc5cb"></a> `TestAutoAllocation.test_auto_allocation_matches_preallocated`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1276)

<a id="rule-1ffa2c4f8c298"></a> `TestAutoAllocation.test_auto_allocation_matches_preallocated`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1304)

<a id="rule-440f195f0479a"></a> `TestAutoAllocation.test_auto_allocation_mxfp4`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1169)

<a id="rule-9f1a627b12dc3"></a> `TestAutoAllocation.test_auto_allocation_mxfp4`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1195)

<a id="rule-ee07739b401e9"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。tile 配置 `num_k_tiles` 取 `(hidden_size + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1230)

<a id="rule-0420b7cd5b189"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。tile 配置 `num_k_tiles` 取 `(hidden_size + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1258)

<a id="rule-2d728215e4d77"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。tile 配置 `num_m_tiles` 取 `(batch_size + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1229)

<a id="rule-e2baff6cb92bf"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。tile 配置 `num_m_tiles` 取 `(batch_size + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1257)

<a id="rule-c43f2ec6206f8"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1210)

<a id="rule-80486dcacc5b5"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1234)

<a id="rule-801d040108a5a"></a> `TestFusedVsSeparateFP4Quantize.test_global_scale_value_consistency`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L701)

<a id="rule-fe9be02593ce1"></a> `TestFusedVsSeparateFP4Quantize.test_global_scale_value_consistency`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L741)

<a id="rule-23c3815bcc598"></a> `TestFusedVsSeparateFP4Quantize.test_mxfp4_fused_matches_separate`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L605)

<a id="rule-044a25820b458"></a> `TestFusedVsSeparateFP4Quantize.test_mxfp4_fused_matches_separate`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L647)

<a id="rule-fd1acf7fa74c1"></a> `TestFusedVsSeparateFP4Quantize.test_nvfp4_fused_matches_separate`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L500)

<a id="rule-c3c1e8d438cb0"></a> `TestFusedVsSeparateFP4Quantize.test_nvfp4_fused_matches_separate`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L544)

<a id="rule-8999053fe1ef9"></a> `TestLargeHiddenSize.test_large_hidden_mxfp4`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L830)

<a id="rule-f5940084866a0"></a> `TestLargeHiddenSize.test_large_hidden_mxfp4`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L865)

<a id="rule-1dd524df2f2f7"></a> `TestLargeHiddenSize.test_large_hidden_nvfp4`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L775)

<a id="rule-c5957fea3daa6"></a> `TestLargeHiddenSize.test_large_hidden_nvfp4`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L807)

<a id="rule-7a4b1bd63ea16"></a> `TestMoeOutputMemsetInplaceContract.test_passes_current_torch_stream_ptr_to_binding`。流配置 `SENTINEL_STREAM_PTR` 取 `1311768467463790320`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2245)

<a id="rule-03664f103744a"></a> `TestMoeSortBufferInitPoisoned.test_wrapper_with_poisoned_moe_sort_buffers`。尺寸 `tile_size` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1860)

<a id="rule-75a3cceb3a7ee"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_3d_input`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1828)

<a id="rule-3d9145c3da190"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_consistency`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1791)

<a id="rule-7f7ad544a8d13"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_large_hidden`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L2041)

<a id="rule-9d374f1068a2b"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_residual_inplace`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L2117)

<a id="rule-c27b7243baf2d"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_with_global_scale`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1885)

<a id="rule-a7632c43ff570"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_with_preallocated_tensors`。tile 配置 `num_k_tiles` 取 `(hidden_size + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1958)

<a id="rule-fdd029a42e985"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_with_preallocated_tensors`。tile 配置 `num_m_tiles` 取 `(batch_size + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1957)

<a id="rule-a6b580830b5cd"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_with_preallocated_tensors`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1941)

<a id="rule-0e14da2103fec"></a> `TestOutputBothSFLayouts.test_is_sf_swizzled_layout_ignored_when_output_both`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L2149)

<a id="rule-bc7e3d9ef515c"></a> `TestOutputBothSFLayouts.test_mxfp4_both_sf_layouts_basic`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1717)

<a id="rule-520afe668f956"></a> `TestOutputBothSFLayouts.test_nvfp4_both_sf_layouts_basic`。tile 配置 `num_k_tiles` 取 `(hidden_size + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1668)

<a id="rule-120b520a389a7"></a> `TestOutputBothSFLayouts.test_nvfp4_both_sf_layouts_basic`。tile 配置 `num_m_tiles` 取 `(batch_size + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1667)

<a id="rule-30895f3b6a401"></a> `TestOutputBothSFLayouts.test_nvfp4_both_sf_layouts_basic`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1636)

<a id="rule-e0274a4feb282"></a> `TestRMSNormFP4QuantCuteDSL.test_large_batch`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L344)

<a id="rule-027f5be27c332"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_2d`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L206)

<a id="rule-cdcd472bce75e"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_3d`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L270)

<a id="rule-e54957fd29680"></a> `TestRMSNormFP4QuantMXFP4.test_mxfp4_basic`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L401)

<a id="rule-8654fbcdf89d7"></a> `TestResidualInPlaceUpdate.test_residual_inplace_swizzled_layout`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1552)

<a id="rule-94d287176e755"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_2d`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1328)

<a id="rule-afd0d00d6b501"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_3d`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1362)

<a id="rule-76d89780fb39a"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_large_hidden`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1428)

<a id="rule-52936a8f49333"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_mxfp4`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1395)

<a id="rule-98e044ef8ee20"></a> `TestResidualInPlaceUpdate.test_residual_inplace_with_preallocated_outputs`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1508)

<a id="rule-5e851ff444cec"></a> `TestResidualInPlaceUpdate.test_residual_not_aliased_with_input`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1585)

<a id="rule-3a115e8e2f4aa"></a> `TestResidualInPlaceUpdate.test_residual_used_for_rmsnorm`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1467)

<a id="rule-de3471e4b4bb1"></a> `TestSeparateFlashInferComparison.test_fused_vs_separate`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L465)

<a id="rule-724220f74f702"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。tile 配置 `num_k_tiles` 取 `(hidden_size + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1030)

<a id="rule-0d4cb70e30db0"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。tile 配置 `num_k_tiles` 取 `(hidden_size + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1056)

<a id="rule-a962220eb4250"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。tile 配置 `num_m_tiles` 取 `(batch_size + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1029)

<a id="rule-8526eec6fa193"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。tile 配置 `num_m_tiles` 取 `(batch_size + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1055)

<a id="rule-cb1ddd40eca80"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1009)

<a id="rule-d36248d25e3e3"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1039)

<a id="rule-ec6a402805d07"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。tile 配置 `num_k_tiles` 取 `(hidden_size + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L955)

<a id="rule-c8205a5812fe6"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。tile 配置 `num_k_tiles` 取 `(hidden_size + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L985)

<a id="rule-bcbe88dc6872a"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。tile 配置 `num_m_tiles` 取 `(batch_size + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L954)

<a id="rule-1d91d1a17dea6"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。tile 配置 `num_m_tiles` 取 `(batch_size + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L984)

<a id="rule-0ad5f3c85cb6a"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L931)

<a id="rule-a687e951dc70d"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L961)

<a id="rule-cade8a98e67f4"></a> `TestTacticEnumeration.test_gemm1_tactics_match_tile_size`。cluster 配置 `expected_cluster_m` 取 `tile_size // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L366)

<a id="rule-36c5661300b0b"></a> `TestTacticEnumeration.test_gemm2_tactics_match_tile_size`。cluster 配置 `expected_cluster_m` 取 `tile_size // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L389)

<a id="rule-4f5095d1be6c9"></a> `TestVsSeparateFlashInfer.test_fused_vs_separate`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L427)

<a id="rule-8b13696b35f15"></a> `TileLoad.to_params`。tile 配置 `epi_tile` 取 `self.epi_tile_fn(gemm, gemm.epi_tile) if self.epi_tile_fn else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L603)

<a id="rule-4b19a06b00a15"></a> `TileScheduler.Params.create`。cluster 配置 `ncluster_fast` 取 `problem_shape_ncluster_mn[0] if raster_order == RasterOrder.AlongM else problem_shape_ncluster_mn[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L105)

<a id="rule-68590afb20fa9"></a> `TileScheduler.Params.create`。cluster 配置 `ncluster_slow` 取 `problem_shape_ncluster_mn[1] if raster_order == RasterOrder.AlongM else problem_shape_ncluster_mn[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L110)

<a id="rule-516f549da1bbe"></a> `TileScheduler.Params.create`。cluster 配置 `num_clusters_in_group` 取 `group_size * ncluster_slow`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L118)

<a id="rule-b8dfbbf106960"></a> `TileScheduler.Params.create`。cluster 配置 `problem_shape_ncluster_mn` 取 `(cute.ceil_div(problem_shape_ntile_mn[0], args.cluster_shape_mnk[0]), cute.ceil_div(problem_shape_ntile_mn[1], args.cluster_shape_mnk[1]))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L94)

<a id="rule-7d61d16a2e4c1"></a> `TileScheduler.Params.create`。cluster 配置 `problem_shape_ncluster_mnl` 取 `problem_shape_ncluster_mn + (args.problem_shape_ntile_mnl[2],)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L98)

<a id="rule-397c3950748bb"></a> `TileScheduler._cluster_id_to_cta_id`。分支 `const_expr(block_zero_only or cute.size(self.params.cluster_shape_mnk, loc=loc, ip=ip) == 1)`。cluster 配置 `bidx_in_cluster` 取 `(Int32(0), Int32(0))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L305)

<a id="rule-d56935b52ed45"></a> `TileScheduler._delinearize_work_idx`。tile 配置 `tile_coord_mnkl` 取 `(pid_m, pid_n, None, batch_idx)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L354)

<a id="rule-488a4ee5300e5"></a> `TileScheduler._fetch_next_work_idx`。cluster 配置 `num_persistent_clusters` 取 `cute.arch.grid_dim()[2] if const_expr(cute.size(params.cluster_shape_mnk, loc=loc, ip=ip) == 1) else cute.arch.cluster_dim()[2]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L394)

<a id="rule-53684f852e5c1"></a> `TileScheduler._fetch_next_work_idx`。分支 `非（const_expr(params.persistence_mode == PersistenceMode.STATIC)）；非（const_expr(params.persistence_mode == PersistenceMode.DYNAMIC)）；const_expr(params.persistence_mode == PersistenceMode.CLC)`。cluster 配置 `cluster_idx` 取 `(bidx // params.cluster_shape_mnk[0], bidy // params.cluster_shape_mnk[1], bidz // params.cluster_shape_mnk[2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L443)

<a id="rule-ef9e97d6f8e5e"></a> `TileScheduler._fetch_next_work_idx`。分支 `非（const_expr(params.persistence_mode == PersistenceMode.STATIC)）；非（const_expr(params.persistence_mode == PersistenceMode.DYNAMIC)）；const_expr(params.persistence_mode == PersistenceMode.CLC)`。屏障 `mbarrier_addr` 取 `self._sched_smem[None, 0].iterator + 8`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L432)

<a id="rule-ba623e8a10820"></a> `TileScheduler._swizzle_cta`。分支 `group_id % 2 == 1`。cluster 配置 `ncluster_slow` 取 `params.problem_shape_ncluster_mnl[1] if params.raster_order == RasterOrder.AlongM else params.problem_shape_ncluster_mnl[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L286)

<a id="rule-1034916614442"></a> `TileScheduler.create`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L215)

<a id="rule-99b53e8c5b752"></a> `TileScheduler.get_current_work`。tile 配置 `tile_coord_mnkl` 取 `(pid_m, pid_n, None, batch_idx)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L379)

<a id="rule-11bc118089833"></a> `TileScheduler.get_grid_shape`。分支 `非（const_expr(params.persistence_mode in [PersistenceMode.NONE, PersistenceMode.CLC])）`。cluster 配置 `num_persistent_clusters` 取 `num_persistent_ctas // num_ctas_per_cluster`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L262)

<a id="rule-fccd96fe549d1"></a> `TileScheduler.write_work_tile_to_smem`。分支 `const_expr(self._sched_smem is not None)；lane_idx < cute.size(params.cluster_shape_mnk)；非（const_expr(cute.size(params.cluster_shape_mnk) == 1)）`。cluster 配置 `bidx_in_cluster` 取 `peer_cta_rank_in_cluster % params.cluster_shape_mnk[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L487)

<a id="rule-caa1abcd05b3f"></a> `TileScheduler.write_work_tile_to_smem`。分支 `const_expr(self._sched_smem is not None)；lane_idx < cute.size(params.cluster_shape_mnk)；非（const_expr(cute.size(params.cluster_shape_mnk) == 1)）`。cluster 配置 `bidy_in_cluster` 取 `peer_cta_rank_in_cluster // params.cluster_shape_mnk[0] % params.cluster_shape_mnk[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L488)

<a id="rule-4160c2a7e7845"></a> `TileStore.to_params`。tile 配置 `epi_tile` 取 `self.epi_tile_fn(gemm, gemm.epi_tile) if self.epi_tile_fn else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L492)

<a id="rule-ca8340aafedeb"></a> `TmemOperandA.num_cols`。几何形状 `shape` 取 `layout.outer.shape if hasattr(layout, 'outer') else layout.shape`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L183)

<a id="rule-cd426dc125048"></a> `TopK._get_tiled_copy`。tile 配置 `tiler_mn` 取 `(cols_per_block, vecsize * num_blocks_N * threads_per_row)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L52)

<a id="rule-141107e8a156c"></a> `TopK._get_tiled_copy`。块配置 `cols_per_block` 取 `num_threads // threads_per_row`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L50)

<a id="rule-636ad7bf49e90"></a> `TopK._get_tiled_copy`。线程数 `num_threads` 取 `128 if N <= 16384 else 256`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L48)

<a id="rule-ba55c70d41108"></a> `TopKBackward._get_tiled_copy`。tile 配置 `tiler_mn` 取 `(cols_per_block, vecsize * num_blocks_N * threads_per_row)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L296)

<a id="rule-aa68cbe8a4305"></a> `TopKBackward._get_tiled_copy`。块配置 `cols_per_block` 取 `num_threads // threads_per_row`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L294)

<a id="rule-7c450f311d60c"></a> `TriangularTileScheduler.Params.create`。cluster 配置 `num_clusters_per_problem` 取 `cluster_m * (cluster_m + 1) // 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L628)

<a id="rule-b354bd10f1894"></a> `TriangularTileScheduler.Params.create`。cluster 配置 `problem_shape_ncluster_mn` 取 `(cute.ceil_div(problem_shape_ntile_mn[0], args.cluster_shape_mnk[0]), cute.ceil_div(problem_shape_ntile_mn[1], args.cluster_shape_mnk[1]))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L619)

<a id="rule-e917fe0fcf7f1"></a> `TriangularTileScheduler.Params.create`。cluster 配置 `problem_shape_ncluster_mnl` 取 `problem_shape_ncluster_mn + (args.problem_shape_ntile_mnl[2],)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L623)

<a id="rule-49f784242487d"></a> `TriangularTileScheduler._delinearize_work_idx`。tile 配置 `tile_coord_mnkl` 取 `(pid_m, pid_n, None, batch_idx)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L809)

<a id="rule-a0b13b8777e10"></a> `TriangularTileScheduler.create`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L673)

<a id="rule-c25bf4476ece1"></a> `TriangularTileScheduler.get_grid_shape`。cluster 配置 `clusters` 取 `(params.num_clusters_per_problem_fdd.divisor, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L706)

<a id="rule-e70b75ff013a3"></a> `TriangularTileScheduler.get_grid_shape`。分支 `非（const_expr(params.persistence_mode in [PersistenceMode.NONE, PersistenceMode.CLC])）`。cluster 配置 `num_persistent_clusters` 取 `num_persistent_ctas // num_ctas_per_cluster`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L720)

<a id="rule-aef2c2fbfd2e2"></a> `VarlenMTileScheduler.Params.create`。cluster 配置 `num_clusters_in_group` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L876)

<a id="rule-af9a4477fad6c"></a> `VarlenMTileScheduler.Params.create`。cluster 配置 `problem_shape_ncluster_mn` 取 `(None, cute.ceil_div(problem_shape_ntile_mn[1], args.cluster_shape_mnk[1]))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L853)

<a id="rule-94fc14ba1f00b"></a> `VarlenMTileScheduler.Params.create`。cluster 配置 `problem_shape_ncluster_mnl` 取 `problem_shape_ncluster_mn + (args.problem_shape_ntile_mnl[2],)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L857)

<a id="rule-ba119d25f8d76"></a> `VarlenMTileScheduler.Params.create`。分支 `const_expr(ncluster_slow is not None)`。cluster 配置 `num_clusters_in_group` 取 `group_size * ncluster_slow`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L878)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
