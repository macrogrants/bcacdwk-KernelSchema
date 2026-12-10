# PORTABLE · 内核配置如何取值（42）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-00c58388395f9"></a> `ChunkDeltaRulePreScanFused.__init__`。tile 配置 `self.wh_mma_tiler` 取 `(self.BV, self.BT, self.BK)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L94)

<a id="rule-d65b244940379"></a> `ChunkDeltaRulePreScanFused.__init__`。warp 配置 `self.cuda_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L82)

<a id="rule-96e9d8f83eea7"></a> `ChunkDeltaRulePreScanFused.__init__`。warp 配置 `self.empty_warp_id` 取 `7`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L86)

<a id="rule-bcf86ee1f5e52"></a> `ChunkDeltaRulePreScanFused.__init__`。warp 配置 `self.load_warp_id` 取 `5`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L84)

<a id="rule-b7d31e1a74979"></a> `ChunkDeltaRulePreScanFused.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L83)

<a id="rule-ad58ec4bf346f"></a> `ChunkDeltaRulePreScanFused.__init__`。warp 配置 `self.store_warp_id` 取 `6`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L85)

<a id="rule-671b54b14e6da"></a> `ChunkDeltaRulePreScanFused.__init__`。寄存器数 `self.num_regs_cuda` 取 `232`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L88)

<a id="rule-9eea717bf5f56"></a> `ChunkDeltaRulePreScanFused.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * 8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L90)

<a id="rule-f3d3fa94ddb41"></a> `ChunkDeltaRulePreScanFused.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L81)

<a id="rule-3c08d67c23478"></a> `ChunkDeltaRulePreScanFused._compute_grid`。tile 配置 `num_k_tiles` 取 `(K + self.BS - 1) // self.BS`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L152)

<a id="rule-cf8bda5df73b8"></a> `ChunkDeltaRulePreScanFused._compute_grid`。tile 配置 `num_v_tiles` 取 `(V + self.BV - 1) // self.BV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L151)

<a id="rule-08f1274192bf5"></a> `ChunkDeltaRulePreScanFused.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids；非（is_he_mode）`。tile 配置 `k_col_tile` 取 `tile_idx - num_v_tiles`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L850)

<a id="rule-5b2966080084a"></a> `ChunkDeltaRulePreScanFused.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids；非（is_he_mode）`。tile 配置 `k_col_tile` 取 `tile_idx - num_v_tiles`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L953)

<a id="rule-df3a7c228e122"></a> `CollectiveInverse.blockwise_32x32_to_64x64`。warp 配置 `warp_id` 取 `cute.arch.warp_idx() % 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L259)

<a id="rule-824c4438bf75d"></a> `CollectiveInverse.run`。线程布局 `thread_idx` 取 `tidx % 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L376)

<a id="rule-addb783b2a72b"></a> `CollectiveSimulation::math_wg_simulation`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L125)

<a id="rule-c339cab8b0898"></a> `CollectiveSimulation::math_wg_simulation`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L125)

<a id="rule-0b78667e1ddf2"></a> `ColumnMajorTileInterleave`。tile 配置 `kRowsPerTile` 取 `RowsPerTile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/tile_interleaved_layout.h#L33)

<a id="rule-2b3483f92bdf7"></a> `Conv2DProblemSize.from_sizes`。步幅 `stride_h` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/shape.py#L174)

<a id="rule-f14c83d3688ed"></a> `Conv2DProblemSize.from_sizes`。步幅 `stride_w` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/shape.py#L175)

<a id="rule-f5f99ccb008d9"></a> `Conv2d.__init__`。tile 配置 `self._tile_description` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L278)

<a id="rule-92d15ee17389c"></a> `Conv2d.__init__`。tile 配置 `self._tile_description` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L282)

<a id="rule-ca52cab00c9ce"></a> `Conv2d.__init__`。tile 配置 `self._tile_description` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L282)

<a id="rule-e03b24c078fb1"></a> `Conv2d.__init__`。坐标布局 `layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L227)

<a id="rule-cebc6389c2adc"></a> `Conv2d.__init__`。坐标布局 `layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L231)

<a id="rule-9330d7d34d65b"></a> `Conv2d.__init__`。坐标布局 `layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L231)

<a id="rule-35ca6535d8452"></a> `Conv2d.__init__`。步幅 `self._stride_support` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L288)

<a id="rule-863b44dc6a412"></a> `Conv2d.__init__`。步幅 `self._stride_support` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L292)

<a id="rule-f9d61daedcad3"></a> `Conv2d.__init__`。步幅 `self._stride_support` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L292)

<a id="rule-f5f9d050c2f5b"></a> `Conv2d.__init__`。步幅 `self._swizzling_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L274)

<a id="rule-964786e28da9d"></a> `Conv2d.__init__`。步幅 `self._swizzling_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L278)

<a id="rule-a2e3c6be08eb0"></a> `Conv2d.__init__`。步幅 `self._swizzling_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L278)

<a id="rule-03eea069110bf"></a> `Conv2d._reset_operations`。坐标布局 `layout_comb` 取 `(self._layout_a, self._layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L293)

<a id="rule-9a985ba150947"></a> `Conv2d._reset_operations`。坐标布局 `layout_comb` 取 `(self._layout_a, self._layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L297)

<a id="rule-b5c3eb6fac10c"></a> `Conv2d._reset_operations`。坐标布局 `layout_comb` 取 `(self._layout_a, self._layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L297)

<a id="rule-4901c3f0a7420"></a> `Conv2d.tile_description`。分支 `isinstance(td, dict)；'cluster_shape' in td.keys()；td['cluster_shape'] != [1, 1, 1]`。cluster 配置 `td['cluster_shape']` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L359)

<a id="rule-d900b0312de9c"></a> `Conv2d.tile_description`。分支 `isinstance(td, dict)；'cluster_shape' in td.keys()；td['cluster_shape'] != [1, 1, 1]`。cluster 配置 `td['cluster_shape']` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L363)

<a id="rule-a370f805268ee"></a> `Conv2d.tile_description`。分支 `isinstance(td, dict)；'cluster_shape' in td.keys()；td['cluster_shape'] != [1, 1, 1]`。cluster 配置 `td['cluster_shape']` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L363)

<a id="rule-cb34888912ab1"></a> `Conv2dErrorTests.test_invalid_tile_description`。线程布局 `td.threadblock_shape` 取 `[17, 32, 5]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/conv2d_interface.py#L275)

<a id="rule-6901e74efaffe"></a> `Conv2dErrorTests.test_invalid_tile_description`。线程布局 `td.threadblock_shape` 取 `[17, 32, 5]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/conv2d_interface.py#L275)

<a id="rule-cff81f9ee61c4"></a> `Conv2dErrorTests.test_invalid_tile_description`。线程布局 `td.threadblock_shape` 取 `[17, 32, 5]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/interface/conv2d_interface.py#L275)

<a id="rule-f05d53d13689a"></a> `Conv2dLauncherFrontend.run`。分支 `self.conv_kind == ConvKind.Fprop`。尺寸 `tensor_A_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L284)

<a id="rule-b621e166d7b38"></a> `Conv2dLauncherFrontend.run`。分支 `self.conv_kind == ConvKind.Fprop`。尺寸 `tensor_A_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L284)

<a id="rule-95a0f3abdedfb"></a> `Conv2dLauncherFrontend.run`。分支 `self.conv_kind == ConvKind.Fprop`。尺寸 `tensor_A_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L284)

<a id="rule-071e42cd9a9d6"></a> `Conv2dLauncherFrontend.run`。分支 `self.conv_kind == ConvKind.Fprop`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L285)

<a id="rule-2e6eb861c6e59"></a> `Conv2dLauncherFrontend.run`。分支 `self.conv_kind == ConvKind.Fprop`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L285)

<a id="rule-78ab9ff1403a8"></a> `Conv2dLauncherFrontend.run`。分支 `self.conv_kind == ConvKind.Fprop`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L285)

<a id="rule-8b9a9dd74eda5"></a> `Conv2dLauncherFrontend.run`。分支 `self.conv_kind == ConvKind.Fprop`。尺寸 `tensor_C_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L286)

<a id="rule-a0fa831da9601"></a> `Conv2dLauncherFrontend.run`。分支 `self.conv_kind == ConvKind.Fprop`。尺寸 `tensor_C_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L286)

<a id="rule-ea67af90f37bc"></a> `Conv2dLauncherFrontend.run`。分支 `self.conv_kind == ConvKind.Fprop`。尺寸 `tensor_C_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L286)

<a id="rule-f504e4f9a321a"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；self.conv_kind == ConvKind.Dgrad`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L288)

<a id="rule-7539907bc577e"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；self.conv_kind == ConvKind.Dgrad`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L288)

<a id="rule-58422ce35f167"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；self.conv_kind == ConvKind.Dgrad`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L288)

<a id="rule-b539a20c81820"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；self.conv_kind == ConvKind.Dgrad`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L289)

<a id="rule-f435513248818"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；self.conv_kind == ConvKind.Dgrad`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L289)

<a id="rule-7fb3010db50f4"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；self.conv_kind == ConvKind.Dgrad`。尺寸 `tensor_B_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L289)

<a id="rule-66b9fd2238926"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；self.conv_kind == ConvKind.Dgrad`。尺寸 `tensor_C_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L290)

<a id="rule-5327b1903a8ad"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；self.conv_kind == ConvKind.Dgrad`。尺寸 `tensor_C_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L290)

<a id="rule-53a611ce2b83f"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；self.conv_kind == ConvKind.Dgrad`。尺寸 `tensor_C_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L290)

<a id="rule-3fb46ffcdd401"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；非（self.conv_kind == ConvKind.Dgrad）；self.conv_kind == ConvKind.Wgrad`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L292)

<a id="rule-3b79ccfb9c379"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；非（self.conv_kind == ConvKind.Dgrad）；self.conv_kind == ConvKind.Wgrad`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L292)

<a id="rule-f4dd58ddb8830"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；非（self.conv_kind == ConvKind.Dgrad）；self.conv_kind == ConvKind.Wgrad`。尺寸 `tensor_A_size` 取 `(ps.N, ps.K, ps.P, ps.Q)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L292)

<a id="rule-d5798aa00b6d1"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；非（self.conv_kind == ConvKind.Dgrad）；self.conv_kind == ConvKind.Wgrad`。尺寸 `tensor_B_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L293)

<a id="rule-8bcb2768b1dce"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；非（self.conv_kind == ConvKind.Dgrad）；self.conv_kind == ConvKind.Wgrad`。尺寸 `tensor_B_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L293)

<a id="rule-dc9ee0873ecbc"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；非（self.conv_kind == ConvKind.Dgrad）；self.conv_kind == ConvKind.Wgrad`。尺寸 `tensor_B_size` 取 `(ps.N, ps.C, ps.H, ps.W)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L293)

<a id="rule-a2e6debbd1f03"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；非（self.conv_kind == ConvKind.Dgrad）；self.conv_kind == ConvKind.Wgrad`。尺寸 `tensor_C_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L294)

<a id="rule-1054695794007"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；非（self.conv_kind == ConvKind.Dgrad）；self.conv_kind == ConvKind.Wgrad`。尺寸 `tensor_C_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L294)

<a id="rule-217853f29acc4"></a> `Conv2dLauncherFrontend.run`。分支 `非（self.conv_kind == ConvKind.Fprop）；非（self.conv_kind == ConvKind.Dgrad）；self.conv_kind == ConvKind.Wgrad`。尺寸 `tensor_C_size` 取 `(ps.K, ps.C, ps.R, ps.S)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L294)

<a id="rule-c0d43b1d0c6e4"></a> `Conv2dOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv2d_operation.py#L105)

<a id="rule-55a8be3564cfe"></a> `Conv2dOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv2d_operation.py#L105)

<a id="rule-fefac1a57454f"></a> `Conv2dOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp`。几何形状 `inst_shape` 取 `'%dx%dx%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/conv2d_operation.py#L528)

<a id="rule-fd27b9cfad927"></a> `Conv2dOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp`。几何形状 `inst_shape` 取 `'%dx%dx%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/conv2d_operation.py#L530)

<a id="rule-2af6fedc3ea53"></a> `Conv2dOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp`。几何形状 `inst_shape` 取 `'%dx%dx%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/conv2d_operation.py#L530)

<a id="rule-334f7c728e1e0"></a> `Conv3dOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv3d_operation.py#L87)

<a id="rule-a4561e8e446de"></a> `Conv3dOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv3d_operation.py#L87)

<a id="rule-929321e5cf24a"></a> `ConvFilterFormatTransformer`。几何形状 `CTATileShape` 取 `make_shape(Int<4 * AlignmentBytes / static_cast<int>(sizeof(Element))>{}, Int<32>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L78)

<a id="rule-5aba237db192d"></a> `ConvFilterFormatTransformer`。几何形状 `CTATileShape` 取 `make_shape(Int<4 * AlignmentBytes / static_cast<int>(sizeof(Element))>{}, Int<32>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L78)

<a id="rule-63fd0b6b5880f"></a> `ConvFilterFormatTransformer`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L83)

<a id="rule-f836b5cf88520"></a> `ConvFilterFormatTransformer`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L83)

<a id="rule-4254294a76c64"></a> `ConvFilterFormatTransformer`。线程布局 `ThreadLayout` 取 `make_layout(make_shape(Int<4>{}, Int<32>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L80)

<a id="rule-f39e49c5beaa8"></a> `ConvFilterFormatTransformer`。线程布局 `ThreadLayout` 取 `make_layout(make_shape(Int<4>{}, Int<32>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L80)

<a id="rule-90b8b09cad3f8"></a> `ConvFilterFormatTransformer`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L82)

<a id="rule-19901239c810a"></a> `ConvFilterFormatTransformer`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L82)

<a id="rule-1521baa3ba450"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 2)，前项的 else 分支`。步幅 `stride_size` 取 `size_t(num_spatial_dims) + 2u`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L543)

<a id="rule-e812d30442818"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 2)，前项的 else 分支`。步幅 `stride_size` 取 `size_t(num_spatial_dims) + 2u`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L543)

<a id="rule-dcf0fbe9ba8d9"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 2)，前项的 else 分支`。步幅 `the_stride_size` 取 `std::integral_constant<size_t, stride_size>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L544)

<a id="rule-b64495cbb92e9"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 2)，前项的 else 分支`。步幅 `the_stride_size` 取 `std::integral_constant<size_t, stride_size>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L544)

<a id="rule-3b6089f2182ec"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 2)，前项的 else 分支`。步幅 `traversal_stride_h` 取 `config.problem_size.stride_h`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L526)

<a id="rule-edc8bdf36cd1d"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 2)，前项的 else 分支`。步幅 `traversal_stride_h` 取 `config.problem_size.stride_h`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L526)

<a id="rule-e51a28323509e"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 2)，前项的 else 分支`。步幅 `traversal_stride_w` 取 `config.problem_size.stride_w`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L527)

<a id="rule-3ddd911234ce2"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 2)，前项的 else 分支`。步幅 `traversal_stride_w` 取 `config.problem_size.stride_w`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L527)

<a id="rule-ca1f4017836d6"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 3)，前项的 else 分支`。步幅 `traversal_stride_d` 取 `config.problem_size.stride_d`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L770)

<a id="rule-507a8e95ccf3e"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 3)，前项的 else 分支`。步幅 `traversal_stride_d` 取 `config.problem_size.stride_d`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L770)

<a id="rule-c5b6b774e0f87"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 3)，前项的 else 分支`。步幅 `traversal_stride_h` 取 `config.problem_size.stride_h`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L771)

<a id="rule-4b8a7c396b75a"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 3)，前项的 else 分支`。步幅 `traversal_stride_h` 取 `config.problem_size.stride_h`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L771)

<a id="rule-93729f2e51b89"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 3)，前项的 else 分支`。步幅 `traversal_stride_w` 取 `config.problem_size.stride_w`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L772)

<a id="rule-8585eb0a395a8"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 3)，前项的 else 分支`。步幅 `traversal_stride_w` 取 `config.problem_size.stride_w`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L772)

<a id="rule-cff24a886d12f"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 3)，前项的 else 分支，编译分支 defined(CUTLASS_DEBUG_TRACE_LEVEL) && (CUTLASS_DEBUG_TRACE_LEVEL > 1)`。步幅 `stride_size` 取 `size_t(num_spatial_dims) + 2u`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L808)

<a id="rule-976c097bf3ea2"></a> `ConvOperation3x::update_operator_arguments_from_configuration`。分支 `条件分支 (num_spatial_dims != 3)，前项的 else 分支，编译分支 defined(CUTLASS_DEBUG_TRACE_LEVEL) && (CUTLASS_DEBUG_TRACE_LEVEL > 1)`。步幅 `stride_size` 取 `size_t(num_spatial_dims) + 2u`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L808)

<a id="rule-1194bd5f3c22b"></a> `ConvTestbed`。缩放项 `IsPerChannelScaleEnabled` 取 `cutlass::epilogue::collective::detail::IsThreadEpilogueOpWithPerChannelScaled<FusionOp>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L175)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
