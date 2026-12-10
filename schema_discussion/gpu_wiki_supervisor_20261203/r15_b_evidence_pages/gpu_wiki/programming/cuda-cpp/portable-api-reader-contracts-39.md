# PORTABLE · 读具名调用的输入（39）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-920a5c9c5f1c61"></a> `np.testing.assert_array_equal`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, expected_output`。 [reverse_input_iterator.py 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/reverse_input_iterator.py#L37)

<a id="read-e577382901232a"></a> `np.testing.assert_array_equal`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, expected`。 [binary_transform_basic.py 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/transform/binary_transform_basic.py#L32)

<a id="read-46a8df3186eb3b"></a> `np.testing.assert_array_equal`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, expected`。 [unary_transform_basic.py 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/transform/unary_transform_basic.py#L33)

<a id="read-d4c43906f4f454"></a> `nvrtc.compile`。按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设。实际传入 `cpp=src, cc=cc, rdc=True, code='lto'`。 [_types.py 第 766 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/_types.py#L766)

<a id="read-59deeb3a47cddf"></a> `runtime.cudaStreamCreate`。创建 CUDA 流供后续提交。本调用没有显式数据实参。 [trtllm_gen_fused_moe_utils.py 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L123)

<a id="read-fcf4066a8bcc29"></a> `runtime.cudaStreamDestroy`。回收已创建的流句柄。实际传入 `self.stream`。 [trtllm_gen_fused_moe_utils.py 第 191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L191)

<a id="read-0efe7d783f8bd4"></a> `runtime.cudaStreamSynchronize`。主机只等待指定 stream 的此前操作完成。实际传入 `self.stream`。 [trtllm_gen_fused_moe_utils.py 第 139 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L139)

<a id="read-d78dfb0e37f0fa"></a> `runtime.cudaStreamSynchronize`。主机只等待指定 stream 的此前操作完成。实际传入 `self.stream`。 [trtllm_gen_fused_moe_utils.py 第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L174)

<a id="read-5d9dd5b74f39a4"></a> `self._dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=self._group`。 [mnnvl.py 第 307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L307)

<a id="read-7e755cae848d6f"></a> `self.comm.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [mnnvl.py 第 854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L854)

<a id="read-1d0ddb1c183e9f"></a> `self.comm.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [mnnvl.py 第 863 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L863)

<a id="read-72361e517f6b7c"></a> `self.comm.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [mnnvl.py 第 869 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L869)

<a id="read-baad1ffc5e3871"></a> `self.comm.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [mnnvl.py 第 872 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L872)

<a id="read-5b5ce9e63a2604"></a> `self.runtime.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [buffer.py 第 899 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/nixl_ep/buffer.py#L899)

<a id="read-e109b4902231dd"></a> `streams.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `torch.cuda.get_stream_from_external(stream)`。 [green_ctx.py 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/green_ctx.py#L121)

<a id="read-da74a2965b8b49"></a> `threads`。此处 `threads` 的定义为 `128`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 443 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L443)

<a id="read-ffe6f404d55f44"></a> `threads`。此处 `threads` 的定义为 `128`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 455 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L455)

<a id="read-ff8b7dd46edb02"></a> `threads`。此处 `threads` 的定义为 `256`。常数只在当前模板、文件和编译条件中有效。 [tuning.rst 第 598 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/tuning.rst#L598)

<a id="read-a0f0dc9abd4758"></a> `threads`。此处 `threads` 的定义为 `256`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 449 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L449)

<a id="read-0cc729867fd790"></a> `threads_per_block`。此处 `threads_per_block` 的定义为 `256`。常数只在当前模板、文件和编译条件中有效。 [test_overview.rst 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/test_overview.rst#L55)

<a id="read-1b7d64f4c08dc0"></a> `threads_per_block`。此处 `threads_per_block` 的定义为 `256`。常数只在当前模板、文件和编译条件中有效。 [ceil_div.rst 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/ceil_div.rst#L65)

<a id="read-87af5d068a5876"></a> `threads_per_block`。此处 `threads_per_block` 的定义为 `256`。常数只在当前模板、文件和编译条件中有效。 [runtime.rst 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime.rst#L58)

<a id="read-18eecf7e6bff76"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `ptr, ptr + n, thrust::placeholders::_1 == ref_val`。 [memory.cu 第 195 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L195)

<a id="read-4e1c1d4c5a3993"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `ptr_and_sz.first, ptr_and_sz.first + n, thrust::placeholders::_1 == ref_val`。 [memory.cu 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L176)

<a id="read-5359abf87b6311"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `ptr_and_sz.first, ptr_and_sz.first + n, thrust::placeholders::_1 == ref_val`。 [memory.cu 第 264 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L264)

<a id="read-bd08d03b50753c"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `v.begin() + 0, v.begin() + 0, ::cuda::std::identity{}`。 [logical.cu 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L20)

<a id="read-a2dd1c5e3b06cd"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `v.begin() + 0, v.begin() + 1, ::cuda::std::identity{}`。 [logical.cu 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L21)

<a id="read-b98fc61138182a"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `v.begin() + 0, v.begin() + 2, ::cuda::std::identity{}`。 [logical.cu 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L22)

<a id="read-3c5d13aa008e9a"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `v.begin() + 1, v.begin() + 2, ::cuda::std::identity{}`。 [logical.cu 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L23)

<a id="read-cba4aa0b93e6cd"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `v.begin(), v.end(), ::cuda::std::identity{}`。 [logical.cu 第 14 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L14)

<a id="read-0b812ccffc4c92"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `v.begin(), v.end(), ::cuda::std::identity{}`。 [logical.cu 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L18)

<a id="read-78e8903373c07b"></a> `thrust::all_of`。要求范围内全部元素满足谓词。实际传入 `vec.begin() + 20, vec.end(), _1 == 13`。 [uninitialized_vector.cu 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/uninitialized_vector.cu#L70)

<a id="read-662b8f2595c7a3"></a> `thrust::any_of`。检查是否至少有一项满足谓词。实际传入 `A.begin(), A.end(), l`。 [transform_iterator.cu 第 13 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_iterator.cu#L13)

<a id="read-a6c4877b716ada"></a> `thrust::any_of`。检查是否至少有一项满足谓词。实际传入 `B.begin(), B.end(), l`。 [transform_iterator.cu 第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_iterator.cu#L16)

<a id="read-03ea97ac6c3cea"></a> `thrust::any_of`。检查是否至少有一项满足谓词。实际传入 `v.begin() + 0, v.begin() + 0, ::cuda::std::identity{}`。 [logical.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L75)

<a id="read-36c6f584a938c4"></a> `thrust::any_of`。检查是否至少有一项满足谓词。实际传入 `v.begin() + 0, v.begin() + 1, ::cuda::std::identity{}`。 [logical.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L76)

<a id="read-c6250e15d16aa6"></a> `thrust::any_of`。检查是否至少有一项满足谓词。实际传入 `v.begin() + 0, v.begin() + 2, ::cuda::std::identity{}`。 [logical.cu 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L77)

<a id="read-14ab9639d3046a"></a> `thrust::any_of`。检查是否至少有一项满足谓词。实际传入 `v.begin() + 1, v.begin() + 2, ::cuda::std::identity{}`。 [logical.cu 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L78)

<a id="read-17e8ead6931a9c"></a> `thrust::any_of`。检查是否至少有一项满足谓词。实际传入 `v.begin(), v.end(), ::cuda::std::identity{}`。 [logical.cu 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L69)

<a id="read-3676a126ab92dc"></a> `thrust::any_of`。检查是否至少有一项满足谓词。实际传入 `v.begin(), v.end(), ::cuda::std::identity{}`。 [logical.cu 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L73)

<a id="read-f49da60a24cd32"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `(x * x) * (y - y), (x + x) * (y - y)`。模板选择 `double`。 [ccosh.h 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L183)

<a id="read-a1abb1b6618207"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `(x * x) * ::cuda::std::cos(y), x * ::cuda::std::sin(y)`。模板选择 `double`。 [ccosh.h 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L169)

<a id="read-e26cdcf10929d6"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `-z.imag(), z.real()`。模板选择 `double`。 [ccosh.h 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L189)

<a id="read-0cd23f274e0b76"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `1.0, 0.0`。模板选择 `T0`。 [catch2_test_complex.cu 第 316 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L316)

<a id="read-1fd5b79d85b5af"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `1.0, 2.0`。模板选择 `T0`。 [catch2_test_complex.cu 第 314 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L314)

<a id="read-e345bc74b258e7"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `1.0, 2.0`。模板选择 `T0`。 [catch2_test_complex.cu 第 318 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L318)

<a id="read-83c28e1ce3e1fe"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `1.0, 2.0`。模板选择 `T0`。 [catch2_test_complex.cu 第 319 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L319)

<a id="read-292e172bff78d7"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `1.0, 2.0`。模板选择 `T0`。 [catch2_test_complex.cu 第 321 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L321)

<a id="read-ae39c905a8bf2a"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `1.0, 2.0`。模板选择 `T0`。 [catch2_test_complex.cu 第 322 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L322)

<a id="read-931b38be8decfe"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `1.0, T0()`。模板选择 `T0`。 [catch2_test_complex.cu 第 315 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L315)

<a id="read-b046c412bc1dcf"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `::cuda::std::cosh(x) * ::cuda::std::cos(y), ::cuda::std::sinh(x) * ::cuda::std::sin(y)`。模板选择 `double`。 [ccosh.h 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L86)

<a id="read-1851cb46259e2f"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `::cuda::std::cosh(x), x * y`。模板选择 `double`。 [ccosh.h 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L82)

<a id="read-e34bcedebcd063"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `::cuda::std::fabs(x), y`。模板选择 `double`。 [ccosh.h 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L100)

<a id="read-741a3193928c97"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, T()`。模板选择 `T`。 [catch2_test_complex.cu 第 290 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L290)

<a id="read-0cb7ffa9544363"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, T()`。模板选择 `T`。 [catch2_test_complex.cu 第 291 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L291)

<a id="read-d2473e9ccc1bbb"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, T()`。模板选择 `T`。 [catch2_test_complex.cu 第 297 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L297)

<a id="read-76d77ab44c56de"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, T()`。模板选择 `T`。 [catch2_test_complex.cu 第 298 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L298)

<a id="read-3f0ef260be67a0"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, b`。模板选择 `T`。 [catch2_test_complex.cu 第 289 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L289)

<a id="read-25a63f168057bb"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, b`。模板选择 `T`。 [catch2_test_complex.cu 第 293 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L293)

<a id="read-13c93a93a38838"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, b`。模板选择 `T`。 [catch2_test_complex.cu 第 294 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L294)

<a id="read-55239e7f181bae"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, b`。模板选择 `T`。 [catch2_test_complex.cu 第 296 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L296)

<a id="read-0a466d92b0ff66"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, b`。模板选择 `T`。 [catch2_test_complex.cu 第 300 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L300)

<a id="read-36da4692697781"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, b`。模板选择 `T`。 [catch2_test_complex.cu 第 301 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L301)

<a id="read-492cccdf8193a3"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, b`。模板选择 `T`。 [catch2_test_complex.cu 第 303 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L303)

<a id="read-976b4c5c7b4efa"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `a, b`。模板选择 `T`。 [catch2_test_complex.cu 第 304 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L304)

<a id="read-932a30e2e657e2"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `device_vec[0]`。模板选择 `T`。 [catch2_test_complex.cu 第 671 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L671)

<a id="read-71b3e0490a8ae7"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `device_vec[0]`。模板选择 `T`。 [catch2_test_complex.cu 第 672 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L672)

<a id="read-dc13ed9b352a20"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `device_vec[1]`。模板选择 `T`。 [catch2_test_complex.cu 第 673 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L673)

<a id="read-afe266092b5179"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `device_vec[1]`。模板选择 `T`。 [catch2_test_complex.cu 第 674 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L674)

<a id="read-85805838d3bb53"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `device_vec[2]`。模板选择 `T`。 [catch2_test_complex.cu 第 675 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L675)

<a id="read-28fbb5fbc95afc"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `device_vec[2]`。模板选择 `T`。 [catch2_test_complex.cu 第 676 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L676)

<a id="read-5599f93c9c303f"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `h * ::cuda::std::cos(y), ::cuda::std::copysign(h, x) * ::cuda::std::sin(y)`。模板选择 `double`。 [ccosh.h 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L95)

<a id="read-37a95b16b0dfa3"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `h * h * ::cuda::std::cos(y), h * ::cuda::std::sin(y)`。模板选择 `double`。 [ccosh.h 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L108)

<a id="read-850e159bfbb052"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `real_T1, imag_T1`。模板选择 `T1`。 [catch2_test_complex.cu 第 207 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L207)

<a id="read-67c8b3c9176514"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `x * x, ::cuda::std::copysign(0.0, (x + x) * y)`。模板选择 `double`。 [ccosh.h 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L138)

<a id="read-a940ddb38f50ed"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `x * x, ::cuda::std::copysign(0.0, x) * y`。模板选择 `double`。 [ccosh.h 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L136)

<a id="read-9b5d8e68346faa"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `x * x, x * (y - y)`。模板选择 `double`。 [ccosh.h 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L167)

<a id="read-72f1baf08220e4"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `y - y, ::cuda::std::copysign(0.0, x * (y - y))`。模板选择 `double`。 [ccosh.h 第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L123)

<a id="read-cbbcdfbb9da7c1"></a> `thrust::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `y - y, x * (y - y)`。模板选择 `double`。 [ccosh.h 第 151 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L151)

<a id="read-d3f47cd80ea4e3"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `counting_it, counting_it + num_items, keys_in_out.begin()`。 [catch2_test_device_merge_sort.cu 第 451 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L451)

<a id="read-af5b15c715d03d"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `exec, keys2, keys2 + N, keys1`。 [stable_radix_sort.h 第 322 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/stable_radix_sort.h#L322)

<a id="read-73382bcfcb3993"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `exec, vals2, vals2 + N, vals1`。 [stable_radix_sort.h 第 326 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/stable_radix_sort.h#L326)

<a id="read-33e17407732f1e"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `in_it, in_it + bounded_valid_items, d_in.begin() + i`。 [catch2_test_warp_scan_partial_invalid.cu 第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L171)

<a id="read-6713efea101627"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `in_it, in_it + bounded_valid_items, d_in.begin() + i`。 [catch2_test_warp_scan_partial_invalid.cu 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L224)

<a id="read-0e1970ee28d9c9"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `in_it, in_it + bounded_valid_items, d_in.begin() + i`。 [catch2_test_warp_scan_partial_invalid.cu 第 287 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L287)

<a id="read-a70ecc825496e9"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `in_it, in_it + bounded_valid_items, d_in.begin() + i`。 [catch2_test_warp_scan_partial_invalid.cu 第 333 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L333)

<a id="read-05e2a299ef2b94"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `in_it, in_it + bounded_valid_items, d_in.begin() + i`。 [catch2_test_warp_scan_partial_invalid.cu 第 386 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L386)

<a id="read-f61bebf521cef4"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `in_it, in_it + bounded_valid_items, d_in.begin() + i`。 [catch2_test_warp_scan_partial_invalid.cu 第 447 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L447)

<a id="read-8518912279b8e2"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `policy(alloc, launch), begin, end, a.begin()`。 [zip_transform.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/zip_transform.cu#L45)

<a id="read-8991693888f401"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `policy(alloc, launch), input.cbegin(), input.cend(), output.begin()`。 [basic.cu 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/basic.cu#L26)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
