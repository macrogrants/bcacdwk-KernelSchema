# PORTABLE · 算法实参和分发对象（1）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-986dcfd5c401264"></a> `AddRMSNormFP4QuantKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L369)

<a id="operand-d9b9625dc0bb90a"></a> `AddRMSNormFP4QuantKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L438)

<a id="operand-8389fb0fb0e8bf4"></a> `AddRMSNormFP4QuantKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L439)

<a id="operand-29e914749fabe06"></a> `AddRMSNormFP4QuantKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L440)

<a id="operand-2d6fa831cbd53b9"></a> `AddRMSNormFP4QuantKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L465)

<a id="operand-b5c813ac4e7aa64"></a> `AddRMSNormFP4QuantKernel.kernel`。计算倒平方根。实参 `mean_sq + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L542)

<a id="operand-cecb547c69b9d4d"></a> `AddRMSNormFP4QuantKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L549)

<a id="operand-d92b4551989ab86"></a> `AddRMSNormFP4QuantKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L550)

<a id="operand-5d45fddbb5683ae"></a> `AddRMSNormFP4QuantKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L563)

<a id="operand-c99e4d83898368e"></a> `AddRMSNormFP4QuantKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L564)

<a id="operand-b39bd134c509a3e"></a> `AddRMSNormFP4QuantKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L904)

<a id="operand-ed3f42423a2173c"></a> `AttentionWithSink.update_statistics`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `(m - m_new) * scale`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L514)

<a id="operand-c9935a01aa38d43"></a> `AttentionWithSink.update_statistics`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `(sink_raw - m_new) * scale`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L515)

<a id="operand-03e4e655a8e3d07"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L426)

<a id="operand-a8f268051b2e693"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q_latent, q_latent_smem_layout, self.mma_qk_tiler, qk_tiled_mma, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L584)

<a id="operand-b750d7175faca97"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q_rope, q_rope_smem_layout, self.mma_qk_rope_tiler, qk_tiled_mma, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L593)

<a id="operand-f77b2b6ac1b284f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_warp + self.threads_per_warp * self.num_compute_warps * 2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L264)

<a id="operand-505baa840041de6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_warp * self.num_compute_warps`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L271)

<a id="operand-ac8685efcfa29da"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=self.threads_per_warp * self.num_compute_warps`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L274)

<a id="operand-c28a4ab61443e59"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2935)

<a id="operand-34dbb919aec2fc8"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2935)

<a id="operand-8b23ce863a8f696"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`。计算近似倒数，精度须以实际误差对照。实参 `row_sum`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3183)

<a id="operand-37aa605e26654e3"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3275)

<a id="operand-91d1115bfa458f5"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2567)

<a id="operand-0d5b6d834be5680"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(4)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2567)

<a id="operand-b0529f261fc3f86"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2590)

<a id="operand-eefd95db7f4de31"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3042)

<a id="operand-bfa71d362d0d2b3"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(4)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3042)

<a id="operand-2c84361cca355ff"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `split_kv * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3603)

<a id="operand-56b159693a71ac1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3604)

<a id="operand-19767fac2a63b19"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `split_kv * workspace_H * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3606)

<a id="operand-f0f2a717b3aa950"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `workspace_H * split_kv * S * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3607)

<a id="operand-967d874574acac1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_p_cor_pipeline`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=p_cor_mbar_ptr, num_stages=self.p_cor_stage, producer_group=p_cor_producer_group, consumer_group=p_cor_consumer_group, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3430)

<a id="operand-5708d0df2b68f33"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1420)

<a id="operand-5356e42fbdb0722"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `split_kv_idx, local_split_kv`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1436)

<a id="operand-5441e23a850db3a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。按所选浮点规则取较大值。实参 `lse_max, local_lse[i]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1440)

<a id="operand-0e24d6418ec7481"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `local_lse[i] - lse_max, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1446)

<a id="operand-37e3e452a805239"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。在选定 warp 参与范围内归约和。实参 `sum_lse`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1447)

<a id="operand-af6c59de50a576e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `local_lse[i] - global_lse, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1465)

<a id="operand-2b7f63f1669a438"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1489)

<a id="operand-9a955e8486086e9"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3103)

<a id="operand-0ac463ac26e0198"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3103)

<a id="operand-c1f5550a24a54e8"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3118)

<a id="operand-2543a943356bf81"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2670)

<a id="operand-0810e455fb4d2c6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2670)

<a id="operand-8b20be7127e67f5"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tTR_tS[i][1] + self.mma_qk_tiler[1] * k_index, k_bound`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2711)

<a id="operand-fac7d3a92496a4f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `64`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2723)

<a id="operand-60757895e12f84f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tTR_tS[i][1] + self.mma_qk_tiler[1] * k_index, k_bound`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2755)

<a id="operand-c2761e9ebaa7bef"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。按所选浮点规则取较大值。实参 `row_max_new, tTR_rMax[0]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2766)

<a id="operand-92f0758144afa1d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。按所选浮点规则取较大值。实参 `row_max_new, common_params.smem_exchange[(tidx + 64) % (self.num_compute_warps * self.threads_per_warp)]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2772)

<a id="operand-759381d87fee66b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `(row_max - row_max_new) * softmax_params.softmax_scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2780)

<a id="operand-de1507fe4ecc6be"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tTR_rAcc[i], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2803)

<a id="operand-6891595e5ab92cc"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。组合外/内布局及偏移形成新的坐标映射。实参 `sP_swizzle, 0, sP_mk_view.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2837)

<a id="operand-8b3d50df3287fad"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2841)

<a id="operand-6e6d6eb6ce46c41"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2852)

<a id="operand-05aac4cfdc05733"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。对两个 FP32 lane 分别加法。实参 `row_sum_vec, (tTR_rAcc[i], tTR_rAcc[i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2860)

<a id="operand-731ee89ae424f5f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2883)

<a id="operand-69af86e7460dc4c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1028)

<a id="operand-54a9135dc70300e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1239)

<a id="operand-b13150e1cc16d09"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q_latent, q_smem_layout, self.mma_qk_tiler, qk_tiled_mma, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L665)

<a id="operand-86948ca85197a47"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q_rope, q_rope_smem_layout, self.mma_qk_rope_tiler, qk_tiled_mma, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L674)

<a id="operand-5dfbfe03a1d1375"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_warp * 2 + self.threads_per_warp * self.num_total_compute_warps + self.threads_per_warp * self.num_compute_warps`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L274)

<a id="operand-40ba2ac8d2f8b7d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_warp * self.num_compute_warps`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L284)

<a id="operand-42908501af3e6d2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=self.threads_per_warp * self.num_compute_warps`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L288)

<a id="operand-d63bb4c808cf3e1"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=4, num_threads=self.threads_per_warp * self.num_compute_warps`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L292)

<a id="operand-2c58605c2a4034b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=5, num_threads=self.threads_per_warp * self.num_total_compute_warps`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L304)

<a id="operand-bb0b635348fae08"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=6, num_threads=self.threads_per_warp * self.num_total_compute_warps`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L308)

<a id="operand-6802392854f52a7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3361)

<a id="operand-762eff03fa2504e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3361)

<a id="operand-876a17e76abdfb8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`。计算近似倒数，精度须以实际误差对照。实参 `row_sum`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3609)

<a id="operand-0e35a0f98fd8c28"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3701)

<a id="operand-41480a5c15c5240"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2741)

<a id="operand-9a6fbf6b042ffb2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(4)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2741)

<a id="operand-cb93fcffce67f22"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2764)

<a id="operand-7c4dd5d2691984e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3468)

<a id="operand-5ffdc72ea6ff2ed"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(4)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3468)

<a id="operand-23a0739b38372c8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2811)

<a id="operand-f70d6ec0ca07766"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(4)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2811)

<a id="operand-ff0d09cde1b4b95"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2833)

<a id="operand-04b6a873899bcae"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `split_kv * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4004)

<a id="operand-d4026a29602ab2b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4005)

<a id="operand-30650db739da4b6"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `split_kv * workspace_H * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4007)

<a id="operand-f66ea4b2cfd10cb"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `workspace_H * split_kv * S * D, align`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4008)

<a id="operand-952dee8efcb23ee"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2878)

<a id="operand-22aebcccdd5dc17"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(4)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2878)

<a id="operand-e5e047fb116bbfc"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_p_cor_pipeline`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=p_cor_mbar_ptr, num_stages=self.p_cor_stage, producer_group=p_cor_producer_group, consumer_group=p_cor_consumer_group, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3831)

<a id="operand-9a9dcdbfc3268b7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1650)

<a id="operand-fe23313e74c4f89"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `split_kv_idx, local_split_kv`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1666)

<a id="operand-8bcdde1a9937d27"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。按所选浮点规则取较大值。实参 `lse_max, local_lse[i]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1670)

<a id="operand-97844f4f8a6ceb0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `local_lse[i] - lse_max, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1676)

<a id="operand-176a93634e2e5d4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。在选定 warp 参与范围内归约和。实参 `sum_lse`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1677)

<a id="operand-b2c7181746f1a93"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `local_lse[i] - global_lse, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1695)

<a id="operand-fccd5414a1ad8d7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1719)

<a id="operand-6d61755921fadef"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3529)

<a id="operand-c4222f4bec34211"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3529)

<a id="operand-9c611499154d98e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3544)

<a id="operand-a894c0f02ad50f1"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3018)

<a id="operand-fec1a3cd1323c70"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3018)

<a id="operand-0b4c331254d2e62"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tTR_tS[i][1] + self.mma_qk_tiler[1] * k_index, k_bound`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3059)

<a id="operand-be3c3bbe09b5248"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `64`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3074)

<a id="operand-668ab13450ea08b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tTR_tS[i][1] + self.mma_qk_tiler[1] * k_index, k_bound`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3106)

<a id="operand-1f21526fc35201f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。按所选浮点规则取较大值。实参 `row_max_new, tTR_rMax[0]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3119)

<a id="operand-1121c31a55982aa"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3121)

<a id="operand-b380bc56b83fdf4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。按所选浮点规则取较大值。实参 `row_max_new, common_params.smem_exchange[_my_base + (tidx + 64) % (self.num_compute_warps * self.threads_per_warp)]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3141)

<a id="operand-ec4208a65b6243f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。按所选浮点规则取较大值。实参 `row_max_new, other_row_max`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3171)

<a id="operand-40cab5857c51508"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `(row_max - row_max_new) * softmax_params.softmax_scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3176)

<a id="operand-a2d409187559618"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tTR_rAcc[i], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3204)

<a id="operand-73918efad5d84a8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。组合外/内布局及偏移形成新的坐标映射。实参 `sP_swizzle, 0, sP_mk_view.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3238)

<a id="operand-3703c6f90ff463c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3242)

<a id="operand-4a8c6e80b972420"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3255)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-48e870b2a)
