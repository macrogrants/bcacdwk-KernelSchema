# cute.logical_divide · 调用时的参数与作用域（2）

把原 mode 按给定 tiler 分解为 tile 内与剩余坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-dc851fe4493a07"></a> `build_mla_fp8_launch_params`：原布局或 tensor为 `vc_smem_layout_for_tma`，tiler为 `(None, None, None, config.iterations_pv_k * config.iterations_pv_n)`。 [collective_builder.py 第 744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L744)

<a id="args-3a0598dd89042c"></a> `build_mla_fp8_launch_params`：原布局或 tensor为 `vc_smem_layout_staged`，tiler为 `(None, None, None, config.iterations_pv_k * config.iterations_pv_n)`。 [collective_builder.py 第 723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L723)

<a id="args-fa06e73775672a"></a> `build_mla_launch_params`：原布局或 tensor为 `p_smem_layout_staged`，tiler为 `(None, None, None, config.iterations_pv_k)`。 [collective_builder.py 第 403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L403)

<a id="args-5141ebb4a4c79f"></a> `build_mla_launch_params`：原布局或 tensor为 `q_latent_smem_layout_staged`，tiler为 `(None, None, None, config.iterations_qk_latent)`。 [collective_builder.py 第 366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L366)

<a id="args-79556a5db14d35"></a> `convert_layout_acc_frgA`：原布局或 tensor为 `acc_layout`，tiler为 `((None, None, div), None, None)`。 [layout_utils.py 第 216 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L216)

<a id="args-9d652415a8a8ac"></a> `convert_layout_acc_frgA`：原布局或 tensor为 `acc_layout`，tiler为 `(None, None, 2)`。 [layout_utils.py 第 234 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L234)

<a id="args-34fa49291cba95"></a> `gather_k_get_copy_fn`：原布局或 tensor为 `cute.flat_divide(mA, (elems_per_load,))`，tiler为 `(elems_per_load, threads_per_col)`。 [copy_utils.py 第 1319 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1319)

<a id="args-3e91eab9cdecbe"></a> `gather_m_get_copy_fn`：原布局或 tensor为 `mA`，tiler为 `(None, tile_K)`。 [copy_utils.py 第 1248 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1248)

<a id="args-7ee255520db6ac"></a> `make_smem_desc_base`：原布局或 tensor为 `layout`，tiler为 `(8, 2)`。 [mma_sm100_desc.py 第 255 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L255)

<a id="args-81b9dacca46c0b"></a> `make_smem_desc_base`：原布局或 tensor为 `layout`，tiler为 `(swizzle_atom_mn_size, swizzle_atom_k_size)`。 [mma_sm100_desc.py 第 236 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L236)

<a id="args-77817613ef2a8f"></a> `sum_swap_shuffle`：原布局或 tensor为 `X`，tiler为 `cute.make_layout(elem_per_lane)`。 [reduce.py 第 314 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L314)

[返回cute.logical_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
