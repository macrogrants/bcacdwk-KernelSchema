# SM80 gemm · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## default_multistage_mma_complex_core_sm80 · `DefaultMultistageMmaComplexCore`

<a id="gate-efab149e8bbbd523"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 527 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L527)

<a id="gate-45df40e7f83efb78"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 659 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L659)

<a id="gate-72eaacb001fc9a0f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 789 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L789)

<a id="gate-23c98818fbd4c754"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 920 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L920)

<a id="gate-3fe1bff81a2c361f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1051 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1051)

<a id="gate-cb4a01f225daa39c"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1184)

<a id="gate-593b81a5f962a624"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1354 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1354)

<a id="gate-353d04f6a17c75b6"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1521 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1521)

<a id="gate-b2b3096cea5c8a6c"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1694 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1694)

<a id="gate-dfdbc388e6c743dd"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 1249 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1249)

<a id="gate-f40417052f328de2"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 1416 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1416)

<a id="gate-784da1e1ab780cdf"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 1589 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1589)

<a id="gate-faec4d21eb11721f"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 1759 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1759)

<a id="gate-ed3c920a6c61abb3"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 1249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1249)

<a id="gate-51aa193ed2d7bb2a"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 1416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1416)

<a id="gate-ebe7b71cf2dc17e6"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 1589 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1589)

<a id="gate-8eea1c6853995e47"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 1759 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1759)

<a id="gate-80c27afd24603124"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 1249 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1249)

<a id="gate-07f8a5207b6f09b4"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 1416 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1416)

<a id="gate-0c038901097e4e77"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 1589 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1589)

<a id="gate-b45cbc78d8ba1b00"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 1759 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1759)

<a id="gate-781574a446688a0e"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L137)

<a id="gate-c0f080f2c8d78e58"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 268 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L268)

<a id="gate-90282a3ee224f87f"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 399 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L399)

<a id="gate-998597b87682240b"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 531 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L531)

<a id="gate-62cc4cdae8a88d33"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 663 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L663)

<a id="gate-89ea6c225d8e5201"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 793 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L793)

<a id="gate-08051c7465707c53"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 924 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L924)

<a id="gate-0aca1c2d02946455"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 1055 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1055)

<a id="gate-36e17192ff4ed7ba"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 1188 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1188)

<a id="gate-dfdd2d09a2526b0e"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 1358 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1358)

<a id="gate-c2b278ce35c33098"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 1525 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1525)

<a id="gate-d1dfaa966f23b9dc"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 1698 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1698)

<a id="gate-24b7b3b57747eb7d"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L137)

<a id="gate-a97ef555a9a1b094"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 268 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L268)

<a id="gate-844f4a49d2bc2ae4"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 399 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L399)

<a id="gate-59e86eaa8e25f5fa"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L531)

<a id="gate-d2780773b3f816a3"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L663)

<a id="gate-953704380317aa3b"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 793 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L793)

<a id="gate-f6cf4c9b02164a11"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 924 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L924)

<a id="gate-7953e31eb090ad3f"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 1055 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1055)

<a id="gate-e03a62c0c8060159"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 1188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1188)

<a id="gate-28bf54daffa633d7"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 1358 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1358)

<a id="gate-1dc49783a6171495"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 1525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1525)

<a id="gate-576dca2f65f2ad69"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 1698 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1698)

<a id="gate-6d75e0fdbe3058f1"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L137)

<a id="gate-5e1085a6143fd65c"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 268 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L268)

<a id="gate-2ed1c02764813f76"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 399 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L399)

<a id="gate-d0102934feeec032"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 531 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L531)

<a id="gate-7400ac844dc83444"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 663 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L663)

<a id="gate-f42e38eacbd8fea6"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 793 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L793)

<a id="gate-00b43e1ca00a6f19"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 924 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L924)

<a id="gate-37358a9fe953b761"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 1055 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1055)

<a id="gate-929764f77165dd69"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 1188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1188)

<a id="gate-35c9d9c9df80c3c8"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 1358 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1358)

<a id="gate-778e6c2f4a238f91"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 1525 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1525)

<a id="gate-09317fc556caf578"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 1698 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1698)

## memory_sm80 · `cp_async<SizeInBytes, CacheOperation::Always>::cp_async`

<a id="gate-1918f3d1d17dd694"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 119 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/memory_sm80.h#L119)

<a id="gate-1f15ae47816ec608"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cutlass@f3fde583 第 120 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/memory_sm80.h#L120)

<a id="gate-fe6e477932e82b5a"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cutlass@df18f5e4 第 119 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/memory_sm80.h#L119)

## memory_sm80 · `cp_async<SizeInBytes, CacheOperation::Global>::cp_async`

<a id="gate-7e039478ba61710c"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cute-gemm@37f3a01e 第 325 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/memory_sm80.h#L325)

<a id="gate-0aa5c20a025deab7"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cutlass@f3fde583 第 326 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/memory_sm80.h#L326)

<a id="gate-fffd25aeb7d03620"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cutlass@df18f5e4 第 325 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/memory_sm80.h#L325)

## memory_sm80 · `cp_async_zfill<SizeInBytes, CacheOperation::Always>::cp_async_zfill`

<a id="gate-376b514bcb898a05"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 158 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/memory_sm80.h#L158)

<a id="gate-9a24fecc1f9ba699"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/memory_sm80.h#L159)

<a id="gate-ad9220942da13722"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cutlass@df18f5e4 第 158 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/memory_sm80.h#L158)

## memory_sm80 · `cp_async_zfill<SizeInBytes, CacheOperation::Global>::cp_async_zfill`

<a id="gate-f7a61730cf560633"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cute-gemm@37f3a01e 第 362 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/memory_sm80.h#L362)

<a id="gate-07a292b998020f3f"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cutlass@f3fde583 第 365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/memory_sm80.h#L365)

<a id="gate-216ddc0eb941e84e"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cutlass@df18f5e4 第 364 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/memory_sm80.h#L364)

## mma_complex_tensor_op_tile_iterator_sm80 · `::add_pointer_offset`

<a id="gate-2003e78e806f5adf"></a> 同时满足：（`Shape::kContiguous` 可被 `16` 整除）；（`Shape::kStrided` 可被 `8` 整除）。 [cute-gemm@37f3a01e 第 1894 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1894)

<a id="gate-9d3d40798dff2602"></a> 同时满足：（`Shape::kContiguous` 可被 `16` 整除）；（`Shape::kStrided` 可被 `8` 整除）。 [cutlass@e8ecfad7 第 1894 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1894)

<a id="gate-c210c2cb0fd9d096"></a> 同时满足：（`Shape::kContiguous` 可被 `16` 整除）；（`Shape::kStrided` 可被 `8` 整除）。 [cutlass@f3fde583 第 1894 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1894)

<a id="gate-bbf44ae1a96a941d"></a> 同时满足：（`Shape::kContiguous` 可被 `4` 整除）；（`Shape::kStrided` 可被 `16` 整除）。 [cute-gemm@37f3a01e 第 2201 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2201)

<a id="gate-f8b71d8165e48d92"></a> 同时满足：（`Shape::kContiguous` 可被 `4` 整除）；（`Shape::kStrided` 可被 `16` 整除）。 [cutlass@e8ecfad7 第 2201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2201)

<a id="gate-c9fba519106c1c2d"></a> 同时满足：（`Shape::kContiguous` 可被 `4` 整除）；（`Shape::kStrided` 可被 `16` 整除）。 [cutlass@f3fde583 第 2201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2201)

<a id="gate-9b2a9543a4a2d620"></a> 同时满足：（`Shape::kContiguous` 可被 `4` 整除）；（`Shape::kStrided` 可被 `8` 整除）。 [cute-gemm@37f3a01e 第 1145 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1145)

<a id="gate-d5768891170d9af9"></a> 同时满足：（`Shape::kContiguous` 可被 `4` 整除）；（`Shape::kStrided` 可被 `8` 整除）。 [cutlass@e8ecfad7 第 1145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1145)

<a id="gate-998fe5b542a8310f"></a> 同时满足：（`Shape::kContiguous` 可被 `4` 整除）；（`Shape::kStrided` 可被 `8` 整除）。 [cutlass@f3fde583 第 1145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1145)

<a id="gate-68690a3366207cac"></a> 同时满足：（`Shape::kContiguous` 可被 `8` 整除）；（`Shape::kStrided` 可被 `4` 整除）。 [cute-gemm@37f3a01e 第 99 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L99)

<a id="gate-d96386729f95fd95"></a> 同时满足：（`Shape::kContiguous` 可被 `8` 整除）；（`Shape::kStrided` 可被 `4` 整除）。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L99)

<a id="gate-5c3b1e47e9d754b0"></a> 同时满足：（`Shape::kContiguous` 可被 `8` 整除）；（`Shape::kStrided` 可被 `4` 整除）。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L99)

<a id="gate-d386af9f7b351f9e"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 155 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L155)

<a id="gate-6a0e40babf121ee9"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 1201 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1201)

<a id="gate-664c7d29d48bfd32"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 1949 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1949)

<a id="gate-0af8f97cfde667c0"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 2258 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2258)

<a id="gate-f8a0b651d0d37baa"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L155)

<a id="gate-eb8246580472b2b4"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 1201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1201)

<a id="gate-36ec00c49a5ec1be"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 1949 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1949)

<a id="gate-fcc5d64f1381a0f4"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 2258 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2258)

<a id="gate-43f9fccf7b853baf"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L155)

<a id="gate-39e49196abd90dba"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 1201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1201)

<a id="gate-3fce48877772ef4e"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 1949 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1949)

<a id="gate-e7a14804676f1d70"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 2258 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2258)

<a id="gate-18268677840a9182"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 96 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L96)

<a id="gate-f4f2ee20b14ef693"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1142 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1142)

<a id="gate-f3154a7f68778bbc"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1891 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1891)

<a id="gate-af179f2bec3d013c"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 2198 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2198)

<a id="gate-116f1ce79c9caaec"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L96)

<a id="gate-1acd57687a6f6a31"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1142)

<a id="gate-4746d42e1d060971"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1891 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1891)

<a id="gate-8eea018ace454a33"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 2198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2198)

<a id="gate-f97b41ead979652c"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L96)

<a id="gate-750eeeeb62d4a75a"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1142)

<a id="gate-d17041da9758dfef"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1891 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1891)

<a id="gate-f1a199af2f381b53"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 2198 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2198)

<a id="gate-2bd7c608749c9235"></a> `sizeof_bits<Element_>::value` 必须等于 `128`。 [cute-gemm@37f3a01e 第 101 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L101)

<a id="gate-1119f9c1670c4bf1"></a> `sizeof_bits<Element_>::value` 必须等于 `128`。 [cute-gemm@37f3a01e 第 1147 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1147)

<a id="gate-2e94faa0cb6d57ad"></a> `sizeof_bits<Element_>::value` 必须等于 `128`。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L101)

<a id="gate-338605df4f325f81"></a> `sizeof_bits<Element_>::value` 必须等于 `128`。 [cutlass@e8ecfad7 第 1147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1147)

<a id="gate-1bccf817f6cce4a2"></a> `sizeof_bits<Element_>::value` 必须等于 `128`。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L101)

[返回SM80 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
