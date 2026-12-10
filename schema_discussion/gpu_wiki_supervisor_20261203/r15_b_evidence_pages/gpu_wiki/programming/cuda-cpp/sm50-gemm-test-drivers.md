# SM50 gemm · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-879d4ae4930bab"></a> **`SM50_Dgemm_thread, col_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L149)

<a id="test-23c03ac3c12184"></a> **`SM50_Dgemm_thread, col_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L149)

<a id="test-94eeb422eeeba9"></a> **`SM50_Dgemm_thread, row_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L162)

<a id="test-768b102d272eb1"></a> **`SM50_Dgemm_thread, row_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L162)

<a id="test-288b589b8240ea"></a> **`SM50_Sgemm_thread, col_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L121)

<a id="test-968e91406351dc"></a> **`SM50_Sgemm_thread, col_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L121)

<a id="test-044aa9dbb3e8db"></a> **`SM50_Sgemm_thread, col_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L95)

<a id="test-e474fcf6dcc157"></a> **`SM50_Sgemm_thread, col_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L95)

<a id="test-0b8cc042cbfb07"></a> **`SM50_Sgemm_thread, col_row_3x4x2`**。模板实例中的 M/N/K 形状为 3×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L43)

<a id="test-2d371fbac8fb2e"></a> **`SM50_Sgemm_thread, col_row_3x4x2`**。模板实例中的 M/N/K 形状为 3×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L43)

<a id="test-afd5aeb0b006e6"></a> **`SM50_Sgemm_thread, col_row_4x4x2`**。模板实例中的 M/N/K 形状为 4×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L56)

<a id="test-e39eb2b4ddd6d6"></a> **`SM50_Sgemm_thread, col_row_4x4x2`**。模板实例中的 M/N/K 形状为 4×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L56)

<a id="test-02c3d08504392c"></a> **`SM50_Sgemm_thread, col_row_4x5x3`**。模板实例中的 M/N/K 形状为 4×5×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L82)

<a id="test-1a312c0a97efc2"></a> **`SM50_Sgemm_thread, col_row_4x5x3`**。模板实例中的 M/N/K 形状为 4×5×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L82)

<a id="test-b051bc65cb91a5"></a> **`SM50_Sgemm_thread, row_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L108)

<a id="test-2e129ae4c6864b"></a> **`SM50_Sgemm_thread, row_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L108)

<a id="test-3b2ce6247b73ca"></a> **`SM50_Sgemm_thread, row_col_4x4x2`**。模板实例中的 M/N/K 形状为 4×4×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L69)

<a id="test-770d21abdd746c"></a> **`SM50_Sgemm_thread, row_col_4x4x2`**。模板实例中的 M/N/K 形状为 4×4×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L69)

<a id="test-7e3872e3a9071c"></a> **`SM50_Sgemm_thread, row_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm50.cu#L134)

<a id="test-37de1da10cefba"></a> **`SM50_Sgemm_thread, row_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm50.cu#L134)

<a id="test-ed39469aa276df"></a> **`SM50_warp_gemm_complex_f32_col_row_col, 64x32x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L367)

<a id="test-3c36d58a044202"></a> **`SM50_warp_gemm_complex_f32_col_row_col, 64x32x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L367)

<a id="test-96d33c45b01cdd"></a> **`SM50_warp_gemm_complex_f32_col_row_row, 64x32x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L391)

<a id="test-aaf8ffec13b7ce"></a> **`SM50_warp_gemm_complex_f32_col_row_row, 64x32x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L391)

<a id="test-363a7610fda2f8"></a> **`SM50_warp_gemm_complex_f64_col_row_col, 32x16x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 64×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L555)

<a id="test-1b5e0dbc08a993"></a> **`SM50_warp_gemm_complex_f64_col_row_col, 32x16x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 64×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L555)

<a id="test-2287442953b2a2"></a> **`SM50_warp_gemm_complex_f64_col_row_row, 32x16x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 64×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L579)

<a id="test-ef37f2bd988b6a"></a> **`SM50_warp_gemm_complex_f64_col_row_row, 32x16x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 64×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L579)

<a id="test-d50d2453ed9fea"></a> **`SM50_warp_gemm_f32_col_col_col, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L115)

<a id="test-b197812b65219e"></a> **`SM50_warp_gemm_f32_col_col_col, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L115)

<a id="test-92f129ccff10a0"></a> **`SM50_warp_gemm_f32_col_row_col, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L187)

<a id="test-0fc190510f2561"></a> **`SM50_warp_gemm_f32_col_row_col, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L187)

<a id="test-9ee2913f423e08"></a> **`SM50_warp_gemm_f32_col_row_col, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L46)

<a id="test-cda1e86368c2cd"></a> **`SM50_warp_gemm_f32_col_row_col, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L46)

<a id="test-15a7c56ebf42d6"></a> **`SM50_warp_gemm_f32_col_row_col, 32x64x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L277)

<a id="test-8b9c046f0dc594"></a> **`SM50_warp_gemm_f32_col_row_col, 32x64x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L277)

<a id="test-3f0f0d2ca45b24"></a> **`SM50_warp_gemm_f32_col_row_row, 16x32x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 16×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L140)

<a id="test-85a5ec8ef36e43"></a> **`SM50_warp_gemm_f32_col_row_row, 16x32x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 16×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L140)

<a id="test-d51ed291fbf568"></a> **`SM50_warp_gemm_f32_col_row_row, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L209)

<a id="test-3b741dbf49429f"></a> **`SM50_warp_gemm_f32_col_row_row, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L209)

<a id="test-bf697277465733"></a> **`SM50_warp_gemm_f32_col_row_row, 32x64x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×64×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L299)

<a id="test-1c18e21bc89095"></a> **`SM50_warp_gemm_f32_col_row_row, 32x64x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×64×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L299)

<a id="test-01f4cce5e81af9"></a> **`SM50_warp_gemm_f32_row_col_col, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L232)

<a id="test-9e57c062f8fc78"></a> **`SM50_warp_gemm_f32_row_col_col, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L232)

<a id="test-13ba271bfa394c"></a> **`SM50_warp_gemm_f32_row_col_col, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L69)

<a id="test-6b00bca6eefff0"></a> **`SM50_warp_gemm_f32_row_col_col, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L69)

<a id="test-e4c539f38235e0"></a> **`SM50_warp_gemm_f32_row_col_col, 32x64x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L322)

<a id="test-aac4cc2525b497"></a> **`SM50_warp_gemm_f32_row_col_col, 32x64x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L322)

<a id="test-9198e33bfe787a"></a> **`SM50_warp_gemm_f32_row_col_row, 16x32x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 16×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L163)

<a id="test-586521b92887d1"></a> **`SM50_warp_gemm_f32_row_col_row, 16x32x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 16×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L163)

<a id="test-ded418f472a2ff"></a> **`SM50_warp_gemm_f32_row_col_row, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L254)

<a id="test-134344d1d57f2b"></a> **`SM50_warp_gemm_f32_row_col_row, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L254)

<a id="test-4e35c051badb38"></a> **`SM50_warp_gemm_f32_row_col_row, 32x64x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×64×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L344)

<a id="test-c790a3b17ca027"></a> **`SM50_warp_gemm_f32_row_col_row, 32x64x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×64×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L344)

<a id="test-646afccee40f60"></a> **`SM50_warp_gemm_f32_row_row_col, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L92)

<a id="test-347616011069fb"></a> **`SM50_warp_gemm_f32_row_row_col, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L92)

<a id="test-5ef26572cd283d"></a> **`SM50_warp_gemm_f64_col_row_col, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L463)

<a id="test-0f1cc198cdb81d"></a> **`SM50_warp_gemm_f64_col_row_col, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L463)

<a id="test-4a4cea103bef9f"></a> **`SM50_warp_gemm_f64_col_row_col, 64x32x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L509)

<a id="test-6c5d878694f079"></a> **`SM50_warp_gemm_f64_col_row_col, 64x32x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L509)

<a id="test-3bf37212eb4c40"></a> **`SM50_warp_gemm_f64_col_row_col, 8x4x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 8×4×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L417)

<a id="test-e4c6a9bb8e7a73"></a> **`SM50_warp_gemm_f64_col_row_col, 8x4x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 8×4×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L417)

<a id="test-3e6fad508b0b1e"></a> **`SM50_warp_gemm_f64_col_row_row, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L485)

<a id="test-e5af6b5351a55f"></a> **`SM50_warp_gemm_f64_col_row_row, 32x16x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L485)

<a id="test-860f8117eb0a71"></a> **`SM50_warp_gemm_f64_col_row_row, 64x32x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L531)

<a id="test-7884d23251b92b"></a> **`SM50_warp_gemm_f64_col_row_row, 64x32x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L531)

<a id="test-b4179dea121334"></a> **`SM50_warp_gemm_f64_col_row_row, 8x4x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 8×4×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L439)

<a id="test-cb549189b46ca8"></a> **`SM50_warp_gemm_f64_col_row_row, 8x4x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 8×4×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `RowMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L439)

<a id="test-48fe831ce346fc"></a> **`SM50_warp_gemm_quaternion_f32_col_row_col, 16x8x8_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 16×8×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L604)

<a id="test-d22af15725f266"></a> **`SM50_warp_gemm_quaternion_f32_col_row_col, 16x8x8_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 16×8×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L604)

<a id="test-4efa585ca74164"></a> **`SM50_warp_gemm_quaternion_f32_col_row_row, 16x8x8_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 16×8×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L630)

<a id="test-71cd1cec2f97ba"></a> **`SM50_warp_gemm_quaternion_f32_col_row_row, 16x8x8_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 16×8×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L630)

[返回SM50 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-e4b11a75b)
