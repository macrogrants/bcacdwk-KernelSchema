# cute.composition · 调用时的参数与作用域（2）

将两个映射复合，先求内层坐标再应用外层布局。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3bbe4eeacba08b"></a> `SoftmaxRole.step`：`tScS.layout`，`cute.make_layout((128, tilePlikeFP32))`。 [softmax.py 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L185)

<a id="args-96dc14e9d381f2"></a> `TensorSpec._make_tma_atom`：`cute.make_identity_layout(gmem_tensor.shape)`，`self.storage_shape`。 [tensor_spec.py 第 334 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L334)

<a id="args-9154da543a0c68"></a> `_convert_layout_acc_mn`：`acc_layout`，`cute.make_layout(shape, stride=stride)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L162)

<a id="args-8f652667444e76"></a> `_get_lane_warp_layouts`：`ref_layout`，`cute.make_layout((tile_M_size, tile_N_size))`。 [epi_ops.py 第 111 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L111)

<a id="args-f45b83e6a94b46"></a> `_get_lane_warp_layouts`：`tv2lane`，`ref_layout_MN`。 [epi_ops.py 第 119 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L119)

<a id="args-6265cebdcf598f"></a> `_get_lane_warp_layouts`：`tv2warp`，`ref_layout_MN`。 [epi_ops.py 第 127 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L127)

<a id="args-84842bd9f07bb4"></a> `convert_layout_acc_mn`：`acc_layout`，`acc_layout_mn`。 [layout_utils.py 第 196 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L196)

<a id="args-1907d8d05dce79"></a> `exchange`：`vals`，`(ept,)`。 [hadamard.py 第 587 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L587)

<a id="args-09561b944b536f"></a> `exchange`：`vals_exchanged`，`cute.make_layout((ept, 1))`。 [hadamard.py 第 605 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L605)

<a id="args-bb5c82def3cf55"></a> `exchange`：`vals_exchanged`，`cute.make_layout((radix, ept // radix))`。 [hadamard.py 第 603 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L603)

<a id="args-b8f90302be95a1"></a> `make_cotiled_copy`：`cute.left_inverse(tile2data, loc=loc, ip=ip)`，`layout_tv_data`，`loc=loc`，`ip=ip`。 [utils.py 第 924 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L924)

<a id="args-430f502a680356"></a> `make_cotiled_copy`：`cute.make_layout(flat_data_shape, loc=loc, ip=ip)`，`tiler`，`loc=loc`，`ip=ip`。 [utils.py 第 921 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L921)

<a id="args-2aaadb874b2a3a"></a> `make_cotiled_copy`：`cute.make_layout(flat_data_shape, stride=tuple((0 if j != i else 1 for j in range(cute.rank(flat_data_shape)))), loc=loc, ip=ip)`，`layout_tv_data`，`loc=loc`，`ip=ip`。 [utils.py 第 905 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L905)

<a id="args-429da465b613fa"></a> `make_cotiled_copy`：`data_layout`，`cute.make_layout(layout_tv_data.shape[1], stride=layout_tv_data.stride[1], loc=loc, ip=ip)`，`loc=loc`，`ip=ip`。 [utils.py 第 887 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L887)

<a id="args-758f239e6bd6ad"></a> `make_cotiled_copy`：`inv_data_layout`，`atom_layout_tv`，`loc=loc`，`ip=ip`。 [utils.py 第 879 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L879)

<a id="args-12c2a6d42c8a72"></a> `make_paged_tiled_tma_atom`：`ident`，`mma_tiler`。 [collective_builder.py 第 264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L264)

<a id="args-a59406f24c99bc"></a> `split_wg`：`t`，`cute.make_layout((t.shape[0], t.shape[1], (num_warp_groups, cute.size(t, mode=[2]) // num_warp_groups)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 50 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L50)

<a id="args-c8ebf65db5e77a"></a> `split_wg`：`t`，`cute.make_layout((t.shape[0], t.shape[1], t.shape[2], (num_warp_groups, cute.size(t, mode=[3]) // num_warp_groups)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 62 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L62)

<a id="args-772a551dcef1ff"></a> `transpose_view`：`a`，`cute.make_ordered_layout(shape, order=order)`。 [layout_utils.py 第 14 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L14)

[返回cute.composition 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
