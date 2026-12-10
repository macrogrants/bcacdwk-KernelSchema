# SM70 collective · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-c11cc2259303962d"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm70_mma_twostage.hpp，92 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L92-L344)

<a id="binding-18c8f543d6c73c01"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm70_mma_twostage.hpp，92 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L92-L346)

<a id="binding-74c1c5b56f55f88b"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm70_mma_twostage.hpp，92 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L92-L346)

<a id="binding-0b36bd28bebd7588"></a> `CollectiveMma`。目标架构采用 `typename DispatchPolicy::ArchTag`；累加元素采用 `typename TiledMma::ValTypeC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm70_mma_twostage.hpp，93 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L93-L345)

[返回SM70 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-94e9adf3e)
