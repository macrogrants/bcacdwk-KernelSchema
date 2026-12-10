# PORTABLE · 算法实参和分发对象（6）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-9f6618d76c67836"></a> `colvec_reduce_accumulate`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `val, (rScale_mn[m, 2 * n], rScale_mn[m, 2 * n + 1]), row_sum`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L755)

<a id="operand-9c69c93343b0a47"></a> `colvec_reduce_accumulate`。对两个 FP32 lane 分别加法。实参 `val, row_sum`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L759)

<a id="operand-289dfa95455ff5f"></a> `compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L136)

<a id="operand-802c2eafb39d633"></a> `compile_blockscaled_gemm_tvm_ffi`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L636)

<a id="operand-66356fcccfbf0ef"></a> `compile_gemm_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_tvm_ffi_utils.py#L215)

<a id="operand-9fcb55b65ae7a63"></a> `debug_smem_usage`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'dyn_smem_bytes=%d', dyn`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L61)

<a id="operand-f029f834f9d820b"></a> `debug_smem_usage`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'capacity_bytes=%d', smem_capacity_bytes`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L62)

<a id="operand-061432929037d95"></a> `debug_smem_usage`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'available_bytes=%d', available`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L63)

<a id="operand-110866bfaaadbf0"></a> `debug_smem_usage`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'threads=%d', bdx * bdy * bdz`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L64)

<a id="operand-ff22976dbde3161"></a> `debug_smem_usage`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'warps=%d', num_warps`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L65)

<a id="operand-5a4489df71aa226"></a> `debug_smem_usage`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'grid=%dx%dx%d=%d', gdx, gdy, gdz, grid_total`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L66)

<a id="operand-e24eadbfcf59ebd"></a> `dgeglu`。对两个 FP32 lane 分别乘法。实参 `dgelu_x_dout, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L748)

<a id="operand-d08929bb95183a3"></a> `dgeglu`。对两个 FP32 lane 分别乘法。实参 `gelu_x, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L749)

<a id="operand-1a76320db6f5503"></a> `dgeglu`。对两个 FP32 lane 分别乘法。实参 `gelu_x, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L750)

<a id="operand-7526309c58e69a9"></a> `dgelu_tanh_approx`。对两个 FP32 lane 分别乘法。实参 `x, x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L211)

<a id="operand-d0959c306244fd0"></a> `dgelu_tanh_approx`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `x_sq, (sqrt_2_over_pi_coeff, sqrt_2_over_pi_coeff), (sqrt_2_over_pi, sqrt_2_over_pi)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L212)

<a id="operand-ba3309a9c6dbb7c"></a> `dgelu_tanh_approx`。对两个 FP32 lane 分别乘法。实参 `x, x_sq_scaled`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L215)

<a id="operand-b44f15a6afc946e"></a> `dgelu_tanh_approx`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `tanh_z, (0.5, 0.5), (0.5, 0.5)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L217)

<a id="operand-bd1f2b9f70eb40e"></a> `dgelu_tanh_approx`。对两个 FP32 lane 分别乘法。实参 `x, half_tanh_z_plus_one`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L218)

<a id="operand-ab5ed3352a6c8e1"></a> `dgelu_tanh_approx`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `tanh_z, (-tanh_z[0], -tanh_z[1]), (1.0, 1.0)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L222)

<a id="operand-4bd857a5fe3dded"></a> `dgelu_tanh_approx`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `x_sq, (sqrt_2_over_pi_coeff_3, sqrt_2_over_pi_coeff_3), (sqrt_2_over_pi, sqrt_2_over_pi)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L224)

<a id="operand-b409e9cdd5dcfd9"></a> `dgelu_tanh_approx`。对两个 FP32 lane 分别乘法。实参 `sech2_z, dz_dx`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L228)

<a id="operand-344cf26f7a7354b"></a> `dgelu_tanh_approx`。对两个 FP32 lane 分别乘法。实参 `x, sech2_dz_dx`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L229)

<a id="operand-cd70a602eaf546d"></a> `dgelu_tanh_approx`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `x_sech2_dz_dx, (0.5, 0.5), half_tanh_z_plus_one`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L230)

<a id="operand-f0bbc9c9fe85720"></a> `dgelu_tanh_approx`。对两个 FP32 lane 分别乘法。实参 `dout, dgelu`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L232)

<a id="operand-cb3cd2598dbfa36"></a> `dglu`。对两个 FP32 lane 分别乘法。实参 `sigmoid_x, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L659)

<a id="operand-ce46cbca787dc77"></a> `dglu`。对两个 FP32 lane 分别乘法。实参 `sigmoid_x, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L660)

<a id="operand-46bc71b915fd783"></a> `dglu`。对两个 FP32 lane 分别乘法。实参 `y_minus_glu_out, sigmoid_x_dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L663)

<a id="operand-fc863b21196ec48"></a> `dreglu`。对两个 FP32 lane 分别乘法。实参 `dout, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L705)

<a id="operand-241d4c4da39c9c8"></a> `dreglu`。对两个 FP32 lane 分别乘法。实参 `dout, relu_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L707)

<a id="operand-3df4c9117ed1577"></a> `dreglu`。对两个 FP32 lane 分别乘法。实参 `relu_x, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L708)

<a id="operand-f240f27aa4275bd"></a> `drelu_sq`。对两个 FP32 lane 分别乘法。实参 `relu_x, x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L139)

<a id="operand-624e932c3877c7f"></a> `drelu_sq`。对两个 FP32 lane 分别乘法。实参 `(2.0, 2.0), cute.arch.mul_packed_f32x2(dout, relu_x)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L140)

<a id="operand-10c7926ddb9fea7"></a> `dsilu`。对两个 FP32 lane 分别乘法。实参 `x, sigmoid_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L323)

<a id="operand-44e9a207ecf9490"></a> `dsilu`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `sigmoid_x, (-silu_x[0], -silu_x[1]), sigmoid_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L324)

<a id="operand-4b9e9d353ba963e"></a> `dsilu`。对两个 FP32 lane 分别加法。实参 `sigmoid_x_minus_silu_x_sigmoid_x, silu_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L327)

<a id="operand-e3bf8b0b9f8bf17"></a> `dsilu`。对两个 FP32 lane 分别乘法。实参 `sigmoid_x_minus_silu_x_sigmoid_x_plus_silu_x, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L330)

<a id="operand-a917d35deb169b4"></a> `dsilu_tanh`。对两个 FP32 lane 分别乘法。实参 `(0.5, 0.5), x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L362)

<a id="operand-91adf3cd3682f57"></a> `dsilu_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `tanh_x_half, (0.5, 0.5), (0.5, 0.5)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L364)

<a id="operand-048d06c3b27eb0d"></a> `dsilu_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `x_half, tanh_x_half, x_half`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L365)

<a id="operand-82fe48a023eac80"></a> `dsilu_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `tanh_x, (0.5, 0.5), (0.5, 0.5)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L368)

<a id="operand-6c8429dd83b2535"></a> `dsilu_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `x, tanh_x, x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L369)

<a id="operand-c1fd98c5ea41cdf"></a> `dsilu_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `sigmoid_x, (-silu_x[0], -silu_x[1]), sigmoid_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L370)

<a id="operand-0460e56bb4dcb50"></a> `dsilu_tanh`。对两个 FP32 lane 分别加法。实参 `sigmoid_x_minus_silu_x_sigmoid_x, silu_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L373)

<a id="operand-1bd131da6ed8b74"></a> `dsilu_tanh`。对两个 FP32 lane 分别乘法。实参 `sigmoid_x_minus_silu_x_sigmoid_x_plus_silu_x, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L376)

<a id="operand-f17fee85e401493"></a> `dsoftplus_from_output`。计算自然指数。实参 `-out, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L270)

<a id="operand-0d092b503d2e6ee"></a> `dswiglu`。对两个 FP32 lane 分别乘法。实参 `x, sigmoid_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L437)

<a id="operand-740a7f120377c82"></a> `dswiglu`。对两个 FP32 lane 分别乘法。实参 `silu_x, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L438)

<a id="operand-5f55c29a986bcf1"></a> `dswiglu`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `sigmoid_x, (-silu_x[0], -silu_x[1]), sigmoid_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L440)

<a id="operand-58f233333853605"></a> `dswiglu`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `sigmoid_x_minus_silu_x_sigmoid_x, dout, silu_x_dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L443)

<a id="operand-70f483f35f2cabe"></a> `dswiglu`。对两个 FP32 lane 分别乘法。实参 `d_silu_x_dout, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L446)

<a id="operand-c1ef0044ee8a77f"></a> `dswiglu`。对两个 FP32 lane 分别乘法。实参 `silu_x, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L448)

<a id="operand-f194ae506f88de3"></a> `dswiglu_oai`。对两个 FP32 lane 分别乘法。实参 `(alpha, alpha), x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L565)

<a id="operand-2b57299b2582fa1"></a> `dswiglu_oai`。对两个 FP32 lane 分别乘法。实参 `x, sigmoid_alpha_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L567)

<a id="operand-ed5ced57a73374f"></a> `dswiglu_oai`。对两个 FP32 lane 分别乘法。实参 `silu_x, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L568)

<a id="operand-6ce5b9c4acc3999"></a> `dswiglu_oai`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `silu_x, (-sigmoid_alpha_x[0], -sigmoid_alpha_x[1]), silu_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L569)

<a id="operand-ea8eacf7edccd82"></a> `dswiglu_oai`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(alpha, alpha), silu_x_minus_product, sigmoid_alpha_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L572)

<a id="operand-1ccfb9177a9c1e9"></a> `dswiglu_oai`。对两个 FP32 lane 分别乘法。实参 `sigmoid_plus_alpha_diff, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L575)

<a id="operand-48fb23ffe10ba2a"></a> `dswiglu_oai`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `d_silu_x_dout, y, d_silu_x_dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L576)

<a id="operand-666ade2c0a25707"></a> `dswiglu_oai`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `silu_x, y, silu_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L578)

<a id="operand-f80d6343df2859f"></a> `dswiglu_oai_tanh`。对两个 FP32 lane 分别乘法。实参 `(0.5 * alpha, 0.5 * alpha), x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L602)

<a id="operand-1c287ef520d175a"></a> `dswiglu_oai_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `tanh_alpha_x_half, (0.5, 0.5), (0.5, 0.5)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L604)

<a id="operand-910db60dc55c971"></a> `dswiglu_oai_tanh`。对两个 FP32 lane 分别乘法。实参 `x, sigmoid_alpha_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L605)

<a id="operand-3c4d9735082d8bf"></a> `dswiglu_oai_tanh`。对两个 FP32 lane 分别乘法。实参 `silu_x, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L606)

<a id="operand-7a1cd76b71e5cd9"></a> `dswiglu_oai_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `silu_x, (-sigmoid_alpha_x[0], -sigmoid_alpha_x[1]), silu_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L607)

<a id="operand-ad904e6bca4a529"></a> `dswiglu_oai_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(alpha, alpha), silu_x_minus_product, sigmoid_alpha_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L610)

<a id="operand-a06d89da3753a25"></a> `dswiglu_oai_tanh`。对两个 FP32 lane 分别乘法。实参 `sigmoid_plus_alpha_diff, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L613)

<a id="operand-87138f4c81a4106"></a> `dswiglu_oai_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `d_silu_x_dout, y, d_silu_x_dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L614)

<a id="operand-d69c09857d8fd55"></a> `dswiglu_oai_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `silu_x, y, silu_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L616)

<a id="operand-28034335c746931"></a> `dswiglu_tanh`。对两个 FP32 lane 分别乘法。实参 `x, sigmoid_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L483)

<a id="operand-84b40716047c2ec"></a> `dswiglu_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `tanh_x, (0.5, 0.5), (0.5, 0.5)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L486)

<a id="operand-0f7a3b847c888c3"></a> `dswiglu_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `x, tanh_x, x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L487)

<a id="operand-90409528231dcee"></a> `dswiglu_tanh`。对两个 FP32 lane 分别乘法。实参 `silu_x, dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L488)

<a id="operand-d2b381266405946"></a> `dswiglu_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `sigmoid_x, (-silu_x[0], -silu_x[1]), sigmoid_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L490)

<a id="operand-bbe6fcfd03f60c8"></a> `dswiglu_tanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `sigmoid_x_minus_silu_x_sigmoid_x, dout, silu_x_dout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L493)

<a id="operand-8589c40e3ed3c96"></a> `dswiglu_tanh`。对两个 FP32 lane 分别乘法。实参 `d_silu_x_dout, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L496)

<a id="operand-fcf63dc0fccb031"></a> `dswiglu_tanh`。对两个 FP32 lane 分别乘法。实参 `silu_x, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L498)

<a id="operand-5a82c783caaa7c3"></a> `dtanh`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `tanh_x, (-tanh_x[0], -tanh_x[1]), (1.0, 1.0)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L46)

<a id="operand-d8d3c930190c965"></a> `dtanh`。对两个 FP32 lane 分别乘法。实参 `dout, sech2_x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L47)

<a id="operand-ccbd33dde88e002"></a> `elem_pointer`。按对应 layout 将逻辑坐标映成线性偏移。实参 `coord, x.layout, loc=loc, ip=ip`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L401)

<a id="operand-10df775e45afc79"></a> `elem_pointer`。按对应 layout 将逻辑坐标映成线性偏移。实参 `coord, x.layout, loc=loc, ip=ip`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L482)

<a id="operand-3ac92cd864755c8"></a> `elem_pointer`。按对应 layout 将逻辑坐标映成线性偏移。实参 `coord, x.layout, loc=loc, ip=ip`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L125)

<a id="operand-d61705743a58311"></a> `elem_pointer`。按对应 layout 将逻辑坐标映成线性偏移。实参 `coord, x.layout, loc=loc, ip=ip`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L16)

<a id="operand-9a4d8c0f590f63f"></a> `elem_pointer`。按对应 layout 将逻辑坐标映成线性偏移。实参 `coord, x.layout, loc=loc, ip=ip`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L365)

<a id="operand-9f72a122d718858"></a> `epilog_smem_copy_atom`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L591)

<a id="operand-a062eed66ad77e4"></a> `evaluate_polynomial_2`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `out, (x, y), (poly[i], poly[i])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L616)

<a id="operand-0a8a04bfa50092d"></a> `evaluate_polynomial_2`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `out, (x, y), (poly[i], poly[i])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L697)

<a id="operand-7ff28ce74ceb7fc"></a> `ex2_emulation`。按所选浮点规则取较大值。实参 `x, -127.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L668)

<a id="operand-32b3abd7125f065"></a> `ex2_emulation`。按所选浮点规则取较大值。实参 `x, -127.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L749)

<a id="operand-24bff87fd48511a"></a> `ex2_emulation_2`。按所选浮点规则取较大值。实参 `x, -127.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L686)

<a id="operand-8bb10ca77afaab5"></a> `ex2_emulation_2`。对两个 FP32 lane 分别加法。实参 `xy_clamped, (fp32_round_int, fp32_round_int), rnd='rm'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L688)

<a id="operand-070b08a22cf5ee5"></a> `ex2_emulation_2`。按所选浮点规则取较大值。实参 `x, -127.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L767)

<a id="operand-e909002ecaf4551"></a> `ex2_emulation_2`。对两个 FP32 lane 分别加法。实参 `xy_clamped, (fp32_round_int, fp32_round_int), rnd='rm'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L769)

<a id="operand-de82b6fda9ae324"></a> `exchange`。组合外/内布局及偏移形成新的坐标映射。实参 `swizzle, 0, smem_store_base`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L581)

<a id="operand-179019df5928a95"></a> `exchange`。组合外/内布局及偏移形成新的坐标映射。实参 `swizzle, 0, smem_load_base`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L582)

<a id="operand-1acc8b23cfb9d06"></a> `exp2_scale`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(scores[i], scores[i + 1]), (scale_log2, scale_log2), (minus_max_scale, minus_max_scale)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax_math.py#L19)

<a id="operand-51a586375214ea0"></a> `exp2_scale`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `scores[i]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax_math.py#L24)

<a id="operand-f770f0017f34943"></a> `exp2_scale`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `scores[i + 1]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax_math.py#L25)

<a id="operand-8574d324120abde"></a> `fa_printf`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `fmt, *args`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/fa_logging.py#L97)

<a id="operand-e16c413f99023a7"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `(init_val, 0.0), (res[0], res[1])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L360)

<a id="operand-20ed5e922be2c22"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[0], (res[i + 0], res[i + 1])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L367)

<a id="operand-acc6a81d21b8bc3"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[1], (res[i + 2], res[i + 3])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L368)

<a id="operand-8849e6a7b3b4a4c"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[2], (res[i + 4], res[i + 5])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L369)

<a id="operand-16fb4665827e744"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[3], (res[i + 6], res[i + 7])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L370)

<a id="operand-8ca9371633f146c"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[0], local_sum[1]`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L371)

<a id="operand-49c0ee56416da20"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[2], local_sum[3]`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L372)

<a id="operand-d24a3d8cbb7b73f"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[0], local_sum[2]`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L373)

<a id="operand-0961065ab831fad"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `(init_val, 0.0), (res[0], res[1])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L441)

<a id="operand-7af407153958258"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[0], (res[i + 0], res[i + 1])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L448)

<a id="operand-956edf1c06dbe17"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[1], (res[i + 2], res[i + 3])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L449)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-48e870b2a)
