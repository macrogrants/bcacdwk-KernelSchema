# pipeline_B.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ff790a569efe12"></a> `FFPAAttnBwdDQSm90SplitD.load`：`producer_state_B`。 [_dq_d512_sm90.py 第 869 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L869)

<a id="args-161f7629dea000"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：`producer_state_B`。 [_dq_d384_sm90.py 第 1024 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1024)

<a id="args-cc3ec45fa614b5"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：`producer_state_B`，`extra_tx_count=self.tma_copy_bytes['B_full_extra']`。 [_dq_d384_sm90.py 第 983 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L983)

[返回pipeline_B.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
