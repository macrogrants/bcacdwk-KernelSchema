# PORTABLE · 返回值和适用条件

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-77ffd8a7714e64d"></a> `& derived_cast`。函数 `& derived_cast` 返回的量是：按 C++ 标量或类型转换规则将`x` 解释为 `DerivedPolicy&`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/execution_policy.h#L49)

<a id="contract-bfc8eac4e1d9ca0"></a> `& derived_cast`。函数 `& derived_cast` 返回的量是：按 C++ 标量或类型转换规则将`x` 解释为 `const DerivedPolicy&`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/execution_policy.h#L55)

<a id="contract-b4d4d7b1bdfb1de"></a> `CPU_endCallValue`。函数 `CPU_endCallValue` 返回的量是：条件 `(callValue > 0)` 成立时选 `callValue`，否则选 `0`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarlo_gold.cu#L91)

<a id="contract-e77d2a1345b947a"></a> `Model.forward`。函数 `Model.forward` 返回的量是：`x` 加上 `1`。 [源中定义](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/reference/reference.py#L6)

<a id="contract-e7265753023ca18"></a> `__nv_bfloat16`。函数 `__nv_bfloat16` 返回的量是：保留已有地址/位表示，将`__x` 解释为 `const __nv_bfloat16&`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L103)

<a id="contract-dc41b13340e1233"></a> `_clamp`。返回 较大值，实际输入 `low, min(high, value)`。 [源中定义](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/score.py#L58)

<a id="contract-8dc2a2f6843e100"></a> `_clamp`。返回 较大值，实际输入 `low, min(high, value)`。 [源中定义](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/wiki_score.py#L40)

<a id="contract-180f71b958ba249"></a> `_clean_label`。函数 `_clean_label` 返回的量是：条件 `re.sub('\\(` 成立时选 `\\b(?`，否则选 `ns&#124;us&#124;µs&#124;μs&#124;ms)\\b\\)?', ' ', label or '', flags=re.I).strip()`。 [源中定义](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/partition.py#L174)

<a id="contract-c2e908ab4dc26bc"></a> `age_seconds`。返回 较大值，实际输入 `0.0, ((now or datetime.now(timezone.utc)) - stamp).total_seconds()`。 [源中定义](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/observability/_internal/common.py#L293)

<a id="contract-b19583496193510"></a> `apply`。函数 `apply` 返回的量是：按 C++ 标量或类型转换规则将`fmaxf(-128.f, fminf(127.f, src))` 解释为 `int8_t`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/detail/inner_product.h#L117)

<a id="contract-95dda3b78952ab2"></a> `apply`。函数 `apply` 返回的量是：按 C++ 标量或类型转换规则将`fmaxf(-128.f, fminf(127.f, src))` 解释为 `int8_t`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/detail/inner_product.h#L117)

<a id="contract-5cc31325599244f"></a> `apply`。函数 `apply` 返回的量是：按 C++ 标量或类型转换规则将`fmaxf(0.f, fminf(255.f, src))` 解释为 `uint8_t`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/detail/inner_product.h#L126)

<a id="contract-b852dfa690df0aa"></a> `apply`。函数 `apply` 返回的量是：按 C++ 标量或类型转换规则将`fmaxf(0.f, fminf(255.f, src))` 解释为 `uint8_t`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/detail/inner_product.h#L126)

<a id="contract-2df90c843240efe"></a> `apply`。函数 `apply` 返回的量是：按 C++ 标量或类型转换规则将`src` 解释为 `DstType`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/detail/inner_product.h#L109)

<a id="contract-c782be81dcc1401"></a> `apply`。函数 `apply` 返回的量是：按 C++ 标量或类型转换规则将`src` 解释为 `DstType`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/detail/inner_product.h#L109)

<a id="contract-f510ece67f43d4a"></a> `attention_valid_pairs`。函数 `attention_valid_pairs` 返回的量是：`nq` 乘以 `nkv`。 [源中定义](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_flops.py#L28)

<a id="contract-4727767a37e27ee"></a> `bfloat16_t`。函数 `bfloat16_t` 返回的量是：保留已有地址/位表示，将`max_word` 解释为 `bfloat16_t&`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L186)

<a id="contract-52168454b2aa7ee"></a> `data`。函数 `data` 返回的量是：保留已有地址/位表示，将`storage` 解释为 `pointer`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/aligned_buffer.h#L91)

<a id="contract-d62a4a066a90e67"></a> `data`。函数 `data` 返回的量是：保留已有地址/位表示，将`storage` 解释为 `pointer`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/aligned_buffer.h#L96)

<a id="contract-3bd5854e8f8f5c8"></a> `data`。函数 `data` 返回的量是：保留已有地址/位表示，将`storage` 解释为 `pointer`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/aligned_buffer.h#L91)

<a id="contract-fd5fb36c2e363de"></a> `data`。函数 `data` 返回的量是：保留已有地址/位表示，将`storage` 解释为 `pointer`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/aligned_buffer.h#L96)

<a id="contract-4462dcee278b7fb"></a> `data`。函数 `data` 返回的量是：保留已有地址/位表示，将`storage` 解释为 `pointer`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/aligned_buffer.h#L91)

<a id="contract-a74a00c7514b30d"></a> `data`。函数 `data` 返回的量是：保留已有地址/位表示，将`storage` 解释为 `pointer`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/aligned_buffer.h#L96)

<a id="contract-9ad99cd7bff50ad"></a> `div_ceil`。函数 `div_ceil` 返回的量是：条件 `(a % b != 0)` 成立时选 `(a / b + 1)`，否则选 `(a / b)`。 [源中定义](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/utils.cuh#L8)

<a id="contract-304a4645a93208e"></a> `elapsed_ms`。函数 `elapsed_ms` 返回的量是：按 C++ 标量或类型转换规则将`ms.count()` 解释为 `int`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/cpu_timer.h#L46)

<a id="contract-645380678a5f6a2"></a> `elapsed_seconds`。返回 较大值，实际输入 `0.0, (right - left).total_seconds()`。 [源中定义](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/observability/_internal/common.py#L286)

<a id="contract-ff9b640c238109d"></a> `elapsed_us`。函数 `elapsed_us` 返回的量是：按 C++ 标量或类型转换规则将`us.count()` 解释为 `std::uint64_t`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/cpu_timer.h#L53)

<a id="contract-3e1e20f9b4fc318"></a> `format_diff._rank`。返回 绝对值，实际输入 `d['deltas'][sort_field]['delta']`。 [源中定义](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/row_key.py#L146)

<a id="contract-2be088f74d84e54"></a> `format_diff._rank`。返回 较大值，实际输入 `(abs(x['delta']) for x in d['deltas'].values())`。 [源中定义](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/row_key.py#L149)

<a id="contract-87215533c3afe2d"></a> `from_real`。函数 `from_real` 返回的量是：按 C++ 标量或类型转换规则将`x` 解释为 `T`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/real.h#L52)

<a id="contract-1fa7bf4f6f5f981"></a> `from_real`。函数 `from_real` 返回的量是：按 C++ 标量或类型转换规则将`x` 解释为 `T`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/real.h#L52)

<a id="contract-eff04734455d5ec"></a> `from_real`。函数 `from_real` 返回的量是：按 C++ 标量或类型转换规则将`x` 解释为 `T`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/real.h#L50)

<a id="contract-4b8f354d28e96ec"></a> `getVersionBuild`。函数 `getVersionBuild` 返回的量是：`CUTLASS_BUILD` 加上 `0`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/version.h#L65)

<a id="contract-bfebe595a2351c3"></a> `getVersionBuild`。函数 `getVersionBuild` 返回的量是：`CUTLASS_BUILD` 加上 `0`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/version.h#L65)

<a id="contract-859d30c9be9eb52"></a> `getVersionBuild`。函数 `getVersionBuild` 返回的量是：`CUTLASS_BUILD` 加上 `0`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/version.h#L65)

<a id="contract-c6292e428f4247c"></a> `getVersionBuild`。函数 `getVersionBuild` 返回的量是：`CUTLASS_BUILD` 加上 `0`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/version.h#L65)

<a id="contract-ccbc8c52aaf2bbd"></a> `getVersionBuild`。函数 `getVersionBuild` 返回的量是：`CUTLASS_BUILD` 加上 `0`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/version.h#L65)

<a id="contract-a0f60b6b58edc5e"></a> `getVersionBuild`。函数 `getVersionBuild` 返回的量是：`CUTLASS_BUILD` 加上 `0`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/version.h#L65)

<a id="contract-0e7fa72317d7947"></a> `getVersionBuild`。函数 `getVersionBuild` 返回的量是：`CUTLASS_BUILD` 加上 `0`。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/version.h#L65)

<a id="contract-cf5d53b3deb42d7"></a> `get_base_ptr`。函数 `get_base_ptr` 返回的量是：保留已有地址/位表示，将`base` 解释为 `ptr_t`。 [源中定义](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/sym_buffer.cuh#L30)

<a id="contract-215c5fc8820a655"></a> `inner_product<Array<bin1_t, 32>, Array<bin1_t, 32>, int>`。函数 `inner_product<Array<bin1_t, 32>, Array<bin1_t, 32>, int>` 返回的量是：`accum` 加上 `c`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/detail/inner_product.h#L66)

<a id="contract-81808bf96b1fc11"></a> `inner_product<Array<bin1_t, 32>, Array<bin1_t, 32>, int>`。函数 `inner_product<Array<bin1_t, 32>, Array<bin1_t, 32>, int>` 返回的量是：`accum` 加上 `c`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/detail/inner_product.h#L66)

<a id="contract-d517bfdb7148e9b"></a> `inspectorRingDrain`。函数 `inspectorRingDrain` 返回的量是：按 C++ 标量或类型转换规则将`0` 解释为 `inspectorResult_t`。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/inspector_ring.h#L102)

<a id="contract-e0bdecbace4b50c"></a> `inspectorRingDrain`。函数 `inspectorRingDrain` 返回的量是：按 C++ 标量或类型转换规则将`2` 解释为 `inspectorResult_t`。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/inspector_ring.h#L91)

<a id="contract-0c598d5e017c893"></a> `lowest`。函数 `lowest` 返回的量是：保留已有地址/位表示，将`lowest_word` 解释为 `bfloat16_t&`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L193)

<a id="contract-2b9bb6a0474e29f"></a> `main`。函数 `main` 返回的量是：`i` 加上 `1`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stdexec_stream.cu#L63)

<a id="contract-5cff65487360afb"></a> `main`。函数 `main` 返回的量是：条件 `(TEST_LAUNCH == 0 &#124;&#124; TEST_LAUNCH == 2)` 成立时选 `EXIT_SUCCESS`，否则选 `EXIT_FAILURE`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_cdp_variant_state.cu#L32)

<a id="contract-b9133dcf3057f3e"></a> `main`。函数 `main` 返回的量是：条件 `(TEST_LAUNCH == 1)` 成立时选 `EXIT_SUCCESS`，否则选 `EXIT_FAILURE`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_cdp_variant_state.cu#L30)

<a id="contract-729192350c2f25a"></a> `nixl_b_params_get`。函数 `nixl_b_params_get` 返回的量是：条件 `absl::SimpleAtoi(it->second, &result)` 成立时选 `result`，否则选 `default_value`。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/ucx/ucx_utils.h#L54)

<a id="contract-b6265c7d8cc0484"></a> `offset_value`。函数 `offset_value` 返回的量是：按 C++ 标量或类型转换规则将`m_offset` 解释为 `difference_type`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/offset_iterator.h#L124)

<a id="contract-ad14cad6c41109c"></a> `operator`。函数 `operator` 返回的量是：`x` 乘以 `multiplier`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_common.cuh#L45)

<a id="contract-a58c10fd871bf38"></a> `operator`。函数 `operator` 返回的量是：条件 `(index < static_cast<OffsetT>(expected_num_selected))` 成立时选 `expected_selected_it[index]`，否则选 `expected_rejected_it[index - expected_num_selected]`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_common.cuh#L72)

<a id="contract-45871f335c93af0"></a> `operator`。函数 `operator` 返回的量是：条件 `(x % mod == 0)` 成立时选 `true`，否则选 `false`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_common.cuh#L35)

<a id="contract-8bca29e5c78d198"></a> `operator<`。函数 `operator<` 返回的量是：条件 `lhs.key == rhs.key` 成立时选 `lhs.val < rhs.val`，否则选 `lhs.key < rhs.key`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/custom_type.h#L80)

<a id="contract-2e5c223a228baa4"></a> `operator>`。函数 `operator>` 返回的量是：条件 `lhs.key == rhs.key` 成立时选 `lhs.val > rhs.val`，否则选 `lhs.key > rhs.key`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/custom_type.h#L94)

<a id="contract-46e8da44015451a"></a> `remove_negative_zero`。函数 `remove_negative_zero` 返回的量是：条件 `complex<double>( real(x) == -0.0` 成立时选 `0.0 : real(x), imag(x) == -0.0 ? 0.0`，否则选 `imag(x) )`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L227)

<a id="contract-fbceaa7005cf795"></a> `remove_negative_zero`。函数 `remove_negative_zero` 返回的量是：条件 `complex<double>( real(x) == -0.0` 成立时选 `0.0 : real(x), imag(x) == -0.0 ? 0.0`，否则选 `imag(x) )`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L227)

<a id="contract-ee32a023d7bcc52"></a> `remove_negative_zero`。函数 `remove_negative_zero` 返回的量是：条件 `x == -0.0` 成立时选 `0.0`，否则选 `x`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L161)

<a id="contract-4d806a76b622eb9"></a> `remove_negative_zero`。函数 `remove_negative_zero` 返回的量是：条件 `x == -0.0` 成立时选 `0.0`，否则选 `x`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L161)

<a id="contract-34d3923535f6dca"></a> `remove_negative_zero`。函数 `remove_negative_zero` 返回的量是：条件 `x == -0.f` 成立时选 `0.f`，否则选 `x`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L149)

<a id="contract-fb2fe67d01975b1"></a> `remove_negative_zero`。函数 `remove_negative_zero` 返回的量是：条件 `x == -0.f` 成立时选 `0.f`，否则选 `x`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L149)

<a id="contract-97e0a326a7cea25"></a> `run_nsys_profile`。函数 `run_nsys_profile` 返回的量是：`attempts` 加上 `1`。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/benchmark_fuse_moe.py#L274)

<a id="contract-e39662647c5b871"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/enumerated_types.cpp#L69)

<a id="contract-f5c658a63a640e2"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/enumerated_types.cpp#L113)

<a id="contract-b1ab46b13d15257"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/enumerated_types.cpp#L161)

<a id="contract-5348d2b0bb8c15b"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/enumerated_types.cpp#L205)

<a id="contract-3899173cb316109"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/enumerated_types.cpp#L252)

<a id="contract-7c88cec4dd025a4"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/enumerated_types.cpp#L69)

<a id="contract-175afae9b424a23"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/enumerated_types.cpp#L113)

<a id="contract-af5dfed2bc1161b"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/enumerated_types.cpp#L161)

<a id="contract-0178391eabf1af3"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/enumerated_types.cpp#L205)

<a id="contract-69a747fefe5e5bf"></a> `to_string`。函数 `to_string` 返回的量是：条件 `pretty` 成立时选 `"Invalid"`，否则选 `"invalid"`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/enumerated_types.cpp#L252)

<a id="contract-c017d4751830314"></a> `trim`。函数 `trim` 返回的量是：条件 `(start == std::string::npos &#124;&#124; end == std::string::npos)` 成立时选 `""`，否则选 `str.substr(start, end - start + 1)`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/envUtils.cpp#L69)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
