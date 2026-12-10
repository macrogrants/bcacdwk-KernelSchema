# pipeline_dO.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3c59682e54bddb"></a> `FlashAttentionBackwardSm100.mma`：`consumer_state_dO`。 [flash_bwd_sm100.py 第 2416 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2416)

<a id="args-b53d743534df97"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`consumer_state_dO_cur`，`pipeline_dO.consumer_try_wait(consumer_state_dO_cur)`。 [flash_bwd_sm90.py 第 1500 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1500)

<a id="args-519a05e28b97a7"></a> `FlashAttentionSparseMLABackwardSm100.mma`：`consumer_wait_state_dO`。 [flash_bwd_mla_sm100.py 第 1645 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1645)

[返回pipeline_dO.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
