# PORTABLE · 调用与编译的必要条件（3）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-0454c62426c6a9"></a> `(cuda::std::is_same<It::reference, int&>::value)`。该模板的必要谓词：`It::reference`、`int&` 必须满足“类型相同”。 [iterator.pass.cpp 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L85)

<a id="read-9b06129b11f9c3"></a> `(cuda::std::is_same<It::reference, long&>::value)`。该模板的必要谓词：`It::reference`、`long&` 必须满足“类型相同”。 [iterator.pass.cpp 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L96)

<a id="read-33f8081582c418"></a> `(cuda::std::is_same<It::reference, volatile A&>::value)`。该模板的必要谓词：`It::reference`、`volatile A&` 必须满足“类型相同”。 [volatile_pointer.pass.cpp 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/volatile_pointer.pass.cpp#L29)

<a id="read-50297279251f00"></a> `(cuda::std::is_same<It::value_type, A>::value)`。该模板的必要谓词：`It::value_type`、`A` 必须满足“类型相同”。 [const_volatile_pointer.pass.cpp 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_volatile_pointer.pass.cpp#L27)

<a id="read-92864a06cad2ae"></a> `(cuda::std::is_same<It::value_type, A>::value)`。该模板的必要谓词：`It::value_type`、`A` 必须满足“类型相同”。 [volatile_pointer.pass.cpp 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/volatile_pointer.pass.cpp#L27)

<a id="read-3a160bc1cef0bf"></a> `(cuda::std::is_same<It::value_type, A>::value)`。该模板的必要谓词：`It::value_type`、`A` 必须满足“类型相同”。 [iterator.pass.cpp 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L73)

<a id="read-6061d440ec789b"></a> `(cuda::std::is_same<It::value_type, A>::value)`。该模板的必要谓词：`It::value_type`、`A` 必须满足“类型相同”。 [pointer.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/pointer.pass.cpp#L34)

<a id="read-62bf652a9860de"></a> `(cuda::std::is_same<It::value_type, A>::value)`。该模板的必要谓词：`It::value_type`、`A` 必须满足“类型相同”。 [const_pointer.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_pointer.pass.cpp#L34)

<a id="read-dc16bd466b46f5"></a> `(cuda::std::is_same<It::value_type, int>::value)`。该模板的必要谓词：`It::value_type`、`int` 必须满足“类型相同”。 [iterator.pass.cpp 第 83 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L83)

<a id="read-802de42f07e672"></a> `(cuda::std::is_same<P::first_type, float>::value)`。该模板的必要谓词：`P::first_type`、`float` 必须满足“类型相同”。 [types.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/pairs/pairs.pair/types.pass.cpp#L25)

<a id="read-dce6488bc5c84e"></a> `(cuda::std::is_same<P::second_type, short*>::value)`。该模板的必要谓词：`P::second_type`、`short*` 必须满足“类型相同”。 [types.pass.cpp 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/pairs/pairs.pair/types.pass.cpp#L26)

<a id="read-05e5c76bd52dc4"></a> `(cuda::std::is_same<Period, cuda::std::micro>::value)`。该模板的必要谓词：`Period`、`cuda::std::micro` 必须满足“类型相同”。 [microseconds.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/microseconds.pass.cpp#L25)

<a id="read-1384b3af27cd91"></a> `(cuda::std::is_same<Period, cuda::std::milli>::value)`。该模板的必要谓词：`Period`、`cuda::std::milli` 必须满足“类型相同”。 [milliseconds.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/milliseconds.pass.cpp#L25)

<a id="read-bdd85e85b9f4a4"></a> `(cuda::std::is_same<Period, cuda::std::nano>::value)`。该模板的必要谓词：`Period`、`cuda::std::nano` 必须满足“类型相同”。 [nanoseconds.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/nanoseconds.pass.cpp#L25)

<a id="read-69b59f80fc22bb"></a> `(cuda::std::is_same<Period, cuda::std::ratio<1>>::value)`。该模板的必要谓词：`Period`、`cuda::std::ratio<1>` 必须满足“类型相同”。 [seconds.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/seconds.pass.cpp#L25)

<a id="read-6ecf95bb4444ee"></a> `(cuda::std::is_same<Period, cuda::std::ratio<3600>>::value)`。该模板的必要谓词：`Period`、`cuda::std::ratio<3600>` 必须满足“类型相同”。 [hours.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/hours.pass.cpp#L25)

<a id="read-da932c13addde1"></a> `(cuda::std::is_same<Period, cuda::std::ratio<60>>::value)`。该模板的必要谓词：`Period`、`cuda::std::ratio<60>` 必须满足“类型相同”。 [minutes.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/minutes.pass.cpp#L25)

<a id="read-ccbd25001ccb30"></a> `(cuda::std::is_same<_5::type, _5>::value)`。该模板的必要谓词：`_5::type`、`_5` 必须满足“类型相同”。 [integral_constant.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/integral_constant.pass.cpp#L23)

<a id="read-78f9d9089ed429"></a> `(cuda::std::is_same<_5::value_type, int>::value)`。该模板的必要谓词：`_5::value_type`、`int` 必须满足“类型相同”。 [integral_constant.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/integral_constant.pass.cpp#L22)

<a id="read-548061cb2dc92d"></a> `(cuda::std::is_same<_f::type, _f>::value)`。该模板的必要谓词：`_f::type`、`_f` 必须满足“类型相同”。 [bool_constant.pass.cpp 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/bool_constant.pass.cpp#L29)

<a id="read-d0b7d2a544420b"></a> `(cuda::std::is_same<_f::value_type, bool>::value)`。该模板的必要谓词：`_f::value_type`、`bool` 必须满足“类型相同”。 [bool_constant.pass.cpp 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/bool_constant.pass.cpp#L28)

<a id="read-dd96de218b1e55"></a> `(cuda::std::is_same<_t::type, _t>::value)`。该模板的必要谓词：`_t::type`、`_t` 必须满足“类型相同”。 [bool_constant.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/bool_constant.pass.cpp#L23)

<a id="read-820ba22516a121"></a> `(cuda::std::is_same<_t::value_type, bool>::value)`。该模板的必要谓词：`_t::value_type`、`bool` 必须满足“类型相同”。 [bool_constant.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/bool_constant.pass.cpp#L22)

<a id="read-fa602c573601fd"></a> `(cuda::std::is_same<bf::first_argument_type, int>::value)`。该模板的必要谓词：`bf::first_argument_type`、`int` 必须满足“类型相同”。 [binary_function.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/func.require/binary_function.pass.cpp#L23)

<a id="read-5bb0837f296b85"></a> `(cuda::std::is_same<bf::result_type, bool>::value)`。该模板的必要谓词：`bf::result_type`、`bool` 必须满足“类型相同”。 [binary_function.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/func.require/binary_function.pass.cpp#L25)

<a id="read-0966fe28918ca5"></a> `(cuda::std::is_same<bf::second_argument_type, short>::value)`。该模板的必要谓词：`bf::second_argument_type`、`short` 必须满足“类型相同”。 [binary_function.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/func.require/binary_function.pass.cpp#L24)

<a id="read-f3ec8d95e45110"></a> `(cuda::std::is_same<cuda::std::allocator<void>::const_pointer, const void*>::value)`。该模板的必要谓词：`cuda::std::allocator<void>::const_pointer`、`const void*` 必须满足“类型相同”。 [allocator_types.void.compile.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/default.allocator/allocator_types.void.compile.pass.cpp#L34)

<a id="read-0fc02349ba7814"></a> `(cuda::std::is_same<cuda::std::allocator<void>::pointer, void*>::value)`。该模板的必要谓词：`cuda::std::allocator<void>::pointer`、`void*` 必须满足“类型相同”。 [allocator_types.void.compile.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/default.allocator/allocator_types.void.compile.pass.cpp#L33)

<a id="read-61a71841499c5f"></a> `(cuda::std::is_same<cuda::std::allocator<void>::value_type, void>::value)`。该模板的必要谓词：`cuda::std::allocator<void>::value_type`、`void` 必须满足“类型相同”。 [allocator_types.void.compile.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/default.allocator/allocator_types.void.compile.pass.cpp#L35)

<a id="read-051bfb583bab09"></a> `(cuda::std::is_same<cuda::std::allocator_traits<A<char>>::allocator_type, A<char>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<A<char>>::allocator_type`、`A<char>` 必须满足“类型相同”。 [allocator_type.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator_type.pass.cpp#L32)

<a id="read-d0866b2bd8949f"></a> `(cuda::std::is_same<cuda::std::allocator_traits<A<char>>::const_pointer, Ptr<const char>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<A<char>>::const_pointer`、`Ptr<const char>` 必须满足“类型相同”。 [const_pointer.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/const_pointer.pass.cpp#L65)

<a id="read-17276dd8d043c5"></a> `(cuda::std::is_same<cuda::std::allocator_traits<A<char>>::difference_type, short>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<A<char>>::difference_type`、`short` 必须满足“类型相同”。 [difference_type.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/difference_type.pass.cpp#L74)

<a id="read-f2622a1676d808"></a> `(cuda::std::is_same<cuda::std::allocator_traits<A<char>>::pointer, Ptr<char>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<A<char>>::pointer`、`Ptr<char>` 必须满足“类型相同”。 [pointer.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/pointer.pass.cpp#L52)

<a id="read-a39629eb0b2059"></a> `(cuda::std::is_same<cuda::std::allocator_traits<A<char>>::size_type, unsigned short>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<A<char>>::size_type`、`unsigned short` 必须满足“类型相同”。 [size_type.pass.cpp 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/size_type.pass.cpp#L72)

<a id="read-ce0d590bd59396"></a> `(cuda::std::is_same<cuda::std::allocator_traits<A<char>>::value_type, char>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<A<char>>::value_type`、`char` 必须满足“类型相同”。 [value_type.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/value_type.pass.cpp#L32)

<a id="read-660b84148ba72f"></a> `(cuda::std::is_same<cuda::std::allocator_traits<A<char>>::void_pointer, Ptr<void>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<A<char>>::void_pointer`、`Ptr<void>` 必须满足“类型相同”。 [void_pointer.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/void_pointer.pass.cpp#L65)

<a id="read-89206e4d00df76"></a> `(cuda::std::is_same<cuda::std::allocator_traits<B<char>>::const_pointer, const char*>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<B<char>>::const_pointer`、`const char*` 必须满足“类型相同”。 [const_pointer.pass.cpp 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/const_pointer.pass.cpp#L66)

<a id="read-d1b553037bbb08"></a> `(cuda::std::is_same<cuda::std::allocator_traits<B<char>>::const_void_pointer, const void*>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<B<char>>::const_void_pointer`、`const void*` 必须满足“类型相同”。 [const_void_pointer.pass.cpp 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/const_void_pointer.pass.cpp#L67)

<a id="read-321eb80a54f106"></a> `(cuda::std::is_same<cuda::std::allocator_traits<B<char>>::pointer, char*>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<B<char>>::pointer`、`char*` 必须满足“类型相同”。 [pointer.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/pointer.pass.cpp#L53)

<a id="read-1f4c1577a2e6f0"></a> `(cuda::std::is_same<cuda::std::allocator_traits<B<char>>::void_pointer, void*>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<B<char>>::void_pointer`、`void*` 必须满足“类型相同”。 [void_pointer.pass.cpp 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/void_pointer.pass.cpp#L66)

<a id="read-30ff598344c414"></a> `(cuda::std::is_same<cuda::std::allocator_traits<C<char>>::const_pointer, CPtr<const char>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<C<char>>::const_pointer`、`CPtr<const char>` 必须满足“类型相同”。 [const_pointer.pass.cpp 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/const_pointer.pass.cpp#L67)

<a id="read-d4467100fa5438"></a> `(cuda::std::is_same<cuda::std::allocator_traits<C<char>>::difference_type, signed char>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<C<char>>::difference_type`、`signed char` 必须满足“类型相同”。 [difference_type.pass.cpp 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/difference_type.pass.cpp#L77)

<a id="read-56938c5ad45636"></a> `(cuda::std::is_same<cuda::std::allocator_traits<C<char>>::pointer, char*>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<C<char>>::pointer`、`char*` 必须满足“类型相同”。 [pointer.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/pointer.pass.cpp#L54)

<a id="read-cce4bce2f9ed6f"></a> `(cuda::std::is_same<cuda::std::allocator_traits<C<char>>::rebind_alloc<double>, C<double>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<C<char>>::rebind_alloc<double>`、`C<double>` 必须满足“类型相同”。 [rebind_alloc.pass.cpp 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/rebind_alloc.pass.cpp#L112)

<a id="read-d35f7a0a5d25ba"></a> `(cuda::std::is_same<cuda::std::allocator_traits<C<char>>::size_type, unsigned char>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<C<char>>::size_type`、`unsigned char` 必须满足“类型相同”。 [size_type.pass.cpp 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/size_type.pass.cpp#L76)

<a id="read-48d36a9affbf39"></a> `(cuda::std::is_same<cuda::std::allocator_traits<C<char>>::void_pointer, CPtr<void>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<C<char>>::void_pointer`、`CPtr<void>` 必须满足“类型相同”。 [void_pointer.pass.cpp 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/void_pointer.pass.cpp#L67)

<a id="read-852235cac8f817"></a> `(cuda::std::is_same<cuda::std::allocator_traits<D<char>>::const_pointer, const char*>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<D<char>>::const_pointer`、`const char*` 必须满足“类型相同”。 [const_pointer.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/const_pointer.pass.cpp#L68)

<a id="read-4cc56e0024335e"></a> `(cuda::std::is_same<cuda::std::allocator_traits<D<char>>::const_void_pointer, const void*>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<D<char>>::const_void_pointer`、`const void*` 必须满足“类型相同”。 [const_void_pointer.pass.cpp 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/const_void_pointer.pass.cpp#L70)

<a id="read-8a1c57516229eb"></a> `(cuda::std::is_same<cuda::std::allocator_traits<D<char>>::size_type, unsigned short>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<D<char>>::size_type`、`unsigned short` 必须满足“类型相同”。 [size_type.pass.cpp 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/size_type.pass.cpp#L77)

<a id="read-29b7ae8691a34f"></a> `(cuda::std::is_same<cuda::std::allocator_traits<D<char>>::void_pointer, void*>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<D<char>>::void_pointer`、`void*` 必须满足“类型相同”。 [void_pointer.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/void_pointer.pass.cpp#L68)

<a id="read-3d91ee877e71c6"></a> `(cuda::std::is_same<cuda::std::allocator_traits<E<char>>::rebind_alloc<double>, E<double>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<E<char>>::rebind_alloc<double>`、`E<double>` 必须满足“类型相同”。 [rebind_alloc.pass.cpp 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/rebind_alloc.pass.cpp#L115)

<a id="read-91eb66e8c0a25e"></a> `(cuda::std::is_same<cuda::std::allocator_traits<F<char>>::rebind_alloc<double>, F<double>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<F<char>>::rebind_alloc<double>`、`F<double>` 必须满足“类型相同”。 [rebind_alloc.pass.cpp 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/rebind_alloc.pass.cpp#L116)

<a id="read-62e6f7f173781c"></a> `(cuda::std::is_same<cuda::std::allocator_traits<G<char>>::rebind_alloc<double>, G<double>>::value)`。该模板的必要谓词：`cuda::std::allocator_traits<G<char>>::rebind_alloc<double>`、`G<double>` 必须满足“类型相同”。 [rebind_alloc.pass.cpp 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/rebind_alloc.pass.cpp#L117)

<a id="read-965477cd7fdaa4"></a> `(cuda::std::is_same<cuda::std::atomic<char16_t>, cuda::std::atomic_char16_t>::value)`。该模板的必要谓词：`cuda::std::atomic<char16_t>`、`cuda::std::atomic_char16_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L60)

<a id="read-431eb3cd6b619d"></a> `(cuda::std::is_same<cuda::std::atomic<char32_t>, cuda::std::atomic_char32_t>::value)`。该模板的必要谓词：`cuda::std::atomic<char32_t>`、`cuda::std::atomic_char32_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L61)

<a id="read-a973fad5016add"></a> `(cuda::std::is_same<cuda::std::atomic<char>, cuda::std::atomic_char>::value)`。该模板的必要谓词：`cuda::std::atomic<char>`、`cuda::std::atomic_char` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L48)

<a id="read-c8c270da5e3bab"></a> `(cuda::std::is_same<cuda::std::atomic<cuda::std::intmax_t>, cuda::std::atomic_intmax_t>::value)`。该模板的必要谓词：`cuda::std::atomic<cuda::std::intmax_t>`、`cuda::std::atomic_intmax_t` 必须满足“类型相同”。 [cstdint_typedefs.pass.cpp 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L86)

<a id="read-ce8c004dd70a8c"></a> `(cuda::std::is_same<cuda::std::atomic<cuda::std::intptr_t>, cuda::std::atomic_intptr_t>::value)`。该模板的必要谓词：`cuda::std::atomic<cuda::std::intptr_t>`、`cuda::std::atomic_intptr_t` 必须满足“类型相同”。 [cstdint_typedefs.pass.cpp 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L82)

<a id="read-d4d760bf60d104"></a> `(cuda::std::is_same<cuda::std::atomic<cuda::std::ptrdiff_t>, cuda::std::atomic_ptrdiff_t>::value)`。该模板的必要谓词：`cuda::std::atomic<cuda::std::ptrdiff_t>`、`cuda::std::atomic_ptrdiff_t` 必须满足“类型相同”。 [cstdint_typedefs.pass.cpp 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L85)

<a id="read-72e8446db9c54b"></a> `(cuda::std::is_same<cuda::std::atomic<cuda::std::size_t>, cuda::std::atomic_size_t>::value)`。该模板的必要谓词：`cuda::std::atomic<cuda::std::size_t>`、`cuda::std::atomic_size_t` 必须满足“类型相同”。 [cstdint_typedefs.pass.cpp 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L84)

<a id="read-179d1f2cbb52d7"></a> `(cuda::std::is_same<cuda::std::atomic<cuda::std::uintmax_t>, cuda::std::atomic_uintmax_t>::value)`。该模板的必要谓词：`cuda::std::atomic<cuda::std::uintmax_t>`、`cuda::std::atomic_uintmax_t` 必须满足“类型相同”。 [cstdint_typedefs.pass.cpp 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L87)

<a id="read-821e57f768ccb0"></a> `(cuda::std::is_same<cuda::std::atomic<cuda::std::uintptr_t>, cuda::std::atomic_uintptr_t>::value)`。该模板的必要谓词：`cuda::std::atomic<cuda::std::uintptr_t>`、`cuda::std::atomic_uintptr_t` 必须满足“类型相同”。 [cstdint_typedefs.pass.cpp 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L83)

<a id="read-2d2f23e354ab39"></a> `(cuda::std::is_same<cuda::std::atomic<int16_t>, cuda::std::atomic_int16_t>::value)`。该模板的必要谓词：`cuda::std::atomic<int16_t>`、`cuda::std::atomic_int16_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L69)

<a id="read-c02a4d4f769890"></a> `(cuda::std::is_same<cuda::std::atomic<int32_t>, cuda::std::atomic_int32_t>::value)`。该模板的必要谓词：`cuda::std::atomic<int32_t>`、`cuda::std::atomic_int32_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L71)

<a id="read-e6abab12fead16"></a> `(cuda::std::is_same<cuda::std::atomic<int64_t>, cuda::std::atomic_int64_t>::value)`。该模板的必要谓词：`cuda::std::atomic<int64_t>`、`cuda::std::atomic_int64_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L73)

<a id="read-0cf0560a7c1f7c"></a> `(cuda::std::is_same<cuda::std::atomic<int8_t>, cuda::std::atomic_int8_t>::value)`。该模板的必要谓词：`cuda::std::atomic<int8_t>`、`cuda::std::atomic_int8_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L67)

<a id="read-2dc7ea21d76080"></a> `(cuda::std::is_same<cuda::std::atomic<int>, cuda::std::atomic_int>::value)`。该模板的必要谓词：`cuda::std::atomic<int>`、`cuda::std::atomic_int` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L53)

<a id="read-0ec5d1d79e92ab"></a> `(cuda::std::is_same<cuda::std::atomic<intptr_t>, cuda::std::atomic_intptr_t>::value)`。该模板的必要谓词：`cuda::std::atomic<intptr_t>`、`cuda::std::atomic_intptr_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L64)

<a id="read-4334f578647ed1"></a> `(cuda::std::is_same<cuda::std::atomic<long long>, cuda::std::atomic_llong>::value)`。该模板的必要谓词：`cuda::std::atomic<long long>`、`cuda::std::atomic_llong` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L57)

<a id="read-5f06c387251aa7"></a> `(cuda::std::is_same<cuda::std::atomic<long>, cuda::std::atomic_long>::value)`。该模板的必要谓词：`cuda::std::atomic<long>`、`cuda::std::atomic_long` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L55)

<a id="read-8d1c23593be6ae"></a> `(cuda::std::is_same<cuda::std::atomic<short>, cuda::std::atomic_short>::value)`。该模板的必要谓词：`cuda::std::atomic<short>`、`cuda::std::atomic_short` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L51)

<a id="read-2632ecfee82011"></a> `(cuda::std::is_same<cuda::std::atomic<signed char>, cuda::std::atomic_schar>::value)`。该模板的必要谓词：`cuda::std::atomic<signed char>`、`cuda::std::atomic_schar` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L49)

<a id="read-84cc352a332cfa"></a> `(cuda::std::is_same<cuda::std::atomic<uint16_t>, cuda::std::atomic_uint16_t>::value)`。该模板的必要谓词：`cuda::std::atomic<uint16_t>`、`cuda::std::atomic_uint16_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L70)

<a id="read-08302534e8c030"></a> `(cuda::std::is_same<cuda::std::atomic<uint32_t>, cuda::std::atomic_uint32_t>::value)`。该模板的必要谓词：`cuda::std::atomic<uint32_t>`、`cuda::std::atomic_uint32_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L72)

<a id="read-d166655a182679"></a> `(cuda::std::is_same<cuda::std::atomic<uint64_t>, cuda::std::atomic_uint64_t>::value)`。该模板的必要谓词：`cuda::std::atomic<uint64_t>`、`cuda::std::atomic_uint64_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L74)

<a id="read-d7f79f79e3b5da"></a> `(cuda::std::is_same<cuda::std::atomic<uint8_t>, cuda::std::atomic_uint8_t>::value)`。该模板的必要谓词：`cuda::std::atomic<uint8_t>`、`cuda::std::atomic_uint8_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L68)

<a id="read-c62d4c58250559"></a> `(cuda::std::is_same<cuda::std::atomic<uintptr_t>, cuda::std::atomic_uintptr_t>::value)`。该模板的必要谓词：`cuda::std::atomic<uintptr_t>`、`cuda::std::atomic_uintptr_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L65)

<a id="read-f8ed4ff864ba9b"></a> `(cuda::std::is_same<cuda::std::atomic<unsigned char>, cuda::std::atomic_uchar>::value)`。该模板的必要谓词：`cuda::std::atomic<unsigned char>`、`cuda::std::atomic_uchar` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L50)

<a id="read-3ac02ba07a72ad"></a> `(cuda::std::is_same<cuda::std::atomic<unsigned int>, cuda::std::atomic_uint>::value)`。该模板的必要谓词：`cuda::std::atomic<unsigned int>`、`cuda::std::atomic_uint` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L54)

<a id="read-5f72720918fc26"></a> `(cuda::std::is_same<cuda::std::atomic<unsigned long long>, cuda::std::atomic_ullong>::value)`。该模板的必要谓词：`cuda::std::atomic<unsigned long long>`、`cuda::std::atomic_ullong` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L58)

<a id="read-dff5c9ac5fa28d"></a> `(cuda::std::is_same<cuda::std::atomic<unsigned long>, cuda::std::atomic_ulong>::value)`。该模板的必要谓词：`cuda::std::atomic<unsigned long>`、`cuda::std::atomic_ulong` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L56)

<a id="read-680691ebc5fdc6"></a> `(cuda::std::is_same<cuda::std::atomic<unsigned short>, cuda::std::atomic_ushort>::value)`。该模板的必要谓词：`cuda::std::atomic<unsigned short>`、`cuda::std::atomic_ushort` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L52)

<a id="read-48222add8e053a"></a> `(cuda::std::is_same<cuda::std::atomic<wchar_t>, cuda::std::atomic_wchar_t>::value)`。该模板的必要谓词：`cuda::std::atomic<wchar_t>`、`cuda::std::atomic_wchar_t` 必须满足“类型相同”。 [integral_typedefs.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L59)

<a id="read-38ab134f0aa77c"></a> `(cuda::std::is_same<cuda::std::false_type::type, cuda::std::false_type>::value)`。该模板的必要谓词：`cuda::std::false_type::type`、`cuda::std::false_type` 必须满足“类型相同”。 [integral_constant.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/integral_constant.pass.cpp#L32)

<a id="read-f99903ed3b08e3"></a> `(cuda::std::is_same<cuda::std::false_type::value_type, bool>::value)`。该模板的必要谓词：`cuda::std::false_type::value_type`、`bool` 必须满足“类型相同”。 [integral_constant.pass.cpp 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/integral_constant.pass.cpp#L31)

<a id="read-287b5430e8465a"></a> `(cuda::std::is_same<cuda::std::reference_wrapper<C>::type, C>::value)`。该模板的必要谓词：`cuda::std::reference_wrapper<C>::type`、`C` 必须满足“类型相同”。 [type.pass.cpp 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/refwrap/type.pass.cpp#L27)

<a id="read-0bcffadccd7407"></a> `(cuda::std::is_same<cuda::std::reference_wrapper<int*(double*)>::type, int*(double*)>::value)`。该模板的必要谓词：`cuda::std::reference_wrapper<int*(double*)>::type`、`int*(double*)` 必须满足“类型相同”。 [type.pass.cpp 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/refwrap/type.pass.cpp#L29)

<a id="read-577c604f15648b"></a> `(cuda::std::is_same<cuda::std::reference_wrapper<void (*)()>::type, void (*)()>::value)`。该模板的必要谓词：`cuda::std::reference_wrapper<void (*)()>::type`、`void (*)()` 必须满足“类型相同”。 [type.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/refwrap/type.pass.cpp#L30)

<a id="read-830451cc71a156"></a> `(cuda::std::is_same<cuda::std::reference_wrapper<void()>::type, void()>::value)`。该模板的必要谓词：`cuda::std::reference_wrapper<void()>::type`、`void()` 必须满足“类型相同”。 [type.pass.cpp 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/refwrap/type.pass.cpp#L28)

<a id="read-41f4a0728b257c"></a> `(cuda::std::is_same<cuda::std::true_type::type, cuda::std::true_type>::value)`。该模板的必要谓词：`cuda::std::true_type::type`、`cuda::std::true_type` 必须满足“类型相同”。 [integral_constant.pass.cpp 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/integral_constant.pass.cpp#L36)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
