# SM61 gemm · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-d02ac1600b2845"></a> **`SM61_Igemm_thread, col_row_1x1x4`**。模板实例中的 M/N/K 形状为 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm61.cu#L48)

<a id="test-9731b1c7449a13"></a> **`SM61_Igemm_thread, col_row_1x1x4`**。模板实例中的 M/N/K 形状为 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm61.cu#L48)

<a id="test-99f1d35b4fe390"></a> **`SM61_Igemm_thread, col_row_2x3x4`**。模板实例中的 M/N/K 形状为 2×3×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm61.cu#L61)

<a id="test-ba5996b5752807"></a> **`SM61_Igemm_thread, col_row_2x3x4`**。模板实例中的 M/N/K 形状为 2×3×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm61.cu#L61)

<a id="test-97babc2a1380e0"></a> **`SM61_Igemm_thread, col_row_8x8x4`**。模板实例中的 M/N/K 形状为 8×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm61.cu#L74)

<a id="test-26bb20003a327b"></a> **`SM61_Igemm_thread, col_row_8x8x4`**。模板实例中的 M/N/K 形状为 8×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm61.cu#L74)

<a id="test-dee89543398430"></a> **`SM61_warp_gemm_int8_col_row, col_row_128x64x4_16x16x4`**。模板实例中的 M/N/K 形状为 16×16×4, 128×64×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L154)

<a id="test-901e010843c46c"></a> **`SM61_warp_gemm_int8_col_row, col_row_128x64x4_16x16x4`**。模板实例中的 M/N/K 形状为 16×16×4, 128×64×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L154)

<a id="test-c1f7806c15494e"></a> **`SM61_warp_gemm_int8_col_row, col_row_16x4x4_2x1x4`**。模板实例中的 M/N/K 形状为 2×1×4, 16×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L87)

<a id="test-c4392a665dfa50"></a> **`SM61_warp_gemm_int8_col_row, col_row_16x4x4_2x1x4`**。模板实例中的 M/N/K 形状为 2×1×4, 16×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L87)

<a id="test-7e56edd6ab3649"></a> **`SM61_warp_gemm_int8_col_row, col_row_16x4x4_2x2x4`**。模板实例中的 M/N/K 形状为 2×2×4, 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L109)

<a id="test-3e0ac7e8bdc56b"></a> **`SM61_warp_gemm_int8_col_row, col_row_16x4x4_2x2x4`**。模板实例中的 M/N/K 形状为 2×2×4, 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L109)

<a id="test-f49912d321cef5"></a> **`SM61_warp_gemm_int8_col_row, col_row_32x16x4_4x4x4`**。模板实例中的 M/N/K 形状为 4×4×4, 32×16×16, 128×64×16（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L131)

<a id="test-d85bb2773bf261"></a> **`SM61_warp_gemm_int8_col_row, col_row_32x16x4_4x4x4`**。模板实例中的 M/N/K 形状为 4×4×4, 32×16×16, 128×64×16（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L131)

<a id="test-26708a5bdcf474"></a> **`SM61_warp_gemm_int8_col_row, col_row_64x64x4_4x4x4`**。模板实例中的 M/N/K 形状为 4×4×4, 64×64×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L176)

<a id="test-d0ee8738d99b1e"></a> **`SM61_warp_gemm_int8_col_row, col_row_64x64x4_4x4x4`**。模板实例中的 M/N/K 形状为 4×4×4, 64×64×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L176)

<a id="test-2ded14fd13f16a"></a> **`SM61_warp_gemm_int8_col_row, col_row_8x4x4_1x1x4`**。模板实例中的 M/N/K 形状为 1×1×4, 8×4×8, 128×64×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L65)

<a id="test-e1f58d3897eb68"></a> **`SM61_warp_gemm_int8_col_row, col_row_8x4x4_1x1x4`**。模板实例中的 M/N/K 形状为 1×1×4, 8×4×8, 128×64×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L65)

<a id="test-4a53682b87e1de"></a> **`SM61_warp_gemm_int8_col_row, col_row_8x4x8_1x1x4`**。模板实例中的 M/N/K 形状为 1×1×4, 8×4×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L43)

<a id="test-0db89545a6f696"></a> **`SM61_warp_gemm_int8_col_row, col_row_8x4x8_1x1x4`**。模板实例中的 M/N/K 形状为 1×1×4, 8×4×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L43)

[返回SM61 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-61a336954)
