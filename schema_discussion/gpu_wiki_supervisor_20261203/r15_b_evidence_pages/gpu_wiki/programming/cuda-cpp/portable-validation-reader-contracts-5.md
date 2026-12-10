# PORTABLE · 调用与编译的必要条件（5）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-7778a342fbc130"></a> `FLT_DIG == 6`。该模板的必要谓词：`FLT_DIG` 必须等于 `6`。 [cfloat.pass.cpp 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L62)

<a id="read-5a2343cfadd11e"></a> `FLT_EPSILON == 1.19209289550781250000000000000000000e-7f`。该模板的必要谓词：`FLT_EPSILON` 必须等于 `1.19209289550781250000000000000000000e-7f`。 [cfloat.pass.cpp 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L58)

<a id="read-e3a6a81fd38edc"></a> `FLT_HAS_SUBNORM == 1`。该模板的必要谓词：`FLT_HAS_SUBNORM` 必须等于 `1`。 [cfloat.pass.cpp 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L81)

<a id="read-e44f77188c9476"></a> `FLT_MANT_DIG == 24`。该模板的必要谓词：`FLT_MANT_DIG` 必须等于 `24`。 [cfloat.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L65)

<a id="read-d846c38b3eb300"></a> `FLT_MAX == 3.40282346638528859811704183484516925e+38f`。该模板的必要谓词：`FLT_MAX` 必须等于 `3.40282346638528859811704183484516925e+38f`。 [cfloat.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L54)

<a id="read-6ff8b5374926b7"></a> `FLT_MAX_10_EXP == 38`。该模板的必要谓词：`FLT_MAX_10_EXP` 必须等于 `38`。 [cfloat.pass.cpp 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L77)

<a id="read-3963e5796a53d4"></a> `FLT_MAX_EXP == 128`。该模板的必要谓词：`FLT_MAX_EXP` 必须等于 `128`。 [cfloat.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L74)

<a id="read-eeba0f29a07af8"></a> `FLT_MIN == 1.17549435082228750796873653722224568e-38f`。该模板的必要谓词：`FLT_MIN` 必须等于 `1.17549435082228750796873653722224568e-38f`。 [cfloat.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L44)

<a id="read-754936a2b98163"></a> `FLT_MIN_10_EXP == -37`。该模板的必要谓词：`FLT_MIN_10_EXP` 必须等于 `-37`。 [cfloat.pass.cpp 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L71)

<a id="read-5e6cfdb2a5d9a9"></a> `FLT_MIN_EXP == -125`。该模板的必要谓词：`FLT_MIN_EXP` 必须等于 `-125`。 [cfloat.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L68)

<a id="read-307a8ba2d30b52"></a> `FLT_RADIX == 2`。该模板的必要谓词：`FLT_RADIX` 必须等于 `2`。 [cfloat.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L24)

<a id="read-8e3e5a163842d2"></a> `FLT_TRUE_MIN == 1.40129846432481707092372958328991613e-45f`。该模板的必要谓词：`FLT_TRUE_MIN` 必须等于 `1.40129846432481707092372958328991613e-45f`。 [cfloat.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L49)

<a id="read-af4d23df167c4f"></a> `FragmentIn::kElements == FragmentOut::kElements`。该模板的必要谓词：`FragmentIn::kElements` 必须等于 `FragmentOut::kElements`。 [unary_op.h 第 56 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/thread/unary_op.h#L56)

<a id="read-8485288056a548"></a> `FragmentIn::kElements == FragmentOut::kElements`。该模板的必要谓词：`FragmentIn::kElements` 必须等于 `FragmentOut::kElements`。 [unary_op.h 第 56 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/thread/unary_op.h#L56)

<a id="read-0dd5c6fdfc97d4"></a> `FragmentIn::kElements == FragmentOut::kElements`。该模板的必要谓词：`FragmentIn::kElements` 必须等于 `FragmentOut::kElements`。 [unary_op.h 第 56 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/thread/unary_op.h#L56)

<a id="read-785af001ed5de9"></a> `INFRA_RE.search(text_of(v))`。当 `INFRA_RE.search(text_of(v))` 成立时，返回预设值。 [ladder.py 第 71 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/ladder.py#L71)

<a id="read-8538b6da234c1f"></a> `INT16_MAX == 32767`。该模板的必要谓词：`INT16_MAX` 必须等于 `32767`。 [cstdint.pass.cpp 第 123 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L123)

<a id="read-143e197b6df561"></a> `INT16_MIN == -32768`。该模板的必要谓词：`INT16_MIN` 必须等于 `-32768`。 [cstdint.pass.cpp 第 117 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L117)

<a id="read-fb993a241b3508"></a> `INT32_MAX == 2147483647`。该模板的必要谓词：`INT32_MAX` 必须等于 `2147483647`。 [cstdint.pass.cpp 第 124 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L124)

<a id="read-b01e347fed082f"></a> `INT32_MIN == -2147483647 - 1`。该模板的必要谓词：`INT32_MIN` 必须等于 `-2147483647 - 1`。 [cstdint.pass.cpp 第 118 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L118)

<a id="read-1a2d488d5f215d"></a> `INT64_MAX == 9223372036854775807LL`。该模板的必要谓词：`INT64_MAX` 必须等于 `9223372036854775807LL`。 [cstdint.pass.cpp 第 125 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L125)

<a id="read-b9763d8c815641"></a> `INT64_MIN == -9223372036854775807LL - 1`。该模板的必要谓词：`INT64_MIN` 必须等于 `-9223372036854775807LL - 1`。 [cstdint.pass.cpp 第 119 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L119)

<a id="read-c97c1eb16a628b"></a> `INT8_MAX == 127`。该模板的必要谓词：`INT8_MAX` 必须等于 `127`。 [cstdint.pass.cpp 第 122 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L122)

<a id="read-a17e776ec9cd02"></a> `INT8_MIN == -128`。该模板的必要谓词：`INT8_MIN` 必须等于 `-128`。 [cstdint.pass.cpp 第 116 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L116)

<a id="read-d5a66e98ebd697"></a> `INTMAX_MAX == cuda::std::numeric_limits<cuda::std::intmax_t>::max()`。该模板的必要谓词：`INTMAX_MAX` 必须等于 `cuda::std::numeric_limits<cuda::std::intmax_t>::max()`。 [cstdint.pass.cpp 第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L182)

<a id="read-e685d357ef6e51"></a> `INTMAX_MIN == cuda::std::numeric_limits<cuda::std::intmax_t>::min()`。该模板的必要谓词：`INTMAX_MIN` 必须等于 `cuda::std::numeric_limits<cuda::std::intmax_t>::min()`。 [cstdint.pass.cpp 第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L179)

<a id="read-28b5064b14cd9f"></a> `INTPTR_MAX == cuda::std::numeric_limits<cuda::std::intptr_t>::max()`。该模板的必要谓词：`INTPTR_MAX` 必须等于 `cuda::std::numeric_limits<cuda::std::intptr_t>::max()`。 [cstdint.pass.cpp 第 173 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L173)

<a id="read-520e6b15cefacc"></a> `INTPTR_MIN == cuda::std::numeric_limits<cuda::std::intptr_t>::min()`。该模板的必要谓词：`INTPTR_MIN` 必须等于 `cuda::std::numeric_limits<cuda::std::intptr_t>::min()`。 [cstdint.pass.cpp 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L170)

<a id="read-b39a3a9a6c5b75"></a> `INT_FAST16_MAX >= 32767`。该模板的必要谓词：`INT_FAST16_MAX` 最小为 `32767`。 [cstdint.pass.cpp 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L141)

<a id="read-c398725b9739a7"></a> `INT_FAST16_MIN <= -32768`。该模板的必要谓词：`INT_FAST16_MIN` 最大为 `-32768`。 [cstdint.pass.cpp 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L135)

<a id="read-562cb8cd299c2b"></a> `INT_FAST32_MAX >= 2147483647`。该模板的必要谓词：`INT_FAST32_MAX` 最小为 `2147483647`。 [cstdint.pass.cpp 第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L142)

<a id="read-a38c728871a400"></a> `INT_FAST32_MIN <= -2147483647 - 1`。该模板的必要谓词：`INT_FAST32_MIN` 最大为 `-2147483647 - 1`。 [cstdint.pass.cpp 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L136)

<a id="read-585f97ec886c1c"></a> `INT_FAST64_MAX >= 9223372036854775807LL`。该模板的必要谓词：`INT_FAST64_MAX` 最小为 `9223372036854775807LL`。 [cstdint.pass.cpp 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L143)

<a id="read-843a69b89e3e74"></a> `INT_FAST64_MIN <= -9223372036854775807LL - 1`。该模板的必要谓词：`INT_FAST64_MIN` 最大为 `-9223372036854775807LL - 1`。 [cstdint.pass.cpp 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L137)

<a id="read-80a6bfc99f66a1"></a> `INT_FAST8_MAX >= 127`。该模板的必要谓词：`INT_FAST8_MAX` 最小为 `127`。 [cstdint.pass.cpp 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L140)

<a id="read-d140548b42b32c"></a> `INT_FAST8_MIN <= -128`。该模板的必要谓词：`INT_FAST8_MIN` 最大为 `-128`。 [cstdint.pass.cpp 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L134)

<a id="read-4f109b3e55d914"></a> `LDGS * VEC_COLS_PER_LDG == VEC_COLS`。该模板的必要谓词：`LDGS * VEC_COLS_PER_LDG` 必须等于 `VEC_COLS`。 [ln_kernel_traits.h 第 162 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L162)

<a id="read-9e4862acc8a908"></a> `MAX_EXP == detail::maximum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。该模板的必要谓词：`MAX_EXP` 必须等于 `detail::maximum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。 [exmy_base.h 第 450 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/exmy_base.h#L450)

<a id="read-bf323ea27b1fbd"></a> `MAX_EXP == detail::maximum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。该模板的必要谓词：`MAX_EXP` 必须等于 `detail::maximum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。 [exmy_base.h 第 438 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/exmy_base.h#L438)

<a id="read-4c7adce09612e7"></a> `MAX_EXP == detail::maximum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。该模板的必要谓词：`MAX_EXP` 必须等于 `detail::maximum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。 [exmy_base.h 第 450 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/exmy_base.h#L450)

<a id="read-bec2659a5a30e6"></a> `MAX_EXP == detail::maximum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。该模板的必要谓词：`MAX_EXP` 必须等于 `detail::maximum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。 [exmy_base.h 第 450 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/exmy_base.h#L450)

<a id="read-2ab73d4383b18f"></a> `MAX_VALUE == max_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。该模板的必要谓词：`MAX_VALUE` 必须等于 `max_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。 [exmy_base.h 第 457 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/exmy_base.h#L457)

<a id="read-ae79cf6333f6d7"></a> `MAX_VALUE == max_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。该模板的必要谓词：`MAX_VALUE` 必须等于 `max_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。 [exmy_base.h 第 445 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/exmy_base.h#L445)

<a id="read-3af741126c8194"></a> `MAX_VALUE == max_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。该模板的必要谓词：`MAX_VALUE` 必须等于 `max_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。 [exmy_base.h 第 457 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/exmy_base.h#L457)

<a id="read-72c6830622095f"></a> `MAX_VALUE == max_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。该模板的必要谓词：`MAX_VALUE` 必须等于 `max_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE>()`。 [exmy_base.h 第 457 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/exmy_base.h#L457)

<a id="read-5f20e360dfdd85"></a> `MIN_EXP == detail::minimum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。该模板的必要谓词：`MIN_EXP` 必须等于 `detail::minimum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。 [exmy_base.h 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/exmy_base.h#L451)

<a id="read-49148f1d693ee1"></a> `MIN_EXP == detail::minimum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。该模板的必要谓词：`MIN_EXP` 必须等于 `detail::minimum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。 [exmy_base.h 第 439 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/exmy_base.h#L439)

<a id="read-4f23bca74f1313"></a> `MIN_EXP == detail::minimum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。该模板的必要谓词：`MIN_EXP` 必须等于 `detail::minimum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。 [exmy_base.h 第 451 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/exmy_base.h#L451)

<a id="read-5b6a9f2715f283"></a> `MIN_EXP == detail::minimum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。该模板的必要谓词：`MIN_EXP` 必须等于 `detail::minimum_exponent_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。 [exmy_base.h 第 451 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/exmy_base.h#L451)

<a id="read-157657dbbb32e4"></a> `MIN_VALUE == min_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE, IS_SIGNED>()`。该模板的必要谓词：`MIN_VALUE` 必须等于 `min_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE, IS_SIGNED>()`。 [exmy_base.h 第 458 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/exmy_base.h#L458)

<a id="read-17115b5eec2a53"></a> `MIN_VALUE == min_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE, IS_SIGNED>()`。该模板的必要谓词：`MIN_VALUE` 必须等于 `min_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE, IS_SIGNED>()`。 [exmy_base.h 第 446 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/exmy_base.h#L446)

<a id="read-0ad41aeab1db4a"></a> `MIN_VALUE == min_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE, IS_SIGNED>()`。该模板的必要谓词：`MIN_VALUE` 必须等于 `min_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE, IS_SIGNED>()`。 [exmy_base.h 第 458 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/exmy_base.h#L458)

<a id="read-164f2e137ab981"></a> `MIN_VALUE == min_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE, IS_SIGNED>()`。该模板的必要谓词：`MIN_VALUE` 必须等于 `min_value_cxx17<Storage, NUM_EXPONENT_BITS, NUM_MANTISSA_BITS, NAN_TYPE, IS_SIGNED>()`。 [exmy_base.h 第 458 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/exmy_base.h#L458)

<a id="read-39838b5693d19d"></a> `MmaCore::WarpCount::kCount == kNumWarpsPerBlock`。该模板的必要谓词：`MmaCore::WarpCount::kCount` 必须等于 `kNumWarpsPerBlock`。 [default_fmha_grouped.h 第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L170)

<a id="read-bd6c8829ec7e78"></a> `MmaCore::WarpCount::kCount == kNumWarpsPerBlock`。该模板的必要谓词：`MmaCore::WarpCount::kCount` 必须等于 `kNumWarpsPerBlock`。 [default_fmha_grouped.h 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L170)

<a id="read-dc93f73f6bb6b3"></a> `NCCL_GIN_MAX_CONNECTIONS == 4`。该模板的必要谓词：`NCCL_GIN_MAX_CONNECTIONS` 必须等于 `4`。 [gin__funcs.h 第 86 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L86)

<a id="read-37cb8449cabf76"></a> `NET_IB_MAX_REQUESTS <= 256`。该模板的必要谓词：`NET_IB_MAX_REQUESTS` 最大为 `256`。 [common.h 第 298 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.h#L298)

<a id="read-e2e12ee48ffd6b"></a> `NON_MECHANISM_RE.search(mechanism)`。当 `NON_MECHANISM_RE.search(mechanism)` 成立时，返回预设值。 [audit_anti_strategy.py 第 195 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/audit_anti_strategy.py#L195)

<a id="read-53c72097a535ac"></a> `NON_MECHANISM_RE.search(text) and (not MECHANISM_RE.search(text))`。当 （`NON_MECHANISM_RE.search(text)`） 且 （以下条件不成立（`MECHANISM_RE.search(text)`）） 成立时，转到局部返回分支。 [partition.py 第 82 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/opt-trace-mining/scripts/partition.py#L82)

<a id="read-96b344c239f408"></a> `NUM_BITS >= (NUM_EXPONENT_BITS + NUM_MANTISSA_BITS + uint32_t(IS_SIGNED))`。该模板的必要谓词：`NUM_BITS` 最小为 `(NUM_EXPONENT_BITS + NUM_MANTISSA_BITS + uint32_t(IS_SIGNED))`。 [exmy_base.h 第 419 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/exmy_base.h#L419)

<a id="read-ca0119cc8ae5e4"></a> `NUM_BITS >= (NUM_EXPONENT_BITS + NUM_MANTISSA_BITS + uint32_t(IS_SIGNED))`。该模板的必要谓词：`NUM_BITS` 最小为 `(NUM_EXPONENT_BITS + NUM_MANTISSA_BITS + uint32_t(IS_SIGNED))`。 [exmy_base.h 第 407 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/exmy_base.h#L407)

<a id="read-b7072b4f0cc6dc"></a> `NUM_BITS >= (NUM_EXPONENT_BITS + NUM_MANTISSA_BITS + uint32_t(IS_SIGNED))`。该模板的必要谓词：`NUM_BITS` 最小为 `(NUM_EXPONENT_BITS + NUM_MANTISSA_BITS + uint32_t(IS_SIGNED))`。 [exmy_base.h 第 419 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/exmy_base.h#L419)

<a id="read-a9516288bea2f3"></a> `NUM_BITS >= (NUM_EXPONENT_BITS + NUM_MANTISSA_BITS + uint32_t(IS_SIGNED))`。该模板的必要谓词：`NUM_BITS` 最小为 `(NUM_EXPONENT_BITS + NUM_MANTISSA_BITS + uint32_t(IS_SIGNED))`。 [exmy_base.h 第 419 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/exmy_base.h#L419)

<a id="read-f2198f5891bb4f"></a> `NUM_V_BLOCKS * H * num_seqs >= num_sms`。当 `NUM_V_BLOCKS * H * num_seqs` 至少为 `num_sms` 成立时，返回 False。 [chunk_delta_h.py 第 133 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/chunk_delta_h.py#L133)

<a id="read-9f4c54975e9d8b"></a> `Nq > MAX_MASK_GRAD_SEQLEN or Nkv > MAX_MASK_GRAD_SEQLEN`。当 （`Nq` 大于 `MAX_MASK_GRAD_SEQLEN`） 或 （`Nkv` 大于 `MAX_MASK_GRAD_SEQLEN`） 成立时，返回预设值。 [_runner_bwd.py 第 586 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L586)

<a id="read-fa202cf599a90e"></a> `NumExpBitsMinusOne <= 31u`。该模板的必要谓词：`NumExpBitsMinusOne` 最大为 `31u`。 [exmy_base.h 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/exmy_base.h#L110)

<a id="read-4bcdaab8e729bd"></a> `NumExpBitsMinusOne <= 31u`。该模板的必要谓词：`NumExpBitsMinusOne` 最大为 `31u`。 [exmy_base.h 第 108 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/exmy_base.h#L108)

<a id="read-e0538f75b10a8d"></a> `NumExpBitsMinusOne <= 31u`。该模板的必要谓词：`NumExpBitsMinusOne` 最大为 `31u`。 [exmy_base.h 第 110 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/exmy_base.h#L110)

<a id="read-0de221ecd04fb9"></a> `NumExpBitsMinusOne <= 31u`。该模板的必要谓词：`NumExpBitsMinusOne` 最大为 `31u`。 [exmy_base.h 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/exmy_base.h#L110)

<a id="read-df898eefb6216f"></a> `NumMantissaBits <= static_cast<uint32_t>(cutlass::platform::numeric_limits<int32_t>::max())`。该模板的必要谓词：`NumMantissaBits` 最大为 `static_cast<uint32_t>(cutlass::platform::numeric_limits<int32_t>::max())`。 [exmy_base.h 第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/exmy_base.h#L95)

<a id="read-25f0a425d24937"></a> `NumMantissaBits <= static_cast<uint32_t>(cutlass::platform::numeric_limits<int32_t>::max())`。该模板的必要谓词：`NumMantissaBits` 最大为 `static_cast<uint32_t>(cutlass::platform::numeric_limits<int32_t>::max())`。 [exmy_base.h 第 95 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/exmy_base.h#L95)

<a id="read-13eaae78c55d90"></a> `NumMantissaBits <= static_cast<uint32_t>(cutlass::platform::numeric_limits<int32_t>::max())`。该模板的必要谓词：`NumMantissaBits` 最大为 `static_cast<uint32_t>(cutlass::platform::numeric_limits<int32_t>::max())`。 [exmy_base.h 第 95 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/exmy_base.h#L95)

<a id="read-160fdee6fdde45"></a> `NumMantissaBits <= static_cast<uint32_t>(cutlass::platform::numeric_limits<int32_t>::max())`。该模板的必要谓词：`NumMantissaBits` 最大为 `static_cast<uint32_t>(cutlass::platform::numeric_limits<int32_t>::max())`。 [exmy_base.h 第 95 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/exmy_base.h#L95)

<a id="read-b3f208a990deba"></a> `OutputTileShape::kC == Shape::kColumn`。该模板的必要谓词：`OutputTileShape::kC` 必须等于 `Shape::kColumn`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L112)

<a id="read-3a91cd592ab92c"></a> `OutputTileShape::kC == Shape::kColumn`。该模板的必要谓词：`OutputTileShape::kC` 必须等于 `Shape::kColumn`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h 第 112 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L112)

<a id="read-a8d737cdb20aff"></a> `OutputTileShape::kC == Shape::kColumn`。该模板的必要谓词：`OutputTileShape::kC` 必须等于 `Shape::kColumn`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L100)

<a id="read-99aebe7aa8c81c"></a> `OutputTileShape::kC == Shape::kColumn`。该模板的必要谓词：`OutputTileShape::kC` 必须等于 `Shape::kColumn`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h 第 100 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L100)

<a id="read-a5bf03188a13d1"></a> `OutputTileShape::kC == Shape::kColumn`。该模板的必要谓词：`OutputTileShape::kC` 必须等于 `Shape::kColumn`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L100)

<a id="read-c2c5d1882b9546"></a> `OutputTileShape::kC == Shape::kColumn`。该模板的必要谓词：`OutputTileShape::kC` 必须等于 `Shape::kColumn`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L112)

<a id="read-b2604dcfa2fb06"></a> `OutputTileShape::kN == 1`。该模板的必要谓词：`OutputTileShape::kN` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L111)

<a id="read-42f851adc88b37"></a> `OutputTileShape::kN == 1`。该模板的必要谓词：`OutputTileShape::kN` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h 第 111 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L111)

<a id="read-705a79ad890b2d"></a> `OutputTileShape::kN == 1`。该模板的必要谓词：`OutputTileShape::kN` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L99)

<a id="read-c8e20b84c3038c"></a> `OutputTileShape::kN == 1`。该模板的必要谓词：`OutputTileShape::kN` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h 第 99 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L99)

<a id="read-8dea6b1e34baba"></a> `OutputTileShape::kN == 1`。该模板的必要谓词：`OutputTileShape::kN` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L99)

<a id="read-5fd62138cfeddd"></a> `OutputTileShape::kN == 1`。该模板的必要谓词：`OutputTileShape::kN` 必须等于 `1`。 [depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L111)

<a id="read-6f69c3e769f112"></a> `PTRDIFF_MAX == cuda::std::numeric_limits<cuda::std::ptrdiff_t>::max()`。该模板的必要谓词：`PTRDIFF_MAX` 必须等于 `cuda::std::numeric_limits<cuda::std::ptrdiff_t>::max()`。 [cstdint.pass.cpp 第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L191)

<a id="read-34e8da177ab806"></a> `PTRDIFF_MIN == cuda::std::numeric_limits<cuda::std::ptrdiff_t>::min()`。该模板的必要谓词：`PTRDIFF_MIN` 必须等于 `cuda::std::numeric_limits<cuda::std::ptrdiff_t>::min()`。 [cstdint.pass.cpp 第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cstdint/cstdint.syn/cstdint.pass.cpp#L188)

<a id="read-8456daf9f5616f"></a> `R::num == -1 && R::den == 2`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `-1`）；（`R::den` 必须等于 `2`）。 [ratio_add.pass.cpp 第 43 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_add.pass.cpp#L43)

<a id="read-f32867b180476a"></a> `R::num == -1 && R::den == 2`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `-1`）；（`R::den` 必须等于 `2`）。 [ratio_divide.pass.cpp 第 31 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_divide.pass.cpp#L31)

<a id="read-2fab5990a1de5e"></a> `R::num == -1 && R::den == 2`。该模板的必要谓词：同时满足：（`R::num` 必须等于 `-1`）；（`R::den` 必须等于 `2`）。 [ratio_multiply.pass.cpp 第 31 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/ratio/ratio.arithmetic/ratio_multiply.pass.cpp#L31)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
