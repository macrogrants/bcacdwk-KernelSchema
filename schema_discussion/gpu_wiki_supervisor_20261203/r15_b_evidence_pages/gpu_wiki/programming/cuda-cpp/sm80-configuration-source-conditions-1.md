# SM80 · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1489228f0f9e8"></a> `::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。tile 配置 `k_kv_tile_len` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L133)

<a id="rule-7ae93b3f8ed40"></a> `::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。tile 配置 `k_mma_att_tile_k` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L236)

<a id="rule-a979c125d341f"></a> `::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。tile 配置 `k_thr_g2s_tile_k` 取 `k_warp_rows * 32 / k_thr_g2s_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L193)

<a id="rule-0baca57974b07"></a> `::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。tile 配置 `k_thr_g2s_tile_m` 取 `k_kv_tile_len`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L192)

<a id="rule-176a53cf06bc9"></a> `::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。warp 配置 `k_warp_cols` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L135)

<a id="rule-af3e8d06c259d"></a> `::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。warp 配置 `k_warp_rows` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L134)

<a id="rule-f686d870ee2cf"></a> `::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。流水级数 `k_smem_stages` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L132)

<a id="rule-f86bc7aeabaf7"></a> `::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_，条件分支 (tx < k_warp_rows * 32)`。共享内存配置 `how_many__kv_tile_len__in__offset_smem` 取 `k_warp_rows * 32 / k_kv_tile_len`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L447)

<a id="rule-7608fd846f20f"></a> `::LaunchSpecForDecodeKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。tile 配置 `k_kv_tile_len` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L49)

<a id="rule-1464ac1d7e728"></a> `::LaunchSpecForDecodeKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。warp 配置 `k_warp_cols` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L51)

<a id="rule-879fb4ec6c026"></a> `::LaunchSpecForDecodeKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。warp 配置 `k_warp_rows` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L50)

<a id="rule-deb5b4092f586"></a> `::LaunchSpecForDecodeKernelMlaCuteSM80`。分支 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。流水级数 `k_smem_stages` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L48)

<a id="rule-1e9b65e2a6c56"></a> `::convert_c_layout_to_a_layout`。分支 `条件分支 (ratio == 1)，前项的 else 分支`。tile 配置 `tiler` 取 `make_shape(_, _, Int<ratio>{})`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L88)

<a id="rule-23d7f016e3e04"></a> `::run_fused_grouped_gemm_f16_sm80_rf_res`。对齐要求 `kAlignment` 取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L224)

<a id="rule-fe9d25ab0b743"></a> `::run_fused_grouped_gemm_f16_sm80_rf_res`。对齐要求 `kAlignment` 取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L224)

<a id="rule-27bf8a3758584"></a> `::run_fused_grouped_gemm_f16_sm80_rf_res`。对齐要求 `kAlignment` 取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L224)

<a id="rule-9e25a74abc2cc"></a> `::run_fused_grouped_gemm_f16_sm80_rf_res`。流水级数 `kStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L225)

<a id="rule-45bc1444b132a"></a> `::run_fused_grouped_gemm_f16_sm80_rf_res`。流水级数 `kStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L225)

<a id="rule-68a0477bb069d"></a> `::run_fused_grouped_gemm_f16_sm80_rf_res`。流水级数 `kStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L225)

<a id="rule-3a54056d24b04"></a> `CollectiveMainloopBwdSm80`。MMA 组织 `MmaSdPEvenN` 取 `((!SdP_swapAB ? kBlockN : kBlockM) / size<1>(AtomLayoutSdP{})) % 16 == 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L85)

<a id="rule-88dc7e3813e0b"></a> `CollectiveMainloopBwdSm80`。MMA 组织 `Mma_dKV_is_RS` 取 `AtomLayoutMSdP == 1 && AtomLayoutNdKV == NumMmaWarps && SdP_swapAB && !dKV_swapAB`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L77)

<a id="rule-bfa6b3712862a"></a> `CollectiveMainloopBwdSm80`。MMA 组织 `Mma_dQ_is_RS` 取 `AtomLayoutMSdP == NumMmaWarps && AtomLayoutMdQ == NumMmaWarps && !SdP_swapAB && !dQ_swapAB`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L78)

<a id="rule-a6c4bcb289c6b"></a> `CollectiveMainloopBwdSm80`。MMA 组织 `MmadKVEvenN` 取 `((!dKV_swapAB ? kHeadDim : kBlockN) / size<1>(AtomLayoutdKV{})) % 16 == 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L96)

<a id="rule-f7dbf467f6ed9"></a> `CollectiveMainloopBwdSm80`。MMA 组织 `MmadQEvenN` 取 `((!dQ_swapAB ? kHeadDim : kBlockM) / size<1>(AtomLayoutdQ{})) % 16 == 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L107)

<a id="rule-304e320fc1e42"></a> `CollectiveMainloopBwdSm80`。warp 数 `NumMmaWarps` 取 `NumMmaWarpGroups * cutlass::NumWarpsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L42)

<a id="rule-84e8c0674f392"></a> `CollectiveMainloopBwdSm80`。块配置 `kBlockKGmem` 取 `(kBytePerRow % 128 == 0 ? 128 : (kBytePerRow % 64 == 0 ? 64 : 32)) / sizeof(Element)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L118)

<a id="rule-39a8e75d61830"></a> `CollectiveMainloopBwdSm80`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L50)

<a id="rule-4c9226e91374a"></a> `CollectiveMainloopBwdSm80`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L51)

<a id="rule-565a99ece6b62"></a> `CollectiveMainloopBwdSm80`。块配置 `kPBlockN` 取 `kBlockN % 64 == 0 ? 64 : (kBlockN % 32 == 0 ? 32 : 16)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L148)

<a id="rule-737f329721724"></a> `CollectiveMainloopBwdSm80`。掩码或有效范围 `SeparateMaskingIterations` 取 `false`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L239)

<a id="rule-e5c367ff5cb56"></a> `CollectiveMainloopBwdSm80`。流水级数 `Q_dO_same_stages` 取 `kStages == kStages_dO`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L48)

<a id="rule-9a38f79cd0500"></a> `CollectiveMainloopBwdSm80`。流水级数 `kStages_dO` 取 `Stages_dO`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L32)

<a id="rule-a2cf60051ccab"></a> `CollectiveMainloopBwdSm80`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L31)

<a id="rule-0e849ad012c91"></a> `CollectiveMainloopBwdSm80`。线程数 `NumMmaThreads` 取 `NumMmaWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L61)

<a id="rule-c184bd53f0ebc"></a> `CollectiveMainloopBwdSm80`。线程数 `NumProducerThreads` 取 `NumMmaThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L62)

<a id="rule-ddd307de10294"></a> `CollectiveMainloopBwdSm80`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L212)

<a id="rule-4ccc2a3f3ffe1"></a> `CollectiveMainloopBwdSm80::mma`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L614)

<a id="rule-e24c6b25177bd"></a> `CollectiveMainloopBwdSm80::mma`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L887)

<a id="rule-dae2c63d8a1f0"></a> `CollectiveMainloopBwdSm80::mma`。线程布局 `kStatsPerThread` 取 `cute::ceil_div(decltype(size(tSsLSE))::value, 8)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L527)

<a id="rule-15b5b3b5e6ea8"></a> `CollectiveMainloopFwdSm80`。块配置 `kBlockKGmemAppend` 取 `(kBytePerHalfRow % 128 == 0 ? 128 : (kBytePerHalfRow % 64 == 0 ? 64 : 32)) / sizeof(Element)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L130)

<a id="rule-e671927eeb5b4"></a> `CollectiveMainloopFwdSm80`。块配置 `kBlockKGmem` 取 `(kBytePerRow % 128 == 0 ? 128 : (kBytePerRow % 64 == 0 ? 64 : 32)) / sizeof(Element)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L82)

<a id="rule-e997840fdddd6"></a> `CollectiveMainloopFwdSm80`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L53)

<a id="rule-58abbd4c215fa"></a> `CollectiveMainloopFwdSm80`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L54)

<a id="rule-bd45fa93b8c49"></a> `CollectiveMainloopFwdSm80`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L31)

<a id="rule-03d82171423a8"></a> `CollectiveMainloopFwdSm80`。线程数 `NumMmaThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L74)

<a id="rule-64fa65f244040"></a> `CollectiveMainloopFwdSm80`。线程数 `NumProducerThreads` 取 `NumMmaThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L75)

<a id="rule-62e3eea7a7053"></a> `CollectiveMainloopFwdSm80`。线程数 `kGmemThreadsPerRowAppend` 取 `kBlockKGmemAppend / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L131)

<a id="rule-cdd9b45bffd0e"></a> `CollectiveMainloopFwdSm80`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L115)

<a id="rule-74434aef152c8"></a> `CollectiveMainloopFwdSm80::mma`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L318)

<a id="rule-0f9ec8d6bbd0a"></a> `CollectiveMainloopFwdSm80::mma`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L319)

<a id="rule-36d08740d49c9"></a> `CollectiveMainloopFwdSm80::store_kv_new`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L696)

<a id="rule-a1aa8d53b6e20"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2022)

<a id="rule-0e8ff175b27ff"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2177)

<a id="rule-a745e3ecc346a"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2334)

<a id="rule-f8f73406b5c54"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2491)

<a id="rule-02ec24e18a70d"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2058)

<a id="rule-15ac408318cbf"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2213)

<a id="rule-a6acbb2aeb279"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2370)

<a id="rule-3b3aa30e3fb77"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2527)

<a id="rule-0cc0a6b5b16f0"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2057)

<a id="rule-97d6caa382e97"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2212)

<a id="rule-4165308a62cea"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2369)

<a id="rule-8515c2bcd019b"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2526)

<a id="rule-3f530f8076818"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2057)

<a id="rule-fb7a4889fd340"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2212)

<a id="rule-7e3a7937e932d"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2369)

<a id="rule-885353398fa99"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2526)

<a id="rule-bfc5543c95dc7"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2057)

<a id="rule-0046686732a5e"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2212)

<a id="rule-a1959a9c57eed"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2369)

<a id="rule-417640ce95fa5"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2526)

<a id="rule-187ae5839e564"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2023)

<a id="rule-d8e3e4c946591"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2178)

<a id="rule-01c7561fd819e"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2335)

<a id="rule-ec7c963e368d5"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2492)

<a id="rule-686f14c86882b"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2059)

<a id="rule-fb26bb26932a0"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2214)

<a id="rule-d03f37c7379c4"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2371)

<a id="rule-678b634193ec6"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2528)

<a id="rule-9b13a0bce1180"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2058)

<a id="rule-e5e798d0fbc26"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2213)

<a id="rule-ffb6cd89e58bb"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2370)

<a id="rule-2ff9511205502"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2527)

<a id="rule-7d99b3b8563dc"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2058)

<a id="rule-4fcd04375ca14"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2213)

<a id="rule-c50b569d14baf"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2370)

<a id="rule-6e4c9cfb5929d"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2527)

<a id="rule-ff26c5fdd760f"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2058)

<a id="rule-41d355f3c8ce4"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2213)

<a id="rule-1b84d5e860a79"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2370)

<a id="rule-479acfe3f7934"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2527)

<a id="rule-7115169607872"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2024)

<a id="rule-1a025ec28ec62"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2179)

<a id="rule-cd77991e4c5e7"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2336)

<a id="rule-0fb615b19801c"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2493)

<a id="rule-28a7bae75613f"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2060)

<a id="rule-1f2cf2ee0d918"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2215)

<a id="rule-ab83790bdd2a9"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2372)

<a id="rule-c7075539e83c0"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2529)

<a id="rule-06613061fe72c"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2059)

[返回SM80 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-4df04178c)
