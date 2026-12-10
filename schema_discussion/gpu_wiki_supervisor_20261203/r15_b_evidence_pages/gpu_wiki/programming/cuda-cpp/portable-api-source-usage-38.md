# PORTABLE · 库调用的实际操作数（38）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-9fb860fff65c98"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L186)

<a id="site-c93fe0d7e569a7"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_buffer_src_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L188)

<a id="site-ea6f184d64ec1f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L197)

<a id="site-b79d64739c83a7"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_buffer_dst_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L199)

<a id="site-3dce50260db482"></a> `TestSwapRangesDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L17)

<a id="site-1e9e6d9ff8a368"></a> `TestSwapRangesDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L22)

<a id="site-45039476ef9657"></a> `TestSwapRangesDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L35)

<a id="site-fa371c09875369"></a> `TestSwapRangesDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L38)

<a id="site-67fa95a465548a"></a> `TestSwapRangesDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L38)

<a id="site-ad0e993df9b7e7"></a> `TestSwapRangesDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L40)

<a id="site-a65d5be4b16a43"></a> `TestSwapRangesSimple`。用测试框架比较两个值相等。本处实参 `(v1, ref1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L53)

<a id="site-77ae03cccdd473"></a> `TestSwapRangesSimple`。用测试框架比较两个值相等。本处实参 `(v2, ref2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L56)

<a id="site-c2f6a92b880aed"></a> `TestSwapRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L63)

<a id="site-bf3d7a6a992ce6"></a> `TestSwapRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L64)

<a id="site-75ab2e33fee6f7"></a> `TestSwapRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L66)

<a id="site-908ea51dc36723"></a> `TestSwapRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L67)

<a id="site-676dc6fe9b5b1b"></a> `TestSwapRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L68)

<a id="site-c8861fd7d98a19"></a> `TestSwapRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L69)

<a id="site-addc60b66efac9"></a> `TestSwapRanges`。用测试框架比较两个值相等。本处实参 `(h1, a2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L74)

<a id="site-a854155fc66e8e"></a> `TestSwapRanges`。用测试框架比较两个值相等。本处实参 `(d1, a2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L75)

<a id="site-5ece91cd4132de"></a> `TestSwapRanges`。用测试框架比较两个值相等。本处实参 `(h2, a1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L76)

<a id="site-4761c3e148ac0c"></a> `TestSwapRanges`。用测试框架比较两个值相等。本处实参 `(d2, a1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L77)

<a id="site-4920abcc2e69bd"></a> `TestSwapRangesForcedIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L84)

<a id="site-a2804313549345"></a> `TestSwapRangesForcedIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L85)

<a id="site-adc79b97889812"></a> `TestSwapRangesForcedIterator`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<thrust::cpp::tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L87)

<a id="site-3c12fd040e9fc5"></a> `TestSwapRangesForcedIterator`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(A.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L87)

<a id="site-26be3f6bc0915f"></a> `TestSwapRangesForcedIterator`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<thrust::cpp::tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L88)

<a id="site-6cc2aad8229e8e"></a> `TestSwapRangesForcedIterator`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(A.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L88)

<a id="site-f40beb02ed4dde"></a> `TestSwapRangesForcedIterator`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<thrust::cpp::tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L89)

<a id="site-8aa5ec59c571e5"></a> `TestSwapRangesForcedIterator`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(B.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L89)

<a id="site-b18cf25807ca1c"></a> `TestSwapRangesForcedIterator`。用测试框架比较两个值相等。本处实参 `(A[0], 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L91)

<a id="site-bb3905eb438b8c"></a> `TestSwapRangesForcedIterator`。用测试框架比较两个值相等。本处实参 `(A[1], 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L92)

<a id="site-4f09244f9f2126"></a> `TestSwapRangesForcedIterator`。用测试框架比较两个值相等。本处实参 `(A[2], 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L93)

<a id="site-29654c1f86dbd2"></a> `TestSwapRangesForcedIterator`。用测试框架比较两个值相等。本处实参 `(B[0], 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L94)

<a id="site-16fc34c8bb6da6"></a> `TestSwapRangesForcedIterator`。用测试框架比较两个值相等。本处实参 `(B[1], 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L95)

<a id="site-d45914a489c66e"></a> `TestSwapRangesForcedIterator`。用测试框架比较两个值相等。本处实参 `(B[2], 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L96)

<a id="site-bf694f5766cd44"></a> `TestSwapRangesUserSwap`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type_with_swap>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L144)

<a id="site-ec92266c96d684"></a> `TestSwapRangesUserSwap`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<type_with_swap>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L145)

<a id="site-54f48e5d0ec171"></a> `TestSwapRangesUserSwap`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type_with_swap>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L147)

<a id="site-fc990519215d83"></a> `TestSwapRangesUserSwap`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<type_with_swap>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L148)

<a id="site-041cf081b04ff3"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_A[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L153)

<a id="site-3b617ec1f32069"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_A[1])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L154)

<a id="site-60c60fb3d69e02"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_A[2])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L155)

<a id="site-0748c6e0513afb"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_A[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L157)

<a id="site-295f2b7aaf233f"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_A[1])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L158)

<a id="site-e3696abbc68ac3"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_A[2])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L159)

<a id="site-1b6466f660f9ff"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_B[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L163)

<a id="site-c7e9b7d8456d00"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_B[1])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L164)

<a id="site-10fb666d777c2b"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_B[2])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L165)

<a id="site-5bd647816b179a"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_B[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L167)

<a id="site-b6bf5649ebe008"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_B[1])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L168)

<a id="site-44981bf3bd41dd"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_B[2])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L169)

<a id="site-bd6dca5494eda3"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_A[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L179)

<a id="site-a893e7e2983a41"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_A[1])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L180)

<a id="site-6da45373c76c94"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_A[2])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L181)

<a id="site-4fbb4af42f10be"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_A[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L183)

<a id="site-f7dd0ee2bc43a7"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_A[1])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L184)

<a id="site-e7ce00c59bca73"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_A[2])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L185)

<a id="site-2296e0b820ad74"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_B[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L189)

<a id="site-e2cf73b20c8e12"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_B[1])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L190)

<a id="site-6d17a0df021694"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_B[2])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L191)

<a id="site-833fe84418d16d"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_B[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L193)

<a id="site-667c5cbe47db1a"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_B[1])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L194)

<a id="site-0e6b672aec2a24"></a> `TestSwapRangesUserSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, d_B[2])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L195)

<a id="site-690f48d85a17d1"></a> `TestSetSymmetricDifferenceByKeyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L31)

<a id="site-e803e16411a578"></a> `TestSetSymmetricDifferenceByKeyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L37)

<a id="site-c5d1c09fd1dfd7"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L64)

<a id="site-28d56f65b4fa8c"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L67)

<a id="site-de239cea8a0a84"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L67)

<a id="site-19e6a734099d6c"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L68)

<a id="site-fe92362566e4e0"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L68)

<a id="site-e802b32d702b2a"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L69)

<a id="site-adfce7304b0b6d"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L69)

<a id="site-0811bb36c14085"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L70)

<a id="site-76f009f4e039fb"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L70)

<a id="site-259f165647b187"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L71)

<a id="site-e2eb37f34736ba"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L71)

<a id="site-92da34bfe8185a"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L72)

<a id="site-c6487f5f8ed20a"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L72)

<a id="site-0a8f7e588e92dc"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L73)

<a id="site-ade1700426af98"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L73)

<a id="site-eb320bfb21c6c6"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L74)

<a id="site-38d6d393851627"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L74)

<a id="site-4f9cfc045ceecc"></a> `TestSetSymmetricDifferenceByKeyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L76)

<a id="site-02cce2509dc77b"></a> `TestSetSymmetricDifferenceByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_key.end(), end.first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L101)

<a id="site-477984a6e5ee04"></a> `TestSetSymmetricDifferenceByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_val.end(), end.second)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L102)

<a id="site-adf2d0ba106128"></a> `TestSetSymmetricDifferenceByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_key, result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L103)

<a id="site-9cab9d5b86579b"></a> `TestSetSymmetricDifferenceByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_val, result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L104)

<a id="site-8e5e92e2c4c9b0"></a> `TestSetSymmetricDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L111)

<a id="site-0c8c8e8b7b0ccc"></a> `TestSetSymmetricDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L112)

<a id="site-4f2f6d5d59bf28"></a> `TestSetSymmetricDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L121)

<a id="site-fa00e70a1b659f"></a> `TestSetSymmetricDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L122)

<a id="site-af780fd3ae8365"></a> `TestSetSymmetricDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L124)

<a id="site-234486c1199127"></a> `TestSetSymmetricDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L125)

<a id="site-cd590f76072bdd"></a> `TestSetSymmetricDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L130)

<a id="site-6966a74d71d454"></a> `TestSetSymmetricDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L131)

<a id="site-b3f86a9593806d"></a> `TestSetSymmetricDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L133)

<a id="site-6880cfcb18d9ab"></a> `TestSetSymmetricDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L134)

<a id="site-a6f91224eb4f09"></a> `TestSetSymmetricDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L138)

<a id="site-2b71b1c2631a57"></a> `TestSetSymmetricDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L139)

<a id="site-da7a216a66e8c8"></a> `TestSetSymmetricDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L141)

<a id="site-b7b00b5ff74c98"></a> `TestSetSymmetricDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L142)

<a id="site-5d4bd7641eb7ca"></a> `TestSetSymmetricDifferenceByKey`。用测试框架比较两个值相等。本处实参 `(h_result_keys, d_result_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L172)

<a id="site-af80cc9c180192"></a> `TestSetSymmetricDifferenceByKey`。用测试框架比较两个值相等。本处实参 `(h_result_vals, d_result_vals)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L173)

<a id="site-fb54986d219320"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L181)

<a id="site-daa4569986c80e"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L183)

<a id="site-ebbc92f457f095"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L185)

<a id="site-393c342b698602"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L187)

<a id="site-77175cd0120ac8"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L188)

<a id="site-705d2b816db8cf"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L190)

<a id="site-f8e486c430ec26"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L191)

<a id="site-61f33f7e84f5e0"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L193)

<a id="site-cbb8d856c135d6"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L194)

<a id="site-77f17472f64ddd"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L198)

<a id="site-9e63504e1b87e9"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L199)

<a id="site-ab29ab5da8373e"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。用测试框架比较两个值相等。本处实参 `(h_result_key, d_result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L229)

<a id="site-2e53bd8104460c"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。用测试框架比较两个值相等。本处实参 `(h_result_val, d_result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L230)

<a id="site-41597f6054b182"></a> `TestSetSymmetricDifferenceByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L237)

<a id="site-c8edde55f594a7"></a> `TestSetSymmetricDifferenceByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L247)

<a id="site-f8e2381245d9b5"></a> `TestSetSymmetricDifferenceByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L248)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
