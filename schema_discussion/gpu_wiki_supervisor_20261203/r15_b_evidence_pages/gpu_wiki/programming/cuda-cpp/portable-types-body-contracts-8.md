# PORTABLE · 类型如何绑定到实现（8）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-2d09e65292b0de"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L85)

<a id="body-5929e9b426968e"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L76)

<a id="body-72267ce0e2ba21"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L83)

<a id="body-0c0c88a56c76be"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L93)

<a id="body-f12adb3ce2c28c"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L76)

<a id="body-2ca1e307ddcfec"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L248)

<a id="body-fdc592767a94d9"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L78)

<a id="body-d74ba641db5496"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L84)

<a id="body-07b84ade5ca8c6"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L74)

<a id="body-35f729dd035808"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L78)

<a id="body-a6417e2ab4db06"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L248)

<a id="body-006ef09379103f"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L76)

<a id="body-fdc8d9b0b8388e"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L96)

<a id="body-5b5daac0a38554"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L248)

<a id="body-7caef025c60b3a"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L74)

<a id="body-900d753c7177c8"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L96)

<a id="body-4064851932d987"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L85)

<a id="body-72eaf8fb881de8"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L93)

<a id="body-5a03e45cf76faf"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L81)

<a id="body-5979cd2c9b870c"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L84)

<a id="body-b6c9a1db6c05bf"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L76)

<a id="body-128c90140118d3"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L84)

<a id="body-cc01197a6416df"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L83)

<a id="body-1e7437fbb88307"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L93)

<a id="body-8b1c367672e2db"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L84)

<a id="body-9a86b64c2f4217"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L93)

<a id="body-1c6995b5c99a4a"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L90)

<a id="body-9dbb5805255964"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L81)

<a id="body-c190b1f4464d47"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L119)

<a id="body-bae9518c80bbe0"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L119)

<a id="body-c0f417ef244e9a"></a> `SwizzleThreadBlock` 通过 `GemmIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `8`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L108)

<a id="body-e1aa5269cd6c0a"></a> `SwizzleThreadBlock` 通过 `GemmIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `8`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L108)

<a id="body-dddc4456f8623d"></a> `SwizzleThreadBlock` 通过 `GemmIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `8`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L108)

<a id="body-9c914b970bd70a"></a> `SwizzleThreadBlock` 通过 `GemmIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `8`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L96)

<a id="body-41d2fd61e1b489"></a> `SwizzleThreadBlock` 通过 `GemmIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `8`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L96)

<a id="body-b065485ce7a992"></a> `SwizzleThreadBlock` 通过 `StridedDgradIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L93)

<a id="body-0c1c5ffe8b2367"></a> `SwizzleThreadBlock` 通过 `StridedDgradIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L93)

<a id="body-fb73488ab2d41a"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L185)

<a id="body-2dbca1b3f5d770"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L209)

<a id="body-c1f6b173f7d1f8"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L233)

<a id="body-735be20e4a39af"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L279)

<a id="body-802d1d1caf07a8"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L305)

<a id="body-488d20f622e9a1"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L329)

<a id="body-e5415a68ff844c"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L355)

<a id="body-7f2a969a917570"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L381)

<a id="body-a5121334e0ad7c"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L407)

<a id="body-4c6d848a585f8d"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L433)

<a id="body-a0ee032f449efc"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L459)

<a id="body-a054f5f76df786"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L485)

<a id="body-0a9882de7b21f2"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L511)

<a id="body-f70c9ca6a6e546"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L178)

<a id="body-f7cc387f95b6ad"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L204)

<a id="body-cf2314160fb866"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L230)

<a id="body-4f672bf496d6c8"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L256)

<a id="body-054ef8e6bf037d"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L282)

<a id="body-f02c962c410748"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L308)

<a id="body-b926ce015331ea"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L334)

<a id="body-c886cb00b5a13b"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L360)

<a id="body-10a537fb296ad6"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L386)

<a id="body-23bc55154b6a38"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L412)

<a id="body-8de190d5497c89"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L438)

<a id="body-913d31364cabda"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L464)

<a id="body-0c298685ca32a3"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L178)

<a id="body-b1ffb74437cc4d"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L204)

<a id="body-018186930f125f"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L230)

<a id="body-d227ca67e1373d"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L256)

<a id="body-351aa39872c4c3"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L282)

<a id="body-879b45531ad529"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L308)

<a id="body-b9ea45e98c3d07"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L334)

<a id="body-374057771f0dfe"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L360)

<a id="body-d950e515d05799"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L386)

<a id="body-27a75284e92e46"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L412)

<a id="body-ba1aafaa0d5395"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L438)

<a id="body-eb4b4c3fa77f40"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L464)

<a id="body-5b67030bc2f3ec"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L185)

<a id="body-d1d025da2c945d"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L209)

<a id="body-c89d455f3bcce6"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L233)

<a id="body-4d6b686bbd8984"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L279)

<a id="body-4295eb91b2047c"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L305)

<a id="body-d15310f981fe6f"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L329)

<a id="body-242e97e8a94035"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L355)

<a id="body-6a3c61c8def343"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L381)

<a id="body-15a9187b700025"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L407)

<a id="body-cea22482f80a6f"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L433)

<a id="body-bc62bc96432012"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L459)

<a id="body-49efd9fd62abe7"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L485)

<a id="body-9e35b5994d5f0f"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementOutput`, `ElementSource`, `Layout`, `Functor`, `kV`, `ElementCompute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L511)

<a id="body-1de57d573e65de"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Element`, `Element`, `Layout`, `Functor`, `kV`, `Element`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L255)

<a id="body-ef521f6283b3a0"></a> `TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Element`, `Element`, `Layout`, `Functor`, `kV`, `Element`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L255)

<a id="body-57836f8963c1a8"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L100)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
