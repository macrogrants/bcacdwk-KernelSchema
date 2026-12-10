# SM50 · 类型如何绑定到实现

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-c1d0a07ed96292"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 32, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L148)

<a id="body-36af7af877e680"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 32, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L148)

<a id="body-444fece4ecf9c7"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 32, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L171)

<a id="body-3a2de54fe86918"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 32, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L171)

<a id="body-6b1f1807b7ea8e"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 8, 8>`, `quaternion_f32_t`, `cutlass::layout::ColumnMajor`, `quaternion_f32_t`, `cutlass::layout::RowMajor`, `quaternion_f32_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L614)

<a id="body-7d99ca94ed462b"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 8, 8>`, `quaternion_f32_t`, `cutlass::layout::ColumnMajor`, `quaternion_f32_t`, `cutlass::layout::RowMajor`, `quaternion_f32_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L614)

<a id="body-3cf1826cb405d4"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 8, 8>`, `quaternion_f32_t`, `cutlass::layout::ColumnMajor`, `quaternion_f32_t`, `cutlass::layout::RowMajor`, `quaternion_f32_t`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L640)

<a id="body-a90dd4d2c1b77c"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 8, 8>`, `quaternion_f32_t`, `cutlass::layout::ColumnMajor`, `quaternion_f32_t`, `cutlass::layout::RowMajor`, `quaternion_f32_t`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L640)

<a id="body-fba4a318b28786"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L471)

<a id="body-7a328f1e6ee137"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L471)

<a id="body-394499b78a5257"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L493)

<a id="body-32875467efbb22"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L493)

<a id="body-00361e676b17dd"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L123)

<a id="body-bb649f2ab54540"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L123)

<a id="body-de223698c6cf38"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L54)

<a id="body-47a3e581da0261"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L195)

<a id="body-273bab160403ed"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L54)

<a id="body-f0e12f8ec25210"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L195)

<a id="body-c80b22a5b81460"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L217)

<a id="body-fc38a44c204e8a"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L217)

<a id="body-2312fbc0c66d02"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L77)

<a id="body-533477286964aa"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L240)

<a id="body-12c0877556b594"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L77)

<a id="body-602acdce4567b6"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L240)

<a id="body-076a0e32167bb3"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L262)

<a id="body-785fe929c27278"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L262)

<a id="body-2eac396bcfc468"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L100)

<a id="body-d23906f0d7c230"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L100)

<a id="body-dea55f1792d69d"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 64, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L307)

<a id="body-ac3163c6d3dc6a"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 64, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L307)

<a id="body-cce5057e52dc66"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 64, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L352)

<a id="body-3d96acabf337c3"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 64, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L352)

<a id="body-4efe306cdce41d"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 16, 8>`, `complex_f64_t`, `cutlass::layout::ColumnMajor`, `complex_f64_t`, `cutlass::layout::RowMajor`, `complex_f64_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L565)

<a id="body-cba134e180e339"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 16, 8>`, `complex_f64_t`, `cutlass::layout::ColumnMajor`, `complex_f64_t`, `cutlass::layout::RowMajor`, `complex_f64_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L565)

<a id="body-2e95bb6d94eae8"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 16, 8>`, `complex_f64_t`, `cutlass::layout::ColumnMajor`, `complex_f64_t`, `cutlass::layout::RowMajor`, `complex_f64_t`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L589)

<a id="body-c42b8820054014"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 16, 8>`, `complex_f64_t`, `cutlass::layout::ColumnMajor`, `complex_f64_t`, `cutlass::layout::RowMajor`, `complex_f64_t`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L589)

<a id="body-ea8c77af637d14"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `complex_f32_t`, `cutlass::layout::ColumnMajor`, `complex_f32_t`, `cutlass::layout::RowMajor`, `complex_f32_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L377)

<a id="body-956a79ae6cb2a5"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `complex_f32_t`, `cutlass::layout::ColumnMajor`, `complex_f32_t`, `cutlass::layout::RowMajor`, `complex_f32_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L377)

<a id="body-d57549d4d79b71"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `complex_f32_t`, `cutlass::layout::ColumnMajor`, `complex_f32_t`, `cutlass::layout::RowMajor`, `complex_f32_t`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L401)

<a id="body-5298ac5cd7f135"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `complex_f32_t`, `cutlass::layout::ColumnMajor`, `complex_f32_t`, `cutlass::layout::RowMajor`, `complex_f32_t`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L401)

<a id="body-155bc9fd2a35f2"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L517)

<a id="body-d6a7c1f1e3a2f0"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L517)

<a id="body-b589ecace4c7f0"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L539)

<a id="body-b78c326baef722"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L539)

<a id="body-eae6bca23eceab"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L285)

<a id="body-685112783171f5"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L285)

<a id="body-a30823db446851"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L330)

<a id="body-3d52b3c71fca83"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L330)

<a id="body-e650a2da373ff1"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L425)

<a id="body-c211f4f876ffb3"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L425)

<a id="body-648377f13e823f"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm50.cu#L447)

<a id="body-1310aef462202e"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm50.cu#L447)

[返回SM50 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
