# PORTABLE gemm · 操作数、布局与 tile 的绑定（2）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-fbf7705153a659c4"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm75, int8_t, int8_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 8×8×16；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，238 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L238-L243)

<a id="binding-5ed6d96162785d39"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm75, int8_t, uint8_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 8×8×16；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，264 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L264-L269)

<a id="binding-b7b1302f85e0e9d0"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm75, uint1b_t, uint1b_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 8×8×128；CTA tile采用 128×256×512；warp tile采用 64×64×512。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，446 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L446-L451)

<a id="binding-7cbb025a61e9dac3"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm75, uint4b_t, int4b_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 8×8×32；CTA tile采用 128×256×128；warp tile采用 64×64×128。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，394 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L394-L399)

<a id="binding-5606fe5b37790d7a"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm75, uint4b_t, uint4b_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 8×8×32；CTA tile采用 128×256×128；warp tile采用 64×64×128。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，420 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L420-L425)

<a id="binding-c5c6eed44d6f88bc"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm75, uint8_t, int8_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 8×8×16；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，290 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L290-L295)

<a id="binding-a3d266494eec1422"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm75, uint8_t, uint8_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 8×8×16；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，316 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L316-L321)

<a id="binding-dc89da4787b6f595"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm80, int4b_t, int4b_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 16×8×64；CTA tile采用 128×256×128；warp tile采用 64×64×128。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，650 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L650-L655)

<a id="binding-8bf45ae33e53856c"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm80, int4b_t, uint4b_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 16×8×64；CTA tile采用 128×256×128；warp tile采用 64×64×128。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，676 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L676-L681)

<a id="binding-4e859e01a3dfafe1"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm80, int8_t, int8_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 16×8×32；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，546 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L546-L551)

<a id="binding-2b31f4c0f30f508f"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm80, int8_t, uint8_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 16×8×32；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，572 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L572-L577)

<a id="binding-dc8303e9d5120b94"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm80, uint1b_t, uint1b_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 16×8×256；CTA tile采用 128×256×512；warp tile采用 64×64×512。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，754 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L754-L759)

<a id="binding-c1d7265c50b9195b"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm80, uint4b_t, int4b_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 16×8×64；CTA tile采用 128×256×128；warp tile采用 64×64×128。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，702 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L702-L707)

<a id="binding-0fb9e709cc221285"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm80, uint4b_t, uint4b_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 16×8×64；CTA tile采用 128×256×128；warp tile采用 64×64×128。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，728 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L728-L733)

<a id="binding-7a42c5dab71b8e14"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm80, uint8_t, int8_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 16×8×32；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，598 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L598-L603)

<a id="binding-ec1caf7ec55f59a0"></a> `DefaultGemmConfiguration< arch::OpClassTensorOp, arch::Sm80, uint8_t, uint8_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 128 / sizeof_bits<ElementC>::value, int32_t, float>`；单条指令形状采用 16×8×32；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，624 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L624-L629)

<a id="binding-0522014fdeb8d6d5"></a> `DefaultGemmConfiguration< arch::OpClassWmmaTensorOp, ArchTag, ElementA, ElementB, ElementC, ElementAccumulator>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombination< ElementC, 128 / sizeof_bits<ElementC>::value, ElementAccumulator, ElementAccumulator >`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_gemm_configuration.h，143 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L143)

<a id="binding-beff48e1207aae0a"></a> `DefaultGemmConfiguration<arch::OpClassSimt, ArchTag, int8_t, int8_t, ElementC, int32_t>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombinationClamp< ElementC, 1, int32_t, float >`；单条指令形状采用 1×1×4；CTA tile采用 128×128×32；warp tile采用 32×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，107 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L107-L112)

<a id="binding-64005ba9f17fd07e"></a> `DefaultGemmConfiguration<arch::OpClassTensorOp, arch::Sm80, ElementA, ElementB, ElementC, ElementAccumulator>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombination< ElementC, 128 / sizeof_bits<ElementC>::value, ElementAccumulator, ElementAccumulator>`；单条指令形状采用 16×8×16；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，467 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L467-L472)

<a id="binding-d733e5c25864d9b8"></a> `DefaultGemmConfiguration<arch::OpClassTensorOp, arch::Sm80, double, double, ElementC, ElementAccumulator>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombination< ElementC, 1, ElementAccumulator, ElementAccumulator>`；单条指令形状采用 8×8×4；CTA tile采用 128×128×16；warp tile采用 32×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，493 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L493-L498)

<a id="binding-c3121a28fec70e85"></a> `DefaultGemmConfiguration<arch::OpClassTensorOp, arch::Sm90, double, double, ElementC, ElementAccumulator>`。epilogue 的输出运算采用 `epilogue::thread::LinearCombination< ElementC, 1, ElementAccumulator, ElementAccumulator>`；单条指令形状采用 16×8×4；CTA tile采用 128×256×64；warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_gemm_configuration.h，774 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/default_gemm_configuration.h#L774-L779)

<a id="binding-dae87f3f3caf5fb7"></a> `EllGemm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [ell_gemm.h，605 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/ell_gemm.h#L605)

<a id="binding-fb05978ec99c5751"></a> `Gemm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm.h，586 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm.h#L586)

<a id="binding-153a034bb71f4d53"></a> `GemmArray`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_array.h，544 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_array.h#L544)

<a id="binding-2b1d37f43d99017e"></a> `GemmBatched`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_batched.h，522 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L522)

<a id="binding-489bb87bb926f599"></a> `GemmComplex`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_complex.h，548 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_complex.h#L548)

<a id="binding-67c1d33e8ed9b4f5"></a> `GemmLayernormMainloopFusion`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_layernorm_mainloop_fusion.h，259 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L259)

<a id="binding-e72283517e868303"></a> `GemmSplitKParallel`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_splitk_parallel.h，460 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_splitk_parallel.h#L460)

<a id="binding-526220f57ba01c83"></a> `GemmUniversal`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_universal.h，304 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal.h#L304)

<a id="binding-e9ab1d3f4630736c"></a> `GemmUniversalAdapter< GemmKernel_, cute::enable_if_t<gemm::detail::IsCutlass3GemmKernel<GemmKernel_>::value>>`。目标架构采用 `typename GemmKernel::ArchTag`；A 元素采用 `typename GemmKernel::ElementA`；累加元素采用 `typename GemmKernel::TiledMma::ValTypeC`；B 元素采用 `typename GemmKernel::ElementB`；C 元素采用 `typename GemmKernel::ElementC`；D 元素采用 `typename GemmKernel::ElementD`；epilogue 的输出运算采用 `typename CollectiveEpilogue::ThreadEpilogueOp`；A 的存储布局采用 `gemm::detail::StrideToLayoutTagA_t<typename GemmKernel::StrideA>`；B 的存储布局采用 `gemm::detail::StrideToLayoutTagB_t<typename GemmKernel::StrideB>`；C 的存储布局采用 `gemm::detail::StrideToLayoutTagC_t<typename GemmKernel::StrideC>`；D 的存储布局采用 `gemm::detail::StrideToLayoutTagC_t<typename GemmKernel::StrideD>`；CTA tile采用 `gemm::GemmShape< size<0>(TileShape{}), size<1>(TileShape{}), size<2>(TileShape{})>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_universal_adapter.h，95 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L95-L172)

<a id="binding-49f3a21add2ba620"></a> `GemmUniversalAdapter< GemmKernel_, cute::enable_if_t<not gemm::detail::IsCutlass3GemmKernel<GemmKernel_>::value>>`。目标架构采用 `typename WarpMmaOperator::ArchTag`；A 元素采用 `typename MapArguments::ElementA`；累加元素采用 `typename EpilogueOutputOp::ElementAccumulator`；B 元素采用 `typename MapArguments::ElementB`；C 元素采用 `typename GemmKernel::ElementC`；D 元素采用 `ElementC`；epilogue 的输出运算采用 `typename GemmKernel::EpilogueOutputOp`；单条指令形状采用 `typename GemmKernel::InstructionShape`；A 的存储布局采用 `typename MapArguments::LayoutA`；B 的存储布局采用 `typename MapArguments::LayoutB`；C 的存储布局采用 `typename MapArguments::LayoutC`；D 的存储布局采用 `LayoutC`；CTA tile采用 `typename GemmKernel::Mma::Shape`；warp tile采用 `typename GemmKernel::WarpShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_universal_adapter.h，480 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L480-L534)

<a id="binding-8b3d5ee90144b008"></a> `GemmUniversalBase`。A 元素采用 `typename GemmKernel::ElementA`；累加元素采用 `typename GemmKernel::Mma::ElementC`；B 元素采用 `typename GemmKernel::ElementB`；C 元素采用 `typename GemmKernel::ElementC`；epilogue 的输出运算采用 `typename GemmKernel::EpilogueOutputOp`；A 的存储布局采用 `typename GemmKernel::LayoutA`；B 的存储布局采用 `typename GemmKernel::LayoutB`；C 的存储布局采用 `typename GemmKernel::LayoutC`；CTA tile采用 `typename GemmKernel::Mma::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_universal_base.h，77 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L77-L97)

<a id="binding-c3d701a00935738f"></a> `GemmUniversalStreamkWithBroadcast`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_universal_streamk_with_broadcast.h，258 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L258)

<a id="binding-1d08da898de2d6e6"></a> `GemmUniversalWithBroadcast`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_universal_with_broadcast.h，258 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L258)

<a id="binding-edfbf1da60b6042c"></a> `GemmWithKReduction`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_with_k_reduction.h，282 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_with_k_reduction.h#L282)

<a id="binding-6c0cf35edf968ac5"></a> `Gemv`。A 元素采用 `typename GemvKernel::ElementA`；累加元素采用 `typename GemvKernel::ElementAccumulator`；B 元素采用 `typename GemvKernel::ElementB`；C 元素采用 `typename GemvKernel::ElementC`；epilogue 的输出运算采用 `typename GemvKernel::EpilogueOutputOp`；A 的存储布局采用 `typename GemvKernel::LayoutA`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemv.h，66 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemv.h#L66-L72)

<a id="binding-b2f382e94bf6e0d8"></a> `Rank2K`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_2k.h，413 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/rank_2k.h#L413)

<a id="binding-ee40bda370f72a6f"></a> `RankK`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_k.h，380 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/rank_k.h#L380)

<a id="binding-e203f0626a5fc5c3"></a> `Symm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [symm.h，471 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/symm.h#L471)

<a id="binding-5d595dbe07186b43"></a> `Trmm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [trmm.h，628 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L628)

<a id="binding-b09f33660eda6258"></a> `MainloopSm100ArrayTmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1237 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1237)

<a id="binding-8f5d9f210e179306"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1282 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1282)

<a id="binding-97c932fe55d96212"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1056 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1056)

<a id="binding-2e20fe1582adae2f"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedFastF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1345 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1345)

<a id="binding-f808a00b88b3e477"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedInterleavedComplexTF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1373 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1373)

<a id="binding-571e01163a6c8ea3"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedPlanarComplex`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1299 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1299)

<a id="binding-a24f22f651a077bf"></a> `MainloopSm100RCGroupGemmTmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1252 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1252)

<a id="binding-8ddbf0247efe1937"></a> `MainloopSm100RCGroupGemmTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1267 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1267)

<a id="binding-7414144fbf1c4f1f"></a> `MainloopSm100TmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1026 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1026)

<a id="binding-1a7aad75248d693e"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1071 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1071)

<a id="binding-3929b986db63525d"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockScaledSparse`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1101 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1101)

<a id="binding-9916a129a4c02751"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1041 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1041)

<a id="binding-55a098e147a01e50"></a> `MainloopSm100TmaUmmaWarpSpecializedFastF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1146 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1146)

<a id="binding-7adece4cf5b402dc"></a> `MainloopSm100TmaUmmaWarpSpecializedInterleavedComplexTF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1174 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1174)

<a id="binding-1786f0ae62a90eb3"></a> `MainloopSm100TmaUmmaWarpSpecializedMixedInput`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1202 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1202)

<a id="binding-158a4266ac2e0efc"></a> `MainloopSm100TmaUmmaWarpSpecializedPlanarComplex`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1222 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1222)

<a id="binding-125d17284cbd0c9c"></a> `MainloopSm100TmaUmmaWarpSpecializedSparse`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1086 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1086)

<a id="binding-e683abd1cd653231"></a> `MainloopSm100UmmaCpAsyncWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，984 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L984)

<a id="binding-82cee2a6dc93fc45"></a> `MainloopSm100UmmaMixedTmaCpAsyncWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，997 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L997)

<a id="binding-ad0d36c14931566f"></a> `MainloopSm100UmmaMixedTmaCpAsyncWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1011 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1011)

<a id="binding-2c3cfc52be5a9fc5"></a> `MainloopSm103ArrayTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM103。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1416 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1416)

<a id="binding-14f78ccce0c1e7bf"></a> `MainloopSm103TmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM103。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1394 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1394)

<a id="binding-edfdd233447ff17f"></a> `MainloopSm120ArrayTmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1449 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1449)

<a id="binding-29cd8fc871c7f7ac"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1484 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1484)

<a id="binding-3a00fac4fd0c4aaf"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1555 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1555)

<a id="binding-a0d4e2dc7458c4cf"></a> `MainloopSm120TmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1435 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1435)

<a id="binding-0d05e84d0454371f"></a> `MainloopSm120TmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1469 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1469)

<a id="binding-c4e6f015db0cb720"></a> `MainloopSm120TmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1539 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1539)

<a id="binding-104bc6b9143b3b05"></a> `MainloopSm120TmaWarpSpecializedSparse`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1505 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1505)

<a id="binding-313aa5ea5ea21f52"></a> `MainloopSm120TmaWarpSpecializedSparseBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1522 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1522)

<a id="binding-868f39890fa2aaaf"></a> `MainloopSm70TwoStage`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，182 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L182-L184)

<a id="binding-d4f2c7c79b57c18e"></a> `MainloopSm70TwoStage`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，99 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L99-L101)

<a id="binding-4f0a7777444ba7a7"></a> `MainloopSm70TwoStageUnpredicated`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，174 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L174-L176)

<a id="binding-4c14527d42523ee7"></a> `MainloopSm70TwoStageUnpredicated`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，91 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L91-L93)

<a id="binding-29937990cc0240d7"></a> `MainloopSm80ArrayCpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，214 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L214)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
