# PORTABLE · 调用与编译的必要条件（2）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-695f4954acc88d"></a> `(cuda::std::is_same<I1::difference_type, void>::value)`。该模板的必要谓词：`I1::difference_type`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L36)

<a id="read-c92aff89ec1875"></a> `(cuda::std::is_same<I1::difference_type, void>::value)`。该模板的必要谓词：`I1::difference_type`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L37)

<a id="read-db9e743abb76b0"></a> `(cuda::std::is_same<I1::int_type, I1::traits_type::int_type>::value)`。该模板的必要谓词：`I1::int_type`、`I1::traits_type::int_type` 必须满足“类型相同”。 [types.pass.cpp 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L46)

<a id="read-03717f72eb94e6"></a> `(cuda::std::is_same<I1::istream_type, cuda::std::istream>::value)`。该模板的必要谓词：`I1::istream_type`、`cuda::std::istream` 必须满足“类型相同”。 [types.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L48)

<a id="read-1c9a821549d3be"></a> `(cuda::std::is_same<I1::istream_type, cuda::std::istream>::value)`。该模板的必要谓词：`I1::istream_type`、`cuda::std::istream` 必须满足“类型相同”。 [types.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L54)

<a id="read-06e4fa336875ce"></a> `(cuda::std::is_same<I1::iterator_category, cuda::std::input_iterator_tag>::value)`。该模板的必要谓词：`I1::iterator_category`、`cuda::std::input_iterator_tag` 必须满足“类型相同”。 [types.pass.cpp 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L39)

<a id="read-7c0e59ff6d8cd0"></a> `(cuda::std::is_same<I1::iterator_category, cuda::std::input_iterator_tag>::value)`。该模板的必要谓词：`I1::iterator_category`、`cuda::std::input_iterator_tag` 必须满足“类型相同”。 [types.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L47)

<a id="read-a8d67db238d3e3"></a> `(cuda::std::is_same<I1::iterator_category, cuda::std::output_iterator_tag>::value)`。该模板的必要谓词：`I1::iterator_category`、`cuda::std::output_iterator_tag` 必须满足“类型相同”。 [types.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L34)

<a id="read-1c60c76585d9e8"></a> `(cuda::std::is_same<I1::iterator_category, cuda::std::output_iterator_tag>::value)`。该模板的必要谓词：`I1::iterator_category`、`cuda::std::output_iterator_tag` 必须满足“类型相同”。 [types.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L32)

<a id="read-a2c30c7fe09b97"></a> `(cuda::std::is_same<I1::ostream_type, cuda::std::ostream>::value)`。该模板的必要谓词：`I1::ostream_type`、`cuda::std::ostream` 必须满足“类型相同”。 [types.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L42)

<a id="read-2175a7f920325c"></a> `(cuda::std::is_same<I1::ostream_type, cuda::std::ostream>::value)`。该模板的必要谓词：`I1::ostream_type`、`cuda::std::ostream` 必须满足“类型相同”。 [types.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L43)

<a id="read-f1dca9123e42ec"></a> `(cuda::std::is_same<I1::pointer, char*>::value)`。该模板的必要谓词：`I1::pointer`、`char*` 必须满足“类型相同”。 [types.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L42)

<a id="read-54a64cb7e76f57"></a> `(cuda::std::is_same<I1::pointer, const double*>::value)`。该模板的必要谓词：`I1::pointer`、`const double*` 必须满足“类型相同”。 [types.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L50)

<a id="read-f628f730a322b7"></a> `(cuda::std::is_same<I1::pointer, void>::value)`。该模板的必要谓词：`I1::pointer`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L37)

<a id="read-b4fad817ba6bc7"></a> `(cuda::std::is_same<I1::pointer, void>::value)`。该模板的必要谓词：`I1::pointer`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L39)

<a id="read-7d7ae46c922886"></a> `(cuda::std::is_same<I1::reference, char>::value)`。该模板的必要谓词：`I1::reference`、`char` 必须满足“类型相同”。 [types.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L43)

<a id="read-07d896ff3483d5"></a> `(cuda::std::is_same<I1::reference, const double&>::value)`。该模板的必要谓词：`I1::reference`、`const double&` 必须满足“类型相同”。 [types.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L51)

<a id="read-a47402e60e9d41"></a> `(cuda::std::is_same<I1::reference, void>::value)`。该模板的必要谓词：`I1::reference`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L38)

<a id="read-949179b32713f3"></a> `(cuda::std::is_same<I1::reference, void>::value)`。该模板的必要谓词：`I1::reference`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L40)

<a id="read-dba1bb36d402ad"></a> `(cuda::std::is_same<I1::streambuf_type, cuda::std::streambuf>::value)`。该模板的必要谓词：`I1::streambuf_type`、`cuda::std::streambuf` 必须满足“类型相同”。 [types.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L47)

<a id="read-5d8ef0f4e681b9"></a> `(cuda::std::is_same<I1::streambuf_type, cuda::std::streambuf>::value)`。该模板的必要谓词：`I1::streambuf_type`、`cuda::std::streambuf` 必须满足“类型相同”。 [types.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L41)

<a id="read-831d4632e200bb"></a> `(cuda::std::is_same<I1::traits_type, cuda::std::char_traits<char>>::value)`。该模板的必要谓词：`I1::traits_type`、`cuda::std::char_traits<char>` 必须满足“类型相同”。 [types.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L45)

<a id="read-3a9c9ad3287f0d"></a> `(cuda::std::is_same<I1::traits_type, cuda::std::char_traits<char>>::value)`。该模板的必要谓词：`I1::traits_type`、`cuda::std::char_traits<char>` 必须满足“类型相同”。 [types.pass.cpp 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L40)

<a id="read-d2a0d57940927e"></a> `(cuda::std::is_same<I1::traits_type, cuda::std::char_traits<char>>::value)`。该模板的必要谓词：`I1::traits_type`、`cuda::std::char_traits<char>` 必须满足“类型相同”。 [types.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L53)

<a id="read-d9bd14df6af24c"></a> `(cuda::std::is_same<I1::traits_type, cuda::std::char_traits<char>>::value)`。该模板的必要谓词：`I1::traits_type`、`cuda::std::char_traits<char>` 必须满足“类型相同”。 [types.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L42)

<a id="read-44afcbc8a9029c"></a> `(cuda::std::is_same<I1::value_type, char>::value)`。该模板的必要谓词：`I1::value_type`、`char` 必须满足“类型相同”。 [types.pass.cpp 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L40)

<a id="read-c2b705851ebeba"></a> `(cuda::std::is_same<I1::value_type, double>::value)`。该模板的必要谓词：`I1::value_type`、`double` 必须满足“类型相同”。 [types.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L48)

<a id="read-650b05b9081db3"></a> `(cuda::std::is_same<I1::value_type, void>::value)`。该模板的必要谓词：`I1::value_type`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L35)

<a id="read-36b31b01f0ebb5"></a> `(cuda::std::is_same<I1::value_type, void>::value)`。该模板的必要谓词：`I1::value_type`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L33)

<a id="read-aafa58bf2ccfce"></a> `(cuda::std::is_same<I2::char_type, wchar_t>::value)`。该模板的必要谓词：`I2::char_type`、`wchar_t` 必须满足“类型相同”。 [types.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L59)

<a id="read-cc17fed358d83f"></a> `(cuda::std::is_same<I2::char_type, wchar_t>::value)`。该模板的必要谓词：`I2::char_type`、`wchar_t` 必须满足“类型相同”。 [types.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L51)

<a id="read-848d129a1d3eb4"></a> `(cuda::std::is_same<I2::char_type, wchar_t>::value)`。该模板的必要谓词：`I2::char_type`、`wchar_t` 必须满足“类型相同”。 [types.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L65)

<a id="read-ed2712079d5a6a"></a> `(cuda::std::is_same<I2::char_type, wchar_t>::value)`。该模板的必要谓词：`I2::char_type`、`wchar_t` 必须满足“类型相同”。 [types.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L55)

<a id="read-95d825fbba4b73"></a> `(cuda::std::is_same<I2::difference_type, cuda::std::char_traits<wchar_t>::off_type>::value)`。该模板的必要谓词：`I2::difference_type`、`cuda::std::char_traits<wchar_t>::off_type` 必须满足“类型相同”。 [types.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L56)

<a id="read-3870089fb9bec0"></a> `(cuda::std::is_same<I2::difference_type, cuda::std::ptrdiff_t>::value)`。该模板的必要谓词：`I2::difference_type`、`cuda::std::ptrdiff_t` 必须满足“类型相同”。 [types.pass.cpp 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L62)

<a id="read-84f3b3d9085e95"></a> `(cuda::std::is_same<I2::difference_type, ptrdiff_t>::value)`。该模板的必要谓词：`I2::difference_type`、`ptrdiff_t` 必须满足“类型相同”。 [types.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L49)

<a id="read-6661825c64e6ec"></a> `(cuda::std::is_same<I2::difference_type, void>::value)`。该模板的必要谓词：`I2::difference_type`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L48)

<a id="read-0697e36f83e5c1"></a> `(cuda::std::is_same<I2::difference_type, void>::value)`。该模板的必要谓词：`I2::difference_type`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L51)

<a id="read-ab43005a027a06"></a> `(cuda::std::is_same<I2::int_type, I2::traits_type::int_type>::value)`。该模板的必要谓词：`I2::int_type`、`I2::traits_type::int_type` 必须满足“类型相同”。 [types.pass.cpp 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L61)

<a id="read-46cf40a068650a"></a> `(cuda::std::is_same<I2::istream_type, cuda::std::wistream>::value)`。该模板的必要谓词：`I2::istream_type`、`cuda::std::wistream` 必须满足“类型相同”。 [types.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L63)

<a id="read-8684aa1a092496"></a> `(cuda::std::is_same<I2::istream_type, cuda::std::wistream>::value)`。该模板的必要谓词：`I2::istream_type`、`cuda::std::wistream` 必须满足“类型相同”。 [types.pass.cpp 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L67)

<a id="read-b83e2e0b4466f8"></a> `(cuda::std::is_same<I2::iterator_category, cuda::std::input_iterator_tag>::value)`。该模板的必要谓词：`I2::iterator_category`、`cuda::std::input_iterator_tag` 必须满足“类型相同”。 [types.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L54)

<a id="read-517982f225514c"></a> `(cuda::std::is_same<I2::iterator_category, cuda::std::input_iterator_tag>::value)`。该模板的必要谓词：`I2::iterator_category`、`cuda::std::input_iterator_tag` 必须满足“类型相同”。 [types.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L60)

<a id="read-534f5eefc0cd19"></a> `(cuda::std::is_same<I2::iterator_category, cuda::std::output_iterator_tag>::value)`。该模板的必要谓词：`I2::iterator_category`、`cuda::std::output_iterator_tag` 必须满足“类型相同”。 [types.pass.cpp 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L46)

<a id="read-801270054c09ad"></a> `(cuda::std::is_same<I2::iterator_category, cuda::std::output_iterator_tag>::value)`。该模板的必要谓词：`I2::iterator_category`、`cuda::std::output_iterator_tag` 必须满足“类型相同”。 [types.pass.cpp 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L46)

<a id="read-609ae5d7d665a2"></a> `(cuda::std::is_same<I2::ostream_type, cuda::std::wostream>::value)`。该模板的必要谓词：`I2::ostream_type`、`cuda::std::wostream` 必须满足“类型相同”。 [types.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L54)

<a id="read-57b6a009fc9a85"></a> `(cuda::std::is_same<I2::ostream_type, cuda::std::wostream>::value)`。该模板的必要谓词：`I2::ostream_type`、`cuda::std::wostream` 必须满足“类型相同”。 [types.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L57)

<a id="read-17d8011ab12aa9"></a> `(cuda::std::is_same<I2::pointer, const unsigned*>::value)`。该模板的必要谓词：`I2::pointer`、`const unsigned*` 必须满足“类型相同”。 [types.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L63)

<a id="read-e1184a7abf2fe2"></a> `(cuda::std::is_same<I2::pointer, void>::value)`。该模板的必要谓词：`I2::pointer`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L49)

<a id="read-d519b3e840fe05"></a> `(cuda::std::is_same<I2::pointer, void>::value)`。该模板的必要谓词：`I2::pointer`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L53)

<a id="read-f9ad122e59393c"></a> `(cuda::std::is_same<I2::pointer, wchar_t*>::value)`。该模板的必要谓词：`I2::pointer`、`wchar_t*` 必须满足“类型相同”。 [types.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L57)

<a id="read-5987f3e4b10166"></a> `(cuda::std::is_same<I2::reference, const unsigned&>::value)`。该模板的必要谓词：`I2::reference`、`const unsigned&` 必须满足“类型相同”。 [types.pass.cpp 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L64)

<a id="read-1402247b457939"></a> `(cuda::std::is_same<I2::reference, void>::value)`。该模板的必要谓词：`I2::reference`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L50)

<a id="read-2e2e4b2a8ccae7"></a> `(cuda::std::is_same<I2::reference, void>::value)`。该模板的必要谓词：`I2::reference`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L54)

<a id="read-b81f61ab80c256"></a> `(cuda::std::is_same<I2::reference, wchar_t>::value)`。该模板的必要谓词：`I2::reference`、`wchar_t` 必须满足“类型相同”。 [types.pass.cpp 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L58)

<a id="read-6208f568a0466e"></a> `(cuda::std::is_same<I2::streambuf_type, cuda::std::wstreambuf>::value)`。该模板的必要谓词：`I2::streambuf_type`、`cuda::std::wstreambuf` 必须满足“类型相同”。 [types.pass.cpp 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L62)

<a id="read-03cdf0d688a46e"></a> `(cuda::std::is_same<I2::streambuf_type, cuda::std::wstreambuf>::value)`。该模板的必要谓词：`I2::streambuf_type`、`cuda::std::wstreambuf` 必须满足“类型相同”。 [types.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L53)

<a id="read-1d622662bc1cb4"></a> `(cuda::std::is_same<I2::traits_type, cuda::std::char_traits<wchar_t>>::value)`。该模板的必要谓词：`I2::traits_type`、`cuda::std::char_traits<wchar_t>` 必须满足“类型相同”。 [types.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L60)

<a id="read-018030643eaae5"></a> `(cuda::std::is_same<I2::traits_type, cuda::std::char_traits<wchar_t>>::value)`。该模板的必要谓词：`I2::traits_type`、`cuda::std::char_traits<wchar_t>` 必须满足“类型相同”。 [types.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L52)

<a id="read-570f2686018733"></a> `(cuda::std::is_same<I2::traits_type, cuda::std::char_traits<wchar_t>>::value)`。该模板的必要谓词：`I2::traits_type`、`cuda::std::char_traits<wchar_t>` 必须满足“类型相同”。 [types.pass.cpp 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L66)

<a id="read-7870362f8c2bf1"></a> `(cuda::std::is_same<I2::traits_type, cuda::std::char_traits<wchar_t>>::value)`。该模板的必要谓词：`I2::traits_type`、`cuda::std::char_traits<wchar_t>` 必须满足“类型相同”。 [types.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L56)

<a id="read-4bd19a8712c119"></a> `(cuda::std::is_same<I2::value_type, unsigned>::value)`。该模板的必要谓词：`I2::value_type`、`unsigned` 必须满足“类型相同”。 [types.pass.cpp 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L61)

<a id="read-460d7e479c4c58"></a> `(cuda::std::is_same<I2::value_type, void>::value)`。该模板的必要谓词：`I2::value_type`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L47)

<a id="read-9fd2d74d61136a"></a> `(cuda::std::is_same<I2::value_type, void>::value)`。该模板的必要谓词：`I2::value_type`、`void` 必须满足“类型相同”。 [types.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L47)

<a id="read-3ad6c6bd114c38"></a> `(cuda::std::is_same<I2::value_type, wchar_t>::value)`。该模板的必要谓词：`I2::value_type`、`wchar_t` 必须满足“类型相同”。 [types.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L55)

<a id="read-b3cfe759957d42"></a> `(cuda::std::is_same<It::difference_type, cuda::std::ptrdiff_t>::value)`。该模板的必要谓词：`It::difference_type`、`cuda::std::ptrdiff_t` 必须满足“类型相同”。 [const_volatile_pointer.pass.cpp 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_volatile_pointer.pass.cpp#L26)

<a id="read-fcea36502315f9"></a> `(cuda::std::is_same<It::difference_type, cuda::std::ptrdiff_t>::value)`。该模板的必要谓词：`It::difference_type`、`cuda::std::ptrdiff_t` 必须满足“类型相同”。 [volatile_pointer.pass.cpp 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/volatile_pointer.pass.cpp#L26)

<a id="read-8f9eb10c367026"></a> `(cuda::std::is_same<It::difference_type, cuda::std::ptrdiff_t>::value)`。该模板的必要谓词：`It::difference_type`、`cuda::std::ptrdiff_t` 必须满足“类型相同”。 [pointer.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/pointer.pass.cpp#L33)

<a id="read-ff23854effe583"></a> `(cuda::std::is_same<It::difference_type, cuda::std::ptrdiff_t>::value)`。该模板的必要谓词：`It::difference_type`、`cuda::std::ptrdiff_t` 必须满足“类型相同”。 [const_pointer.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_pointer.pass.cpp#L33)

<a id="read-0dd16c3ef9c160"></a> `(cuda::std::is_same<It::difference_type, int>::value)`。该模板的必要谓词：`It::difference_type`、`int` 必须满足“类型相同”。 [iterator.pass.cpp 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L72)

<a id="read-b123e9f224460f"></a> `(cuda::std::is_same<It::difference_type, std::ptrdiff_t>::value)`。该模板的必要谓词：`It::difference_type`、`std::ptrdiff_t` 必须满足“类型相同”。 [iterator.pass.cpp 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L82)

<a id="read-d766ce3b976258"></a> `(cuda::std::is_same<It::difference_type, unsigned short>::value)`。该模板的必要谓词：`It::difference_type`、`unsigned short` 必须满足“类型相同”。 [iterator.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L93)

<a id="read-5a9d8380f9b01e"></a> `(cuda::std::is_same<It::iterator_category, cuda::std::bidirectional_iterator_tag>::value)`。该模板的必要谓词：`It::iterator_category`、`cuda::std::bidirectional_iterator_tag` 必须满足“类型相同”。 [iterator.pass.cpp 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L97)

<a id="read-f568cdc57ce18f"></a> `(cuda::std::is_same<It::iterator_category, cuda::std::forward_iterator_tag>::value)`。该模板的必要谓词：`It::iterator_category`、`cuda::std::forward_iterator_tag` 必须满足“类型相同”。 [iterator.pass.cpp 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L76)

<a id="read-4f8270c40d855f"></a> `(cuda::std::is_same<It::iterator_category, cuda::std::random_access_iterator_tag>::value)`。该模板的必要谓词：`It::iterator_category`、`cuda::std::random_access_iterator_tag` 必须满足“类型相同”。 [const_volatile_pointer.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_volatile_pointer.pass.cpp#L30)

<a id="read-1436cf679ba4c7"></a> `(cuda::std::is_same<It::iterator_category, cuda::std::random_access_iterator_tag>::value)`。该模板的必要谓词：`It::iterator_category`、`cuda::std::random_access_iterator_tag` 必须满足“类型相同”。 [volatile_pointer.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/volatile_pointer.pass.cpp#L30)

<a id="read-11e4bc83223b52"></a> `(cuda::std::is_same<It::iterator_category, cuda::std::random_access_iterator_tag>::value)`。该模板的必要谓词：`It::iterator_category`、`cuda::std::random_access_iterator_tag` 必须满足“类型相同”。 [pointer.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/pointer.pass.cpp#L37)

<a id="read-5d14d996325f38"></a> `(cuda::std::is_same<It::iterator_category, cuda::std::random_access_iterator_tag>::value)`。该模板的必要谓词：`It::iterator_category`、`cuda::std::random_access_iterator_tag` 必须满足“类型相同”。 [const_pointer.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_pointer.pass.cpp#L37)

<a id="read-adf96f80bae4c8"></a> `(cuda::std::is_same<It::iterator_category, std::random_access_iterator_tag>::value)`。该模板的必要谓词：`It::iterator_category`、`std::random_access_iterator_tag` 必须满足“类型相同”。 [iterator.pass.cpp 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L86)

<a id="read-f43d2cf128bc45"></a> `(cuda::std::is_same<It::pointer, A*>::value)`。该模板的必要谓词：`It::pointer`、`A*` 必须满足“类型相同”。 [iterator.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L74)

<a id="read-f18006ce7e0612"></a> `(cuda::std::is_same<It::pointer, A*>::value)`。该模板的必要谓词：`It::pointer`、`A*` 必须满足“类型相同”。 [pointer.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/pointer.pass.cpp#L35)

<a id="read-026691bbbe9c12"></a> `(cuda::std::is_same<It::pointer, const A*>::value)`。该模板的必要谓词：`It::pointer`、`const A*` 必须满足“类型相同”。 [const_pointer.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_pointer.pass.cpp#L35)

<a id="read-c296e5bd520afe"></a> `(cuda::std::is_same<It::pointer, const volatile A*>::value)`。该模板的必要谓词：`It::pointer`、`const volatile A*` 必须满足“类型相同”。 [const_volatile_pointer.pass.cpp 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_volatile_pointer.pass.cpp#L28)

<a id="read-815047aa9f7e30"></a> `(cuda::std::is_same<It::pointer, double*>::value)`。该模板的必要谓词：`It::pointer`、`double*` 必须满足“类型相同”。 [iterator.pass.cpp 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L95)

<a id="read-957df65f886421"></a> `(cuda::std::is_same<It::pointer, int*>::value)`。该模板的必要谓词：`It::pointer`、`int*` 必须满足“类型相同”。 [iterator.pass.cpp 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L84)

<a id="read-5eb69cbf321e6d"></a> `(cuda::std::is_same<It::pointer, volatile A*>::value)`。该模板的必要谓词：`It::pointer`、`volatile A*` 必须满足“类型相同”。 [volatile_pointer.pass.cpp 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/volatile_pointer.pass.cpp#L28)

<a id="read-e112b0c194f33d"></a> `(cuda::std::is_same<It::reference, A&>::value)`。该模板的必要谓词：`It::reference`、`A&` 必须满足“类型相同”。 [iterator.pass.cpp 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/iterator.pass.cpp#L75)

<a id="read-b228fb2a7f75b0"></a> `(cuda::std::is_same<It::reference, A&>::value)`。该模板的必要谓词：`It::reference`、`A&` 必须满足“类型相同”。 [pointer.pass.cpp 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/pointer.pass.cpp#L36)

<a id="read-13e407361b79f3"></a> `(cuda::std::is_same<It::reference, const A&>::value)`。该模板的必要谓词：`It::reference`、`const A&` 必须满足“类型相同”。 [const_pointer.pass.cpp 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_pointer.pass.cpp#L36)

<a id="read-415d5d5fabed37"></a> `(cuda::std::is_same<It::reference, const volatile A&>::value)`。该模板的必要谓词：`It::reference`、`const volatile A&` 必须满足“类型相同”。 [const_volatile_pointer.pass.cpp 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/iterator.traits/const_volatile_pointer.pass.cpp#L29)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
