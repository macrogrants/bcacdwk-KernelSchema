# SM80 gemm · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-4a71d7e48539d1"></a> **`sm80_gemm_f64_f64_f64_tensor_op_f64`**。

<a id="type-4a71d7e48539d1-9e258a"></a> `SM80_Device_Gemm_f64n_f64t_f64n_tensor_op_f64 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L65)

<a id="type-dc4785a77d39cd"></a> **`sm80_gemm_s8_s8_s32_tensor_op`**。

<a id="type-dc4785a77d39cd-9e258a"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x128x32_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_s8_s8_s32_tensor_op.cu#L76)

<a id="type-8e70f98fbcef60"></a> **`sm80_gemm_f32_f32_f32_simt`**。

<a id="type-8e70f98fbcef60-9e258a"></a> `SM80_Device_Gemm_f32n_f32n_f32n_simt_f32 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L62)

<a id="type-747e7feaa728dd"></a> **`fused_two_gemms_grouped_f16_sm80_rf`**。

<a id="type-747e7feaa728dd-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L64)

<a id="type-747e7feaa728dd-eed015"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L65)

<a id="type-747e7feaa728dd-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L66)

<a id="type-747e7feaa728dd-272472"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L67)

<a id="type-fad14900b65a4b"></a> **`sm80_gemm_tf32_tf32_f32_tensor_op_f32`**。

<a id="type-fad14900b65a4b-9e258a"></a> `SM80_Device_Gemm_tf32n_tf32n_f32n_tensor_op_f32 / 128x128x32_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L65)

<a id="type-90ac6b8e139f05"></a> **`sm80_gemm_tf32_tf32_f32_tensor_op_f32`**。

<a id="type-90ac6b8e139f05-9e258a"></a> `SM80_Device_Gemm_tf32n_tf32n_f32n_tensor_op_f32 / 128x128x32_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L65)

<a id="type-4ae1631b648749"></a> **`fused_two_gemms_grouped_f16_sm80_rf`**。

<a id="type-4ae1631b648749-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L64)

<a id="type-4ae1631b648749-eed015"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L65)

<a id="type-4ae1631b648749-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L66)

<a id="type-4ae1631b648749-272472"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L67)

<a id="type-95b9a05a6cd5ab"></a> **`sm80_gemm_s8_s8_s32_tensor_op`**。

<a id="type-95b9a05a6cd5ab-9e258a"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x128x32_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_s8_s8_s32_tensor_op.cu#L76)

<a id="type-73456bf989f2d0"></a> **`sm80_gemm_f64_f64_f64_simt`**。

<a id="type-73456bf989f2d0-9e258a"></a> `SM80_Device_Gemm_f64n_f64n_f64n_simt_f64 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L62)

<a id="type-1950f05652f6f1"></a> **`sm80_gemm_f64_f64_f64_simt`**。

<a id="type-1950f05652f6f1-9e258a"></a> `SM80_Device_Gemm_f64n_f64n_f64n_simt_f64 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L62)

<a id="type-5500f227d202ce"></a> **`sm80_gemm_f64_f64_f64_tensor_op_f64`**。

<a id="type-5500f227d202ce-9e258a"></a> `SM80_Device_Gemm_f64n_f64t_f64n_tensor_op_f64 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L65)

<a id="type-e2d6f580537799"></a> **`fused_two_gemms_grouped_f16_sm80_rf`**。

<a id="type-e2d6f580537799-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L64)

<a id="type-e2d6f580537799-eed015"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L65)

<a id="type-e2d6f580537799-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L66)

<a id="type-e2d6f580537799-272472"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L67)

<a id="type-9049833523da28"></a> **`sm80_gemm_f32_f32_f32_simt`**。

<a id="type-9049833523da28-9e258a"></a> `SM80_Device_Gemm_f32n_f32n_f32n_simt_f32 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L62)

<a id="type-e95706cb8dd3c0"></a> **`sm80_gemm_f16_f16_f32_tensor_op_f32`**。条件 `编译分支 1`。

<a id="type-e95706cb8dd3c0-9e258a"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32_3x / 128x128x32_64x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f16_f16_f32_tensor_op_f32.cu#L64)

<a id="type-bddde2def07c70"></a> **`sm80_gemm_f16_f16_f32_tensor_op_f32`**。条件 `编译分支 1`。

<a id="type-bddde2def07c70-9e258a"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32_3x / 128x128x32_64x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f16_f16_f32_tensor_op_f32.cu#L64)

<a id="type-d9476e7a7ce8ae"></a> **`gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-d9476e7a7ce8ae-72db67"></a> 回写路径 `EpilogueDirectStore` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueDirectStore< typename GemmBase::GemmKernel::Epilogue >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80.cu#L92)

<a id="type-d9476e7a7ce8ae-d7020f"></a> `SM80_Device_GemmUniversal_DirectStore_f16n_f16t_f32n_tensor_op_f32 / 128x128x32_64x64x32`。 GEMM kernel 在此以问题形状 `GemmBase::GemmKernel::Mma`、主循环 `EpilogueDirectStore` 和 epilogue `GemmBase::GemmKernel::ThreadblockSwizzle` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80.cu#L97)

<a id="type-fba0a5bc3526ae"></a> **`gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-fba0a5bc3526ae-72db67"></a> 回写路径 `EpilogueDirectStore` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueDirectStore< typename GemmBase::GemmKernel::Epilogue >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80.cu#L92)

<a id="type-fba0a5bc3526ae-d7020f"></a> `SM80_Device_GemmUniversal_DirectStore_f16n_f16t_f32n_tensor_op_f32 / 128x128x32_64x64x32`。 GEMM kernel 在此以问题形状 `GemmBase::GemmKernel::Mma`、主循环 `EpilogueDirectStore` 和 epilogue `GemmBase::GemmKernel::ThreadblockSwizzle` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80.cu#L97)

<a id="type-b8c0eb6421be2f"></a> **`gemm_complex_sm80`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-b8c0eb6421be2f-3622d7"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaComplexTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm80.cu#L73)

<a id="type-10be5e9172802a"></a> **`gemm_sm80`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-10be5e9172802a-c30e19"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L67)

<a id="type-c4385577f2077a"></a> **`gemm_sm80`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-c4385577f2077a-c30e19"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L67)

<a id="type-86df458acf2b2c"></a> **`gemm_complex_sm80`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-86df458acf2b2c-3622d7"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaComplexTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm80.cu#L73)

<a id="type-a738a0ca53c517"></a> **`gemm_sparse_sm80`**。条件 `编译分支 defined(CUTLASS_ARCH_SPARSE_MMA_SM80_SUPPORTED)`。

<a id="type-a738a0ca53c517-6f20c7"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultSparseMmaTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L67)

<a id="type-70b2d4308752f8"></a> **`gemm_sparse_sm80`**。条件 `编译分支 defined(CUTLASS_ARCH_SPARSE_MMA_SM80_SUPPORTED)`。

<a id="type-70b2d4308752f8-6f20c7"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultSparseMmaTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L67)

<a id="type-eb6ac6a0976e6d"></a> **`::Conv2dFpropSM80TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-eb6ac6a0976e6d-d069ea"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 1, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_with_broadcast_simt_sm80.cu#L115)

<a id="type-59f600aaccb63e"></a> **`::Conv3dFpropSM80TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-59f600aaccb63e-d069ea"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 1, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_fprop_with_broadcast_simt_sm80.cu#L115)

<a id="type-3529c3146ff54f"></a> **`::Deconv2dSM80TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-3529c3146ff54f-d069ea"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 1, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/deconv2d_with_broadcast_simt_sm80.cu#L115)

<a id="type-16f73eb8feefe1"></a> **`::Deconv3dSM80TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-16f73eb8feefe1-d069ea"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 1, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/deconv3d_with_broadcast_simt_sm80.cu#L114)

<a id="type-7485da3bcafbe5"></a> **`::add_pointer_offset`**。

<a id="type-7485da3bcafbe5-1d5403"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L107)

<a id="type-7485da3bcafbe5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L122)

<a id="type-7485da3bcafbe5-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L131)

<a id="type-7485da3bcafbe5-5ef92b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L862)

<a id="type-f4491392e2073e"></a> **`::add_pointer_offset`**。

<a id="type-f4491392e2073e-1d5403"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L107)

<a id="type-f4491392e2073e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L122)

<a id="type-f4491392e2073e-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L131)

<a id="type-f4491392e2073e-5ef92b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L862)

<a id="type-af48d50bc98ff5"></a> **`::add_pointer_offset`**。

<a id="type-af48d50bc98ff5-1d5403"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L107)

<a id="type-af48d50bc98ff5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L122)

<a id="type-af48d50bc98ff5-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L131)

<a id="type-af48d50bc98ff5-5ef92b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L862)

<a id="type-d397449c69a238"></a> **`::add_pointer_offset`**。

<a id="type-d397449c69a238-8929f9"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L107)

<a id="type-d397449c69a238-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L122)

<a id="type-d397449c69a238-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L131)

<a id="type-d397449c69a238-10572c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1153)

<a id="type-d397449c69a238-1d5403"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1900)

<a id="type-d397449c69a238-5ef92b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2209)

<a id="type-7729359085a014"></a> **`::add_pointer_offset`**。

<a id="type-7729359085a014-8929f9"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L107)

<a id="type-7729359085a014-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L122)

<a id="type-7729359085a014-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L131)

<a id="type-7729359085a014-10572c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1153)

<a id="type-7729359085a014-1d5403"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1900)

<a id="type-7729359085a014-5ef92b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2209)

<a id="type-5f308144aa9656"></a> **`::add_pointer_offset`**。

<a id="type-5f308144aa9656-8929f9"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L107)

<a id="type-5f308144aa9656-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L122)

<a id="type-5f308144aa9656-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L131)

<a id="type-5f308144aa9656-10572c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1153)

<a id="type-5f308144aa9656-1d5403"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1900)

<a id="type-5f308144aa9656-5ef92b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2209)

<a id="type-c0c9c67ece07fe"></a> **`::run_fused_conv2d_fprop_optimized_f16_sm80_rf_res`**。

<a id="type-c0c9c67ece07fe-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L159)

<a id="type-c0c9c67ece07fe-1a3586"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L160)

<a id="type-c0c9c67ece07fe-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L161)

<a id="type-c0c9c67ece07fe-43e7bf"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L162)

<a id="type-9aa374bf1a6adf"></a> **`::run_fused_conv2d_fprop_optimized_f16_sm80_shmem`**。

<a id="type-9aa374bf1a6adf-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L160)

<a id="type-9aa374bf1a6adf-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L161)

<a id="type-9aa374bf1a6adf-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L162)

<a id="type-9aa374bf1a6adf-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L163)

<a id="type-7b33fbf295eec2"></a> **`::run_fused_conv2d_fprop_optimized_s8_sm80_rf_res`**。

<a id="type-7b33fbf295eec2-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L160)

<a id="type-7b33fbf295eec2-2e54be"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L161)

<a id="type-7b33fbf295eec2-7d2797"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L162)

<a id="type-7b33fbf295eec2-83a4b0"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L163)

<a id="type-a4d2af5d0f044b"></a> **`::run_fused_conv2d_fprop_optimized_s8_sm80_shmem`**。

<a id="type-a4d2af5d0f044b-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L159)

<a id="type-a4d2af5d0f044b-81e379"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L160)

<a id="type-a4d2af5d0f044b-9f16b8"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L161)

<a id="type-a4d2af5d0f044b-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L162)

<a id="type-dd282f53fb1e14"></a> **`::run_fused_gemm_f16_sm80_rf_res`**。

<a id="type-dd282f53fb1e14-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L140)

<a id="type-dd282f53fb1e14-eed015"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L141)

<a id="type-dd282f53fb1e14-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L142)

<a id="type-dd282f53fb1e14-272472"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L143)

<a id="type-3f654712190cdf"></a> **`::run_fused_gemm_f16_sm80_rf_res`**。

<a id="type-3f654712190cdf-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L140)

<a id="type-3f654712190cdf-eed015"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L141)

<a id="type-3f654712190cdf-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L142)

<a id="type-3f654712190cdf-272472"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L143)

<a id="type-4e30dc211c6ffb"></a> **`::run_fused_gemm_f16_sm80_shmem`**。

<a id="type-4e30dc211c6ffb-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L140)

<a id="type-4e30dc211c6ffb-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L141)

<a id="type-4e30dc211c6ffb-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L142)

<a id="type-4e30dc211c6ffb-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L143)

<a id="type-4171a7ed367a9f"></a> **`::run_fused_gemm_f16_sm80_shmem`**。

<a id="type-4171a7ed367a9f-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L140)

<a id="type-4171a7ed367a9f-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L141)

<a id="type-4171a7ed367a9f-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L142)

<a id="type-4171a7ed367a9f-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L143)

<a id="type-4cf02d7eeebc65"></a> **`::run_fused_gemm_s8_sm80_rf_res`**。

<a id="type-4cf02d7eeebc65-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L149)

<a id="type-4cf02d7eeebc65-2e54be"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L150)

<a id="type-4cf02d7eeebc65-7d2797"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L151)

<a id="type-4cf02d7eeebc65-83a4b0"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L152)

<a id="type-64db4415c87dbf"></a> **`::run_fused_gemm_s8_sm80_rf_res`**。

<a id="type-64db4415c87dbf-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L149)

<a id="type-64db4415c87dbf-2e54be"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L150)

<a id="type-64db4415c87dbf-7d2797"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L151)

<a id="type-64db4415c87dbf-83a4b0"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L152)

<a id="type-a507d21ac1f597"></a> **`::run_fused_gemm_s8_sm80_rf_res_batch`**。

<a id="type-a507d21ac1f597-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L236)

<a id="type-a507d21ac1f597-2e54be"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L237)

<a id="type-a507d21ac1f597-7d2797"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L238)

<a id="type-a507d21ac1f597-83a4b0"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L240)

<a id="type-bb67704c3e7a05"></a> **`::run_fused_gemm_s8_sm80_rf_res_batch`**。

<a id="type-bb67704c3e7a05-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L236)

<a id="type-bb67704c3e7a05-2e54be"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L237)

<a id="type-bb67704c3e7a05-7d2797"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L238)

<a id="type-bb67704c3e7a05-83a4b0"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L240)

<a id="type-aa59586a4f1497"></a> **`::run_fused_gemm_s8_sm80_shmem`**。

<a id="type-aa59586a4f1497-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L148)

<a id="type-aa59586a4f1497-81e379"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L149)

<a id="type-aa59586a4f1497-9f16b8"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L150)

<a id="type-aa59586a4f1497-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L151)

<a id="type-443700e0925dc1"></a> **`::run_fused_gemm_s8_sm80_shmem`**。

<a id="type-443700e0925dc1-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L148)

<a id="type-443700e0925dc1-81e379"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L149)

<a id="type-443700e0925dc1-9f16b8"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L150)

<a id="type-443700e0925dc1-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L151)

<a id="type-a5ff596f572dab"></a> **`::run_nonfused_conv2d_fprop_optimized_f16_sm80`**。

<a id="type-a5ff596f572dab-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L76)

<a id="type-a5ff596f572dab-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L77)

<a id="type-a5ff596f572dab-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L78)

<a id="type-a5ff596f572dab-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L79)

<a id="type-aca32773027f9c"></a> **`::run_nonfused_conv2d_fprop_optimized_f16_sm80`**。

<a id="type-aca32773027f9c-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L76)

<a id="type-aca32773027f9c-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L77)

<a id="type-aca32773027f9c-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L78)

<a id="type-aca32773027f9c-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L79)

<a id="type-5be21bf7afdeaf"></a> **`::run_nonfused_conv2d_fprop_optimized_s8_sm80`**。

<a id="type-5be21bf7afdeaf-265ed4"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L75)

<a id="type-5be21bf7afdeaf-37b523"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L76)

<a id="type-5be21bf7afdeaf-bbe9c6"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L77)

<a id="type-5be21bf7afdeaf-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L78)

<a id="type-9f19b333d3dab4"></a> **`::run_nonfused_conv2d_fprop_optimized_s8_sm80`**。

<a id="type-9f19b333d3dab4-265ed4"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L75)

<a id="type-9f19b333d3dab4-37b523"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L76)

<a id="type-9f19b333d3dab4-bbe9c6"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L77)

<a id="type-9f19b333d3dab4-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L78)

<a id="type-017056a97f1a1e"></a> **`::run_nonfused_gemm_f16_sm80`**。

<a id="type-017056a97f1a1e-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L63)

<a id="type-017056a97f1a1e-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L64)

<a id="type-017056a97f1a1e-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L65)

<a id="type-017056a97f1a1e-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L66)

<a id="type-b64f588a2679b9"></a> **`::run_nonfused_gemm_f16_sm80`**。

<a id="type-b64f588a2679b9-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L63)

<a id="type-b64f588a2679b9-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L64)

<a id="type-b64f588a2679b9-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L65)

<a id="type-b64f588a2679b9-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L66)

<a id="type-0dfd620b0717a2"></a> **`::run_nonfused_gemm_f16_sm80`**。

<a id="type-0dfd620b0717a2-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L63)

<a id="type-0dfd620b0717a2-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L64)

<a id="type-0dfd620b0717a2-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L65)

<a id="type-0dfd620b0717a2-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L66)

<a id="type-b96dda25b900d5"></a> **`::run_nonfused_gemm_f16_sm80`**。

<a id="type-b96dda25b900d5-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L63)

<a id="type-b96dda25b900d5-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L64)

<a id="type-b96dda25b900d5-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L65)

<a id="type-b96dda25b900d5-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L66)

<a id="type-03c81cb2c9d560"></a> **`::run_nonfused_gemm_s8_sm80`**。

<a id="type-03c81cb2c9d560-265ed4"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L63)

<a id="type-03c81cb2c9d560-37b523"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L64)

<a id="type-03c81cb2c9d560-bbe9c6"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L65)

<a id="type-03c81cb2c9d560-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L66)

<a id="type-6a0385b29aeb4d"></a> **`::run_nonfused_gemm_s8_sm80`**。

<a id="type-6a0385b29aeb4d-265ed4"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L63)

<a id="type-6a0385b29aeb4d-37b523"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L64)

<a id="type-6a0385b29aeb4d-bbe9c6"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L65)

<a id="type-6a0385b29aeb4d-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L66)

<a id="type-e681e06e7e8183"></a> **`::run_nonfused_gemm_s8_sm80`**。

<a id="type-e681e06e7e8183-265ed4"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L63)

<a id="type-e681e06e7e8183-37b523"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L64)

<a id="type-e681e06e7e8183-bbe9c6"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L65)

<a id="type-e681e06e7e8183-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L66)

<a id="type-51821ffd2f8cc5"></a> **`::run_nonfused_gemm_s8_sm80`**。

<a id="type-51821ffd2f8cc5-265ed4"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L63)

<a id="type-51821ffd2f8cc5-37b523"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L64)

<a id="type-51821ffd2f8cc5-bbe9c6"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L65)

<a id="type-51821ffd2f8cc5-00714d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L66)

<a id="type-5ed3c965ea911b"></a> **`ColumnMajorTensorOpMultiplicand64bCrosswise`**。

<a id="type-5ed3c965ea911b-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L447)

<a id="type-0c472ff2d1c868"></a> **`ColumnMajorTensorOpMultiplicand64bCrosswise`**。

<a id="type-0c472ff2d1c868-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L447)

<a id="type-aeb6d09e5ebc84"></a> **`ColumnMajorTensorOpMultiplicandCongruous128b`**。

<a id="type-aeb6d09e5ebc84-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L714)

<a id="type-8df45469fe76ff"></a> **`ColumnMajorTensorOpMultiplicandCongruous128b`**。

<a id="type-8df45469fe76ff-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L714)

<a id="type-4f09702363ef73"></a> **`ColumnMajorTensorOpMultiplicandCongruous64b`**。

<a id="type-4f09702363ef73-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L169)

<a id="type-5b828da575a45b"></a> **`ColumnMajorTensorOpMultiplicandCongruous64b`**。

<a id="type-5b828da575a45b-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L169)

<a id="type-d2dc9506879a2f"></a> **`ColumnMajorTensorOpMultiplicandCrosswise128x4`**。

<a id="type-d2dc9506879a2f-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L990)

<a id="type-1f027c8782bed0"></a> **`ColumnMajorTensorOpMultiplicandCrosswise128x4`**。

<a id="type-1f027c8782bed0-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L990)

<a id="type-39fef5108fa21b"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-39fef5108fa21b-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L124)

<a id="type-39fef5108fa21b-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L135)

<a id="type-39fef5108fa21b-91fd9c"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L146)

<a id="type-39fef5108fa21b-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L155)

<a id="type-39fef5108fa21b-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L156)

<a id="type-39fef5108fa21b-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L172)

<a id="type-39fef5108fa21b-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L183)

<a id="type-39fef5108fa21b-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L184)

<a id="type-39fef5108fa21b-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L185)

<a id="type-39fef5108fa21b-fdd598"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1, EpilogueOutputOp1::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L210)

<a id="type-39fef5108fa21b-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L219)

<a id="type-39fef5108fa21b-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L291)

<a id="type-39fef5108fa21b-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L307)

<a id="type-39fef5108fa21b-3e0eb4"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L318)

<a id="type-39fef5108fa21b-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L343)

<a id="type-b8d0842627d08e"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-b8d0842627d08e-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L124)

<a id="type-b8d0842627d08e-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L135)

<a id="type-b8d0842627d08e-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L146)

<a id="type-b8d0842627d08e-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L147)

<a id="type-b8d0842627d08e-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L158)

<a id="type-b8d0842627d08e-103217"></a> MMA warp 级运算 `WarpMmaTensorOp0` 随 `MmaCore0` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L169)

<a id="type-b8d0842627d08e-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L170)

<a id="type-b8d0842627d08e-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L171)

<a id="type-b8d0842627d08e-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L172)

<a id="type-b8d0842627d08e-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L175)

<a id="type-b8d0842627d08e-fdd598"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1, EpilogueOutputOp1::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L224)

<a id="type-b8d0842627d08e-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L233)

<a id="type-b8d0842627d08e-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L307)

<a id="type-b8d0842627d08e-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L323)

<a id="type-b8d0842627d08e-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L345)

<a id="type-b8d0842627d08e-4d16f7"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::ColumnMajorInterleaved<16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L362)

<a id="type-4f1582cd62cf52"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-4f1582cd62cf52-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L124)

<a id="type-4f1582cd62cf52-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L135)

<a id="type-4f1582cd62cf52-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L146)

<a id="type-4f1582cd62cf52-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L147)

<a id="type-4f1582cd62cf52-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L158)

<a id="type-4f1582cd62cf52-103217"></a> MMA warp 级运算 `WarpMmaTensorOp0` 随 `MmaCore0` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L169)

<a id="type-4f1582cd62cf52-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L170)

<a id="type-4f1582cd62cf52-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L171)

<a id="type-4f1582cd62cf52-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L172)

<a id="type-4f1582cd62cf52-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L175)

<a id="type-4f1582cd62cf52-fdd598"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1, EpilogueOutputOp1::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L224)

<a id="type-4f1582cd62cf52-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L233)

<a id="type-4f1582cd62cf52-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L307)

<a id="type-4f1582cd62cf52-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L323)

<a id="type-4f1582cd62cf52-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L345)

<a id="type-4f1582cd62cf52-4d16f7"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::ColumnMajorInterleaved<16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm80.h#L362)

<a id="type-41069a8a8e7634"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-41069a8a8e7634-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L124)

<a id="type-41069a8a8e7634-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L135)

<a id="type-41069a8a8e7634-91fd9c"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L146)

<a id="type-41069a8a8e7634-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L155)

<a id="type-41069a8a8e7634-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L156)

<a id="type-41069a8a8e7634-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L172)

<a id="type-41069a8a8e7634-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L183)

<a id="type-41069a8a8e7634-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L184)

<a id="type-41069a8a8e7634-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L185)

<a id="type-41069a8a8e7634-fdd598"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1, EpilogueOutputOp1::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L210)

<a id="type-41069a8a8e7634-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L219)

<a id="type-41069a8a8e7634-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L291)

<a id="type-41069a8a8e7634-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L307)

<a id="type-41069a8a8e7634-3e0eb4"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L318)

<a id="type-41069a8a8e7634-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm80.h#L343)

<a id="type-7f26beeb64e8ae"></a> **`DefaultMmaCore`**。

<a id="type-7f26beeb64e8ae-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L121)

<a id="type-7f26beeb64e8ae-81c1bd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L149)

<a id="type-7f26beeb64e8ae-9b7958"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L151)

<a id="type-7f26beeb64e8ae-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L193)

<a id="type-7f26beeb64e8ae-827ce8"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L271)

<a id="type-7f26beeb64e8ae-26093a"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L383)

<a id="type-7f26beeb64e8ae-65a968"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, Crosswise_A>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1307)

<a id="type-7f26beeb64e8ae-b15896"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, Crosswise_B>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1313)

<a id="type-7f26beeb64e8ae-8b603e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1447)

<a id="type-7f26beeb64e8ae-d6c565"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1451)

<a id="type-7f26beeb64e8ae-4f2791"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1877)

<a id="type-7f26beeb64e8ae-d2cb61"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1881)

<a id="type-7f26beeb64e8ae-75af2d"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapA, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1895)

<a id="type-7f26beeb64e8ae-e38cdc"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapB, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1912)

<a id="type-7f26beeb64e8ae-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2010)

<a id="type-7f26beeb64e8ae-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2013)

<a id="type-7f26beeb64e8ae-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2021)

<a id="type-7f26beeb64e8ae-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2033)

<a id="type-7f26beeb64e8ae-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2040)

<a id="type-7f26beeb64e8ae-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2068)

<a id="type-7f26beeb64e8ae-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2078)

<a id="type-7f26beeb64e8ae-abaefd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2090)

<a id="type-7f26beeb64e8ae-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2191)

<a id="type-7f26beeb64e8ae-f1bfbf"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2241)

<a id="type-7f26beeb64e8ae-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2330)

<a id="type-7f26beeb64e8ae-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2337)

<a id="type-7f26beeb64e8ae-92b694"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2402)

<a id="type-7f26beeb64e8ae-913b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2559)

<a id="type-6c498eb094238f"></a> **`DefaultMmaCore`**。

<a id="type-6c498eb094238f-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L120)

<a id="type-6c498eb094238f-81c1bd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L148)

<a id="type-6c498eb094238f-9b7958"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L150)

<a id="type-6c498eb094238f-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L192)

<a id="type-6c498eb094238f-827ce8"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L270)

<a id="type-6c498eb094238f-26093a"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L382)

<a id="type-6c498eb094238f-9976db"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, int(128 / sizeof(ElementA))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1292)

<a id="type-6c498eb094238f-dee020"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, int(128 / sizeof(ElementB))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1296)

<a id="type-6c498eb094238f-8b603e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1428)

<a id="type-6c498eb094238f-d6c565"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1432)

<a id="type-6c498eb094238f-4f2791"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1841)

<a id="type-6c498eb094238f-d2cb61"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1845)

<a id="type-6c498eb094238f-75af2d"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapA, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1859)

<a id="type-6c498eb094238f-e38cdc"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapB, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1876)

<a id="type-6c498eb094238f-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1974)

<a id="type-6c498eb094238f-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1977)

<a id="type-6c498eb094238f-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1985)

<a id="type-6c498eb094238f-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1997)

<a id="type-6c498eb094238f-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2004)

<a id="type-6c498eb094238f-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2032)

<a id="type-6c498eb094238f-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2042)

<a id="type-6c498eb094238f-abaefd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2054)

<a id="type-6c498eb094238f-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2155)

<a id="type-6c498eb094238f-f1bfbf"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2205)

<a id="type-6c498eb094238f-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2294)

<a id="type-6c498eb094238f-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2301)

<a id="type-6c498eb094238f-92b694"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2366)

<a id="type-6c498eb094238f-913b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2523)

<a id="type-dc91a54146fdcb"></a> **`DefaultMmaCore`**。

<a id="type-dc91a54146fdcb-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L120)

<a id="type-dc91a54146fdcb-81c1bd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L148)

<a id="type-dc91a54146fdcb-9b7958"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L150)

<a id="type-dc91a54146fdcb-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L192)

<a id="type-dc91a54146fdcb-827ce8"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L270)

<a id="type-dc91a54146fdcb-26093a"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L382)

<a id="type-dc91a54146fdcb-65a968"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, Crosswise_A>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1306)

<a id="type-dc91a54146fdcb-b15896"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, Crosswise_B>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1312)

<a id="type-dc91a54146fdcb-8b603e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1446)

<a id="type-dc91a54146fdcb-d6c565"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1450)

<a id="type-dc91a54146fdcb-4f2791"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1876)

<a id="type-dc91a54146fdcb-d2cb61"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1880)

<a id="type-dc91a54146fdcb-75af2d"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapA, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1894)

<a id="type-dc91a54146fdcb-e38cdc"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapB, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1911)

<a id="type-dc91a54146fdcb-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2009)

<a id="type-dc91a54146fdcb-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2012)

<a id="type-dc91a54146fdcb-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2020)

<a id="type-dc91a54146fdcb-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2032)

<a id="type-dc91a54146fdcb-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2039)

<a id="type-dc91a54146fdcb-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2067)

<a id="type-dc91a54146fdcb-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2077)

<a id="type-dc91a54146fdcb-abaefd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2089)

<a id="type-dc91a54146fdcb-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2190)

<a id="type-dc91a54146fdcb-f1bfbf"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2240)

<a id="type-dc91a54146fdcb-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2329)

<a id="type-dc91a54146fdcb-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2336)

<a id="type-dc91a54146fdcb-92b694"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2401)

<a id="type-dc91a54146fdcb-913b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2558)

<a id="type-62d926d450e929"></a> **`DefaultMmaCore`**。

<a id="type-62d926d450e929-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L120)

<a id="type-62d926d450e929-81c1bd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L148)

<a id="type-62d926d450e929-9b7958"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L150)

<a id="type-62d926d450e929-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L192)

<a id="type-62d926d450e929-827ce8"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L270)

<a id="type-62d926d450e929-26093a"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L382)

<a id="type-62d926d450e929-65a968"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, Crosswise_A>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1306)

<a id="type-62d926d450e929-b15896"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, Crosswise_B>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1312)

<a id="type-62d926d450e929-8b603e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1446)

<a id="type-62d926d450e929-d6c565"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1450)

<a id="type-62d926d450e929-4f2791"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1876)

<a id="type-62d926d450e929-d2cb61"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1880)

<a id="type-62d926d450e929-75af2d"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapA, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1894)

<a id="type-62d926d450e929-e38cdc"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapB, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1911)

<a id="type-62d926d450e929-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2009)

<a id="type-62d926d450e929-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2012)

<a id="type-62d926d450e929-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2020)

<a id="type-62d926d450e929-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2032)

<a id="type-62d926d450e929-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2039)

<a id="type-62d926d450e929-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2067)

<a id="type-62d926d450e929-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2077)

<a id="type-62d926d450e929-abaefd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2089)

<a id="type-62d926d450e929-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2190)

<a id="type-62d926d450e929-f1bfbf"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2240)

<a id="type-62d926d450e929-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2329)

<a id="type-62d926d450e929-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2336)

<a id="type-62d926d450e929-92b694"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2401)

<a id="type-62d926d450e929-913b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2558)

[返回SM80 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-84a9f99af)
