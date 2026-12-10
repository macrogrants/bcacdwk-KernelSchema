# SM90 gemm · 测试定义要求哪些输入（4）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-91dfd29049c5d"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L173)

<a id="case-e57eb1bc93a4b"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L173)

<a id="case-a17390cc611aa"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L628)

<a id="case-37727e3772f3c"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L628)

<a id="case-164d44edacc57"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L324)

<a id="case-5bb4a4d940484"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L324)

<a id="case-22b936b6c1d92"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L252)

<a id="case-b9bb95df7151e"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L252)

<a id="case-900ba2d4a22d4"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L360)

<a id="case-b91cdcd23b0a8"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L360)

<a id="case-6db9b4ea73bb9"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L360)

<a id="case-ab2c3d4522a08"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L360)

<a id="case-077b9f21f439c"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L360)

<a id="case-512af2f32dd28"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L360)

<a id="case-7aef613f689aa"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L215)

<a id="case-5c38503e1fb00"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L215)

<a id="case-f448f4940a3b8"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L323)

<a id="case-f65ded43d938b"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L323)

<a id="case-4ee9dbee0ceb7"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L323)

<a id="case-aa00d381ed8bc"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L323)

<a id="case-dea1ecfb2f3d4"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L323)

<a id="case-48710f9d61473"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L323)

<a id="case-bf95faf5faa95"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L286)

<a id="case-34c67ee1e9e9e"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L286)

<a id="case-02c045ccb9da7"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L286)

<a id="case-46eb2f9438af5"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L286)

<a id="case-e376c52ca6bf4"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L286)

<a id="case-79b9f0cffc593"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L286)

<a id="case-7b0f8b2ab6b92"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f16, 128x128x32`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L740)

<a id="case-f36206db8c295"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f16, 128x128x32`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L740)

<a id="case-3090f071f6db8"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f16, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L705)

<a id="case-4933d286d9db7"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f16, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L705)

<a id="case-a7ff8de46d278"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f16, 64x64x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L775)

<a id="case-75a31a5e22c0b"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f16, 64x64x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L775)

<a id="case-6034334345587"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f32, 128x128x32`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L310)

<a id="case-de8d1afa11493"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f32, 128x128x32`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L310)

<a id="case-844f205ca7a5c"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L275)

<a id="case-9fba59cb08ebb"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L275)

<a id="case-3576f839f2853"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f32, 64x64x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L345)

<a id="case-c427e0a805e12"></a> **`SM90_Device_Gemm_f16n_f16t_f16n_tensor_op_gmma_f32, 64x64x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L345)

<a id="case-4467dd1508e76"></a> **`SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast, 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `float`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L151)

<a id="case-5c8aa12c0ecc0"></a> **`SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast, 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `float`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L151)

<a id="case-11e32ddc0de7c"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 1×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L540)

<a id="case-62e75d33ea774"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 1×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L540)

<a id="case-557234a33475f"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 2×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L221)

<a id="case-f982a0ee979ff"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 2×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L221)

<a id="case-5148ebc9db04f"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 4×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L380)

<a id="case-9ca309ac49d0f"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 4×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L380)

<a id="case-a1a3579fd5cb4"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative, 256x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L700)

<a id="case-b57d3edfc84bb"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative, 256x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L700)

<a id="case-e50423545f918"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 1×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L565)

<a id="case-5d03b144510fd"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 1×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L565)

<a id="case-05ef463915997"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 2×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L230)

<a id="case-f6b63af7a5c16"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 2×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L230)

<a id="case-809bf0fcf5f95"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 4×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L397)

<a id="case-b412d7345c735"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 4×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L397)

<a id="case-e92187c666648"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L733)

<a id="case-ae940b6def337"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L733)

<a id="case-ee521e1cf759b"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L439)

<a id="case-18c0aeeb245f1"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L439)

<a id="case-614f695f482b9"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L136)

<a id="case-9ffb681adfc78"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L136)

<a id="case-a19437e260e64"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L591)

<a id="case-e33e2572cc98d"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L591)

<a id="case-032e86fc15161"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L287)

<a id="case-db30863dd5b64"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L287)

<a id="case-5c2112ccd370d"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L439)

<a id="case-b8b608bc2ee13"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L439)

<a id="case-c0aa8067774b8"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L136)

<a id="case-bc15aad00f0b7"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L136)

<a id="case-df13724b023a3"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L591)

<a id="case-24f41f57ec786"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L591)

<a id="case-f23be89ef59d8"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L287)

<a id="case-b5c67f1196768"></a> **`SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L287)

<a id="case-f26598a5c9fac"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L176)

<a id="case-a0b5a6ee33e26"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L176)

<a id="case-5fe5c6a51b707"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L247)

<a id="case-32eff5a82a606"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L247)

<a id="case-cdc44a1e86707"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L247)

<a id="case-b8b056fa1d870"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L247)

<a id="case-7eb178cbe8e82"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L247)

<a id="case-3ceb0a57f82bf"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L247)

<a id="case-53d5ee414e0da"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L139)

<a id="case-b7567c1cd7b8d"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L139)

<a id="case-68d68c7f6122c"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L210)

<a id="case-00328fa21817c"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L210)

<a id="case-855da669abe90"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L210)

<a id="case-7338fbac1f120"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L210)

<a id="case-6e19b92d476f2"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L210)

<a id="case-c73018a0df3e3"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L210)

<a id="case-6590ce88507e5"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L173)

<a id="case-9f3708496c2ff"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L173)

<a id="case-a0e86dd6b0356"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L173)

<a id="case-c23214a52d61f"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L173)

<a id="case-22472e1149f4f"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L173)

<a id="case-897f8a61347f5"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L173)

<a id="case-0f3d6f51af03a"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16, 128x128x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L633)

<a id="case-1f137f9e32cb5"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16, 128x128x32`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L633)

<a id="case-6e8a6490fc967"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L598)

<a id="case-98837cbacfcb9"></a> **`SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L598)

[返回SM90 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-00fc76ec7)
