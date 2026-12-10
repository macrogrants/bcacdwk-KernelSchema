# PORTABLE primitives · 编译时的形状与类型条件（25）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## vec_dtypes · `vec_t<uint8_t, vec_size>`

<a id="gate-fb57a4e1dacf5c5b"></a> 当 `编译分支 VEC_DTYPES_CUH_` 生效时，`vec_size` 可被 `16` 整除。 [flashinfer@0cb2bc9b 第 1940 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L1940)

## vector_type.compile.pass · `::test`

<a id="gate-1f5e2cf63b1d8dcc"></a> `cuda::has_vector_type_v<T, Size>` 必须等于 `!cuda::std::is_same_v<Ref, void>`。 [cccl@87686768 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L19)

<a id="gate-0ff665c0e531beba"></a> `Vec`、`Ref` 必须满足“类型相同”。 [cccl@87686768 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L18)

<a id="gate-d1d71c4045929f6c"></a> 当 `条件分支 (!cuda::std::is_same_v<Ref, void>)` 生效时，`cuda::scalar_type_t<Vec>`、`T` 必须满足“类型相同”。 [cccl@87686768 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L23)

<a id="gate-8f05ba7c5dd8ea9a"></a> 当 `条件分支 (!cuda::std::is_same_v<Ref, void>)` 生效时，`cuda::vector_size_v<Vec>` 必须等于 `Size`。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L22)

<a id="gate-08cd4a33b36c9b60"></a> `cuda::vector_size_v<dim3>` 必须等于 `3`。 [cccl@87686768 第 262 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L262)

## vector_types_get.pass · `::test`

<a id="gate-8535beb0cb4422c3"></a> `decltype(ret)`、`BaseType&` 必须满足“类型相同”。 [cccl@87686768 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_get.pass.cpp#L96)

<a id="gate-02864d598b3eb740"></a> `decltype(ret)`、`const BaseType&` 必须满足“类型相同”。 [cccl@87686768 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_get.pass.cpp#L103)

## vector_types_structured_bindings.pass · `::test`

<a id="gate-c428d454cd870d2a"></a> 当 `条件分支 (!cuda::std::is_void_v<VType1>)` 生效时，`decltype(ret)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L100)

<a id="gate-f8b2389c9eebaccc"></a> 当 `条件分支 (!cuda::std::is_void_v<VType1>)` 生效时，`decltype(ret)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 203 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L203)

<a id="gate-8859e44f5b6a933c"></a> 当 `条件分支 (!cuda::std::is_void_v<VType1>)` 生效时，`decltype(ret)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L152)

<a id="gate-a87fae837503f731"></a> 当 `条件分支 (!cuda::std::is_void_v<VType1>)` 生效时，`decltype(ret)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 251 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L251)

<a id="gate-272023ca7f5a4e7c"></a> 当 `条件分支 (!cuda::std::is_void_v<VType2>)` 生效时，`decltype(ret1)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L109)

<a id="gate-5823af3182d09b84"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret1)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L121)

<a id="gate-1f84aba899ea3faa"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret1)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L135)

<a id="gate-92149322c6dee8f3"></a> 当 `条件分支 (!cuda::std::is_void_v<VType2>)` 生效时，`decltype(ret1)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 211 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L211)

<a id="gate-e3d2079d02c19567"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret1)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L222)

<a id="gate-f5176ac1d811b2ba"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret1)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L235)

<a id="gate-227ee9fe61b32635"></a> 当 `条件分支 (!cuda::std::is_void_v<VType2>)` 生效时，`decltype(ret1)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L161)

<a id="gate-148d7e670df0e64e"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret1)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 173 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L173)

<a id="gate-45a6a0b05634ca6f"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret1)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L187)

<a id="gate-80cfa62044735e94"></a> 当 `条件分支 (!cuda::std::is_void_v<VType2>)` 生效时，`decltype(ret1)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L258)

<a id="gate-8a2f46882dc81623"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret1)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 269 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L269)

<a id="gate-1648798dd4922cd7"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret1)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 282 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L282)

<a id="gate-d9b7fb39e14469be"></a> 当 `条件分支 (!cuda::std::is_void_v<VType2>)` 生效时，`decltype(ret2)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L110)

<a id="gate-54b3ac2f56860181"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret2)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L122)

<a id="gate-5dd0fba421f4f897"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret2)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L136)

<a id="gate-4acd042a4a476c0d"></a> 当 `条件分支 (!cuda::std::is_void_v<VType2>)` 生效时，`decltype(ret2)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 212 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L212)

<a id="gate-cfb458e7d3920ef1"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret2)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L223)

<a id="gate-7c28fb03619a1f9c"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret2)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L236)

<a id="gate-40e3e56e34167caa"></a> 当 `条件分支 (!cuda::std::is_void_v<VType2>)` 生效时，`decltype(ret2)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 162 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L162)

<a id="gate-5d7c5f5bfbb825b7"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret2)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L174)

<a id="gate-d0830b6cec64e5bb"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret2)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L188)

<a id="gate-0d98873c6f457c23"></a> 当 `条件分支 (!cuda::std::is_void_v<VType2>)` 生效时，`decltype(ret2)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L259)

<a id="gate-7dab555ce00f66a4"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret2)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 270 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L270)

<a id="gate-67f5f82e67f0966b"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret2)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 283 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L283)

<a id="gate-4d3376919d7c02ff"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret3)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L123)

<a id="gate-1a7bedefc70a0a5a"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret3)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L137)

<a id="gate-011e1f625e12a0cd"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret3)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L224)

<a id="gate-174f7dac82ff3be7"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret3)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 237 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L237)

<a id="gate-a1d6e6927ac593eb"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret3)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L175)

<a id="gate-ed78c377bf288bd3"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret3)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L189)

<a id="gate-7a97829f4d791735"></a> 当 `条件分支 (!cuda::std::is_void_v<VType3>)` 生效时，`decltype(ret3)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 271 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L271)

<a id="gate-b89a7b7fac8df121"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret3)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 284 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L284)

<a id="gate-c1bce56eead74ef4"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret4)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L138)

<a id="gate-a60ac6f63dfed69c"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret4)`、`BaseType` 必须满足“类型相同”。 [cccl@87686768 第 238 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L238)

<a id="gate-b41abf23e64b7843"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret4)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L190)

<a id="gate-57e5e12c82452641"></a> 当 `条件分支 (!cuda::std::is_void_v<VType4>)` 生效时，`decltype(ret4)`、`const BaseType` 必须满足“类型相同”。 [cccl@87686768 第 285 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L285)

## vector_types_tuple_size.pass · `vector_types_tuple_size.pass`

<a id="gate-ab06705ff6f943c1"></a> `cuda::std::tuple_size<VType>::value` 必须等于 `Size`。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_tuple_size.pass.cpp#L20)

<a id="gate-ce3e85602544ce81"></a> `cuda::std::tuple_size<const VType>::value` 必须等于 `Size`。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_tuple_size.pass.cpp#L21)

<a id="gate-d2ba4aa34a7c74fd"></a> `cuda::std::tuple_size<const volatile VType>::value` 必须等于 `Size`。 [cccl@87686768 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_tuple_size.pass.cpp#L23)

<a id="gate-33b0e09bdca7401b"></a> `cuda::std::tuple_size<volatile VType>::value` 必须等于 `Size`。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_tuple_size.pass.cpp#L22)

## workspace · `::fill_workspace`

<a id="gate-8e2d90bf93181e81"></a> 当 `编译分支 !defined(__CUDACC_RTC__)` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `2`）；（`T 的字节数` 必须等于 `1`）。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/workspace.h#L99)

<a id="gate-b546454625c16009"></a> 当 `编译分支 !defined(__CUDACC_RTC__)` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `2`）；（`T 的字节数` 必须等于 `1`）。 [cutlass@147f5673 第 99 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/workspace.h#L99)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
