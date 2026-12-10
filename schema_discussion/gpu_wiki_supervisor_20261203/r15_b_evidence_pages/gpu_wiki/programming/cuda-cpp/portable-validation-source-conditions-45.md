# PORTABLE · 输入与测试条件（45）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-15d7ae1e6defd"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L350)

<a id="rule-f6d28cb80d763"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L350)

<a id="rule-0db39a8446812"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L453)

<a id="rule-04cb23acd2cbb"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L453)

<a id="rule-ec02669f1174f"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L453)

<a id="rule-b6eef21cb2fc5"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_direct_conv_testbed.h#L360)

<a id="rule-b9e7d99c7788c"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_direct_conv_testbed.h#L360)

<a id="rule-edf4adc77c874"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_direct_conv_testbed.h#L237)

<a id="rule-993ca3fd3aef1"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_direct_conv_testbed.h#L237)

<a id="rule-890b6f3cf33b1"></a> 测试要求 `tensor_D_hash` 等于 `cached_test_result.D`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_direct_conv_testbed.h#L350)

<a id="rule-99d9d76508fed"></a> 测试要求 `tensor_D_hash` 等于 `cached_test_result.D`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_direct_conv_testbed.h#L350)

<a id="rule-0857b52909078"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L222)

<a id="rule-d6b5bea048af2"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L222)

<a id="rule-7203da459477d"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L222)

<a id="rule-cac3a9fad5df6"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L223)

<a id="rule-ab1b7bcf2ac3d"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L223)

<a id="rule-362c06b185005"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L223)

<a id="rule-d8c062163e61f"></a> 测试要求 `initialize_tensor(tensor_Broadcast.host_view(), init_C, seed + 2020)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L225)

<a id="rule-46e719b4f65ba"></a> 测试要求 `initialize_tensor(tensor_Broadcast.host_view(), init_C, seed + 2020)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L225)

<a id="rule-8142b987f7801"></a> 测试要求 `initialize_tensor(tensor_Broadcast.host_view(), init_C, seed + 2020)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L225)

<a id="rule-537aec2631c3b"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L224)

<a id="rule-85687f45c7fff"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L224)

<a id="rule-faf2ec14e5fb4"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L224)

<a id="rule-b6e631ffd4e77"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L469)

<a id="rule-6656fd6278b3b"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L477)

<a id="rule-4ad48e4c489c7"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L469)

<a id="rule-a81b261444a3f"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L477)

<a id="rule-3496da6bb6747"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L469)

<a id="rule-cc412074a586c"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L477)

<a id="rule-7c09dc3dd4607"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L521)

<a id="rule-2a3f004113d80"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L557)

<a id="rule-186f56ab3e329"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L521)

<a id="rule-c5036086453d2"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L557)

<a id="rule-8e4e0c8c0e657"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L521)

<a id="rule-c71d5057ad6c9"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L557)

<a id="rule-6cc7336ed9096"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L526)

<a id="rule-623330997fd41"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L561)

<a id="rule-531bb67fd96b4"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L564)

<a id="rule-c6ba41e5d05d3"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L568)

<a id="rule-b12ad1b01585b"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L526)

<a id="rule-bc7f810285631"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L561)

<a id="rule-e00ca41b80d4f"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L564)

<a id="rule-32c417a31139e"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L568)

<a id="rule-34604b6e4998a"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L526)

<a id="rule-13fbe67e5a5d3"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L561)

<a id="rule-b34e00edb2608"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L564)

<a id="rule-af1ee135350ac"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L568)

<a id="rule-29c3a41a8a619"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L210)

<a id="rule-b7d3065879714"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L210)

<a id="rule-9a8edbd7e9576"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L210)

<a id="rule-ea76238166d71"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L211)

<a id="rule-dc43450297e5a"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L211)

<a id="rule-70262362abc7e"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L211)

<a id="rule-6342aca9c46c1"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L212)

<a id="rule-b8217fec865e0"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L212)

<a id="rule-51c3bd7ca8eba"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L212)

<a id="rule-6983b47578c1f"></a> 测试要求 `initialize_tensor(tensor_Tensor.host_view(), init_C, seed + 2020)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L213)

<a id="rule-6e82019abcfe8"></a> 测试要求 `initialize_tensor(tensor_Tensor.host_view(), init_C, seed + 2020)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L213)

<a id="rule-cb9f72103489d"></a> 测试要求 `initialize_tensor(tensor_Tensor.host_view(), init_C, seed + 2020)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L213)

<a id="rule-432af55cca892"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L444)

<a id="rule-3a060bb05846b"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L452)

<a id="rule-0a5121f9251ef"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L444)

<a id="rule-a01bad276c3ab"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L452)

<a id="rule-d9c8fb63787cc"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L444)

<a id="rule-5e16c91e6fcfa"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L452)

<a id="rule-b146bf38e1047"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L494)

<a id="rule-a00e82f589907"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L530)

<a id="rule-4f096362acbaf"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L494)

<a id="rule-ef9436e2dae72"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L530)

<a id="rule-ae970b6416366"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L494)

<a id="rule-38a30ac68ded5"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L530)

<a id="rule-c9d90ff018c15"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L499)

<a id="rule-0529074cce010"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L534)

<a id="rule-31711013986ac"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L537)

<a id="rule-2712c0a426c52"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L541)

<a id="rule-0cf26aa063895"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L499)

<a id="rule-571bc5255077a"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L534)

<a id="rule-22b2f2923b047"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L537)

<a id="rule-9628a449e27f3"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L541)

<a id="rule-ea749f82892b4"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L499)

<a id="rule-f4e036e8bf5dc"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L534)

<a id="rule-476ae449a4458"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L537)

<a id="rule-c4c32cddc768c"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L541)

<a id="rule-f150ad314e293"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L178)

<a id="rule-687df03efa8ff"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L178)

<a id="rule-8e2fa7cbc5464"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L179)

<a id="rule-8b50d2fe35ce1"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L179)

<a id="rule-6cb85f1674e28"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L180)

<a id="rule-aa2c0912e28b7"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L180)

<a id="rule-cb0336294e8a0"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L310)

<a id="rule-bf117c5296972"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L318)

<a id="rule-04bcb5d64e9ef"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L326)

<a id="rule-8f87f1df1ed06"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L310)

<a id="rule-44d409294ee7a"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L318)

<a id="rule-640edccf13c60"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L326)

<a id="rule-08426121c8c4e"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped.h#L483)

<a id="rule-7d7ee3b1640fa"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped.h#L483)

<a id="rule-65c36e68feb70"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k.h#L484)

<a id="rule-c200d349fb1dc"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k.h#L484)

<a id="rule-65743a0810755"></a> 测试要求 `runner.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L366)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
