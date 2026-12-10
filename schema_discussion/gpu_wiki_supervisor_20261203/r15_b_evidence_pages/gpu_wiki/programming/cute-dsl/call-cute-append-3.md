# cute.append · 调用时的参数与作用域（3）

在嵌套 layout/shape 的指定层级增加 mode。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1d85c527f16b32"></a> `make_smem_layout`：`shape`，`stage`。 [sm90_utils.py 第 35 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L35)

<a id="args-d2b4a9a2adfd4d"></a> `make_smem_layout_cpasync_a`：`a_smem_shape_mn_k`，`num_stages`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 57 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L57)

<a id="args-157f280f132ff1"></a> `make_smem_layout_tma_gather_a`：`a_smem_shape_mn_k`，`num_stages`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 145 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L145)

<a id="args-e5976cb405bbd5"></a> `make_tmem_layout`：`shape`，`stage`。 [tmem.py 第 96 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L96)

<a id="args-96ed9e474a04bf"></a> `sm120_make_smem_layout_sfa`：`smem_layout`，`cute.make_layout(num_stages, stride=cute.cosize(cute.filter_zeros(smem_layout)))`。 [utils.py 第 563 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L563)

<a id="args-7cac75504c7934"></a> `sm120_make_smem_layout_sfb`：`smem_layout`，`cute.make_layout(num_stages, stride=cute.cosize(cute.filter_zeros(smem_layout)))`。 [utils.py 第 649 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L649)

<a id="args-386acef42ecd65"></a> `tile_atom_to_shape_SF_strided`：`sf_layout`，`cute.make_layout(shape[2], stride=sf_strides[0])`。 [layout_utils.py 第 384 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L384)

[返回cute.append 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
