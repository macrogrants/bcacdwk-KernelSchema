# 接口的参数、形状和实际转调

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-783295990ec54f"></a> `_build_inputs(batch_size,prediction,seq_len,page_size,num_qo_heads,num_kv_heads,head_dim,dtype)`：该函数显式返回 (q, kv, kv_indptr, kv_indices, last_page_len)。 [bench_cute_dsl_decode.py，101](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_cute_dsl_decode.py#L101)

<a id="source-7094194c28e287"></a> 入口 `__init__(self,dtype,head_dim,head_dim_v,is_causal,qhead_per_kvhead,tile_m,tile_n)` 转调 _generic_tile_head_dim。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_dkdv_generic_sm90.py，14](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm90.py#L14)

<a id="source-1b48978162fdac"></a> 入口 `__init__(self,dtype,head_dim,head_dim_v,is_causal,qhead_per_kvhead,tile_m,tile_n)` 转调 _generic_tile_head_dim。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_dq_generic_sm90.py，14](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm90.py#L14)

[返回接口的参数、形状和实际转调专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
