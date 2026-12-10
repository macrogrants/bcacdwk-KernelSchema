# pipeline_LSE.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c669d45c2edfcf"></a> `FlashAttentionBackwardSm100.load`：`producer_state_LSE`。 [flash_bwd_sm100.py 第 1969 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1969)

<a id="args-0d6a9441edaa66"></a> `FlashAttentionBackwardSm100.load`：`producer_state_Q_LSE`。 [flash_bwd_sm100.py 第 2076 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2076)

<a id="args-58d41dce3423d4"></a> `produce_block_sparse_q_loads_bwd_sm100`：`producer_state_Q_LSE`。 [block_sparse_utils.py 第 1092 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1092)

[返回pipeline_LSE.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
