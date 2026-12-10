# pipeline_dO.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e46e1da54de443"></a> `FlashAttentionBackwardSm100.load`：`producer_state_O_Ot`。 [flash_bwd_sm100.py 第 1985 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1985)

<a id="args-4feb98067e42f4"></a> `FlashAttentionBackwardSm100.load`：`producer_state_dO_dPsum`。 [flash_bwd_sm100.py 第 2102 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2102)

<a id="args-a2e962b032540a"></a> `produce_block_sparse_q_loads_bwd_sm100`：`producer_state_dO_dPsum`。 [block_sparse_utils.py 第 1106 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1106)

[返回pipeline_dO.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
