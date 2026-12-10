# PORTABLE primitives · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## 91_fp4_gemv · `::run_fp4_gemv_device`

<a id="gate-daa4262c12a2a55b"></a> `kVectorSize` 必须等于 `ThreadShape::kM`。 [cutlass@e8ecfad7 第 823 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L823)

## 91_fp4_gemv · `TestbedGemvFp4SFDBase`

<a id="gate-88b0f5c816b63de1"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L160)

<a id="gate-f16e66339c13374d"></a> `ElementCompute`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L174)

<a id="gate-a6ce290784ce8208"></a> `LayoutA`、`cutlass::layout::RowMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L154)

<a id="gate-542617ce72a1c1ea"></a> `LayoutC`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L163)

<a id="gate-6f635e2e63d0b856"></a> `LayoutD`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L166)

<a id="gate-a6889c2e1df0eccf"></a> `LayoutSFD`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 169 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L169)

<a id="gate-6e4b78b85ce21897"></a> `cutlass::sizeof_bits<ElementSFA>::value` 必须等于 `8`。 [cutlass@e8ecfad7 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L155)

<a id="gate-293ed81139554187"></a> `cutlass::sizeof_bits<ElementSFB>::value` 必须等于 `8`。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L161)

<a id="gate-8d27df3df4d23037"></a> `kVectorSize` 必须等于 `16`。 [cutlass@e8ecfad7 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L177)

## CustomTestAccessors · `checked_accessor`

<a id="gate-c64477eb59d70fc8"></a> 当 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H` 生效时，`const checked_accessor<int>&`、`checked_accessor<const int>` 必须不满足“可转换到后者”。 [cccl@87686768 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L148)

## RoutingKernel · `::routingIndicesCoopKernel`

<a id="gate-8362f7029c01012b"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))` 生效时，`MaxExpandedIdxPerThread` 可被 `IterStride` 整除。 [flashinfer@0cb2bc9b 第 1000 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L1000)

<a id="gate-d8ea4413e91f8842"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))` 生效时，`MaxNumExperts` 最大为 `1024`。 [flashinfer@0cb2bc9b 第 964 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L964)

## RoutingKernel · `::routingIndicesHistogramKernel`

<a id="gate-5793326b6de81c19"></a> `MaxNumExperts` 可被 `NumThreadsBlock` 整除。 [flashinfer@0cb2bc9b 第 544 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L544)

## RoutingKernel · `::routingIndicesOffsetsKernel`

<a id="gate-c461e24ef4cc9454"></a> 当 `条件分支 (tileIdx < numTiles - 1)，前项的 else 分支` 生效时，`MaxExpandedIdxPerThread` 可被 `IterStride` 整除。 [flashinfer@0cb2bc9b 第 808 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L808)

<a id="gate-84bc0b3cca807dcc"></a> `MaxNumExperts` 可被 `NumThreadsBlock` 整除。 [flashinfer@0cb2bc9b 第 646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L646)

## RoutingKernel · `::routingPermutation`

<a id="gate-1912fd131feebbf3"></a> 以下任选一项：（`MaxNumExperts` 最大为 `NumThreads`）；（`MaxNumExperts` 可被 `NumThreads` 整除）。 [flashinfer@0cb2bc9b 第 274 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L274)

## RoutingKernelTopK · `::reduceTopK`

<a id="gate-4cdcb5b28636b4d3"></a> `K` 必须小于 `WarpSize`。 [flashinfer@0cb2bc9b 第 276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernelTopK.cuh#L276)

<a id="gate-020f0e1098ce9eca"></a> `K` 最大为 `WarpSize`。 [flashinfer@0cb2bc9b 第 296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernelTopK.cuh#L296)

<a id="gate-6aa7a9a8e6f93094"></a> `K` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernelTopK.cuh#L275)

<a id="gate-af291fa6e028a285"></a> `K` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernelTopK.cuh#L295)

<a id="gate-10dee1cb9e7bfe6b"></a> `N` 最大为 `64`。 [flashinfer@0cb2bc9b 第 298 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernelTopK.cuh#L298)

<a id="gate-23cf383ae4526349"></a> `N` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 297 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernelTopK.cuh#L297)

## RoutingKernelTopK · `Sort`

<a id="gate-1bb87258b53f2f5a"></a> 同时满足：（`N` 必须大于 `0`）；（`N` 最大为 `64`）。 [flashinfer@0cb2bc9b 第 200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernelTopK.cuh#L200)

## RoutingKernelTopK · `TopKRedType`

<a id="gate-09067ace915ff072"></a> 以下任选一项：（`TypeExpW`、`float` 必须满足“类型相同”）；（`TypeExpW`、`half` 必须满足“类型相同”）；（`TypeExpW`、`__nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 42 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernelTopK.cuh#L42)

## __CUDA_ARCH_LIST__ · `::test_cuda_arch_list`

<a id="gate-085d454b18f194b2"></a> `sizeof...(Vs)` 必须等于 `sizeof...(Refs)`。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvrtcc/test/predefined_macros/__CUDA_ARCH_LIST__.cu#L20)

## abi.pass · `::test_abi`

<a id="gate-b1b991436282f951"></a> `alignof(cuda::complex<T>)` 必须等于 `(alignof(T) * 2)`。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex/abi.pass.cpp#L21)

<a id="gate-da2b559f1219f484"></a> `cuda::complex<T> 的字节数` 必须等于 `(T 的字节数 * 2)`。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex/abi.pass.cpp#L20)

## access · `access`

<a id="gate-2187c06bb7f10f0e"></a> `decltype(cuda::std::declval<Buffer&>().data())`、`typename Buffer::pointer` 必须满足“类型相同”。 [cccl@87686768 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/access.cu#L63)

<a id="gate-035f8525c0aa30b1"></a> `decltype(cuda::std::declval<Buffer&>().get_unsynchronized(1ull))`、`typename Buffer::reference` 必须满足“类型相同”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/access.cu#L42)

<a id="gate-195da233e44cfdb3"></a> `decltype(cuda::std::declval<const Buffer&>().data())`、`typename Buffer::const_pointer` 必须满足“类型相同”。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/access.cu#L64)

<a id="gate-a46223658b731c55"></a> `decltype(cuda::std::declval<const Buffer&>().get_unsynchronized(1ull))`、`typename Buffer::const_reference` 必须满足“类型相同”。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/access.cu#L44)

## access_property.pass · `access_property.pass`

<a id="gate-bce4589f6cb2a8b9"></a> `alignof(cuda::access_property)` 必须等于 `8`。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L55)

<a id="gate-fffb83aedf2e1cff"></a> `alignof(cuda::access_property::global)` 必须等于 `1`。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L51)

<a id="gate-d5b9f77c0fae7cc0"></a> `alignof(cuda::access_property::normal)` 必须等于 `1`。 [cccl@87686768 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L53)

<a id="gate-7c3a9ba6e03d759e"></a> `alignof(cuda::access_property::persisting)` 必须等于 `1`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L52)

<a id="gate-a9a5c16f557426ce"></a> `alignof(cuda::access_property::shared)` 必须等于 `1`。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L50)

<a id="gate-6d3958bb9f771f8a"></a> `alignof(cuda::access_property::streaming)` 必须等于 `1`。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L54)

<a id="gate-80f132b6d6b965c6"></a> `cuda::access_property 的字节数` 必须等于 `8`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L48)

<a id="gate-27af0881cfce60cb"></a> `cuda::access_property::global 的字节数` 必须等于 `1`。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L44)

<a id="gate-fcb4e169aee1cb3d"></a> `cuda::access_property::normal 的字节数` 必须等于 `1`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L46)

<a id="gate-fe386572b3b459d1"></a> `cuda::access_property::persisting 的字节数` 必须等于 `1`。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L45)

<a id="gate-074a9ddfb7249ee9"></a> `cuda::access_property::shared 的字节数` 必须等于 `1`。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L43)

<a id="gate-6d816ca23b413ead"></a> `cuda::access_property::streaming 的字节数` 必须等于 `1`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp#L47)

## add_overflow.pass · `::test_type`

<a id="gate-6b2b0f16b9288993"></a> `decltype(cuda::add_overflow<Result>(Lhs{}`、`Rhs{})), cuda::overflow_result<Result>` 必须满足“类型相同”。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/add_overflow.pass.cpp#L51)

<a id="gate-7d16ab743cbd5774"></a> `decltype(cuda::add_overflow<Result>(cuda::std::declval<Result&>()`、`Lhs{}, Rhs{})), bool` 必须满足“类型相同”。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/add_overflow.pass.cpp#L54)

## air_top_p · `::vectorizedProcess`

<a id="gate-4a24b8cb71471fc9"></a> 当 `条件分支 (sizeof(T) >= sizeof(WideT))，前项的 else 分支` 生效时，`WideT 的字节数 % T 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L202)

## aligned_size_t.pass · `::test`

<a id="gate-e9d7a1ad3ac87b35"></a> `aligned_t::align` 必须等于 `1`。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/aligned_size_t.pass.cpp#L26)

## aligned_size_t.pass · `aligned_size_t.pass`

<a id="gate-2fb7a35d0b3df52b"></a> `cuda::aligned_size_t<32>{1024}.value` 必须等于 `1024`。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/aligned_size_t.pass.cpp#L36)

## alignment · `::is_byte_aligned`

<a id="gate-7d2db85bc4406f3e"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@e8ecfad7 第 47 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/alignment.hpp#L47)

## annotated_ptr.pass · `annotated_ptr.pass`

<a id="gate-391dc503d8d806f1"></a> `alignof(cuda::annotated_ptr<int, cuda::access_property::global>)` 必须等于 `alignof(int*)`。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L37)

<a id="gate-b9d1e966b3d07626"></a> `alignof(cuda::annotated_ptr<int, cuda::access_property::normal>)` 必须等于 `alignof(int*)`。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L41)

<a id="gate-628f5da55d38c177"></a> `alignof(cuda::annotated_ptr<int, cuda::access_property::persisting>)` 必须等于 `alignof(int*)`。 [cccl@87686768 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L39)

<a id="gate-65eec54fb7da66cd"></a> `alignof(cuda::annotated_ptr<int, cuda::access_property::shared>)` 必须等于 `alignof(int*)`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L49)

<a id="gate-32bcf3d018871dbb"></a> `alignof(cuda::annotated_ptr<int, cuda::access_property::streaming>)` 必须等于 `alignof(int*)`。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L43)

<a id="gate-e12eba6c2e7fd202"></a> `alignof(cuda::annotated_ptr<int, cuda::access_property>)` 必须等于 `alignof(int*)`。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L45)

<a id="gate-e5efeb5185c2d8db"></a> `cuda::annotated_ptr<char, cuda::access_property::global> 的字节数` 必须等于 `uintptr_t 的字节数`。 [cccl@87686768 第 15 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L15)

<a id="gate-794ab2f9f383eb75"></a> `cuda::annotated_ptr<char, cuda::access_property::shared> 的字节数` 必须等于 `uintptr_t 的字节数`。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L32)

<a id="gate-8248b625ff3e2326"></a> `cuda::annotated_ptr<int, cuda::access_property::global> 的字节数` 必须等于 `uintptr_t 的字节数`。 [cccl@87686768 第 13 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L13)

<a id="gate-b5b09d530ee046fd"></a> `cuda::annotated_ptr<int, cuda::access_property::shared> 的字节数` 必须等于 `uintptr_t 的字节数`。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L30)

<a id="gate-3604a50b2cfba8d1"></a> `cuda::annotated_ptr<uintptr_t, cuda::access_property::global> 的字节数` 必须等于 `uintptr_t 的字节数`。 [cccl@87686768 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L17)

<a id="gate-f2c44f0a35ab4a61"></a> `cuda::annotated_ptr<uintptr_t, cuda::access_property::normal> 的字节数` 必须等于 `uintptr_t 的字节数`。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L21)

<a id="gate-2d6ce5a27d828758"></a> `cuda::annotated_ptr<uintptr_t, cuda::access_property::persisting> 的字节数` 必须等于 `uintptr_t 的字节数`。 [cccl@87686768 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L19)

<a id="gate-c375fbb4de3bc0f4"></a> `cuda::annotated_ptr<uintptr_t, cuda::access_property::shared> 的字节数` 必须等于 `uintptr_t 的字节数`。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L34)

<a id="gate-2352a9c778da58f3"></a> `cuda::annotated_ptr<uintptr_t, cuda::access_property::streaming> 的字节数` 必须等于 `uintptr_t 的字节数`。 [cccl@87686768 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L23)

<a id="gate-4959ef4945fba2a3"></a> `cuda::annotated_ptr<uintptr_t, cuda::access_property> 的字节数` 必须等于 `2 * uintptr_t 的字节数`。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.pass.cpp#L26)

## annotated_ptr_constexpr.pass · `::test_interleave_values`

<a id="gate-956314bc42f01c01"></a> `normal` 必须等于 `__l2_interleave_normal`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_constexpr.pass.cpp#L49)

<a id="gate-1d3f8411f358123f"></a> `normal_demote` 必须等于 `__l2_interleave_normal_demote`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_constexpr.pass.cpp#L52)

<a id="gate-ac20df3f26a37b1a"></a> `persisting` 必须等于 `__l2_interleave_persisting`。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_constexpr.pass.cpp#L51)

<a id="gate-7f4d0ca8ed12e2b8"></a> `streaming` 必须等于 `__l2_interleave_streaming`。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_constexpr.pass.cpp#L50)

## any_synchronous_resource · `unused_property`

<a id="gate-529b83f92847c485"></a> `decltype(data)`、`cuda::std::optional<int>` 必须满足“类型相同”。 [cccl@87686768 第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/any_resource/any_synchronous_resource.cu#L268)

<a id="gate-40fa94b758fa6058"></a> `decltype(host)`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 273 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/any_resource/any_synchronous_resource.cu#L273)

<a id="gate-d9ff20111ecec264"></a> `decltype(unused)`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 277 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/any_resource/any_synchronous_resource.cu#L277)

## arch_id.pass · `::test`

<a id="gate-672598db1fe11aaa"></a> `cuda::arch_id`、`decltype(cuda::to_arch_id(cuda::compute_capability{}))` 必须满足“类型相同”。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L117)

<a id="gate-c77dbe0953307ddb"></a> `cuda::arch_id`、`decltype(cuda::to_arch_specific_id(cuda::compute_capability{}))` 必须满足“类型相同”。 [cccl@87686768 第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L128)

<a id="gate-726698f3d4ba92a1"></a> `cuda::std::underlying_type_t<cuda::arch_id>`、`int` 必须满足“类型相同”。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L91)

<a id="gate-798167a0c96457b7"></a> `cuda::std::to_underlying(cuda::arch_id::sm_100)` 必须等于 `100`。 [cccl@87686768 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L103)

<a id="gate-e0004640ab157841"></a> `cuda::std::to_underlying(cuda::arch_id::sm_100a)` 必须等于 `100 * 100000`。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L109)

<a id="gate-f760dfefe0b1c45f"></a> `cuda::std::to_underlying(cuda::arch_id::sm_103)` 必须等于 `103`。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L104)

<a id="gate-c9954c306e23d411"></a> `cuda::std::to_underlying(cuda::arch_id::sm_103a)` 必须等于 `103 * 100000`。 [cccl@87686768 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L110)

<a id="gate-db43c25ab316a8df"></a> `cuda::std::to_underlying(cuda::arch_id::sm_110)` 必须等于 `110`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L105)

<a id="gate-9fc67433aff08e51"></a> `cuda::std::to_underlying(cuda::arch_id::sm_110a)` 必须等于 `110 * 100000`。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L111)

<a id="gate-c56a5e57ee6fc538"></a> `cuda::std::to_underlying(cuda::arch_id::sm_120)` 必须等于 `120`。 [cccl@87686768 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L106)

<a id="gate-6883f2ec84dcdb6c"></a> `cuda::std::to_underlying(cuda::arch_id::sm_120a)` 必须等于 `120 * 100000`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L112)

<a id="gate-147ac6b42e52c304"></a> `cuda::std::to_underlying(cuda::arch_id::sm_121)` 必须等于 `121`。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L107)

<a id="gate-f50b4ccfc62988d2"></a> `cuda::std::to_underlying(cuda::arch_id::sm_121a)` 必须等于 `121 * 100000`。 [cccl@87686768 第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L113)

<a id="gate-266e99a2e36dad9e"></a> `cuda::std::to_underlying(cuda::arch_id::sm_60)` 必须等于 `60`。 [cccl@87686768 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L92)

<a id="gate-e77136084b7e4273"></a> `cuda::std::to_underlying(cuda::arch_id::sm_61)` 必须等于 `61`。 [cccl@87686768 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L93)

<a id="gate-a56ee00e244d40f0"></a> `cuda::std::to_underlying(cuda::arch_id::sm_62)` 必须等于 `62`。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L94)

<a id="gate-c5d2071458a11859"></a> `cuda::std::to_underlying(cuda::arch_id::sm_70)` 必须等于 `70`。 [cccl@87686768 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L95)

<a id="gate-7b2bba0331ff58a3"></a> `cuda::std::to_underlying(cuda::arch_id::sm_75)` 必须等于 `75`。 [cccl@87686768 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L96)

<a id="gate-45c29b9e89376b4d"></a> `cuda::std::to_underlying(cuda::arch_id::sm_80)` 必须等于 `80`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L97)

<a id="gate-8f3076cc7194b653"></a> `cuda::std::to_underlying(cuda::arch_id::sm_86)` 必须等于 `86`。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L98)

<a id="gate-f8c695a33d062290"></a> `cuda::std::to_underlying(cuda::arch_id::sm_87)` 必须等于 `87`。 [cccl@87686768 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L99)

<a id="gate-8c68f5fcbc22f25f"></a> `cuda::std::to_underlying(cuda::arch_id::sm_88)` 必须等于 `88`。 [cccl@87686768 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L100)

<a id="gate-08dfe18a885a17bb"></a> `cuda::std::to_underlying(cuda::arch_id::sm_89)` 必须等于 `89`。 [cccl@87686768 第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L101)

<a id="gate-00138d354c574028"></a> `cuda::std::to_underlying(cuda::arch_id::sm_90)` 必须等于 `90`。 [cccl@87686768 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L102)

<a id="gate-96381611e7dc499d"></a> `cuda::std::to_underlying(cuda::arch_id::sm_90a)` 必须等于 `90 * 100000`。 [cccl@87686768 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L108)

## arch_id.pass · `::test_current`

<a id="gate-47973c2c0acc0854"></a> `cuda::arch_id`、`decltype(cuda::device::current_arch_id())` 必须满足“类型相同”。 [cccl@87686768 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L19)

## arch_traits.c2h · `::compare_static_and_dynamic`

<a id="gate-36e60dec11f6f7f5"></a> `static_traits.arch_id` 必须等于 `dynamic_traits.arch_id`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L83)

<a id="gate-9d599e9716ec0520"></a> `static_traits.can_map_host_memory` 必须等于 `dynamic_traits.can_map_host_memory`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L97)

<a id="gate-51baf0d1f50a2662"></a> `static_traits.cluster_supported` 必须等于 `dynamic_traits.cluster_supported`。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L116)

<a id="gate-99fb934e84c5aca6"></a> `static_traits.compute_capability` 必须等于 `dynamic_traits.compute_capability`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L105)

<a id="gate-b18ecc4c1cd4f5b0"></a> `static_traits.compute_capability` 必须等于 `dynamic_traits.compute_capability`。 [cccl@87686768 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L108)

<a id="gate-489ffbf9bbfb7455"></a> `static_traits.compute_capability_major` 必须等于 `dynamic_traits.compute_capability_major`。 [cccl@87686768 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L106)

<a id="gate-652c7a3a5a3ded88"></a> `static_traits.compute_capability_minor` 必须等于 `dynamic_traits.compute_capability_minor`。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L107)

<a id="gate-79ece0d905eeb00f"></a> `static_traits.concurrent_kernels` 必须等于 `dynamic_traits.concurrent_kernels`。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L98)

<a id="gate-3f93387e015ac2b5"></a> `static_traits.cp_async_supported` 必须等于 `dynamic_traits.cp_async_supported`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L119)

<a id="gate-7ccb3725c17e1fa5"></a> `static_traits.elect_intrinsic` 必须等于 `dynamic_traits.elect_intrinsic`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L118)

<a id="gate-9932694664d9e999"></a> `static_traits.global_l1_cache_supported` 必须等于 `dynamic_traits.global_l1_cache_supported`。 [cccl@87686768 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L100)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
