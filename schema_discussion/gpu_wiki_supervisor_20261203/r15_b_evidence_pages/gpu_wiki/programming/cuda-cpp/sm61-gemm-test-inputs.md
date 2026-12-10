# SM61 gemm · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-4230f335eb3d2"></a> **`SM61_Device_Gemm_s8n_s8n_s32n_simt_s32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L56)

<a id="case-8bbae939550d8"></a> **`SM61_Device_Gemm_s8n_s8n_s32n_simt_s32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L56)

<a id="case-27a0a5634f0df"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a, 256x128x64_64x64x4`**。warp tile 64×64×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L131)

<a id="case-51b59b2ae5a16"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a, 256x128x64_64x64x4`**。warp tile 64×64×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L131)

<a id="case-676176e606751"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a, 256x256x16_128x64x4`**。warp tile 128×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L137)

<a id="case-3b789d0760462"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a, 256x256x16_128x64x4`**。warp tile 128×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L137)

<a id="case-37d26fd1f1f84"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a, 64x64x16_64x64x4`**。warp tile 64×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L125)

<a id="case-c6bd4e1109bea"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a, 64x64x16_64x64x4`**。warp tile 64×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L125)

<a id="case-9ffe1088e5b48"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_perf, 128x256x32_64x64x8`**。输出元素 `float`；累加元素 `int32_t`；计算元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L129)

<a id="case-9eff475fb8792"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_perf, 128x256x32_64x64x8`**。输出元素 `float`；累加元素 `int32_t`；计算元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L129)

<a id="case-9ca979ae43795"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_sliced_k, 32x32x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L245)

<a id="case-b59a27d82fe86"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_sliced_k, 32x32x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L245)

<a id="case-694d2153142b8"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_sliced_k, 32x64x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L277)

<a id="case-8501303910b45"></a> **`SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_sliced_k, 32x64x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L277)

<a id="case-4f66ef53cdeaa"></a> **`SM61_Device_Gemm_s8n_s8t_s32n_simt_s32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L76)

<a id="case-2ca3917ebf047"></a> **`SM61_Device_Gemm_s8n_s8t_s32n_simt_s32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L76)

<a id="case-0ab293c14759f"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a, 256x128x64_64x64x4`**。warp tile 64×64×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L91)

<a id="case-05e708f0d28ad"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a, 256x128x64_64x64x4`**。warp tile 64×64×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L91)

<a id="case-977bfe9b07909"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a, 256x256x16_128x64x4`**。warp tile 128×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L97)

<a id="case-e67a2f0c6ebc3"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a, 256x256x16_128x64x4`**。warp tile 128×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L97)

<a id="case-ad746483ab86b"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a, 64x64x16_64x64x4`**。warp tile 64×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L85)

<a id="case-d3884eed14d01"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a, 64x64x16_64x64x4`**。warp tile 64×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L85)

<a id="case-b5efdc1c227d0"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_perf, 128x256x32_64x64x8`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L57)

<a id="case-bb1770988a087"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_perf, 128x256x32_64x64x8`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L57)

<a id="case-1adaebb76573d"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_sliced_k, 32x32x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L53)

<a id="case-c91983465883f"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_sliced_k, 32x32x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L53)

<a id="case-8d4ac9b1c2a5f"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_sliced_k, 32x64x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L85)

<a id="case-521c114355711"></a> **`SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_sliced_k, 32x64x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L85)

<a id="case-b4ef04cf868f6"></a> **`SM61_Device_Gemm_s8t_s8n_s32n_simt_s32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L96)

<a id="case-922b84f8cfe2c"></a> **`SM61_Device_Gemm_s8t_s8n_s32n_simt_s32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L96)

<a id="case-7c2fab8289d1d"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a, 256x128x64_64x64x4`**。warp tile 64×64×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L111)

<a id="case-b2e33a4f8696b"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a, 256x128x64_64x64x4`**。warp tile 64×64×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L111)

<a id="case-1da6a17b67e28"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a, 256x256x16_128x64x4`**。warp tile 128×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L117)

<a id="case-bc499d6d26c80"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a, 256x256x16_128x64x4`**。warp tile 128×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L117)

<a id="case-be94ba7ec1e62"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a, 64x64x16_64x64x4`**。warp tile 64×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L105)

<a id="case-276d430c01066"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a, 64x64x16_64x64x4`**。warp tile 64×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L105)

<a id="case-843bacdb805ec"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_perf, 128x256x32_64x64x8`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L165)

<a id="case-7a8107488c9de"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_perf, 128x256x32_64x64x8`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L165)

<a id="case-a227e853bf335"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_sliced_k, 32x32x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L117)

<a id="case-7d7981b2fe438"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_sliced_k, 32x32x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L117)

<a id="case-b8a7d03ccfe18"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_sliced_k, 32x64x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L149)

<a id="case-888eb597caccb"></a> **`SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_sliced_k, 32x64x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L149)

<a id="case-c36667ade5522"></a> **`SM61_Device_Gemm_s8t_s8t_s32n_simt_s32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L116)

<a id="case-49b7b6309473d"></a> **`SM61_Device_Gemm_s8t_s8t_s32n_simt_s32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L116)

<a id="case-9a8d6299aab8b"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a, 256x128x64_64x64x4`**。warp tile 64×64×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L151)

<a id="case-527a862ab8c46"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a, 256x128x64_64x64x4`**。warp tile 64×64×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L151)

<a id="case-c0c9c11a0d25f"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a, 256x256x16_128x64x4`**。warp tile 128×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L157)

<a id="case-efad295f53621"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a, 256x256x16_128x64x4`**。warp tile 128×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L157)

<a id="case-e78efeec711d0"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a, 64x64x16_64x64x4`**。warp tile 64×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L145)

<a id="case-00258a686cb1a"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a, 64x64x16_64x64x4`**。warp tile 64×64×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L145)

<a id="case-c3b95090e368a"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_perf, 128x256x32_64x64x8`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L93)

<a id="case-bd38808288f64"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_perf, 128x256x32_64x64x8`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L93)

<a id="case-f402bbba25562"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k, 32x32x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L181)

<a id="case-19512eed4f384"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k, 32x32x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L181)

<a id="case-36dee171a5437"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k, 32x64x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L213)

<a id="case-5bfd51380c149"></a> **`SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k, 32x64x128_32x32x4`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L213)

[返回SM61 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-f70701361)
