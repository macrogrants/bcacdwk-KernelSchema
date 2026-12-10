# pipeline_v.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3e4af50f299f8b"></a> `FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block`：`v_consumer_state`，`pipeline_v.consumer_try_wait(v_consumer_state)`。 [_fwd_d512_sm90.py 第 1473 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1473)

<a id="args-db084fa2a0a95f"></a> `FFPAAttnFwdSm90SplitD._mma_wg2_one_n_block`：`v_consumer_state`，`v_phase`。 [_fwd_d512_sm90.py 第 1709 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1709)

<a id="args-d880d5782074bb"></a> `FlashAttentionForwardSm90.last_half_block_overlap`：`kv_consumer_state`，`pipeline_v.consumer_try_wait(kv_consumer_state)`。 [flash_fwd_sm90.py 第 1342 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1342)

<a id="args-e13b6aa9abfdfd"></a> `FlashAttentionForwardSm90.mma_one_n_block`：`smem_pipe_read`，`pipeline_v.consumer_try_wait(smem_pipe_read)`。 [flash_fwd_sm90.py 第 1402 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1402)

<a id="args-3ccedafb0ff402"></a> `FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap`：`smem_pipe_read_v`，`pipeline_v.consumer_try_wait(smem_pipe_read_v)`。 [flash_fwd_sm90.py 第 1438 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1438)

[返回pipeline_v.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
