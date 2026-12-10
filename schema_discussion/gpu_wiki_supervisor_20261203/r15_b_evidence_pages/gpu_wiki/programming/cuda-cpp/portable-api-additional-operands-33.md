# PORTABLE · 算法实参和分发对象（33）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-af967df91f1837e"></a> `exclusive_scan`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `select_system(system1, system2), first, last, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/scan.inl#L334)

<a id="operand-72342c8210c7848"></a> `exclusive_scan`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `select_system(system1, system2), first, last, result, init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/scan.inl#L349)

<a id="operand-5bdf6e1deba3dfb"></a> `exclusive_scan`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `select_system(system1, system2), first, last, result, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/scan.inl#L365)

<a id="operand-c7aa2caa7884fd1"></a> `exclusive_scan`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `policy, first, last, result, init, ::cuda::std::plus<>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L302)

<a id="operand-16c5a5ef0b7f29a"></a> `exclusive_scan`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `policy, first, last, result, init_type{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L310)

<a id="operand-aaff6a1f2d5565f"></a> `expand`。以当前初始值和运算归约输入范围。实参 `first1, last1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L26)

<a id="operand-491f64e9ec6c579"></a> `expand`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `first1, last1, output_offsets.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L30)

<a id="operand-d0f3bd79b0a7493"></a> `expand`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L35)

<a id="operand-8c89ca129a716de"></a> `expand`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L35)

<a id="operand-c11c3b063344799"></a> `expand`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L36)

<a id="operand-ce494f183d07743"></a> `expand`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `input_size`。 模板 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L36)

<a id="operand-41d042d6c349ead"></a> `expand`。做包含当前位置元素的前缀扫描。实参 `output_indices.begin(), output_indices.end(), output_indices.begin(), cuda::maximum<difference_type>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L42)

<a id="operand-f993773778f6131"></a> `expand`。按索引从源范围收集并依次写出。实参 `output_indices.begin(), output_indices.end(), first2, output`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L46)

<a id="operand-768c958d14c01ca"></a> `expectedProxyResponseEnqueue`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ex, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L96)

<a id="operand-f2f066e7d51de86"></a> `extents_as`。计算与给定值相等的元素数。实参 `block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/warp_level.h#L54)

<a id="operand-40cd4172275457d"></a> `factorize`。在断言启用情况下检查传入布尔条件。实参 `events.size() >= 2, "invalid value"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/internal/event_types.cuh#L73)

<a id="operand-ce16b661a4f34c4"></a> `factorize`。在断言启用情况下检查传入布尔条件。实参 `dynamic_cast<const graph_event_impl*>(e.operator->()), "invalid event type"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/internal/event_types.cuh#L78)

<a id="operand-d64b460029c493e"></a> `factorize`。在断言启用情况下检查传入布尔条件。实参 `bctx_stage >= ge->stage, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/internal/event_types.cuh#L98)

<a id="operand-9cbeced7ee35777"></a> `factorize`。在断言启用情况下检查传入布尔条件。实参 `bctx_graph == ge->g, "inconsistent graphs events (different graphs)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/internal/event_types.cuh#L105)

<a id="operand-94e8bf07e826004"></a> `factorize`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphAddEmptyNode(&n, bctx_graph, nodes.data(), nodes.size())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/internal/event_types.cuh#L122)

<a id="operand-98a1bd7c01176de"></a> `fake_buffer_cls._FakeBuffer.low_latency_dispatch`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[max_tokens // num_experts] * num_experts, device=x.device`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nixl_ep/test_fleet_mock.py#L76)

<a id="operand-6b4af9d8c1d9f7f"></a> `fetch_add`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L51)

<a id="operand-e844534eee12b92"></a> `fetch_and`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L67)

<a id="operand-deb84d700bbc87c"></a> `fetch_max`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L99)

<a id="operand-1f49acc8c193539"></a> `fetch_min`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L91)

<a id="operand-8989df26c99ff2e"></a> `fetch_or`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L75)

<a id="operand-90443fb2407751c"></a> `fetch_sub`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L59)

<a id="operand-14674197c56d6fa"></a> `fetch_xor`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L83)

<a id="operand-ec868f7e5a9eafc"></a> `fib`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `policy.with_stream(launch.get_stream().get_stream()), input.cbegin(), input.cend(), output.begin(), op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/transform/fib.cu#L70)

<a id="operand-140c8da3b1ea028"></a> `fib`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `policy(alloc, launch), input.cbegin(), input.cend(), output.begin(), op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/fib.cu#L57)

<a id="operand-d2a7e73cb5f730f"></a> `fill`。用给定值填充整个目标范围。实参 `select_system(system), first, last, value`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/fill.inl#L69)

<a id="operand-a744f01b72c3dbd"></a> `find`。在范围中查找首个匹配元素。实参 `select_system(system), first, last, value`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/find.inl#L83)

<a id="operand-8b58438d98a548e"></a> `find_if`。用给定值填充整个目标范围。实参 `dinput.begin(), dinput.begin() + mismatch_point, 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/find_if/base.cu#L22)

<a id="operand-a66b53217fc35da"></a> `find_if`。用给定值填充整个目标范围。实参 `dinput.begin() + mismatch_point, dinput.end(), val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/find_if/base.cu#L23)

<a id="operand-199cd61b2732890"></a> `find_if`。用给定值填充整个目标范围。实参 `dinput.begin(), dinput.begin() + mismatch_point, T{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/find_if/basic.cu#L21)

<a id="operand-5b1c7d11c600c97"></a> `find_if`。用给定值填充整个目标范围。实参 `dinput.begin() + mismatch_point, dinput.end(), val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/find_if/basic.cu#L22)

<a id="operand-bc6a10dd82ee06c"></a> `for_each`。把给定操作应用到范围内每个输入。实参 `thrust::device, first, last, f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/minimal_custom_backend.cu#L36)

<a id="operand-6f3be1e0ffed12a"></a> `for_each`。把给定操作应用到范围内每个输入。实参 `select_system(system), first, last, f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/for_each.inl#L58)

<a id="operand-d87dfa1a1561a2b"></a> `frexp_exp`。计算自然指数。实参 `x - kln2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cexp.h#L71)

<a id="operand-a2d4bac3f8975af"></a> `friend ::cuda::std::common_type_t<_Tp, _Lhs> operator/`。在断言启用情况下检查传入布尔条件。实参 `__dividend >= 0, "dividend must be non-negative"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/fast_modulo_division.h#L112)

<a id="operand-fdafa6bc0596010"></a> `friend ::cuda::std::common_type_t<_Tp, _Lhs> operator/`。在断言启用情况下检查传入布尔条件。实参 `__quotient == static_cast<__common_t>(__dividend / __div), "wrong __quotient"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/fast_modulo_division.h#L139)

<a id="operand-750053661eaeee9"></a> `fused_dit_layernorm_run`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `input`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/norm.cu#L283)

<a id="operand-285166dfda76025"></a> `fused_qk_rmsnorm_rope_run`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `q_out`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/norm.cu#L332)

<a id="operand-29337b9e559854f"></a> `fused_qk_rmsnorm_rope_run`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `k_out`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/norm.cu#L334)

<a id="operand-cf36897e1f88562"></a> `fused_qk_rmsnorm_rope_run`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `v_out`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/norm.cu#L336)

<a id="operand-775b9df828c36a1"></a> `fused_rmsnorm_with_scale`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1], dtype=torch.float32`。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/normalization.py#L10)

<a id="operand-ec2170b7a58b999"></a> `gather`。按索引从源范围收集并依次写出。实参 `select_system(system1, system2, system3), map_first, map_last, input_first, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/gather.inl#L114)

<a id="operand-c826a6f75018ebe"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算倒平方根。实参 `sum_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L314)

<a id="operand-6d5139204984055"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算倒平方根。实参 `sum_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L327)

<a id="operand-bf877cc9b28d371"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `beta_x_pre, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L347)

<a id="operand-5c5e29426cfb207"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L363)

<a id="operand-c5f95445b52aff0"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `-r_b_pre, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L366)

<a id="operand-a2d43954666aa13"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `r_g_value_pre, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L368)

<a id="operand-b4980bd7baaf4d7"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `beta_x_val, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L457)

<a id="operand-7f4581ca653b0eb"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L472)

<a id="operand-228fc418f8a1ed8"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `-r_b_val, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L474)

<a id="operand-6602b428af4cd5c"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `r_g_value_v, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L476)

<a id="operand-aea6e8066bf51e6"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算倒平方根。实参 `sum_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L503)

<a id="operand-4293c236115f722"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算倒平方根。实参 `sum_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L505)

<a id="operand-8ebeeedd1163315"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `beta_x_val, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L516)

<a id="operand-57f5ac65bafbf4d"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L529)

<a id="operand-93a6b6553be2e33"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `-r_b_val, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L531)

<a id="operand-051f657226dccbb"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。计算自然指数。实参 `r_g_value_v, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L533)

<a id="operand-4acbe37d4e34e2b"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[0, i], r_h[0, i + 1]), src_b=(r_k[i], r_k[i + 1]), src_c=(sa, sa2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L553)

<a id="operand-0629ad1f40e3426"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[1, i], r_h[1, i + 1]), src_b=(r_k[i], r_k[i + 1]), src_c=(sb, sb2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L558)

<a id="operand-570184d9bf5b004"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[2, i], r_h[2, i + 1]), src_b=(r_k[i], r_k[i + 1]), src_c=(sc, sc2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L563)

<a id="operand-0a98480789d8dbe"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[3, i], r_h[3, i + 1]), src_b=(r_k[i], r_k[i + 1]), src_c=(sd, sd2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L568)

<a id="operand-c743c168ad13274"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_k[i], r_k[i + 1]), src_b=(vna, vna), src_c=(r_h[0, i], r_h[0, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L624)

<a id="operand-3f466098489f9c7"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_k[i], r_k[i + 1]), src_b=(vnb, vnb), src_c=(r_h[1, i], r_h[1, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L629)

<a id="operand-506cacfc5d049b7"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_k[i], r_k[i + 1]), src_b=(vnc, vnc), src_c=(r_h[2, i], r_h[2, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L634)

<a id="operand-e5f3d0aa3f1d9cd"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_k[i], r_k[i + 1]), src_b=(vnd, vnd), src_c=(r_h[3, i], r_h[3, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L639)

<a id="operand-557e82593905876"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[0, i], r_h[0, i + 1]), src_b=(r_q[i], r_q[i + 1]), src_c=(oa, oa2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L659)

<a id="operand-aa4f264229a2413"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[1, i], r_h[1, i + 1]), src_b=(r_q[i], r_q[i + 1]), src_c=(ob, ob2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L664)

<a id="operand-9e02f2e19c418f1"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[2, i], r_h[2, i + 1]), src_b=(r_q[i], r_q[i + 1]), src_c=(oc, oc2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L669)

<a id="operand-e29213cbde65c5c"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[3, i], r_h[3, i + 1]), src_b=(r_q[i], r_q[i + 1]), src_c=(od, od2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L674)

<a id="operand-c5406ab6bbd23e4"></a> `gdn_decode_kernel_big_batch_nontranspose`。计算自然指数。实参 `beta_x, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L374)

<a id="operand-b525574123847a9"></a> `gdn_decode_kernel_big_batch_nontranspose`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L382)

<a id="operand-4a52a878e3aba3f"></a> `gdn_decode_kernel_big_batch_nontranspose`。计算自然指数。实参 `-r_b, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L383)

<a id="operand-36110178baaf537"></a> `gdn_decode_kernel_big_batch_nontranspose`。计算自然指数。实参 `r_g_value, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L384)

<a id="operand-91ed07c8f3a7291"></a> `gdn_decode_kernel_big_batch_nontranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_g, 0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L386)

<a id="operand-d1c700eac7aa71a"></a> `gdn_decode_kernel_big_batch_nontranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_beta, 0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L387)

<a id="operand-a308d33b29eebfa"></a> `gdn_decode_kernel_big_batch_nontranspose`。计算倒平方根。实参 `local_sum_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L429)

<a id="operand-438bc3fc2f23b15"></a> `gdn_decode_kernel_big_batch_nontranspose`。计算倒平方根。实参 `local_sum_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L430)

<a id="operand-3573dba23179dd7"></a> `gdn_decode_kernel_big_batch_nontranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `v_new, v_local`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L478)

<a id="operand-1e0e561a97fc534"></a> `gdn_decode_kernel_big_batch_pretranspose`。计算自然指数。实参 `beta_x, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L536)

<a id="operand-1f47e05c66ff4f4"></a> `gdn_decode_kernel_big_batch_pretranspose`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L546)

<a id="operand-0c39587f5fc820a"></a> `gdn_decode_kernel_big_batch_pretranspose`。计算自然指数。实参 `-r_b, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L549)

<a id="operand-14b2b814e9869c8"></a> `gdn_decode_kernel_big_batch_pretranspose`。计算自然指数。实参 `r_g_value, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L552)

<a id="operand-4551107fb7dd884"></a> `gdn_decode_kernel_big_batch_pretranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_g, 0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L554)

<a id="operand-3f6a8c7d3ce35c5"></a> `gdn_decode_kernel_big_batch_pretranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_beta, 0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L555)

<a id="operand-c7f6331341f2b6a"></a> `gdn_decode_kernel_big_batch_pretranspose`。计算倒平方根。实参 `sum_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L573)

<a id="operand-2912e73e570bfbc"></a> `gdn_decode_kernel_big_batch_pretranspose`。计算倒平方根。实参 `sum_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L574)

<a id="operand-e149a8c5c9ab5e6"></a> `gdn_decode_kernel_small_batch_nontranspose`。计算自然指数。实参 `beta_x, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L144)

<a id="operand-6347b88164e6c18"></a> `gdn_decode_kernel_small_batch_nontranspose`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L152)

<a id="operand-c9ba698710cf883"></a> `gdn_decode_kernel_small_batch_nontranspose`。计算自然指数。实参 `-r_b, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L153)

<a id="operand-807b7537c98973d"></a> `gdn_decode_kernel_small_batch_nontranspose`。计算自然指数。实参 `r_g_value, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L154)

<a id="operand-c61351e4682f929"></a> `gdn_decode_kernel_small_batch_nontranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_g, 0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L156)

<a id="operand-a47918f4b509284"></a> `gdn_decode_kernel_small_batch_nontranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_beta, 0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L157)

<a id="operand-ef9afce0d248ce5"></a> `gdn_decode_kernel_small_batch_nontranspose`。计算倒平方根。实参 `local_sum_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L199)

<a id="operand-5444f3df7f6dfb0"></a> `gdn_decode_kernel_small_batch_nontranspose`。计算倒平方根。实参 `local_sum_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L200)

<a id="operand-cfb4a9147317c9b"></a> `gdn_decode_kernel_small_batch_nontranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `v_new, v_local`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L253)

<a id="operand-b655e573894091f"></a> `gdn_decode_kernel_small_batch_pretranspose`。计算自然指数。实参 `beta_x, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L224)

<a id="operand-2842b4f6f4d5573"></a> `gdn_decode_kernel_small_batch_pretranspose`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L234)

<a id="operand-ae3f7cbb0667c09"></a> `gdn_decode_kernel_small_batch_pretranspose`。计算自然指数。实参 `-r_b, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L237)

<a id="operand-f5bf7e3f1e927bc"></a> `gdn_decode_kernel_small_batch_pretranspose`。计算自然指数。实参 `r_g_value, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L240)

<a id="operand-ce3dafa0d2cd126"></a> `gdn_decode_kernel_small_batch_pretranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_g, 0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L242)

<a id="operand-2a4a5159d1e7fba"></a> `gdn_decode_kernel_small_batch_pretranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_beta, 0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L243)

<a id="operand-6ebdaa144e604ba"></a> `gdn_decode_kernel_small_batch_pretranspose`。计算倒平方根。实参 `sum_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L261)

<a id="operand-9ef1f5ed4456d42"></a> `gdn_decode_kernel_small_batch_pretranspose`。计算倒平方根。实参 `sum_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L262)

<a id="operand-667dbb6f00c8fac"></a> `gdn_verify_kernel_mtp`。计算倒平方根。实参 `sum_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L396)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
