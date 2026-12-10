# pipeline_k.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0e7977abf2d3af"></a> `FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block`：`k_consumer_state`。 [_fwd_d512_sm90.py 第 1397 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1397)

<a id="args-de1a94741cb623"></a> `FlashAttentionForwardSm90.first_half_block_overlap`：`kv_consumer_state`。 [flash_fwd_sm90.py 第 1290 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1290)

<a id="args-50b7f65f9771b5"></a> `FlashAttentionForwardSm90.mma_one_n_block`：`smem_pipe_read`。 [flash_fwd_sm90.py 第 1373 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1373)

<a id="args-5587925f9c51ab"></a> `FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap`：`smem_pipe_read`。 [flash_fwd_sm90.py 第 1443 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1443)

[返回pipeline_k.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
