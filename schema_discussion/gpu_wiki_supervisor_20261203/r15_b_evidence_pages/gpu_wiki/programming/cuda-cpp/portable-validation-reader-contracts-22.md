# PORTABLE · 调用与编译的必要条件（22）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-baaf8afae85dfb"></a> `size1::size() == 1`。该模板的必要谓词：`size1::size()` 必须等于 `1`。 [integer_seq.pass.cpp 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/intseq/intseq.intseq/integer_seq.pass.cpp#L40)

<a id="read-2c137bda7333eb"></a> `sizeof(A) == 0`。该模板的必要谓词：`A 的字节数` 必须等于 `0`。 [make_unique.sizezero.pass.cpp 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/smartptr/unique.ptr/unique.ptr.create/make_unique.sizezero.pass.cpp#L26)

<a id="read-7216ccb3fa0526"></a> `sizeof(BYTES_PER_LDG) == 4`。该模板的必要谓词：`BYTES_PER_LDG 的字节数` 必须等于 `4`。 [ln_kernel_traits.h 第 62 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L62)

<a id="read-fff5ac15339653"></a> `sizeof(Src) <= sizeof(Dst)`。该模板的必要谓词：`Src 的字节数` 最大为 `Dst 的字节数`。 [exmy_base.h 第 56 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/exmy_base.h#L56)

<a id="read-48cf24da958bff"></a> `sizeof(Src) <= sizeof(Dst)`。该模板的必要谓词：`Src 的字节数` 最大为 `Dst 的字节数`。 [exmy_base.h 第 56 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/exmy_base.h#L56)

<a id="read-3289cc72fe749b"></a> `sizeof(Src) <= sizeof(Dst)`。该模板的必要谓词：`Src 的字节数` 最大为 `Dst 的字节数`。 [exmy_base.h 第 56 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/exmy_base.h#L56)

<a id="read-6a7417c346ac34"></a> `sizeof(Src) <= sizeof(Dst)`。该模板的必要谓词：`Src 的字节数` 最大为 `Dst 的字节数`。 [exmy_base.h 第 56 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/exmy_base.h#L56)

<a id="read-36edfef7deb9a3"></a> `sizeof(T) <= 8`。该模板的必要谓词：`T 的字节数` 最大为 `8`。 [gin__funcs.h 第 494 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L494)

<a id="read-e81ed4db819528"></a> `sizeof(T) <= sizeof(uint64_t)`。该模板的必要谓词：`T 的字节数` 最大为 `uint64_t 的字节数`。 [gin__funcs.h 第 609 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L609)

<a id="read-6422c70f217107"></a> `sizeof(T1) == 10`。该模板的必要谓词：`T1 的字节数` 必须等于 `10`。 [aligned_union.pass.cpp 第 28 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.trans/meta.trans.other/aligned_union.pass.cpp#L28)

<a id="read-3894881d2f17b3"></a> `sizeof(T1) == 12`。该模板的必要谓词：`T1 的字节数` 必须等于 `12`。 [aligned_union.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.trans/meta.trans.other/aligned_union.pass.cpp#L44)

<a id="read-83115bb7fd008f"></a> `sizeof(T1) == 16`。该模板的必要谓词：`T1 的字节数` 必须等于 `16`。 [aligned_union.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.trans/meta.trans.other/aligned_union.pass.cpp#L52)

<a id="read-4883a0feed92f9"></a> `sizeof(T1) == 4`。该模板的必要谓词：`T1 的字节数` 必须等于 `4`。 [aligned_union.pass.cpp 第 76 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.trans/meta.trans.other/aligned_union.pass.cpp#L76)

<a id="read-b9429200ffc430"></a> `sizeof(TYPE) < 16`。该模板的必要谓词：`TYPE 的字节数` 必须小于 `16`。 [host.h 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__atomic/functions/host.h#L54)

<a id="read-c82e4c119168f1"></a> `sizeof(_B8) == 1`。该模板的必要谓词：`_B8 的字节数` 必须等于 `1`。 [ptx_helper_functions.h 第 157 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/ptx_helper_functions.h#L157)

<a id="read-1e9a86f83f580e"></a> `sizeof(_Tp) == 4`。该模板的必要谓词：`_Tp 的字节数` 必须等于 `4`。 [shfl_sync.h 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/shfl_sync.h#L85)

<a id="read-9beece8b8e793e"></a> `sizeof(_Tp) >= 0`。该模板的必要谓词：`_Tp 的字节数` 最小为 `0`。 [unique_ptr.h 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__memory/unique_ptr.h#L74)

<a id="read-3270af6b18e802"></a> `sizeof(_Up) >= 0`。该模板的必要谓词：`_Up 的字节数` 最小为 `0`。 [unique_ptr.h 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__memory/unique_ptr.h#L95)

<a id="read-78437b313a7c9f"></a> `sizeof(__fmt_parsed_spec<char>) == 16`。该模板的必要谓词：`__fmt_parsed_spec<char> 的字节数` 必须等于 `16`。 [format_spec_parser.h 第 392 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__format/format_spec_parser.h#L392)

<a id="read-08f1366e3a14cd"></a> `sizeof(__fmt_parsed_spec<wchar_t>) == 16`。该模板的必要谓词：`__fmt_parsed_spec<wchar_t> 的字节数` 必须等于 `16`。 [format_spec_parser.h 第 395 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__format/format_spec_parser.h#L395)

<a id="read-2cd3467a25bd46"></a> `sizeof(__fmt_spec_parser<char>) == 16`。该模板的必要谓词：`__fmt_spec_parser<char> 的字节数` 必须等于 `16`。 [format_spec_parser.h 第 1077 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__format/format_spec_parser.h#L1077)

<a id="read-f35009e9856ff2"></a> `sizeof(__fmt_spec_parser<wchar_t>) == 16`。该模板的必要谓词：`__fmt_spec_parser<wchar_t> 的字节数` 必须等于 `16`。 [format_spec_parser.h 第 1079 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__format/format_spec_parser.h#L1079)

<a id="read-1d13e1b053ac79"></a> `sizeof(__rtti_base) == sizeof(uint64_t) + sizeof(void*)`。该模板的必要谓词：`__rtti_base 的字节数` 必须等于 `uint64_t 的字节数 + void* 的字节数`。 [rtti.h 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__utility/__basic_any/rtti.h#L92)

<a id="read-b6da74b9d2eba2"></a> `sizeof(cuda::__basic_any<iempty<>*>) == 2 * sizeof(void*)`。该模板的必要谓词：`cuda::__basic_any<iempty<>*> 的字节数` 必须等于 `2 * void* 的字节数`。 [basic_any.pass.cpp 第 281 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utility/basic_any.pass.cpp#L281)

<a id="read-62f73bc6266d9c"></a> `sizeof(cuda::std::byte) == 1`。该模板的必要谓词：`cuda::std::byte 的字节数` 必须等于 `1`。 [byte.pass.cpp 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.types/byte.pass.cpp#L29)

<a id="read-6664dc003f9248"></a> `sizeof(cuda::std::int16_t) * CHAR_BIT == 16`。该模板的必要谓词：`cuda::std::int16_t 的字节数 * CHAR_BIT` 必须等于 `16`。 [cstdint.pass.cpp 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L27)

<a id="read-40b6922563c7e6"></a> `sizeof(cuda::std::int32_t) * CHAR_BIT == 32`。该模板的必要谓词：`cuda::std::int32_t 的字节数 * CHAR_BIT` 必须等于 `32`。 [cstdint.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L30)

<a id="read-c6bc97177f016b"></a> `sizeof(cuda::std::int64_t) * CHAR_BIT == 64`。该模板的必要谓词：`cuda::std::int64_t 的字节数 * CHAR_BIT` 必须等于 `64`。 [cstdint.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L33)

<a id="read-d69fea3587f430"></a> `sizeof(cuda::std::int8_t) * CHAR_BIT == 8`。该模板的必要谓词：`cuda::std::int8_t 的字节数 * CHAR_BIT` 必须等于 `8`。 [cstdint.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L24)

<a id="read-e50cf08878eb81"></a> `sizeof(cuda::std::int_fast16_t) * CHAR_BIT >= 16`。该模板的必要谓词：`cuda::std::int_fast16_t 的字节数 * CHAR_BIT` 最小为 `16`。 [cstdint.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L53)

<a id="read-46e6a37cac4453"></a> `sizeof(cuda::std::int_fast32_t) * CHAR_BIT >= 32`。该模板的必要谓词：`cuda::std::int_fast32_t 的字节数 * CHAR_BIT` 最小为 `32`。 [cstdint.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L56)

<a id="read-8fe68c2d24351d"></a> `sizeof(cuda::std::int_fast64_t) * CHAR_BIT >= 64`。该模板的必要谓词：`cuda::std::int_fast64_t 的字节数 * CHAR_BIT` 最小为 `64`。 [cstdint.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L59)

<a id="read-0c2588a2c923ea"></a> `sizeof(cuda::std::int_fast8_t) * CHAR_BIT >= 8`。该模板的必要谓词：`cuda::std::int_fast8_t 的字节数 * CHAR_BIT` 最小为 `8`。 [cstdint.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L50)

<a id="read-bbf878b5e51e9d"></a> `sizeof(cuda::std::int_least16_t) * CHAR_BIT >= 16`。该模板的必要谓词：`cuda::std::int_least16_t 的字节数 * CHAR_BIT` 最小为 `16`。 [cstdint.pass.cpp 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L79)

<a id="read-a46e84d45dde82"></a> `sizeof(cuda::std::int_least32_t) * CHAR_BIT >= 32`。该模板的必要谓词：`cuda::std::int_least32_t 的字节数 * CHAR_BIT` 最小为 `32`。 [cstdint.pass.cpp 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L82)

<a id="read-442d169869da02"></a> `sizeof(cuda::std::int_least64_t) * CHAR_BIT >= 64`。该模板的必要谓词：`cuda::std::int_least64_t 的字节数 * CHAR_BIT` 最小为 `64`。 [cstdint.pass.cpp 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L85)

<a id="read-9e038aa1499999"></a> `sizeof(cuda::std::int_least8_t) * CHAR_BIT >= 8`。该模板的必要谓词：`cuda::std::int_least8_t 的字节数 * CHAR_BIT` 最小为 `8`。 [cstdint.pass.cpp 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L76)

<a id="read-f9edf8c34b79ef"></a> `sizeof(cuda::std::intmax_t) >= sizeof(long long)`。该模板的必要谓词：`cuda::std::intmax_t 的字节数` 最小为 `long long 的字节数`。 [cstdint.pass.cpp 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L109)

<a id="read-fbd2f4f8ccddf6"></a> `sizeof(cuda::std::intptr_t) >= sizeof(void*)`。该模板的必要谓词：`cuda::std::intptr_t 的字节数` 最小为 `void* 的字节数`。 [cstdint.pass.cpp 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L102)

<a id="read-a546327e0e86c2"></a> `sizeof(cuda::std::pair<float, int>) == sizeof(float) + sizeof(int)`。该模板的必要谓词：`cuda::std::pair<float, int> 的字节数` 必须等于 `float 的字节数 + int 的字节数`。 [sizeof.pass.cpp 第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/pairs/pairs.general/sizeof.pass.cpp#L16)

<a id="read-75a3239fb47b6a"></a> `sizeof(cuda::std::ptrdiff_t) == sizeof(void*)`。该模板的必要谓词：`cuda::std::ptrdiff_t 的字节数` 必须等于 `void* 的字节数`。 [ptrdiff_t.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.types/ptrdiff_t.pass.cpp#L22)

<a id="read-3fb37b5f1b9c39"></a> `sizeof(cuda::std::size_t) == sizeof(void*)`。该模板的必要谓词：`cuda::std::size_t 的字节数` 必须等于 `void* 的字节数`。 [size_t.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.types/size_t.pass.cpp#L22)

<a id="read-8dfd1bf4b26c81"></a> `sizeof(cuda::std::tuple<cuda::std::tuple<float>, cuda::std::tuple<float>>) == sizeof(float) * 2`。该模板的必要谓词：`cuda::std::tuple<cuda::std::tuple<float>, cuda::std::tuple<float>> 的字节数` 必须等于 `float 的字节数 * 2`。 [sizeof.pass.cpp 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.traits/sizeof.pass.cpp#L21)

<a id="read-af1c7bac28c19c"></a> `sizeof(cuda::std::tuple<float>) == sizeof(float)`。该模板的必要谓词：`cuda::std::tuple<float> 的字节数` 必须等于 `float 的字节数`。 [sizeof.pass.cpp 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.traits/sizeof.pass.cpp#L18)

<a id="read-d994e7407c4eee"></a> `sizeof(cuda::std::uint16_t) * CHAR_BIT == 16`。该模板的必要谓词：`cuda::std::uint16_t 的字节数 * CHAR_BIT` 必须等于 `16`。 [cstdint.pass.cpp 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L40)

<a id="read-d56682b059abdd"></a> `sizeof(cuda::std::uint32_t) * CHAR_BIT == 32`。该模板的必要谓词：`cuda::std::uint32_t 的字节数 * CHAR_BIT` 必须等于 `32`。 [cstdint.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L43)

<a id="read-235c4b7e2d362c"></a> `sizeof(cuda::std::uint64_t) * CHAR_BIT == 64`。该模板的必要谓词：`cuda::std::uint64_t 的字节数 * CHAR_BIT` 必须等于 `64`。 [cstdint.pass.cpp 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L46)

<a id="read-1fc7195c6cbcff"></a> `sizeof(cuda::std::uint8_t) * CHAR_BIT == 8`。该模板的必要谓词：`cuda::std::uint8_t 的字节数 * CHAR_BIT` 必须等于 `8`。 [cstdint.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L37)

<a id="read-f5d36b1a81c7f1"></a> `sizeof(cuda::std::uint_fast16_t) * CHAR_BIT >= 16`。该模板的必要谓词：`cuda::std::uint_fast16_t 的字节数 * CHAR_BIT` 最小为 `16`。 [cstdint.pass.cpp 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L66)

<a id="read-e20c22437103d5"></a> `sizeof(cuda::std::uint_fast32_t) * CHAR_BIT >= 32`。该模板的必要谓词：`cuda::std::uint_fast32_t 的字节数 * CHAR_BIT` 最小为 `32`。 [cstdint.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L69)

<a id="read-c453943e861590"></a> `sizeof(cuda::std::uint_fast64_t) * CHAR_BIT >= 64`。该模板的必要谓词：`cuda::std::uint_fast64_t 的字节数 * CHAR_BIT` 最小为 `64`。 [cstdint.pass.cpp 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L72)

<a id="read-e0f8701d405305"></a> `sizeof(cuda::std::uint_fast8_t) * CHAR_BIT >= 8`。该模板的必要谓词：`cuda::std::uint_fast8_t 的字节数 * CHAR_BIT` 最小为 `8`。 [cstdint.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L63)

<a id="read-ca9e17ca73c0a0"></a> `sizeof(cuda::std::uint_least16_t) * CHAR_BIT >= 16`。该模板的必要谓词：`cuda::std::uint_least16_t 的字节数 * CHAR_BIT` 最小为 `16`。 [cstdint.pass.cpp 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L92)

<a id="read-2bc76f9a40ca22"></a> `sizeof(cuda::std::uint_least32_t) * CHAR_BIT >= 32`。该模板的必要谓词：`cuda::std::uint_least32_t 的字节数 * CHAR_BIT` 最小为 `32`。 [cstdint.pass.cpp 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L95)

<a id="read-31ba9a202c2b9a"></a> `sizeof(cuda::std::uint_least64_t) * CHAR_BIT >= 64`。该模板的必要谓词：`cuda::std::uint_least64_t 的字节数 * CHAR_BIT` 最小为 `64`。 [cstdint.pass.cpp 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L98)

<a id="read-35efeb536d61be"></a> `sizeof(cuda::std::uint_least8_t) * CHAR_BIT >= 8`。该模板的必要谓词：`cuda::std::uint_least8_t 的字节数 * CHAR_BIT` 最小为 `8`。 [cstdint.pass.cpp 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L89)

<a id="read-2c7af35402cf64"></a> `sizeof(cuda::std::uintmax_t) >= sizeof(unsigned long long)`。该模板的必要谓词：`cuda::std::uintmax_t 的字节数` 最小为 `unsigned long long 的字节数`。 [cstdint.pass.cpp 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L112)

<a id="read-976c5182d4fe15"></a> `sizeof(cuda::std::uintptr_t) >= sizeof(void*)`。该模板的必要谓词：`cuda::std::uintptr_t 的字节数` 最小为 `void* 的字节数`。 [cstdint.pass.cpp 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L105)

<a id="read-0dac6743ba1270"></a> `sizeof(expected<char, char>) == 2 * sizeof(char)`。该模板的必要谓词：`expected<char, char> 的字节数` 必须等于 `2 * char 的字节数`。 [object_size.pass.cpp 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L20)

<a id="read-409b6597decc82"></a> `sizeof(expected<int, int>) == 2 * sizeof(int)`。该模板的必要谓词：`expected<int, int> 的字节数` 必须等于 `2 * int 的字节数`。 [object_size.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L22)

<a id="read-05a273e0e61748"></a> `sizeof(expected<long long, char>) == 2 * sizeof(long long)`。该模板的必要谓词：`expected<long long, char> 的字节数` 必须等于 `2 * long long 的字节数`。 [object_size.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L25)

<a id="read-a9444e361df229"></a> `sizeof(expected<long long, int>) == 2 * sizeof(long long)`。该模板的必要谓词：`expected<long long, int> 的字节数` 必须等于 `2 * long long 的字节数`。 [object_size.pass.cpp 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L27)

<a id="read-338e7f970fd290"></a> `sizeof(expected<long long, long long>) == 2 * sizeof(long long)`。该模板的必要谓词：`expected<long long, long long> 的字节数` 必须等于 `2 * long long 的字节数`。 [object_size.pass.cpp 第 23 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L23)

<a id="read-a75c8c4bf8475f"></a> `sizeof(expected<long long, short>) == 2 * sizeof(long long)`。该模板的必要谓词：`expected<long long, short> 的字节数` 必须等于 `2 * long long 的字节数`。 [object_size.pass.cpp 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L26)

<a id="read-18ef701f857003"></a> `sizeof(expected<short, short>) == 2 * sizeof(short)`。该模板的必要谓词：`expected<short, short> 的字节数` 必须等于 `2 * short 的字节数`。 [object_size.pass.cpp 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L21)

<a id="read-faa6597cefcf33"></a> `sizeof(expected<void, char>) == 2 * sizeof(char)`。该模板的必要谓词：`expected<void, char> 的字节数` 必须等于 `2 * char 的字节数`。 [object_size.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L30)

<a id="read-76e1eafb600d39"></a> `sizeof(expected<void, int>) == 2 * sizeof(int)`。该模板的必要谓词：`expected<void, int> 的字节数` 必须等于 `2 * int 的字节数`。 [object_size.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L32)

<a id="read-2dac168e725d1c"></a> `sizeof(expected<void, long long>) == 2 * sizeof(long long)`。该模板的必要谓词：`expected<void, long long> 的字节数` 必须等于 `2 * long long 的字节数`。 [object_size.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L33)

<a id="read-b87225b347774a"></a> `sizeof(expected<void, short>) == 2 * sizeof(short)`。该模板的必要谓词：`expected<void, short> 的字节数` 必须等于 `2 * short 的字节数`。 [object_size.pass.cpp 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/expected/expected.void/object_size.pass.cpp#L31)

<a id="read-2d81cb6870a7ac"></a> `sizeof(i) == sizeof(c)`。该模板的必要谓词：`i 的字节数` 必须等于 `c 的字节数`。 [endian.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/bit/bit.endian/endian.pass.cpp#L34)

<a id="read-e266b4fc5ad568"></a> `sizeof(input_t) <= sizeof(residual_t)`。该模板的必要谓词：`input_t 的字节数` 最大为 `residual_t 的字节数`。 [ln_kernel_traits.h 第 155 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L155)

<a id="read-a4a84f8553d1bc"></a> `sizeof(input_t) == sizeof(output_t)`。该模板的必要谓词：`input_t 的字节数` 必须等于 `output_t 的字节数`。 [ln_kernel_traits.h 第 154 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L154)

<a id="read-4b363457925c8d"></a> `sizeof(nixlUcpWorkerParams) == sizeof(ucp_worker_params_t)`。该模板的必要谓词：`nixlUcpWorkerParams 的字节数` 必须等于 `ucp_worker_params_t 的字节数`。 [ucx_utils.cpp 第 489 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/ucx/ucx_utils.cpp#L489)

<a id="read-47508eb67987f0"></a> `sizeof(optional<char>) == 2 * sizeof(char)`。该模板的必要谓词：`optional<char> 的字节数` 必须等于 `2 * char 的字节数`。 [object_size.pass.cpp 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/optional/optional.object/object_size.pass.cpp#L20)

<a id="read-2f6d90c35507fa"></a> `sizeof(optional<int&>) == sizeof(void*)`。该模板的必要谓词：`optional<int&> 的字节数` 必须等于 `void* 的字节数`。 [object_size.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/optional/optional.object/object_size.pass.cpp#L25)

<a id="read-2165923d7271d9"></a> `sizeof(optional<int>) == 2 * sizeof(int)`。该模板的必要谓词：`optional<int> 的字节数` 必须等于 `2 * int 的字节数`。 [object_size.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/optional/optional.object/object_size.pass.cpp#L22)

<a id="read-2ed62c7be5bea4"></a> `sizeof(optional<long long>) == 2 * sizeof(long long)`。该模板的必要谓词：`optional<long long> 的字节数` 必须等于 `2 * long long 的字节数`。 [object_size.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/optional/optional.object/object_size.pass.cpp#L23)

<a id="read-c2c08fc1d62722"></a> `sizeof(optional<short>) == 2 * sizeof(short)`。该模板的必要谓词：`optional<short> 的字节数` 必须等于 `2 * short 的字节数`。 [object_size.pass.cpp 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/optional/optional.object/object_size.pass.cpp#L21)

<a id="read-b282e6e9596194"></a> `sizeof(struct ncclBootstrapHandle) <= sizeof(ncclUniqueId)`。该模板的必要谓词：`struct ncclBootstrapHandle 的字节数` 最大为 `ncclUniqueId 的字节数`。 [bootstrap.h 第 19 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bootstrap.h#L19)

<a id="read-08069e85229256"></a> `sizeof(struct ncclDevComm_v22907) == 224`。该模板的必要谓词：`struct ncclDevComm_v22907 的字节数` 必须等于 `224`。 [devcomm_v22907.cc 第 67 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22907.cc#L67)

<a id="read-46e14528923ade"></a> `sizeof(struct ncclIbHandle) < NCCL_NET_HANDLE_MAXSIZE`。该模板的必要谓词：`struct ncclIbHandle 的字节数` 必须小于 `NCCL_NET_HANDLE_MAXSIZE`。 [connect.cc 第 472 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L472)

<a id="read-0dd1d8f82605d7"></a> `sizeof(struct rasNotification) <= PIPE_BUF`。该模板的必要谓词：`struct rasNotification 的字节数` 最大为 `PIPE_BUF`。 [ras.cc 第 37 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/ras.cc#L37)

<a id="read-2d23cd4c8b7350"></a> `sizeof(union ibv_gid) == sizeof(struct in6_addr)`。该模板的必要谓词：`union ibv_gid 的字节数` 必须等于 `struct in6_addr 的字节数`。 [ibvwrap.h 第 96 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/ibvwrap.h#L96)

<a id="read-364b0c496d06a6"></a> `sizeof(variant<char, char>) == 2 * sizeof(char)`。该模板的必要谓词：`variant<char, char> 的字节数` 必须等于 `2 * char 的字节数`。 [object_size.pass.cpp 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/object_size.pass.cpp#L27)

<a id="read-bf20667ddd5b04"></a> `sizeof(variant<char, int>) == 2 * sizeof(int)`。该模板的必要谓词：`variant<char, int> 的字节数` 必须等于 `2 * int 的字节数`。 [object_size.pass.cpp 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/object_size.pass.cpp#L29)

<a id="read-132d5797f0e75f"></a> `sizeof(variant<char, long long>) == 2 * sizeof(long long)`。该模板的必要谓词：`variant<char, long long> 的字节数` 必须等于 `2 * long long 的字节数`。 [object_size.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/object_size.pass.cpp#L30)

<a id="read-66addde4ad3810"></a> `sizeof(variant<char, short>) == 2 * sizeof(short)`。该模板的必要谓词：`variant<char, short> 的字节数` 必须等于 `2 * short 的字节数`。 [object_size.pass.cpp 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/object_size.pass.cpp#L28)

<a id="read-6368e329f35183"></a> `sizeof(variant<char>) == 2 * sizeof(char)`。该模板的必要谓词：`variant<char> 的字节数` 必须等于 `2 * char 的字节数`。 [object_size.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/object_size.pass.cpp#L22)

<a id="read-2b742941e72880"></a> `sizeof(variant<int>) == 2 * sizeof(int)`。该模板的必要谓词：`variant<int> 的字节数` 必须等于 `2 * int 的字节数`。 [object_size.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/object_size.pass.cpp#L24)

<a id="read-1dc34164f02ddd"></a> `sizeof(variant<long long>) == 2 * sizeof(long long)`。该模板的必要谓词：`variant<long long> 的字节数` 必须等于 `2 * long long 的字节数`。 [object_size.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/object_size.pass.cpp#L25)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
