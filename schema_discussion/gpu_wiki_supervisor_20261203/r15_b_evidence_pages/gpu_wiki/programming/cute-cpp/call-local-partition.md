# local_partition · 调用时的参数与作用域

按线程映射和线程坐标选局部分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-23674bd1156b10"></a> tensor为 `tile_D`，tiler为 `ThreadLayout{}`，线程坐标为 `threadIdx.x`。 [tiled_copy.cu 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy.cu#L82)

<a id="args-9d5a637afebcf2"></a> tensor为 `tile_P`，tiler为 `ThreadLayout{}`，线程坐标为 `threadIdx.x`。 [tiled_copy_if.cu 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L83)

<a id="args-842f003e74c21e"></a> tensor为 `tile_S`，tiler为 `ThreadLayout{}`，线程坐标为 `threadIdx.x`。 [tiled_copy.cu 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy.cu#L81)

<a id="args-7f8347056ba301"></a> `Alpha`：tensor为 `gA`，tiler为 `tA`，线程坐标为 `threadIdx.x`。 [sgemm_1.cu 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L120)

<a id="args-f4566297fe5ac4"></a> `Alpha`：tensor为 `gB`，tiler为 `tB`，线程坐标为 `threadIdx.x`。 [sgemm_1.cu 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L123)

<a id="args-b993e2a8f1e91f"></a> `Alpha`：tensor为 `gC`，tiler为 `tC`，线程坐标为 `threadIdx.x`，`Step<_1`，`_1>{}`。 [sgemm_1.cu 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L142)

<a id="args-ad8263db3eed7a"></a> `Alpha`：tensor为 `sA`，tiler为 `tA`，线程坐标为 `threadIdx.x`。 [sgemm_1.cu 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L121)

<a id="args-1a3c0eed494fb0"></a> `Alpha`：tensor为 `sA`，tiler为 `tC`，线程坐标为 `threadIdx.x`，`Step<_1`，`X>{}`。 [sgemm_1.cu 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L138)

<a id="args-90052b2b42f421"></a> `Alpha`：tensor为 `sB`，tiler为 `tB`，线程坐标为 `threadIdx.x`。 [sgemm_1.cu 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L124)

<a id="args-1682aa50835a5f"></a> `Alpha`：tensor为 `sB`，tiler为 `tC`，线程坐标为 `threadIdx.x`，`Step< X`，`_1>{}`。 [sgemm_1.cu 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L140)

<a id="args-503d35e4b32e28"></a> `DstEngine`：tensor为 `Tensor                     && tensor`，tiler为 `Layout<LShape`，线程坐标为 `LStride> const& tile`，`Index                  const& index`。 [tensor_impl.hpp 第 1079 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L1079)

<a id="args-8429389980d6ed"></a> `DstEngine`：tensor为 `Tensor                     && tensor`，tiler为 `Layout<LShape`，线程坐标为 `LStride> const& tile`，`Index                  const& index`，`Projection             const& proj`。 [tensor_impl.hpp 第 1103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L1103)

<a id="args-a64e7abec446dd"></a> `DstEngine`：tensor为 `static_cast<Tensor&&>(tensor)`，tiler为 `dice(proj, tile)`，线程坐标为 `index`。 [tensor_impl.hpp 第 1108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L1108)

<a id="args-53db4d4acfafd0"></a> `DstEngine`：tensor为 `std::forward<Tensor>(tensor)`，tiler为 `dice(proj, tile)`，线程坐标为 `index`。 [tensor.hpp 第 973 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L973)

<a id="args-337676cb1bed72"></a> `MetadataOneChunk2to4`：tensor为 `dSrc`，tiler为 `make_layout(make_shape(NumThreads, _1{}))`，线程坐标为 `tid`。 [sm90_sparse_gemm_compressor.hpp 第 517 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L517)

<a id="args-90240b9b0f09a2"></a> `ThrLayout`：tensor为 `gOp_dq`，tiler为 `thr_layout`，线程坐标为 `threadIdx.x`。 [mixed_dtype_utils.hpp 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L96)

<a id="args-023d8b0a2d192d"></a> `ThrLayout`：tensor为 `gOp_q`，tiler为 `thr_layout`，线程坐标为 `threadIdx.x`。 [mixed_dtype_utils.hpp 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L99)

<a id="args-ca204023075eca"></a> `ThrLayout`：tensor为 `gScale`，tiler为 `thr_layout`，线程坐标为 `threadIdx.x`。 [mixed_dtype_utils.hpp 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L97)

<a id="args-2babe1d74027d0"></a> `ThrLayout`：tensor为 `gZero`，tiler为 `thr_layout`，线程坐标为 `threadIdx.x`。 [mixed_dtype_utils.hpp 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L98)

<a id="args-0cb134b75a5865"></a> `ThrLayout`：tensor为 `pred_blk_tile`，tiler为 `thr_layout`，线程坐标为 `threadIdx.x`。 [mixed_dtype_utils.hpp 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L111)

<a id="args-1b9881be67504b"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：tensor为 `gmem_q_nope_chunk_128bit`，tiler为 `layout_thr_g2s_tile`，线程坐标为 `tx`。 [decode_mla_cute_sm80.cuh 第 203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L203)

<a id="args-2abe252ea5e46e"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：tensor为 `gmem_q_pe_chunk_128bit`，tiler为 `layout_thr_g2s_tile`，线程坐标为 `tx`。 [decode_mla_cute_sm80.cuh 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L216)

<a id="args-01c59b2898443e"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：tensor为 `smem_ckv_chunk_128bit`，tiler为 `layout_thr_g2s_tile`，线程坐标为 `tx`。 [decode_mla_cute_sm80.cuh 第 231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L231)

<a id="args-f50e7823ee7465"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：tensor为 `smem_kpe_chunk_128bit`，tiler为 `layout_thr_g2s_tile`，线程坐标为 `tx`。 [decode_mla_cute_sm80.cuh 第 234 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L234)

<a id="args-d9bb262df85d0d"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：tensor为 `smem_q_nope_128bit`，tiler为 `layout_thr_g2s_tile`，线程坐标为 `tx`。 [decode_mla_cute_sm80.cuh 第 205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L205)

<a id="args-48df163bd5496d"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：tensor为 `smem_q_pe_128bit`，tiler为 `layout_thr_g2s_tile`，线程坐标为 `tx`。 [decode_mla_cute_sm80.cuh 第 218 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L218)

[返回local_partition 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
