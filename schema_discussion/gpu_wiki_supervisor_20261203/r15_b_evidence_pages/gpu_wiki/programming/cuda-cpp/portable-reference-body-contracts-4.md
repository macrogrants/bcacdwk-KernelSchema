# PORTABLE · 数值参考和测试输入（4）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-e5b8e03e0815c7"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_other.cu#L57)

<a id="body-621220fd856f4f"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int32_t`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_int_mixed_input.cu#L67)

<a id="body-8dbd777ebd5894"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int32_t`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L86)

<a id="body-c225e4616303e8"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int32_t`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L86)

<a id="body-2e456937fa8cec"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_int_mixed_input.cu#L50)

<a id="body-b381d45a193828"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L50)

<a id="body-e76822ea32adc8"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L50)

<a id="body-0ea9ca94702ca3"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int8_t`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_int_mixed_input.cu#L77)

<a id="body-081904d601d3bb"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int8_t`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L106)

<a id="body-589495d2f099fc"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int8_t`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L106)

<a id="body-67ffad0da4d97e"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int8_t`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_int_mixed_input.cu#L57)

<a id="body-6fa6597cee42bf"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int8_t`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L66)

<a id="body-0b97cc03df52a2"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `int8_t`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L66)

<a id="body-2bd7be44217a5b"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `void`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L96)

<a id="body-a1490835a78eae"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `void`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L96)

<a id="body-0a31b70742ad86"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `void`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L116)

<a id="body-f152c1e1bec24d"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `void`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L116)

<a id="body-6dd28574f3256b"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `void`, `int32_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L57)

<a id="body-f416c09aaa1b0d"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `void`, `int32_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L57)

<a id="body-32ae07669f7721"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `void`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L76)

<a id="body-a9f5087b02035f"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int4b_t`, `int8_t`, `void`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L76)

<a id="body-9dfa3d691c15f0"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int32_t`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_int_mixed_input.cu#L104)

<a id="body-5a7648c6426e12"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int32_t`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L162)

<a id="body-ce8034bdc74a12"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int32_t`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L162)

<a id="body-fe0287772edb55"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_int_mixed_input.cu#L87)

<a id="body-0c1a061d13eda4"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L126)

<a id="body-f06c0220bf339f"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L126)

<a id="body-61cb73c268cac5"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int8_t`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_int_mixed_input.cu#L114)

<a id="body-b6d7583c8f3a4a"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int8_t`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L182)

<a id="body-408f78131335a3"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int8_t`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L182)

<a id="body-8d9c614ffdbe78"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int8_t`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_int_mixed_input.cu#L94)

<a id="body-0b3dd626d7b961"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int8_t`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L142)

<a id="body-afae80e8c04020"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `int8_t`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L142)

<a id="body-cab321748caf5a"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `void`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L172)

<a id="body-e3f06a106a24d5"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `void`, `float`, `int32_t`, `int32_t`, `NumericConverterClamp<int32_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L172)

<a id="body-3cc08824fe49e3"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `void`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L192)

<a id="body-9970dcd8be7cd7"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `void`, `float`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `float>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L192)

<a id="body-f6626afa76e67a"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `void`, `int32_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L133)

<a id="body-8d778c49a1a3a8"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `void`, `int32_t`, `int32_t`, `int32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L133)

<a id="body-cce1bbd731d325"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `void`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_int_mixed_input.cu#L152)

<a id="body-5cb5a4e6da0615"></a> `initialize_gemm_reference_operations_int_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `int4b_t`, `void`, `int32_t`, `int32_t`, `int8_t`, `NumericConverterClamp<int8_t`, `int32_t>`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_int_mixed_input.cu#L152)

<a id="body-3aecd8882ca26c"></a> `main`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/examples/01_basic/01_allreduce.py#L67)

<a id="body-a3e76b34003f19"></a> `main`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/examples/01_basic/02_send_recv.py#L87)

<a id="body-95fb9c4cc34593"></a> `measure`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/measure_kernel_time.py#L92)

<a id="body-cec0c29f3d3656"></a> `persistent_batch_attention`。构造测试 tensor，数据分布或初值取 `tensor`。 规模或参照对象 `[0]`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L125)

<a id="body-9d4148739e08ad"></a> `profile_persistent_batch_attention`。构造测试 tensor，数据分布或初值取 `tensor`。 规模或参照对象 `[0]`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L43)

<a id="body-b452430b2e8ce9"></a> `run`。构造测试 tensor，数据分布或初值取 `ones`。 规模或参照对象 `3`。 显式属性 `dtype`=`torch.float32`, `device`=`device`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_dist_all.py#L133)

<a id="body-2d039ab5d15941"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.py#L53)

<a id="body-a43c01ac57549e"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.py#L62)

<a id="body-e6a56a90ff0e17"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/bench/prof.py#L44)

<a id="body-12b4ee113108f1"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/bench/prof.py#L53)

<a id="body-5a86bbbba37e13"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.py#L41)

<a id="body-394419f470142a"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.py#L46)

<a id="body-4dfdf7882bc155"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/nms.py#L51)

<a id="body-4c2235efb28f78"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/nms.py#L57)

<a id="body-84000a569eb933"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.py#L45)

<a id="body-7da6c1c8cca8dc"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.py#L54)

<a id="body-f1a0e220a5bc2a"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.py#L37)

<a id="body-c4cdb618f3b680"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.py#L41)

<a id="body-e2f8d03224254d"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/rope.py#L45)

<a id="body-aa4e868f4fe3f8"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/rope.py#L54)

<a id="body-ecd88dcc34a57f"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.py#L45)

<a id="body-b4dbf47138c4cb"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.py#L54)

<a id="body-52a7760e92d38d"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.py#L54)

<a id="body-bed5faf5092d07"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.py#L63)

<a id="body-6fbc63ca1823fc"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.py#L53)

<a id="body-01676234c3444d"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.py#L62)

<a id="body-c7d5fc61a05110"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.py#L48)

<a id="body-25a84257b30e61"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.py#L57)

<a id="body-4cfd1631a23684"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.py#L47)

<a id="body-751d1975f697dd"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.py#L56)

<a id="body-c3d2ab2d181ded"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.py#L42)

<a id="body-f8e71d51147d35"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.py#L47)

<a id="body-4475120ff411cb"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/relu/relu.py#L45)

<a id="body-1ca8659726b59a"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/relu/relu.py#L55)

<a id="body-0a9dc47f1bd60a"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.py#L37)

<a id="body-aaab6bb8acb671"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.py#L41)

<a id="body-ea0e8bf815f080"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.py#L47)

<a id="body-09357eefe50e14"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.py#L57)

<a id="body-5ac3b8c84bbc96"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.py#L42)

<a id="body-35c28886c566d9"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.py#L47)

<a id="body-949f1ff48009b0"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.py#L48)

<a id="body-9b8090088342ba"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.py#L57)

<a id="body-4bdadb5f8ac434"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sigmoid/sigmoid.py#L46)

<a id="body-e8ef3b382096a1"></a> `run_benchmark`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sigmoid/sigmoid.py#L56)

<a id="body-8672eb74e9897e"></a> `save_torch_buffer`。等待目标设备先前提交的工作完成。 规模或参照对象 `buffer.device`。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/adapter.py#L109)

<a id="body-69861d69c27595"></a> `test_append_paged_mla_kv_cache_reference_correctness`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_append_paged_mla_kv_cache_reference_correctness.py#L74)

<a id="body-53e90504bf94af"></a> `test_apply_rope_with_cos_sin_cache_inplace_reference_correctness`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_rope_with_cos_sin_cache_inplace_reference_correctness.py#L68)

<a id="body-831f7fe630296b"></a> `test_apply_rope_with_cos_sin_cache_reference_correctness`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_rope_with_cos_sin_cache_reference_correctness.py#L64)

<a id="body-91243fce944265"></a> `test_batch_attention_run_reference_correctness`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_batch_attention_run_reference_correctness.py#L68)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
