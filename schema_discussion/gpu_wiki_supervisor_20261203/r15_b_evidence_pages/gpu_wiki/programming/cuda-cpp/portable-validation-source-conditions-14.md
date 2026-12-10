# PORTABLE · 输入与测试条件（14）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-80669531745eb"></a> `uint128_t / host_arithmetic`。测试要求 `z.hilo_.lo` 等于 `i`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/uint128.cu#L73)

<a id="rule-48b308bd12e5e"></a> `uint128_t / host_arithmetic`。测试要求 `z.hilo_.lo` 等于 `i`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L78)

<a id="rule-0972ff127580c"></a> `gdn_decode_bf16_state`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2701)

<a id="rule-408ce83725cbc"></a> `test_xqa`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L28)

<a id="rule-80e3c25a79495"></a> `setup`。分支 `IS_ROCM；ROCM_BACKEND == 'triton'；非（os.path.isdir('.git')）`。断言要求 `os.path.isdir('third_party/aiter')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L227)

<a id="rule-12b0eea01dd7e"></a> `setup`。分支 `IS_ROCM；ROCM_BACKEND == 'triton'；非（os.path.isdir('.git')）`。断言要求 `os.path.isdir('third_party/aiter')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L226)

<a id="rule-c9209ec5fe3bd"></a> `setup`。分支 `IS_ROCM；非（ROCM_BACKEND == 'triton'）；ROCM_BACKEND == 'ck'；非（os.path.isdir('.git')）`。断言要求 `os.path.exists('csrc/composable_kernel/example/ck_tile/01_fmha/generate.py')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L238)

<a id="rule-8a2d8311d5c41"></a> `setup`。分支 `IS_ROCM；非（ROCM_BACKEND == 'triton'）；ROCM_BACKEND == 'ck'；非（os.path.isdir('.git')）`。断言要求 `os.path.exists('csrc/composable_kernel/example/ck_tile/01_fmha/generate.py')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L237)

<a id="rule-acae596a30d46"></a> `racecheck_repro_1d_bulk`。分支 `__name__ == '__main__'`。断言要求 `torch.equal(src, dst)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L73)

<a id="rule-2d26ac5a7f1a5"></a> `racecheck_repro_1d_tensor`。分支 `__name__ == '__main__'`。断言要求 `torch.equal(src, dst)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L83)

<a id="rule-282f8cb9e9516"></a> `setup`。分支 `非（IS_ROCM）；非（os.path.isdir('.git')）`。断言要求 `os.path.exists('csrc/cutlass/include/cutlass/cutlass.h')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L246)

<a id="rule-c8bcc04094790"></a> `setup`。分支 `非（IS_ROCM）；非（os.path.isdir('.git')）`。断言要求 `os.path.exists('csrc/cutlass/include/cutlass/cutlass.h')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L245)

<a id="rule-b5f17df2411ec"></a> 测试要求 `remote_agent_name` 等于 `getAgentName(i)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/utils.cu#L125)

<a id="rule-f40568add3f88"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L342)

<a id="rule-c20eb7aba857a"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L342)

<a id="rule-fc9469c9f69f2"></a> 测试要求 `std::isnan(d)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L327)

<a id="rule-3e80d61b80ea0"></a> 测试要求 `std::isnan(d)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L327)

<a id="rule-1e37c6eb1e4f2"></a> 测试要求 `std::isinf(d)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L330)

<a id="rule-adc9f1bf5a320"></a> 测试要求 `std::isinf(d)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L330)

<a id="rule-4b3e1c5f120e5"></a> 测试要求 `std::abs(d - expected) < kThreshold` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L333)

<a id="rule-f1dd47664b381"></a> 测试要求 `std::abs(d - expected) < kThreshold` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L333)

<a id="rule-88bb28f3b0720"></a> 测试要求 `d == (a - b)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L204)

<a id="rule-e49ebfff75066"></a> 测试要求 `d == (a - b)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L204)

<a id="rule-a3ef5b5e00ac1"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L211)

<a id="rule-341de873385ad"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L211)

<a id="rule-30ebd44f70392"></a> 测试要求 `d == (a * b)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L262)

<a id="rule-9cf55c134d68f"></a> 测试要求 `d == (a * b)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L262)

<a id="rule-420713f41fa50"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L269)

<a id="rule-fb102c4f0ff5f"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L269)

<a id="rule-49a2476227279"></a> 测试要求 `got == expected` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L486)

<a id="rule-a06b21fbc5399"></a> 测试要求 `got == expected` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L486)

<a id="rule-23ae5bfe8682d"></a> 测试要求 `d == (a * b + c)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L399)

<a id="rule-701814631bdce"></a> 测试要求 `d == (a * b + c)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L399)

<a id="rule-249669528d934"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L406)

<a id="rule-c94dd43d7d3e4"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L406)

<a id="rule-4b56d11d721b1"></a> 测试要求 `d == (a + b)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L146)

<a id="rule-eb8aa90ebca15"></a> 测试要求 `d == (a + b)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L146)

<a id="rule-410e1ece8e86e"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L153)

<a id="rule-776b898e98c23"></a> 测试要求 `some_d_nonzero` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L153)

<a id="rule-b21d07820a5b2"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(ct0), Nonempty<int> const&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L703)

<a id="rule-d2e94e7abeba6"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(ct0), Nonempty<int> const&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L703)

<a id="rule-12084e0bd6e05"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(ct1), int const&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L704)

<a id="rule-52dad98d28d12"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(ct1), int const&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L704)

<a id="rule-c21f707621a55"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(ct2), Empty<42>>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L705)

<a id="rule-fe2e77518586a"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(ct2), Empty<42>>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L705)

<a id="rule-c452f68c20c7b"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(r0), Nonempty<int>&&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L712)

<a id="rule-0e07b6e7d5e9e"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(r0), Nonempty<int>&&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L712)

<a id="rule-0fbd73ee93f07"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(r1), int&&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L713)

<a id="rule-cde6bb5f9b62c"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(r1), int&&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L713)

<a id="rule-3290c193e81b5"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(r2), Empty<42>>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L714)

<a id="rule-69ab7700fc365"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(r2), Empty<42>>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L714)

<a id="rule-8d7070c983e2d"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(t0), Nonempty<int>&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L693)

<a id="rule-e8134176dc354"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(t0), Nonempty<int>&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L693)

<a id="rule-f7c3094a45662"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(t1), int&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L694)

<a id="rule-f4e905ab222a8"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(t1), int&>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L694)

<a id="rule-67f5901b2a203"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(t2), Empty<42>>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L695)

<a id="rule-8bf008e3e7b56"></a> `CuTe_core / PackedTupleGetValueCategory`。测试要求 `(cute::is_same_v<decltype(t2), Empty<42>>)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L695)

<a id="rule-cc4668207189f"></a> `Epilogue_thread_linear_combination_planar_complex / f32`。测试要求 `ElementOutput(expected.imag()) == got.imag()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L112)

<a id="rule-7427321b75d9c"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f32`。测试要求 `ElementOutput(expected.imag()) == got.imag()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L197)

<a id="rule-5c9fe43386073"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f16`。测试要求 `ElementOutput(expected.imag()) == got.imag()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L281)

<a id="rule-6a879b0eedee2"></a> `Epilogue_thread_linear_combination_planar_complex / f32`。测试要求 `ElementOutput(expected.imag()) == got.imag()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L112)

<a id="rule-038f419f2c354"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f32`。测试要求 `ElementOutput(expected.imag()) == got.imag()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L197)

<a id="rule-c99742826c355"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f16`。测试要求 `ElementOutput(expected.imag()) == got.imag()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L281)

<a id="rule-38ee9986d9c31"></a> `Epilogue_thread_linear_combination_planar_complex / f32`。测试要求 `ElementOutput(expected.real()) == got.real()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L111)

<a id="rule-416ed5112042f"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f32`。测试要求 `ElementOutput(expected.real()) == got.real()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L196)

<a id="rule-389ae3081e773"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f16`。测试要求 `ElementOutput(expected.real()) == got.real()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L280)

<a id="rule-fe641985db077"></a> `Epilogue_thread_linear_combination_planar_complex / f32`。测试要求 `ElementOutput(expected.real()) == got.real()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L111)

<a id="rule-b5a531ca08545"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f32`。测试要求 `ElementOutput(expected.real()) == got.real()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L196)

<a id="rule-7da35579ca3de"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f16`。测试要求 `ElementOutput(expected.real()) == got.real()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L280)

<a id="rule-2f1667a8c7abf"></a> `Epilogue_thread_linear_combination_planar_complex / f32`。测试要求 `expected.real() != Element(0) &#124;&#124; expected.imag() != Element(0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L113)

<a id="rule-d802f7bfca5be"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f32`。测试要求 `expected.real() != Element(0) &#124;&#124; expected.imag() != Element(0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L198)

<a id="rule-c18d9b8ee7ab3"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f16`。测试要求 `expected.real() != Element(0) &#124;&#124; expected.imag() != Element(0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L282)

<a id="rule-526518da8c18c"></a> `Epilogue_thread_linear_combination_planar_complex / f32`。测试要求 `expected.real() != Element(0) &#124;&#124; expected.imag() != Element(0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L113)

<a id="rule-74758d08d070a"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f32`。测试要求 `expected.real() != Element(0) &#124;&#124; expected.imag() != Element(0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L198)

<a id="rule-36c6fe3db42e7"></a> `Epilogue_thread_linear_combination_planar_complex / f16_f16`。测试要求 `expected.real() != Element(0) &#124;&#124; expected.imag() != Element(0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination_planar_complex.cu#L282)

<a id="rule-80c4c0070bd78"></a> `tfloat32_t / host_round_half_ulp`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L192)

<a id="rule-9e3966251b351"></a> `tfloat32_t / host_round_half_ulp`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L192)

<a id="rule-85f9ad45f7618"></a> `PredicatedTileIterator / tensor_op_64x64x32_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L229)

<a id="rule-6713069ebe0d9"></a> `PredicatedTileIterator / tensor_op_128x64x32_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L346)

<a id="rule-e751a0a653811"></a> `PredicatedTileIterator / tensor_op_128x256x32_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L466)

<a id="rule-33ddd62577b7c"></a> `PredicatedTileIterator / volta_tensor_op_64x64x32_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L582)

<a id="rule-349400ad98f63"></a> `PredicatedTileIterator / volta_tensor_op_64x128x32_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L699)

<a id="rule-fcfd383f79888"></a> `PredicatedTileIterator / volta_tensor_op_128x256x32_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L816)

<a id="rule-9af57f3964797"></a> `PredicatedTileIterator / volta_tensor_op_256x128x32_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L882)

<a id="rule-6e4dd0e989880"></a> `PredicatedTileIterator / simt_32x64x8_32x64x1`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1000)

<a id="rule-9734e1496ba78"></a> `PredicatedTileIterator / simt_128x128x8_32x64x1`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1117)

<a id="rule-56afb2b2e119d"></a> `PredicatedTileIterator / tensor_op_64x64x32_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L229)

<a id="rule-1a3df916d5bf0"></a> `PredicatedTileIterator / tensor_op_128x64x32_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L346)

<a id="rule-eb7975642b6b3"></a> `PredicatedTileIterator / tensor_op_128x256x32_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L466)

<a id="rule-3c1d2ac52da0a"></a> `PredicatedTileIterator / volta_tensor_op_64x64x32_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L582)

<a id="rule-8a8cbec326f55"></a> `PredicatedTileIterator / volta_tensor_op_64x128x32_32x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L699)

<a id="rule-e04df4315a944"></a> `PredicatedTileIterator / volta_tensor_op_128x256x32_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L816)

<a id="rule-6bdd826747d31"></a> `PredicatedTileIterator / volta_tensor_op_256x128x32_64x64x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L882)

<a id="rule-2b6a0c851150f"></a> `PredicatedTileIterator / simt_32x64x8_32x64x1`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1000)

<a id="rule-0e2daac35a567"></a> `PredicatedTileIterator / simt_128x128x8_32x64x1`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1117)

<a id="rule-36c6ddf11d87e"></a> `SM50_Device_Gemv_f16n_f16_f16_simt_f32 / RowMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L431)

<a id="rule-1577a1d608146"></a> `SM50_Device_Gemv_f32n_f32_f32_simt_f32 / RowMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L462)

<a id="rule-58da6e8a6d4bb"></a> `SM50_Device_Gemv_f64n_f64_f64_simt_f64 / RowMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L493)

<a id="rule-0a0ca56132c41"></a> `SM50_Device_Gemv_f16n_f16_f16_simt_f32 / ColumnMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L523)

<a id="rule-f3fe9ffbb31f8"></a> `SM50_Device_Gemv_f32n_f32_f32_simt_f32 / ColumnMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L553)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
