# PORTABLE · 输入与测试条件（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-20985112ee8af"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_3d`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1353)

<a id="rule-6aa10fd6a229b"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_3d`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1356)

<a id="rule-ae750f4f4a1bc"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_3d`。测试把 `'hidden_size'` 轮换为 `[256, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1355)

<a id="rule-9783a00f7ee01"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_3d`。测试把 `'seq_len'` 轮换为 `[16, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1354)

<a id="rule-5a45e7a2eda83"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_large_hidden`。测试把 `'batch_size'` 轮换为 `[1, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1420)

<a id="rule-b250efdd548ab"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_large_hidden`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1422)

<a id="rule-6d2068b54fb54"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_large_hidden`。测试把 `'hidden_size'` 轮换为 `[16384, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1421)

<a id="rule-14452cc90ef03"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_mxfp4`。测试把 `'batch_size'` 轮换为 `[1, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1387)

<a id="rule-62055e55c7dbc"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_mxfp4`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1389)

<a id="rule-7475ba160f51d"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_mxfp4`。测试把 `'hidden_size'` 轮换为 `[256, 1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1388)

<a id="rule-b047326032a03"></a> `TestResidualInPlaceUpdate.test_residual_inplace_with_preallocated_outputs`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1501)

<a id="rule-3803e111e0707"></a> `TestResidualInPlaceUpdate.test_residual_inplace_with_preallocated_outputs`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1502)

<a id="rule-92b1c131bafda"></a> `TestResidualInPlaceUpdate.test_residual_used_for_rmsnorm`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1453)

<a id="rule-4f5be7be29e6a"></a> `TestResidualInPlaceUpdate.test_residual_used_for_rmsnorm`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1454)

<a id="rule-57765208f6d65"></a> `TestSeparateFlashInferComparison.test_fused_vs_separate`。测试把 `'batch_size'` 轮换为 `[4, 16, 128, 512, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L450)

<a id="rule-91e8202e72063"></a> `TestSeparateFlashInferComparison.test_fused_vs_separate`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L452)

<a id="rule-da2eb26ef4077"></a> `TestSeparateFlashInferComparison.test_fused_vs_separate`。测试把 `'hidden_size'` 轮换为 `[256, 512, 1024, 1536, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L451)

<a id="rule-16564c7ddd498"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L999)

<a id="rule-b290b7fc34448"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1029)

<a id="rule-ac5e6c331572f"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1001)

<a id="rule-5065487bda7bf"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1031)

<a id="rule-0a43b3bb25905"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。测试把 `'hidden_size'` 轮换为 `[512, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1000)

<a id="rule-17091bfe835cc"></a> `TestSwizzledScaleFactors.test_mxfp4_swizzled_vs_unswizzled`。测试把 `'hidden_size'` 轮换为 `[512, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1030)

<a id="rule-f7ff1ff9e9b2f"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L921)

<a id="rule-de40665c1ec9a"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L951)

<a id="rule-36b3a591e9f31"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L923)

<a id="rule-b518568bc7b9a"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L953)

<a id="rule-ab21b3080a7f0"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。测试把 `'hidden_size'` 轮换为 `[512, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L922)

<a id="rule-f6b9efc0d98f4"></a> `TestSwizzledScaleFactors.test_nvfp4_swizzled_vs_unswizzled`。测试把 `'hidden_size'` 轮换为 `[512, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L952)

<a id="rule-a975cec6d702a"></a> `TestTacticEnumeration.test_all_moe_tactics_pair_gemm1_and_gemm2_consistently`。断言要求 `gemm1_cluster_m` 等于 `gemm2_cluster_m` 等于 `tile_size // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L422)

<a id="rule-5a512279c743a"></a> `TestTacticEnumeration.test_all_moe_tactics_pair_gemm1_and_gemm2_consistently`。断言要求 `gemm1_mma_m` 等于 `gemm2_mma_m` 等于 `tile_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L417)

<a id="rule-17c3472af4927"></a> `TestTacticEnumeration.test_all_moe_tactics_pair_gemm1_and_gemm2_consistently`。断言要求 `len(ALL_MOE_TACTICS)` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L411)

<a id="rule-d7f961bde6db5"></a> `TestTacticEnumeration.test_gemm1_tactics_match_tile_size`。断言要求 `cluster_shape_mn[0]` 等于 `expected_cluster_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L372)

<a id="rule-e8d5333717605"></a> `TestTacticEnumeration.test_gemm1_tactics_match_tile_size`。断言要求 `len(tactics)` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L365)

<a id="rule-87da7c729e9eb"></a> `TestTacticEnumeration.test_gemm1_tactics_match_tile_size`。断言要求 `mma_tiler_mn[0]` 等于 `tile_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L368)

<a id="rule-4c720cc6abd25"></a> `TestTacticEnumeration.test_gemm1_tactics_match_tile_size`。测试把 `'tile_size'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L357)

<a id="rule-cf45b92813f1a"></a> `TestTacticEnumeration.test_gemm2_tactics_match_tile_size`。断言要求 `cluster_shape_mn[0]` 等于 `expected_cluster_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L395)

<a id="rule-27cbcb9f1a892"></a> `TestTacticEnumeration.test_gemm2_tactics_match_tile_size`。断言要求 `len(tactics)` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L388)

<a id="rule-964ae2f4c946f"></a> `TestTacticEnumeration.test_gemm2_tactics_match_tile_size`。断言要求 `mma_tiler_mn[0]` 等于 `tile_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L391)

<a id="rule-b5828019a6722"></a> `TestTacticEnumeration.test_gemm2_tactics_match_tile_size`。测试把 `'tile_size'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L378)

<a id="rule-8a93cb6e5c673"></a> `TestVsSeparateFlashInfer.test_fused_vs_separate`。测试把 `'batch_size'` 轮换为 `[4, 16, 128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L411)

<a id="rule-3a22d5d86af13"></a> `TestVsSeparateFlashInfer.test_fused_vs_separate`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L413)

<a id="rule-9c38f064eb2b0"></a> `TestVsSeparateFlashInfer.test_fused_vs_separate`。测试把 `'hidden_size'` 轮换为 `[256, 512, 1024, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L412)

<a id="rule-886a3ce07b43f"></a> `TileLoad.begin`。断言要求 `ctx.tRS_rD_layout` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L672)

<a id="rule-3857cf594258d"></a> `TileLoad.begin`。断言要求 `gemm.arch` 属于 `(90, 100, 120)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L671)

<a id="rule-1cee855b8b05c"></a> `TileScheduler.Params.create`。分支 `const_expr(args.persistence_mode == PersistenceMode.DYNAMIC)`。断言要求 `args.tile_count_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L120)

<a id="rule-0332aae3c7d1f"></a> `TileScheduler._init_clc_mbarrier`。断言要求 `cute.size(sched_smem, mode=[0])` 至少为 `12`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L175)

<a id="rule-77cdb24603c94"></a> `TileScheduler.create`。分支 `const_expr(params.persistence_mode in [PersistenceMode.STATIC, PersistenceMode.DYNAMIC, PersistenceMode.CLC])`。断言要求 `sched_smem` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L220)

<a id="rule-a7a940c1043cc"></a> `TileScheduler.create`。分支 `const_expr(params.persistence_mode in [PersistenceMode.STATIC, PersistenceMode.DYNAMIC, PersistenceMode.CLC])`。断言要求 `scheduler_pipeline` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L221)

<a id="rule-fd6096ca6538a"></a> `TmemOperandA._physical_A`。断言要求 `self.mma.A` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L153)

<a id="rule-397d536e0cd0b"></a> `TmemOperandA._physical_A`。分支 `self.mma.swap_AB`。断言要求 `self.mma.B` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L151)

<a id="rule-f8ecd10f6a213"></a> `TmemOperandA.num_cols`。断言要求 `A` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L175)

<a id="rule-733e26b9f519c"></a> `TmemOperandA.view`。断言要求 `A` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L188)

<a id="rule-ad3160052d126"></a> `TmemOperandA.view`。分支 `cta_group == 2`。断言要求 `rows` 属于 `(64, 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L194)

<a id="rule-58f8b792d44f0"></a> `TmemStruct.__init__`。断言要求 `num_cols` 不超过 `max_cols`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L262)

<a id="rule-27f6c2a984fa7"></a> `TopK.__call__`。断言要求 `mIndices.element_type` 等于 `Int32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L68)

<a id="rule-29aca6e838e0c"></a> `TopK.__call__`。断言要求 `mValues.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L67)

<a id="rule-96b4f7c772caf"></a> `TopK.__call__`。断言要求 `mX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L66)

<a id="rule-cf6b567506512"></a> `TopK.__init__`。断言要求 `N` 不超过 `4096`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L36)

<a id="rule-dbce7c3591dc4"></a> `TopK.__init__`。断言要求 `N` 等于 `2 ** int(math.log2(N))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L33)

<a id="rule-5159b13139b15"></a> `TopK.__init__`。断言要求 `k` 不超过 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L35)

<a id="rule-419c8f5798b25"></a> `TopK.__init__`。断言要求 `k` 等于 `2 ** int(math.log2(k))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L34)

<a id="rule-38a7c2bbca1b6"></a> `TopK.kernel`。断言要求 `self.k % vecsize_out` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L137)

<a id="rule-82266e0ed86a2"></a> `TopKBackward.__call__`。断言要求 `mIndices.element_type` 等于 `Int32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L314)

<a id="rule-9677b442747eb"></a> `TopKBackward.__call__`。断言要求 `mdValues.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L311)

<a id="rule-2d3571e48bf82"></a> `TopKBackward.__call__`。分支 `const_expr(mValues is not None)`。断言要求 `mValues.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L313)

<a id="rule-c8dcb9665d095"></a> `TopKBackward.__init__`。断言要求 `k` 不超过 `32768`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L283)

<a id="rule-183ae751faec7"></a> `TopKBackward.__init__`。断言要求 `k` 不超过 `N`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L282)

<a id="rule-27b3d10566e65"></a> `TopKBackward._get_tiled_copy`。断言要求 `N % vecsize` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L291)

<a id="rule-436418c218737"></a> `TriangularTileScheduler.Params.create`。断言要求 `args.cluster_shape_mnk[2]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L617)

<a id="rule-c08ebddb488bb"></a> `TriangularTileScheduler.Params.create`。分支 `const_expr(args.persistence_mode == PersistenceMode.DYNAMIC)`。断言要求 `args.tile_count_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L633)

<a id="rule-50567199df6db"></a> `TriangularTileScheduler.create`。分支 `const_expr(params.persistence_mode in [PersistenceMode.STATIC, PersistenceMode.DYNAMIC, PersistenceMode.CLC])`。断言要求 `sched_smem` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L678)

<a id="rule-36a4010fdddac"></a> `TriangularTileScheduler.create`。分支 `const_expr(params.persistence_mode in [PersistenceMode.STATIC, PersistenceMode.DYNAMIC, PersistenceMode.CLC])`。断言要求 `scheduler_pipeline` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L679)

<a id="rule-b70b7023cf440"></a> `VarlenMTileScheduler.Params.create`。分支 `const_expr(args.persistence_mode == PersistenceMode.DYNAMIC)`。断言要求 `args.tile_count_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L880)

<a id="rule-93e86ab429861"></a> `VarlenMTileScheduler._delinearize_work_idx`。断言要求 `bidz` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1086)

<a id="rule-043d03aa4fb76"></a> `VarlenMTileScheduler._swizzle_cta`。分支 `非（const_expr(params.group_size_fdd is not None and params.group_size_tail_fdd is not None)）`。断言要求 `params.raster_order` 等于 `RasterOrder.AlongM`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1037)

<a id="rule-dabd39cc597b3"></a> `VarlenMTileScheduler._swizzle_cta`。分支 `非（const_expr(params.num_clusters_in_group_fdd is not None)）`。断言要求 `params.raster_order` 等于 `RasterOrder.AlongN`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1021)

<a id="rule-eac88f37f29d7"></a> `VarlenMTileScheduler.create`。分支 `const_expr(params.persistence_mode in [PersistenceMode.STATIC, PersistenceMode.DYNAMIC, PersistenceMode.CLC])`。断言要求 `sched_smem` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L965)

<a id="rule-ad067ea63fb88"></a> `VarlenMTileScheduler.create`。分支 `const_expr(params.persistence_mode in [PersistenceMode.STATIC, PersistenceMode.DYNAMIC, PersistenceMode.CLC])`。断言要求 `scheduler_pipeline` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L966)

<a id="rule-d983be6af01e8"></a> `VarlenManager.to_underlying_arguments`。断言要求 以下条件不成立（（`args.mCuSeqlensM` 对象不同于 `None`） 且 （`args.mCuSeqlensK` 对象不同于 `None`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L62)

<a id="rule-d70e7c956c776"></a> `WorkTileInfo.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `5`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L99)

<a id="rule-eb732bb90a434"></a> `WorkTileInfo.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `5`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L28)

<a id="rule-16f987bcc2d5f"></a> `WorkTileInfo.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `5`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L76)

<a id="rule-66371056d1432"></a> `_Pointer.__init__`。断言要求 `int(self._pointer) % self._assumed_align` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L246)

<a id="rule-a276178cac1ce"></a> `_Pointer.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L263)

<a id="rule-3efa4b851adb0"></a> `_Pointer.verify`。返回 `True` 的分支条件为 （`expected_py_type` 对象是 `Pointer`） 或 （（`isinstance(expected_py_type, ir.Value)`） 且 （`expected_py_type.ty` 对象是 `Pointer`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L292)

<a id="rule-fd6c826c9ba35"></a> `_apply_rotary_qkv_inplace`。分支 `qkv.dim() == 5`。断言要求 `three` 等于 `3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L627)

<a id="rule-22490d4f9a36c"></a> `_apply_rotary_qkv_inplace`。分支 `非（qkv.dim() == 5）`。断言要求 `qkv.dim()` 等于 `4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L661)

<a id="rule-9cae5f03e6476"></a> `_apply_rotary_qkv_inplace`。分支 `非（qkv.dim() == 5）`。断言要求 `qkv.shape[2]` 等于 `num_heads_q + 2 * num_heads_k`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L663)

<a id="rule-201a5b8d0853a"></a> `_as_cute_dsl_workspace_i8`。抛出 `ValueError` 的分支条件为 `workspace_buffer.dtype` 不属于 `(torch.int8, torch.uint8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L91)

<a id="rule-6ffccf3dc5617"></a> `_as_cute_dsl_workspace_i8`。抛出 `ValueError` 的分支条件为 以下条件不成立（`workspace_buffer.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L96)

<a id="rule-62dee201edfba"></a> `_backward_impl_for_device`。抛出 `NotImplementedError` 的分支条件为 `major` 小于 `8`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L221)

<a id="rule-102075f53cab2"></a> `_build_cudnn_graph`。断言要求 `cudnn` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/bench_utils.py#L81)

<a id="rule-341a827f5fd4e"></a> `_build_cudnn_graph`。断言要求 `cudnn` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/bench_utils.py#L128)

<a id="rule-d7c83c98e935b"></a> `_bwd_cute_torch_op`。抛出 `NotImplementedError` 的分支条件为 （`storage_dtype` 对象不同于 `None`） 且 （`backward_impl` 对象不同于 `_ffpa_attn_backward_sm80`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L628)

<a id="rule-393221c496196"></a> `_bwd_preprocess`。分支 `row_max is not None`。断言要求 `scale_p` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1229)

<a id="rule-04ca61cde9121"></a> `_canonicalize_cute_tensor_index`。抛出 `ValueError` 的分支条件为 `ellipsis_count` 大于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor_indexing.py#L71)

<a id="rule-180225fccc25b"></a> `_canonicalize_cute_tensor_index`。抛出 `ValueError` 的分支条件为 `isinstance(idx, slice)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor_indexing.py#L65)

<a id="rule-e629f1f8f904e"></a> `_canonicalize_cute_tensor_index`。抛出 `ValueError` 的分支条件为 （`ellipsis_count`） 且 （`fill_modes` 小于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor_indexing.py#L79)

<a id="rule-243ddf6ea297d"></a> `_check_and_expand_block`。抛出 `ValueError` 的分支条件为 `cnt is None` 不等于 `idx is None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L231)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
