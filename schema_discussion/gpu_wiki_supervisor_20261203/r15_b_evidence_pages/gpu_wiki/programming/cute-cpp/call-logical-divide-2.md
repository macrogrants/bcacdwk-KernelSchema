# logical_divide · 调用时的参数与作用域（2）

把原 mode 按给定 tiler 分解为 tile 内与剩余坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-d9b681fbf70df5"></a> `Sm120BlockScaledSFConfig`：原布局或 tensor为 `sfbtensor`，tiler为 `t_tile`。 [builder.cuh 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L216)

<a id="args-a553bf9d3f780d"></a> `SrcEngine`：原布局或 tensor为 `src`，tiler为 `tiler`。 [prefetch.hpp 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/prefetch.hpp#L131)

<a id="args-4619d60a76f608"></a> `TShape`：原布局或 tensor为 `Layout<LShape`，tiler为 `LStride> const& layout`，`Layout<TShape`，`TStride> const& tiler`。 [layout.hpp 第 1559 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1559)

<a id="args-ee59648c2e12b9"></a> `TShape`：原布局或 tensor为 `Layout<LShape`，tiler为 `LStride> const& layout`，`Tiler                  const& tiler`。 [layout.hpp 第 1568 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1568)

<a id="args-548b5e9db365ba"></a> `TShape`：原布局或 tensor为 `l`，tiler为 `t`。 [layout.hpp 第 1573 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1573)

<a id="args-814b3d74d8c33a"></a> `TShape`：原布局或 tensor为 `layout`，tiler为 `make_layout(tiler)`。 [layout.hpp 第 1577 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1577)

<a id="args-2d390fd20bf509"></a> `TikzColorFn`：原布局或 tensor为 `make_layout(Shape<_1,_1>{})`，tiler为 `tiler_mn`。 [print_latex.hpp 第 427 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_latex.hpp#L427)

<a id="args-6c61abe5d87033"></a> `TiledMMA`：原布局或 tensor为 `atensor`，tiler为 `t_tile`。 [mma_atom.hpp 第 297 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L297)

<a id="args-34a64bdafa7108"></a> `TiledMMA`：原布局或 tensor为 `btensor`，tiler为 `t_tile`。 [mma_atom.hpp 第 336 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L336)

<a id="args-6d61d1943eb45c"></a> `TiledMMA`：原布局或 tensor为 `ctensor`，tiler为 `t_tile`。 [mma_atom.hpp 第 258 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L258)

<a id="args-ca983b25cf3c4d"></a> `TiledMMA`：原布局或 tensor为 `taccScS`，tiler为 `Shape<_2>{}`。 [flash_bwd_kernel.h 第 406 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L406)

<a id="args-1872ae05b6d0b2"></a> `Tiler`：原布局或 tensor为 `layout`，tiler为 `tiler`。 [layout.hpp 第 1613 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1613)

<a id="args-f86627e5cb0932"></a> `TmaAtomV`：原布局或 tensor为 `mPageTable(_, work_tile_info.BS_idx)`，tiler为 `Shape<Int<NumPagePerCTATile>>{}`。 [tgv_gqa_paged.cuh 第 326 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L326)

<a id="args-be4c2e559b682c"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_`：原布局或 tensor为 `get<0>(acc_layout)`，tiler为 `Shape<X`，`X`，`_2>{}`。 [utils.cuh 第 109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L109)

<a id="args-c7821e8d9cdfab"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_`：原布局或 tensor为 `get<0>(acc_layout)`，tiler为 `Shape<X`，`X`，`_4>{}`。 [utils.cuh 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L123)

<a id="args-23cc87aeb586e4"></a> `is_layout`：原布局或 tensor为 `ZipLayout<Layouts...> const& layouts`，tiler为 `Tiler                 const& tiler`。 [tensor_zip.hpp 第 221 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_zip.hpp#L221)

<a id="args-5598cab0382410"></a> `is_layout`：原布局或 tensor为 `t`，tiler为 `tiler`。 [tensor_zip.hpp 第 224 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_zip.hpp#L224)

<a id="args-9ca5fa2961cd0a"></a> `is_zip_layout`：原布局或 tensor为 `ZipLayout<Layouts...> const& layouts`，tiler为 `Tiler                 const& tiler`。 [tensor_zip.hpp 第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_zip.hpp#L248)

<a id="args-d7224c01aaccc0"></a> `is_zip_layout`：原布局或 tensor为 `t`，tiler为 `tiler`。 [tensor_zip.hpp 第 251 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_zip.hpp#L251)

[返回logical_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
