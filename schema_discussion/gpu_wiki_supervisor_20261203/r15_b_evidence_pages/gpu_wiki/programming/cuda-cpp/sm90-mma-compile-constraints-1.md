# SM90 mma · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mainloop_bwd_sm90_tma_gmma_ws · `CollectiveMainloopBwdSm90`

<a id="gate-40d7af2509d33a2a"></a> 以下任选一项：（`Mma_dP_is_RS` 必须为假）；（`SdP_swapAB_` 必须为真）。 [flash-attention@6f644f9e 第 42 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L42)

<a id="gate-65bde99a039e823f"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [flash-attention@6f644f9e 第 66 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L66)

<a id="gate-5baaaaf4674d7b9b"></a> `NumMmaWarpGroups` 可被 `AtomLayoutMSdP` 整除。 [flash-attention@6f644f9e 第 72 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L72)

<a id="gate-ea4b7a8b800eafa0"></a> `NumMmaWarpGroups` 可被 `AtomLayoutMdQ` 整除。 [flash-attention@6f644f9e 第 74 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L74)

<a id="gate-77a5c6bf52a52026"></a> `NumMmaWarpGroups` 可被 `AtomLayoutNdKV` 整除。 [flash-attention@6f644f9e 第 73 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L73)

<a id="gate-45ea129ab554e735"></a> 同时满足：（`SmemAlignmentP` 最小为 `128`）；（`SmemAlignmentdS` 最小为 `128`）。 [flash-attention@6f644f9e 第 275 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L275)

<a id="gate-53477e1db0b08b64"></a> 以下任选一项：（`Stages_dS` 必须等于 `1`）；（`Stages_dS` 必须等于 `kStages`）。 [flash-attention@6f644f9e 第 41 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L41)

<a id="gate-34aff6dbd0484857"></a> 同时满足：（`get<0>(ClusterShape{})` 必须等于 `1`）；（`get<2>(ClusterShape{})` 必须等于 `1`）。 [flash-attention@6f644f9e 第 67 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L67)

<a id="gate-d9cc6e39f9766e20"></a> `kStages` 最小为 `kStages_dO`。 [flash-attention@6f644f9e 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L40)

## mainloop_bwd_sm90_tma_gmma_ws · `CollectiveMainloopBwdSm90::load_tail`

<a id="gate-5a7a09f250edb04e"></a> `Q_dO_same_stages` 必须为真。 [flash-attention@6f644f9e 第 564 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L564)

## mainloop_bwd_sm90_tma_gmma_ws · `CollectiveMainloopBwdSm90::mma`

<a id="gate-12539c3a05f814bc"></a> 当 `条件分支 (!Slice_dQKV_Mma)，条件分支 (dQacc_use_TMA)，前项的 else 分支` 生效时，`CUTE_STATIC_V(size(tdQrdQ_atomic))` 必须等于 `CUTE_STATIC_V(size(tdQgdQaccum_atomic))`。 [flash-attention@6f644f9e 第 962 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L962)

<a id="gate-15d617cbd816ee14"></a> `FrgTensordKV` 必须满足寄存器存储条件。 [flash-attention@6f644f9e 第 696 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L696)

<a id="gate-4b611a85c9754018"></a> 同时满足：（`stride<0>(typename TiledMmaSdP::ALayout{})` 必须等于 `0`）；（`stride<0>(typename TiledMmaSdP::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMmaSdP::ALayout{})` 必须等于 `cutlass::NumThreadsPerWarpGroup`）；（`size<0>(typename TiledMmaSdP::BLayout{})` 必须等于 `cutlass::NumThreadsPerWarpGroup`）。 [flash-attention@6f644f9e 第 731 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L731)

## mainloop_fwd_sm90_tma_gmma_ws · `CollectiveMainloopFwdSm90`

<a id="gate-2897d6fe2f504d94"></a> 同时满足：（`MmaPV_is_RS` 必须为真）；（`Is_FP8` 必须为真）。 [flash-attention@6f644f9e 第 83 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L83)

<a id="gate-a92da31553959f36"></a> 同时满足：（`MmaPV_is_RS` 必须为真）；（`Transpose_V` 必须为真）。 [flash-attention@6f644f9e 第 84 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L84)

<a id="gate-bb6b05ceeac9c0b6"></a> 以下任选一项：（`AppendKV` 必须为假）；（`kBlockM % CUTE_STATIC_V(shape<0>(GmemLayoutAtom{}))` 必须等于 `0`）。 [flash-attention@6f644f9e 第 230 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L230)

<a id="gate-01b4d0152a8d1ea9"></a> 以下任选一项：（`LargeHeadDimV` 必须为假）；（`MmaPV_is_RS` 必须为假）。 [flash-attention@6f644f9e 第 77 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L77)

<a id="gate-eae2e2b8a3304505"></a> 以下任选一项：（`LargeHeadDimV` 必须为假）；（`kBlockM` 最大为 `64`）。 [flash-attention@6f644f9e 第 76 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L76)

<a id="gate-d848c49d7e28b16d"></a> 以下任选一项：（`LargeHeadDimV` 必须为假）；（`kHeadDimV` 可被 `256` 整除）。 [flash-attention@6f644f9e 第 75 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L75)

<a id="gate-b806970d311bae9c"></a> 以下任选一项：（`Transpose_V` 必须为假）；（同时满足：（`kHeadDimV` 可被 `32` 整除）；（`kBlockN` 可被 `32` 整除））。 [flash-attention@6f644f9e 第 179 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L179)

<a id="gate-cec32106d675ce0e"></a> 以下任选一项：（`Transpose_V` 必须为假）；（以下任选一项：（`kHeadDimV_multiple_64` 必须为真）；（`kBlockN` 可被 `64` 整除））。 [flash-attention@6f644f9e 第 183 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L183)

<a id="gate-3304e7e748d908e2"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [flash-attention@6f644f9e 第 63 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L63)

<a id="gate-840d88ab5c56c37e"></a> `CUTE_STATIC_V(size(SmemLayoutVMmaQV{}))` 必须等于 `size(SmemLayoutVtMma{})`。 [flash-attention@6f644f9e 第 159 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L159)

<a id="gate-8bf231beef76e5ad"></a> `NumMmaThreads` 可被 `cutlass::NumThreadsPerWarpGroup` 整除。 [flash-attention@6f644f9e 第 123 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L123)

<a id="gate-d5edb36a27fb8a27"></a> `NumMmaThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 223 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L223)

<a id="gate-8b63eb73cf356602"></a> `NumMmaThreadsQK` 可被 `cutlass::NumThreadsPerWarpGroup` 整除。 [flash-attention@6f644f9e 第 122 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L122)

<a id="gate-7e0bc213cf439208"></a> 以下任选一项：（`NumMmaWarpGroups` 必须等于 `1`）；（`NumMmaWarpGroups` 必须等于 `2`）；（`NumMmaWarpGroups` 必须等于 `3`）。 [flash-attention@6f644f9e 第 125 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L125)

<a id="gate-fba85448eee829ba"></a> `SmemAlignmentP` 最小为 `128`。 [flash-attention@6f644f9e 第 300 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L300)

<a id="gate-ec3e23ffa571ed0a"></a> 同时满足：（`SmemAlignmentQ` 最小为 `128`）；（`SmemAlignmentK` 最小为 `128`）；（`SmemAlignmentVtNoTranspose` 最小为 `128`）。 [flash-attention@6f644f9e 第 298 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L298)

<a id="gate-52f1f8e56bebc83f"></a> 同时满足：（`SmemAlignmentVt` 最小为 `128`）；（`SmemAlignmentV` 最小为 `128`）。 [flash-attention@6f644f9e 第 339 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L339)

<a id="gate-ddcdd9fd83d0e8e6"></a> 以下任选一项：（`Use_TMA_KV` 必须为真）；（`V_colmajor` 必须为假）。 [flash-attention@6f644f9e 第 59 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L59)

<a id="gate-3a0749ed1da29ad3"></a> 以下任选一项：（`Use_TMA_KV` 必须为真）；（`CUTE_STATIC_V(size(ClusterShape{}))` 必须等于 `1`）。 [flash-attention@6f644f9e 第 58 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L58)

<a id="gate-9704514d0faea4e5"></a> `cutlass::NumThreadsPerWarp` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 226 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L226)

<a id="gate-baf9328a14f8078d"></a> `kHeadDimGCD` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 214 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L214)

## mainloop_fwd_sm90_tma_gmma_ws · `CollectiveMainloopFwdSm90::load`

<a id="gate-a7c883ae35f690a4"></a> `tTranssVt_ 的秩` 必须等于 `tTranssV_ 的秩`。 [flash-attention@6f644f9e 第 711 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L711)

<a id="gate-79f05a3a1b17ac00"></a> 当 `条件分支 (Transpose_V)` 生效时，`tTransrV 的 mode 0 长度` 必须等于 `16`。 [flash-attention@6f644f9e 第 726 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L726)

<a id="gate-48afe6104d9a91a9"></a> `tTranssVt_ 的 mode 0 长度` 必须等于 `tTranssV_ 的 mode 0 长度`。 [flash-attention@6f644f9e 第 712 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L712)

<a id="gate-9b6fc14ec73d48a2"></a> `tTranssVt_ 的 mode 1 长度` 必须等于 `tTranssV_ 的 mode 1 长度`。 [flash-attention@6f644f9e 第 713 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L713)

<a id="gate-21350cf9fff50076"></a> `tTranssVt_ 的 mode 2 长度` 必须等于 `tTranssV_ 的 mode 2 长度`。 [flash-attention@6f644f9e 第 714 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L714)

<a id="gate-38fd52058639c27a"></a> `tTranssVt_ 的 mode 3 长度` 必须等于 `tTranssV_ 的 mode 3 长度`。 [flash-attention@6f644f9e 第 715 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L715)

<a id="gate-34c7bc50a12f1bb1"></a> `tTranssVt_ 的 mode 4 长度` 必须等于 `tTranssV_ 的 mode 4 长度`。 [flash-attention@6f644f9e 第 716 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L716)

## mainloop_fwd_sm90_tma_gmma_ws · `CollectiveMainloopFwdSm90::mma`

<a id="gate-af86c3c245140153"></a> `CUTE_STATIC_V(size(scales))` 必须等于 `CUTE_STATIC_V(size(taccOcO_row))`。 [flash-attention@6f644f9e 第 1044 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1044)

<a id="gate-aac80898830c35fa"></a> `FrgTensorO` 必须满足寄存器存储条件。 [flash-attention@6f644f9e 第 967 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L967)

<a id="gate-ff458e6b6dd70538"></a> 当 `条件分支 (!MmaQK_is_RS)` 生效时，同时满足：（`stride<0>(typename TiledMmaQK::ALayout{})` 必须等于 `0`）；（`stride<0>(typename TiledMmaQK::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMmaQK::ALayout{})` 必须等于 `cutlass::NumThreadsPerWarpGroup`）；（`size<0>(typename TiledMmaQK::BLayout{})` 必须等于 `cutlass::NumThreadsPerWarpGroup`）。 [flash-attention@6f644f9e 第 1008 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1008)

## mainloop_fwd_sm90_tma_gmma_ws · `CollectiveMainloopFwdSm90::mma_init`

<a id="gate-6d217b8bd04c5f2a"></a> 当 `条件分支 (UseSchedulerBarrier)` 生效时，以下任选一项：（`NumMmaWarpGroups` 必须等于 `2`）；（`NumMmaWarpGroups` 必须等于 `3`）。 [flash-attention@6f644f9e 第 945 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L945)

## mainloop_fwd_sm90_tma_gmma_ws · `CollectiveMainloopFwdSm90::mma_pv`

<a id="gate-1641e0ae5da89d88"></a> `CUTE_STATIC_V(size(scales))` 必须等于 `CUTE_STATIC_V(size(taccOcO_row))`。 [flash-attention@6f644f9e 第 1401 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1401)

<a id="gate-05357354728b007e"></a> `FrgTensorO` 必须满足寄存器存储条件。 [flash-attention@6f644f9e 第 1366 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1366)

## mainloop_fwd_sm90_tma_gmma_ws · `CollectiveMainloopFwdSm90::store_kv_new`

<a id="gate-fba1455b84f34328"></a> 以下任选一项：（`PagedKVNonTMA` 必须为假）；（`GmemLayoutAtom`、`typename PagedKVManager_t::GmemLayoutAtomKVCpAsync` 必须满足“类型相同”）。 [flash-attention@6f644f9e 第 1621 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1621)

<a id="gate-6f54083d256e5d2e"></a> `GmemLayoutAtom`、`typename Rotary_t::LayoutAtom` 必须满足“类型相同”。 [flash-attention@6f644f9e 第 1620 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1620)

## mainloop_fwd_sm90_tma_gmma_ws · `CollectiveMainloopFwdSm90::warp_scheduler_barrier_arrive`

<a id="gate-c12cc8018d95fb3f"></a> 当 `条件分支 (UseSchedulerBarrier)` 生效时，以下任选一项：（`NumMmaWarpGroups` 必须等于 `2`）；（`NumMmaWarpGroups` 必须等于 `3`）。 [flash-attention@6f644f9e 第 924 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L924)

## mma_sm90 · `::constexpr`

<a id="gate-2aa447afeda852ed"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 686 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L686)

<a id="gate-e135fded19c88c5e"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 841 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L841)

<a id="gate-c99982adfeb8caae"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 996 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L996)

<a id="gate-b98008c49fd3abd5"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2248)

<a id="gate-ff6e6ba5ee443843"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2333 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2333)

<a id="gate-85450fdd339f9c02"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2418 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2418)

<a id="gate-ab64f205c017d865"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2503 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2503)

<a id="gate-c2a164a60740463f"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2929 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2929)

<a id="gate-68aaead4df8163c6"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3084 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L3084)

<a id="gate-50d4ba3c208839bc"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3239 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L3239)

<a id="gate-8b3531ab43fcb1fe"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4491 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4491)

<a id="gate-0600d6b8729b2d9d"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4576 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4576)

<a id="gate-1308225665e6a5a9"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4661 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4661)

<a id="gate-2bcc2a006113c6a4"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4746 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4746)

<a id="gate-3f1fdfb6216e78b6"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5173)

<a id="gate-10cbc407f9d00e8a"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5328)

<a id="gate-c88f26844b11a058"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5483)

<a id="gate-bb2f00c435325b87"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6735 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6735)

<a id="gate-20ed3103f41184fb"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6820 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6820)

<a id="gate-3ce2ba54e151aa50"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6905 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6905)

<a id="gate-f900926f1db46608"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6990 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6990)

<a id="gate-02689fbb62aa9e1e"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7417 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7417)

<a id="gate-7bc829eda5f65a6a"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7572 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7572)

<a id="gate-c247a7417caca019"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7727 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7727)

<a id="gate-92c4b80d06ed59fb"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8979 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L8979)

<a id="gate-f1cde652cc8177c3"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9064 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9064)

<a id="gate-2f833258fa061cfb"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9149)

<a id="gate-fd5448f5ff2fe74a"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9234)

<a id="gate-04d592d1b12f381d"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 686 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L686)

<a id="gate-e85492f1f5c280c8"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 841 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L841)

<a id="gate-dc0b6e71b12a60e1"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 996 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L996)

<a id="gate-d530f07eb0e45b55"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2248 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2248)

<a id="gate-dfe300eb50341eed"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2333 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2333)

<a id="gate-06813b33ca4609fd"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2418 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2418)

<a id="gate-029d735fea87463b"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2503 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2503)

<a id="gate-b8e1361b2ccc358f"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2929 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2929)

<a id="gate-ffccd5913f275b9a"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3084 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3084)

<a id="gate-c71bc14bb29d175e"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3239 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3239)

<a id="gate-d7e1c745241fb46f"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4491 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4491)

<a id="gate-d0ddbc8f866d8f0d"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4576 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4576)

<a id="gate-8d0c019aba746c67"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4661 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4661)

<a id="gate-e8adb9fee8ffbf7c"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4746 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4746)

<a id="gate-0aa4cb875bfc70e5"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5173 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5173)

<a id="gate-ce74bf9af84c4f8d"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5328 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5328)

<a id="gate-1814f2244cb3b3b3"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5483 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5483)

<a id="gate-bff4b1c09ab5eee9"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6735 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6735)

<a id="gate-2a2995cbb0182e0a"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6820 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6820)

<a id="gate-6ef2b6032e3d3756"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6905 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6905)

<a id="gate-2b21ccb33e9c71f9"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6990 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6990)

<a id="gate-20f1edfdb0bc025d"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7417 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7417)

<a id="gate-af4ed6e928873d92"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7572 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7572)

<a id="gate-13e54c90e235e609"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7727 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7727)

<a id="gate-dc1719db682d5bf1"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8979 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L8979)

<a id="gate-1081ea8d37d5c283"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9064 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9064)

<a id="gate-fabcfc44ce19ccd0"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9149 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9149)

<a id="gate-99e5f308e0b2562b"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9234 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9234)

<a id="gate-2f2adee861f01218"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 687 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L687)

<a id="gate-58d782c4f0c7d2e7"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 842 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L842)

<a id="gate-5f79b4eb154784e0"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 997 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L997)

<a id="gate-63d8337047fece81"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2249)

[返回SM90 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
