# mainloop_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-45bb3c2a1cee0b"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`mainloop_consumer_state`。 [dense_gemm_bf16_fp4_blackwell.py 第 768 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L768)

<a id="args-1bdb6f2dcef308"></a> `DenseGemmKernel.kernel`：`mainloop_consumer_state`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1376 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1376)

[返回mainloop_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
