# PORTABLE · 输入与测试条件（80）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f968e75b003ad"></a> `test_gemm_gated_varlen_m_concat`。测试把 `'num_groups'` 轮换为 `[3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L773)

<a id="rule-338ce390b86a2"></a> `test_gemm_gated_varlen_m_concat`。测试把 `'pre_allocate_out'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L765)

<a id="rule-1f119f4233d95"></a> `test_gemm_norm_act`。测试把 `'activation'` 轮换为 `[None, 'silu', 'relu', 'gelu_tanh_approx']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L830)

<a id="rule-6bd5d7964ad50"></a> `test_gemm_norm_act`。测试把 `'has_C'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L831)

<a id="rule-6b403160fc6ee"></a> `test_gemm_norm_act`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L834)

<a id="rule-4436c47a28124"></a> `test_gemm_norm_act`。测试把 `'k'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L833)

<a id="rule-6e858f8abe2c2"></a> `test_gemm_norm_act`。测试把 `'n'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L832)

<a id="rule-1a6d98c22af10"></a> `test_gemm_norm_act`。测试把 `'swap_ab'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L828)

<a id="rule-99858c5c01706"></a> `test_gemm_norm_act`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L829)

<a id="rule-d31bb3a5fb3fb"></a> `test_gemm_norm_act_colvec_and_rowvec`。测试把 `'M,N,K'` 轮换为 `[(4096, 4096, 4096)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L891)

<a id="rule-d235e02b42763"></a> `test_gemm_norm_act_colvec_and_rowvec`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L892)

<a id="rule-64eac2bc69d9c"></a> `test_gemm_norm_act_colvec_and_rowvec`。测试把 `'tile_M,tile_N'` 轮换为 `[(128, 128), (128, 256), (64, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L890)

<a id="rule-84b20160236ca"></a> `test_gemm_norm_act_empty`。测试把 `'activation'` 轮换为 `['relu', 'swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1184)

<a id="rule-061e9a784456d"></a> `test_gemm_norm_act_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1183)

<a id="rule-2de42cf538437"></a> `test_gemm_norm_gated`。测试把 `'activation'` 轮换为 `['swiglu', 'reglu', 'geglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L944)

<a id="rule-1b5235509e7af"></a> `test_gemm_norm_gated`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L947)

<a id="rule-0d4396979ab58"></a> `test_gemm_norm_gated`。测试把 `'k'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L946)

<a id="rule-66d42513bea47"></a> `test_gemm_norm_gated`。测试把 `'n'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L945)

<a id="rule-b664fe4c8414c"></a> `test_gemm_norm_gated`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L943)

<a id="rule-98a58a797e5b5"></a> `test_gemm_rms`。测试把 `'has_C'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L781)

<a id="rule-b216dc9a377a7"></a> `test_gemm_rms`。测试把 `'has_norm_weight'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L780)

<a id="rule-bfa44bf54ed2f"></a> `test_gemm_rms`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L782)

<a id="rule-dc96c30157e53"></a> `test_gemm_rms`。测试把 `'k'` 轮换为 `[736, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L784)

<a id="rule-dd687abbf9a4b"></a> `test_gemm_rms`。测试把 `'m'` 轮换为 `[960, 1920]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L785)

<a id="rule-4861639ea4b35"></a> `test_gemm_rms`。测试把 `'n'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L783)

<a id="rule-e26135c628652"></a> `test_gemm_rms`。测试把 `'premult_dtype'` 轮换为 `[None, torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L779)

<a id="rule-5c42f09d63c51"></a> `test_gemm_rms`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L778)

<a id="rule-169628052e735"></a> `test_gemm_rms_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1166)

<a id="rule-a69983a8129cd"></a> `test_gemm_rms_then_norm_act`。测试把 `'activation'` 轮换为 `[None, 'silu', 'gelu_tanh_approx']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L985)

<a id="rule-8d1ca7ca9f13e"></a> `test_gemm_rms_then_norm_act`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L986)

<a id="rule-fdf603419a3c3"></a> `test_gemm_rms_then_norm_act`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L984)

<a id="rule-6c1b665ac5339"></a> `test_gemm_sr_different_seeds`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L750)

<a id="rule-4c9d5af9ec253"></a> `test_gemm_sr_different_seeds`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L743)

<a id="rule-c24cf390b1c2d"></a> `test_gemm_sr_different_seeds`。测试把 `'k'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L745)

<a id="rule-7e3b946c27b64"></a> `test_gemm_sr_different_seeds`。测试把 `'m'` 轮换为 `[480]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L746)

<a id="rule-bcf80c6bb7b85"></a> `test_gemm_sr_different_seeds`。测试把 `'n'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L744)

<a id="rule-03a3190ae0a3e"></a> `test_gemm_sr_requires_sm100`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L733)

<a id="rule-6e4d973046c84"></a> `test_gemm_sr_requires_sm100`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L729)

<a id="rule-f01aeeb8922f5"></a> `test_gemm_stochastic_rounding`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L713)

<a id="rule-4f8b63e5d6681"></a> `test_gemm_stochastic_rounding`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L702)

<a id="rule-93492e69f46d8"></a> `test_gemm_stochastic_rounding`。测试把 `'k'` 轮换为 `[256, 768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L704)

<a id="rule-4a38cbc0ccb65"></a> `test_gemm_stochastic_rounding`。测试把 `'m'` 轮换为 `[480, 960]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L705)

<a id="rule-69a46fa251b6e"></a> `test_gemm_stochastic_rounding`。测试把 `'n'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L703)

<a id="rule-0d735e04bb447"></a> `test_gemm_stochastic_rounding`。测试把 `'sr_seed'` 轮换为 `[0, 42]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L701)

<a id="rule-e5720004e24bb"></a> `test_gemm_symmetric_empty`。测试把 `'has_C'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L63)

<a id="rule-a484a8560794d"></a> `test_gemm_symmetric_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L62)

<a id="rule-45d55174fd972"></a> `test_gemm_symmetric_tensor_scalar_k0`。测试把 `'scalar_kind'` 轮换为 `['alpha', 'beta']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L84)

<a id="rule-a5fc91eee0837"></a> `test_gemm_varlen_k`。测试把 `'alpha'` 轮换为 `[1.0, 0.93]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L159)

<a id="rule-923ff81bec6e6"></a> `test_gemm_varlen_k`。测试把 `'alpha_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L157)

<a id="rule-17252b9bdd1f5"></a> `test_gemm_varlen_k`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L155)

<a id="rule-1688097adefd0"></a> `test_gemm_varlen_k`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L153)

<a id="rule-2c3d33a9b0bfb"></a> `test_gemm_varlen_k`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L161)

<a id="rule-1383f755dd9bc"></a> `test_gemm_varlen_k`。测试把 `'k'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L215)

<a id="rule-0f201e8a4b515"></a> `test_gemm_varlen_k`。测试把 `'m'` 轮换为 `[2048, 1064, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L163)

<a id="rule-82272f6fd1e82"></a> `test_gemm_varlen_k`。测试把 `'n'` 轮换为 `[1024, 1504, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L162)

<a id="rule-ccdb52f574c46"></a> `test_gemm_varlen_k`。测试把 `'n'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L214)

<a id="rule-1895d74756e88"></a> `test_gemm_varlen_k`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L166)

<a id="rule-db345e51f0ac1"></a> `test_gemm_varlen_k`。测试把 `'num_groups'` 轮换为 `[3, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L216)

<a id="rule-c8438208a5f84"></a> `test_gemm_varlen_k`。测试把 `'permute_batch'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L152)

<a id="rule-1f244f15f3a68"></a> `test_gemm_varlen_k_concat_out_m`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L423)

<a id="rule-112b6902f9a8a"></a> `test_gemm_varlen_k_concat_out_m`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L424)

<a id="rule-e45eb46a4bac5"></a> `test_gemm_varlen_k_concat_out_m`。测试把 `'m'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L426)

<a id="rule-5eb75c54a96dc"></a> `test_gemm_varlen_k_concat_out_m`。测试把 `'n'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L425)

<a id="rule-c1367eb60284b"></a> `test_gemm_varlen_k_concat_out_m`。测试把 `'num_groups'` 轮换为 `[3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L427)

<a id="rule-db7913f772f0d"></a> `test_gemm_varlen_k_concat_out_m`。测试把 `'pre_allocate_out'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L422)

<a id="rule-400274ecf7e17"></a> `test_gemm_varlen_k_empty`。测试把 `'zero_dim'` 轮换为 `['total_k', 'M', 'N']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L486)

<a id="rule-a8ca4a0e9fc35"></a> `test_gemm_varlen_k_tma_gather_matches_cpasync`。测试把 `'dynamic_persistent'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L88)

<a id="rule-7017bb5255f72"></a> `test_gemm_varlen_k_tma_gather_matches_cpasync`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L89)

<a id="rule-f7a72fb53bc79"></a> `test_gemm_varlen_k_tma_gather_matches_cpasync`。测试把 `'m'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L91)

<a id="rule-deeb57a1a84ba"></a> `test_gemm_varlen_k_tma_gather_matches_cpasync`。测试把 `'n'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L90)

<a id="rule-a8a2ff9b422a3"></a> `test_gemm_varlen_k_with_zero_lengths`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L220)

<a id="rule-c58bca4728df5"></a> `test_gemm_varlen_k_with_zero_lengths`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L222)

<a id="rule-a8673d48c2d44"></a> `test_gemm_varlen_k_with_zero_lengths`。测试把 `'m'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L224)

<a id="rule-1de88a5b8b4ce"></a> `test_gemm_varlen_k_with_zero_lengths`。测试把 `'n'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L223)

<a id="rule-2e599b2c3e28d"></a> `test_gemm_varlen_m`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L165)

<a id="rule-c6547543a68c7"></a> `test_gemm_varlen_m`。测试把 `'alpha'` 轮换为 `[1.0, 1.7]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L160)

<a id="rule-5584255608f49"></a> `test_gemm_varlen_m`。测试把 `'alpha_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L159)

<a id="rule-a89af86d22dbe"></a> `test_gemm_varlen_m`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L163)

<a id="rule-f598583fb2359"></a> `test_gemm_varlen_m`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L111)

<a id="rule-dcaf5d14d546f"></a> `test_gemm_varlen_m`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L156)

<a id="rule-fd28191c41188"></a> `test_gemm_varlen_m`。测试把 `'has_bias'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L158)

<a id="rule-014bb7b6921aa"></a> `test_gemm_varlen_m`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L167)

<a id="rule-4739764a087a8"></a> `test_gemm_varlen_m`。测试把 `'k'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L113)

<a id="rule-a8893554f778e"></a> `test_gemm_varlen_m`。测试把 `'k'` 轮换为 `[736, 1024, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L169)

<a id="rule-aa1fe96ac41c3"></a> `test_gemm_varlen_m`。测试把 `'n'` 轮换为 `[1504, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L168)

<a id="rule-6225dfa2a4cbe"></a> `test_gemm_varlen_m`。测试把 `'n'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L112)

<a id="rule-ef57db3afd6e8"></a> `test_gemm_varlen_m`。测试把 `'num_groups'` 轮换为 `[3, 5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L172)

<a id="rule-f8a7e087128f3"></a> `test_gemm_varlen_m`。测试把 `'num_groups'` 轮换为 `[3, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L114)

<a id="rule-2f3f59b5ba683"></a> `test_gemm_varlen_m`。测试把 `'pre_allocate_out'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L155)

<a id="rule-b1003ada2b0cc"></a> `test_gemm_varlen_m_bias`。测试把 `'k'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L148)

<a id="rule-94ab35153ac32"></a> `test_gemm_varlen_m_bias`。测试把 `'n'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L147)

<a id="rule-f95452d965d1c"></a> `test_gemm_varlen_m_concat`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L716)

<a id="rule-c6fc27cea00fb"></a> `test_gemm_varlen_m_concat`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L715)

<a id="rule-e464f7f84cfaa"></a> `test_gemm_varlen_m_concat`。测试把 `'has_bias'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L717)

<a id="rule-f56c56094b965"></a> `test_gemm_varlen_m_concat`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L718)

<a id="rule-b61497fa7d788"></a> `test_gemm_varlen_m_concat`。测试把 `'k'` 轮换为 `[736]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L720)

<a id="rule-1aa52db68c03d"></a> `test_gemm_varlen_m_concat`。测试把 `'n'` 轮换为 `[1504]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L719)

<a id="rule-b33c91854518b"></a> `test_gemm_varlen_m_concat`。测试把 `'num_groups'` 轮换为 `[3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L721)

<a id="rule-bfa439a1364b4"></a> `test_gemm_varlen_m_concat`。测试把 `'pre_allocate_out'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L714)

<a id="rule-1f97f0faec944"></a> `test_gemm_varlen_m_empty`。测试把 `'zero_dim'` 轮换为 `['total_m', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L854)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
