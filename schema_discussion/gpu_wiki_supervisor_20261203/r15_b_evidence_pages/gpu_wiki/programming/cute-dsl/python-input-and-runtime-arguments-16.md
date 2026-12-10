# Python 调用 · 流水、张量和测试实参（16）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-811d2aa91e7823"></a> `score_mod_stress_conditional_mask`。对每个谓词元素从两组候选数据中选择。本处传入 `both_conditions`，`tSrS_ssa + bias_val`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L368)

<a id="python-9d9d38a5291738"></a> `score_mod_stress_conditional_mask`。对每个谓词元素从两组候选数据中选择。本处传入 `both_conditions`，`tSrS_ssa + bias_val`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L368)

<a id="python-949486e4efeb88"></a> `score_mod_stress_conditional_mask`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(global_diff)`，`global_diff.shape`，`global_diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L363)

<a id="python-ff5bc6837b499b"></a> `score_mod_stress_conditional_mask`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(global_diff)`，`global_diff.shape`，`global_diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L363)

<a id="python-a0d23bb1f282bf"></a> `score_mod_stress_multi_buffer`。对每个谓词元素从两组候选数据中选择。本处传入 `operator.gt(rel_idx_clamped, cute.full_like(rel_idx_clamped, 1024))`，`cute.full_like(rel_idx_clamped, 1024)`，`rel_idx_clamped`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L416)

<a id="python-b9524c29c4cd2e"></a> `score_mod_stress_multi_buffer`。对每个谓词元素从两组候选数据中选择。本处传入 `operator.gt(rel_idx_clamped, cute.full_like(rel_idx_clamped, 1024))`，`cute.full_like(rel_idx_clamped, 1024)`，`rel_idx_clamped`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L416)

<a id="python-69fa0fdff84c69"></a> `score_mod_stress_multi_buffer`。对每个谓词元素从两组候选数据中选择。本处传入 `operator.lt(rel_idx, cute.full_like(rel_idx, 0))`，`cute.full_like(rel_idx, 0)`，`rel_idx`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L413)

<a id="python-6da2c0e283a48f"></a> `score_mod_stress_multi_buffer`。对每个谓词元素从两组候选数据中选择。本处传入 `operator.lt(rel_idx, cute.full_like(rel_idx, 0))`，`cute.full_like(rel_idx, 0)`，`rel_idx`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L413)

<a id="python-ae4c4465affd64"></a> `sgemm_host`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L209)

<a id="python-9eb7a713f7d309"></a> `sgemm_host`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L218)

<a id="python-c32a21f52f9739"></a> `shuffle_sync`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `val`，`cutlass.Int32`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L461)

<a id="python-2089795bf384ef"></a> `shuffle_sync`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `val`，`cutlass.Int32`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L542)

<a id="python-d7f66a0a68fe0b"></a> `shuffle_sync`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `val`，`cutlass.Int32`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L420)

<a id="python-d3f7a6025ee1a0"></a> `sm100_4x4x1_kernel_builder.kernel`。构造具名矩阵运算的基础 atom。本处传入 `tiled_mma.op`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L413)

<a id="python-742dc79a212e6d"></a> `smem_desc_base_from_tensor`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`sA.element_type.width`，`sA.layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L293)

<a id="python-2453ec730926e5"></a> `smem_desc_base_from_tensor`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`sA.element_type.width`，`sA.layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L293)

<a id="python-f93965ccce603f"></a> `softplus`。取以 2 为底的对数。本处传入 `x_exp_p1[0]`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L252)

<a id="python-ce4dde448e6862"></a> `softplus`。取以 2 为底的对数。本处传入 `x_exp_p1[1]`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L253)

<a id="python-93d2436a060669"></a> `softplus`。取自然对数。本处传入 `Float32(cute.math.exp(x, fastmath=True)) + 1.0`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L242)

<a id="python-f9db1a730d3030"></a> `sum_swap_shuffle`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L313)

<a id="python-f04afaa703ad3d"></a> `tiled_copy_1d`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L85)

<a id="python-d3be77df12e742"></a> `tiled_copy_1d`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L241)

<a id="python-cc19c778b05c56"></a> `tiled_copy_2d`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L97)

<a id="python-93238d73132b0a"></a> `tiled_copy_2d`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L256)

<a id="python-72fb08f5f2b487"></a> `warp_prefix_sum`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L528)

<a id="python-0de2d8fef9e3ee"></a> `warp_prefix_sum`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L179)

<a id="python-01dfb4843bb69a"></a> `warp_prefix_sum`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L609)

<a id="python-931cc6834d90eb"></a> `warp_prefix_sum`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L511)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
