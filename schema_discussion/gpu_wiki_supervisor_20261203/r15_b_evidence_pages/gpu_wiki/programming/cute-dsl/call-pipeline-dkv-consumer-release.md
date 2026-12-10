# pipeline_dKV.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1176791c0959cb"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`consumer_state_dKV`。 [flash_bwd_sm100.py 第 3795 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3795)

<a id="args-42fab89c46b521"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`consumer_state_dKV`。 [flash_bwd_sm100.py 第 4039 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L4039)

[返回pipeline_dKV.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
