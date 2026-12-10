# cutlass · 按真实参数检查库调用（3）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-6c5e8cbb7751c"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L284)

<a id="api-9744f2073b94d"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L285)

<a id="api-566061071801f"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L307)

<a id="api-f61363a33aa8f"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L309)

<a id="api-4a522137a9092"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L310)

<a id="api-68882171d2947"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L307)

<a id="api-f06c0cfb9f4a8"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L309)

<a id="api-d8e9d6002887c"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L310)

<a id="api-d3a16248e7fd4"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L306)

<a id="api-ed3d7557315ff"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L308)

<a id="api-7da8670bbae39"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L306)

<a id="api-fbbc831b1dc7e"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingB`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L308)

<a id="api-17cf3868b2ad2"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L154)

<a id="api-8d237f6e2fad6"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L155)

<a id="api-12a8e8cec39c7"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L156)

<a id="api-a01d826c7c671"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L154)

<a id="api-fab166cf14690"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L155)

<a id="api-ac4a504f50e31"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L156)

<a id="api-751799e3821b6"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L152)

<a id="api-4b92d64412165"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L152)

<a id="api-896210f7755e0"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _m1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L153)

<a id="api-199da5ffb521f"></a> **`Layout`**（`ReduceScatter1D_TilingA_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _m1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L153)

<a id="api-bbeda6a81f009"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L174)

<a id="api-1d745ff451d3a"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L176)

<a id="api-9ee3988bc8569"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L177)

<a id="api-2317ddb9ad251"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L174)

<a id="api-751d74807c630"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L176)

<a id="api-4d061fc03156e"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L177)

<a id="api-64023d963e16f"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L173)

<a id="api-f52a8bd872e6a"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L173)

<a id="api-f5121e18cd28a"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _m1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L175)

<a id="api-e7c5665c49121"></a> **`Layout`**（`ReduceScatter1D_TilingB_RotatingC`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _m1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L175)

<a id="api-843f3fe841bfe"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L126)

<a id="api-a44a54ae4f483"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L196)

<a id="api-2fe2f9554dfef"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L261)

<a id="api-e358b07b4f3a7"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L325)

<a id="api-bf5014b2061e6"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L389)

<a id="api-f54c31f1383f6"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L456)

<a id="api-0ef6e6e09daea"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L523)

<a id="api-e7848404e1e19"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L591)

<a id="api-09a70a1bc89fe"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L110)

<a id="api-9c75d18300668"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L126)

<a id="api-359833dd2d7a5"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L196)

<a id="api-dce7796cc2540"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L261)

<a id="api-c2344e3fe07d9"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L325)

<a id="api-837a10b8eb204"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L389)

<a id="api-0cb44d99b3eff"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L456)

<a id="api-ef05d9c71440f"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L523)

<a id="api-e9fe81f85c51b"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L591)

<a id="api-846bb6dcf68ac"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L110)

<a id="api-637eb5dde84ca"></a> **`MatrixShape`**（`DefaultMmaTensorOp`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op.h#L105)

<a id="api-fd424858c3a2f"></a> **`MatrixShape`**（`DefaultMmaTensorOp`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op.h#L105)

<a id="api-4ac7ea34210df"></a> **`MatrixShape`**（`DefaultMmaTensorOpWmma`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_wmma_tensor_op.h#L109)

<a id="api-bac5b50141e9b"></a> **`MatrixShape`**（`DefaultMmaTensorOpWmma`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_wmma_tensor_op.h#L109)

<a id="api-c01da19cb1f2b"></a> **`MatrixShape`**（`DefaultMmaWithReductionTensorOp`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_with_reduction_tensor_op.h#L78)

<a id="api-e8980e1de56b0"></a> **`MatrixShape`**（`DefaultMmaWithReductionTensorOp`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_with_reduction_tensor_op.h#L78)

<a id="api-3da4d3fe30341"></a> **`MatrixShape`**（`DefaultSparseMmaTensorOp`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L151)

<a id="api-eb84cf03d6706"></a> **`MatrixShape`**（`DefaultSparseMmaTensorOp`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L151)

<a id="api-ed82f7252f07f"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, RealElementA, cutlass::layout::RowMajor, RealElementB, cutlass::layout::ColumnMajor, RealElementC, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L115)

<a id="api-571890c4f4133"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, RealElementA, cutlass::layout::RowMajor, RealElementB, cutlass::layout::ColumnMajor, RealElementC, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L185)

<a id="api-f860d6a61dfcf"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, RealElementA, cutlass::layout::RowMajor, RealElementB, cutlass::layout::ColumnMajor, RealElementC, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L115)

<a id="api-cf490c34f7989"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, RealElementA, cutlass::layout::RowMajor, RealElementB, cutlass::layout::ColumnMajor, RealElementC, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L185)

<a id="api-3fb2b730f70cb"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, bfloat16_t, cutlass::layout::RowMajor, bfloat16_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L314)

<a id="api-ab65bea78ff0f"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, bfloat16_t, cutlass::layout::RowMajor, bfloat16_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L314)

<a id="api-019a194121bd3"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, half_t, cutlass::layout::RowMajor, half_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L378)

<a id="api-bac9c7645f74e"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, half_t, cutlass::layout::RowMajor, half_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L378)

<a id="api-6454b392a327b"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, tfloat32_t, cutlass::layout::RowMajor, tfloat32_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L250)

<a id="api-9dcb99f54df5f"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, tfloat32_t, cutlass::layout::RowMajor, tfloat32_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L445)

<a id="api-63d799118bf74"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, tfloat32_t, cutlass::layout::RowMajor, tfloat32_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L250)

<a id="api-8fce0c4319406"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, tfloat32_t, cutlass::layout::RowMajor, tfloat32_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L445)

<a id="api-2296f0b59df34"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::SparseMma< InstructionShape_, 32, tfloat32_t, cutlass::layout::RowMajor, tfloat32_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd >`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L101)

<a id="api-819931bedfb92"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::SparseMma< InstructionShape_, 32, tfloat32_t, cutlass::layout::RowMajor, tfloat32_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd >`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L101)

<a id="api-11bbdddc36bb2"></a> **`MmaTensorOpPolicy`**（`DefaultMmaTensorOp`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma<InstructionShape_, 32, ElementA, cutlass::layout::RowMajor, ElementB, cutlass::layout::ColumnMajor, ElementC, cutlass::layout::RowMajor, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op.h#L100)

<a id="api-5b121adbc5bf5"></a> **`MmaTensorOpPolicy`**（`DefaultMmaTensorOp`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma<InstructionShape_, 32, ElementA, cutlass::layout::RowMajor, ElementB, cutlass::layout::ColumnMajor, ElementC, cutlass::layout::RowMajor, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op.h#L100)

<a id="api-20186dd7efcd5"></a> **`MmaTensorOpPolicy`**（`DefaultMmaTensorOpWmma`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Wmma< InstructionShape_, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_wmma_tensor_op.h#L99)

<a id="api-ac68ba23b36f3"></a> **`MmaTensorOpPolicy`**（`DefaultMmaTensorOpWmma`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Wmma< InstructionShape_, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_wmma_tensor_op.h#L99)

<a id="api-c9e54f842680e"></a> **`MmaTensorOpPolicy`**（`DefaultMmaWithReductionTensorOp`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma<InstructionShape_, 32, ElementA, cutlass::layout::RowMajor, ElementB, cutlass::layout::ColumnMajor, ElementC, cutlass::layout::RowMajor, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_with_reduction_tensor_op.h#L73)

<a id="api-de39442f36952"></a> **`MmaTensorOpPolicy`**（`DefaultMmaWithReductionTensorOp`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma<InstructionShape_, 32, ElementA, cutlass::layout::RowMajor, ElementB, cutlass::layout::ColumnMajor, ElementC, cutlass::layout::RowMajor, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_with_reduction_tensor_op.h#L73)

<a id="api-9ba684a13a44c"></a> **`MmaTensorOpPolicy`**（`DefaultSparseMmaTensorOp`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::SparseMma<InstructionShape_, 32, ElementA, cutlass::layout::RowMajor, ElementB, cutlass::layout::ColumnMajor, ElementC, cutlass::layout::RowMajor, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L146)

<a id="api-7037d5c9e4f73"></a> **`MmaTensorOpPolicy`**（`DefaultSparseMmaTensorOp`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::SparseMma<InstructionShape_, 32, ElementA, cutlass::layout::RowMajor, ElementB, cutlass::layout::ColumnMajor, ElementC, cutlass::layout::RowMajor, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L146)

<a id="api-1434c98e109dd"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L284)

<a id="api-fb67319989fea"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L285)

<a id="api-b9f4cdea89f3b"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L286)

<a id="api-c16cba7ba3945"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L287)

<a id="api-827adaa4b7ddd"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L288)

<a id="api-01a521b1976a8"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L284)

<a id="api-306b4a4d6f619"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L285)

<a id="api-cc31f0c53f4bc"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L286)

<a id="api-69978c26f684f"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L287)

<a id="api-c341ccc019109"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L288)

<a id="api-72735e760e92f"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `_1`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L283)

<a id="api-7bfd272985cb8"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `_1`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L283)

<a id="api-f908cdd05ce64"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `TP_`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L282)

<a id="api-8f4f162408131"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingA`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `TP_`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L282)

<a id="api-981ff0e4a17cd"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L306)

<a id="api-5dd96d411dea7"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L307)

<a id="api-913ce8212924d"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L308)

<a id="api-4087fe6e7121d"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L309)

<a id="api-e445870e1d632"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L310)

<a id="api-7ba83f9ecde26"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L306)

<a id="api-9908de10c0cca"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L307)

<a id="api-b03acf3fc65a7"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L308)

<a id="api-f1123743ac022"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L309)

<a id="api-f5ff98f32b283"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L310)

<a id="api-f167c883e0c20"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `_1`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L304)

[返回cutlass 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
