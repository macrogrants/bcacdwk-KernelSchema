# SM60 gemm · 测试驱动与形状（2）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-256c6326ec4ea8"></a> **`SM60_host_Hgemm_thread, row_row_col_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L85)

<a id="test-787f93e829ecf8"></a> **`SM60_host_Hgemm_thread, row_row_row_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/gemm_sm60_host.cu#L72)

<a id="test-ed06c68ebcdba1"></a> **`SM60_host_Hgemm_thread, row_row_row_2x2x2`**。模板实例中的 M/N/K 形状为 2×2×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/gemm_sm60_host.cu#L72)

<a id="test-b51be66d97ff17"></a> **`SM60_warp_gemm_f16_col_row, 16x8x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 16×8×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm60.cu#L68)

<a id="test-affd39b6e208a2"></a> **`SM60_warp_gemm_f16_col_row, 16x8x1_2x2x1`**。模板实例中的 M/N/K 形状为 2×2×1, 16×8×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm60.cu#L68)

<a id="test-dc55966332d587"></a> **`SM60_warp_gemm_f16_col_row, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm60.cu#L92)

<a id="test-49e1858d2b8bdc"></a> **`SM60_warp_gemm_f16_col_row, 32x16x1_4x4x1`**。模板实例中的 M/N/K 形状为 4×4×1, 32×16×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm60.cu#L92)

<a id="test-4f5be3dcd3af6a"></a> **`SM60_warp_gemm_f16_col_row, 64x16x1_8x4x1`**。模板实例中的 M/N/K 形状为 8×8×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm60.cu#L118)

<a id="test-b32ad6dae6f226"></a> **`SM60_warp_gemm_f16_col_row, 64x16x1_8x4x1`**。模板实例中的 M/N/K 形状为 8×8×1, 64×32×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm60.cu#L118)

<a id="test-e70b4e82111777"></a> **`SM60_warp_gemm_f16_col_row, 8x4x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 8×4×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm60.cu#L44)

<a id="test-0c0d0b9c22eb3b"></a> **`SM60_warp_gemm_f16_col_row, 8x4x1_1x1x1`**。模板实例中的 M/N/K 形状为 1×1×1, 8×4×8, 128×128×8（按源码出现顺序）；参与的存储布局包括 `ColumnMajorInterleaved`, `ColumnMajor`, `RowMajor`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm60.cu#L44)

[返回SM60 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ddb2833e3)
