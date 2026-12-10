# SM80 collective · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-f1d62b10e2488c5a"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm80_mma_multistage.hpp，93 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L93-L393)

<a id="binding-1099d99a8e5387a9"></a> `CollectiveInverse::compute_diagonal_inverse_NxN`。计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [collective_inverse.hpp，798 行起](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L798)

<a id="binding-bef0dd696c90d8c0"></a> `CollectiveInverseTF32::compute_diagonal_inverse_NxN`。计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [collective_inverse.hpp，279 行起](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L279)

<a id="binding-c79eabb19e0c9988"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm80_mma_array_multistage.hpp，104 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L104-L112)

<a id="binding-998d55bcf0875129"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm80_mma_array_multistage.hpp，104 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L104-L112)

<a id="binding-15e7863fac0e8c2b"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm80_mma_multistage.hpp，92 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L92-L408)

<a id="binding-67fc789f5fecbf96"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm80_mma_multistage.hpp，92 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L92-L408)

<a id="binding-85a0abd86be3b2d4"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm80_mma_multistage.hpp，93 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L93-L409)

[返回SM80 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-dee710a99)
