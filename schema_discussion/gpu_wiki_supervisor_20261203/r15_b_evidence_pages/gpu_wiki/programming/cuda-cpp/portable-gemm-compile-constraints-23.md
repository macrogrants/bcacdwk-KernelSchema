# PORTABLE gemm · 编译时的形状与类型条件（23）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## reverse · `::TEST`

<a id="gate-f2c14024efe94f94"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L100)

<a id="gate-153013cad90d9708"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L110)

<a id="gate-ed7753afedc47a7c"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L121)

<a id="gate-a977c6bab67d2f12"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L135)

<a id="gate-058c62610b8477ee"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `0`。 [cutlass@f3fde583 第 46 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L46)

<a id="gate-bda9a4ddb623a206"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `0`。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L97)

<a id="gate-310ca985ce5dc6de"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `1`。 [cutlass@f3fde583 第 52 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L52)

<a id="gate-f0becf64bcf943b1"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `1`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L106)

<a id="gate-e0526f337798547b"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `2`。 [cutlass@f3fde583 第 59 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L59)

<a id="gate-761c808565bd66dd"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `2`。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L116)

<a id="gate-0068b673c11fd92f"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `3`。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L79)

<a id="gate-170f142471bd8e56"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `5`。 [cutlass@f3fde583 第 67 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L67)

<a id="gate-1728c293653922ad"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `5`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L127)

## scheduler · `SchedulerSelectorSwapAB::select_type`

<a id="gate-a0350dbe833240dd"></a> 以下任选一项：（`GT` 必须等于 `GemmType::GroupedWithOffset`）；（`GT` 必须等于 `GemmType::Normal`）。 [flashinfer@0cb2bc9b 第 693 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/scheduler.cuh#L693)

## sgemm_1 · `::gemm_device`

<a id="gate-200cdd5f5a2ee0e1"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L91)

<a id="gate-8a0a308bfeebe5e7"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L91)

<a id="gate-7045557b4a084166"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@df18f5e4 第 91 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L91)

<a id="gate-de35428cc33ca252"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L89)

<a id="gate-31313931f1852cb6"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L89)

<a id="gate-f2ab2904d04f3507"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@df18f5e4 第 89 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L89)

<a id="gate-2c0addbf3bd23ea5"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L90)

<a id="gate-239e3184e7172980"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L90)

<a id="gate-c825f7d01aa5e8e0"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@df18f5e4 第 90 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L90)

<a id="gate-c8b3cba52e4c8547"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L78)

<a id="gate-dcea775534fe76eb"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L78)

<a id="gate-4b6feca6df89a7c5"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 78 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L78)

<a id="gate-3e80cc4ff5f925bd"></a> `AThreadLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L64)

<a id="gate-cc4a908de1bb8d24"></a> `AThreadLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L64)

<a id="gate-5fdde7cc05045b55"></a> `AThreadLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 64 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L64)

<a id="gate-c7233d74feeac23d"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L79)

<a id="gate-8df6faf2fba74080"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L79)

<a id="gate-56c0d82d0a7be5c6"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 79 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L79)

<a id="gate-5485f44c51ec60af"></a> `BThreadLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 65 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L65)

<a id="gate-ac7a4d4695a8c1fa"></a> `BThreadLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 65 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L65)

<a id="gate-26d36e3da0d0cfeb"></a> `BThreadLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 65 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L65)

<a id="gate-2813d90b87039d95"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L80)

<a id="gate-4ba5f2349ae5d0ab"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L80)

<a id="gate-bc2c67438bac922c"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L80)

<a id="gate-4ea594b52742d0c3"></a> `CThreadLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 66 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L66)

<a id="gate-35b3197722d68ba0"></a> `CThreadLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 66 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L66)

<a id="gate-e960de3fb90bed9d"></a> `CThreadLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 66 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L66)

<a id="gate-8ff61cd18be452dc"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L62)

<a id="gate-d3d2c7002098fffa"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L62)

<a id="gate-e2e41af58e80fd21"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@df18f5e4 第 62 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L62)

<a id="gate-dbd356f553d1019d"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L61)

<a id="gate-046d89bdcb8aa6bb"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 61 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L61)

<a id="gate-9877d5a9c6d39733"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@df18f5e4 第 61 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L61)

<a id="gate-9a1f8c15f6925dd0"></a> `size(tA)` 必须等于 `size(tB)`。 [cutlass@e8ecfad7 第 68 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L68)

<a id="gate-e2eb577e3b7b71f7"></a> `size(tA)` 必须等于 `size(tB)`。 [cutlass@f3fde583 第 68 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L68)

<a id="gate-ee11348c4f8edaae"></a> `size(tA)` 必须等于 `size(tB)`。 [cutlass@df18f5e4 第 68 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L68)

<a id="gate-9b026553f73a5ec9"></a> `size(tC)` 必须等于 `size(tA)`。 [cutlass@e8ecfad7 第 69 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L69)

<a id="gate-6ce109dec4ee92be"></a> `size(tC)` 必须等于 `size(tA)`。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L69)

<a id="gate-8b1bddb08298ca96"></a> `size(tC)` 必须等于 `size(tA)`。 [cutlass@df18f5e4 第 69 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L69)

<a id="gate-89d5247cd67cf041"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L82)

<a id="gate-c6401fb6449623c8"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L82)

<a id="gate-86bff65603624271"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@df18f5e4 第 82 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L82)

<a id="gate-b4761fea5ef46955"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L84)

<a id="gate-43b439d7759b722e"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L84)

<a id="gate-bc6126bb73143f15"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@df18f5e4 第 84 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L84)

<a id="gate-f72f11fabfe3f4ea"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L83)

<a id="gate-642c2b6ac62b4d5d"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L83)

<a id="gate-b8fed4406d8b81a0"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@df18f5e4 第 83 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L83)

<a id="gate-48f117b24029e4b3"></a> `cta_tiler 的 mode 0 长度 % tA 的 mode 0 长度` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L71)

<a id="gate-e824c39a1b855e7c"></a> `cta_tiler 的 mode 0 长度 % tA 的 mode 0 长度` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L71)

<a id="gate-f0d4681b11347891"></a> `cta_tiler 的 mode 0 长度 % tA 的 mode 0 长度` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 71 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L71)

<a id="gate-08f3cb0a6e17150d"></a> `cta_tiler 的 mode 0 长度 % tC 的 mode 0 长度` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L75)

<a id="gate-6eef952c0eddff8f"></a> `cta_tiler 的 mode 0 长度 % tC 的 mode 0 长度` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L75)

<a id="gate-2866893c3960f71a"></a> `cta_tiler 的 mode 0 长度 % tC 的 mode 0 长度` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 75 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L75)

<a id="gate-0869946ef03c1ce6"></a> `tAgA 的 mode 0 长度` 必须等于 `tAsA 的 mode 0 长度`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L126)

<a id="gate-38c4f6faf49b356d"></a> `tAgA 的 mode 0 长度` 必须等于 `tAsA 的 mode 0 长度`。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L126)

<a id="gate-d8f6fe8dc7013807"></a> `tAgA 的 mode 0 长度` 必须等于 `tAsA 的 mode 0 长度`。 [cutlass@df18f5e4 第 126 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L126)

<a id="gate-93dbb7e6a72e42ab"></a> `tBgB 的 mode 0 长度` 必须等于 `tBsB 的 mode 0 长度`。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L128)

<a id="gate-760143db33e80fde"></a> `tBgB 的 mode 0 长度` 必须等于 `tBsB 的 mode 0 长度`。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L128)

<a id="gate-656cef165147be0f"></a> `tBgB 的 mode 0 长度` 必须等于 `tBsB 的 mode 0 长度`。 [cutlass@df18f5e4 第 128 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L128)

<a id="gate-96ec7a5687f99954"></a> `tCrC 的 mode 0 长度` 必须等于 `tCgC 的 mode 0 长度`。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L147)

<a id="gate-63e3fcbdd08ba5ce"></a> `tCrC 的 mode 0 长度` 必须等于 `tCgC 的 mode 0 长度`。 [cutlass@f3fde583 第 147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L147)

<a id="gate-b1a5f0778359f3b0"></a> `tCrC 的 mode 0 长度` 必须等于 `tCgC 的 mode 0 长度`。 [cutlass@df18f5e4 第 147 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L147)

<a id="gate-586d78ade7b38517"></a> `tCrC 的 mode 0 长度` 必须等于 `A 的消费分片的 mode 0 长度`。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L148)

<a id="gate-e10f9523360f0dbb"></a> `tCrC 的 mode 0 长度` 必须等于 `A 的消费分片的 mode 0 长度`。 [cutlass@f3fde583 第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L148)

<a id="gate-a4f760206663b56e"></a> `tCrC 的 mode 0 长度` 必须等于 `A 的消费分片的 mode 0 长度`。 [cutlass@df18f5e4 第 148 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L148)

<a id="gate-0fa5ffd1a4c2cb89"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L86)

<a id="gate-90d246fef58ad409"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 86 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L86)

<a id="gate-37ff815ee21d065b"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@df18f5e4 第 86 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L86)

<a id="gate-c8f3313c476a58d0"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L87)

<a id="gate-38703e89b01b598c"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 87 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L87)

<a id="gate-15b7da0b58a5b2fb"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@df18f5e4 第 87 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L87)

<a id="gate-05180158157ce9ac"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L85)

<a id="gate-1bee73ec3dd9add6"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L85)

<a id="gate-440c41c4faebbe55"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@df18f5e4 第 85 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L85)

<a id="gate-4dd50dbec97781c9"></a> `cta_tiler 的 mode 1 长度 % tB 的 mode 0 长度` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L73)

<a id="gate-8b9c88fe9e0188f8"></a> `cta_tiler 的 mode 1 长度 % tB 的 mode 0 长度` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 73 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L73)

<a id="gate-25e179e433ab63d6"></a> `cta_tiler 的 mode 1 长度 % tB 的 mode 0 长度` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 73 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L73)

<a id="gate-b2261709f7ad5e53"></a> `cta_tiler 的 mode 1 长度 % tC 的 mode 1 长度` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L76)

<a id="gate-6c5972dd99190ef0"></a> `cta_tiler 的 mode 1 长度 % tC 的 mode 1 长度` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L76)

<a id="gate-d217d0c8e40e1ab4"></a> `cta_tiler 的 mode 1 长度 % tC 的 mode 1 长度` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 76 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L76)

<a id="gate-81bcd095af131f23"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L127)

<a id="gate-bdb71d10a752eb67"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L127)

<a id="gate-403f94e6ef670a7c"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@df18f5e4 第 127 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L127)

<a id="gate-9a1a4156645ee4c7"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L129)

<a id="gate-12dfac072a7d0c6f"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L129)

<a id="gate-144bd0740e106c9f"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@df18f5e4 第 129 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L129)

<a id="gate-ce5c4f6c43bf4f58"></a> `tCrC 的 mode 1 长度` 必须等于 `B 的消费分片的 mode 0 长度`。 [cutlass@e8ecfad7 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L150)

<a id="gate-9bcdf8c26dbcd5f8"></a> `tCrC 的 mode 1 长度` 必须等于 `B 的消费分片的 mode 0 长度`。 [cutlass@f3fde583 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L150)

<a id="gate-4685c4d7a7c2a836"></a> `tCrC 的 mode 1 长度` 必须等于 `B 的消费分片的 mode 0 长度`。 [cutlass@df18f5e4 第 150 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L150)

<a id="gate-e85fee4272b578ba"></a> `tCrC 的 mode 1 长度` 必须等于 `tCgC 的 mode 1 长度`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L149)

<a id="gate-48995bb07be98b5f"></a> `tCrC 的 mode 1 长度` 必须等于 `tCgC 的 mode 1 长度`。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L149)

<a id="gate-172450d72691fd37"></a> `tCrC 的 mode 1 长度` 必须等于 `tCgC 的 mode 1 长度`。 [cutlass@df18f5e4 第 149 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L149)

<a id="gate-c4829f5761d9464b"></a> `A 的消费分片的 mode 1 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L151)

<a id="gate-0c7cba1aec6a11de"></a> `A 的消费分片的 mode 1 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L151)

<a id="gate-c9a7b39027ec4d71"></a> `A 的消费分片的 mode 1 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@df18f5e4 第 151 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L151)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
