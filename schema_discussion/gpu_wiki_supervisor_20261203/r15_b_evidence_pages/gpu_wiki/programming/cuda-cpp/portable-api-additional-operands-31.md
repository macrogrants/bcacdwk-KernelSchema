# PORTABLE · 算法实参和分发对象（31）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-1f78a6edbe54d9f"></a> `copy_n`。复制从源起点开始的指定数量元素。实参 `cvt_to_seq(derived_cast(system)), first, n, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L230)

<a id="operand-8cdda08a20401e8"></a> `count`。计算与给定值相等的元素数。实参 `select_system(system), first, last, value`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/count.inl#L72)

<a id="operand-e5df4b12ca38301"></a> `count_if`。统计满足谓词的输入数。实参 `select_system(system), first, last, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/count.inl#L85)

<a id="operand-3d442a7edf0ff7e"></a> `cub_transform_many`。按同一逻辑下标组成多个底层元素的引用元组。实参 `InputIts...`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/transform.h#L183)

<a id="operand-f7dc07ec44e4644"></a> `cudaError_t doit`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Key`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L165)

<a id="operand-efdf2ff6ceabed4"></a> `cudaError_t doit`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Item`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L166)

<a id="operand-5646f90189ad0eb"></a> `cudaError_t doit`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Key`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L183)

<a id="operand-8383d3dd551f513"></a> `cudaError_t doit`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Item`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L184)

<a id="operand-b07ce6a361f4d61"></a> `cudaError_t doit`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Key`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L201)

<a id="operand-49e10fcb4b2dffc"></a> `cudaError_t doit`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Item`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L202)

<a id="operand-a14d50b42250345"></a> `cudaError_t doit`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Key`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L219)

<a id="operand-452c042a48a78c9"></a> `cudaError_t doit`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Item`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L220)

<a id="operand-d5746af85891eb6"></a> `cudaError_t operator()`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `KeyT`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L76)

<a id="operand-c3bc32927a15e13"></a> `cudaError_t operator()`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `KeyT`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L90)

<a id="operand-088d38805f5a515"></a> `cudaError_t operator()`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `ValueT`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L91)

<a id="operand-674a66c637ce2d3"></a> `cudaError_t operator()`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `KeyT`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L134)

<a id="operand-221e85eeef14ece"></a> `cudaError_t operator()`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `KeyT`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L149)

<a id="operand-6bed9bd2875bbf1"></a> `cudaError_t operator()`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `ValueT`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L150)

<a id="operand-4570358edd46fa4"></a> `cudaMemPool_t __get_default_memory_pool`。在断言启用情况下检查传入布尔条件。实参 `__location.type == ::CU_MEM_LOCATION_TYPE_DEVICE, "Before CUDA 13 only device memory pools have a default"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/memory_pool_base.h#L260)

<a id="operand-918f11326051a37"></a> `current_stream_wait`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/event.hpp#L46)

<a id="operand-9823b2d9ed59402"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L606)

<a id="operand-f55f620d03cd6b9"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L607)

<a id="operand-b24a0d8d30c6455"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `r`。 模板 `double`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L607)

<a id="operand-07588bf6e8523e4"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L660)

<a id="operand-bdbab287602b82e"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L661)

<a id="operand-3d3447fd5088128"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `r`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L661)

<a id="operand-0653b01b2705628"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L660)

<a id="operand-07bf08c0725f9eb"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L661)

<a id="operand-c1d0c3382430e88"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `r`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L661)

<a id="operand-b4d8d6b3224ec40"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L662)

<a id="operand-3a278080b80410e"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L663)

<a id="operand-449236d449122a3"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `r`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L663)

<a id="operand-589ad36d1d0cceb"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L660)

<a id="operand-65b4254ed73b693"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L661)

<a id="operand-e869eed41d6b95e"></a> `cutlass::complex<double> from_real<cutlass::complex<double> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `r`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L661)

<a id="operand-2c4606e516a74d2"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L600)

<a id="operand-6df5835369af5df"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float(r)`。 模板 `float`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L601)

<a id="operand-4821e22dd6fae18"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L601)

<a id="operand-1d5d9548a8c9bd0"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L654)

<a id="operand-dbbd2040e5b8fed"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float(r)`。 模板 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L655)

<a id="operand-0dc5a9fc2848a94"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L655)

<a id="operand-9775f3d3d2e140d"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L654)

<a id="operand-49727475f5bbef0"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float(r)`。 模板 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L655)

<a id="operand-3ceb451713b2e86"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L655)

<a id="operand-7122ddeaf657b6f"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L656)

<a id="operand-1e8d2d03953bf3b"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float(r)`。 模板 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L657)

<a id="operand-ce3b448eb1d5724"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L657)

<a id="operand-aae4ef9f275a39c"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L654)

<a id="operand-94e359d12620e09"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float(r)`。 模板 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L655)

<a id="operand-8aac360879ada77"></a> `cutlass::complex<float> from_real<cutlass::complex<float> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L655)

<a id="operand-6f3413ab2ac6f1f"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L594)

<a id="operand-3072cc628f3ce2b"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t(r)`。 模板 `half_t`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L595)

<a id="operand-c3314e68143e41f"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L595)

<a id="operand-fd7c77ed1f36f8e"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L648)

<a id="operand-48f4683b4c640b1"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t(r)`。 模板 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L649)

<a id="operand-3784a7dba707ee5"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L649)

<a id="operand-200d398672ea8cf"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L648)

<a id="operand-81ea299c34cca8b"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t(r)`。 模板 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L649)

<a id="operand-7bc836c8a1cf279"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L649)

<a id="operand-9400a8c74bd5071"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L650)

<a id="operand-5a2a7b1b5c46ed1"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t(r)`。 模板 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L651)

<a id="operand-5b291376f9d5e4e"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L651)

<a id="operand-c65ae3836c1e66c"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L648)

<a id="operand-aa1f91ce4d219d8"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t(r)`。 模板 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L649)

<a id="operand-c84586514f611a0"></a> `cutlass::complex<half_t> from_real<cutlass::complex<half_t> >`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L649)

<a id="operand-c3a65cc13d5edbf"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.P * problem_size.Q, problem_size.K, problem_size.R * problem_size.S * problem_size.C / problem_size.groups`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L338)

<a id="operand-9e704695b8a5a5b"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.H * problem_size.W, problem_size.C, problem_size.R * problem_size.S * problem_size.K`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L344)

<a id="operand-11a9313cd9c61b1"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.K, problem_size.R * problem_size.S * problem_size.C, problem_size.N * problem_size.P * problem_size.Q`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L350)

<a id="operand-1c52993bff98862"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L358)

<a id="operand-8f1b3e66923ccd3"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.Z * problem_size.P * problem_size.Q, problem_size.K, problem_size.T * problem_size.R * problem_size.S * problem_size.C`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L321)

<a id="operand-f6f52a44cf28cf5"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.D * problem_size.H * problem_size.W, problem_size.C, problem_size.T * problem_size.R * problem_size.S * problem_size.K`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L327)

<a id="operand-ad0aa6cec716e79"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.K, problem_size.T * problem_size.R * problem_size.S * problem_size.C, problem_size.N * problem_size.Z * problem_size.P * problem_size.Q`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L333)

<a id="operand-67899d0cb4f2d46"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L341)

<a id="operand-574473965f05be7"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.P * problem_size.Q, problem_size.K, problem_size.R * problem_size.S * problem_size.C / problem_size.groups`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L334)

<a id="operand-a1a83b0e4c76a3f"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.H * problem_size.W, problem_size.C, problem_size.R * problem_size.S * problem_size.K`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L341)

<a id="operand-c406b365f476188"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.K, problem_size.R * problem_size.S * problem_size.C, problem_size.N * problem_size.P * problem_size.Q`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L347)

<a id="operand-ccdbdde65af99a2"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L355)

<a id="operand-b13bdeddc6a7827"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.P * problem_size.Q, problem_size.K, problem_size.R * problem_size.S * problem_size.C / problem_size.groups`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L334)

<a id="operand-6600a3bd4908074"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.H * problem_size.W, problem_size.C, problem_size.R * problem_size.S * problem_size.K`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L341)

<a id="operand-984f16214ad4910"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.K, problem_size.R * problem_size.S * problem_size.C, problem_size.N * problem_size.P * problem_size.Q`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L347)

<a id="operand-20b61a1608dfc4f"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L355)

<a id="operand-0fb63a1c6ae8947"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.Z * problem_size.P * problem_size.Q, problem_size.K, problem_size.T * problem_size.R * problem_size.S * problem_size.C`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L347)

<a id="operand-972a0e95f3362f8"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.D * problem_size.H * problem_size.W, problem_size.C, problem_size.T * problem_size.R * problem_size.S * problem_size.K`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L354)

<a id="operand-7c717b07acb7804"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.K, problem_size.T * problem_size.R * problem_size.S * problem_size.C, problem_size.N * problem_size.Z * problem_size.P * problem_size.Q`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L360)

<a id="operand-395b96e18bc72e1"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L368)

<a id="operand-db88e884af5874f"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.Z * problem_size.P * problem_size.Q, problem_size.K, problem_size.T * problem_size.R * problem_size.S * problem_size.C`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L347)

<a id="operand-8366fa49e053dda"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.N * problem_size.D * problem_size.H * problem_size.W, problem_size.C, problem_size.T * problem_size.R * problem_size.S * problem_size.K`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L354)

<a id="operand-cd7950863315094"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `problem_size.K, problem_size.T * problem_size.R * problem_size.S * problem_size.C, problem_size.N * problem_size.Z * problem_size.P * problem_size.Q`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L360)

<a id="operand-2a5245b409cd0a4"></a> `cutlass::gemm::GemmCoord implicit_gemm_problem_size`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L368)

<a id="operand-b6a3e18f10054b9"></a> `deallocate`。在断言启用情况下检查传入布尔条件。实参 `__is_valid_alignment(__alignment), "Invalid alignment passed to __memory_pool_base::deallocate."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/memory_pool_base.h#L505)

<a id="operand-f78498d0a799148"></a> `deallocateHostMemory`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphAddHostNode(&result, graph, pDependencies, numDependencies, &params)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L234)

<a id="operand-fa45e4409bf057f"></a> `deallocate_sync`。在断言启用情况下检查传入布尔条件。实参 `__is_valid_alignment(__alignment), "Invalid alignment passed to __memory_pool_base::deallocate_sync."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/memory_pool_base.h#L442)

<a id="operand-796034f77e6d64d"></a> `debug_info`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuStreamGetGreenCtx(CUstream(stream), &stream_cugc)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/gc_grid.cu#L34)

<a id="operand-26a1fe6667ca079"></a> `debug_info`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxFromGreenCtx(&stream_green_primary, stream_cugc)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/gc_grid.cu#L44)

<a id="operand-5a7de65a38d4c42"></a> `debug_info`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(stream_green_primary, &stream_ctxId)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/gc_grid.cu#L45)

<a id="operand-d8ac65dd2d372f4"></a> `debug_info`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxFromGreenCtx(&place_green_primary, g_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/gc_grid.cu#L47)

<a id="operand-6b318e55acf96b1"></a> `debug_info`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(place_green_primary, &place_ctxId)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/gc_grid.cu#L48)

<a id="operand-95a6b2490398708"></a> `dense_histogram`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L72)

<a id="operand-c88099fb93ed380"></a> `dense_histogram`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L84)

<a id="operand-0671548c5d1a5e2"></a> `dense_histogram`。定位首个大于目标值的元素。实参 `data.begin(), data.end(), search_begin, search_begin + num_bins, histogram.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L85)

<a id="operand-96808a13b02b3db"></a> `dense_histogram`。计算相邻输入的差。实参 `histogram.begin(), histogram.end(), histogram.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L91)

<a id="operand-dfd5778cda03ea0"></a> `depends_on`。在断言启用情况下检查传入布尔条件。实参 `__node_ != nullptr, "cannot add dependencies to a null graph node"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__graph/graph_node_ref.cuh#L233)



<a id="operand-6cb9db20f04897c"></a> `depends_on`。用给定值填充整个目标范围。实参 `__src_arr.get(), __src_arr.get() + __deps.size(), __node_`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__graph/graph_node_ref.cuh#L244)

<a id="operand-65916b930e11e8e"></a> `device_cc`。读取给定 ordinal 的设备属性，不能据此从编译目标反推具体部署。实参 `device`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/utils/device.py#L79)

<a id="operand-6840243871392af"></a> `device_cc`。读取给定 ordinal 的设备属性，不能据此从编译目标反推具体部署。实参 `device`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/utils/device.py#L82)

<a id="operand-abc623010c3f30f"></a> `device_cc`。读取给定 ordinal 的设备属性，不能据此从编译目标反推具体部署。实参 `device`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/utils/device.py#L82)

<a id="operand-2fedda408fc51ee"></a> `device_mem_alloc`。申请指定字节的设备存储，检查返回码和生命周期。实参 `size`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/memory_manager.py#L105)

<a id="operand-f347c9404883267"></a> `device_mem_alloc`。申请指定字节的设备存储，检查返回码和生命周期。实参 `size`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/memory_manager.py#L106)

<a id="operand-b20095070751444"></a> `device_mem_alloc`。申请指定字节的设备存储，检查返回码和生命周期。实参 `size`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/memory_manager.py#L106)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
