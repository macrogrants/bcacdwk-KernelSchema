# SM80 conv · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-4d81fc93a4004d"></a> **`::Conv2dFpropSM80TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-4d81fc93a4004d-d069ea"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 1, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_simt_sm80.cu#L115)

<a id="type-02e188aa39c0c0"></a> **`::Conv3dFpropSM80TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-02e188aa39c0c0-d069ea"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 1, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_fprop_with_broadcast_simt_sm80.cu#L115)

<a id="type-4b0c6c0256a3f4"></a> **`::Deconv2dSM80TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-4b0c6c0256a3f4-d069ea"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 1, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/deconv2d_with_broadcast_simt_sm80.cu#L115)

<a id="type-4be7dcd77b578d"></a> **`::Deconv3dSM80TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-4be7dcd77b578d-d069ea"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 1, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/deconv3d_with_broadcast_simt_sm80.cu#L114)

<a id="type-c1dbeed6640eea"></a> **`::run_fused_conv2d_fprop_optimized_f16_sm80_rf_res`**。

<a id="type-c1dbeed6640eea-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L159)

<a id="type-c1dbeed6640eea-1a3586"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L160)

<a id="type-c1dbeed6640eea-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L161)

<a id="type-c1dbeed6640eea-43e7bf"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L162)

<a id="type-3f81db8772631b"></a> **`::run_fused_conv2d_fprop_optimized_f16_sm80_shmem`**。

<a id="type-3f81db8772631b-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L160)

<a id="type-3f81db8772631b-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L161)

<a id="type-3f81db8772631b-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L162)

<a id="type-3f81db8772631b-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L163)

<a id="type-f8a79e4011eb7f"></a> **`::run_fused_conv2d_fprop_optimized_s8_sm80_rf_res`**。

<a id="type-f8a79e4011eb7f-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L160)

<a id="type-f8a79e4011eb7f-2e54be"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L161)

<a id="type-f8a79e4011eb7f-7d2797"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L162)

<a id="type-f8a79e4011eb7f-83a4b0"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L163)

<a id="type-03f8ddb646bba4"></a> **`::run_fused_conv2d_fprop_optimized_s8_sm80_shmem`**。

<a id="type-03f8ddb646bba4-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L159)

<a id="type-03f8ddb646bba4-81e379"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L160)

<a id="type-03f8ddb646bba4-9f16b8"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L161)

<a id="type-03f8ddb646bba4-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L162)

<a id="type-2f4981e1c9194b"></a> **`::run_nonfused_conv2d_fprop_optimized_f16_sm80`**。

<a id="type-2f4981e1c9194b-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L76)

<a id="type-2f4981e1c9194b-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L77)

<a id="type-2f4981e1c9194b-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L78)

<a id="type-2f4981e1c9194b-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L79)

<a id="type-986b1bd702830e"></a> **`::run_nonfused_conv2d_fprop_optimized_f16_sm80`**。

<a id="type-986b1bd702830e-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L76)

<a id="type-986b1bd702830e-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L77)

<a id="type-986b1bd702830e-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L78)

<a id="type-986b1bd702830e-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L79)

<a id="type-e27368a845634a"></a> **`::run_nonfused_conv2d_fprop_optimized_s8_sm80`**。

<a id="type-e27368a845634a-265ed4"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L75)

<a id="type-e27368a845634a-37b523"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L76)

<a id="type-e27368a845634a-bbe9c6"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L77)

<a id="type-e27368a845634a-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L78)

<a id="type-2f67847e740f00"></a> **`::run_nonfused_conv2d_fprop_optimized_s8_sm80`**。

<a id="type-2f67847e740f00-265ed4"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L75)

<a id="type-2f67847e740f00-37b523"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L76)

<a id="type-2f67847e740f00-bbe9c6"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L77)

<a id="type-2f67847e740f00-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L78)

<a id="type-9bef1219ad27f9"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-9bef1219ad27f9-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L124)

<a id="type-9bef1219ad27f9-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L135)

<a id="type-9bef1219ad27f9-91fd9c"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L146)

<a id="type-9bef1219ad27f9-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L155)

<a id="type-9bef1219ad27f9-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L156)

<a id="type-9bef1219ad27f9-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L172)

<a id="type-9bef1219ad27f9-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L183)

<a id="type-9bef1219ad27f9-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L184)

<a id="type-9bef1219ad27f9-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L185)

<a id="type-9bef1219ad27f9-fdd598"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1, EpilogueOutputOp1::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L210)

<a id="type-9bef1219ad27f9-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L219)

<a id="type-9bef1219ad27f9-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L291)

<a id="type-9bef1219ad27f9-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L307)

<a id="type-9bef1219ad27f9-3e0eb4"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L318)

<a id="type-9bef1219ad27f9-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L343)

<a id="type-46991a4a213b21"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-46991a4a213b21-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L124)

<a id="type-46991a4a213b21-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L135)

<a id="type-46991a4a213b21-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L146)

<a id="type-46991a4a213b21-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L147)

<a id="type-46991a4a213b21-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L158)

<a id="type-46991a4a213b21-103217"></a> MMA warp 级运算 `WarpMmaTensorOp0` 随 `MmaCore0` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L169)

<a id="type-46991a4a213b21-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L170)

<a id="type-46991a4a213b21-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L171)

<a id="type-46991a4a213b21-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L172)

<a id="type-46991a4a213b21-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L175)

<a id="type-46991a4a213b21-fdd598"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1, EpilogueOutputOp1::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L224)

<a id="type-46991a4a213b21-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L233)

<a id="type-46991a4a213b21-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L307)

<a id="type-46991a4a213b21-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L323)

<a id="type-46991a4a213b21-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L345)

<a id="type-46991a4a213b21-4d16f7"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::ColumnMajorInterleaved<16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L362)

[返回SM80 conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-84a9f99af)
