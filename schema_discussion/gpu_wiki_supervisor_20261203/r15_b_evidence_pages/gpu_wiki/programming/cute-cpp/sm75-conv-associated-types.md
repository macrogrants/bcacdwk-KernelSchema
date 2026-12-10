# SM75 conv · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-09161df24dc7da"></a> **`conv2d_fprop_with_broadcast_sm75`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-09161df24dc7da-aed0ef"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationBiasElementwise< half_t, float, float, half_t, half_t, 8, epilogue::thread::ReLu<float> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_sm75.cu#L58)

<a id="type-4a13bb1aac93bf"></a> **`::Conv2dFpropSM75TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-4a13bb1aac93bf-15b985"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 8, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_sm75.cu#L113)

<a id="type-b29b2b84e4c03b"></a> **`::run_fused_conv2d_fprop_optimized_f16_sm75_rf_res`**。

<a id="type-b29b2b84e4c03b-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L159)

<a id="type-b29b2b84e4c03b-eed015"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L160)

<a id="type-b29b2b84e4c03b-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L161)

<a id="type-b29b2b84e4c03b-272472"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L162)

<a id="type-707cbfcaaa8231"></a> **`::run_fused_conv2d_fprop_optimized_f16_sm75_shmem`**。

<a id="type-707cbfcaaa8231-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L159)

<a id="type-707cbfcaaa8231-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L160)

<a id="type-707cbfcaaa8231-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L161)

<a id="type-707cbfcaaa8231-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L162)

<a id="type-22f346a3a2c614"></a> **`::run_fused_conv2d_fprop_optimized_s8_sm75_rf_res`**。

<a id="type-22f346a3a2c614-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L160)

<a id="type-22f346a3a2c614-eed015"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L161)

<a id="type-22f346a3a2c614-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L162)

<a id="type-22f346a3a2c614-272472"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L163)

<a id="type-2e85259500d219"></a> **`::run_fused_conv2d_fprop_optimized_s8_sm75_shmem`**。

<a id="type-2e85259500d219-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L158)

<a id="type-2e85259500d219-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L159)

<a id="type-2e85259500d219-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L160)

<a id="type-2e85259500d219-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L161)

<a id="type-2c380abdd5f2ac"></a> **`::run_nonfused_conv2d_fprop_optimized_f16_sm75`**。

<a id="type-2c380abdd5f2ac-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L75)

<a id="type-2c380abdd5f2ac-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L76)

<a id="type-2c380abdd5f2ac-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L77)

<a id="type-2c380abdd5f2ac-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L78)

<a id="type-9146c1d4e80ae3"></a> **`::run_nonfused_conv2d_fprop_optimized_f16_sm75`**。

<a id="type-9146c1d4e80ae3-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L75)

<a id="type-9146c1d4e80ae3-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L76)

<a id="type-9146c1d4e80ae3-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L77)

<a id="type-9146c1d4e80ae3-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L78)

<a id="type-2cbaeb4a81cbe5"></a> **`::run_nonfused_conv2d_fprop_optimized_s8_sm75`**。

<a id="type-2cbaeb4a81cbe5-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L74)

<a id="type-2cbaeb4a81cbe5-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L75)

<a id="type-2cbaeb4a81cbe5-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L76)

<a id="type-2cbaeb4a81cbe5-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L77)

<a id="type-9056788f7f54e9"></a> **`::run_nonfused_conv2d_fprop_optimized_s8_sm75`**。

<a id="type-9056788f7f54e9-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L75)

<a id="type-9056788f7f54e9-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L76)

<a id="type-9056788f7f54e9-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L77)

<a id="type-9056788f7f54e9-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L78)

<a id="type-9a411a25a00c54"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-9a411a25a00c54-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L123)

<a id="type-9a411a25a00c54-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L136)

<a id="type-9a411a25a00c54-91fd9c"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L149)

<a id="type-9a411a25a00c54-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L158)

<a id="type-9a411a25a00c54-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L159)

<a id="type-9a411a25a00c54-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L175)

<a id="type-9a411a25a00c54-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L188)

<a id="type-9a411a25a00c54-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L189)

<a id="type-9a411a25a00c54-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L190)

<a id="type-9a411a25a00c54-a6805e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1 >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L213)

<a id="type-9a411a25a00c54-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L222)

<a id="type-9a411a25a00c54-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L294)

<a id="type-9a411a25a00c54-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L312)

<a id="type-9a411a25a00c54-3e0eb4"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L325)

<a id="type-9a411a25a00c54-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L351)

<a id="type-7516c9a9dd613f"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-7516c9a9dd613f-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L123)

<a id="type-7516c9a9dd613f-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L136)

<a id="type-7516c9a9dd613f-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L149)

<a id="type-7516c9a9dd613f-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L150)

<a id="type-7516c9a9dd613f-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L161)

<a id="type-7516c9a9dd613f-103217"></a> MMA warp 级运算 `WarpMmaTensorOp0` 随 `MmaCore0` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L174)

<a id="type-7516c9a9dd613f-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L175)

<a id="type-7516c9a9dd613f-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L176)

<a id="type-7516c9a9dd613f-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L177)

<a id="type-7516c9a9dd613f-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L180)

<a id="type-7516c9a9dd613f-a6805e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1 >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L227)

<a id="type-7516c9a9dd613f-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L236)

<a id="type-7516c9a9dd613f-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L309)

<a id="type-7516c9a9dd613f-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L327)

<a id="type-7516c9a9dd613f-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L352)

<a id="type-7516c9a9dd613f-4d16f7"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::ColumnMajorInterleaved<16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L371)

[返回SM75 conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-a39db17c2)
