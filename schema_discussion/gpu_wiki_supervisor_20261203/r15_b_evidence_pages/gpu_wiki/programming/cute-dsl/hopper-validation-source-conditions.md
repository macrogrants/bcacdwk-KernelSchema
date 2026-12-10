# HOPPER · 输入与测试条件

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0820b4084b034"></a> `test_l0_cluster_shapes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L338)

<a id="rule-669e9d031442d"></a> `test_l0_cluster_shapes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L310)

<a id="rule-cd4a5836b8a18"></a> `test_l0_dtypes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L247)

<a id="rule-5fd44de326fdd"></a> `test_l0_dtypes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L242)

<a id="rule-dc8dfc68a5a7a"></a> `test_l0_group_counts`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L221)

<a id="rule-019e9d22b9fbf"></a> `test_l0_group_counts`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L221)

<a id="rule-1db2b6a4f3411"></a> `test_l0_major_modes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L299)

<a id="rule-0003f01643269"></a> `test_l0_major_modes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L279)

<a id="rule-2f8be6a251197"></a> `test_l0_mixed_problem_sizes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L371)

<a id="rule-6fc7c12a8e05a"></a> `test_l0_mixed_problem_sizes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L339)

<a id="rule-10a2cd480e692"></a> `test_l0_mma_promotion_intervals`。测试把 `'mma_promotion_interval'` 轮换为 `[pytest.param(4, id='interval4'), pytest.param(8, id='interval8'), pytest.param(16, id='interval16')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_dense_gemm_fp8_2xacc.py#L230)

<a id="rule-5906da25fd852"></a> `test_l0_output_dtypes`。测试把 `'c_dtype'` 轮换为 `[pytest.param(F16, id='Float16'), pytest.param(F32, id='Float32'), pytest.param(F8E4, id='Float8E4M3FN')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_dense_gemm_fp8_2xacc.py#L211)

<a id="rule-7fa872d7ce56b"></a> `test_l0_tile_shapes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L200)

<a id="rule-37804a4316264"></a> `test_l0_tile_shapes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L200)

<a id="rule-4e3a6beea38e6"></a> `test_l1_8g_mixed_sizes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L599)

<a id="rule-6820025b1d90e"></a> `test_l1_8g_mixed_sizes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L537)

<a id="rule-e701b9771607f"></a> `test_l1_all_non_default_majors`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L553)

<a id="rule-b36f229d29959"></a> `test_l1_all_non_default_majors`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L497)

<a id="rule-e698cb862ea4c"></a> `test_l1_batched`。测试把 `'mnkl'` 轮换为 `[pytest.param((1024, 1024, 1024, 2), id='L2'), pytest.param((512, 512, 512, 4), id='L4')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_dense_gemm_fp8_2xacc.py#L356)

<a id="rule-f24fcaf41b596"></a> `test_l1_c_m_major`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L538)

<a id="rule-919bdc33a032e"></a> `test_l1_c_m_major`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L484)

<a id="rule-407667f8d2f60"></a> `test_l1_cluster_shapes`。测试把 `'cluster_shape_mn, problem_sizes_mnkl'` 轮换为 `[pytest.param((2, 2), [(256, 512, 64, 1)], id='cluster2x2')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L575)

<a id="rule-334209c02cf63"></a> `test_l1_cluster_shapes`。测试把 `'cluster_shape_mn, problem_sizes_mnkl'` 轮换为 `[pytest.param((2, 2), [(256, 512, 64, 1)], id='cluster2x2')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L515)

<a id="rule-6423cc30354bc"></a> `test_l1_cluster_shapes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L574)

<a id="rule-0066cfa5883f3"></a> `test_l1_cluster_shapes`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L514)

<a id="rule-96ded6550505e"></a> `test_l1_fp16_4g_mixed`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L399)

<a id="rule-8dc5f662af4f3"></a> `test_l1_fp16_4g_mixed`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L365)

<a id="rule-e4b363306abab"></a> `test_l1_fp16_c_fp32`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L464)

<a id="rule-7a47240c5d38e"></a> `test_l1_fp16_c_fp32`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L428)

<a id="rule-f14841dc718bc"></a> `test_l1_fp8_e4m3`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L479)

<a id="rule-cc351384aa193"></a> `test_l1_fp8_e4m3`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L440)

<a id="rule-938e4d96de2b4"></a> `test_l1_fp8_mixed`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L497)

<a id="rule-e808c5ca7e52c"></a> `test_l1_fp8_mixed`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L453)

<a id="rule-7010a1da3cb6b"></a> `test_l1_group_count_scaling`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L442)

<a id="rule-be25b45cd6220"></a> `test_l1_group_count_scaling`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L406)

<a id="rule-86f4d240b4586"></a> `test_l1_group_count_scaling`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L441)

<a id="rule-019880ed059a0"></a> `test_l1_group_count_scaling`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L405)

<a id="rule-998295b5e5c3d"></a> `test_l1_int8`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L515)

<a id="rule-756e2ed14aece"></a> `test_l1_int8`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L466)

<a id="rule-5517add9446cb"></a> `test_l1_mma_promotion_intervals`。测试把 `'mma_promotion_interval'` 轮换为 `[pytest.param(4, id='interval4'), pytest.param(8, id='interval8'), pytest.param(16, id='interval16')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_dense_gemm_fp8_2xacc.py#L316)

<a id="rule-84df4347cfcd2"></a> `test_l1_output_dtypes`。测试把 `'c_dtype, tolerance'` 轮换为 `[pytest.param(F16, 0.1, id='Float16'), pytest.param(F32, 0.1, id='Float32'), pytest.param(F8E4, 0.5, id='Float8E4M3FN')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_dense_gemm_fp8_2xacc.py#L296)

<a id="rule-481dbe6ca0f24"></a> `test_l1_tile_shapes_fp16`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L417)

<a id="rule-f6840908f1493"></a> `test_l1_tile_shapes_fp16`。测试把 `'tmap_mode'` 轮换为 `TMAP_MODES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/hopper/test_grouped_gemm.py#L383)

[返回HOPPER 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-c81fd6164)
