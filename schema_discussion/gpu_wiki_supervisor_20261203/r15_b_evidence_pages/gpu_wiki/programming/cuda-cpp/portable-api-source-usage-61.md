# PORTABLE · 库调用的实际操作数（61）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-1931b4a25417fa"></a> `get_compute_capability`。按属性和目标 device 查询实例能力。本处实参 `(&capability_major, cudaDevAttrComputeCapabilityMajor, device)`。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/hardware_info.h#L32)

<a id="site-a96be7498d8df3"></a> `get_compute_capability`。按属性和目标 device 查询实例能力。本处实参 `(&capability_minor, cudaDevAttrComputeCapabilityMinor, device)`。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/hardware_info.h#L33)

<a id="site-99b8bfd8a78386"></a> `get_num_sm`。按属性和目标 device 查询实例能力。本处实参 `(&multiprocessor_count, cudaDevAttrMultiProcessorCount, device)`。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/hardware_info.h#L39)

<a id="site-c77b490022ea70"></a> `__for_each_canceled_block_sm100`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/for_each_canceled.h#L148)

<a id="site-2a2a8ac4b354ae"></a> `__for_each_canceled_block_sm100`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/for_each_canceled.h#L187)

<a id="site-58e35ff073d862"></a> `test_ranks`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMalloc(&data, 64 * sizeof(float)) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L27)

<a id="site-2a67dc34c6e238"></a> `test_ranks`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&data, 64 * sizeof(float))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L27)

<a id="site-a986ecab213302"></a> `test_ranks`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaFree(data) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L54)

<a id="site-7b76d1cce11665"></a> `test_ranks`。释放对应分配的设备指针。本处实参 `(data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L54)

<a id="site-f132111de75cf4"></a> `test_address_alignment`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMalloc(&data_32B, 64 * sizeof(float)) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L61)

<a id="site-a4861437dc7229"></a> `test_address_alignment`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&data_32B, 64 * sizeof(float))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L61)

<a id="site-023cb23229e148"></a> `test_address_alignment`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaFree(data_32B) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L88)

<a id="site-2a3b8ee8153805"></a> `test_address_alignment`。释放对应分配的设备指针。本处实参 `(data_32B)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L88)

<a id="site-bd631eeaccc7a5"></a> `test_sizes`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMalloc(&data, 64 * sizeof(float)) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L95)

<a id="site-96c584525a046b"></a> `test_sizes`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&data, 64 * sizeof(float))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L95)

<a id="site-89fdfab3e196a1"></a> `test_sizes`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaFree(data) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L113)

<a id="site-e41cdc325051d3"></a> `test_sizes`。释放对应分配的设备指针。本处实参 `(data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L113)

<a id="site-4f2e7a2826657e"></a> `test_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMalloc(&data, 64 * sizeof(float)) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L120)

<a id="site-81bd27a2805589"></a> `test_strides`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&data, 64 * sizeof(float))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L120)

<a id="site-e269adf093393e"></a> `test_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaFree(data) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L141)

<a id="site-2f6bbc62004afe"></a> `test_strides`。释放对应分配的设备指针。本处实参 `(data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L141)

<a id="site-b236dd1dd35bca"></a> `test_box_sizes`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMalloc(&data, 64 * sizeof(float)) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L148)

<a id="site-92e2268e9e207d"></a> `test_box_sizes`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&data, 64 * sizeof(float))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L148)

<a id="site-f7791841d67a50"></a> `test_box_sizes`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaFree(data) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L166)

<a id="site-085f588eba67cb"></a> `test_box_sizes`。释放对应分配的设备指针。本处实参 `(data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L166)

<a id="site-2f9114121fcffd"></a> `test_elem_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMalloc(&data, 64 * sizeof(float)) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L173)

<a id="site-80072f9e21f4cf"></a> `test_elem_strides`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&data, 64 * sizeof(float))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L173)

<a id="site-ce844b7e7ac0c8"></a> `test_elem_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaFree(data) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L193)

<a id="site-65ee7a65cf94ca"></a> `test_elem_strides`。释放对应分配的设备指针。本处实参 `(data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L193)

<a id="site-d99b11e915ca69"></a> `test_enums`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaDeviceGetAttribute(&computeCapabilityMajor, cudaDevAttrComputeCapabilityMajor, 0) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L220)

<a id="site-2271a2de157074"></a> `test_enums`。按属性和目标 device 查询实例能力。本处实参 `(&computeCapabilityMajor, cudaDevAttrComputeCapabilityMajor, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L220)

<a id="site-14a07848047a3f"></a> `test_enums`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMalloc(&data, 64 * sizeof(float)) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L223)

<a id="site-f30ad15e0e7b10"></a> `test_enums`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&data, 64 * sizeof(float))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L223)

<a id="site-3c11cea751e6a1"></a> `test_enums`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaFree(data) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L327)

<a id="site-923636bd2ed4a6"></a> `test_enums`。释放对应分配的设备指针。本处实参 `(data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L327)

<a id="site-9d9948bf01147d"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test_enums())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L333)

<a id="site-8625065ea0ad32"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test_ranks())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L334)

<a id="site-e19aec905bab15"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test_address_alignment())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L335)

<a id="site-f97cf1e799905f"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test_sizes())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L336)

<a id="site-4d70ddbcde8066"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test_strides())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L337)

<a id="site-05d0b2305aabe2"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test_box_sizes())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L338)

<a id="site-e61e88c8662ed9"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test_elem_strides())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L339)

<a id="site-4028ba3ee9052b"></a> `TestPoolOptionsBasicValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L8)

<a id="site-7754ecddcd5923"></a> `TestPoolOptionsBasicValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L14)

<a id="site-90a532f85a0116"></a> `TestPoolOptionsBasicValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L18)

<a id="site-027ed8ec10a67c"></a> `TestPoolOptionsBasicValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L20)

<a id="site-be721922761fc1"></a> `TestPoolOptionsBasicValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L24)

<a id="site-0a3b272dc94426"></a> `TestPoolOptionsBasicValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L26)

<a id="site-8f610a859cb74a"></a> `TestPoolOptionsBasicValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L30)

<a id="site-ec66eec12e9ec4"></a> `TestPoolOptionsBasicValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L32)

<a id="site-161e7b9d089590"></a> `TestPoolOptionsComplexValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L39)

<a id="site-29b7966c8f316f"></a> `TestPoolOptionsComplexValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L45)

<a id="site-098ff5c90ef1f9"></a> `TestPoolOptionsComplexValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L53)

<a id="site-28b276282954fa"></a> `TestPoolOptionsComplexValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L55)

<a id="site-92350831af6f63"></a> `TestPoolOptionsComplexValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L60)

<a id="site-082b1693bcbc7f"></a> `TestPoolOptionsComplexValidity`。用测试框架比较两个值相等。本处实参 `(options.validate(), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool_options.cu#L62)

<a id="site-0ba7a9fef4fee2"></a> `TestRemoveSimple`。用测试框架比较两个值相等。本处实参 `(end - data.begin(), 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L39)

<a id="site-1b65e5a5cd5c79"></a> `TestRemoveSimple`。用测试框架比较两个值相等。本处实参 `(data, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L43)

<a id="site-c9b0af9e58ee8d"></a> `TestRemoveDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L56)

<a id="site-7c3979153aaa87"></a> `TestRemoveDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L61)

<a id="site-80bf7b08865704"></a> `TestRemoveDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L74)

<a id="site-49c6c379b61f43"></a> `TestRemoveDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L76)

<a id="site-680311e60a4a18"></a> `TestRemoveDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L76)

<a id="site-1f61fb4640dc2a"></a> `TestRemoveDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L78)

<a id="site-f9110c06dec0fd"></a> `TestRemoveCopySimple`。用测试框架比较两个值相等。本处实参 `(end - result.begin(), 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L93)

<a id="site-3807447725302a"></a> `TestRemoveCopySimple`。用测试框架比较两个值相等。本处实参 `(result, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L97)

<a id="site-1a563dc5f9cb73"></a> `TestRemoveCopyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L110)

<a id="site-2797a398365f36"></a> `TestRemoveCopyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L115)

<a id="site-99e6db3490e2dc"></a> `TestRemoveCopyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L128)

<a id="site-e42d438e48fe1f"></a> `TestRemoveCopyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L131)

<a id="site-37d4de7a8b05ce"></a> `TestRemoveCopyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L131)

<a id="site-104b0f1999509d"></a> `TestRemoveCopyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L133)

<a id="site-73c49760076437"></a> `TestRemoveIfSimple`。用测试框架比较两个值相等。本处实参 `(end - data.begin(), 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L146)

<a id="site-1948c904e11825"></a> `TestRemoveIfSimple`。用测试框架比较两个值相等。本处实参 `(data, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L150)

<a id="site-459a1836ff0106"></a> `TestRemoveIfDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L163)

<a id="site-db3bd65cbbd1ac"></a> `TestRemoveIfDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L168)

<a id="site-264f0b999979de"></a> `TestRemoveIfDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L181)

<a id="site-0465d0d9e02405"></a> `TestRemoveIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L183)

<a id="site-086bf712b7f2a3"></a> `TestRemoveIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L183)

<a id="site-ef387d48d702d5"></a> `TestRemoveIfDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L185)

<a id="site-b8fda82fbfa92a"></a> `TestRemoveIfStencilSimple`。用测试框架比较两个值相等。本处实参 `(end - data.begin(), 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L197)

<a id="site-900208e9e83553"></a> `TestRemoveIfStencilSimple`。用测试框架比较两个值相等。本处实参 `(data, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L201)

<a id="site-6a2f416edd9cc6"></a> `TestRemoveIfStencilDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L214)

<a id="site-28f72bd22f27ff"></a> `TestRemoveIfStencilDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L219)

<a id="site-d919625734110c"></a> `TestRemoveIfStencilDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L232)

<a id="site-caa25e1556f5f3"></a> `TestRemoveIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L235)

<a id="site-9b1085c3b1b61e"></a> `TestRemoveIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L235)

<a id="site-b43d35b9d5ef93"></a> `TestRemoveIfStencilDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L237)

<a id="site-03aaf2d93bc0b7"></a> `TestRemoveCopyIfSimple`。用测试框架比较两个值相等。本处实参 `(end - result.begin(), 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L252)

<a id="site-1fdbc8132d29ce"></a> `TestRemoveCopyIfSimple`。用测试框架比较两个值相等。本处实参 `(result, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L256)

<a id="site-5258de72e819ed"></a> `TestRemoveCopyIfDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L269)

<a id="site-f5fe29d0fb4f10"></a> `TestRemoveCopyIfDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L274)

<a id="site-081aa937579e23"></a> `TestRemoveCopyIfDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L287)

<a id="site-e557890948966f"></a> `TestRemoveCopyIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L290)

<a id="site-f903171416cdce"></a> `TestRemoveCopyIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L290)

<a id="site-fe37e52ef10c5c"></a> `TestRemoveCopyIfDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L292)

<a id="site-0b14b16502b21f"></a> `TestRemoveCopyIfStencilSimple`。用测试框架比较两个值相等。本处实参 `(end - result.begin(), 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L307)

<a id="site-ba972e24e0f810"></a> `TestRemoveCopyIfStencilSimple`。用测试框架比较两个值相等。本处实参 `(result, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L311)

<a id="site-1b5f4e45dc5f6a"></a> `TestRemoveCopyIfStencilDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L325)

<a id="site-d7d520ca5fcb50"></a> `TestRemoveCopyIfStencilDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L330)

<a id="site-afdcacd16a4362"></a> `TestRemoveCopyIfStencilDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L343)

<a id="site-793810cfee659f"></a> `TestRemoveCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L346)

<a id="site-511de620bf9408"></a> `TestRemoveCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L346)

<a id="site-dd5cf4950d8231"></a> `TestRemoveCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L347)

<a id="site-16ea015d266f38"></a> `TestRemoveCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L347)

<a id="site-bdfe696a3e8d36"></a> `TestRemoveCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L348)

<a id="site-bd8402140780b8"></a> `TestRemoveCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L348)

<a id="site-848c9d4882efb4"></a> `TestRemoveCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L349)

<a id="site-5e3bb5fa24d95b"></a> `TestRemoveCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L349)

<a id="site-2c3b0df69c414d"></a> `TestRemoveCopyIfStencilDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L352)

<a id="site-f5ea905121456a"></a> `TestRemove`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L359)

<a id="site-de28dc325ead92"></a> `TestRemove`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L360)

<a id="site-7bf106db9b191c"></a> `TestRemove`。用测试框架比较两个值相等。本处实参 `(h_size, d_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L365)

<a id="site-ac42ab4ecf5234"></a> `TestRemove`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L370)

<a id="site-8477e02f8441bb"></a> `TestRemoveIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L377)

<a id="site-a6f8f18a154f43"></a> `TestRemoveIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L378)

<a id="site-5b0a435aa52ac8"></a> `TestRemoveIf`。用测试框架比较两个值相等。本处实参 `(h_size, d_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L383)

<a id="site-986515a16f1549"></a> `TestRemoveIf`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L388)

<a id="site-92cb26d4291aae"></a> `TestRemoveIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L395)

<a id="site-bd389aa2c32d7d"></a> `TestRemoveIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L396)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
