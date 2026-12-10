# HOPPER collective · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-ae018e7b036bc75a"></a> `::convert_to_gmma_rs`。A 元素采用 `typename Atom::ValTypeA`；B 元素采用 `typename Atom::ValTypeB`；C 元素采用 `typename Atom::ValTypeC`；MMA 逻辑 M/N/K采用 `typename Atom::Shape_MNK`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [common.hpp，72 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/common.hpp#L72-L86)

<a id="binding-f9073dc56c5b70f2"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`；D 元素采用 `half_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；D 的存储布局采用 列主序；A 的 stride采用 `typename Gemm::GemmKernel::StrideA`；B 的 stride采用 `typename Gemm::GemmKernel::StrideB`；C 的 stride采用 `typename Gemm::GemmKernel::StrideC`；D 的 stride采用 `typename Gemm::GemmKernel::StrideD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [49_collective_builder.cu，264 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L264-L344)

<a id="binding-29eb4357462d40d0"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`；D 元素采用 `half_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；D 的存储布局采用 列主序；A 的 stride采用 `typename Gemm::GemmKernel::StrideA`；B 的 stride采用 `typename Gemm::GemmKernel::StrideB`；C 的 stride采用 `typename Gemm::GemmKernel::StrideC`；D 的 stride采用 `typename Gemm::GemmKernel::StrideD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [49_collective_builder.cu，264 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L264-L344)

<a id="binding-1467ee0a945dc490"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`；D 元素采用 `half_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；D 的存储布局采用 列主序；A 的 stride采用 `typename Gemm::GemmKernel::StrideA`；B 的 stride采用 `typename Gemm::GemmKernel::StrideB`；C 的 stride采用 `typename Gemm::GemmKernel::StrideC`；D 的 stride采用 `typename Gemm::GemmKernel::StrideD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [49_collective_builder.cu，264 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L264-L344)

<a id="binding-88d77a20f03b8021"></a> `MainloopSm90TmaGmmaWarpSpecializedWithPrefetch`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy_extra.hpp，57 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/dispatch_policy_extra.hpp#L57)

<a id="binding-51a4b512f4fadd82"></a> `MainloopSm90TmaGmmaWarpSpecializedWithPrefetch`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy_extra.hpp，57 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/dispatch_policy_extra.hpp#L57)

<a id="binding-269a5c5a889b0ef5"></a> `FmhaBwdMainloopTmaWarpSpecialized`。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_collective_bwd_tma_warpspecialized.hpp，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L67)

<a id="binding-39677ed35c5876d9"></a> `FmhaBwdMainloopTmaWarpSpecialized`。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_collective_bwd_tma_warpspecialized.hpp，67 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L67)

<a id="binding-c33cbc18646c5afe"></a> `FmhaMainloopTma`。cluster 形状采用 `Shape<kClusterM, _1, _1>`；输出元素采用 `ElementAccumulator`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_collective_tma.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L68-L113)

<a id="binding-3f9d37a481087673"></a> `FmhaMainloopTma`。cluster 形状采用 `Shape<kClusterM, _1, _1>`；输出元素采用 `ElementAccumulator`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_collective_tma.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L68-L113)

<a id="binding-4bf56d4a9d15a5f5"></a> `FmhaMainloopTmaWarpSpecialized`。cluster 形状采用 1×1×1；输出元素采用 `ElementAccumulatorPV`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_collective_tma_warpspecialized.hpp，80 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L80-L129)

<a id="binding-38ba6472f1b440b8"></a> `FmhaMainloopTmaWarpSpecialized`。cluster 形状采用 1×1×1；输出元素采用 `ElementAccumulatorPV`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_collective_tma_warpspecialized.hpp，80 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L80-L129)

<a id="binding-35afe2fed73735f2"></a> `::convert_to_gmma_rs`。A 元素采用 `typename Atom::ValTypeA`；B 元素采用 `typename Atom::ValTypeB`；C 元素采用 `typename Atom::ValTypeC`；MMA 逻辑 M/N/K采用 `typename Atom::Shape_MNK`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_common.hpp，143 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_common.hpp#L143-L157)

<a id="binding-d6f8eb26e47ddca7"></a> `::convert_to_gmma_rs`。A 元素采用 `typename Atom::ValTypeA`；B 元素采用 `typename Atom::ValTypeB`；C 元素采用 `typename Atom::ValTypeC`；MMA 逻辑 M/N/K采用 `typename Atom::Shape_MNK`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_common.hpp，143 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_common.hpp#L143-L157)

[返回HOPPER collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-68531528e)
