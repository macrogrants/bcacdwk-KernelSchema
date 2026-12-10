# PORTABLE gemm · 操作数、布局与 tile 的绑定（8）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-e44d4ae6dfff731b"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<1, 1, 1>, RegularWarpIterator, Policy>`。单条指令形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_warp_iterator_from_smem.h，132 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L132)

<a id="binding-68dc210ca65c4491"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<16, 16, 4>, RegularWarpIterator, Policy>`。单条指令形状采用 16×16×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_warp_iterator_from_smem.h，109 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L109)

<a id="binding-f513d52c277aad82"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<16, 16, 4>, RegularWarpIterator, Policy>`。单条指令形状采用 16×16×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_warp_iterator_from_smem.h，109 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L109)

<a id="binding-cfa484ad6e324395"></a> `::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_residual_last.h，118 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L118-L924)

<a id="binding-70cb7530e243c5a4"></a> `PredicatedTileAccessIteratorResidualLast`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_residual_last.h，477 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L477-L1926)

<a id="binding-3b0c5444d30a1371"></a> `PredicatedTileAccessIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_residual_last.h，702 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L702)

<a id="binding-436cbaa1c4b2e3ed"></a> `PredicatedTileIteratorResidualLast`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，1241 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1241-L1927)

<a id="binding-030d48e54f17890a"></a> `PredicatedTileIteratorResidualLast`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，1241 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1241-L1927)

<a id="binding-c01f2a97449493db"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，950 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L950)

<a id="binding-2f8da94f0fb64544"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，950 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L950)

<a id="binding-2d5210928a6ba98c"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，489 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L489)

<a id="binding-db0a2525d92fd530"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，489 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L489)

<a id="binding-954eddc6e9f08b8a"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，193 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L193)

<a id="binding-069265a8a991e2c6"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，193 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L193)

<a id="binding-26009ce81afffd70"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，721 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L721)

<a id="binding-fce1044f3b578b32"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，721 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L721)

<a id="binding-2bf68160e903bf39"></a> `WarpIteratorFromSmem`。形状采用 `MatrixShape<32, 32>`；张量坐标类型采用 `typename TensorRef::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [warp_iterator_from_smem.h，63 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L63-L107)

<a id="binding-3ea190d950a07387"></a> `MatmulDOIVJ`。C 元素采用 `output_t`；CTA tile采用 `gemm::GemmShape<kBlockSizeI, kBlockSizeJ, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，459 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L459-L463)

<a id="binding-b08ef7934b559d28"></a> `MatmulGradK`。单条指令形状采用 `typename GemmType::InstructionShape`；CTA tile采用 `gemm::GemmShape<kBlockSizeJ, kBlockSizeI, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，576 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L576-L579)

<a id="binding-fea0c682b3eb8221"></a> `MatmulGradQ`。单条指令形状采用 `typename GemmType::InstructionShape`；CTA tile采用 `gemm::GemmShape<kBlockSizeI, kBlockSizeJ, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，524 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L524-L527)

<a id="binding-798ba72795a1ea03"></a> `MatmulGradV`。单条指令形状采用 `typename GemmType::InstructionShape`；CTA tile采用 `gemm::GemmShape<kBlockSizeJ, kBlockSizeI, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，389 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L389-L392)

<a id="binding-fc9f39a964069407"></a> `MatmulQK`。CTA tile采用 `gemm::GemmShape<kBlockSizeJ, kBlockSizeI, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，330 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L330-L332)

<a id="binding-c4cc88b47d965b0a"></a> `::iterator_V`。条件分支 (!kKeepOutputInRF)。计算元素采用 `typename DefaultOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kernel_forward.h，1034 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L1034)

<a id="binding-928a959b656bd2a6"></a> `MM0`。CTA tile采用 `gemm:: GemmShape<kQueriesPerBlock, kKeysPerBlock, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_forward.h，411 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L411-L413)

<a id="binding-551d27f438c1cebe"></a> `MM1`。单条指令形状采用 `typename GemmType::InstructionShape`；B 的存储布局采用 行主序；CTA tile采用 `gemm:: GemmShape<kQueriesPerBlock, kKeysPerBlock, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_forward.h，490 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L490-L495)

<a id="binding-fdce6b71bfdf9ce4"></a> `SharedStorageAfterMM0`。条件分支 (kKeepOutputInRF)。计算元素采用 `typename DefaultOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kernel_forward.h，1098 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L1098)

<a id="binding-a33c5c0fb280df1b"></a> `ampere_tensorop_group_conv`。累加元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×16；CTA tile采用 64×64×64；warp tile采用 32×32×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ampere_tensorop_group_conv.cu，71 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L71-L94)

<a id="binding-0ed0d44908419d04"></a> `::main`。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ell_block_sparse_gemm.cu，681 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L681-L695)

<a id="binding-7af4f2d00a92df16"></a> `::main`。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ell_block_sparse_gemm.cu，681 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L681-L695)

<a id="binding-75d717501bdd5faf"></a> `::main`。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ell_block_sparse_gemm.cu，681 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L681-L695)

<a id="binding-e293dafa6c22e6ed"></a> `Testbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ell_block_sparse_gemm.cu，219 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L219-L229)

<a id="binding-67c84fa3e2ceeccb"></a> `Testbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ell_block_sparse_gemm.cu，219 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L219-L229)

<a id="binding-67ddcaba5689241a"></a> `Testbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ell_block_sparse_gemm.cu，219 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L219-L229)

<a id="binding-aea2fcf783826926"></a> `::run_batched_broadcast_fused_gemm_f16_sm80_shmem`。单条指令形状采用 16×8×16；CTA tile采用 128×64×32；warp tile采用 64×32×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，380 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L380-L382)

<a id="binding-933e7428caf33d4e"></a> `::run_batched_broadcast_fused_gemm_f16_sm80_shmem`。单条指令形状采用 16×8×16；CTA tile采用 128×64×32；warp tile采用 64×32×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，380 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L380-L382)

<a id="binding-382bd74669994e6a"></a> `::run_batched_fused_gemm_f16_sm80_shmem`。单条指令形状采用 16×8×16；CTA tile采用 128×64×32；warp tile采用 64×32×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，267 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L267-L269)

<a id="binding-3673d23fc90290dd"></a> `::run_batched_fused_gemm_f16_sm80_shmem`。单条指令形状采用 16×8×16；CTA tile采用 128×64×32；warp tile采用 64×32×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，267 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L267-L269)

<a id="binding-eb92d8fc9bf33873"></a> `::run_broadcast_fused_gemm_f16_sm80_shmem`。单条指令形状采用 16×8×16；CTA tile采用 128×64×32；warp tile采用 64×32×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，323 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L323-L325)

<a id="binding-99251bb61dcbda36"></a> `::run_broadcast_fused_gemm_f16_sm80_shmem`。单条指令形状采用 16×8×16；CTA tile采用 128×64×32；warp tile采用 64×32×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，323 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L323-L325)

<a id="binding-9cf3424d03572525"></a> `::run_fused_gemm_f16_sm80_shmem`。单条指令形状采用 16×8×16；CTA tile采用 128×64×32；warp tile采用 64×32×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，214 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L214-L216)

<a id="binding-5030094414d9e3ba"></a> `::run_fused_gemm_f16_sm80_shmem`。单条指令形状采用 16×8×16；CTA tile采用 128×64×32；warp tile采用 64×32×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，214 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L214-L216)

<a id="binding-6c167f1a1853ba74"></a> `::run_nonfused_gemm_f16_sm80`。单条指令形状采用 16×8×16；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，120 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L120-L122)

<a id="binding-985f4502e9f4da64"></a> `::run_nonfused_gemm_f16_sm80`。单条指令形状采用 16×8×16；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dual_gemm.cu，120 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L120-L122)

<a id="binding-45f6d936fdc32298"></a> `dual_gemm`。编译分支 0。累加元素采用 `float`；计算元素采用 `float`；输出元素采用 `bfloat16_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm.cu，78 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L78-L80)

<a id="binding-04d699d7c758e646"></a> `dual_gemm`。编译分支 0，前项的 else 分支。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm.cu，84 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L84-L86)

<a id="binding-5a19be5d9bf89564"></a> `dual_gemm`。编译分支 0。累加元素采用 `float`；计算元素采用 `float`；输出元素采用 `bfloat16_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm.cu，78 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L78-L80)

<a id="binding-0bd989e1f2a5bcce"></a> `dual_gemm`。编译分支 0，前项的 else 分支。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm.cu，84 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L84-L86)

<a id="binding-80d6e5768dcbd671"></a> `DualFusedGemmRun`。累加元素采用 `typename DualGemm::ElementAccumulator`；计算元素采用 `typename DualGemm::DualGemmKernel::Epilogue0::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm_run.h，478 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L478-L479)

<a id="binding-3c9f99409577c258"></a> `DualFusedGemmRun`。累加元素采用 `typename DualGemm::ElementAccumulator`；计算元素采用 `typename DualGemm::DualGemmKernel::Epilogue0::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm_run.h，478 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm_run.h#L478-L479)

<a id="binding-6d141a35408f5493"></a> `NonFusedDualGemmRun`。累加元素采用 `typename Gemm0::ElementAccumulator`；计算元素采用 `typename Gemm0::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm_run.h，142 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L142-L143)

<a id="binding-7de9444ca0b3c6c8"></a> `NonFusedDualGemmRun`。累加元素采用 `typename Gemm0::ElementAccumulator`；计算元素采用 `typename Gemm0::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm_run.h，142 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm_run.h#L142-L143)

<a id="binding-e31c9b0efd9ed750"></a> `TensorEpilogueForEachFunc`。张量坐标类型采用 `typename TensorView::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm_run.h，71 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L71)

<a id="binding-935a0098eaa8b32f"></a> `TensorEpilogueForEachFunc`。张量坐标类型采用 `typename TensorView::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm_run.h，71 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm_run.h#L71)

<a id="binding-cc653fcc1c76192e"></a> `DualGemm`。A 元素采用 `typename DualMma::IteratorA::Element`；B 元素采用 `typename DualMma::IteratorB0::Element`；C 元素采用 `typename DualEpilogue::OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm.h，96 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/kernel/dual_gemm.h#L96-L98)

<a id="binding-64ca8683f9eb719b"></a> `DualGemm`。A 元素采用 `typename DualMma::IteratorA::Element`；B 元素采用 `typename DualMma::IteratorB0::Element`；C 元素采用 `typename DualEpilogue::OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_gemm.h，96 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/kernel/dual_gemm.h#L96-L98)

<a id="binding-496267cc1c28e224"></a> `DualMmaMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_mma_multistage.h，140 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L140)

<a id="binding-d7efd823d98b8b5b"></a> `DualMmaMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dual_mma_multistage.h，140 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L140)

<a id="binding-84f2c97cae8c0d77"></a> `depthwise_simt_conv2dfprop`。累加元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 1×1×1；CTA tile采用 `gemm::GemmShape<ThreadBlockOutputShape::kNHW, groups_per_cta, FilterShape::kCount>`；warp tile采用 `gemm::GemmShape<16, groups_per_cta, FilterShape::kCount>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_simt_conv2dfprop.cu，80 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L80-L116)

<a id="binding-26ab727534e0fb2d"></a> `ampere_gemm_universal_streamk`。目标架构采用 SM80；A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；单条指令形状采用 16×8×16；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ampere_gemm_universal_streamk.cu，116 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L116-L136)

<a id="binding-31789d795c76d202"></a> `ampere_gemm_universal_streamk`。目标架构采用 SM80；A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；单条指令形状采用 16×8×16；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ampere_gemm_universal_streamk.cu，116 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L116-L136)

<a id="binding-31b089b0e190fed8"></a> `ampere_gemm_universal_streamk_broadcast`。目标架构采用 SM80；A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ampere_gemm_universal_streamk_broadcast.cu，99 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L99-L125)

<a id="binding-15bc40ad4b08c2fe"></a> `ampere_gemm_universal_streamk_broadcast`。目标架构采用 SM80；A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ampere_gemm_universal_streamk_broadcast.cu，99 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L99-L125)

<a id="binding-e555f6c3bf033842"></a> `TestbedRunner`。累加元素采用 `typename Gemm::ElementAccumulator`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ada_fp8_gemm.cu，214 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L214-L215)

<a id="binding-fa4d2e63b0c29254"></a> `TestbedRunner`。累加元素采用 `typename Gemm::ElementAccumulator`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ada_fp8_gemm.cu，214 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L214-L215)

<a id="binding-803c80e10c2ddab0"></a> `TestbedRunner`。累加元素采用 `typename Gemm::ElementAccumulator`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ada_fp8_gemm.cu，214 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L214-L215)

<a id="binding-6446ff494e33d1c1"></a> `ada_fp8_gemm`。A 元素采用 `float_e4m3_t`；累加元素采用 `float`；B 元素采用 `float_e4m3_t`；输出元素采用 `float_e4m3_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_gemm.cu，84 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L84-L91)

<a id="binding-a4654fec8f903894"></a> `ada_fp8_gemm`。A 元素采用 `float_e4m3_t`；累加元素采用 `float`；B 元素采用 `float_e4m3_t`；输出元素采用 `float_e4m3_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_gemm.cu，84 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L84-L91)

<a id="binding-2745385d453e32fb"></a> `ada_fp8_gemm`。A 元素采用 `float_e4m3_t`；累加元素采用 `float`；B 元素采用 `float_e4m3_t`；输出元素采用 `float_e4m3_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_gemm.cu，84 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L84-L91)

<a id="binding-f89f19d044f2b545"></a> `AmpereUnpredicatedFprop`。激活元素采用 `tfloat32_t`；滤波器元素采用 `tfloat32_t`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ampere_conv_kernel.h，81 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L81-L83)

<a id="binding-1bd0c6e90b60f933"></a> `::main`。A 元素采用 `float_e4m3_t`；累加元素采用 `float`；B 元素采用 `float_e4m3_t`；输出元素采用 `bfloat16_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_gemm_grouped.cu，1133 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1133-L1140)

<a id="binding-c55efa5918ab41aa"></a> `::main`。A 元素采用 `float_e4m3_t`；累加元素采用 `float`；B 元素采用 `float_e4m3_t`；输出元素采用 `bfloat16_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_gemm_grouped.cu，1133 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1133-L1140)

<a id="binding-7b9f043c36058a8a"></a> `::main`。A 元素采用 `float_e4m3_t`；累加元素采用 `float`；B 元素采用 `float_e4m3_t`；输出元素采用 `bfloat16_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_gemm_grouped.cu，1133 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1133-L1140)

<a id="binding-57567ca7e5bd9bc0"></a> `BaseTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_gemm_grouped.cu，493 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L493-L503)

<a id="binding-6f4d7587cbd1e52b"></a> `BaseTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_gemm_grouped.cu，493 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L493-L503)

<a id="binding-6c1179bb63361a67"></a> `BaseTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_gemm_grouped.cu，493 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L493-L503)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
