# local_tile · 调用时的参数与作用域（7）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f67c3675469c3a"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：原 tensor为 `smem_ckv_chunk`，tile为 `make_tile(Int<k_kv_tile_len>{}, Int<k_mma_att_tile_k>{})`，tile 坐标为 `make_coord(_0{}, _)`。 [decode_mla_cute_sm80.cuh 第 248 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L248)

<a id="args-6b2e08a9028d80"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：原 tensor为 `smem_kpe_chunk`，tile为 `make_tile(Int<k_kv_tile_len>{}, Int<k_mma_att_tile_k>{})`，tile 坐标为 `make_coord(_0{}, _)`。 [decode_mla_cute_sm80.cuh 第 268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L268)

<a id="args-b73c2bb3b49bbc"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：原 tensor为 `smem_q_nope`，tile为 `make_tile(Int<QO_TILE_LEN>{}, Int<k_mma_att_tile_k>{})`，tile 坐标为 `make_coord(_0{}, _)`。 [decode_mla_cute_sm80.cuh 第 243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L243)

<a id="args-49437d761be53a"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：原 tensor为 `smem_q_pe`，tile为 `make_tile(Int<QO_TILE_LEN>{}, Int<k_mma_att_tile_k>{})`，tile 坐标为 `make_coord(_0{}, _)`。 [decode_mla_cute_sm80.cuh 第 263 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L263)

<a id="args-c741a20eaa4bec"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：原 tensor为 `sV`，tile为 `make_tile(Int<kTileTransV>{}, Int<kTileTransN>{})`，tile 坐标为 `make_coord(_, _, _)`。 [kernels.cuh 第 1235 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1235)

<a id="args-0ffbff3ccc0150"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：原 tensor为 `sVT`，tile为 `make_tile(Int<kTileTransV>{}, Int<kTileTransN>{})`，tile 坐标为 `make_coord(_, _, _)`。 [kernels.cuh 第 1237 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1237)

[返回local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
