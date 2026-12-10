# SM70 · 类型如何绑定到实现（2）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-5876e5aa268468"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kM>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L297)

<a id="body-908953a1c13733"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kM>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L452)

<a id="body-d0d47c7555f523"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kM>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L297)

<a id="body-5058d35ec0e66a"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kM>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L452)

<a id="body-1cd789cdb1cec1"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kM, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L144)

<a id="body-1f563ce8ec4e03"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kM, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L607)

<a id="body-ea5b5244836af4"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kM, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L144)

<a id="body-662fa47c17ad9c"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kM, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L607)

<a id="body-c9aaff10da1fd7"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kM, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L144)

<a id="body-b0a5df1264c34e"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kM, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L607)

<a id="body-dc8cec351c1712"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kN>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L314)

<a id="body-8bc530a503bba0"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kN>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L624)

<a id="body-a5ee01f1426720"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kN>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L314)

<a id="body-1570ab8c065f80"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kN>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L624)

<a id="body-40b733f3f901ee"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kN>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L314)

<a id="body-7b3c1ba3ace44a"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kN>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L624)

<a id="body-32fa2fd66bd7fd"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kN, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L161)

<a id="body-262bc0f264c8f5"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kN, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L469)

<a id="body-355156ca7348e9"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kN, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L161)

<a id="body-6124e2347b66f1"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kN, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L469)

<a id="body-4976e3aaffb996"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kN, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L161)

<a id="body-e460c044758f77"></a> `DefaultMmaCore`。`IteratorThreadMapB` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kN, Shape::kK>`, `kThreads`, `layout::PitchLinearShape<8, 4>`, `kAccessSizeInBits / sizeof_bits<ElementB>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L469)

<a id="body-6ffc1d17dc67cd"></a> `Policy`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `platform::is_same<Element, float>::value`, `MatrixShape<2, 2>`, `MatrixShape<1, 4>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1206)

<a id="body-75b58afcee05ff"></a> `Policy`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `platform::is_same<Element, float>::value`, `MatrixShape<2, 2>`, `MatrixShape<1, 4>`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1208)

<a id="body-b24d8468e5f5c7"></a> `Policy`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `platform::is_same<Element, float>::value`, `MatrixShape<2, 2>`, `MatrixShape<1, 4>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1206)

<a id="body-2adb8132579718"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `32`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1545)

<a id="body-13105f0c4c7b67"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `32`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1547)

<a id="body-0afb06e8e7abe6"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `32`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1545)

<a id="body-7590a4fa61b2e4"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `32`, `4`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L145)

<a id="body-1bdaa0625314ef"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `32`, `4`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L460)

<a id="body-4cc56349cfb741"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `32`, `4`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L146)

<a id="body-a8906a4ac39de0"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `32`, `4`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L462)

<a id="body-46aa1ab70cd340"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `32`, `4`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L145)

<a id="body-8a5da066be4622"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `32`, `4`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L460)

<a id="body-abdf5e12b2c142"></a> `VoltaTensorOpMultiplicandBCongruous`。`PartitionShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `4`, `4`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L433)

<a id="body-7423750687af19"></a> `VoltaTensorOpMultiplicandBCongruous`。`PartitionShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `4`, `4`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L434)

<a id="body-bcf3d569ff2ee4"></a> `VoltaTensorOpMultiplicandBCongruous`。`PartitionShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `4`, `4`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L434)

<a id="body-7b1cbb683528f7"></a> `VoltaTensorOpMultiplicandCongruous`。`PartitionShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `8`, `2`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L97)

<a id="body-ab12e713627f1b"></a> `VoltaTensorOpMultiplicandCongruous`。`PartitionShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `8`, `2`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L98)

<a id="body-bcea10681d71a7"></a> `VoltaTensorOpMultiplicandCongruous`。`PartitionShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `8`, `2`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L98)

[返回SM70 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
