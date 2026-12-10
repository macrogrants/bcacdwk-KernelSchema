# cute.sym_int · 调用时的参数与作用域

指定可在编译时保留约束的动态整数。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8e655fa0257bd1"></a> 调用未传显式数据参数。 [merge.py 第 435 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L435)

<a id="args-be0439dac6c9b4"></a> `_get_compiled_fused_add_rmsnorm_kernel`：`64`。 [fused_add_rmsnorm.py 第 897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L897)

<a id="args-7202e4d118985c"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`：`64`。 [fused_add_rmsnorm.py 第 959 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L959)

<a id="args-8e5b6b54d46696"></a> `_get_compiled_layernorm_kernel`：`64`。 [layernorm.py 第 275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L275)

<a id="args-f38ff1bdbd5882"></a> `_get_compiled_mla_kernel`：`divisibility=16`。 [mla_decode.py 第 192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L192)

<a id="args-1df062668e4074"></a> `_get_compiled_qk_rmsnorm_kernel`：`64`。 [rmsnorm.py 第 1172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1172)

<a id="args-c4df93386cc769"></a> `_get_compiled_rmsnorm_kernel`：`64`。 [rmsnorm.py 第 1123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1123)

<a id="args-cdf192fe313cb8"></a> `_get_compiled_rmsnorm_quant_kernel`：`64`。 [rmsnorm.py 第 1236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1236)

<a id="args-8a463e6999d087"></a> `_make_mla_fake_tensors`：`divisibility=16`。 [batch_mla.py 第 120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L120)

[返回cute.sym_int 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
