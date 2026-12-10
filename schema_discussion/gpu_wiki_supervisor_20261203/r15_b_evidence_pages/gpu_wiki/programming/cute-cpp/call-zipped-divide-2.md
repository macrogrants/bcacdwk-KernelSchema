# zipped_divide · 调用时的参数与作用域（2）

将 tile 内坐标与余下 tile 坐标分组为两个 mode。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f58738bfacab0e"></a> `TiledBMM2`：原布局或 tensor为 `sAcc1(_,_,0)`，tiler为 `Int<CTA_qHLocal * CTA_qL>{}`。 [tgv_gqa.cuh 第 977 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L977)

<a id="args-a760d0a68750bf"></a> `TiledCopy`：原布局或 tensor为 `TiledLayout_TV{}`，tiler为 `make_shape(AtomNumThr{}, AtomNumVal{})`。 [copy_atom.hpp 第 261 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L261)

<a id="args-7df11580231009"></a> `TiledCopy`：原布局或 tensor为 `dtensor`，tiler为 `Tiler_MN{}`。 [copy_atom.hpp 第 247 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L247)

<a id="args-d63840af89410b"></a> `TiledCopy`：原布局或 tensor为 `logical_product(make_layout(V), right_inverse(frg_layout_mn))`，tiler为 `make_layout(AtomNumVal{})`。 [copy_atom.hpp 第 301 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L301)

<a id="args-1e1f7fd8ed5225"></a> `TiledCopy`：原布局或 tensor为 `stensor`，tiler为 `Tiler_MN{}`。 [copy_atom.hpp 第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L226)

<a id="args-709162e29b7df0"></a> `TiledCopy`：原布局或 tensor为 `tensor`，tiler为 `prepend(product_each(shape(frg_layout_mn)), V)`。 [copy_atom.hpp 第 307 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L307)

<a id="args-4a6d579cd075e9"></a> `TiledMMA`：原布局或 tensor为 `t_tensor`，tiler为 `a_tile`。 [mma_atom.hpp 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L302)

<a id="args-0ebacdfba4a5ba"></a> `TiledMMA`：原布局或 tensor为 `t_tensor`，tiler为 `b_tile`。 [mma_atom.hpp 第 341 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L341)

<a id="args-28ffb2e2fd4a1e"></a> `TiledMMA`：原布局或 tensor为 `t_tensor`，tiler为 `c_tile`。 [mma_atom.hpp 第 263 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L263)

<a id="args-d108d1d49a61a8"></a> `TiledMMA`：原布局或 tensor为 `tv_tensor`，tiler为 `thr_tile`。 [mma_atom.hpp 第 272 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L272)

<a id="args-74ee530c2dd2cf"></a> `Tiler`：原布局或 tensor为 `Layout<LShape`，tiler为 `LStride> const& layout`，`Tiler                  const& tiler`。 [layout.hpp 第 1610 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1610)

<a id="args-9e96124d5e0b0a"></a> `Tiler`：原布局或 tensor为 `layout`，tiler为 `tiler`。 [layout.hpp 第 1624 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1624)

<a id="args-058fdf0178441a"></a> `is_layout`：原布局或 tensor为 `ZipLayout<Layouts...> const& layouts`，tiler为 `Tiler                 const& tiler`。 [tensor_zip.hpp 第 230 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_zip.hpp#L230)

<a id="args-165a1b76c8be92"></a> `is_layout`：原布局或 tensor为 `t`，tiler为 `tiler`。 [tensor_zip.hpp 第 233 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_zip.hpp#L233)

<a id="args-ff87d75780b6af"></a> `is_zip_layout`：原布局或 tensor为 `ZipLayout<Layouts...> const& layouts`，tiler为 `Tiler                 const& tiler`。 [tensor_zip.hpp 第 257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_zip.hpp#L257)

<a id="args-7d2408bf7bd2d5"></a> `is_zip_layout`：原布局或 tensor为 `t`，tiler为 `tiler`。 [tensor_zip.hpp 第 260 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_zip.hpp#L260)

<a id="args-345ff5b8ccedc3"></a> `select_packing`：原布局或 tensor为 `dst`，tiler为 `pack`。 [mixed_input_utils.hpp 第 760 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L760)

<a id="args-18680068b9792c"></a> `select_packing`：原布局或 tensor为 `scales`，tiler为 `pack`。 [mixed_input_utils.hpp 第 776 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L776)

<a id="args-dd31c5681175c8"></a> `select_packing`：原布局或 tensor为 `zeros`，tiler为 `pack`。 [mixed_input_utils.hpp 第 841 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L841)

[返回zipped_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
