# PORTABLE · 输入与测试条件（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8e344e8c5b625"></a> `SM50_Epilogue_threadblock_epilogue / simt_f32_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L127)

<a id="rule-a3871bb1ca2f7"></a> `SM50_Epilogue_threadblock_epilogue / simt_f32_32x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L200)

<a id="rule-d83e3be79823d"></a> `SM50_Epilogue_threadblock_epilogue / simt_f32_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L273)

<a id="rule-032407635f760"></a> `SM50_Epilogue_threadblock_epilogue / simt_f32_128x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L346)

<a id="rule-36cc810672a38"></a> `SM50_Epilogue_threadblock_epilogue / simt_f64_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L425)

<a id="rule-c972791ab1428"></a> `SM50_Epilogue_threadblock_epilogue / simt_f64_32x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L498)

<a id="rule-e006443a3cd21"></a> `SM50_Epilogue_threadblock_epilogue / simt_f64_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L571)

<a id="rule-3f7349c931ab7"></a> `SM50_Epilogue_threadblock_epilogue / simt_f64_128x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L644)

<a id="rule-b0394d1a8d3c0"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f32_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L722)

<a id="rule-9ea378583fd59"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f32_32x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L796)

<a id="rule-30254b2e3e5ab"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f32_128x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L868)

<a id="rule-112a18d51d734"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f64_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L947)

<a id="rule-6e5d36d7ccae4"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f64_32x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L1021)

<a id="rule-9296c45b03f88"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f64_128x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L1093)

<a id="rule-dfc4bf346b3d7"></a> `SM50_Epilogue_threadblock_epilogue / simt_quaternion_f32_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L1171)

<a id="rule-222c6c9b59753"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_64x64_64x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L109)

<a id="rule-50d061713d9ad"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_64x64_32x32x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L168)

<a id="rule-d0cc31a6da308"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_128x128_64x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L227)

<a id="rule-0c31f36e9e336"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_128x64_64x32x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L286)

<a id="rule-b9f9bf2e04ed7"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_64x128_32x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L345)

<a id="rule-cdf1dc96be69c"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_32x128_32x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L404)

<a id="rule-18bde84c9a36d"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_128x32_64x32x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L463)

<a id="rule-a0c76bc756c42"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_256x128_64x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L523)

<a id="rule-29a37f30518b7"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_128x256_64x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L583)

<a id="rule-0c8e9cf8e895b"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_64x64_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L644)

<a id="rule-e12bf59604448"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_64x64_32x3216`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L703)

<a id="rule-22bb2fb46e855"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_128x128_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L762)

<a id="rule-c8e7822696590"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_64x128_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L821)

<a id="rule-cb09359c4143f"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_128x64_64x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L880)

<a id="rule-e4cab1d9d5a51"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_64x128_32x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L939)

<a id="rule-dd4513a665ebb"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_32x128_32x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L998)

<a id="rule-b108a30c1c29d"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_128x32_64x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1057)

<a id="rule-bda6cb6bc7bc9"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1120)

<a id="rule-62b69e4ec8599"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1183)

<a id="rule-cf80c8da7030c"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1246)

<a id="rule-abbba96fc3900"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1309)

<a id="rule-757d6f3be766e"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_32x32_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1372)

<a id="rule-93775a620558b"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1435)

<a id="rule-5dd7067496e6b"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1498)

<a id="rule-a6c70ff7bee97"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1561)

<a id="rule-e58b6e43d8973"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1628)

<a id="rule-c18710f066966"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1691)

<a id="rule-e703570fbb16a"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1754)

<a id="rule-86cf9131e4dcc"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1817)

<a id="rule-6d09251a62449"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_32x32_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1880)

<a id="rule-68af9ae6fb33c"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1943)

<a id="rule-dbb00a5326452"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2006)

<a id="rule-c9526d9393aea"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2069)

<a id="rule-e8cc1fd67de23"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2137)

<a id="rule-7e93ae1cb3d30"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2200)

<a id="rule-2b20dafc566a7"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2263)

<a id="rule-fbae9af22160a"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2326)

<a id="rule-ac94646d05732"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_32x32_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2389)

<a id="rule-abdb40de6431b"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2452)

<a id="rule-b3cb3fdfe566c"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2515)

<a id="rule-a80b7da240a55"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2578)

<a id="rule-038467620240e"></a> `SM80_Epilogue_threadblock_epilogue / f64_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2639)

<a id="rule-faec0092d7cc4"></a> `SM80_Epilogue_threadblock_epilogue / f64_tensor_op_128x64_64x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2700)

<a id="rule-0f50ce1465b62"></a> `SM80_Epilogue_threadblock_epilogue / f64_tensor_op_64x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2761)

<a id="rule-8008d9de917d1"></a> `SM80_Epilogue_threadblock_epilogue / f64_tensor_op_128x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2822)

<a id="rule-536794fe83932"></a> `SM75_Epilogue_threadblock_epilogue / vec1_mixed_f16_f32_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2885)

<a id="rule-9956c76484d29"></a> `SM75_Epilogue_threadblock_epilogue / vec1_mixed_f16_f32_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2948)

<a id="rule-abcdd2d6aa891"></a> `SM75_Epilogue_threadblock_epilogue / vec1_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L3010)

<a id="rule-57fce31fb50a7"></a> `SM75_Epilogue_threadblock_epilogue / vec1_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L3073)

<a id="rule-6d50bb2c65230"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_64x64_64x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L109)

<a id="rule-1aa89f5b4ae45"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_64x64_32x32x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L168)

<a id="rule-6cf162a511e94"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_128x128_64x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L227)

<a id="rule-ee0e821dfefdb"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_128x64_64x32x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L286)

<a id="rule-df2f878970270"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_64x128_32x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L345)

<a id="rule-6d6a542b31838"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_32x128_32x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L404)

<a id="rule-3ff0b35b2aba7"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_128x32_64x32x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L463)

<a id="rule-83b4002f9b9a0"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_256x128_64x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L523)

<a id="rule-1363a4cb8357e"></a> `SM75_Epilogue_threadblock_epilogue / s4_tensor_op_128x256_64x64x32`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L583)

<a id="rule-8852e2619a1b9"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_64x64_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L644)

<a id="rule-b06f7c782fe95"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_64x64_32x3216`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L703)

<a id="rule-c4485d90ac6d1"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_128x128_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L762)

<a id="rule-e00915908ed40"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_64x128_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L821)

<a id="rule-f8a9ecd569853"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_128x64_64x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L880)

<a id="rule-a84a05a893283"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_64x128_32x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L939)

<a id="rule-adfb2a7386c72"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_32x128_32x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L998)

<a id="rule-c5d1e178c823c"></a> `SM75_Epilogue_threadblock_epilogue / s8_tensor_op_128x32_64x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1057)

<a id="rule-0c81a69cc31d3"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1120)

<a id="rule-45e13f9e2806e"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1183)

<a id="rule-ae4a57b729a52"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1246)

<a id="rule-7ab598d024c46"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1309)

<a id="rule-1d38a2d1d283a"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_32x32_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1372)

<a id="rule-6c149d5fb3176"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1435)

<a id="rule-1218c47ee7207"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1498)

<a id="rule-61ac556755681"></a> `SM75_Epilogue_threadblock_epilogue / tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1561)

<a id="rule-bf764403d8331"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1628)

<a id="rule-762ed0156f6c2"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1691)

<a id="rule-1f33495abfba3"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1754)

<a id="rule-f49e6a80ec240"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1817)

<a id="rule-bd58beee66793"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_32x32_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1880)

<a id="rule-d56d533fa4986"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1943)

<a id="rule-0357062b1643a"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2006)

<a id="rule-f05eb60eea554"></a> `SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2069)

<a id="rule-78c585473f917"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2137)

<a id="rule-5b7ecbaaba6da"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2200)

<a id="rule-a30f6d700b829"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2263)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
