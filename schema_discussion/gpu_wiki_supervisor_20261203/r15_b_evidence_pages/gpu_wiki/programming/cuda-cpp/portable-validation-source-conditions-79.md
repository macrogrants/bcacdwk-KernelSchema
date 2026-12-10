# PORTABLE · 输入与测试条件（79）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-778ca488739ab"></a> `test_gemm_add_varlen_k`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L262)

<a id="rule-68da4c6c5cab8"></a> `test_gemm_add_varlen_k`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L271)

<a id="rule-67c23add4a8c5"></a> `test_gemm_add_varlen_k`。测试把 `'m'` 轮换为 `[2048, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L273)

<a id="rule-4f771c4d38b94"></a> `test_gemm_add_varlen_k`。测试把 `'n'` 轮换为 `[1024, 1504]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L272)

<a id="rule-591bd5d8c724d"></a> `test_gemm_add_varlen_k`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L274)

<a id="rule-4a1c7bd45ed77"></a> `test_gemm_add_varlen_k_empty`。测试把 `'zero_dim'` 轮换为 `['total_k', 'M', 'N']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L505)

<a id="rule-ccaa0baf880cf"></a> `test_gemm_add_varlen_m`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L239)

<a id="rule-ba0e472e655b5"></a> `test_gemm_add_varlen_m`。测试把 `'alpha'` 轮换为 `[1.0, 1.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L236)

<a id="rule-85fb50670203b"></a> `test_gemm_add_varlen_m`。测试把 `'alpha_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L234)

<a id="rule-f02464253b1c8"></a> `test_gemm_add_varlen_m`。测试把 `'beta'` 轮换为 `[0.5, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L235)

<a id="rule-9ecb0a887516b"></a> `test_gemm_add_varlen_m`。测试把 `'beta_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L233)

<a id="rule-8b373acb24f40"></a> `test_gemm_add_varlen_m`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L237)

<a id="rule-01f1cb0a96a30"></a> `test_gemm_add_varlen_m`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L231)

<a id="rule-b946505d451c6"></a> `test_gemm_add_varlen_m`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L240)

<a id="rule-89775311a3076"></a> `test_gemm_add_varlen_m`。测试把 `'k'` 轮换为 `[736, 1024, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L242)

<a id="rule-9bdbca4826313"></a> `test_gemm_add_varlen_m`。测试把 `'n'` 轮换为 `[1504, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L241)

<a id="rule-b0df01ef86ba5"></a> `test_gemm_add_varlen_m`。测试把 `'num_groups'` 轮换为 `[3, 5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L243)

<a id="rule-0a5da3309e1b0"></a> `test_gemm_add_varlen_m_empty`。测试把 `'zero_dim'` 轮换为 `['total_m', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L872)

<a id="rule-9b35c19544b42"></a> `test_gemm_bf16xfp32_sm90`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_gemm_bf16xfp32.py#L13)

<a id="rule-7e6dc364a0cfb"></a> `test_gemm_bf16xfp32_sm90`。测试把 `'k'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_gemm_bf16xfp32.py#L19)

<a id="rule-cc6ef1e99e22d"></a> `test_gemm_bf16xfp32_sm90`。测试把 `'m'` 轮换为 `[1, 6, 16, 32, 48, 64, 96, 144, 208, 304, 416, 624, 832, 1024, 2048, 4096, 12303, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_gemm_bf16xfp32.py#L14)

<a id="rule-df4ef5a504185"></a> `test_gemm_bf16xfp32_sm90`。测试把 `'n'` 轮换为 `[192, 512, 1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_gemm_bf16xfp32.py#L18)

<a id="rule-7b1624336ab57"></a> `test_gemm_bf16xfp32_sm90`。测试把 `'use_fp32_output'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_gemm_bf16xfp32.py#L20)

<a id="rule-3db29a1f20cb4"></a> `test_gemm_bf16xfp32_sm90`。测试把 `'use_split_flag'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_gemm_bf16xfp32.py#L21)

<a id="rule-afb74018da3b6"></a> `test_gemm_bias`。测试把 `'k'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L63)

<a id="rule-adbb9e691a08e"></a> `test_gemm_bias`。测试把 `'m'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L64)

<a id="rule-7fec3a44ab19b"></a> `test_gemm_bias`。测试把 `'n'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L62)

<a id="rule-e74eecd807750"></a> `test_gemm_concat_layout`。测试把 `'A_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L113)

<a id="rule-d583a0530d29e"></a> `test_gemm_concat_layout`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L112)

<a id="rule-4627d397f2312"></a> `test_gemm_concat_layout`。测试把 `'batched'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L114)

<a id="rule-5b05dfd9d4045"></a> `test_gemm_concat_layout`。测试把 `'bias_dtype'` 轮换为 `[None, torch.float32, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L115)

<a id="rule-c01fb69d7813d"></a> `test_gemm_concat_layout`。测试把 `'concat_tensor'` 轮换为 `['A', 'B', 'out']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L116)

<a id="rule-c0f09e29db829"></a> `test_gemm_concat_layout`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L117)

<a id="rule-5c7f6ffcb3a08"></a> `test_gemm_concat_layout`。测试把 `'k'` 轮换为 `[736, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L119)

<a id="rule-1d35ae4d9b002"></a> `test_gemm_concat_layout`。测试把 `'m'` 轮换为 `[960]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L120)

<a id="rule-e7bb5f2d0f5e0"></a> `test_gemm_concat_layout`。测试把 `'n'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L118)

<a id="rule-7066c31eaf65f"></a> `test_gemm_concat_layout`。测试把 `'out_major'` 轮换为 `['m', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L111)

<a id="rule-ecf3b6464f8eb"></a> `test_gemm_concat_layout`。测试把 `'swap_ab'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L110)

<a id="rule-e4a14c6fbccfc"></a> `test_gemm_dact`。测试把 `'activation'` 轮换为 `['relu', 'relu_sq', 'gelu_tanh_approx', 'tanh']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L195)

<a id="rule-0f1753fb6eab2"></a> `test_gemm_dact`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L196)

<a id="rule-139c16feb9b99"></a> `test_gemm_dact`。测试把 `'k'` 轮换为 `[736, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L197)

<a id="rule-7db20078f6341"></a> `test_gemm_dact`。测试把 `'n'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L198)

<a id="rule-7b1d926bdf6a4"></a> `test_gemm_dact_empty`。测试把 `'activation'` 轮换为 `['relu', 'swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1126)

<a id="rule-9afd1d05b310a"></a> `test_gemm_dact_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1125)

<a id="rule-2e1c12085cbef"></a> `test_gemm_dact_varlen_m`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L466)

<a id="rule-4c51edcd5f291"></a> `test_gemm_dact_varlen_m`。测试把 `'activation'` 轮换为 `[None, 'relu', 'gelu_tanh_approx']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L463)

<a id="rule-4579540502d94"></a> `test_gemm_dact_varlen_m`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L464)

<a id="rule-25c4a827c624d"></a> `test_gemm_dact_varlen_m`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L461)

<a id="rule-37c5a777765a7"></a> `test_gemm_dact_varlen_m`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L467)

<a id="rule-c0aecb75d8d30"></a> `test_gemm_dact_varlen_m`。测试把 `'k'` 轮换为 `[512, 768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L469)

<a id="rule-1b85cf04e5a7e"></a> `test_gemm_dact_varlen_m`。测试把 `'n'` 轮换为 `[1024, 1504]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L468)

<a id="rule-b5840de97ab1e"></a> `test_gemm_dact_varlen_m`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L470)

<a id="rule-4bd65207ac6fb"></a> `test_gemm_dact_varlen_m_empty`。测试把 `'zero_dim'` 轮换为 `['total_m', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L908)

<a id="rule-c514bcfd67803"></a> `test_gemm_dgated`。测试把 `'activation'` 轮换为 `['swiglu', 'swiglu_oai', 'swiglu_oai-tanh', 'reglu', 'geglu', 'glu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L491)

<a id="rule-04ceccd4a2305"></a> `test_gemm_dgated`。测试把 `'colvec_reduce'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L496)

<a id="rule-107e29aa69417"></a> `test_gemm_dgated`。测试把 `'has_colvec_scale'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L498)

<a id="rule-29c304bffe082"></a> `test_gemm_dgated`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L495)

<a id="rule-1e3377286db08"></a> `test_gemm_dgated`。测试把 `'k'` 轮换为 `[736, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L500)

<a id="rule-b004f0a988404"></a> `test_gemm_dgated`。测试把 `'n'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L501)

<a id="rule-7eff192c5c3fb"></a> `test_gemm_dgated_varlen_m`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L612)

<a id="rule-43e2524fd3bc2"></a> `test_gemm_dgated_varlen_m`。测试把 `'activation'` 轮换为 `['swiglu', 'geglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L609)

<a id="rule-e4e22c3be349b"></a> `test_gemm_dgated_varlen_m`。测试把 `'colvec_reduce'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L615)

<a id="rule-7b546754b6060"></a> `test_gemm_dgated_varlen_m`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L610)

<a id="rule-79261d027308f"></a> `test_gemm_dgated_varlen_m`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L607)

<a id="rule-bf61a43ebbe11"></a> `test_gemm_dgated_varlen_m`。测试把 `'has_colvec_scale'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L616)

<a id="rule-fe0d7c8274ee0"></a> `test_gemm_dgated_varlen_m`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L614)

<a id="rule-d008f6f2a6e96"></a> `test_gemm_dgated_varlen_m`。测试把 `'k'` 轮换为 `[512, 768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L619)

<a id="rule-094546d301904"></a> `test_gemm_dgated_varlen_m`。测试把 `'n'` 轮换为 `[1024, 1504]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L618)

<a id="rule-44b53c5f95d11"></a> `test_gemm_dgated_varlen_m`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L622)

<a id="rule-7e24374bc7461"></a> `test_gemm_dgated_varlen_m`。测试把 `'pre_allocate_out'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L606)

<a id="rule-8f7ed3821597e"></a> `test_gemm_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1047)

<a id="rule-fc6fb2b064aaf"></a> `test_gemm_fp8_nt_groupwise_cutile_out_dtypes`。测试把 `'k'` 轮换为 `[256, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L370)

<a id="rule-7d7ff3410fd9c"></a> `test_gemm_fp8_nt_groupwise_cutile_out_dtypes`。测试把 `'m'` 轮换为 `[128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L368)

<a id="rule-9026f301ac2fd"></a> `test_gemm_fp8_nt_groupwise_cutile_out_dtypes`。测试把 `'n'` 轮换为 `[256, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L369)

<a id="rule-be8fa02d9e4e8"></a> `test_gemm_fp8_nt_groupwise_cutile_out_dtypes`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L371)

<a id="rule-7b7f7f654cf77"></a> `test_gemm_gated`。测试把 `'activation'` 轮换为 `['swiglu', 'swiglu_oai', 'swiglu_oai-tanh', 'reglu', 'geglu', 'glu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L372)

<a id="rule-c066aadb7f3f5"></a> `test_gemm_gated`。测试把 `'bias_dtype'` 轮换为 `[None, torch.float32, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L376)

<a id="rule-37083c4f1d6b4"></a> `test_gemm_gated`。测试把 `'in_features'` 轮换为 `[736, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L378)

<a id="rule-c6764a4877c5a"></a> `test_gemm_gated`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L375)

<a id="rule-85fb3beb0d915"></a> `test_gemm_gated`。测试把 `'is_concat_layout_B'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L379)

<a id="rule-8bd2eab89a310"></a> `test_gemm_gated`。测试把 `'out_features'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L377)

<a id="rule-6cb088daec3d0"></a> `test_gemm_gated`。测试把 `'store_preact'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L371)

<a id="rule-0a4f0a38b61bc"></a> `test_gemm_gated_pingpong_configs`。测试把 `'pingpong'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L442)

<a id="rule-ca4b68270c622"></a> `test_gemm_gated_varlen_m`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L530)

<a id="rule-98ac93800d803"></a> `test_gemm_gated_varlen_m`。测试把 `'activation'` 轮换为 `['swiglu', 'geglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L528)

<a id="rule-7fdef923dac57"></a> `test_gemm_gated_varlen_m`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L529)

<a id="rule-b6cab4577f15f"></a> `test_gemm_gated_varlen_m`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L527)

<a id="rule-80dc122afadeb"></a> `test_gemm_gated_varlen_m`。测试把 `'has_bias'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L532)

<a id="rule-5bb276aa59d99"></a> `test_gemm_gated_varlen_m`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L531)

<a id="rule-e6a7498d4c5b9"></a> `test_gemm_gated_varlen_m`。测试把 `'k'` 轮换为 `[512, 768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L534)

<a id="rule-518847a13f199"></a> `test_gemm_gated_varlen_m`。测试把 `'n'` 轮换为 `[1024, 1504]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L533)

<a id="rule-49a7a53ea43f8"></a> `test_gemm_gated_varlen_m`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L535)

<a id="rule-0078ed1213674"></a> `test_gemm_gated_varlen_m`。测试把 `'pre_allocate_out'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L526)

<a id="rule-3e55b77d375e8"></a> `test_gemm_gated_varlen_m_concat`。测试把 `'activation'` 轮换为 `['swiglu', 'geglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L767)

<a id="rule-3726d144b8c67"></a> `test_gemm_gated_varlen_m_concat`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L768)

<a id="rule-9587b14afe945"></a> `test_gemm_gated_varlen_m_concat`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L766)

<a id="rule-828fe56fcb66b"></a> `test_gemm_gated_varlen_m_concat`。测试把 `'has_bias'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L769)

<a id="rule-b51af3ad0a339"></a> `test_gemm_gated_varlen_m_concat`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L770)

<a id="rule-898e449b4f9da"></a> `test_gemm_gated_varlen_m_concat`。测试把 `'k'` 轮换为 `[736]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L772)

<a id="rule-62bc408dd8de8"></a> `test_gemm_gated_varlen_m_concat`。测试把 `'n'` 轮换为 `[1504]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L771)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
