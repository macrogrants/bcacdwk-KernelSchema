# PORTABLE thrust · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## complex · `::TestComplexAlignment`

<a id="gate-22019c387588a5ed"></a> `alignof(thrust::complex<T const>)` 必须等于 `alignof(VectorT)`。 [cccl@87686768 第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/complex.cu#L16)

<a id="gate-9a61934b315bf8b4"></a> `alignof(thrust::complex<T>)` 必须等于 `alignof(VectorT)`。 [cccl@87686768 第 13 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/complex.cu#L13)

<a id="gate-8f1796b2534b6f0c"></a> `thrust::complex<T const> 的字节数` 必须等于 `VectorT 的字节数`。 [cccl@87686768 第 15 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/complex.cu#L15)

<a id="gate-0f07708056b99677"></a> `thrust::complex<T> 的字节数` 必须等于 `VectorT 的字节数`。 [cccl@87686768 第 12 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/complex.cu#L12)

## counting_iterator · `::TestCountingIteratorDynamicStride`

<a id="gate-ee26743b9a5fb6e7"></a> `iter 的字节数` 必须等于 `2 * int 的字节数`。 [cccl@87686768 第 294 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L294)

## counting_iterator · `::TestCountingIteratorStaticStride`

<a id="gate-cc5a0de3b9385fbe"></a> `sizeof(decltype(iter))` 必须等于 `int 的字节数`。 [cccl@87686768 第 312 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L312)

## device_ptr · `::TestDevicePointerCompare`

<a id="gate-202750c1f8b227fe"></a> `device_ptr`、`other_ptr` 必须不满足“类型相同”。 [cccl@87686768 第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L172)

<a id="gate-bddb928e2b6740b5"></a> `thrust::detail::is_pointer_system_convertible_v<device_ptr, other_ptr>` 必须等于 `(THRUST_DEVICE_SYSTEM != THRUST_DEVICE_SYSTEM_CUDA)`。 [cccl@87686768 第 225 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L225)

## device_reference · `::TestDeviceReferenceCompare`

<a id="gate-ce053745e523adbc"></a> `device_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 315 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L315)

<a id="gate-0311abff3f359adf"></a> `device_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 343 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L343)

<a id="gate-850d037671d177e4"></a> 当 `编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA` 生效时，`device_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 372 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L372)

<a id="gate-85e972d9f1596fc0"></a> 当 `编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA` 生效时，`device_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 383 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L383)

<a id="gate-79dec2660b917f62"></a> `device_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 395 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L395)

## device_reference · `::TestTaggedReferenceCompare`

<a id="gate-8f3f8b8a279ea879"></a> `tagged_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 470 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L470)

<a id="gate-b7d2750aa8ab4e3e"></a> `tagged_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 498 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L498)

<a id="gate-7b087afba4f4bc8a"></a> 当 `编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA` 生效时，`tagged_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 526 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L526)

<a id="gate-c116e437bfae4a4b"></a> 当 `编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA` 生效时，`tagged_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 537 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L537)

<a id="gate-1211c3bca68b18c4"></a> `tagged_ref`、`other_ref` 必须不满足“类型相同”。 [cccl@87686768 第 549 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L549)

## pair · `::TestPairTupleElement`

<a id="gate-4df0d62dca49aaea"></a> `float const volatile`、`cv_type1` 必须满足“类型相同”。 [cccl@87686768 第 274 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair.cu#L274)

<a id="gate-8e15d49964a086d4"></a> `float const`、`c_type1` 必须满足“类型相同”。 [cccl@87686768 第 264 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair.cu#L264)

<a id="gate-5129de3a28eb7bac"></a> `float volatile`、`v_type1` 必须满足“类型相同”。 [cccl@87686768 第 269 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair.cu#L269)

<a id="gate-0e4e74b69d29d845"></a> `float`、`type1` 必须满足“类型相同”。 [cccl@87686768 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair.cu#L259)

<a id="gate-4a795c3ce22e622c"></a> `int const volatile`、`cv_type0` 必须满足“类型相同”。 [cccl@87686768 第 273 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair.cu#L273)

<a id="gate-7922d3a3c2756685"></a> `int const`、`c_type0` 必须满足“类型相同”。 [cccl@87686768 第 263 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair.cu#L263)

<a id="gate-8d5f2867dfd2e5c2"></a> `int volatile`、`v_type0` 必须满足“类型相同”。 [cccl@87686768 第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair.cu#L268)

<a id="gate-e998f920024b9170"></a> `int`、`type0` 必须满足“类型相同”。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair.cu#L258)

## raw_reference_cast · `::TestRawReferenceCast`

<a id="gate-928551b632a712c2"></a> `decltype(thrust::raw_reference_cast(*vec.begin()))`、`int&` 必须满足“类型相同”。 [cccl@87686768 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L25)

<a id="gate-ec2850a2755d2687"></a> `decltype(thrust::raw_reference_cast(*vec.begin()))`、`int&` 必须满足“类型相同”。 [cccl@87686768 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L40)

<a id="gate-00a0b4a014ea592b"></a> `decltype(thrust::raw_reference_cast(*vec.cbegin()))`、`const int&` 必须满足“类型相同”。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L26)

<a id="gate-468f43c498b15ad2"></a> `decltype(thrust::raw_reference_cast(*vec.cbegin()))`、`const int&` 必须满足“类型相同”。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L41)

<a id="gate-e80b556e9ce317f4"></a> `decltype(thrust::raw_reference_cast(*zip))`、`thrust::detail::tuple_of_iterator_references<int&, int&>` 必须满足“类型相同”。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L29)

<a id="gate-6ae4ba55b5f5b5e7"></a> `decltype(thrust::raw_reference_cast(*zip))`、`thrust::detail::tuple_of_iterator_references<int&, int&>` 必须满足“类型相同”。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L44)

<a id="gate-e9f76cdee4ca2c9a"></a> `decltype(thrust::raw_reference_cast(*zip2))`、`thrust::detail::tuple_of_iterator_references<thrust::detail::tuple_of_iterator_references<int&, int&>, thrust::detail::tuple_of_iterator_references<int&, int&>>` 必须满足“类型相同”。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L33)

<a id="gate-956b54428445fddd"></a> `decltype(thrust::raw_reference_cast(*zip2))`、`thrust::detail::tuple_of_iterator_references<thrust::detail::tuple_of_iterator_references<int&, int&>, thrust::detail::tuple_of_iterator_references<int&, int&>>` 必须满足“类型相同”。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L48)

<a id="gate-853216a30ca38ec5"></a> `decltype(thrust::raw_reference_cast(ci))`、`const int&` 必须满足“类型相同”。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L21)

<a id="gate-8d1210cca0d60aec"></a> `decltype(thrust::raw_reference_cast(i))`、`int&` 必须满足“类型相同”。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L20)

<a id="gate-bbbe315a6c0fd02e"></a> `decltype(thrust::raw_reference_cast(vb[0]))`、`std::vector<bool>::reference` 必须满足“类型相同”。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/raw_reference_cast.cu#L57)

## sort · `index_to_expected_key_op`

<a id="gate-fea00dc92637cb4b"></a> `UnsignedIntegralKeyT 的字节数` 必须小于 `std::size_t 的字节数`。 [cccl@87686768 第 195 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L195)

## sort · `index_to_key_value_op`

<a id="gate-7f067d8726da5ada"></a> `UnsignedIntegralKeyT 的字节数` 必须小于 `std::size_t 的字节数`。 [cccl@87686768 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L174)

## strided_iterator · `::TestWritingStridedIteratorToStructMember`

<a id="gate-0dd94458f44f2e02"></a> `stride` 必须等于 `2`。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/strided_iterator.cu#L73)

## universal_memory · `::TestUniversalAllocateUnique`

<a id="gate-4b64036cc8be5aaa"></a> `decltype(obj.get())`、`thrust::universal_ptr<some_object<T>>` 必须满足“类型相同”。 [cccl@87686768 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L53)

<a id="gate-1bbc99b58e238f4e"></a> `decltype(raw.get())`、`thrust::universal_ptr<T>` 必须满足“类型相同”。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L51)

## universal_memory · `::TestUniversalHostPinnedThrustVector`

<a id="gate-35cb77969bfd9b86"></a> `typename std::decay_t<decltype(universal)>::pointer`、`thrust::universal_host_pinned_ptr<T>` 必须满足“类型相同”。 [cccl@87686768 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L140)

## universal_memory · `::TestUniversalIterationObj`

<a id="gate-010eda47961974d0"></a> `decltype(array.get())`、`thrust::universal_ptr<some_object<T>>` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L86)

## universal_memory · `::TestUniversalIterationRaw`

<a id="gate-13b6e7689f0482ca"></a> `decltype(array.get())`、`thrust::universal_ptr<T>` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L70)

## universal_memory · `::TestUniversalRawPointerCast`

<a id="gate-54ef28a6b8284a7a"></a> `decltype(obj.get())`、`thrust::universal_ptr<T>` 必须满足“类型相同”。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L104)

<a id="gate-c2549729d4192448"></a> `decltype(thrust::raw_pointer_cast(obj.get()))`、`T*` 必须满足“类型相同”。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L107)

## universal_memory · `::TestUniversalStdVector`

<a id="gate-c90473cbe68bd7a1"></a> `typename std::decay<decltype(universal)>::type::pointer`、`thrust::universal_ptr<T>` 必须满足“类型相同”。 [cccl@87686768 第 160 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L160)

## universal_memory · `::TestUniversalThrustVector`

<a id="gate-85a94748d887d723"></a> `typename std::decay_t<decltype(universal)>::pointer`、`thrust::universal_ptr<T>` 必须满足“类型相同”。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L122)

## xor_combine_engine_max · `::TestLog2`

<a id="gate-526864cb1c3576f3"></a> `thrust::random::detail::log2(127u)` 必须等于 `6u`。 [cccl@87686768 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L19)

<a id="gate-0be7d50f39239391"></a> `thrust::random::detail::log2(128u)` 必须等于 `7u`。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L20)

<a id="gate-b9d4b8cf82ec6d14"></a> `thrust::random::detail::log2(129u)` 必须等于 `7u`。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L21)

<a id="gate-8d7725fbefb377ce"></a> `thrust::random::detail::log2(15u)` 必须等于 `3u`。 [cccl@87686768 第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L16)

<a id="gate-25dfbe4220b78d80"></a> `thrust::random::detail::log2(16u)` 必须等于 `4u`。 [cccl@87686768 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L17)

<a id="gate-6eea7e9c74b7f69d"></a> `thrust::random::detail::log2(17u)` 必须等于 `4u`。 [cccl@87686768 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L18)

<a id="gate-5f42734aa8b81ec6"></a> `thrust::random::detail::log2(1u)` 必须等于 `0u`。 [cccl@87686768 第 7 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L7)

<a id="gate-fade5becc28e5eb0"></a> `thrust::random::detail::log2(256u)` 必须等于 `8u`。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L22)

<a id="gate-8e27f2a9c627450e"></a> `thrust::random::detail::log2(2u)` 必须等于 `1u`。 [cccl@87686768 第 8 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L8)

<a id="gate-0ee8b81840387d65"></a> `thrust::random::detail::log2(3u)` 必须等于 `1u`。 [cccl@87686768 第 9 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L9)

<a id="gate-ffcc4ce00a3bb773"></a> `thrust::random::detail::log2(4u)` 必须等于 `2u`。 [cccl@87686768 第 10 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L10)

<a id="gate-150c8a1810a1c92f"></a> `thrust::random::detail::log2(511u)` 必须等于 `8u`。 [cccl@87686768 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L23)

<a id="gate-f698db08194bcb3e"></a> `thrust::random::detail::log2(512u)` 必须等于 `9u`。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L24)

<a id="gate-2d2c2fc1c82ae30b"></a> `thrust::random::detail::log2(5u)` 必须等于 `2u`。 [cccl@87686768 第 11 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L11)

<a id="gate-5704ca8e8236e494"></a> `thrust::random::detail::log2(6u)` 必须等于 `2u`。 [cccl@87686768 第 12 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L12)

<a id="gate-d5d88932660b6157"></a> `thrust::random::detail::log2(7u)` 必须等于 `2u`。 [cccl@87686768 第 13 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L13)

<a id="gate-ae74806e1407361b"></a> `thrust::random::detail::log2(8u)` 必须等于 `3u`。 [cccl@87686768 第 14 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L14)

<a id="gate-7aaddf9516e2e84d"></a> `thrust::random::detail::log2(9u)` 必须等于 `3u`。 [cccl@87686768 第 15 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/xor_combine_engine_max.cu#L15)

[返回PORTABLE thrust 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
