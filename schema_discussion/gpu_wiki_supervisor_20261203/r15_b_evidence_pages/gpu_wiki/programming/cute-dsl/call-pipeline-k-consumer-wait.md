# pipeline_k.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7eff8f92820a1d"></a> `FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block`：`k_consumer_state`，`pipeline_k.consumer_try_wait(k_consumer_state)`。 [_fwd_d512_sm90.py 第 1405 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1405)

<a id="args-7a003ee175d3a4"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`k_consumer_state`，`pipeline_k.consumer_try_wait(k_consumer_state)`。 [_fwd_d512_sm90.py 第 1164 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1164)

<a id="args-19ffd97c602e31"></a> `FlashAttentionForwardSm90.first_half_block_overlap`：`kv_consumer_state`，`pipeline_k.consumer_try_wait(kv_consumer_state)`。 [flash_fwd_sm90.py 第 1288 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1288)

<a id="args-4818fcb35385c2"></a> `FlashAttentionForwardSm90.mma_one_n_block`：`smem_pipe_read`，`pipeline_k.consumer_try_wait(smem_pipe_read)`。 [flash_fwd_sm90.py 第 1368 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1368)

<a id="args-eb8c2561185bd4"></a> `FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap`：`smem_pipe_read`，`pipeline_k.consumer_try_wait(smem_pipe_read)`。 [flash_fwd_sm90.py 第 1431 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1431)

[返回pipeline_k.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
