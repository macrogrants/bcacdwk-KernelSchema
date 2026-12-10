# PORTABLE · 算法实参和分发对象（2）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-0f2b243a3e8d77d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。对两个 FP32 lane 分别加法。实参 `row_sum_vec, (tTR_rAcc[i], tTR_rAcc[i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3269)

<a id="operand-c48619928505386"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1153)

<a id="operand-e51fe2a29ea2ee0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1393)

<a id="operand-23f53820a0ef314"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2920)

<a id="operand-8aef1aa96256a36"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2920)

<a id="operand-abf840f5944ee1e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2935)

<a id="operand-2f638201b965935"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `split_kv * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L752)

<a id="operand-49ca6a38f500800"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L753)

<a id="operand-f1e8ab32fc6b493"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `split_kv * workspace_H * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L755)

<a id="operand-4705dc12d5014c7"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `workspace_H * split_kv * S * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L756)

<a id="operand-a5e08df03697bab"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L644)

<a id="operand-bf1b9169268c50b"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `split_kv_idx, local_split_kv`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L658)

<a id="operand-c0c6a3df6f1dad7"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。按所选浮点规则取较大值。实参 `lse_max, local_lse[i]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L661)

<a id="operand-4ad59fb90440bfd"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `local_lse[i] - lse_max, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L666)

<a id="operand-3fcdbabfea2c47e"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。在选定 warp 参与范围内归约和。实参 `sum_lse`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L667)

<a id="operand-372b81fdb72961a"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `local_lse[i] - global_lse, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L678)

<a id="operand-535f4bd4381b501"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L709)

<a id="operand-1a54ceffe162e8d"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L436)

<a id="operand-b6109c499341f3e"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L540)

<a id="operand-cd8496de99d6e19"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `split_kv * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L770)

<a id="operand-a7bd278d5e84974"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L771)

<a id="operand-f586aa04f439f66"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `split_kv * workspace_H * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L773)

<a id="operand-abfec24caac6477"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `workspace_H * split_kv * S * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L774)

<a id="operand-23730627cc9f707"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L663)

<a id="operand-b209e8999d836df"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `split_kv_idx, local_split_kv`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L676)

<a id="operand-9195d4901e6e8bd"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。按所选浮点规则取较大值。实参 `lse_max, local_lse[i]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L679)

<a id="operand-1d4bec5d20eb660"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `local_lse[i] - lse_max, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L684)

<a id="operand-7bdd358a47a3116"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。在选定 warp 参与范围内归约和。实参 `sum_lse`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L685)

<a id="operand-d16e350d512ea73"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `local_lse[i] - global_lse, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L696)

<a id="operand-909c8e3fd6b626c"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L727)

<a id="operand-dda1e39e1853b69"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L448)

<a id="operand-9d850f24ca7c170"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L549)

<a id="operand-79c9bfdcc5395c1"></a> `CorrectionRole.epilog`。对两个 FP32 lane 分别乘法。实参 `(tTMrO[j], tTMrO[j + 1]), (scale_rcp_d, scale_rcp_d)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L243)

<a id="operand-9831f1a60f4255c"></a> `CorrectionRole.epilog`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L266)

<a id="operand-52a4767808afacb"></a> `CorrectionRole.rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L105)

<a id="operand-c982d52c518f5c3"></a> `CorrectionRole.rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L105)

<a id="operand-91d2f29ea0b7c8b"></a> `CorrectionRole.rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L109)

<a id="operand-267cba45c3b5813"></a> `CorrectionRole.rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L109)

<a id="operand-d6f547db44cfa2b"></a> `CorrectionRole.rescale`。对两个 FP32 lane 分别乘法。实参 `(tTMrO_i[j], tTMrO_i[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L153)

<a id="operand-f1a8bbcfe2449de"></a> `CorrectionRole.run`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L315)

<a id="operand-3c0efbee5d006f2"></a> `CorrectionRole.run`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L315)

<a id="operand-6b1d277a6dc2fb8"></a> `CorrectionRole.run`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `scale_`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L382)

<a id="operand-122f0a21d5f5b24"></a> `CorrectionRole.run`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L390)

<a id="operand-d7adf694c85ba3a"></a> `CorrectionRole.run`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `scale_`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L399)

<a id="operand-c7173e436a92afa"></a> `CorrectionRole.run`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L405)

<a id="operand-f092012a9e25800"></a> `CorrectionRole.run`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L416)

<a id="operand-9a1a703b63b84bd"></a> `CorrectionRole.run`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L442)

<a id="operand-965af47036c6611"></a> `CrossEntropy.compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L307)

<a id="operand-d0bbd26f177001c"></a> `CrossEntropy.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `x * log2_e - max_x * log2_e, fastmath=False`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L208)

<a id="operand-bd238f86f34689d"></a> `CrossEntropy.kernel`。计算近似倒数，精度须以实际误差对照。实参 `denom`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L246)

<a id="operand-c5fb0d52d158d83"></a> `CrossEntropyBackward.compile`。为编译或测试构造张量描述。实参 `Float32, (batch_sym,), stride=(cute.sym_int64(),)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L555)

<a id="operand-f5f83e6c2bef096"></a> `CrossEntropyBackward.compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L569)

<a id="operand-cb241c43ec3f13c"></a> `CrossEntropyBackward.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `x * log2_e - lse * log2_e, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L536)

<a id="operand-2e30ecefa244b85"></a> `FFPAAttnBwdPreprocess.kernel`。向上对齐到给定粒度后再分配或切块。实参 `seqlen_q, self.tile_m`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L266)

<a id="operand-4f1e8fbf1645817"></a> `FFPAAttnBwdPreprocess.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L308)

<a id="operand-7120f31e99c52cf"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L161)

<a id="operand-941f2141b4fcd16"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L161)

<a id="operand-b999f5d31ae9c6a"></a> `FlashAttentionBackwardPostprocess.kernel`。向上对齐到给定粒度后再分配或切块。实参 `seqlen_q, self.tile_m`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L374)

<a id="operand-a510600a3c166bd"></a> `FlashAttentionBackwardPostprocess.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `self.dQ_reduce_ncol`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L385)

<a id="operand-4b06c15fab24dcc"></a> `FlashAttentionBackwardPostprocess.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(self.dQ_reduce_ncol)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L385)

<a id="operand-038c23045b9ffb7"></a> `FlashAttentionBackwardPostprocess.kernel`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L453)

<a id="operand-c94d7820e2675a7"></a> `FlashAttentionBackwardPostprocess.kernel`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L468)

<a id="operand-764793c8491c3e9"></a> `FlashAttentionBackwardPostprocess.kernel`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L489)

<a id="operand-32023da453672f7"></a> `FlashAttentionBackwardPostprocess.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `self.dQ_reduce_ncol`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L521)

<a id="operand-c602c0923634b6f"></a> `FlashAttentionBackwardPostprocess.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(self.dQ_reduce_ncol)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L521)

<a id="operand-e1f3206e7d5aecb"></a> `FlashAttentionBackwardPostprocess.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L549)

<a id="operand-8aea8d8f0cca459"></a> `FlashAttentionBackwardPostprocess.kernel`。向上对齐到给定粒度后再分配或切块。实参 `seqlen_q, self.tile_m`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L374)

<a id="operand-360cd98df2956dd"></a> `FlashAttentionBackwardPostprocess.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `self.dQ_reduce_ncol`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L385)

<a id="operand-1748d82904b10f1"></a> `FlashAttentionBackwardPostprocess.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(self.dQ_reduce_ncol)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L385)

<a id="operand-3b59708be1486dc"></a> `FlashAttentionBackwardPostprocess.kernel`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L453)

<a id="operand-54670f3885a1ea6"></a> `FlashAttentionBackwardPostprocess.kernel`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L468)

<a id="operand-93d81d8355d3ea2"></a> `FlashAttentionBackwardPostprocess.kernel`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L489)

<a id="operand-6e2fd2a08a7299b"></a> `FlashAttentionBackwardPostprocess.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `self.dQ_reduce_ncol`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L521)

<a id="operand-579643ada0fa6b5"></a> `FlashAttentionBackwardPostprocess.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(self.dQ_reduce_ncol)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L521)

<a id="operand-da04eec530afe17"></a> `FlashAttentionBackwardPostprocess.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L549)

<a id="operand-77a6def1083d3c7"></a> `FlashAttentionBackwardPreprocess.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L321)

<a id="operand-e38b6cfbf86aa0c"></a> `FlashAttentionBackwardPreprocess.kernel`。向上对齐到给定粒度后再分配或切块。实参 `seqlen_q, self.tile_m`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L344)

<a id="operand-ba4433b94146172"></a> `FlashAttentionBackwardPreprocess.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L386)

<a id="operand-65754b0b2c7d0b4"></a> `FlashAttentionBackwardPreprocess.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `scale, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L464)

<a id="operand-89a8fbc4ab92b83"></a> `FlashAttentionBackwardPreprocess.kernel`。向上对齐到给定粒度后再分配或切块。实参 `seqlen_q, self.tile_m`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L258)

<a id="operand-d17c74f9f535480"></a> `FlashAttentionBackwardPreprocess.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L300)

<a id="operand-c4a0eda688ec93e"></a> `FlashAttentionBackwardSm80._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.m_block_size, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L212)

<a id="operand-b2b8db0859afce2"></a> `FlashAttentionBackwardSm80._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.m_block_size, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L216)

<a id="operand-4318f3b6a5c0f9d"></a> `FlashAttentionBackwardSm80._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.m_block_size, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L220)

<a id="operand-ca1ac0bc80f37e7"></a> `FlashAttentionBackwardSm80._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L238)

<a id="operand-d9ee110b6ae2d9a"></a> `FlashAttentionBackwardSm80._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L280)

<a id="operand-a6275ab463168d7"></a> `FlashAttentionBackwardSm80._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L291)

<a id="operand-49fcc1fad0eecb4"></a> `FlashAttentionBackwardSm80._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.m_block_size, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L219)

<a id="operand-3547add939f16c7"></a> `FlashAttentionBackwardSm80._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.m_block_size, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L223)

<a id="operand-48945dc1c58caec"></a> `FlashAttentionBackwardSm80._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.m_block_size, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L227)

<a id="operand-4b8f953573e7a7d"></a> `FlashAttentionBackwardSm80._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L245)

<a id="operand-22d562c8dafd96a"></a> `FlashAttentionBackwardSm80._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L287)

<a id="operand-c301bbf92bf9754"></a> `FlashAttentionBackwardSm80._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L298)

<a id="operand-eefacf1290a66d2"></a> `FlashAttentionBackwardSm80.compute_one_m_block`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[r, None].load() * softmax_scale_log2 - tLSErLSE[r], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L905)

<a id="operand-9b04a800fa55429"></a> `FlashAttentionBackwardSm80.compute_one_m_block`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[r, None].load() * softmax_scale_log2 - tLSErLSE[r], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L934)

<a id="operand-c416ed5262b63a4"></a> `FlashAttentionBackwardSm80.epilogue`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L1043)

<a id="operand-bf31946da6edcfa"></a> `FlashAttentionBackwardSm80.epilogue`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1085)

<a id="operand-aeada919754e83b"></a> `FlashAttentionBackwardSm80.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L687)

<a id="operand-6789ff5a363a157"></a> `FlashAttentionBackwardSm80.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L695)

<a id="operand-a706193436c6681"></a> `FlashAttentionForwardBase._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L249)

<a id="operand-49a8e4971555eb7"></a> `FlashAttentionForwardBase._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L256)

<a id="operand-a17d80ee0213cd6"></a> `FlashAttentionForwardBase.epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L393)

<a id="operand-ec329c64104a5c8"></a> `FlashAttentionForwardBase.epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L400)

<a id="operand-12070f54e153c00"></a> `FlashAttentionForwardCombine._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L113)

<a id="operand-57eb6a17b0d4eaf"></a> `FlashAttentionForwardCombine._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L165)

<a id="operand-57959832fe384e9"></a> `FlashAttentionForwardCombine._setup_attributes`。组合外/内布局及偏移形成新的坐标映射。实参 `smem_lse_swizzle, 0, cute.make_ordered_layout((8, m_block_smem), order=(1, 0))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L178)

<a id="operand-d3625cb0d6d3662"></a> `FlashAttentionForwardCombine.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L374)

<a id="operand-3b9ca5906f4eaa7"></a> `FlashAttentionForwardCombine.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L402)

<a id="operand-3ac1de92fc9ca95"></a> `FlashAttentionForwardCombine.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `ts2rrLSE[0, s, m] * LOG2_E - lse_max_cur * LOG2_E, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L548)

<a id="operand-1b5e1a482b0cf3d"></a> `FlashAttentionForwardCombine.kernel`。在选定 warp 参与范围内归约和。实参 `lse_sum_cur, threads_in_group=threads_per_col`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L553)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-48e870b2a)
