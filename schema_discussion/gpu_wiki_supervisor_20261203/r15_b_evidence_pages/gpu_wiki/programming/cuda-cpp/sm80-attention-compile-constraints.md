# SM80 attention · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## decode_mla_cute_sm80 · `::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`

<a id="gate-8e38c258c35b4517"></a> 当 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_，条件分支 (tx < k_warp_rows * 32)` 生效时，`smem_ckv_load_part_128bit 的 mode 0 长度` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 342 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L342)

<a id="gate-9c80bf9b8fd88d84"></a> 当 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_，条件分支 (tx < k_warp_rows * 32)` 生效时，`smem_ckv_load_part_128bit 的 mode 0 长度` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 464 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L464)

<a id="gate-0a5533dadb41dbba"></a> 当 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_，条件分支 (tx < k_warp_rows * 32)` 生效时，同时满足：（`smem_kpe_load_part_128bit 的 mode 0 长度` 必须等于 `1`）；（`smem_kpe_load_part_128bit 的 mode 1 长度` 必须等于 `1`）。 [flashinfer@0cb2bc9b 第 357 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L357)

<a id="gate-c338756388780975"></a> 当 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_，条件分支 (tx < k_warp_rows * 32)` 生效时，同时满足：（`smem_kpe_load_part_128bit 的 mode 0 长度` 必须等于 `1`）；（`smem_kpe_load_part_128bit 的 mode 1 长度` 必须等于 `1`）。 [flashinfer@0cb2bc9b 第 479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L479)

<a id="gate-b8697d8c0f52d591"></a> 当 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_，条件分支 (tx < k_warp_rows * 32)，条件分支 (thr_k_idx_within_tile < (HEAD_DIM_KPE * sizeof(DTypeKV) / sizeof(cute::uint128_t)))` 生效时，`gmem_q_pe_part_128bit 的 mode 1 长度` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L219)

<a id="gate-309bf9a1234f92f1"></a> 当 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_` 生效时，`typename Params::DTypeKV`、`half` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L92)

<a id="gate-0bd903eb64ad7fd7"></a> 当 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_` 生效时，`typename Params::DTypeO`、`half` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L94)

<a id="gate-ce24e27b5623531a"></a> 当 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_` 生效时，`typename Params::DTypeQ`、`half` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 91 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L91)

## flash_bwd_kernel_sm80 · `FlashAttnBwdSm80`

<a id="gate-67621cb2441a7801"></a> `ArchTag::kMinComputeCapability` 最小为 `80`。 [flash-attention@6f644f9e 第 46 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L46)

<a id="gate-d7b3d19430aca9b3"></a> `CollectiveMainloop_::Varlen` 必须等于 `CollectiveEpilogue_::Varlen`。 [flash-attention@6f644f9e 第 28 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L28)

## flash_fwd_kernel_sm80 · `FlashAttnFwdSm80`

<a id="gate-12a8db1fd47a432c"></a> `ArchTag::kMinComputeCapability` 最小为 `80`。 [flash-attention@6f644f9e 第 55 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L55)

<a id="gate-d74aae0ab1a643a4"></a> `CollectiveMainloop::Varlen` 必须等于 `CollectiveEpilogue::Varlen`。 [flash-attention@6f644f9e 第 32 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L32)

## mainloop_bwd_sm80 · `CollectiveMainloopBwdSm80`

<a id="gate-2882b22bf11d26ea"></a> `ArchTag::kMinComputeCapability` 最小为 `80`。 [flash-attention@6f644f9e 第 57 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L57)

<a id="gate-255f07fffff82141"></a> `NumMmaThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 213 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L213)

<a id="gate-ee43786efe36ea55"></a> `NumMmaWarps` 可被 `AtomLayoutMSdP` 整除。 [flash-attention@6f644f9e 第 74 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L74)

<a id="gate-58f3f94f5523c96b"></a> `NumMmaWarps` 可被 `AtomLayoutMdQ` 整除。 [flash-attention@6f644f9e 第 76 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L76)

<a id="gate-5ea033b7d9944693"></a> `NumMmaWarps` 可被 `AtomLayoutNdKV` 整除。 [flash-attention@6f644f9e 第 75 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L75)

<a id="gate-c65d3f1873dcc2cc"></a> `kHeadDim` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 114 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L114)

<a id="gate-b4fddc6d1ff1a200"></a> 以下任选一项：（`kPBlockN` 必须等于 `16`）；（`kPBlockN` 必须等于 `32`）；（`kPBlockN` 必须等于 `64`）。 [flash-attention@6f644f9e 第 149 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L149)

<a id="gate-8a59b223cadffba0"></a> `kStages` 最小为 `kStages_dO`。 [flash-attention@6f644f9e 第 33 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L33)

## mainloop_bwd_sm80 · `CollectiveMainloopBwdSm80::mma`

<a id="gate-1b8dad324eef253b"></a> `CUTE_STATIC_V(size(tdQrdQ_atomic))` 必须等于 `CUTE_STATIC_V(size(tdQgdQaccum_atomic))`。 [flash-attention@6f644f9e 第 846 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L846)

<a id="gate-d74caa4b8ace5373"></a> `FrgTensordKV` 必须满足寄存器存储条件。 [flash-attention@6f644f9e 第 385 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L385)

## mainloop_fwd_sm80 · `CollectiveMainloopFwdSm80`

<a id="gate-c9fddb6f9ec673f0"></a> 以下任选一项：（`AppendKV` 必须为假）；（`kBlockM % CUTE_STATIC_V(shape<0>(GmemLayoutAtomAppend{}))` 必须等于 `0`）。 [flash-attention@6f644f9e 第 139 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L139)

<a id="gate-14b3b516ff6c04fd"></a> `ArchTag::kMinComputeCapability` 最小为 `80`。 [flash-attention@6f644f9e 第 49 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L49)

<a id="gate-b3561d70260d4a22"></a> `NumMmaThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 116 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L116)

<a id="gate-f548b8be6f154e19"></a> `NumMmaThreads` 可被 `kGmemThreadsPerRowAppend` 整除。 [flash-attention@6f644f9e 第 132 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L132)

<a id="gate-4fddf087808d568c"></a> `cutlass::NumThreadsPerWarp` 可被 `kGmemThreadsPerRowAppend` 整除。 [flash-attention@6f644f9e 第 135 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L135)

<a id="gate-e895db975e704253"></a> `kBlockM % CUTE_STATIC_V(shape<0>(GmemLayoutAtom{}))` 必须等于 `0`。 [flash-attention@6f644f9e 第 124 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L124)

<a id="gate-71c57b272d618e12"></a> `kHeadDim` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 78 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L78)

<a id="gate-defb69de83b147f8"></a> `kStages` 必须大于 `0`。 [flash-attention@6f644f9e 第 32 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L32)

## mainloop_fwd_sm80 · `CollectiveMainloopFwdSm80::mma`

<a id="gate-fa44591bd8a8368e"></a> `FrgTensorO` 必须满足寄存器存储条件。 [flash-attention@6f644f9e 第 317 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L317)

## mainloop_fwd_sm80 · `CollectiveMainloopFwdSm80::store_kv_new`

<a id="gate-30e57731c46db47f"></a> 以下任选一项：（`PagedKV` 必须为假）；（`GmemLayoutAtomAppend`、`typename PagedKVManager_t::GmemLayoutAtomKVCpAsync` 必须满足“类型相同”）。 [flash-attention@6f644f9e 第 718 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L718)

<a id="gate-e5e5e43184aff24a"></a> `GmemLayoutAtomAppend`、`typename Rotary_t::LayoutAtom` 必须满足“类型相同”。 [flash-attention@6f644f9e 第 717 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L717)

## memory_sm80 · `cp_async<SizeInBytes, CacheOperation::Always>::cp_async`

<a id="gate-25663995edf061b9"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cutlass@71275920 第 120 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/arch/memory_sm80.h#L120)

## memory_sm80 · `cp_async<SizeInBytes, CacheOperation::Global>::cp_async`

<a id="gate-a31b1e044970b256"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cutlass@71275920 第 326 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/arch/memory_sm80.h#L326)

## memory_sm80 · `cp_async_zfill<SizeInBytes, CacheOperation::Always>::cp_async_zfill`

<a id="gate-eb739ee3246ae78f"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cutlass@71275920 第 159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/arch/memory_sm80.h#L159)

## memory_sm80 · `cp_async_zfill<SizeInBytes, CacheOperation::Global>::cp_async_zfill`

<a id="gate-38882fcfef32b3b0"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cutlass@71275920 第 365 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/arch/memory_sm80.h#L365)

[返回SM80 attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
