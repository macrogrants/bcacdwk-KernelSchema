# SM90 · 内核配置如何取值（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-23cfba0c6e0f7"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L505)

<a id="rule-f1c03864a7efc"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L505)

<a id="rule-48099f3672515"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L505)

<a id="rule-24d09be000d64"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L501)

<a id="rule-8e199641f16db"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L501)

<a id="rule-d085a7b96f3c7"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L501)

<a id="rule-a217d8fb0e182"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L501)

<a id="rule-55b359f6e6759"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `WarpgroupTileNum` 取 `size<0>(SmemLayoutB{}) / WarpgroupTileSize`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L525)

<a id="rule-85c870013a722"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `WarpgroupTileNum` 取 `size<0>(SmemLayoutB{}) / WarpgroupTileSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L525)

<a id="rule-9f1fbd5ba7ce0"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `WarpgroupTileNum` 取 `size<0>(SmemLayoutB{}) / WarpgroupTileSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L525)

<a id="rule-1ce03a57699e8"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `WarpgroupTileNum` 取 `size<0>(SmemLayoutB{}) / WarpgroupTileSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L525)

<a id="rule-e44073de3ea22"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L504)

<a id="rule-664717393436f"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L504)

<a id="rule-05d0317d7cee8"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L504)

<a id="rule-a144fdf4b6007"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L504)

<a id="rule-5ff7c11dbc59e"></a> `AsyncTranspositionOperandB_1BElementB`。线程数 `WarpThreadShapeK` 取 `NumThreadsPerWarp / WarpThreadShapeN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L509)

<a id="rule-5706720e323c3"></a> `AsyncTranspositionOperandB_1BElementB`。线程数 `WarpThreadShapeK` 取 `NumThreadsPerWarp / WarpThreadShapeN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L509)

<a id="rule-62edcafb42383"></a> `AsyncTranspositionOperandB_1BElementB`。线程数 `WarpThreadShapeK` 取 `NumThreadsPerWarp / WarpThreadShapeN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L509)

<a id="rule-e09baac303671"></a> `AsyncTranspositionOperandB_1BElementB`。线程数 `WarpThreadShapeK` 取 `NumThreadsPerWarp / WarpThreadShapeN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L509)

<a id="rule-4c2d82ca8bc46"></a> `AsyncTranspositionOperandB_1BElementB`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L508)

<a id="rule-a497f6fb0697d"></a> `AsyncTranspositionOperandB_1BElementB`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L508)

<a id="rule-fbb236361a397"></a> `AsyncTranspositionOperandB_1BElementB`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L508)

<a id="rule-3cc3c82d1b075"></a> `AsyncTranspositionOperandB_1BElementB`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L508)

<a id="rule-369f94683a6e6"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。几何形状 `WarpTileShape` 取 `make_shape(Int<WarpTileSize>(), Int<WarpTileSize>())`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L597)

<a id="rule-2a3cf8c8b079e"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。几何形状 `WarpTileShape` 取 `make_shape(Int<WarpTileSize>(), Int<WarpTileSize>())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L597)

<a id="rule-d976086bcd2b8"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。几何形状 `WarpTileShape` 取 `make_shape(Int<WarpTileSize>(), Int<WarpTileSize>())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L597)

<a id="rule-81b5b5d973acb"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。几何形状 `WarpTileShape` 取 `make_shape(Int<WarpTileSize>(), Int<WarpTileSize>())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L597)

<a id="rule-2f34661759323"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L621)

<a id="rule-b6bad953bd7d1"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L621)

<a id="rule-1896f2c5e96a5"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L621)

<a id="rule-1690ce7a54c0f"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L621)

<a id="rule-0b3e116e03311"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。线程布局 `WarpThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<WarpThreadShapeK>{}))`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L555)

<a id="rule-006f4ee92a1ee"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。线程布局 `WarpThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<WarpThreadShapeK>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L555)

<a id="rule-eeea7c1f4504f"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。线程布局 `WarpThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<WarpThreadShapeK>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L555)

<a id="rule-65ebdb7f30dbf"></a> `AsyncTranspositionOperandB_1BElementB::operator()`。线程布局 `WarpThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<WarpThreadShapeK>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L555)

<a id="rule-5822b481ab316"></a> `BF16MMASelector::select_mma`。MMA 组织 `kGMMAMajorA` 取 `to_sm90_major<kMajorA>()`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/mma/sm90.cuh#L107)

<a id="rule-8eaf347a23943"></a> `BF16MMASelector::select_mma`。MMA 组织 `kGMMAMajorB` 取 `to_sm90_major<kMajorB>()`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/mma/sm90.cuh#L108)

<a id="rule-e34cf7089f369"></a> `CPDeltaRuleFixupSm90.__init__`。tile 配置 `self.k_tiles` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1784)

<a id="rule-d30d4e7a0f56b"></a> `CPDeltaRuleFixupSm90.__init__`。tile 配置 `self.num_col_tiles` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1781)

<a id="rule-377c71fbf3828"></a> `CPDeltaRuleFixupSm90.__init__`。tile 配置 `self.num_row_tiles` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1782)

<a id="rule-73770d496471e"></a> `CPDeltaRuleFixupSm90.__init__`。tile 配置 `self.num_tiles` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1783)

<a id="rule-e7d4be60d88c8"></a> `CPDeltaRuleFixupSm90.__init__`。warp 数 `self.num_warps` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1778)

<a id="rule-7f85434e7fe2b"></a> `CPDeltaRuleFixupSm90.__init__`。块配置 `self.min_blocks_per_mp` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1785)

<a id="rule-38d61fe0b78a8"></a> `CPDeltaRuleFixupSm90.__init__`。线程数 `self.threads_per_cta` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1777)

<a id="rule-3a1f6cd02092e"></a> `CPDeltaRuleFixupSm90.get_register_requirement`。寄存器项 `registers_per_thread` 取 `round_down(64 * 1024 // min_blocks_per_multiprocessor, max_threads_per_block * reg_alloc_granularity) // max_threads_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1763)

<a id="rule-5fc6efcbee2e8"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`。warp 配置 `warp_idx` 取 `math_tidx // 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1891)

<a id="rule-abe3d871e243c"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`。数据类型 `dtype_bytes` 取 `self.dtype.width // 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1230)

<a id="rule-c9bf54d42929d"></a> `CPDeltaRuleMNPrecomputeSm90.get_register_requirements`。寄存器项 `load_registers` 取 `40 - 2 * reg_alloc_granularity`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L577)

<a id="rule-9458daa9d4b18"></a> `CPDeltaRuleMNPrecomputeSm90.get_register_requirements`。寄存器项 `total_registers` 取 `round_down(64 * 1024 // min_blocks_per_multiprocessor, max_threads_per_block * reg_alloc_granularity) // threads_per_warp_group`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L578)

<a id="rule-27c54d0afe1a3"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。参与组或分组 `NUM_LOAD_WARP_GROUPS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1307)

<a id="rule-ff640c7858d77"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。参与组或分组 `NUM_MMA_WARP_GROUPS` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1308)

<a id="rule-595ba595d38a7"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。块配置 `MIN_BLOCKS_PER_MP` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1310)

<a id="rule-ccdcf5535dca3"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。块配置 `num_blocks` 取 `(valid_chunk_len + self.BLK - 1) // self.BLK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1339)

<a id="rule-610d277b6bc84"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。块配置 `t_blocks_per_cp_chunk` 取 `(chunk_len + self.BLK - 1) // self.BLK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1340)

<a id="rule-7783847b13dd3"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。线程数 `MAX_THREADS_PER_BLOCK` 取 `(NUM_LOAD_WARP_GROUPS + NUM_MMA_WARP_GROUPS) * THREADS_PER_WARP_GROUP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1311)

<a id="rule-84e75fd2c22a2"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。线程数 `THREADS_PER_WARP_GROUP` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1309)

<a id="rule-68a161531cff8"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`。分支 `非（cutlass.const_expr(is_transfer)）`。块配置 `block_tok` 取 `blk * self.BLK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L697)

<a id="rule-09c8c9415174e"></a> `CPDeltaRuleMNPrecomputeSm90.run_math_role`。块配置 `block_start` 取 `blk * self.BLK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1119)

<a id="rule-69a93633f1f26"></a> `CPDeltaRulePrefillSm90.__call__`。数据类型 `dtype_bytes` 取 `self.dtype.width // 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3112)

<a id="rule-03c97551c33aa"></a> `CPDeltaRulePrefillSm90.kernel`。参与组或分组 `NUM_AUX_MMA_WARP_GROUPS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3233)

<a id="rule-cdcf928cfc4d1"></a> `CPDeltaRulePrefillSm90.kernel`。参与组或分组 `NUM_LOAD_WARP_GROUPS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3231)

<a id="rule-5b4ea3f55a699"></a> `CPDeltaRulePrefillSm90.kernel`。参与组或分组 `NUM_STATE_MMA_WARP_GROUPS` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3232)

<a id="rule-7b92d329f8f3e"></a> `CPDeltaRulePrefillSm90.kernel`。参与组或分组 `WARPS_PER_WARP_GROUP` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3235)

<a id="rule-9e9afed244c53"></a> `CPDeltaRulePrefillSm90.kernel`。块配置 `MIN_BLOCKS_PER_MP` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3236)

<a id="rule-3d4dba63064e9"></a> `CPDeltaRulePrefillSm90.kernel`。块配置 `num_blocks` 取 `(valid_chunk_len + self.BLK_KV - 1) // self.BLK_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3271)

<a id="rule-0eeae2a23d617"></a> `CPDeltaRulePrefillSm90.kernel`。块配置 `t_blocks_per_cp_chunk` 取 `(chunk_len + self.BLK_KV - 1) // self.BLK_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3272)

<a id="rule-c8fc8a9674b85"></a> `CPDeltaRulePrefillSm90.kernel`。线程数 `MAX_THREADS_PER_BLOCK` 取 `(NUM_LOAD_WARP_GROUPS + NUM_STATE_MMA_WARP_GROUPS + NUM_AUX_MMA_WARP_GROUPS) * THREADS_PER_WARP_GROUP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3237)

<a id="rule-b4e091fb37e07"></a> `CPDeltaRulePrefillSm90.kernel`。线程数 `THREADS_PER_WARP_GROUP` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3234)

<a id="rule-4c0e61b09db0d"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。块配置 `block_idx_in_seq` 取 `bx // num_sab_heads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L290)

<a id="rule-8d4ab9f749f5f"></a> `CollectiveAllReduceMulticastWarpSpecialized`。线程布局 `ThreadCount` 取 `ThreadCount_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L37)

<a id="rule-002d142ae70d9"></a> `CollectiveAllReduceMulticastWarpSpecialized::get_reduce_tile`。尺寸 `MaxTileSize` 取 `R * ThreadCount`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L47)

<a id="rule-1f336dffe74d2"></a> `CollectiveAllReduceMulticastWarpSpecialized::get_reduce_tile`。分支 `条件分支 (is_m_major)`。tile 配置 `ReduceTileM` 取 `size<0>(TileShape{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L50)

<a id="rule-016297ee1646b"></a> `CollectiveAllReduceMulticastWarpSpecialized::get_reduce_tile`。分支 `条件分支 (is_m_major)`。tile 配置 `ReduceTileN` 取 `cute::min(size<1>(TileShape{}), MaxTileSize / ReduceTileM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L53)

<a id="rule-f11459dd25e74"></a> `CollectiveAllReduceMulticastWarpSpecialized::get_reduce_tile`。分支 `条件分支 (is_m_major)，前项的 else 分支`。tile 配置 `ReduceTileM` 取 `cute::min(size<0>(TileShape{}), MaxTileSize / ReduceTileN)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L59)

<a id="rule-4142538defa42"></a> `CollectiveAllReduceMulticastWarpSpecialized::get_reduce_tile`。分支 `条件分支 (is_m_major)，前项的 else 分支`。tile 配置 `ReduceTileN` 取 `size<1>(TileShape{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L56)

<a id="rule-297f5166cf800"></a> `CollectiveBuilder`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutAtomA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L452)

<a id="rule-3d3b3c4e1092e"></a> `CollectiveBuilder`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutAtomA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L445)

<a id="rule-0541283cbfbdf"></a> `CollectiveBuilder`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutAtomA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L452)

<a id="rule-eab3d8412731e"></a> `CollectiveBuilder`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutAtomB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L453)

<a id="rule-a2645a7af6cfe"></a> `CollectiveBuilder`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutAtomB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L446)

<a id="rule-a727541ff82a7"></a> `CollectiveBuilder`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutAtomB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L453)

<a id="rule-7c05dd503470a"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L272)

<a id="rule-9360ef4f23221"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L460)

<a id="rule-6c89a5b46ef3d"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L586)

<a id="rule-f91e65ed389e4"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1147)

<a id="rule-64dfd9f2e9ff7"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L265)

<a id="rule-38843f568b26f"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L453)

<a id="rule-6249ccc30a4bc"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L579)

<a id="rule-4e6b911d9d356"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1139)

<a id="rule-a5bb0a5a7f121"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L272)

<a id="rule-3dd1fe7387f2d"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L460)

<a id="rule-69596c25748c4"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L586)

<a id="rule-428f024c1c4b2"></a> `CollectiveBuilder`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage + SchedulerPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1147)

<a id="rule-8fdfd7c984b1d"></a> `CollectiveBuilder`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L877)

<a id="rule-fe69df4cf3e8f"></a> `CollectiveBuilder`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L921)

<a id="rule-65556db444b27"></a> `CollectiveBuilder`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L914)

<a id="rule-fe46456b2bb85"></a> `CollectiveBuilder`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L921)

<a id="rule-1f83591615589"></a> `CollectiveBuilder`。参与组或分组 `NumLoadWarpGroups` 取 `cute::is_same_v<KernelScheduleType, KernelCpAsyncWarpSpecialized> ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L776)

<a id="rule-55373ec3a97c0"></a> `CollectiveBuilder`。参与组或分组 `NumLoadWarpGroups` 取 `cute::is_same_v<KernelScheduleType, KernelCpAsyncWarpSpecialized> ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L815)

<a id="rule-2be8a67af9ad9"></a> `CollectiveBuilder`。参与组或分组 `NumLoadWarpGroups` 取 `cute::is_same_v<KernelScheduleType, KernelCpAsyncWarpSpecialized> ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L808)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
