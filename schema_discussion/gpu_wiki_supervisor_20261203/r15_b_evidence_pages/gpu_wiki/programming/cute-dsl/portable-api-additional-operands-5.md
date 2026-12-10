# PORTABLE · 算法实参和分发对象（5）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-318aa5f935300c7"></a> `SoftmaxRole.run`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L702)

<a id="operand-8579ab95d62ecfd"></a> `SoftmaxRole.softmax_epilog`。对两个 FP32 lane 分别乘法。实参 `(tTMrO[j], tTMrO[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L438)

<a id="operand-e71b72a93a86eaf"></a> `SoftmaxRole.softmax_epilog`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L447)

<a id="operand-d3cb4b6e28fa6a4"></a> `SoftmaxRole.step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L253)

<a id="operand-603481ff18b1863"></a> `SoftmaxRole.step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L304)

<a id="operand-ee8d71404387d7b"></a> `SoftmaxRole.step`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_scale_`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L313)

<a id="operand-f9f8aac09e92917"></a> `SoftmaxRole.step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_0, (tTMEM_LOADrS_frg_r[j, 0], tTMEM_LOADrS_frg_r[j + 1, 0])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L332)

<a id="operand-ac8db06cc441c2f"></a> `SoftmaxRole.step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_1, (tTMEM_LOADrS_frg_r[j, 1], tTMEM_LOADrS_frg_r[j + 1, 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L336)

<a id="operand-9387e6270abc836"></a> `SoftmaxRole.step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_2, (tTMEM_LOADrS_frg_r[j, 2], tTMEM_LOADrS_frg_r[j + 1, 2])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L340)

<a id="operand-fb1de6381170ffb"></a> `SoftmaxRole.step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_3, (tTMEM_LOADrS_frg_r[j, 3], tTMEM_LOADrS_frg_r[j + 1, 3])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L344)

<a id="operand-7d23184fd71407f"></a> `SoftmaxRole.step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_0, local_row_sum_1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L349)

<a id="operand-b471d49bd54b601"></a> `SoftmaxRole.step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_2, local_row_sum_3`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L352)

<a id="operand-44a3bf5700feb20"></a> `SoftmaxRole.step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_0, local_row_sum_2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L355)

<a id="operand-e43553875958748"></a> `SoftmaxSm100.apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L370)

<a id="operand-9092dd029379834"></a> `SoftmaxSm100.apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k + 1, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L371)

<a id="operand-82e0a6f3a4e2a3f"></a> `SoftmaxSm100.apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L378)

<a id="operand-e65850ee471f174"></a> `SoftmaxSm100.apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k + 1, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L379)

<a id="operand-715407d3f8858fc"></a> `SoftmaxSm100.apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L260)

<a id="operand-1ba8f27253f74e8"></a> `SoftmaxSm100.apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k + 1, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L261)

<a id="operand-542590fb7b4396d"></a> `SoftmaxSm100.apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L268)

<a id="operand-870453b1c4f26a2"></a> `SoftmaxSm100.apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k + 1, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L269)

<a id="operand-a4f634bbdcb52cc"></a> `SoftmaxSm100.scale_apply_exp2_convert`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(acc_S_row[i], acc_S_row[i + 1]), (self.scale_log2, self.scale_log2), (minus_row_max_scaled, minus_row_max_scaled)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L401)

<a id="operand-4f1759766a1653d"></a> `SoftmaxSm100.scale_apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L435)

<a id="operand-d42911bb19f2cd0"></a> `SoftmaxSm100.scale_apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k + 1, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L436)

<a id="operand-4d5b6168c534364"></a> `SoftmaxSm100.scale_apply_exp2_convert`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(acc_S_row[i], acc_S_row[i + 1]), (self.scale_log2, self.scale_log2), (minus_row_max_scaled, minus_row_max_scaled)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L291)

<a id="operand-a4177ddac005486"></a> `SoftmaxSm100.scale_apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L325)

<a id="operand-c0ab102bd8f6ce8"></a> `SoftmaxSm100.scale_apply_exp2_convert`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row_frg[k + 1, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L326)

<a id="operand-a5ece7c334f69b9"></a> `SoftmaxSm100.scale_subtract_rowmax`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(acc_S_row[i], acc_S_row[i + 1]), (self.scale_log2, self.scale_log2), (bias, bias)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L341)

<a id="operand-4f98b7292f5a861"></a> `SoftmaxSm100.scale_subtract_rowmax`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(acc_S_row[i], acc_S_row[i + 1]), (self.scale_log2, self.scale_log2), (-row_max_scaled, -row_max_scaled)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L231)

<a id="operand-307474fbbdf3812"></a> `SoftmaxSm100.update_row_max`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_scale_, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L312)

<a id="operand-80365480e9e3b79"></a> `SoftmaxSm100.update_row_max`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_scale_, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L204)

<a id="operand-8b7fa56e9293dca"></a> `SoftmaxSm100.update_row_max_from_local`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_scale_`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L292)

<a id="operand-6f6f8ce7f6ea111"></a> `TileScheduler._fetch_next_work_idx`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `next_work_linear_idx, 0`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L429)

<a id="operand-a1eba5c94a9aab6"></a> `TileScheduler._fetch_next_work_idx`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L442)

<a id="operand-a94a5b225327bfe"></a> `TileScheduler._init_clc_mbarrier`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L179)

<a id="operand-243de989d7953ce"></a> `TileScheduler.get_current_work`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L373)

<a id="operand-9e4bf57f259999c"></a> `TmemAcc.num_cols`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `self._make_frag()`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L134)

<a id="operand-a655a7fe7746eda"></a> `TmemOperandA.num_cols`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `self.mma.tiled_mma.make_fragment_A(shape)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L184)

<a id="operand-df73eabbed7709b"></a> `TmemStruct.__init__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L261)

<a id="operand-bad60d49b0db0bf"></a> `TopK.compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L229)

<a id="operand-b232dac4d22cc81"></a> `TopK.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `topk_vals[i * vecsize_out + v], offset=0, mask_and_clamp=mask_and_clamp`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L148)

<a id="operand-6af5456a8b3360f"></a> `TopK.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `topk_vals[0], offset=0, mask_and_clamp=mask_and_clamp`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L177)

<a id="operand-2683a8acbd2402f"></a> `TopK.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `topk_vals_split.load() * log2_e - max_val * log2_e, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L179)

<a id="operand-eee59a08c1d3f49"></a> `TopK.kernel`。在选定 warp 参与范围内归约和。实参 `exp_x.reduce(cute.ReductionOp.ADD, init_val=0.0, reduction_profile=0), threads_in_group=threads_per_row`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L182)

<a id="operand-ada4a3a91eb563a"></a> `TopK.kernel`。计算近似倒数，精度须以实际误差对照。实参 `denom`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L186)

<a id="operand-f4e1d9dd307c75e"></a> `TopKBackward.compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L456)

<a id="operand-6993d95798c09c6"></a> `VarlenMTileScheduler._delinearize_work_idx`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_clusters_cumulative, cute.arch.WARP_SIZE - 1`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1107)

<a id="operand-974a13fb6006af8"></a> `VarlenMTileScheduler._delinearize_work_idx`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_clusters_cumulative, batch_idx_in_problems - 1`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1138)

<a id="operand-791886f8320eaca"></a> `VarlenMTileScheduler._delinearize_work_idx`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_clusters_m, batch_idx_in_problems`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1140)

<a id="operand-a64db66962fc887"></a> `VecReduce.begin_loop`。用给定值填充整个目标范围。实参 `0.0`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L866)

<a id="operand-dc0d89f2244c084"></a> `_compile_bwd_postprocess`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1276)

<a id="operand-367fff29132b18f"></a> `_compile_bwd_postprocess`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L924)

<a id="operand-a595ecf6afc9ea7"></a> `_compile_bwd_preprocess`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1209)

<a id="operand-f3bc080fdc4f50a"></a> `_compile_bwd_preprocess`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L878)

<a id="operand-8ae5096f8a56266"></a> `_compile_fwd_combine`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2918)

<a id="operand-7e78deab7545ea4"></a> `_compile_fwd_combine`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1881)

<a id="operand-71ea478d73bdc5c"></a> `_compile_mla_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L331)

<a id="operand-39f112c0ce9aceb"></a> `_compile_rms_final_reduce`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L133)

<a id="operand-8e8ff1cd20635b4"></a> `_compile_rmsnorm_bwd`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1247)

<a id="operand-bafc40aff458867"></a> `_compile_rmsnorm_fwd`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L455)

<a id="operand-47433002f3a300f"></a> `_compile_sparse_mla_dk`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2387)

<a id="operand-d494bdc903e9ab9"></a> `_compile_sparse_mla_dq_dqv`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2310)

<a id="operand-8a5951da4e1c351"></a> `_flash_attn_bwd`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1622)

<a id="operand-2622cab11474e4f"></a> `_flash_attn_bwd`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1247)

<a id="operand-4d690f97f6db29c"></a> `_flash_attn_bwd_sparse_mla`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2146)

<a id="operand-4cd19f6397eb08e"></a> `_flash_attn_fwd`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L520)

<a id="operand-7db540c9a468e49"></a> `_flash_attn_fwd`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L452)

<a id="operand-aba43305cdada84"></a> `_get_compiled_decode_kernel`。为编译或测试构造张量描述。实参 `in_dtype, (sym_batch, sym_seq_k, num_kv_heads, head_dim), stride=(cute.sym_int(), cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L231)

<a id="operand-e2b3aae4efe0c1f"></a> `_get_compiled_decode_kernel`。为编译或测试构造张量描述。实参 `in_dtype, (sym_batch, sym_seq_k, num_kv_heads, head_dim), stride=(cute.sym_int(), cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L237)

<a id="operand-869e4c5fe4e13cc"></a> `_get_compiled_decode_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L288)

<a id="operand-4ac6ec63fc692ee"></a> `_get_compiled_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L986)

<a id="operand-d23cd64404d21f6"></a> `_get_compiled_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L725)

<a id="operand-34ca012642e3f7f"></a> `_get_compiled_mla_kernel`。为编译或测试构造张量描述。实参 `cutlass_dtype, (sym_batch, sym_seq_q, sym_heads, sym_latent), stride=(cute.sym_int(), cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L208)

<a id="operand-e5deef9cb4c0f58"></a> `_get_compiled_mla_kernel`。为编译或测试构造张量描述。实参 `cutlass_dtype, (sym_batch, sym_seq_q, sym_heads, sym_rope), stride=(cute.sym_int(), cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L215)

<a id="operand-f9d8892f9ffbf0b"></a> `_get_compiled_mla_kernel`。为编译或测试构造张量描述。实参 `cutlass_dtype, (sym_kv_batch, sym_seq_kv, sym_latent), stride=(cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L224)

<a id="operand-607c532caf21672"></a> `_get_compiled_mla_kernel`。为编译或测试构造张量描述。实参 `cutlass_dtype, (sym_kv_batch, sym_seq_kv, sym_rope), stride=(cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L231)

<a id="operand-4497df12f99b202"></a> `_get_compiled_mla_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L284)

<a id="operand-54ed2cfc3f220c4"></a> `_get_compiled_paged_decode_kernel`。为编译或测试构造张量描述。实参 `in_dtype, (sym_virtual_pages, page_size, num_kv_heads, head_dim), stride=(cute.sym_int(), cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L383)

<a id="operand-b6e1949a78cc47f"></a> `_get_compiled_paged_decode_kernel`。为编译或测试构造张量描述。实参 `in_dtype, (sym_virtual_pages, page_size, num_kv_heads, head_dim), stride=(cute.sym_int(), cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L389)

<a id="operand-7be9fe15f6c831d"></a> `_get_compiled_paged_decode_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L447)

<a id="operand-6859a4f0f5ab331"></a> `_get_compiled_prefill_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L131)

<a id="operand-92fa90d8e7b793b"></a> `_get_cute_dsl_bf16_fp4_gemm`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L150)

<a id="operand-4f72599ad07813a"></a> `_get_max_tmem_alloc_cols`。查询该接口用于 TMEM 分配的最大列数。实参 `compute_capability`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L62)

<a id="operand-803129cb2b1e4b6"></a> `_get_max_tmem_alloc_cols`。查询该接口用于 TMEM 分配的最大列数。实参 `compute_capability`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L61)

<a id="operand-0c83526e344cb47"></a> `_make_fake_tensor_like`。为编译或测试构造张量描述。实参 `dtype, tensor.shape, stride=tensor.stride(), assumed_align=16`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L72)

<a id="operand-6010cb648fd031f"></a> `_make_mla_fake_tensors`。为编译或测试构造张量描述。实参 `cutlass_dtype, (sym_batch, sym_seq_q, sym_heads, sym_latent), stride=(cute.sym_int(), cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L129)

<a id="operand-be953d43b29798a"></a> `_make_mla_fake_tensors`。为编译或测试构造张量描述。实参 `cutlass_dtype, (sym_batch, sym_seq_q, sym_heads, sym_rope), stride=(cute.sym_int(), cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L135)

<a id="operand-2e194335ebd1800"></a> `_make_mla_fake_tensors`。为编译或测试构造张量描述。实参 `cutlass_dtype, (sym_kv_batch, sym_seq_kv, sym_latent), stride=(cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L141)

<a id="operand-5fb008085fa969a"></a> `_make_mla_fake_tensors`。为编译或测试构造张量描述。实参 `cutlass_dtype, (sym_kv_batch, sym_seq_kv, sym_rope), stride=(cute.sym_int(), cute.sym_int(), 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L147)

<a id="operand-379445fedf23b64"></a> `_run_blockscaled_gemm_python_interface`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `c_ref, ref, atol=tolerance, rtol=0.2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_multi_gpu_cute_dsl_blockscaled_gemm_fusion.py#L296)

<a id="operand-c4fe559071e00ce"></a> `_sm100_dense_tma_flat_cta_v_map`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.make_layout(((atom_rows, rest_rows), cols), stride=((cute.E(0), leading_panel_stride), cute.E(1))), target_profile=(1, 1)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L224)

<a id="operand-d2d82ac5976f6d3"></a> `_tail_store_pred`。在兼容的形状与 stride 上合并相邻 mode。实参 `pred`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L512)

<a id="operand-e005c2e3d21d5a0"></a> `_tail_store_pred`。在兼容的形状与 stride 上合并相邻 mode。实参 `pred_id`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L513)

<a id="operand-e6519c60b0f4f06"></a> `_tail_store_pred`。按对应 layout 将逻辑坐标映成线性偏移。实参 `output_coord, layout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L518)

<a id="operand-37a66eec294b8cf"></a> `as_position_independent_swizzle_tensor`。组合外/内布局及偏移形成新的坐标映射。实参 `inner, 0, cute.recast_layout(8, width, outer)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L424)

<a id="operand-8877c6221ec35d0"></a> `assume_stride_divisibility`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `s, divby=32 // tensor.element_type.width`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_utils.py#L21)

<a id="operand-f5f5aad820e69ee"></a> `assume_strides_aligned`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `s, divby=divby`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_utils.py#L51)

<a id="operand-9ff12e5887378f8"></a> `assume_strides_aligned`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `s, divby=divby`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/cute_dsl_utils.py#L72)

<a id="operand-497783cce36534d"></a> `assume_strides_aligned`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `s, divby=divby`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cute_dsl_utils.py#L31)

<a id="operand-06e9f99241f813a"></a> `build_fmha_launch_params`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q, q_smem_layout, config.qk_mma_tiler, qk_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L130)

<a id="operand-38e08489704354e"></a> `build_fmha_launch_params`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, k, k_smem_layout, config.qk_mma_tiler, qk_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L139)

<a id="operand-d3c64c49d8e8131"></a> `build_fmha_launch_params`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, v, v_smem_layout, config.pv_mma_tiler, pv_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L148)

<a id="operand-10c4ff4818dc144"></a> `build_mla_fp8_launch_params`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q_latent, q_smem_layout, config.mma_qk_tiler, qk_tiled_mma, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L755)

<a id="operand-03dd30867690121"></a> `build_mla_fp8_launch_params`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q_rope, q_rope_smem_layout, config.mma_qk_rope_tiler, qk_tiled_mma, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L764)

<a id="operand-23ab4da0434f960"></a> `build_mla_launch_params`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q_latent, q_latent_smem_layout, config.mma_qk_tiler, qk_tiled_mma, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L432)

<a id="operand-d34c217c731a63a"></a> `build_mla_launch_params`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q_rope, q_rope_smem_layout, config.mma_qk_rope_tiler, qk_tiled_mma, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L441)

<a id="operand-d532935fadc99fe"></a> `cluster_reduce`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1214)

<a id="operand-c5d5f044fa3df71"></a> `cluster_reduce`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L81)

<a id="operand-5bdda17507df866"></a> `clz`。指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `32`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/fast_math.py#L17)

<a id="operand-00ec025bcfebc07"></a> `colvec_reduce_accumulate`。对两个 FP32 lane 分别乘法。实参 `val0, (rScale_mn[m, 0], rScale_mn[m, 1])`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L749)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-48e870b2a)
