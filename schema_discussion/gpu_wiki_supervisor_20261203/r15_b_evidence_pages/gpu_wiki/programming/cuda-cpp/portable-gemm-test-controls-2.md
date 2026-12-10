# PORTABLE gemm · 验证的输入与具体预期（2）

这些是原库的测试定义。静态检查、host 测试和设备执行日志分开解释；不把测试名所含参数当作实测。

<a id="check-6e67ce6fbdb5b67"></a> **`VectorArrayConverterTest, array_1`**。VectorArrayConverterTest 将向量长度设为 1 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L753)

<a id="check-e7c89270e6b9eb2"></a> **`VectorArrayConverterTest, array_10`**。VectorArrayConverterTest 将向量长度设为 10 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L777)

<a id="check-80ebc2a299438fd"></a> **`VectorArrayConverterTest, array_12`**。VectorArrayConverterTest 将向量长度设为 12 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L782)

<a id="check-734afd88521c443"></a> **`VectorArrayConverterTest, array_16`**。VectorArrayConverterTest 将向量长度设为 16 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L787)

<a id="check-e5dd318b6a3e19f"></a> **`VectorArrayConverterTest, array_17`**。VectorArrayConverterTest 将向量长度设为 17 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L792)

<a id="check-9b472923d415529"></a> **`VectorArrayConverterTest, array_2`**。VectorArrayConverterTest 将向量长度设为 2 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L757)

<a id="check-ee71a88e4c0c5af"></a> **`VectorArrayConverterTest, array_256`**。VectorArrayConverterTest 将向量长度设为 256 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L814)

<a id="check-44aad4bc14742ac"></a> **`VectorArrayConverterTest, array_259`**。VectorArrayConverterTest 将向量长度设为 259 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L819)

<a id="check-9d6406ed42334d1"></a> **`VectorArrayConverterTest, array_263`**。VectorArrayConverterTest 将向量长度设为 263 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L824)

<a id="check-3049861497f3434"></a> **`VectorArrayConverterTest, array_27`**。VectorArrayConverterTest 将向量长度设为 27 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L797)

<a id="check-5930e06d0900963"></a> **`VectorArrayConverterTest, array_3`**。VectorArrayConverterTest 将向量长度设为 3 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L761)

<a id="check-905ca6f7ee31674"></a> **`VectorArrayConverterTest, array_31`**。VectorArrayConverterTest 将向量长度设为 31 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L802)

<a id="check-6e5e3aeaeba37fb"></a> **`VectorArrayConverterTest, array_4`**。VectorArrayConverterTest 将向量长度设为 4 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L765)

<a id="check-abf2c36a1e5bebf"></a> **`VectorArrayConverterTest, array_5`**。VectorArrayConverterTest 将向量长度设为 5 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L769)

<a id="check-d30ac8624ba5eb0"></a> **`VectorArrayConverterTest, array_63`**。VectorArrayConverterTest 将向量长度设为 63 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L808)

<a id="check-9dc67e060b79136"></a> **`VectorArrayConverterTest, array_8`**。VectorArrayConverterTest 将向量长度设为 8 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L773)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
