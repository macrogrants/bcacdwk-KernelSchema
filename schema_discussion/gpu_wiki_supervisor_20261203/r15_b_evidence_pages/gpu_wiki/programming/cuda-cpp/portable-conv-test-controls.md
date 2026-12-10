# PORTABLE conv · 验证的输入与具体预期

这些是原库的测试定义。静态检查、host 测试和设备执行日志分开解释；不把测试名所含参数当作实测。

<a id="check-f6c6783caee2bf6"></a> **`VectorArrayConverterTest, array_1`**。VectorArrayConverterTest 将向量长度设为 1 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L753)

<a id="check-981e5968fe34aaa"></a> **`VectorArrayConverterTest, array_10`**。VectorArrayConverterTest 将向量长度设为 10 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L777)

<a id="check-ce27d224fa4d625"></a> **`VectorArrayConverterTest, array_12`**。VectorArrayConverterTest 将向量长度设为 12 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L782)

<a id="check-cafe0b8aa1c43ec"></a> **`VectorArrayConverterTest, array_16`**。VectorArrayConverterTest 将向量长度设为 16 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L787)

<a id="check-3f707dc23ebeb3c"></a> **`VectorArrayConverterTest, array_17`**。VectorArrayConverterTest 将向量长度设为 17 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L792)

<a id="check-a556f2602dceb37"></a> **`VectorArrayConverterTest, array_2`**。VectorArrayConverterTest 将向量长度设为 2 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L757)

<a id="check-cb2a9072ff1c8a9"></a> **`VectorArrayConverterTest, array_256`**。VectorArrayConverterTest 将向量长度设为 256 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L814)

<a id="check-f7ca6afdb662afb"></a> **`VectorArrayConverterTest, array_259`**。VectorArrayConverterTest 将向量长度设为 259 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L819)

<a id="check-cdedf027c48253d"></a> **`VectorArrayConverterTest, array_263`**。VectorArrayConverterTest 将向量长度设为 263 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L824)

<a id="check-b84b8c978b0b22c"></a> **`VectorArrayConverterTest, array_27`**。VectorArrayConverterTest 将向量长度设为 27 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L797)

<a id="check-461603b079f9716"></a> **`VectorArrayConverterTest, array_3`**。VectorArrayConverterTest 将向量长度设为 3 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L761)

<a id="check-bc0712a80f6d70e"></a> **`VectorArrayConverterTest, array_31`**。VectorArrayConverterTest 将向量长度设为 31 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L802)

<a id="check-472cbf7a65e1f9e"></a> **`VectorArrayConverterTest, array_4`**。VectorArrayConverterTest 将向量长度设为 4 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L765)

<a id="check-2e539d5a4d5bf17"></a> **`VectorArrayConverterTest, array_5`**。VectorArrayConverterTest 将向量长度设为 5 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L769)

<a id="check-891a6f0ec259d07"></a> **`VectorArrayConverterTest, array_63`**。VectorArrayConverterTest 将向量长度设为 63 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L808)

<a id="check-7277c11d8923473"></a> **`VectorArrayConverterTest, array_8`**。VectorArrayConverterTest 将向量长度设为 8 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L773)

[返回PORTABLE conv 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
