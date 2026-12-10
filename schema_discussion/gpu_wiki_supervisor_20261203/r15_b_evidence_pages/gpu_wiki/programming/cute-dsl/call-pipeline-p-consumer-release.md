# pipeline_P.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-46878d7dec88b3"></a> `FFPAAttnFwdSm90SplitD._mma_wg2_one_n_block`：`pipeline_state_P_consumer`。 [_fwd_d512_sm90.py 第 1727 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1727)

<a id="args-a277d7f3250b80"></a> `FlashAttentionMLAForwardSm100.mma`：`consumer_state_P`。 [flash_fwd_mla_sm100.py 第 2375 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2375)

<a id="args-f804bf1f060b53"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`consumer_state_P`。 [flash_bwd_mla_sm100.py 第 1896 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1896)

[返回pipeline_P.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
