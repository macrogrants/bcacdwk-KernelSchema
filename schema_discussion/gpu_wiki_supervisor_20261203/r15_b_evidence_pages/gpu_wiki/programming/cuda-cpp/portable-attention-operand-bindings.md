# PORTABLE attention · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-89ffa09e25af6e98"></a> `::compute_dq_dk_dv_1colblock`。元素类型采用 `typename Kernel_traits::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_bwd_kernel.h，83 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L83)

<a id="binding-182f260fb969f992"></a> `::compute_dot_do_o`。元素类型采用 `typename Kernel_traits::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_bwd_preprocess_kernel.h，59 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L59)

<a id="binding-b2ef5c48ae029b6a"></a> `::convert_dKV`。元素类型采用 `typename Kernel_traits::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_bwd_preprocess_kernel.h，276 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L276)

<a id="binding-7bba78b29e865d1a"></a> `::convert_dQ`。元素类型采用 `typename Kernel_traits::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_bwd_preprocess_kernel.h，186 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L186)

<a id="binding-e2bee027bb8e4d9b"></a> `::combine_attn_seqk_parallel`。元素类型采用 `typename Kernel_traits::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_fwd_kernel.h，1112 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1112)

<a id="binding-2bd7fe72546e3aa6"></a> `::compute_attn_1rowblock`。元素类型采用 `typename Kernel_traits::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_fwd_kernel.h，54 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L54)

<a id="binding-4b436a58978ffc38"></a> `::compute_attn_1rowblock_splitkv`。元素类型采用 `typename Kernel_traits::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_fwd_kernel.h，501 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L501)

<a id="binding-03f3699860cc7f76"></a> `Flash_bwd_kernel_traits`。元素类型采用 `typename Base::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kernel_traits.h，168 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L168)

<a id="binding-f88150353530d33f"></a> `Flash_fwd_kernel_traits`。元素类型采用 `typename Base::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kernel_traits.h，52 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L52)

<a id="binding-82f0ad7e2f0f99c4"></a> `Flash_kernel_traits`。编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800。元素类型采用 `elem_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kernel_traits.h，19 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L19)

<a id="binding-fb7eca6bc0304c50"></a> `Flash_kernel_traits`。编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800，前项的 else 分支。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kernel_traits.h，22 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L22)

<a id="binding-801dbe8986308605"></a> `DefaultFMHAGrouped::MM0`。A 元素采用 `scalar_t`；累加元素采用 `accum_t`；B 元素采用 `scalar_t`；C 元素采用 `scalar_t`；单条指令形状采用 `typename GemmType::InstructionShape`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序；CTA tile采用 `gemm::GemmShape<kQueriesPerBlock, kKeysPerBlock, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_fmha_grouped.h，106 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L106-L132)

<a id="binding-ed14621c721c98ea"></a> `DefaultFMHAGrouped::MM1`。A 元素采用 `scalar_t`；累加元素采用 `accum_t`；B 元素采用 `scalar_t`；C 元素采用 `output_accum_t`；epilogue 的输出运算采用 `typename DefaultConfig::EpilogueOutputOp`；单条指令形状采用 `typename MM0::InstructionShape`；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；CTA tile采用 `typename MM0::ThreadblockShape`；warp tile采用 `typename MM0::WarpShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_fmha_grouped.h，192 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L192-L219)

<a id="binding-d87f9c3bdd3262f3"></a> `FMHAGrouped`。A 元素采用 `scalar_t`；累加元素采用 `accum_t`；B 元素采用 `scalar_t`；C 元素采用 `accum_t`；epilogue 的输出运算采用 `typename MM1::EpilogueOutputOp`；单条指令形状采用 `typename MM1::InstructionShape`；A 的存储布局采用 `typename MM0::LayoutA`；B 的存储布局采用 `typename MM0::ElementB`；C 的存储布局采用 `typename MM1::ElementC`；CTA tile采用 `typename MM0::ThreadblockShape`；warp tile采用 `typename MM1::WarpShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_grouped.h，98 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L98-L137)

<a id="binding-1c2bd2bbae52ecd7"></a> `FMHAGrouped::iterator_V`。条件分支 (!kKeepOutputInRF)。计算元素采用 `typename DefaultOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_grouped.h，760 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L760)

<a id="binding-070ca86f09da8f50"></a> `FMHAGrouped::operator()`。条件分支 (kKeepOutputInRF)。计算元素采用 `typename DefaultOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_grouped.h，824 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L824)

<a id="binding-eddfb5bf26a379f0"></a> `TestbedAttention`。累加元素采用 `typename Attention::accum_t`；计算元素采用 `typename Attention::accum_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fused_multihead_attention_fixed_seqlen.cu，329 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L329-L333)

<a id="binding-32e4917514f176de"></a> `TestbedAttention`。累加元素采用 `accum_t`；计算元素采用 `accum_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fused_multihead_attention_variable_seqlen.cu，389 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L389-L394)

<a id="binding-39123c486493b458"></a> `DefaultWarpIteratorAFromSharedMemory`。下列对应各自行号的局部作用域。单条指令形状采用 16×8×8（源 87 行）；单条指令形状采用 `gemm::GemmShape<16, 8, kInstrK>`（源 69 行）；warp tile采用 `MatrixShape<32, 32>`（源 68 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_warp_iterator_from_smem.h，68 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L68-L87)

<a id="binding-c5b0d00b13f517da"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<1, 1, 1>, RegularWarpIterator, Policy>`。单条指令形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_warp_iterator_from_smem.h，132 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L132)

<a id="binding-28fb6bd952baf773"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<16, 16, 4>, RegularWarpIterator, Policy>`。单条指令形状采用 16×16×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_warp_iterator_from_smem.h，109 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L109)

<a id="binding-9619b4a037b39c1f"></a> `::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_residual_last.h，118 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L118-L924)

<a id="binding-2d122160a6dbd80a"></a> `PredicatedTileAccessIteratorResidualLast`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_residual_last.h，477 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L477-L1926)

<a id="binding-d0b7b8adda96b228"></a> `PredicatedTileAccessIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_residual_last.h，702 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L702)

<a id="binding-7e1f24e09aa3277c"></a> `PredicatedTileIteratorResidualLast`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，1241 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1241-L1927)

<a id="binding-94570e25c641ba02"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，950 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L950)

<a id="binding-18bc71deded9dfb9"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，489 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L489)

<a id="binding-15b246d4db382658"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，193 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L193)

<a id="binding-90bc533848ccd196"></a> `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_residual_last.h，721 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L721)

<a id="binding-55510710a6aa1129"></a> `WarpIteratorFromSmem`。形状采用 `MatrixShape<32, 32>`；张量坐标类型采用 `typename TensorRef::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [warp_iterator_from_smem.h，63 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L63-L107)

<a id="binding-a48289511a89f766"></a> `MatmulDOIVJ`。C 元素采用 `output_t`；CTA tile采用 `gemm::GemmShape<kBlockSizeI, kBlockSizeJ, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，459 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L459-L463)

<a id="binding-ab411613083c7a11"></a> `MatmulGradK`。单条指令形状采用 `typename GemmType::InstructionShape`；CTA tile采用 `gemm::GemmShape<kBlockSizeJ, kBlockSizeI, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，576 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L576-L579)

<a id="binding-d530c2579e1a3bd2"></a> `MatmulGradQ`。单条指令形状采用 `typename GemmType::InstructionShape`；CTA tile采用 `gemm::GemmShape<kBlockSizeI, kBlockSizeJ, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，524 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L524-L527)

<a id="binding-ea9e26449c7b43c2"></a> `MatmulGradV`。单条指令形状采用 `typename GemmType::InstructionShape`；CTA tile采用 `gemm::GemmShape<kBlockSizeJ, kBlockSizeI, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，389 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L389-L392)

<a id="binding-b5284c152a162c6d"></a> `MatmulQK`。CTA tile采用 `gemm::GemmShape<kBlockSizeJ, kBlockSizeI, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_backward.h，330 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L330-L332)

<a id="binding-a7a586f58b8a4f51"></a> `::iterator_V`。条件分支 (!kKeepOutputInRF)。计算元素采用 `typename DefaultOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kernel_forward.h，1034 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L1034)

<a id="binding-da34d616d0435a12"></a> `MM0`。CTA tile采用 `gemm:: GemmShape<kQueriesPerBlock, kKeysPerBlock, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_forward.h，411 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L411-L413)

<a id="binding-f8257f41447d1c94"></a> `MM1`。单条指令形状采用 `typename GemmType::InstructionShape`；B 的存储布局采用 行主序；CTA tile采用 `gemm:: GemmShape<kQueriesPerBlock, kKeysPerBlock, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_forward.h，490 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L490-L495)

<a id="binding-c278c92e6dcfc8dc"></a> `SharedStorageAfterMM0`。条件分支 (kKeepOutputInRF)。计算元素采用 `typename DefaultOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kernel_forward.h，1098 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L1098)

<a id="binding-c34201f57ffc973f"></a> `::args_from_options`。编译分支 FLASHINFER_ATTENTION_CUTLASS_MLA_CUH_。元素类型采用 `typename T::Element`；累加元素采用 `typename T::ElementAcc`；输出元素采用 `typename T::ElementOut`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [cutlass_mla.cuh，106 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L106-L108)

<a id="binding-392c2f96512bbbea"></a> `MlaSm100`。编译分支 FLASHINFER_ATTENTION_CUTLASS_MLA_CUH_。元素类型采用 `T`；累加元素采用 `float`；输出元素采用 `TOut`；问题形状类型采用 `tuple<TileShapeH, int, TileShapeD, int>`；tile 调度器采用 `std::conditional_t<PersistenceOption::value, Sm100MlaPersistentTileScheduler, Sm100MlaIndividualTileScheduler>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [cutlass_mla.cuh，42 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L42-L58)

[返回PORTABLE attention 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-1a18788cd)
