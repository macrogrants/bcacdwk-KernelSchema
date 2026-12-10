# PORTABLE gemm · 操作数、布局与 tile 的绑定（15）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-e2a3dd4fa11ea400"></a> `Rank2KUniversal`。目标架构采用 `typename Mma1::ArchTag`；A 元素采用 `typename Mma1::IteratorA::Element`；B 元素采用 `typename Mma1::IteratorB::Element`；C 元素采用 `typename Epilogue::OutputTileIterator::Element`；epilogue 的输出运算采用 `typename Epilogue::OutputOp`；单条指令形状采用 `typename Mma1::Policy::Operator::InstructionShape`；A 的存储布局采用 `typename Mma1::IteratorA::Layout`；B 的存储布局采用 `typename Mma2::IteratorA::Layout`；C 的存储布局采用 `typename Epilogue::OutputTileIterator::Layout`；CTA tile采用 `typename Mma1::Shape`；warp tile采用 `typename Mma1::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_2k_universal.h，68 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_universal.h#L68-L100)

<a id="binding-ed2e18711fefcefc"></a> `RankKUniversal`。目标架构采用 `typename Mma::ArchTag`；A 元素采用 `typename Mma::IteratorA::Element`；B 元素采用 `typename Mma::IteratorB::Element`；C 元素采用 `typename Epilogue::OutputTileIterator::Element`；epilogue 的输出运算采用 `typename Epilogue::OutputOp`；单条指令形状采用 `typename Mma::Policy::Operator::InstructionShape`；A 的存储布局采用 `typename Mma::IteratorA::Layout`；B 的存储布局采用 `typename Mma::IteratorB::Layout`；C 的存储布局采用 `typename Epilogue::OutputTileIterator::Layout`；CTA tile采用 `typename Mma::Shape`；warp tile采用 `typename Mma::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_k_universal.h，65 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_k_universal.h#L65-L84)

<a id="binding-45380814c4077528"></a> `RankKUniversal`。目标架构采用 `typename Mma::ArchTag`；A 元素采用 `typename Mma::IteratorA::Element`；B 元素采用 `typename Mma::IteratorB::Element`；C 元素采用 `typename Epilogue::OutputTileIterator::Element`；epilogue 的输出运算采用 `typename Epilogue::OutputOp`；单条指令形状采用 `typename Mma::Policy::Operator::InstructionShape`；A 的存储布局采用 `typename Mma::IteratorA::Layout`；B 的存储布局采用 `typename Mma::IteratorB::Layout`；C 的存储布局采用 `typename Epilogue::OutputTileIterator::Layout`；CTA tile采用 `typename Mma::Shape`；warp tile采用 `typename Mma::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_k_universal.h，65 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_k_universal.h#L65-L84)

<a id="binding-4d12ef00e9602367"></a> `SparseGemmWithAbsmax`。C 的存储布局采用 `typename Epilogue::OutputTileIterator::Layout`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sparse_gemm_with_absmax.h，76 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L76)

<a id="binding-b7e953757156b1bd"></a> `SparseGemmWithAbsmax`。C 的存储布局采用 `typename Epilogue::OutputTileIterator::Layout`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sparse_gemm_with_absmax.h，76 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L76)

<a id="binding-bf80fbf081ae633b"></a> `SymmUniversal`。目标架构采用 `typename Mma1::ArchTag`；A 元素采用 `typename Mma1::IteratorA::Element`；B 元素采用 `typename Mma1::IteratorB::Element`；C 元素采用 `typename Epilogue::OutputTileIterator::Element`；epilogue 的输出运算采用 `typename Epilogue::OutputOp`；单条指令形状采用 `typename Mma1::Policy::Operator::InstructionShape`；A 的存储布局采用 `typename Mma1::IteratorA::Layout`；B 的存储布局采用 `typename Mma2::IteratorA::Layout`；C 的存储布局采用 `typename Epilogue::OutputTileIterator::Layout`；CTA tile采用 `typename Mma1::Shape`；warp tile采用 `typename Mma1::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [symm_universal.h，68 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/symm_universal.h#L68-L100)

<a id="binding-88e86cccc6564569"></a> `SymmUniversal`。目标架构采用 `typename Mma1::ArchTag`；A 元素采用 `typename Mma1::IteratorA::Element`；B 元素采用 `typename Mma1::IteratorB::Element`；C 元素采用 `typename Epilogue::OutputTileIterator::Element`；epilogue 的输出运算采用 `typename Epilogue::OutputOp`；单条指令形状采用 `typename Mma1::Policy::Operator::InstructionShape`；A 的存储布局采用 `typename Mma1::IteratorA::Layout`；B 的存储布局采用 `typename Mma2::IteratorA::Layout`；C 的存储布局采用 `typename Epilogue::OutputTileIterator::Layout`；CTA tile采用 `typename Mma1::Shape`；warp tile采用 `typename Mma1::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [symm_universal.h，68 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/symm_universal.h#L68-L100)

<a id="binding-f5c782dbf64dd07c"></a> `TrmmUniversal`。目标架构采用 `typename Mma::ArchTag`；A 元素采用 `typename Mma::IteratorA::Element`；B 元素采用 `typename Mma::IteratorB::Element`；C 元素采用 `typename Epilogue::OutputTileIterator::Element`；epilogue 的输出运算采用 `typename Epilogue::OutputOp`；单条指令形状采用 `typename Mma::Policy::Operator::InstructionShape`；A 的存储布局采用 `typename Mma::IteratorA::Layout`；B 的存储布局采用 `typename Mma::IteratorB::Layout`；C 的存储布局采用 `typename Epilogue::OutputTileIterator::Layout`；CTA tile采用 `typename Mma::Shape`；warp tile采用 `typename Mma::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [trmm_universal.h，67 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/trmm_universal.h#L67-L88)

<a id="binding-d365db1dcaa54402"></a> `TrmmUniversal`。目标架构采用 `typename Mma::ArchTag`；A 元素采用 `typename Mma::IteratorA::Element`；B 元素采用 `typename Mma::IteratorB::Element`；C 元素采用 `typename Epilogue::OutputTileIterator::Element`；epilogue 的输出运算采用 `typename Epilogue::OutputOp`；单条指令形状采用 `typename Mma::Policy::Operator::InstructionShape`；A 的存储布局采用 `typename Mma::IteratorA::Layout`；B 的存储布局采用 `typename Mma::IteratorB::Layout`；C 的存储布局采用 `typename Epilogue::OutputTileIterator::Layout`；CTA tile采用 `typename Mma::Shape`；warp tile采用 `typename Mma::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [trmm_universal.h，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/trmm_universal.h#L67-L88)

<a id="binding-beac4d6854a4cb84"></a> `DefaultEllMma`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；单条指令形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_ell_mma.h，575 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_ell_mma.h#L575-L577)

<a id="binding-5b8ee0b4547d3405"></a> `DefaultEllMma`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；单条指令形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_ell_mma.h，575 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_ell_mma.h#L575-L577)

<a id="binding-eaaf92b9f76582b4"></a> `DefaultEllMma`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；单条指令形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_ell_mma.h，575 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_ell_mma.h#L575-L577)

<a id="binding-4c084af6f6d23ddc"></a> `DefaultMma`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；单条指令形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma.h，662 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma.h#L662-L664)

<a id="binding-f41cba928f25eb61"></a> `DefaultMma`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；单条指令形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma.h，662 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma.h#L662-L664)

<a id="binding-936a198df2d2910e"></a> `DefaultMma`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；单条指令形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma.h，662 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma.h#L662-L664)

<a id="binding-446ffa9343453951"></a> `DefaultMmaCore`。下列对应各自行号的局部作用域。A 元素采用 `int8_t`（源 1114 行）；B 元素采用 `int8_t`（源 1116 行）；单条指令形状采用 1×1×1（源 113 行）；单条指令形状采用 1×1×4（源 1113 行）；A 的存储布局采用 `layout::AffineRank2ColumnMajor`（源 770 行）；A 的存储布局采用 `layout::AffineRank2RowMajor`（源 857 行）；A 的存储布局采用 列主序（源 115 行）；A 的存储布局采用 行主序（源 271 行）；B 的存储布局采用 `layout::AffineRank2ColumnMajor`（源 859 行）；B 的存储布局采用 `layout::AffineRank2RowMajor`（源 772 行）；B 的存储布局采用 列主序（源 273 行）；B 的存储布局采用 行主序（源 117 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma_core_simt.h，113 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L113-L1593)

<a id="binding-40eb9956d462fcfa"></a> `DefaultMmaCore`。下列对应各自行号的局部作用域。A 元素采用 `int8_t`（源 1114 行）；B 元素采用 `int8_t`（源 1116 行）；单条指令形状采用 1×1×1（源 113 行）；单条指令形状采用 1×1×4（源 1113 行）；A 的存储布局采用 `layout::AffineRank2ColumnMajor`（源 770 行）；A 的存储布局采用 `layout::AffineRank2RowMajor`（源 857 行）；A 的存储布局采用 列主序（源 115 行）；A 的存储布局采用 行主序（源 271 行）；B 的存储布局采用 `layout::AffineRank2ColumnMajor`（源 859 行）；B 的存储布局采用 `layout::AffineRank2RowMajor`（源 772 行）；B 的存储布局采用 列主序（源 273 行）；B 的存储布局采用 行主序（源 117 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma_core_simt.h，113 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L113-L1593)

<a id="binding-2200be219f4329f4"></a> `DefaultMmaCoreWithAccessSize`。单条指令形状采用 1×1×1；A 的存储布局采用 列主序；B 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma_core_with_access_size.h，195 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L195-L199)

<a id="binding-64c388164f499690"></a> `DefaultMmaCoreWithAccessSize`。单条指令形状采用 1×1×1；A 的存储布局采用 列主序；B 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma_core_with_access_size.h，195 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L195-L199)

<a id="binding-69a5266fca0e68d7"></a> `DefaultMmaCore`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。下列对应各自行号的局部作用域。A 的存储布局采用 列主序（源 100 行）；A 的存储布局采用 行主序（源 257 行）；B 的存储布局采用 列主序（源 259 行）；B 的存储布局采用 行主序（源 102 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma_core_wmma.h，100 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L100-L594)

<a id="binding-1eb55c2f0032612f"></a> `DefaultMmaCore`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。下列对应各自行号的局部作用域。A 的存储布局采用 列主序（源 100 行）；A 的存储布局采用 行主序（源 257 行）；B 的存储布局采用 列主序（源 259 行）；B 的存储布局采用 行主序（源 102 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma_core_wmma.h，100 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L100-L594)

<a id="binding-fb6c81d9c91ce3ba"></a> `EllMmaMultistage`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_mma_multistage.h，126 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L126)

<a id="binding-4c19d0dc4e882788"></a> `EllMmaMultistage`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_mma_multistage.h，126 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L126)

<a id="binding-4c26c5e2e0e22b5f"></a> `EllMmaPipelined::operator()`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_mma_pipelined.h，128 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L128)

<a id="binding-4cc0bde63414920d"></a> `EllMmaPipelined::operator()`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_mma_pipelined.h，128 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L128)

<a id="binding-bec47ed870476b74"></a> `Gemv`。形状采用 `typename Core_::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemv.h，59 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/gemv.h#L59)

<a id="binding-d4712bb513dc4734"></a> `Gemv`。形状采用 `typename Core_::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemv.h，59 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/gemv.h#L59)

<a id="binding-f27a51953fdc3796"></a> `Gemv`。形状采用 `typename Core_::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemv.h，59 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/gemv.h#L59)

<a id="binding-11fb6da5835e44c9"></a> `MmaBlas3Multistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_blas3_multistage.h，131 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L131)

<a id="binding-b01e5ab51364b8ca"></a> `MmaBlas3Multistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_blas3_multistage.h，131 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L131)

<a id="binding-7e4917d6234e2ae2"></a> `MmaMainloopFusionBase::MmaLayernormMainloopFusionMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_layernorm_mainloop_fusion_multistage.h，347 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L347)

<a id="binding-53ea176a2b1ba418"></a> `MmaMainloopFusionBase::MmaLayernormMainloopFusionMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_layernorm_mainloop_fusion_multistage.h，347 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L347)

<a id="binding-68d5eb3be389c480"></a> `MmaMultistage::advance_smem_read_stage`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_multistage.h，126 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/mma_multistage.h#L126)

<a id="binding-ffd61a50601bb35f"></a> `MmaMultistage::advance_smem_read_stage`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_multistage.h，126 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_multistage.h#L126)

<a id="binding-4cf0f348960907ed"></a> `MmaMultistage::advance_smem_read_stage`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_multistage.h，126 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_multistage.h#L126)

<a id="binding-6f3a752973ef782c"></a> `MmaMultistageBlockwise`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_multistage_blockwise.h，140 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_multistage_blockwise.h#L140)

<a id="binding-dd02977571c80ace"></a> `MmaPipelined::advance_smem_write_stage`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_pipelined.h，128 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_pipelined.h#L128)

<a id="binding-9879288e6375a310"></a> `MmaPipelined::advance_smem_write_stage`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_pipelined.h，128 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_pipelined.h#L128)

<a id="binding-eb6dfc1463766238"></a> `MmaPlanarComplexMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_planar_complex_multistage.h，119 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L119)

<a id="binding-7e16650286d74e7f"></a> `MmaPlanarComplexMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_planar_complex_multistage.h，119 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L119)

<a id="binding-e37732274b94278a"></a> `MmaPlanarComplexMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_planar_complex_multistage.h，119 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L119)

<a id="binding-4ec4e4eb5142cdad"></a> `MmaPlanarComplexPipelined::warp_mma_planar_complex`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_planar_complex_pipelined.h，111 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_pipelined.h#L111)

<a id="binding-cd908ccc1d2b159f"></a> `MmaPlanarComplexPipelined::warp_mma_planar_complex`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_planar_complex_pipelined.h，111 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_pipelined.h#L111)

<a id="binding-0cde745405fbd63d"></a> `MmaSingleStage::operator()`。目标架构采用 SM70。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_singlestage.h，114 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_singlestage.h#L114)

<a id="binding-46daa8085f60b527"></a> `MmaSingleStage::operator()`。目标架构采用 SM70。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_singlestage.h，114 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_singlestage.h#L114)

<a id="binding-023f10d17964f5c2"></a> `MmaSingleStage::operator()`。目标架构采用 SM70。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_singlestage.h，114 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/mma_singlestage.h#L114)

<a id="binding-92fe5ef908081090"></a> `MmaMainloopFusionBase::MmaSoftmaxMainloopFusionMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_softmax_mainloop_fusion_multistage.h，282 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L282)

<a id="binding-03c5aa8f5b14afb2"></a> `MmaMainloopFusionBase::MmaSoftmaxMainloopFusionMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_softmax_mainloop_fusion_multistage.h，282 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L282)

<a id="binding-9f11bd02ce720bf9"></a> `SparseMmaMultistage`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_sparse_multistage.h，148 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L148)

<a id="binding-124ea5123eb486b3"></a> `SparseMmaMultistage`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_sparse_multistage.h，148 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L148)

<a id="binding-6727cac36d6cd91b"></a> `MmaWithReductionMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_with_reduction_multistage.h，127 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L127)

<a id="binding-4bb5997acd173507"></a> `MmaWithReductionMultistage::copy_tiles_and_advance`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_with_reduction_multistage.h，127 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L127)

<a id="binding-0f34b713b79a2d66"></a> `MmaComplexTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `complex<RealElementA>`；B 元素采用 `complex<RealElementB>`；C 元素采用 `complex<RealElementC>`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_complex_tensor_op.h，303 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L303-L930)

<a id="binding-3baf2e620af3c4be"></a> `MmaComplexTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `complex<RealElementA>`；B 元素采用 `complex<RealElementB>`；C 元素采用 `complex<RealElementC>`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_complex_tensor_op.h，303 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L303-L930)

<a id="binding-7eca9662b04e440a"></a> `MmaComplexTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `complex<RealElementA>`；B 元素采用 `complex<RealElementB>`；C 元素采用 `complex<RealElementC>`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_complex_tensor_op.h，303 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L303-L930)

<a id="binding-b2f78ca37962959a"></a> `MmaComplexTensorOpFastF32`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `complex<RealElementA>`；B 元素采用 `complex<RealElementB>`；C 元素采用 `complex<RealElementC>`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_complex_tensor_op_fast_f32.h，346 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L346-L379)

<a id="binding-30b1354cf5206056"></a> `MmaComplexTensorOpFastF32`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `complex<RealElementA>`；B 元素采用 `complex<RealElementB>`；C 元素采用 `complex<RealElementC>`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_complex_tensor_op_fast_f32.h，346 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L346-L379)

<a id="binding-2d22b1d2d0924479"></a> `MmaComplexTensorOpFastF32`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `complex<RealElementA>`；B 元素采用 `complex<RealElementB>`；C 元素采用 `complex<RealElementC>`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_complex_tensor_op_fast_f32.h，346 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L346-L379)

<a id="binding-e7e412031c6e77ed"></a> `MmaGaussianComplexTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `complex<RealElementA>`；B 元素采用 `complex<RealElementB>`；C 元素采用 `complex<RealElementC>`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_gaussian_complex_tensor_op.h，135 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L135-L427)

<a id="binding-b5796463f243a6b1"></a> `MmaGaussianComplexTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `complex<RealElementA>`；B 元素采用 `complex<RealElementB>`；C 元素采用 `complex<RealElementC>`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_gaussian_complex_tensor_op.h，135 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L135-L427)

<a id="binding-712195ed892e687b"></a> `MmaMixedInputTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_mixed_input_tensor_op.h，391 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L391-L397)

<a id="binding-9328557404c87db6"></a> `MmaMixedInputTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_mixed_input_tensor_op.h，391 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L391-L397)

<a id="binding-0dc05f2093f29f8d"></a> `MmaMixedInputTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_mixed_input_tensor_op.h，391 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L391-L397)

<a id="binding-d59d197e007bd098"></a> `MmaPlanarComplex`。A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutB`；C 的存储布局采用 `typename Operator::LayoutC`；形状采用 `typename Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_planar_complex.h，70 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_planar_complex.h#L70-L102)

<a id="binding-c18f321b566a85c4"></a> `MmaPlanarComplex`。A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutB`；C 的存储布局采用 `typename Operator::LayoutC`；形状采用 `typename Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_planar_complex.h，70 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_planar_complex.h#L70-L102)

<a id="binding-47d68a8ddc90ec58"></a> `MmaSimt`。目标架构采用 SM50；单条指令形状采用 `GemmShape<1,1,use_dp4a ? 4 : 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_simt.h，114 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt.h#L114-L167)

<a id="binding-a62e103a8e5bda4b"></a> `MmaSimt`。目标架构采用 SM50；单条指令形状采用 `GemmShape<1,1,use_dp4a ? 4 : 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_simt.h，114 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt.h#L114-L167)

<a id="binding-dcb63ff652e765fc"></a> `MmaSimtTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，1477 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1477)

<a id="binding-b8d0fea3029d0549"></a> `MmaSimtTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，1477 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1477)

<a id="binding-009f16faf25fbbbe"></a> `MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，126 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L126)

<a id="binding-4a2f8bf3e581eb80"></a> `MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，126 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L126)

<a id="binding-8dae466b246ed681"></a> `MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，336 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L336)

<a id="binding-25cb4908877c99f3"></a> `MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，336 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L336)

<a id="binding-6634a38840e20240"></a> `MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，799 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L799)

<a id="binding-7572820e7febf2ef"></a> `MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，799 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L799)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
