# pipeline_dO.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f81eee08a48a4e"></a> `FlashAttentionBackwardSm100.mma`：`consumer_state_dO`。 [flash_bwd_sm100.py 第 2422 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2422)

<a id="args-ff0f22e833fea5"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`consumer_state_dO_cur`。 [flash_bwd_sm90.py 第 1576 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1576)

<a id="args-e7be91528cbd21"></a> `FlashAttentionSparseMLABackwardSm100.mma`：`consumer_state_dO`。 [flash_bwd_mla_sm100.py 第 1683 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1683)

[返回pipeline_dO.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
