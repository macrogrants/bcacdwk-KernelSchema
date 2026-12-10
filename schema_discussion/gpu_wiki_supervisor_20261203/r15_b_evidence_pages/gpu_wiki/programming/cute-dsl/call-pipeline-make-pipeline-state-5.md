# pipeline.make_pipeline_state · 调用时的参数与作用域（5）

创建带 stage 位置与 phase 的 producer/consumer 游标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c5fb7ae60d19c5"></a> `kernel`：`pipeline.PipelineUserType.Consumer`，`num_c_stage`。 [dense_gemm_7min.py 第 245 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L245)

<a id="args-df99d856641228"></a> `kernel`：`pipeline.PipelineUserType.Producer`，`ab_stages`。 [dense_gemm_7min.py 第 219 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L219)

<a id="args-cacc490236678d"></a> `kernel`：`pipeline.PipelineUserType.Producer`，`acc_stage`。 [dense_gemm_6.py 第 256 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L256)

[返回pipeline.make_pipeline_state 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
