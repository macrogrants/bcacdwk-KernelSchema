# SM90 collective · 操作数、布局与 tile 的绑定（2）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-96667729815ee6c2"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`；A 的 stride采用 `tuple_element_t<0,StridePairA_>`；B 的 stride采用 `tuple_element_t<0,StridePairB_>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp，99 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L99-L116)

<a id="binding-eb6281dcb1328efc"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp，104 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L104-L114)

<a id="binding-f21bc61bf7fb32b7"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`；A 的存储布局采用 `remove_cvref_t<decltype(get<0>(LayoutPairAE{}))>`；A 的 stride采用 `decltype(stride(LayoutA{}))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp，100 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L100-L117)

<a id="binding-8e08193e066d670c"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`；A 的存储布局采用 `remove_cvref_t<decltype(get<0>(LayoutPairAE{}))>`；A 的 stride采用 `decltype(stride(LayoutA{}))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp，100 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L100-L117)

<a id="binding-2044f5c7da4e34f6"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`；A 的存储布局采用 `remove_cvref_t<decltype(get<0>(LayoutPairAE{}))>`；A 的 stride采用 `decltype(stride(LayoutA{}))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp，101 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L101-L118)

<a id="binding-bd3c78a28ed7c48c"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`；A 的存储布局采用 `remove_cvref_t<decltype(get<0>(LayoutPairAE{}))>`；A 的 stride采用 `decltype(stride(LayoutA{}))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp，102 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L102-L119)

<a id="binding-3a0fce2c626a2579"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`；A 的存储布局采用 `remove_cvref_t<decltype(get<0>(LayoutPairAE{}))>`；A 的 stride采用 `decltype(stride(LayoutA{}))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp，101 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L101-L118)

<a id="binding-534b6a41e328b368"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`；A 的存储布局采用 `remove_cvref_t<decltype(get<0>(LayoutPairAE{}))>`；A 的 stride采用 `decltype(stride(LayoutA{}))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp，101 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L101-L118)

<a id="binding-7484f7923423c248"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`；A 的存储布局采用 `remove_cvref_t<decltype(get<0>(LayoutPairAE{}))>`；A 的 stride采用 `decltype(stride(LayoutA{}))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp，101 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L101-L118)

[返回SM90 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-28819e579)
