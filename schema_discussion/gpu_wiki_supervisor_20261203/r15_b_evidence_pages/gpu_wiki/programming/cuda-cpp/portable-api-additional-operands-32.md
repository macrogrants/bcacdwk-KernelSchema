# PORTABLE · 算法实参和分发对象（32）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-f2e96c2e7fb52fc"></a> `device_segmented_scan_kernel`。在断言启用情况下检查传入布尔条件。实参 `segment_id < n_segments, "device_segmented_scan_kernel launch configuration results in access violation"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_scan.cuh#L65)

<a id="operand-0fe8483e3816cfc"></a> `device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `!cuda::__is_valid_address_range(smem, 64'000'000)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L21)

<a id="operand-c6c17663f8428d4"></a> `device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `!cuda::device::__is_smem_valid_address_range(smem, 64'000'000)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L24)

<a id="operand-5403d318f01ff37"></a> `device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `!cuda::device::__is_smem_valid_address_range(&var, 64'000'000)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L26)

<a id="operand-136176faa4f3666"></a> `difference_type operator-`。在断言启用情况下检查传入布尔条件。实参 `__repr >= __other.__repr, "underflow"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr.h#L145)

<a id="operand-827f7dea4696806"></a> `discard_memory`。在断言启用情况下检查传入布尔条件。实参 `__ptr != nullptr, "null pointer passed to discard_memory"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/discard_memory.h#L38)

<a id="operand-94a39433b53d896"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L122)

<a id="operand-6df3e083b37f781"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `64`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L122)

<a id="operand-876e5a4df4f6839"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L123)

<a id="operand-90bf1d09b3a7907"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L128)

<a id="operand-c9b64d0a311cd79"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L128)

<a id="operand-0e30bddfcd16439"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L129)

<a id="operand-3e59b766616c71a"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L134)

<a id="operand-189e6782b94349b"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L135)

<a id="operand-637a4a6f08b9b0a"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L140)

<a id="operand-84a0b481a2584da"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L140)

<a id="operand-3f4a2003a669794"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L141)

<a id="operand-640caca7b8689ae"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L53)

<a id="operand-1ae1777eaadeab6"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L54)

<a id="operand-a6b33b2e962eccb"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L59)

<a id="operand-a711186051283c9"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L59)

<a id="operand-3208e1b2c5f0490"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L60)

<a id="operand-b0c5acb7d0ce68f"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L65)

<a id="operand-b804d42d4bd3761"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L65)

<a id="operand-cd5d64432a8cde7"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L66)

<a id="operand-3264edefa856118"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L71)

<a id="operand-bbdd793c045b3a9"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L72)

<a id="operand-f334c7cd06d5f7e"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L77)

<a id="operand-e3d5aa18229f942"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L77)

<a id="operand-699414bec9703c4"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L78)

<a id="operand-b9f95fc2c342b6f"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L83)

<a id="operand-aca3c7c68a9d7f0"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L83)

<a id="operand-b475e788d2f2432"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L84)

<a id="operand-736d14eab3f7ede"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L89)

<a id="operand-a7444c2ed969d13"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L89)

<a id="operand-f8cd23fd2a75654"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L90)

<a id="operand-cf5e7dd58dc35e3"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L95)

<a id="operand-4d91effe273ede0"></a> `dispatchMXFP8xMXFP8GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template.h#L96)

<a id="operand-b161eb44682858c"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L121)

<a id="operand-ab5cffa21836e09"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `64`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L121)

<a id="operand-959ff12de41600c"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L122)

<a id="operand-86a0134f91c5904"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L127)

<a id="operand-465905fc36d6eb2"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L127)

<a id="operand-3bfcf0e32a8f9f3"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L128)

<a id="operand-8ff248ed2c1376b"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L133)

<a id="operand-8cb76bb4b056236"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L134)

<a id="operand-20238bb470d7f07"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L139)

<a id="operand-428978668e5909a"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L139)

<a id="operand-3961d70e42ab200"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L140)

<a id="operand-d91ccda6c46abdb"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L53)

<a id="operand-cc772e0dea6d11f"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L54)

<a id="operand-f14056776bc0067"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L59)

<a id="operand-619bcc84bd21132"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L59)

<a id="operand-1612cf115956400"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L60)

<a id="operand-e51c6fc07c7bbcc"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L65)

<a id="operand-d627eeb2f9ddda7"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L65)

<a id="operand-99c08962db817c1"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L66)

<a id="operand-c62655c39e3acc7"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L71)

<a id="operand-ae9dbc9f769cf57"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L72)

<a id="operand-d2b2fa0de390f28"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L77)

<a id="operand-6e58280d66a6a65"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L77)

<a id="operand-0a9f935e9f64244"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L78)

<a id="operand-309cd98fc14baed"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L83)

<a id="operand-1b362f14823c1c0"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L83)

<a id="operand-b93f7a61356283c"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L84)

<a id="operand-7c34d155f5b1f50"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L89)

<a id="operand-e4736dabb7f8d53"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L89)

<a id="operand-e4e103a7e36f71e"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L90)

<a id="operand-ede9debbf7edf3d"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L95)

<a id="operand-f33bb34eb32b2e2"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L96)

<a id="operand-0857aeb4cbff37e"></a> `do_test`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_16b_host_constructible.pass.cpp#L23)

<a id="operand-2bcaf0af3cfd4ab"></a> `do_test`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_16b_host_no_override.fail.cpp#L23)

<a id="operand-bff47b73f4e4839"></a> `doca_gpu_dev_verbs_submit_db_multi_qps`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_counter.cuh#L144)

<a id="operand-aa7ac828d222a28"></a> `doca_gpu_dev_verbs_submit_db_multi_qps`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_counter.cuh#L180)

<a id="operand-620b351bde51a50"></a> `doca_gpu_dev_verbs_submit_db_multi_qps_no_dbr`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_counter.cuh#L88)

<a id="operand-090c5c8a7988ecd"></a> `dynamic_datatype_to_id`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `"illegal runtime datatype!"`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L2005)

<a id="operand-8b0e08ae39e44d9"></a> `dynamic_datatype_to_id`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `"illegal runtime datatype!"`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L2004)

<a id="operand-c6a8c4f3ed90aed"></a> `dynamic_datatype_to_id`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `"illegal runtime datatype!"`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L2005)

<a id="operand-a842631d719b7cc"></a> `elem_pointer`。按对应 layout 将逻辑坐标映成线性偏移。实参 `coord, x.layout, loc=loc, ip=ip`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L391)

<a id="operand-67fff8c44028d58"></a> `enable_peer_accesses`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&current_dev)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L70)

<a id="operand-9726eae56416605"></a> `enable_peer_accesses`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(d)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L74)

<a id="operand-0671c97016cf54e"></a> `enable_peer_accesses`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaDeviceGetDefaultMemPool(&mempool, d)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L77)

<a id="operand-1c0d2ce68d71b74"></a> `enable_peer_accesses`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaDeviceCanAccessPeer(&can_access_peer, d, peer_d)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L86)

<a id="operand-2f2e11667b72c05"></a> `enable_peer_accesses`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaMemPoolSetAttribute(mempool, cudaMemPoolAttrReleaseThreshold, &threshold)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L89)

<a id="operand-e511413b966ee4d"></a> `enable_peer_accesses`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaMemPoolSetAccess(mempool, &desc, 1 /* numDescs */)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L103)

<a id="operand-5e9ff64b116356b"></a> `enable_peer_accesses`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(current_dev)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L113)

<a id="operand-8278d56a11cdd84"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(n * p * q), int(k), int(r * s * c / groups)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L118)

<a id="operand-982ebe57c51172e"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(n * h * w), int(c), int(k * r * s)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L119)

<a id="operand-f87ea65303463f9"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(k), int(r * s * c), int(n * p * q)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L120)

<a id="operand-a60d6d42127fe44"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(n * p * q), int(k), int(r * s * c / groups)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L118)

<a id="operand-8d3d91c65c4b8f6"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(n * h * w), int(c), int(k * r * s)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L119)

<a id="operand-436f88612559a9e"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(k), int(r * s * c), int(n * p * q)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L120)

<a id="operand-f36beae35e9c61a"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(n * z * p * q), int(k), int(t * r * s * c)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L119)

<a id="operand-8256b5e3bf3fb6e"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(n * d * h * w), int(c), int(t * r * s * k)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L120)

<a id="operand-1fc86981cd62894"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(k), int(t * r * s * c), int(n * z * p * q)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L121)

<a id="operand-9ae799eef4a68df"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(n * z * p * q), int(k), int(t * r * s * c)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L119)

<a id="operand-fbf9a3a94c1ef01"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(n * d * h * w), int(c), int(t * r * s * k)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L120)

<a id="operand-590e5c431ded102"></a> `eq_gemm_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(k), int(t * r * s * c), int(n * z * p * q)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L121)

<a id="operand-b2e8a1a8915caa3"></a> `equal`。按元素比较给定的两个范围。实参 `select_system(system1, system2), first1, last1, first2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/equal.inl#L74)

<a id="operand-84d95aa4bcb45a6"></a> `equal`。按元素比较给定的两个范围。实参 `select_system(system1, system2), first1, last1, first2, binary_pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/equal.inl#L89)

<a id="operand-68f61db5646a140"></a> `equal`。按元素比较给定的两个范围。实参 `exec, first1, last1, first2, ::cuda::std::equal_to<>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/equal.inl#L28)

<a id="operand-3b0bc112ddeeba7"></a> `equal_range`。定位首个不小于目标值的元素。实参 `exec, first, last, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L347)

<a id="operand-ffdf334da71c4b7"></a> `equal_range`。定位首个大于目标值的元素。实参 `exec, first, last, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L348)

<a id="operand-2d180ae2813d748"></a> `equal_range`。定位首个不小于目标值的元素。实参 `first, last, val, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scalar/binary_search.inl#L94)

<a id="operand-c7ebab5d386e162"></a> `equal_range`。定位首个大于目标值的元素。实参 `lb, last, val, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scalar/binary_search.inl#L95)

<a id="operand-a4e4afce0efa51c"></a> `event_ref::record`。在断言启用情况下检查传入布尔条件。实参 `__event_ != nullptr, "cuda::event_ref::record no event set"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__stream/stream_ref.h#L319)

<a id="operand-b84d1b26a7f5f91"></a> `event_ref::record`。在断言启用情况下检查传入布尔条件。实参 `__stream.get() != nullptr, "cuda::event_ref::record invalid stream passed"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__stream/stream_ref.h#L320)

<a id="operand-cf857d1f05279e7"></a> `exception_ptr`。在断言启用情况下检查传入布尔条件。实参 `__ptr == nullptr, "Can only construct exception_ptr from nullptr"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/exception.cuh#L69)

<a id="operand-0d380922c35a358"></a> `exch_device_relaxed_non_volatile`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/atomic_codegen/atomic_exch_non_volatile.cu#L5)

<a id="operand-7ad02c8333f2f5e"></a> `exchange`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L43)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
