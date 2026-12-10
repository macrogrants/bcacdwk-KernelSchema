# PORTABLE gemm · 操作数、布局与 tile 的绑定（7）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-1fff637dde7cef30"></a> `Testbed`。计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16；CTA tile采用 128×128×32；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_layernorm.cu，271 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L271-L292)

<a id="binding-4e731bd7fc7adc18"></a> `EpilogueVisitorLayerNorm`。输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_with_layernorm.h，281 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L281)

<a id="binding-aeae7c3cc71d51f6"></a> `EpilogueVisitorLayerNorm`。输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_with_layernorm.h，281 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L281)

<a id="binding-f9c693547657068c"></a> `EpilogueVisitorLayerNorm`。输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_with_layernorm.h，281 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L281)

<a id="binding-0341831e77c12aa5"></a> `GemmLayernorm`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_with_layernorm.h，705 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L705)

<a id="binding-d7522c834669737f"></a> `GemmLayernorm`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_with_layernorm.h，705 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L705)

<a id="binding-782ca56b01e48aaa"></a> `GemmLayernorm`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_with_layernorm.h，705 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L705)

<a id="binding-be520e62356bca88"></a> `::main`。目标架构采用 SM80；A 元素采用 `double`；累加元素采用 `double`；B 元素采用 `double`；输出元素采用 `double`；epilogue 的输出运算采用 `epilogue::thread::LinearCombination< ElementOutput, 1, ElementAccumulator, ElementAccumulator>`；单条指令形状采用 8×8×4；A 的存储布局采用 列主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；CTA tile采用 32×32×16；warp tile采用 16×16×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [syr2k_grouped.cu，1345 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/38_syr2k_grouped/syr2k_grouped.cu#L1345-L1366)

<a id="binding-e32801e681a53c55"></a> `BaseTestbed`。A 元素采用 `typename Rank2K::ElementA`；累加元素采用 `typename Rank2K::ElementAccumulator`；B 元素采用 `typename Rank2K::ElementB`；C 元素采用 `typename Rank2K::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Rank2K::Rank2Kkernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Rank2K::LayoutA`；B 的存储布局采用 `typename Rank2K::LayoutB`；C 的存储布局采用 `typename Rank2K::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [syr2k_grouped.cu，433 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/38_syr2k_grouped/syr2k_grouped.cu#L433-L443)

<a id="binding-8000b856a76b5e5a"></a> `Testbed::profile_GEMM_permute`。epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_permute.cu，628 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L628-L672)

<a id="binding-66109e60b25e8c52"></a> `Testbed::profile_GEMM_permute`。epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_permute.cu，628 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L628-L672)

<a id="binding-2095a2e15cc987a2"></a> `Testbed::validate`。epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_permute.cu，559 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L559-L588)

<a id="binding-67590f87820691bd"></a> `Testbed::validate`。epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_permute.cu，559 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L559-L588)

<a id="binding-04e1c2ce7c046fd5"></a> `gemm_permute`。累加元素采用 `float`；输出元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_permute.cu，128 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L128-L129)

<a id="binding-8d45a5471457b95e"></a> `gemm_permute`。累加元素采用 `float`；输出元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_permute.cu，128 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L128-L129)

<a id="binding-bf54d885a58c1071"></a> `TensorCWHDN`。张量坐标类型采用 `Tensor5DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，403 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/39_gemm_permute/layouts.h#L403)

<a id="binding-9cdc33c3f65668f4"></a> `TensorCWHDN`。张量坐标类型采用 `Tensor5DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，403 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/layouts.h#L403)

<a id="binding-8ff2f6c477ef7554"></a> `TensorCWHDN`。张量坐标类型采用 `Tensor5DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，403 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/layouts.h#L403)

<a id="binding-19d12d3383dde817"></a> `TensorCWHN`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，64 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/39_gemm_permute/layouts.h#L64)

<a id="binding-17b193619690819f"></a> `TensorCWHN`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/layouts.h#L64)

<a id="binding-d417ecbf9c87f7e8"></a> `TensorCWHN`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，64 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/layouts.h#L64)

<a id="binding-02ffa8a50d250234"></a> `TensorNCWH`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，290 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/39_gemm_permute/layouts.h#L290)

<a id="binding-0dc0ab5e2632123a"></a> `TensorNCWH`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，290 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/layouts.h#L290)

<a id="binding-6c41f700c19be883"></a> `TensorNCWH`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，290 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/layouts.h#L290)

<a id="binding-400d25450027cb4b"></a> `TensorNHCW`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，177 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/39_gemm_permute/layouts.h#L177)

<a id="binding-7edfd969efa3a45d"></a> `TensorNHCW`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，177 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/layouts.h#L177)

<a id="binding-7bb443b975a00318"></a> `TensorNHCW`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [layouts.h，177 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/layouts.h#L177)

<a id="binding-9878dd71f39b63bf"></a> `DefaultFMHAGrouped::MM0`。A 元素采用 `scalar_t`；累加元素采用 `accum_t`；B 元素采用 `scalar_t`；C 元素采用 `scalar_t`；单条指令形状采用 `typename GemmType::InstructionShape`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序；CTA tile采用 `gemm::GemmShape<kQueriesPerBlock, kKeysPerBlock, GemmType::ThreadK>`；warp tile采用 `gemm::GemmShape<32, 32, GemmType::WarpK>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_fmha_grouped.h，106 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L106-L132)

<a id="binding-3ed2be360c94dae7"></a> `DefaultFMHAGrouped::MM1`。A 元素采用 `scalar_t`；累加元素采用 `accum_t`；B 元素采用 `scalar_t`；C 元素采用 `output_accum_t`；epilogue 的输出运算采用 `typename DefaultConfig::EpilogueOutputOp`；单条指令形状采用 `typename MM0::InstructionShape`；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；CTA tile采用 `typename MM0::ThreadblockShape`；warp tile采用 `typename MM0::WarpShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_fmha_grouped.h，192 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L192-L219)

<a id="binding-8279f1880e77cc5a"></a> `FMHAGrouped`。A 元素采用 `scalar_t`；累加元素采用 `accum_t`；B 元素采用 `scalar_t`；C 元素采用 `accum_t`；epilogue 的输出运算采用 `typename MM1::EpilogueOutputOp`；单条指令形状采用 `typename MM1::InstructionShape`；A 的存储布局采用 `typename MM0::LayoutA`；B 的存储布局采用 `typename MM0::ElementB`；C 的存储布局采用 `typename MM1::ElementC`；CTA tile采用 `typename MM0::ThreadblockShape`；warp tile采用 `typename MM1::WarpShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_grouped.h，98 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L98-L137)

<a id="binding-2eace72dc48a18f6"></a> `FMHAGrouped::iterator_V`。条件分支 (!kKeepOutputInRF)。计算元素采用 `typename DefaultOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_grouped.h，760 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L760)

<a id="binding-5ba7a10d421c22f6"></a> `FMHAGrouped::operator()`。条件分支 (kKeepOutputInRF)。计算元素采用 `typename DefaultOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_grouped.h，824 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L824)

<a id="binding-dd70569b20fef9e0"></a> `TestbedAttention`。累加元素采用 `typename Attention::accum_t`；计算元素采用 `typename Attention::accum_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fused_multihead_attention_fixed_seqlen.cu，329 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L329-L333)

<a id="binding-c7b5bcac2d25fb21"></a> `TestbedAttention`。累加元素采用 `typename Attention::accum_t`；计算元素采用 `typename Attention::accum_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fused_multihead_attention_fixed_seqlen.cu，329 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L329-L333)

<a id="binding-3f912a1987375e25"></a> `TestbedAttention`。累加元素采用 `accum_t`；计算元素采用 `accum_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fused_multihead_attention_variable_seqlen.cu，389 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L389-L394)

<a id="binding-9747a7934d62fd87"></a> `TestbedAttention`。累加元素采用 `accum_t`；计算元素采用 `accum_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fused_multihead_attention_variable_seqlen.cu，389 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L389-L394)

<a id="binding-3ce1ca4f8dd302d5"></a> `CustomMmaMultistage`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [custom_mma_multistage.h，127 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L127)

<a id="binding-6a36fc2eb34a2469"></a> `CustomMmaMultistage`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [custom_mma_multistage.h，127 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L127)

<a id="binding-5e350e6433351440"></a> `CustomMmaPipelined`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [custom_mma_pipelined.h，132 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_pipelined.h#L132)

<a id="binding-4f1086ddd0e3a3b3"></a> `CustomMmaPipelined`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [custom_mma_pipelined.h，132 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_pipelined.h#L132)

<a id="binding-e67fbc8148c780e8"></a> `FindDefaultMma`。目标架构采用 SM80；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [find_default_mma.h，151 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L151-L153)

<a id="binding-17b7384c6b0bf5e2"></a> `FindDefaultMma`。目标架构采用 SM80；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [find_default_mma.h，151 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L151-L153)

<a id="binding-7b25415b7af7ed3f"></a> `FindDefaultMma`。目标架构采用 SM80；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [find_default_mma.h，151 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L151-L153)

<a id="binding-dd7a726755567b5f"></a> `AccumLambdaIteratorSimt`。元素类型采用 `typename T::Element`；形状采用 `typename T::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_accum_lambda_iterator.h，236 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L236-L238)

<a id="binding-9cdae895fc86dd33"></a> `AccumLambdaIteratorSimt`。元素类型采用 `typename T::Element`；形状采用 `typename T::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_accum_lambda_iterator.h，236 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L236-L238)

<a id="binding-08af96c39708d439"></a> `AccumLambdaIteratorSm70`。元素类型采用 `accum_t`；单条指令形状采用 `typename T::InstructionShape`；形状采用 `typename T::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_accum_lambda_iterator.h，127 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L127-L130)

<a id="binding-799d8941f1ffb47b"></a> `AccumLambdaIteratorSm70`。元素类型采用 `accum_t`；单条指令形状采用 `typename T::InstructionShape`；形状采用 `typename T::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_accum_lambda_iterator.h，127 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L127-L130)

<a id="binding-c960a41e43e92bf3"></a> `AccumLambdaIteratorSm80`。单条指令形状采用 `typename T::InstructionShape`；形状采用 `typename T::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_accum_lambda_iterator.h，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L54-L56)

<a id="binding-4bbc86026b5bb240"></a> `AccumLambdaIteratorSm80`。单条指令形状采用 `typename T::InstructionShape`；形状采用 `typename T::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_accum_lambda_iterator.h，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L54-L56)

<a id="binding-d7815c421ffa7bce"></a> `::accumToSmem`。元素类型采用 `typename IteratorC::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，1863 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1863)

<a id="binding-ae78ff37d2b776e0"></a> `::accumToSmem`。元素类型采用 `typename IteratorC::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，1863 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1863)

<a id="binding-95f48c3bef8c72a7"></a> `::accumToSmem`。元素类型采用 `typename IteratorC::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，1863 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1863)

<a id="binding-612e2f0d48364bb6"></a> `B2bGemm`。元素类型采用 `accum_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，1676 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1676)

<a id="binding-e352e0261074cdf6"></a> `B2bGemm`。元素类型采用 `accum_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，1676 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1676)

<a id="binding-8ea0e169880e9b99"></a> `B2bGemm`。元素类型采用 `accum_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，1676 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1676)

<a id="binding-d6dcedf1ccb66255"></a> `DefaultMmaFromSharedMemory`。单条指令形状采用 `typename Policy_::Operator::InstructionShape`；warp tile采用 `typename Policy_::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_from_smem.h，1343 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1343-L1435)

<a id="binding-1bdf7b2a4d2e62dd"></a> `DefaultMmaFromSharedMemory`。单条指令形状采用 `typename Policy_::Operator::InstructionShape`；warp tile采用 `typename Policy_::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_from_smem.h，1343 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1343-L1435)

<a id="binding-665fd0f1b68d5ae3"></a> `DefaultMmaFromSharedMemory`。单条指令形状采用 `typename Policy_::Operator::InstructionShape`；warp tile采用 `typename Policy_::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_from_smem.h，1343 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1343-L1435)

<a id="binding-5e2241993d761d02"></a> `MmaMultistageFromSharedMemory`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，779 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L779)

<a id="binding-0a12817c080b39cb"></a> `MmaMultistageFromSharedMemory`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，779 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L779)

<a id="binding-8b2514aad4f2490e"></a> `MmaMultistageFromSharedMemory`。目标架构采用 SM80。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，779 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L779)

<a id="binding-978bc8d474ac27ae"></a> `MmaPipelinedFromSharedMemory`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，418 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L418)

<a id="binding-da8640618d993cc6"></a> `MmaPipelinedFromSharedMemory`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，418 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L418)

<a id="binding-66b277855a1ff8f0"></a> `MmaPipelinedFromSharedMemory`。目标架构采用 `typename Policy::Operator::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_from_smem.h，418 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L418)

<a id="binding-5af26c008d93cecb"></a> `DefaultGemmType`。下列对应各自行号的局部作用域。单条指令形状采用 1×1×1（源 156 行）；单条指令形状采用 16×8×8（源 188 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_kernel_utils.h，156 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L156-L188)

<a id="binding-3c5ba3a703ffdea7"></a> `DefaultGemmType`。下列对应各自行号的局部作用域。单条指令形状采用 1×1×1（源 156 行）；单条指令形状采用 16×8×8（源 188 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_kernel_utils.h，156 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L156-L188)

<a id="binding-d3bd20cb8fedff53"></a> `DefaultGemmType< ArchTag, float, typename cutlass::platform::enable_if< ArchTag::kMinComputeCapability >= 80>::type`。单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_kernel_utils.h，172 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L172)

<a id="binding-368f47fcb582d54d"></a> `DefaultGemmType< ArchTag, float, typename cutlass::platform::enable_if< ArchTag::kMinComputeCapability >= 80>::type`。单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_kernel_utils.h，172 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L172)

<a id="binding-4e11358ec8304b34"></a> `DefaultGemmType<cutlass::arch::Sm70, cutlass::half_t, void>`。单条指令形状采用 8×8×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_kernel_utils.h，199 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L199)

<a id="binding-17adbfa18dc0fca2"></a> `DefaultGemmType<cutlass::arch::Sm70, cutlass::half_t, void>`。单条指令形状采用 8×8×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_kernel_utils.h，199 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L199)

<a id="binding-ad8bb54ac48c13b7"></a> `gemm_kernel_utils`。下列对应各自行号的局部作用域。目标架构采用 SM50（源 78 行）；目标架构采用 SM70（源 75 行）；目标架构采用 SM75（源 72 行）；目标架构采用 SM80（源 69 行）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_kernel_utils.h，69 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L69-L78)

<a id="binding-e723b83eff7c78ad"></a> `gemm_kernel_utils`。下列对应各自行号的局部作用域。目标架构采用 SM50（源 78 行）；目标架构采用 SM70（源 75 行）；目标架构采用 SM75（源 72 行）；目标架构采用 SM80（源 69 行）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gemm_kernel_utils.h，69 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L69-L78)

<a id="binding-6e8cbc45acd59159"></a> `DefaultWarpIteratorAFromSharedMemory`。下列对应各自行号的局部作用域。单条指令形状采用 16×8×8（源 87 行）；单条指令形状采用 `gemm::GemmShape<16, 8, kInstrK>`（源 69 行）；warp tile采用 `MatrixShape<32, 32>`（源 68 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_warp_iterator_from_smem.h，68 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L68-L87)

<a id="binding-0ab98b812015ca5a"></a> `DefaultWarpIteratorAFromSharedMemory`。下列对应各自行号的局部作用域。单条指令形状采用 16×8×8（源 87 行）；单条指令形状采用 `gemm::GemmShape<16, 8, kInstrK>`（源 69 行）；warp tile采用 `MatrixShape<32, 32>`（源 68 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_warp_iterator_from_smem.h，68 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L68-L87)

<a id="binding-dc85fa34439a70ea"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<1, 1, 1>, RegularWarpIterator, Policy>`。单条指令形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_warp_iterator_from_smem.h，132 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L132)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
