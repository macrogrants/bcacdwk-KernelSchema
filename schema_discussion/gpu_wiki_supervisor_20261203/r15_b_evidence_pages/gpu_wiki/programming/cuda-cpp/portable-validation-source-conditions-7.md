# PORTABLE · 输入与测试条件（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a809bd670aff3"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2326)

<a id="rule-fefd5adf038a9"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_32x32_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2389)

<a id="rule-45deefe500359"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2452)

<a id="rule-69136256fb00e"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2515)

<a id="rule-fdfdc2bf0e7bb"></a> `SM75_Epilogue_threadblock_epilogue / f16_tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2578)

<a id="rule-c7551ea6943b0"></a> `SM80_Epilogue_threadblock_epilogue / f64_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2639)

<a id="rule-ad1f2348172aa"></a> `SM80_Epilogue_threadblock_epilogue / f64_tensor_op_128x64_64x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2700)

<a id="rule-cf9887c594e90"></a> `SM80_Epilogue_threadblock_epilogue / f64_tensor_op_64x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2761)

<a id="rule-3ce27d23df143"></a> `SM80_Epilogue_threadblock_epilogue / f64_tensor_op_128x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2822)

<a id="rule-ac46cf63f611b"></a> `SM75_Epilogue_threadblock_epilogue / vec1_mixed_f16_f32_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2885)

<a id="rule-f6730d4153bc1"></a> `SM75_Epilogue_threadblock_epilogue / vec1_mixed_f16_f32_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L2948)

<a id="rule-996848060f8ab"></a> `SM75_Epilogue_threadblock_epilogue / vec1_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L3010)

<a id="rule-ae93d0845c037"></a> `SM75_Epilogue_threadblock_epilogue / vec1_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L3073)

<a id="rule-7d23d430eac66"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L143)

<a id="rule-9f267a2ff76e8"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_128x64_64x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L234)

<a id="rule-62c24889f9151"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_64x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L326)

<a id="rule-6a2a4f7374ac6"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_64x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L417)

<a id="rule-00d7d11a3c605"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_64x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L508)

<a id="rule-908b5f8dfdbcf"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_128x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L599)

<a id="rule-bb81eb356fbab"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L691)

<a id="rule-d5025db36fc2f"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_128x256_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L782)

<a id="rule-a6c7f76b8a5ef"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_256x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L873)

<a id="rule-c677a0164d12b"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_64x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L972)

<a id="rule-3741848205c49"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_128x256_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1064)

<a id="rule-840d9af071a25"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_256x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1156)

<a id="rule-d86bfb7b38c58"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1247)

<a id="rule-21d1446280a6a"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1339)

<a id="rule-9a44056f17b65"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_64x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1431)

<a id="rule-8aacbcced096c"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_128x64_64x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1520)

<a id="rule-721f9ce0c4cdd"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_64x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1616)

<a id="rule-2f477f9bc48c1"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_64x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1705)

<a id="rule-80087882ab67a"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_128x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1795)

<a id="rule-d11ba548ee3f0"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1884)

<a id="rule-a00500950ecc2"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_128x256_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1973)

<a id="rule-ff87f61313bcd"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_256x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2063)

<a id="rule-96c527af66288"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2153)

<a id="rule-6991c4c1d0b47"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_128x64_64x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2243)

<a id="rule-e3e63e18c521f"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_64x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2334)

<a id="rule-7e4bb87d93965"></a> `SM70_Epilogue_threadblock_epilogue / vec8_f16_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2429)

<a id="rule-be6a4f3901703"></a> `SM70_Epilogue_threadblock_epilogue / vec2_f16_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2522)

<a id="rule-555f6a3be438b"></a> `SM70_Epilogue_threadblock_epilogue / vec1_f16_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2616)

<a id="rule-a197ef0fb8861"></a> `SM70_Epilogue_threadblock_epilogue / vec1_f32_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2707)

<a id="rule-78b61d74e1ca5"></a> `SM70_Epilogue_threadblock_epilogue / vec1_f16_f32_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2798)

<a id="rule-480a48fcc61ca"></a> `SM70_Epilogue_threadblock_epilogue / vec1_f16_f32_volta_tensor_op_128x256_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2890)

<a id="rule-8ce40d4368cf6"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L143)

<a id="rule-205caffd8cb89"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_128x64_64x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L234)

<a id="rule-2fcef4eca166d"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_64x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L326)

<a id="rule-ff0d052bd734c"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_64x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L417)

<a id="rule-94140e3cd7c9e"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_64x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L508)

<a id="rule-800154e5f8c58"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_128x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L599)

<a id="rule-1049e69c071e5"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L691)

<a id="rule-5bc4aad29ce78"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_128x256_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L782)

<a id="rule-3946d3a242b88"></a> `SM70_Epilogue_threadblock_epilogue / f16_volta_tensor_op_256x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L873)

<a id="rule-7ff2887aaa89e"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_64x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L972)

<a id="rule-26354a7592100"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_128x256_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1064)

<a id="rule-6fad204bdb420"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_256x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1156)

<a id="rule-7d40f59346863"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1247)

<a id="rule-a5ab2b98df133"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1339)

<a id="rule-ea6729b6cf8c6"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_64x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1431)

<a id="rule-77ef6c9cc6686"></a> `SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_128x64_64x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1520)

<a id="rule-f9fe8207ceab4"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_64x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1616)

<a id="rule-181658cca69dd"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_64x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1705)

<a id="rule-e2923cf7c26d1"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_128x64_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1795)

<a id="rule-8f328a3c9a318"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1884)

<a id="rule-869ba0dfe2bfa"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_128x256_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L1973)

<a id="rule-c9dc790f24f04"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_256x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2063)

<a id="rule-64a1b11afc645"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2153)

<a id="rule-81e300b86947b"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_128x64_64x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2243)

<a id="rule-a423a8a82246c"></a> `SM70_Epilogue_threadblock_epilogue / f32_volta_tensor_op_64x128_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2334)

<a id="rule-aaa1e0c2e7e9b"></a> `SM70_Epilogue_threadblock_epilogue / vec8_f16_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2429)

<a id="rule-63a577743be0e"></a> `SM70_Epilogue_threadblock_epilogue / vec2_f16_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2522)

<a id="rule-f99be27a11c9f"></a> `SM70_Epilogue_threadblock_epilogue / vec1_f16_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2616)

<a id="rule-5fb8995128689"></a> `SM70_Epilogue_threadblock_epilogue / vec1_f32_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2707)

<a id="rule-146fd8b69b063"></a> `SM70_Epilogue_threadblock_epilogue / vec1_f16_f32_volta_tensor_op_128x128_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2798)

<a id="rule-6cb230aaef19e"></a> `SM70_Epilogue_threadblock_epilogue / vec1_f16_f32_volta_tensor_op_128x256_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L2890)

<a id="rule-e1d695504bcbd"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L125)

<a id="rule-39d9ee3f7739f"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L193)

<a id="rule-0914eaad169f8"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L261)

<a id="rule-35ec976a7b65f"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L329)

<a id="rule-59341f2b34f73"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L397)

<a id="rule-d398df8dd3fc2"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L467)

<a id="rule-789cf175a0618"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L536)

<a id="rule-7cf5f4c60d6a7"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L604)

<a id="rule-ea97d36e28ad7"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L672)

<a id="rule-b092747e16609"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L740)

<a id="rule-646ca764ae135"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L808)

<a id="rule-bd404e6530799"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L876)

<a id="rule-7f414d32975d3"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L125)

<a id="rule-1b1a1668e5730"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L193)

<a id="rule-c8db0adbcd3b2"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L261)

<a id="rule-735c4cf981c07"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L329)

<a id="rule-b2c67f2cc76e5"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L397)

<a id="rule-22e623898f135"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_128x64_64x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L467)

<a id="rule-34d80e570f713"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L536)

<a id="rule-8a06496ae1400"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L604)

<a id="rule-def59fd8bd1f5"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L672)

<a id="rule-69864e3f3bc48"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L740)

<a id="rule-f2fe2b72a114d"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L808)

<a id="rule-d069948302363"></a> `SM75_Epilogue_with_reduction_threadblock / f16_tensor_op_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L876)

<a id="rule-8fa1317b8c5e7"></a> `Transform_kernel_ConvFilterFormatTransformer / ckrs_to_crsk`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L226)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
