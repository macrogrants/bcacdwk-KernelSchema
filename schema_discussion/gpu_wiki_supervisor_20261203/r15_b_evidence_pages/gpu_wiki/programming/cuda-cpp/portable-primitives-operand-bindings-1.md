# PORTABLE primitives · 操作数、布局与 tile 的绑定（1）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-4114fb4c1f930ad5"></a> `RegularTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_pitch_linear.h，437 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L437)

<a id="binding-ed6b092476f33abb"></a> `RegularTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_pitch_linear.h，82 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L82)

<a id="binding-2dd88e1435e6beb1"></a> `RegularTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_pitch_linear.h，302 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L302)

<a id="binding-e3803fd15d399287"></a> `FineGrainedScaleZeroIterator<Shape_, Element_, layout::RowMajor, 0, Alignment_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fine_grained_scale_zero_iterator.h，69 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/transform/threadblock/fine_grained_scale_zero_iterator.h#L69)

<a id="binding-1ea40f89d3101e9a"></a> `hyperloglog`。编译分支 _CUDAX___CUCO_HYPERLOGLOG_CUH。本实例的数值类型采用 `::cuda::experimental::cuco::__precision_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [hyperloglog.cuh，85 行起](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/hyperloglog.cuh#L85)

<a id="binding-4ca1e0bb378a04ff"></a> `hyperloglog_ref`。编译分支 _CUDAX___CUCO_HYPERLOGLOG_REF_CUH。本实例的数值类型采用 `::cuda::experimental::cuco::__precision_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [hyperloglog_ref.cuh，83 行起](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/hyperloglog_ref.cuh#L83)

<a id="binding-9141aad573d29ed5"></a> `::main`。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dump_reg_shmem.cu，137 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/02_dump_reg_shmem/dump_reg_shmem.cu#L137)

<a id="binding-3305f1128519bdde"></a> `VisualizeLayout`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [visualize_layout.h，161 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/03_visualize_layout/visualize_layout.h#L161)

<a id="binding-882c9537f7da5e8f"></a> `::TestTileIterator`。元素类型采用 `int`；形状采用 `layout::PitchLinearShape<64, 4>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [tile_iterator.cu，129 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/04_tile_iterator/tile_iterator.cu#L129-L131)

<a id="binding-5bb52d16e70fab85"></a> `TestbedPlanarComplex`。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`；A 的存储布局采用 列主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [planar_complex.cu，209 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/10_planar_complex/planar_complex.cu#L209-L216)

<a id="binding-4d3aa57b738ec69e"></a> `TestbedPlanarComplex`。元素类型采用 `half_t`；累加元素采用 `float`；计算元素采用 `float`；A 的存储布局采用 列主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [planar_complex_array.cu，207 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/11_planar_complex_array/planar_complex_array.cu#L207-L214)

<a id="binding-66e8b10d32b13dd1"></a> `GroupedKernel`。目标架构采用 `typename WarpMmaOperator::ArchTag`；A 元素采用 `typename BaseKernel::ElementA`；累加元素采用 `typename BaseKernel::Mma::Policy::Operator::ElementC`；B 元素采用 `typename BaseKernel::ElementB`；C 元素采用 `typename BaseKernel::ElementC`；epilogue 的输出运算采用 `typename BaseKernel::EpilogueOutputOp`；单条指令形状采用 `typename BaseKernel::InstructionShape`；A 的存储布局采用 `typename BaseKernel::LayoutA`；B 的存储布局采用 `typename BaseKernel::LayoutB`；C 的存储布局采用 `typename BaseKernel::LayoutC`；CTA tile采用 `typename BaseKernel::Mma::Shape`；warp tile采用 `typename BaseKernel::WarpShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [grouped.h，69 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/grouped.h#L69-L101)

<a id="binding-5bda04564f71ccfc"></a> `fprop_per_channel_bias`。累加元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×16；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fprop_per_channel_bias.cu，60 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L60-L83)

<a id="binding-97009917dd7b8db9"></a> `ampere_3d_fprop_mainloop_fusion`。累加元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×16；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ampere_3d_fprop_mainloop_fusion.cu，77 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L77-L102)

<a id="binding-e9b0366666519356"></a> `ampere_fprop_mainloop_fusion`。累加元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×16；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ampere_fprop_mainloop_fusion.cu，77 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L77-L102)

<a id="binding-b6d51ac321073cfa"></a> `ampere_wgrad_mainloop_fusion`。累加元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×16；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ampere_wgrad_mainloop_fusion.cu，74 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L74-L99)

<a id="binding-6f336dce4d9a206b"></a> `ampere_3xtf32_fast_accurate_tensorop_fprop`。累加元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×8；CTA tile采用 128×64×16；warp tile采用 64×32×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ampere_3xtf32_fast_accurate_tensorop_fprop.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L64-L87)

<a id="binding-93fb16f2dcd48d0f"></a> `30_wgrad_split_k`。累加元素采用 `float`；C 元素采用 `ElementOutput`；计算元素采用 `ElementComputeEpilogue`；输出元素采用 `half_t`；epilogue 的输出运算采用 `EpilogueOpReduction`；单条指令形状采用 16×8×16；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [30_wgrad_split_k.cu，68 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L68-L146)

<a id="binding-ef0c5c3059f9b2ab"></a> `Options`。累加元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gather_scatter_fusion.cu，188 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L188-L192)

<a id="binding-283f6d21e5b15165"></a> `::main`。目标架构采用 SM80；A 元素采用 `double`；累加元素采用 `double`；B 元素采用 `double`；输出元素采用 `double`；epilogue 的输出运算采用 `epilogue::thread::LinearCombination< ElementOutput, 1, ElementAccumulator, ElementAccumulator>`；单条指令形状采用 8×8×4；A 的存储布局采用 列主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；CTA tile采用 32×32×16；warp tile采用 16×16×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [syr2k_grouped.cu，1345 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L1345-L1366)

<a id="binding-1b201838698a7e10"></a> `BaseTestbed`。A 元素采用 `typename Rank2K::ElementA`；累加元素采用 `typename Rank2K::ElementAccumulator`；B 元素采用 `typename Rank2K::ElementB`；C 元素采用 `typename Rank2K::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Rank2K::Rank2Kkernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Rank2K::LayoutA`；B 的存储布局采用 `typename Rank2K::LayoutB`；C 的存储布局采用 `typename Rank2K::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [syr2k_grouped.cu，433 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L433-L443)

<a id="binding-31e379756cc2d1fc"></a> `::run_fp4_gemv_device`。A 元素采用 `float_e2m1_t`；累加元素采用 `float`；B 元素采用 `float_e2m1_t`；C 元素采用 `float_e2m1_t`；计算元素采用 `float`；D 元素采用 `float_e2m1_t`；A 的存储布局采用 行主序；D 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [91_fp4_gemv.cu，792 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L792-L810)

<a id="binding-1e8fac57683f7958"></a> `TestbedGemvFp4SFD`。计算元素采用 `typename Base::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [91_fp4_gemv.cu，658 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L658)

<a id="binding-a0d14694151be68a"></a> `TestbedGemvFp4SFDBase`。A 元素采用 `typename Gemv::ElementA`；累加元素采用 `typename Gemv::ElementAccumulator`；B 元素采用 `typename Gemv::ElementB`；A 的存储布局采用 `typename Gemv::LayoutA`；B 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [91_fp4_gemv.cu，151 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L151-L172)

<a id="binding-df9bfe87f9f73364"></a> `TestbedGemvFp4SFDBase::run_reference`。A 的 stride采用 `gemm::TagToStrideA_t<LayoutA>`；B 的 stride采用 `gemm::TagToStrideB_t<LayoutB>`；C 的 stride采用 `gemm::TagToStrideC_t<LayoutC>`；D 的 stride采用 `gemm::TagToStrideC_t<LayoutD>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [91_fp4_gemv.cu，366 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L366-L369)

<a id="binding-f08d63e4217cc529"></a> `Options`。epilogue 的输出运算采用 `epilogue::thread::LinearCombination< ElementOutput, 8, ElementAccumulator, ElementAccumulator>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ada_fp8_blockwise.cu，140 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L140)

<a id="binding-79bdaaf84d7708c7"></a> `ada_fp8_blockwise`。A 元素采用 `float_e4m3_t`；累加元素采用 `float`；B 元素采用 `float_e4m3_t`；输出元素采用 `bfloat16_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ada_fp8_blockwise.cu，65 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L65-L73)

<a id="binding-c6218506cbe424dc"></a> `cute`。形状采用 `tuple<Shapes...>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [layout.hpp，48 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L48)

<a id="binding-34887b2dae6e44e5"></a> `Array<T, N, true>`。元素类型采用 `T`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [array.h，107 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L107)

<a id="binding-074df27c62882b86"></a> `Array<T, N, true>`。元素类型采用 `T`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [array.h，107 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L107)

<a id="binding-bc61b2c650d26a59"></a> `Array`。元素类型采用 `T`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [array_subbyte.h，66 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array_subbyte.h#L66)

<a id="binding-bae385ffb4932161"></a> `AffineRank2ColumnMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，745 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L745)

<a id="binding-245b2dcd172a4054"></a> `AffineRank2RowMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，853 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L853)

<a id="binding-38f3b969a43eec34"></a> `AffineRankN`。张量坐标类型采用 `Coord<kRank, Index>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，605 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L605)

<a id="binding-b055c5fd0f928e8b"></a> `ColumnMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，165 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L165)

<a id="binding-97216fbb842b0e1e"></a> `ColumnMajorBlockLinear`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，1008 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L1008)

<a id="binding-4e6c963ae6cfffe7"></a> `ColumnMajorInterleaved`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，366 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L366)

<a id="binding-c25e37d1418a9be5"></a> `ContiguousMatrix`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，478 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L478)

<a id="binding-9ed36ff46efa0d5b"></a> `GeneralMatrix`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，1207 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L1207)

<a id="binding-0118dce3ae22f00b"></a> `RowMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L73)

<a id="binding-94bfe7cd6831fe5d"></a> `RowMajorBlockLinear`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，1108 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L1108)

<a id="binding-cbc2e676148c511a"></a> `RowMajorInterleaved`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，260 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L260)

<a id="binding-549502e4b857ab29"></a> `PitchLinear`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear.h，66 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/pitch_linear.h#L66)

<a id="binding-92cfcdf5e5629e97"></a> `TensorCxRSKx`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，429 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L429)

<a id="binding-d171517e4e415122"></a> `TensorNCHW`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，235 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L235)

<a id="binding-ffe0c017831c1400"></a> `TensorNCxHWx`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，320 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L320)

<a id="binding-ea44747ee26a582a"></a> `TensorNDHWC`。张量坐标类型采用 `Tensor5DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，542 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L542)

<a id="binding-be4da1788717f612"></a> `TensorNHWC`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，88 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L88)

<a id="binding-66e7ef28afa87228"></a> `PackedVectorLayout`。张量坐标类型采用 `Coord<kRank, Index>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [vector.h，58 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/vector.h#L58)

<a id="binding-7c17669fa28a9f04"></a> `Quaternion`。元素类型采用 `typename Base::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [quaternion.h，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/quaternion.h#L67)

<a id="binding-9d7d4bd039c4d6d1"></a> `IdentityTensorLayout`。张量坐标类型采用 `Coord<kRank, Index>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_ref.h，66 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref.h#L66)

<a id="binding-ed62279de86f86fd"></a> `TensorRef`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_ref.h，177 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref.h#L177)

<a id="binding-279017ed4d900c17"></a> `TensorRefPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorRef<Element, Layout> ref_imag`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_ref_planar_complex.h，129 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref_planar_complex.h#L129)

<a id="binding-6352f8ae2657577b"></a> `TensorView`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_view.h，93 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view.h#L93)

<a id="binding-d9ed4dbdead4e553"></a> `TensorViewPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorView<Element, Layout> view_imag`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_view_planar_complex.h，94 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view_planar_complex.h#L94)

<a id="binding-abdae09f3c7a140e"></a> `Matrix`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，89 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/thread/matrix.h#L89)

<a id="binding-76a0dedf2e3cab8c"></a> `ConvFilterFormatTransformer`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [filter_format_transformer.hpp，85 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L85)

<a id="binding-20e0e70ae78ee85d"></a> `PitchLinear2DThreadTileStripminedThreadMap <Shape_, Threads, cutlass::layout::PitchLinearShape<4, 4>>`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，791 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L791)

<a id="binding-c4b920f48e243dd0"></a> `PitchLinearStridedWarpRakedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，365 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L365)

<a id="binding-21ced9192ced53d7"></a> `PitchLinearStripminedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，72 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L72)

<a id="binding-ea2e42027061c6a8"></a> `PitchLinearTilePolicyStripminedThreadContiguous`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，159 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L159)

<a id="binding-690e4b5222da865f"></a> `PitchLinearTilePolicyStripminedThreadStrided`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，187 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L187)

<a id="binding-352e0dcf8605a927"></a> `PitchLinearWarpRakedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，224 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L224)

<a id="binding-77430b3e4b65899c"></a> `PitchLinearWarpStripedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，652 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L652)

<a id="binding-91053ca139fe57a0"></a> `TransposePitchLinearThreadMap`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，490 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L490-L493)

<a id="binding-db552ca9e9f1aa54"></a> `TransposePitchLinearThreadMap2DThreadTile`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，877 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L877-L880)

<a id="binding-5df2fdc96448cfa1"></a> `TransposePitchLinearThreadMapSimt`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，591 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L591-L594)

<a id="binding-7030a5eda5029df2"></a> `Transpose<ElementCount_, layout::PitchLinearShape<4,4> , int8_t>`。元素类型采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [transpose.h，55 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/thread/transpose.h#L55)

<a id="binding-08bd42ea2bec7f49"></a> `EllPredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，987 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L987-L1182)

<a id="binding-c2ffc845a92edaa8"></a> `EllPredicatedTileAccessIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，599 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L599)

<a id="binding-dd8c45a35eda024a"></a> `EllPredicatedTileAccessIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessType_>::CUTLASS_HOST_DEVICE EllPredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，89 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L89)

<a id="binding-d3d26144964ea114"></a> `EllPredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，791 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L791)

<a id="binding-5a2eefd6988e885e"></a> `EllPredicatedTileIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，951 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L951)

<a id="binding-565a39d540f9bea6"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，495 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L495)

<a id="binding-6d8e5b74023a8a0d"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，168 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L168)

[返回PORTABLE primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-1a18788cd)
