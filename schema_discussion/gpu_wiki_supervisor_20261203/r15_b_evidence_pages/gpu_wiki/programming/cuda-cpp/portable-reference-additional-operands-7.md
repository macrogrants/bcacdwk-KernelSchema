# PORTABLE · 参考实例与测试条件（7）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-3a0bb2e3ce631f6"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_s8_s8_s32.cu#L171)

<a id="operand-38f8d480b5b2fda"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_s8_s8_s32.cu#L182)

<a id="operand-6a676b73a5152c5"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `float`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_s8_s8_s32.cu#L193)

<a id="operand-63a43ef1b945865"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `half_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_s8_s8_s32.cu#L203)

<a id="operand-d4c9663d843e96a"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int32_t`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L66)

<a id="operand-0c8d777bf17d5f0"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int32_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L76)

<a id="operand-3a6e93483cb664e"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int8_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L86)

<a id="operand-87a452b6cbe8519"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int8_t`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L97)

<a id="operand-958c22dfc48792e"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int32_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L108)

<a id="operand-af15c3eefb4acb6"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `float`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `float`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L119)

<a id="operand-ecca2e8d48f87d7"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `half_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `half_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L129)

<a id="operand-bbae048f9f4d5b3"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L140)

<a id="operand-1a16db2fd3cff4b"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L150)

<a id="operand-216ce3516cd2ad4"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L160)

<a id="operand-217680637a03c18"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L171)

<a id="operand-9455263eeba6c0c"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L182)

<a id="operand-1cbe0948b0a5810"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `float`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L193)

<a id="operand-0d947dd2a78062b"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `half_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_s8_s8_s32.cu#L203)

<a id="operand-432a95e395b1ddd"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int32_t`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_s8_s8_s32.cu#L66)

<a id="operand-b58db61c9970075"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int32_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_s8_s8_s32.cu#L76)

<a id="operand-70e67dab43c7ab3"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int8_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_s8_s8_s32.cu#L86)

<a id="operand-248d5e23b2c531e"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int8_t`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_s8_s8_s32.cu#L97)

<a id="operand-b5ae17044aa7b1a"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `int32_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_s8_s8_s32.cu#L108)

<a id="operand-fa3086d4b805f5b"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `float`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `float`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_s8_s8_s32.cu#L119)

<a id="operand-b91645d57ebe86e"></a> `initialize_gemm_reference_operations_s8_s8_s32`。向 manifest 注册数值参考实现，ElementA `int8_t`, ElementB `int8_t`, ElementC `half_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `half_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_s8_s8_s32.cu#L129)

<a id="operand-5545ff74c185878"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int32_t`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_u8_u8_s32.cu#L59)

<a id="operand-5c5f9b25419cc06"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int32_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_u8_u8_s32.cu#L69)

<a id="operand-89e77fd20b13ba8"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int8_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_u8_u8_s32.cu#L80)

<a id="operand-625f53819f27665"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int8_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `uint8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_u8_u8_s32.cu#L91)

<a id="operand-1135aa2f4b20b04"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int32_t`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_u8_u8_s32.cu#L59)

<a id="operand-f88613fb2635e24"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int32_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_u8_u8_s32.cu#L69)

<a id="operand-41f9c189e0c632d"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int8_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_u8_u8_s32.cu#L80)

<a id="operand-240d2fb77f8c9ca"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int8_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `uint8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_u8_u8_s32.cu#L91)

<a id="operand-51656bf5508c6d0"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `void`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_u8_u8_s32.cu#L102)

<a id="operand-b46fdc6024a8508"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_u8_u8_s32.cu#L112)

<a id="operand-4fb911319836bed"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_u8_u8_s32.cu#L123)

<a id="operand-132499e60a8ab3c"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `uint8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_u8_u8_s32.cu#L134)

<a id="operand-0c735ffab6ecfab"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int32_t`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_u8_u8_s32.cu#L59)

<a id="operand-baf84cb84cdb738"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int32_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_u8_u8_s32.cu#L69)

<a id="operand-4da31d5666513d9"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int8_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_u8_u8_s32.cu#L80)

<a id="operand-ec11aba7d27a2bb"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `int8_t`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `uint8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_u8_u8_s32.cu#L91)

<a id="operand-0b49fccb1043db1"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `void`, ElementScalar `int32_t`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_u8_u8_s32.cu#L102)

<a id="operand-2fc66ea14437640"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int32_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_u8_u8_s32.cu#L112)

<a id="operand-db7977049b69047"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `int8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_u8_u8_s32.cu#L123)

<a id="operand-92291bc5b8e446a"></a> `initialize_gemm_reference_operations_u8_u8_s32`。向 manifest 注册数值参考实现，ElementA `uint8_t`, ElementB `uint8_t`, ElementC `void`, ElementScalar `float`, ElementAccumulator `int32_t`, ElementD `uint8_t`。该登记不能证明相同算术在设备 kernel 中已选用。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_u8_u8_s32.cu#L134)

<a id="operand-f965d50ac601b84"></a> `mark_values.gen_mark_value`。测试断言要求 `len(mark.args)` 不超过 `len(args_list)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/utils/test_sharding.py#L203)

<a id="operand-e79ee3ba2183f7b"></a> `mark_values.gen_mark_value`。测试断言要求 `validator(value)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/utils/test_sharding.py#L211)

<a id="operand-a15b1dc2e100a76"></a> `mark_values.gen_mark_value`。测试断言要求 `len(mark.args)` 不超过 `len(args_list)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/test_sharding.py#L203)

<a id="operand-3e9ec13d674ad80"></a> `mark_values.gen_mark_value`。测试断言要求 `validator(value)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/test_sharding.py#L211)

<a id="operand-04010882369f45c"></a> `mark_values.gen_mark_value`。测试断言要求 `len(mark.args)` 不超过 `len(args_list)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/test_sharding.py#L203)

<a id="operand-f30de24df2e6b2e"></a> `mark_values.gen_mark_value`。测试断言要求 `validator(value)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/test_sharding.py#L211)

<a id="operand-757ec671c872835"></a> `mark_values.get_mark_values`。测试断言要求 `set(mark.kwargs.keys())` 不超过 `supported_args`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/utils/test_sharding.py#L221)

<a id="operand-2b5a1ac6e0fae05"></a> `mark_values.get_mark_values`。测试断言要求 `set(mark.kwargs.keys())` 不超过 `supported_args`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/test_sharding.py#L221)

<a id="operand-5ddbef2ac5e5ec9"></a> `mark_values.get_mark_values`。测试断言要求 `set(mark.kwargs.keys())` 不超过 `supported_args`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/test_sharding.py#L221)

<a id="operand-e1a6656873e4ee8"></a> `pytest_collection_modifyitems`。测试断言要求 `re.match('^\\d+[af]?$', runtime_sm)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/utils/test_sharding.py#L249)

<a id="operand-13970a9e2747a14"></a> `pytest_collection_modifyitems`。测试断言要求 `mark` 对象是 `item.own_markers[-1]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/utils/test_sharding.py#L355)

<a id="operand-10ca27dd87cde4c"></a> `pytest_collection_modifyitems`。测试断言要求 `param_ratio` 属于 `[0, 1]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/utils/test_sharding.py#L372)

<a id="operand-91542fdbfac5f9b"></a> `pytest_collection_modifyitems`。测试断言要求 `param_args_cnt` 至少为 `param_selection_cnt`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/utils/test_sharding.py#L383)

<a id="operand-1b99827cdd3cc54"></a> `pytest_collection_modifyitems`。测试断言要求 `item_groups[func_name]['ratio']` 等于 `ratio`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/utils/test_sharding.py#L410)

<a id="operand-6312ad76fe59ab7"></a> `pytest_collection_modifyitems`。测试断言要求 `re.match('^\\d+[af]?$', runtime_sm)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/test_sharding.py#L249)

<a id="operand-168c1f4bc7f3034"></a> `pytest_collection_modifyitems`。测试断言要求 `mark` 对象是 `item.own_markers[-1]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/test_sharding.py#L355)

<a id="operand-6758b7f4400254e"></a> `pytest_collection_modifyitems`。测试断言要求 `param_ratio` 属于 `[0, 1]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/test_sharding.py#L372)

<a id="operand-9aaf327746d1ab8"></a> `pytest_collection_modifyitems`。测试断言要求 `param_args_cnt` 至少为 `param_selection_cnt`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/test_sharding.py#L383)

<a id="operand-5c70dceb62d8441"></a> `pytest_collection_modifyitems`。测试断言要求 `item_groups[func_name]['ratio']` 等于 `ratio`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/test_sharding.py#L410)

<a id="operand-a1efb5a8ea4fdc7"></a> `pytest_collection_modifyitems`。测试断言要求 `re.match('^\\d+[af]?$', runtime_sm)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/test_sharding.py#L249)

<a id="operand-17672454fdb062f"></a> `pytest_collection_modifyitems`。测试断言要求 `mark` 对象是 `item.own_markers[-1]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/test_sharding.py#L355)

<a id="operand-8f154856f438322"></a> `pytest_collection_modifyitems`。测试断言要求 `param_ratio` 属于 `[0, 1]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/test_sharding.py#L372)

<a id="operand-1982322648cb3ea"></a> `pytest_collection_modifyitems`。测试断言要求 `param_args_cnt` 至少为 `param_selection_cnt`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/test_sharding.py#L383)

<a id="operand-77c968247419962"></a> `pytest_collection_modifyitems`。测试断言要求 `item_groups[func_name]['ratio']` 等于 `ratio`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/test_sharding.py#L410)

<a id="operand-4abe98a9a6cc224"></a> `run`。测试断言要求 `world_size` 等于 `4`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single.py#L17)

<a id="operand-b5f8427915f8068"></a> `run`。测试断言要求 `input` 对象不同于 `None`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single.py#L66)

<a id="operand-1c3297d189e11ab"></a> `sanitize`。测试断言要求 `False`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/filesystem_dynamic_test_helper.py#L32)

<a id="operand-e53c28b5fab04f0"></a> `scan`。测试断言要求 `items_per_thread` 大于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/block/_block_scan.py#L368)

<a id="operand-16e095828162796"></a> `scan`。测试断言要求 `items_per_thread` 大于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/block/_block_scan.py#L536)

<a id="operand-39f10faf544e8ee"></a> `test_all_registered_trace_templates_have_check`。测试断言要求 以下条件不成立（`missing`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L97)

<a id="operand-d7763ff4562343c"></a> `test_all_tuple_construction`。测试断言要求 `result['field1']['a']` 等于 `expected_a`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L474)

<a id="operand-ed9d7d34d67c4b4"></a> `test_all_tuple_construction`。测试断言要求 `np.isclose(result['field2']['b'], expected_b)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L475)

<a id="operand-98e7d8e46b81119"></a> `test_allocate_owns_handle`。测试断言要求 `nd._owns` 对象是 `True`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L147)

<a id="operand-b4539fa6bd9171e"></a> `test_allocate_owns_handle`。测试断言要求 `args[5].value` 属于 `(0, None)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L150)

<a id="operand-b43183a29be62ff"></a> `test_attention_trace_check_tolerances_match_unit_tests`。测试断言要求 `single_decode_with_kv_cache_trace.check([ref], [ref + 0.0005])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L158)

<a id="operand-6f985106c41576f"></a> `test_attention_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`single_decode_with_kv_cache_trace.check([ref], [ref + 0.005])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L159)

<a id="operand-b578f812b44e814"></a> `test_attention_trace_check_tolerances_match_unit_tests`。测试断言要求 `single_prefill_with_kv_cache_trace.check([ref], [ref + 0.0005])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L161)

<a id="operand-9ce565780507558"></a> `test_attention_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`single_prefill_with_kv_cache_trace.check([ref], [ref + 0.005])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L162)

<a id="operand-fd5cac9a05f907a"></a> `test_auto_warns_once_on_blackwell`。测试断言要求 `len(_make(buf, 'auto'))` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_auto_backend_warning.py#L44)

<a id="operand-d02b85a5286fc7e"></a> `test_auto_warns_once_on_blackwell`。测试断言要求 `len(_make(buf, 'auto'))` 等于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_auto_backend_warning.py#L45)

<a id="operand-81952c7f328b41c"></a> `test_autotune_dispatcher_runs_with_auto_backend`。测试断言要求 `out.shape` 等于 `(query.shape[0], 1, _NUM_HEADS, _KV_LORA_RANK)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_mla_decode.py#L106)

<a id="operand-75c04076e87ac90"></a> `test_autotune_dispatcher_runs_with_auto_backend`。测试断言要求 `out.isfinite().all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_mla_decode.py#L107)

<a id="operand-457980b27f7fe4e"></a> `test_backend_config_object_routing`。测试断言要求 `'fleet_init'` 属于 `log`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/test_layer_single_gpu.py#L117)

<a id="operand-07673ff78196299"></a> `test_caching_permutation_iterator`。测试断言要求 `it1.kind` 等于 `it2.kind`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L149)

<a id="operand-a8df8bc5cc1f2af"></a> `test_caching_permutation_iterator`。测试断言要求 `it1.kind` 不等于 `it3.kind`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L155)

<a id="operand-f4f16dc91e0e006"></a> `test_caching_permutation_iterator`。测试断言要求 `it1.kind` 不等于 `it4.kind`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L161)

<a id="operand-ba15421f3935af9"></a> `test_caching_permutation_iterator`。测试断言要求 `cache_info.hits` 至少为 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L179)

<a id="operand-e1b8b70d908a514"></a> `test_colvec_reduce_smem_bytes_default_to_direct_write_path`。测试断言要求 `op.smem_bytes(_ArgTensor(), (64, 128, 64), (64, 32))` 等于 `EpiSmemBytes()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_epi_ops.py#L15)

<a id="operand-61b9c24b188affd"></a> `test_colvec_reduce_smem_bytes_use_atom_layout_n_warp_staging`。测试断言要求 `op.smem_bytes(_ArgTensor(), (64, 128, 64), (64, 32), (4, 2, 1))` 等于 `EpiSmemBytes(unstaged=64 * 1 * 4)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_epi_ops.py#L24)

<a id="operand-aeaf63137fe4fae"></a> `test_deeply_nested_tuple_construction`。测试断言要求 `result['id']` 等于 `expected_id`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L329)

<a id="operand-b9f5cd98da40e37"></a> `test_deeply_nested_tuple_construction`。测试断言要求 `np.isclose(result['middle']['data'], expected_data)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L330)

<a id="operand-3f86969602a674f"></a> `test_deeply_nested_tuple_construction`。测试断言要求 `result['middle']['nested']['value']` 等于 `expected_value`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L331)

<a id="operand-92989b3ca700b86"></a> `test_destroy_on_del`。测试断言要求 `len(fake_nccl_lib._calls['ncclEpTensorDestroy'])` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L167)

<a id="operand-29e90c64cd9a958"></a> `test_device_segmented_reduce_for_rowwise_sum`。测试断言要求 `cp.all(d_output == expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_reduce.py#L335)

<a id="operand-1bda07d61ced6ea"></a> `test_dict_init_deeply_nested`。测试断言要求 `obj.id` 等于 `100`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L181)

<a id="operand-bcc887851312081"></a> `test_dict_init_deeply_nested`。测试断言要求 `np.isclose(obj.middle.data, 2.5)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L182)

<a id="operand-45d3cc56bfa876b"></a> `test_dict_init_deeply_nested`。测试断言要求 `obj.middle.nested.value` 等于 `42`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L183)

<a id="operand-3dfd8fd63ed6430"></a> `test_dict_init_mixed`。测试断言要求 `obj.x` 等于 `100`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L197)

<a id="operand-a62e6d51f7e7abf"></a> `test_dict_init_mixed`。测试断言要求 `obj.inner1.a` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L198)

<a id="operand-e752ef2a07aab2a"></a> `test_dict_init_mixed`。测试断言要求 `obj.inner1.b` 等于 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L199)

<a id="operand-a836c15310b7746"></a> `test_dict_init_mixed`。测试断言要求 `np.isclose(obj.inner2.c, 3.0)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L200)

<a id="operand-27743d209834a15"></a> `test_dict_init_mixed`。测试断言要求 `np.isclose(obj.inner2.d, 4.0)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L201)

<a id="operand-a059b685ad48b6d"></a> `test_dict_init_nested_struct`。测试断言要求 `obj.x` 等于 `42`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L154)

<a id="operand-ef81e446a751507"></a> `test_dict_init_nested_struct`。测试断言要求 `obj.inner.a` 等于 `10`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L155)

<a id="operand-b84c10ea19e3e24"></a> `test_dict_init_nested_struct`。测试断言要求 `np.isclose(obj.inner.b, 3.14)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L156)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-48e870b2a)
