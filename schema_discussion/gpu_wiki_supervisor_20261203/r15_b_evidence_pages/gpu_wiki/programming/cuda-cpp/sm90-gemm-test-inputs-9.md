# SM90 gemm · 测试定义要求哪些输入（9）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-6107761822c86"></a> **`SM90_Device_Gemm_s8t_s8n_s8t_tensor_op_gmma_s32_cooperative_epilogue, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L380)

<a id="case-6970d93edc782"></a> **`SM90_Device_Gemm_s8t_s8n_s8t_tensor_op_gmma_s32_cooperative_epilogue, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L380)

<a id="case-0e2a131e0ac10"></a> **`SM90_Device_Gemm_s8t_s8n_s8t_tensor_op_gmma_s32_pingpong_epilogue, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L308)

<a id="case-140dcfa349099"></a> **`SM90_Device_Gemm_s8t_s8n_s8t_tensor_op_gmma_s32_pingpong_epilogue, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L308)

<a id="case-153cf03775ff3"></a> **`SM90_Device_Gemm_stream_k_scheduler, 128x128x64_2x1x1`**。cluster 的 M/N/K 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L326)

<a id="case-836b9c0a2889e"></a> **`SM90_Device_Gemm_stream_k_scheduler, 128x128x64_2x1x1`**。cluster 的 M/N/K 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L326)

<a id="case-e8de975d43881"></a> **`SM90_Device_Gemm_stream_k_scheduler, 256x128x64_2x1x1`**。cluster 的 M/N/K 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L306)

<a id="case-9c920acc97607"></a> **`SM90_Device_Gemm_stream_k_scheduler, 256x128x64_2x1x1`**。cluster 的 M/N/K 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L306)

<a id="case-22dc3bdf82df2"></a> **`SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_f32, 64x128x32`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L95)

<a id="case-3b270894c7b7b"></a> **`SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_f32, 64x128x32`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L95)

<a id="case-2f1b7f48cbff9"></a> **`SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L102)

<a id="case-8eb476671f399"></a> **`SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L102)

<a id="case-dead3213de3cc"></a> **`SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L270)

<a id="case-c0d9be66fef7f"></a> **`SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L270)

<a id="case-6bbe1e550db99"></a> **`SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1_auto_schedule`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L440)

<a id="case-117f07deb7d21"></a> **`SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1_auto_schedule`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L440)

<a id="case-409da69f37e2f"></a> **`SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_f32, 64x128x32`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L132)

<a id="case-ee51afd63cb37"></a> **`SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_f32, 64x128x32`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L132)

<a id="case-b3de906054e95"></a> **`SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L186)

<a id="case-be9eb79454d68"></a> **`SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L186)

<a id="case-df1b4f7005143"></a> **`SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L354)

<a id="case-8287c228a8a1a"></a> **`SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L354)

<a id="case-79e425d5adfda"></a> **`SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1_auto_schedule`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L524)

<a id="case-d12216c553b62"></a> **`SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1_auto_schedule`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L524)

<a id="case-951ec0f175b3e"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L95)

<a id="case-4aea8f82a8fb2"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L95)

<a id="case-0d580a99e7bc0"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L130)

<a id="case-474640acb7788"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L130)

<a id="case-980fe5a943854"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized_cooperative, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L130)

<a id="case-237ea4e8fbf3a"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized_cooperative, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L130)

<a id="case-6466dd316a90e"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized_pingpong, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L130)

<a id="case-0805945be9b46"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized_pingpong, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L130)

<a id="case-b547d67a44bbf"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L60)

<a id="case-7e1f8683cf41d"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L60)

<a id="case-725c7b44b6c9c"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L95)

<a id="case-5b692d1b37e54"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L95)

<a id="case-168b6beae5baf"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L95)

<a id="case-2aead2f1f0302"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L95)

<a id="case-847d82e32e546"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L95)

<a id="case-0661bcf89adae"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L95)

<a id="case-d9a2877b104d4"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L60)

<a id="case-e20463a62e947"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L60)

<a id="case-1efc51aad7231"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L60)

<a id="case-50cb38e1008fa"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L60)

<a id="case-cbf0eaca03260"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L60)

<a id="case-a0efd5b0bc1af"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 128x64x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L60)

<a id="case-0a8bfc76faf86"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_f32, 64x128x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L58)

<a id="case-b28dd85be301b"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_f32, 64x128x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L58)

<a id="case-0586113bd8b17"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L60)

<a id="case-f721f4747ba88"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L60)

<a id="case-177ce06a0c58f"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L228)

<a id="case-8576b2c3aad02"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L228)

<a id="case-cd5ed67273cdd"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1_auto_schedule`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L398)

<a id="case-6e57693e5daf3"></a> **`SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1_auto_schedule`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L398)

<a id="case-1814ba3e2a64d"></a> **`SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_f32, 64x128x32`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L169)

<a id="case-7d18a6bb74a8e"></a> **`SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_f32, 64x128x32`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L169)

<a id="case-72cb3a8ed92cf"></a> **`SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L144)

<a id="case-fd8b62f44e0f3"></a> **`SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L144)

<a id="case-1ae4de1a70876"></a> **`SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L312)

<a id="case-4d14cdd26ce6c"></a> **`SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L312)

<a id="case-00be579327eb1"></a> **`SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1_auto_schedule`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L482)

<a id="case-57e571641047e"></a> **`SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32, 64x128x32_4x2x1_auto_schedule`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；累加元素 `float`；C 的存储布局 列主序；cluster 的 M/N/K 4×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L482)

<a id="case-e9aa30af13b55"></a> **`SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16, 8x8x8x8x8x8`**。A 的 stride `Stride<RowModeStridesA, RedModeStrides, BatModeStrides>`；B 的 stride `Stride<ColModeStridesB, RedModeStrides, BatModeStrides>`；C 的 stride `Stride<RowModeStridesC, ColModeStridesC, BatModeStrides>`；D 的 stride `StrideC`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L65)

<a id="case-eda5055339c81"></a> **`SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16, 8x8x8x8x8x8`**。A 的 stride `Stride<RowModeStridesA, RedModeStrides, BatModeStrides>`；B 的 stride `Stride<ColModeStridesB, RedModeStrides, BatModeStrides>`；C 的 stride `Stride<RowModeStridesC, ColModeStridesC, BatModeStrides>`；D 的 stride `StrideC`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L65)

<a id="case-491bc9e9954fc"></a> **`SM90_Device_Hemm_cf64h_cf64n_ls_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Hemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L54)

<a id="case-ce14a1e340a8f"></a> **`SM90_Device_Hemm_cf64h_cf64n_ls_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Hemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L54)

<a id="case-3a11e4fa79073"></a> **`SM90_Device_Hemm_cf64h_cf64n_rs_u_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Hemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L94)

<a id="case-b8a27007a2a7a"></a> **`SM90_Device_Hemm_cf64h_cf64n_rs_u_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Hemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L94)

<a id="case-8430bbefae361"></a> **`SM90_Device_Her2k_cf64c_cf64n_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 行主序；B 元素 `complex<double>`；B 的存储布局 行主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRank2KHermitianUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64_cf64_tensor_op_f64_sm90.cu#L100)

<a id="case-6e2e506a0f4b6"></a> **`SM90_Device_Her2k_cf64c_cf64n_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 行主序；B 元素 `complex<double>`；B 的存储布局 行主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRank2KHermitianUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64_cf64_tensor_op_f64_sm90.cu#L100)

<a id="case-7cbe62e1c37c6"></a> **`SM90_Device_Her2k_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；B 元素 `complex<double>`；B 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRank2KHermitianUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64_cf64_tensor_op_f64_sm90.cu#L52)

<a id="case-d9761278cca80"></a> **`SM90_Device_Her2k_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；B 元素 `complex<double>`；B 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRank2KHermitianUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64_cf64_tensor_op_f64_sm90.cu#L52)

<a id="case-7efc75548a27d"></a> **`SM90_Device_Herk_cf64h_cf64n_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `complex<double>`；A 的存储布局 行主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf64_cf64_tensor_op_f64_sm90.cu#L52)

<a id="case-a9b4fb2f609f6"></a> **`SM90_Device_Herk_cf64h_cf64n_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `complex<double>`；A 的存储布局 行主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf64_cf64_tensor_op_f64_sm90.cu#L52)

<a id="case-571867a6dc6f1"></a> **`SM90_Device_Sparse_Gemm_bf16t_bf16n_f32t_tensorop_f32, 128x128x128_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L177)

<a id="case-158d358695f15"></a> **`SM90_Device_Sparse_Gemm_bf16t_bf16n_f32t_tensorop_f32, 128x128x128_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L177)

<a id="case-f0bc15f79de27"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x128_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L60)

<a id="case-7fbded5cd2ca8"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x128_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L60)

<a id="case-f775da7e0d47b"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x128_1x1x1_warpspecialized`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L99)

<a id="case-ccf2d9837250e"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x128_1x1x1_warpspecialized`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L99)

<a id="case-6043e155217a1"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x128_1x1x1_warpspecialized_fastaccum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L138)

<a id="case-e6477fd66c1c1"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x128_1x1x1_warpspecialized_fastaccum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L138)

<a id="case-58499e3ea5f30"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x256_1x2x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L177)

<a id="case-901c4d8e607e8"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x256_1x2x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L177)

<a id="case-7fa213ed43d61"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x256_1x2x1_cooperative_fastaccum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L216)

<a id="case-e7208ae57881f"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x256_1x2x1_cooperative_fastaccum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L216)

<a id="case-fecc33303896a"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x64_2x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L255)

<a id="case-5eb9370c58532"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x64_2x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L255)

<a id="case-a4daceee3d856"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x64_2x1x1_pingpong_fastaccum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L294)

<a id="case-2f210140f0bce"></a> **`SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32, 128x128x64_2x1x1_pingpong_fastaccum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L294)

<a id="case-9ee0a8b82c7f3"></a> **`SM90_Device_Sparse_Gemm_f16t_f16n_f16t_tensorop_f16, 128x128x32_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L216)

<a id="case-dad568cdc670e"></a> **`SM90_Device_Sparse_Gemm_f16t_f16n_f16t_tensorop_f16, 128x128x32_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L216)

<a id="case-20bec57e53225"></a> **`SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32, 128x128x64_1x1x1_warpspecialized`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L60)

<a id="case-549bdedc20964"></a> **`SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32, 128x128x64_1x1x1_warpspecialized`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L60)

<a id="case-ec7eeb4e9cdd9"></a> **`SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32, 128x128x64_1x2x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L99)

<a id="case-ba46c64e849ab"></a> **`SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32, 128x128x64_1x2x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L99)

<a id="case-4c9590055f12b"></a> **`SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32, 128x128x64_2x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L138)

<a id="case-4a81b50eedeb4"></a> **`SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32, 128x128x64_2x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L138)

<a id="case-5282147fc3d60"></a> **`SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x128_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L60)

<a id="case-f258168d411e6"></a> **`SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x128_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L60)

[返回SM90 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-00fc76ec7)
