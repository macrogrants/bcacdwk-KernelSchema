# SM60 gemm · 测试驱动与形状（1）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-3049bc8d32c4c9"></a> **`SM60_Hgemm_thread, col_col_col_16x3x3`**。模板实例中的 M/N/K 形状为 16×3×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L228)

<a id="test-02e7425550af6b"></a> **`SM60_Hgemm_thread, col_col_col_16x3x3`**。模板实例中的 M/N/K 形状为 16×3×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L228)

<a id="test-429a84865799b8"></a> **`SM60_Hgemm_thread, col_col_col_16x3x4`**。模板实例中的 M/N/K 形状为 16×3×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L280)

<a id="test-e05e094222b3cd"></a> **`SM60_Hgemm_thread, col_col_col_16x3x4`**。模板实例中的 M/N/K 形状为 16×3×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L280)

<a id="test-e0f3f3902467fc"></a> **`SM60_Hgemm_thread, col_col_col_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L382)

<a id="test-215d04c842b0b2"></a> **`SM60_Hgemm_thread, col_col_col_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L382)

<a id="test-a81407b0c731e1"></a> **`SM60_Hgemm_thread, col_col_col_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L486)

<a id="test-fd9e4608463a9c"></a> **`SM60_Hgemm_thread, col_col_col_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L486)

<a id="test-8e14e725d706a2"></a> **`SM60_Hgemm_thread, col_col_row_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L369)

<a id="test-d4bea0ed630b81"></a> **`SM60_Hgemm_thread, col_col_row_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L369)

<a id="test-df5e72d5f5b5ca"></a> **`SM60_Hgemm_thread, col_col_row_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L473)

<a id="test-96cca2f181a342"></a> **`SM60_Hgemm_thread, col_col_row_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L473)

<a id="test-c353b6cd710b4b"></a> **`SM60_Hgemm_thread, col_col_row_7x8x3`**。模板实例中的 M/N/K 形状为 7×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L124)

<a id="test-ff0a1bf55ad95c"></a> **`SM60_Hgemm_thread, col_col_row_7x8x3`**。模板实例中的 M/N/K 形状为 7×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L124)

<a id="test-be33e502ecf48e"></a> **`SM60_Hgemm_thread, col_col_row_7x8x4`**。模板实例中的 M/N/K 形状为 7×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L176)

<a id="test-0d6f80c87ee4e4"></a> **`SM60_Hgemm_thread, col_col_row_7x8x4`**。模板实例中的 M/N/K 形状为 7×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L176)

<a id="test-88fc83fe3749dc"></a> **`SM60_Hgemm_thread, col_row_col_16x3x3`**。模板实例中的 M/N/K 形状为 16×3×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L215)

<a id="test-d64672750b21f5"></a> **`SM60_Hgemm_thread, col_row_col_16x3x3`**。模板实例中的 M/N/K 形状为 16×3×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L215)

<a id="test-4de8c88d189eae"></a> **`SM60_Hgemm_thread, col_row_col_16x3x4`**。模板实例中的 M/N/K 形状为 16×3×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L267)

<a id="test-0331ec68a12345"></a> **`SM60_Hgemm_thread, col_row_col_16x3x4`**。模板实例中的 M/N/K 形状为 16×3×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L267)

<a id="test-a6f507381b406e"></a> **`SM60_Hgemm_thread, col_row_col_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L356)

<a id="test-b3e3e8dfb5f5eb"></a> **`SM60_Hgemm_thread, col_row_col_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L356)

<a id="test-72617505188e2c"></a> **`SM60_Hgemm_thread, col_row_col_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L460)

<a id="test-eeaf0af8396dda"></a> **`SM60_Hgemm_thread, col_row_col_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L460)

<a id="test-a105bf36cb45ca"></a> **`SM60_Hgemm_thread, col_row_col_1x1x16`**。模板实例中的 M/N/K 形状为 1×1×16（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L46)

<a id="test-7864b2ace2e7f9"></a> **`SM60_Hgemm_thread, col_row_col_1x1x16`**。模板实例中的 M/N/K 形状为 1×1×16（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L46)

<a id="test-545470fc97ad69"></a> **`SM60_Hgemm_thread, col_row_row_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L343)

<a id="test-7197665d94ccd5"></a> **`SM60_Hgemm_thread, col_row_row_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L343)

<a id="test-761bde119ab098"></a> **`SM60_Hgemm_thread, col_row_row_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L447)

<a id="test-1cd1c6cb16f6f5"></a> **`SM60_Hgemm_thread, col_row_row_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L447)

<a id="test-a4dfd4170d1356"></a> **`SM60_Hgemm_thread, col_row_row_7x8x3`**。模板实例中的 M/N/K 形状为 7×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L111)

<a id="test-4db30b590bb248"></a> **`SM60_Hgemm_thread, col_row_row_7x8x3`**。模板实例中的 M/N/K 形状为 7×8×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L111)

<a id="test-86a313c469dc97"></a> **`SM60_Hgemm_thread, col_row_row_7x8x4`**。模板实例中的 M/N/K 形状为 7×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L163)

<a id="test-f143b777e7ac5f"></a> **`SM60_Hgemm_thread, col_row_row_7x8x4`**。模板实例中的 M/N/K 形状为 7×8×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L163)

<a id="test-eeba8fd3baf123"></a> **`SM60_Hgemm_thread, row_col_col_16x3x3`**。模板实例中的 M/N/K 形状为 16×3×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L202)

<a id="test-734303339b3a9b"></a> **`SM60_Hgemm_thread, row_col_col_16x3x3`**。模板实例中的 M/N/K 形状为 16×3×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L202)

<a id="test-1ce1adb552efda"></a> **`SM60_Hgemm_thread, row_col_col_16x3x4`**。模板实例中的 M/N/K 形状为 16×3×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L254)

<a id="test-a2eb486d89561d"></a> **`SM60_Hgemm_thread, row_col_col_16x3x4`**。模板实例中的 M/N/K 形状为 16×3×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L254)

<a id="test-5dfc59a562489c"></a> **`SM60_Hgemm_thread, row_col_col_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L434)

<a id="test-a7c1433ad83a81"></a> **`SM60_Hgemm_thread, row_col_col_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L434)

<a id="test-b1a9a64b4ebdca"></a> **`SM60_Hgemm_thread, row_col_col_1x3x8`**。模板实例中的 M/N/K 形状为 1×3×8（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L72)

<a id="test-6242cc616ac34b"></a> **`SM60_Hgemm_thread, row_col_col_1x3x8`**。模板实例中的 M/N/K 形状为 1×3×8（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L72)

<a id="test-e6c7d0fb7b076d"></a> **`SM60_Hgemm_thread, row_col_row_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L319)

<a id="test-7137b696ba5ca1"></a> **`SM60_Hgemm_thread, row_col_row_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L319)

<a id="test-7fd49d75a7d9fb"></a> **`SM60_Hgemm_thread, row_col_row_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L421)

<a id="test-3af12c595b6e18"></a> **`SM60_Hgemm_thread, row_col_row_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L421)

<a id="test-62dc086af50bc2"></a> **`SM60_Hgemm_thread, row_col_row_1x1x16`**。模板实例中的 M/N/K 形状为 1×1×16（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L59)

<a id="test-c7f277dcbe1c5f"></a> **`SM60_Hgemm_thread, row_col_row_1x1x16`**。模板实例中的 M/N/K 形状为 1×1×16（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L59)

<a id="test-f4db102087b385"></a> **`SM60_Hgemm_thread, row_col_row_7x8x3`**。模板实例中的 M/N/K 形状为 7×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L98)

<a id="test-b4cd625ea48257"></a> **`SM60_Hgemm_thread, row_col_row_7x8x3`**。模板实例中的 M/N/K 形状为 7×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L98)

<a id="test-4e1bdfa0339cc7"></a> **`SM60_Hgemm_thread, row_col_row_7x8x4`**。模板实例中的 M/N/K 形状为 7×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L150)

<a id="test-5706feaa967072"></a> **`SM60_Hgemm_thread, row_col_row_7x8x4`**。模板实例中的 M/N/K 形状为 7×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L150)

<a id="test-ddd987cee1926d"></a> **`SM60_Hgemm_thread, row_row_col_16x3x3`**。模板实例中的 M/N/K 形状为 16×3×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L189)

<a id="test-c79dbfd1a59c55"></a> **`SM60_Hgemm_thread, row_row_col_16x3x3`**。模板实例中的 M/N/K 形状为 16×3×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L189)

<a id="test-6249650e08bc45"></a> **`SM60_Hgemm_thread, row_row_col_16x3x4`**。模板实例中的 M/N/K 形状为 16×3×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L241)

<a id="test-a2fba7149ea63c"></a> **`SM60_Hgemm_thread, row_row_col_16x3x4`**。模板实例中的 M/N/K 形状为 16×3×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L241)

<a id="test-66269729edeb44"></a> **`SM60_Hgemm_thread, row_row_col_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L306)

<a id="test-7a464f1365f3d1"></a> **`SM60_Hgemm_thread, row_row_col_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L306)

<a id="test-355bf8e1de0698"></a> **`SM60_Hgemm_thread, row_row_col_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L408)

<a id="test-378812be17e0a1"></a> **`SM60_Hgemm_thread, row_row_col_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L408)

<a id="test-7780cc4a7a05df"></a> **`SM60_Hgemm_thread, row_row_row_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L293)

<a id="test-a4170b767e4d23"></a> **`SM60_Hgemm_thread, row_row_row_16x8x3`**。模板实例中的 M/N/K 形状为 16×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L293)

<a id="test-4fbebd9c79356c"></a> **`SM60_Hgemm_thread, row_row_row_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L395)

<a id="test-f6bca916d5880c"></a> **`SM60_Hgemm_thread, row_row_row_16x8x4`**。模板实例中的 M/N/K 形状为 16×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L395)

<a id="test-82f4ea793409da"></a> **`SM60_Hgemm_thread, row_row_row_7x8x3`**。模板实例中的 M/N/K 形状为 7×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L85)

<a id="test-9ff404bca6c41a"></a> **`SM60_Hgemm_thread, row_row_row_7x8x3`**。模板实例中的 M/N/K 形状为 7×8×3（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L85)

<a id="test-b1f952bb6badf7"></a> **`SM60_Hgemm_thread, row_row_row_7x8x4`**。模板实例中的 M/N/K 形状为 7×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/gemm_sm60.cu#L137)

<a id="test-393db5ca55416f"></a> **`SM60_Hgemm_thread, row_row_row_7x8x4`**。模板实例中的 M/N/K 形状为 7×8×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/gemm_sm60.cu#L137)

<a id="test-9228da7000ab12"></a> **`SM60_host_Hgemm_thread, col_col_col_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L163)

<a id="test-e415cfd3db2094"></a> **`SM60_host_Hgemm_thread, col_col_col_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L163)

<a id="test-288e0294b73202"></a> **`SM60_host_Hgemm_thread, col_col_row_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L150)

<a id="test-a68dfaf11b7cbf"></a> **`SM60_host_Hgemm_thread, col_col_row_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L150)

<a id="test-92971b0462891c"></a> **`SM60_host_Hgemm_thread, col_row_col_1x1x16`**。模板实例中的 M/N/K 形状为 1×1×16（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L46)

<a id="test-6b343f0fe41e63"></a> **`SM60_host_Hgemm_thread, col_row_col_1x1x16`**。模板实例中的 M/N/K 形状为 1×1×16（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L46)

<a id="test-94097bc50f2d15"></a> **`SM60_host_Hgemm_thread, col_row_col_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L137)

<a id="test-1296b9a06d23a6"></a> **`SM60_host_Hgemm_thread, col_row_col_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L137)

<a id="test-97147d70c8f77c"></a> **`SM60_host_Hgemm_thread, col_row_row_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L124)

<a id="test-9673af9a244f2b"></a> **`SM60_host_Hgemm_thread, col_row_row_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L124)

<a id="test-a2174ccf424f99"></a> **`SM60_host_Hgemm_thread, row_col_col_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L111)

<a id="test-6a63b28c5074e4"></a> **`SM60_host_Hgemm_thread, row_col_col_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L111)

<a id="test-e2960978c416d8"></a> **`SM60_host_Hgemm_thread, row_col_row_1x1x16`**。模板实例中的 M/N/K 形状为 1×1×16（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L59)

<a id="test-3ac046c7f01139"></a> **`SM60_host_Hgemm_thread, row_col_row_1x1x16`**。模板实例中的 M/N/K 形状为 1×1×16（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L59)

<a id="test-8e7f029246858c"></a> **`SM60_host_Hgemm_thread, row_col_row_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L98)

<a id="test-c870900abde9a7"></a> **`SM60_host_Hgemm_thread, row_col_row_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L98)

<a id="test-f911e6a55b0563"></a> **`SM60_host_Hgemm_thread, row_row_col_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L85)

[返回SM60 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ddb2833e3)
