# PORTABLE · 数值参考和测试输入（3）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-184104df23a19f"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L106)

<a id="body-6ec8d46706db7c"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L179)

<a id="body-66acc8da43d1b6"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L179)

<a id="body-dfc4c28d439fef"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L154)

<a id="body-da94cafbd206a0"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L154)

<a id="body-7fc701ea2ed2af"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L219)

<a id="body-6d36039fce8ac5"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L219)

<a id="body-1728a030a607ba"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L187)

<a id="body-cd6ca6f5cc2194"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L187)

<a id="body-6ca2568c968035"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L99)

<a id="body-c915ce6b5cb07f"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L163)

<a id="body-3c9463fdf1ba25"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L163)

<a id="body-236604fc360a86"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L127)

<a id="body-69ba3696fe2c20"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L228)

<a id="body-c12d5158e5fb3a"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L228)

<a id="body-f8aa0468cf9ee8"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L113)

<a id="body-ae916750611838"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L196)

<a id="body-9ded0480d0dd5d"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L196)

<a id="body-54dc5e4702cd15"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L170)

<a id="body-bf284f085bf1b8"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L170)

<a id="body-c72dcf2c0189a3"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L236)

<a id="body-74069c5a74fd84"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L236)

<a id="body-2767634fded66d"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L203)

<a id="body-ba6aefe86657b4"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `uint8_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L203)

<a id="body-3e736c55b6ce20"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L149)

<a id="body-3836ecd9936d3b"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L278)

<a id="body-c2f6d015d99fdc"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L278)

<a id="body-734ba7ba1a3830"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L135)

<a id="body-5563a56a57b980"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L246)

<a id="body-581ad79103f345"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L246)

<a id="body-4561728bd9de10"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L285)

<a id="body-af0ad4c5b814ca"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L285)

<a id="body-9b9410aa7ac8c5"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L253)

<a id="body-a04e6605571a1d"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `bfloat16_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L253)

<a id="body-68b403dbfb4885"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L50)

<a id="body-956ddd3f4f9123"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L50)

<a id="body-1238f348b014a8"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L50)

<a id="body-844fffdf0f4ab3"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L64)

<a id="body-2ada93d6a40703"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L82)

<a id="body-b396196bb411dc"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L82)

<a id="body-a074d4b875a4d0"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L78)

<a id="body-87c2387c7f2cd4"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L115)

<a id="body-40f29d20291690"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L115)

<a id="body-805d5b65e54e88"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L57)

<a id="body-dcb10e4b0ba224"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L57)

<a id="body-01f6584fceef93"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L89)

<a id="body-536b1599615450"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L89)

<a id="body-53b80c55c04321"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L122)

<a id="body-cebfa7804d304f"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `int8_t`, `half_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L122)

<a id="body-409672f45eff3d"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L156)

<a id="body-68f6299dd8eeb3"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L294)

<a id="body-bf15473a7e3852"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L294)

<a id="body-64f659b1c45baa"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L142)

<a id="body-6a510f1c7c20af"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L262)

<a id="body-cc66cda3277928"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L262)

<a id="body-41c1014155b693"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L301)

<a id="body-fa2bbba37af97f"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L301)

<a id="body-d9d86d6c964647"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L269)

<a id="body-d084b125ea0777"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `bfloat16_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L269)

<a id="body-2f27faf3f1e8fd"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L57)

<a id="body-80c28274793b01"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L66)

<a id="body-57f68ac4f62ce9"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L66)

<a id="body-59c656f391168f"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L71)

<a id="body-befb09d79e29ce"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L99)

<a id="body-f9f670c7cba729"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L99)

<a id="body-e1f02ec7afb8c5"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L85)

<a id="body-74a09b2de45a73"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L131)

<a id="body-c72c8fd85f38c5"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L131)

<a id="body-f7deeb0f9dc8c6"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L73)

<a id="body-8534ea6c4dcc74"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L73)

<a id="body-a24cc30ce16d0a"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L106)

<a id="body-edbe4aa47c5180"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L106)

<a id="body-cb6e96654cac84"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L138)

<a id="body-ed96f632b9fd37"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `uint8_t`, `half_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L138)

<a id="body-dcf5a938319601"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `float`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_other.cu#L83)

<a id="body-5a515d9afbce72"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `float`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_other.cu#L83)

<a id="body-12e169558c5430"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `double`, `double`, `double`, `double`, `double`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_other.cu#L92)

<a id="body-eee0cfa1c13a9e"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `double`, `double`, `double`, `double`, `double`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_other.cu#L65)

<a id="body-faeae19e81dd94"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `double`, `double`, `double`, `double`, `double`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_other.cu#L92)

<a id="body-eb838302c8052c"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `double`, `double`, `void`, `double`, `double`, `double`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_other.cu#L100)

<a id="body-59185d25c112f9"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `double`, `double`, `void`, `double`, `double`, `double`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_other.cu#L100)

<a id="body-dd44eff242896c"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `float`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_other.cu#L74)

<a id="body-80b33dfe221a08"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `float`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_other.cu#L74)

<a id="body-311502eabfd197"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `float`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_other.cu#L66)

<a id="body-1cac87c7151555"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `float`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_other.cu#L57)

<a id="body-effa6ca3bac2c4"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `float`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_other.cu#L66)

<a id="body-c80dec1e8c932f"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_other.cu#L49)

<a id="body-001b5e82662e2e"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_other.cu#L49)

<a id="body-3450e7e01f2bd3"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_other.cu#L49)

<a id="body-95020aa25aa0cc"></a> `initialize_gemm_reference_operations_fp_other`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `void`, `half_t`, `half_t`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_other.cu#L57)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
