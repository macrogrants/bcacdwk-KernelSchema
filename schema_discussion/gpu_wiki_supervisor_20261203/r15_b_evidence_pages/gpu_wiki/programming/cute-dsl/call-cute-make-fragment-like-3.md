# cute.make_fragment_like · 调用时的参数与作用域（3）

按参照 tensor 的逻辑布局创建 fragment。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b469728b38adf8"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tCsC[None, None, 0, 0]`。 [flash_bwd_mla_dk_sm100.py 第 1061 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1061)

<a id="args-6a05ceaa860298"></a> `load_s2r`：`src`，`src.element_type`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L37)

<a id="args-35645151be3c9f"></a> `smem_load_bf16x8_sw128`：`smem_t`。 [chunk_wy_dqkg_sm100.py 第 139 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L139)

[返回cute.make_fragment_like 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
