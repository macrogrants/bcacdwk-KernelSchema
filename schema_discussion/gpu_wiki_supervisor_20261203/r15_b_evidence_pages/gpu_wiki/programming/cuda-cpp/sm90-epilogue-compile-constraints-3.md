# SM90 epilogue · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_visitor_load_tma_warpspecialized · `Sm90ColBroadcast`

<a id="gate-8b4f73fcde964110"></a> `Stages` 必须等于 `0`。 [cutlass@df18f5e4 第 1251 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1251)

<a id="gate-3bb339f927c26508"></a> 以下任选一项：（`decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@e8ecfad7 第 1638 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1638)

<a id="gate-43990b5a3f1e42e7"></a> 以下任选一项：（`decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件）；（`IsDynamicBroadcast` 必须为真）。 [hpc-ops@383b07ad 第 1248 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1248)

<a id="gate-be2d695355080e65"></a> 以下任选一项：（`decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@f3fde583 第 1248 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1248)

<a id="gate-ebc032763c505693"></a> 以下任选一项：（`decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@df18f5e4 第 1254 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1254)

<a id="gate-f9639084551631a9"></a> 以下任选一项：（`take<0,2>(StrideMNL{})` 必须等于 `Stride<_1,_0>{}`）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@e8ecfad7 第 1639 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1639)

<a id="gate-eccaee8e4896f287"></a> 以下任选一项：（`take<0,2>(StrideMNL{})` 必须等于 `Stride<_1,_0>{}`）；（`IsDynamicBroadcast` 必须为真）。 [hpc-ops@383b07ad 第 1249 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1249)

<a id="gate-4f692cd3db318d11"></a> 以下任选一项：（`take<0,2>(StrideMNL{})` 必须等于 `Stride<_1,_0>{}`）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@f3fde583 第 1249 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1249)

<a id="gate-b70cf98235bbbaa9"></a> 以下任选一项：（`take<0,2>(StrideMNL{})` 必须等于 `Stride<_1,_0>{}`）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@df18f5e4 第 1255 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1255)

## sm90_visitor_load_tma_warpspecialized · `Sm90RowBroadcast`

<a id="gate-36560396f2c33453"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_1, _0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_1,int>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 516 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L516)

<a id="gate-c78be93f277eee87"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cute-gemm@37f3a01e 第 515 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L515)

<a id="gate-9f0b35d38b1d1926"></a> `Stages` 必须等于 `0`。 [cutlass@e8ecfad7 第 1371 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1371)

<a id="gate-3a69fce8c73a6ade"></a> `Stages` 必须等于 `0`。 [hpc-ops@383b07ad 第 981 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L981)

<a id="gate-e848fa1624d1f676"></a> `Stages` 必须等于 `0`。 [cutlass@f3fde583 第 981 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L981)

<a id="gate-541d71a64631f709"></a> `Stages` 必须等于 `0`。 [cutlass@df18f5e4 第 989 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L989)

<a id="gate-cf36f74a5d0d6c60"></a> 以下任选一项：（`decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@e8ecfad7 第 1374 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1374)

<a id="gate-d000a649ae09aa38"></a> 以下任选一项：（`decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件）；（`IsDynamicBroadcast` 必须为真）。 [hpc-ops@383b07ad 第 984 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L984)

<a id="gate-3865cd80dfbade32"></a> 以下任选一项：（`decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@f3fde583 第 984 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L984)

<a id="gate-0cf0e009949cb3e9"></a> 以下任选一项：（`decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@df18f5e4 第 992 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L992)

<a id="gate-2f2aa364ee10c10b"></a> 以下任选一项：（`take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_1>{}`）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@e8ecfad7 第 1375 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1375)

<a id="gate-27bcd455128f79a1"></a> 以下任选一项：（`take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_1>{}`）；（`IsDynamicBroadcast` 必须为真）。 [hpc-ops@383b07ad 第 985 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L985)

<a id="gate-7f192761c26ff701"></a> 以下任选一项：（`take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_1>{}`）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@f3fde583 第 985 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L985)

<a id="gate-f928acda7bb8fc18"></a> 以下任选一项：（`take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_1>{}`）；（`IsDynamicBroadcast` 必须为真）。 [cutlass@df18f5e4 第 993 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L993)

## sm90_visitor_load_tma_warpspecialized · `Sm90ScalarBroadcast`

<a id="gate-01e16bc826876511"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_0, _0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0, _1>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,int>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 367 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L367)

<a id="gate-540533b93257d0e2"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1012 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1012)

<a id="gate-827f472fac048a84"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 622 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L622)

<a id="gate-c3b19893525d0b0d"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 622 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L622)

<a id="gate-a71fa0dac48752ec"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 626 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L626)

<a id="gate-36ed68967fb8b10f"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [cutlass@e8ecfad7 第 1013 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1013)

<a id="gate-025b4b37859e6569"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [hpc-ops@383b07ad 第 623 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L623)

<a id="gate-602c723e07ba14ec"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [cutlass@f3fde583 第 623 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L623)

<a id="gate-7a75e4b65b3fe288"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [cutlass@df18f5e4 第 627 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L627)

## sm90_visitor_load_tma_warpspecialized · `Sm90ScalarBroadcastPtrArray`

<a id="gate-a882b33eeeaad570"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1190)

<a id="gate-14fa1eaf6609465c"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 800 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L800)

<a id="gate-f068a9ee893658a9"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 800 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L800)

<a id="gate-fbc92b4983711fa8"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 804 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L804)

<a id="gate-62b0d53b1c5370ba"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [cutlass@e8ecfad7 第 1191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1191)

<a id="gate-41d9450f5f232929"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [hpc-ops@383b07ad 第 801 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L801)

<a id="gate-b608ef4d09e9a26c"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [cutlass@f3fde583 第 801 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L801)

<a id="gate-7dd402b6d7ddfc57"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [cutlass@df18f5e4 第 805 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L805)

## sm90_visitor_scatter · `Sm90ScatterPtrArray::ConsumerStoreCallbacks::reduce`

<a id="gate-40ac0fce98fb77a8"></a> `cosize(byte_buffer.layout()) * sizeof_bits_v<uint8_t>` 最小为 `cosize(SmemLayout{}) * sizeof_bits_v<ElementOutput>`。 [flashinfer@0cb2bc9b 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L183)

<a id="gate-68b7f983dbaea9ce"></a> `cosize(tC_rOut.layout())` 必须等于 `cosize(tRG_rOut_epi.layout())`。 [flashinfer@0cb2bc9b 第 198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L198)

## sm90_visitor_scatter · `Sm90ScatterPtrArray::get_consumer_store_callbacks`

<a id="gate-e04ae6607209b455"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideOutput>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideOutput>())，前项的 else 分支` 生效时，`StrideOutput` 必须满足void 类型条件。 [flashinfer@0cb2bc9b 第 315 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L315)

<a id="gate-ef57657e2e6cd01b"></a> `typename TiledR2GRed::AtomLayoutDst{}` 必须等于 `typename TiledR2GStg::AtomLayoutDst{}`。 [flashinfer@0cb2bc9b 第 327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L327)

<a id="gate-272bdcf176e02e2c"></a> `typename TiledR2GRed::AtomLayoutSrc{}` 必须等于 `typename TiledR2GStg::AtomLayoutSrc{}`。 [flashinfer@0cb2bc9b 第 326 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L326)

<a id="gate-9bf693534f336fbb"></a> `typename TiledR2GRed::TiledLayout_TV{}` 必须等于 `typename TiledR2GStg::TiledLayout_TV{}`。 [flashinfer@0cb2bc9b 第 328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L328)

<a id="gate-216c3497dc255625"></a> `typename TiledR2GRed::Tiler_MN{}` 必须等于 `typename TiledR2GStg::Tiler_MN{}`。 [flashinfer@0cb2bc9b 第 329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L329)

## sm90_visitor_store_tma_warpspecialized · `Sm90AuxArrayStore`

<a id="gate-e744a76616db782f"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cutlass@e8ecfad7 第 511 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L511)

## sm90_visitor_store_tma_warpspecialized · `Sm90AuxStore`

<a id="gate-4fab425be5fb3f59"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cute-gemm@37f3a01e 第 72 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L72)

<a id="gate-60498f3d36dfbf63"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L72)

<a id="gate-32fed35e882d8389"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [hpc-ops@383b07ad 第 72 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L72)

<a id="gate-707fecfd93da8590"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L72)

<a id="gate-bcf35391c3d85a81"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cutlass@df18f5e4 第 72 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L72)

## sm90_visitor_store_tma_warpspecialized · `Sm90ColReduction`

<a id="gate-a4d9aa6b01c9e87b"></a> 以下任选一项：（`StrideMNL`、`Stride<_1,_0, _0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_1,_0,int>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 674 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L674)

<a id="gate-d9fec1ce5f61346b"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cute-gemm@37f3a01e 第 673 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L673)

<a id="gate-1573514a43ed51b4"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cutlass@e8ecfad7 第 1669 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1669)

<a id="gate-2e118c65fe0d1613"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [hpc-ops@383b07ad 第 1256 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1256)

<a id="gate-479076decdaec8de"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cutlass@f3fde583 第 1256 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1256)

<a id="gate-40bdc69827ce6ba3"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cutlass@df18f5e4 第 1259 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1259)

<a id="gate-7b48d71ab18f7f64"></a> `Stages` 必须等于 `0`。 [cute-gemm@37f3a01e 第 672 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L672)

<a id="gate-f942cd18705b4b69"></a> `Stages` 必须等于 `0`。 [cutlass@e8ecfad7 第 1668 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1668)

<a id="gate-edf17ac02eb48467"></a> `Stages` 必须等于 `0`。 [hpc-ops@383b07ad 第 1255 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1255)

<a id="gate-ee83ee79188be860"></a> `Stages` 必须等于 `0`。 [cutlass@f3fde583 第 1255 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1255)

<a id="gate-78bed4d5098cb941"></a> `Stages` 必须等于 `0`。 [cutlass@df18f5e4 第 1258 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1258)

<a id="gate-39f4814c36f24977"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1670 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1670)

<a id="gate-baaf2230af1f5c51"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 1257 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1257)

<a id="gate-7c2eec74fb827555"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 1257 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1257)

<a id="gate-beadce6a4fc583c8"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 1260 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1260)

<a id="gate-5d7690b0c4dd0339"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_1,_0>{}`。 [cutlass@e8ecfad7 第 1671 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1671)

<a id="gate-9c9949cf7e0a9c20"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_1,_0>{}`。 [hpc-ops@383b07ad 第 1258 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1258)

<a id="gate-f632ac8195ce3c47"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_1,_0>{}`。 [cutlass@f3fde583 第 1258 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1258)

<a id="gate-04a85cbe2465ec46"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_1,_0>{}`。 [cutlass@df18f5e4 第 1261 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1261)

## sm90_visitor_store_tma_warpspecialized · `Sm90ColReduction::ConsumerStoreCallbacks::reduce`

<a id="gate-7499f4efce7124ec"></a> 当 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)，前项的 else 分支` 生效时，`decltype(cosize(sBuf.layout()))::value * ElementCompute 的字节数` 最大为 `decltype(cosize(smem_buffer.layout()))::value * typename remove_cvref_t<STensor>::value_type 的字节数`。 [cute-gemm@37f3a01e 第 931 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L931)

<a id="gate-da3c588bef1e965e"></a> 当 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)，前项的 else 分支` 生效时，`decltype(cosize(sBuf.layout()))::value * ElementCompute 的字节数` 最大为 `decltype(cosize(smem_buffer.layout()))::value * typename remove_cvref_t<STensor>::value_type 的字节数`。 [cutlass@e8ecfad7 第 1937 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1937)

<a id="gate-8fbc1a1144d832cf"></a> 当 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)，前项的 else 分支` 生效时，`decltype(cosize(sBuf.layout()))::value * ElementCompute 的字节数` 最大为 `decltype(cosize(smem_buffer.layout()))::value * typename remove_cvref_t<STensor>::value_type 的字节数`。 [hpc-ops@383b07ad 第 1524 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1524)

<a id="gate-fe9b974eee469853"></a> 当 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)，前项的 else 分支` 生效时，`decltype(cosize(sBuf.layout()))::value * ElementCompute 的字节数` 最大为 `decltype(cosize(smem_buffer.layout()))::value * typename remove_cvref_t<STensor>::value_type 的字节数`。 [cutlass@f3fde583 第 1524 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1524)

<a id="gate-1a4674e8db0b027a"></a> 当 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)，前项的 else 分支` 生效时，`decltype(cosize(sBuf.layout()))::value * ElementCompute 的字节数` 最大为 `decltype(cosize(smem_buffer.layout()))::value * typename remove_cvref_t<STensor>::value_type 的字节数`。 [cutlass@df18f5e4 第 1527 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1527)

## sm90_visitor_store_tma_warpspecialized · `Sm90RowReduction`

<a id="gate-848e9156312861c5"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_1, _0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_1,int>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 469 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L469)

<a id="gate-d2df9b1f8b0d4a24"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cute-gemm@37f3a01e 第 468 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L468)

<a id="gate-eb428eb1147acd09"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cutlass@e8ecfad7 第 1081 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1081)

<a id="gate-0d9b10e503de0b5a"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [hpc-ops@383b07ad 第 668 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L668)

<a id="gate-1994454d21ac1dba"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cutlass@f3fde583 第 668 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L668)

<a id="gate-de4dc04709f407f6"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cutlass@df18f5e4 第 672 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L672)

<a id="gate-3a986f1ee66b5acc"></a> `IsAtomic` 必须为真。 [cute-gemm@37f3a01e 第 473 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L473)

<a id="gate-1a40f933bdc2a623"></a> `Stages` 必须等于 `0`。 [cute-gemm@37f3a01e 第 467 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L467)

<a id="gate-25f86fccf236cd04"></a> `Stages` 必须等于 `0`。 [cutlass@e8ecfad7 第 1080 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1080)

<a id="gate-ac43ccba5988b8d5"></a> `Stages` 必须等于 `0`。 [hpc-ops@383b07ad 第 667 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L667)

<a id="gate-05610f3c7e35f0eb"></a> `Stages` 必须等于 `0`。 [cutlass@f3fde583 第 667 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L667)

<a id="gate-20425239101650e7"></a> `Stages` 必须等于 `0`。 [cutlass@df18f5e4 第 671 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L671)

<a id="gate-b98b39c895313a17"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1082 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1082)

<a id="gate-0e2f1bf80ecb8691"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 669 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L669)

<a id="gate-a50756025a564488"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 669 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L669)

<a id="gate-df9f4206ab2fa69c"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 673 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L673)

<a id="gate-2b629597726f08a4"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_1>{}`。 [cutlass@e8ecfad7 第 1083 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1083)

<a id="gate-1fbd11a5b448204f"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_1>{}`。 [hpc-ops@383b07ad 第 670 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L670)

<a id="gate-98358272a4a9db0f"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_1>{}`。 [cutlass@f3fde583 第 670 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L670)

<a id="gate-bd29800f34690ce3"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_1>{}`。 [cutlass@df18f5e4 第 674 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L674)

## sm90_visitor_store_tma_warpspecialized · `Sm90RowReduction::ConsumerStoreCallbacks::reduce`

<a id="gate-8d1628c8a3106272"></a> 当 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<0>(warp_layout_MN))::value <= 1)，前项的 else 分支` 生效时，`decltype(cosize(sBuf.layout()))::value * ElementCompute 的字节数` 最大为 `decltype(cosize(smem_buffer.layout()))::value * typename remove_cvref_t<STensor>::value_type 的字节数`。 [cutlass@e8ecfad7 第 1444 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1444)

<a id="gate-128a6e795d9018f3"></a> 当 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<0>(warp_layout_MN))::value <= 1)，前项的 else 分支` 生效时，`decltype(cosize(sBuf.layout()))::value * ElementCompute 的字节数` 最大为 `decltype(cosize(smem_buffer.layout()))::value * typename remove_cvref_t<STensor>::value_type 的字节数`。 [hpc-ops@383b07ad 第 1031 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1031)

<a id="gate-e5e45c59f71fa0b5"></a> 当 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<0>(warp_layout_MN))::value <= 1)，前项的 else 分支` 生效时，`decltype(cosize(sBuf.layout()))::value * ElementCompute 的字节数` 最大为 `decltype(cosize(smem_buffer.layout()))::value * typename remove_cvref_t<STensor>::value_type 的字节数`。 [cutlass@f3fde583 第 1031 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1031)

<a id="gate-6d8fd7c9abd7df07"></a> 当 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<0>(warp_layout_MN))::value <= 1)，前项的 else 分支` 生效时，`decltype(cosize(sBuf.layout()))::value * ElementCompute 的字节数` 最大为 `decltype(cosize(smem_buffer.layout()))::value * typename remove_cvref_t<STensor>::value_type 的字节数`。 [cutlass@df18f5e4 第 1035 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1035)

## sm90_visitor_store_tma_warpspecialized · `Sm90ScalarReduction`

<a id="gate-b2cab69935019889"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_0, _0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0, _1>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,int>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 300 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L300)

<a id="gate-a838fb7ab2e8886c"></a> `IsAtomic` 必须为真。 [cute-gemm@37f3a01e 第 305 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L305)

<a id="gate-b10a1589c2928a3b"></a> `IsAtomic` 必须为真。 [cutlass@e8ecfad7 第 898 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L898)

<a id="gate-342e7bf7d0c1bc22"></a> `IsAtomic` 必须为真。 [hpc-ops@383b07ad 第 485 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L485)

<a id="gate-297115024ffee838"></a> `IsAtomic` 必须为真。 [cutlass@f3fde583 第 485 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L485)

<a id="gate-8323b9eee8889f8f"></a> `IsAtomic` 必须为真。 [cutlass@df18f5e4 第 489 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L489)

<a id="gate-85be582c380249ef"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 895 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L895)

<a id="gate-652a5d413ce225d7"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 482 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L482)

<a id="gate-c74d3048ce5153f7"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 482 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L482)

[返回SM90 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
