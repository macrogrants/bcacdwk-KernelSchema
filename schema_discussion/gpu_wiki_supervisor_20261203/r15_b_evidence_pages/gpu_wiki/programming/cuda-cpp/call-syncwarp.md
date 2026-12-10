# __syncwarp · 调用时的参数与作用域

等待 mask 指定 lane 并为参与线程建立内存序。省略 mask 时用该 API 的默认整 warp 掩码。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1ba8f6513aa2d7"></a> 调用未传显式数据参数。 [barrier.h 第 60 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L60)

<a id="args-d7f6ef6fdbe642"></a> `BlockRadixRankMatchInternal`：参与 lane 掩码为 `WARP_MASK`。 [block_radix_rank.cuh 第 973 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L973)

<a id="args-0cb1fff3a62e29"></a> `CUtensorMap_st`：参与 lane 掩码为 `...`。 [nvrtc_cutlass.cuh 第 1364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L1364)

<a id="args-30fce2d8fc7925"></a> `CUtensorMap_st`：参与 lane 掩码为 `__VA_ARGS__`。 [nvrtc_cutlass.cuh 第 1367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L1367)

<a id="args-695c73d61b4881"></a> `CountsCallback`：参与 lane 掩码为 `WARP_MASK`。 [agent_radix_sort_onesweep.cuh 第 510 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L510)

<a id="args-60f4352eaf37de"></a> `CustomLess`：参与 lane 掩码为 `warp_sort.get_member_mask()`。 [catch2_test_warp_merge_sort.cu 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L68)

<a id="args-5e9be5ffc0f430"></a> `TempStorage`：参与 lane 掩码为 `0xFFFFFFFF`。 [block_radix_rank.cuh 第 737 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L737)

<a id="args-74610b744b44cf"></a> `TempStorage`：参与 lane 掩码为 `0xffffffff`。 [agent_rle.cuh 第 627 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L627)

<a id="args-a124c645667ff0"></a> `TempStorage`：参与 lane 掩码为 `mask`。 [block_reduce_raking.cuh 第 199 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking.cuh#L199)

<a id="args-b8f2146b6c7972"></a> `TempStorage`：参与 lane 掩码为 `member_mask`。 [warp_scan_smem.cuh 第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_scan_smem.cuh#L113)

<a id="args-1792948ef41414"></a> `TempStorage`：参与 lane 掩码为 `warp_merge_sort.get_member_mask()`。 [agent_sub_warp_merge_sort.cuh 第 247 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L247)

<a id="args-89989fcf091716"></a> `WarpMergeSort`：参与 lane 掩码为 `member_mask`。 [warp_merge_sort.cuh 第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_merge_sort.cuh#L139)

<a id="args-07bd1941759405"></a> `alignas`：参与 lane 掩码为 `0xffffffff`。 [block_exchange.cuh 第 302 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_exchange.cuh#L302)

<a id="args-eb3409031eede3"></a> `combine_memory_region_info_t`：参与 lane 掩码为 `0xffffffff`。 [hybrid_ep.cuh 第 2671 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2671)

<a id="args-5253f74edc3568"></a> `if defined(CUTLASS_ENABLE_SYNCLOG)`：参与 lane 掩码为 `...`。 [synclog.hpp 第 1286 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L1286)

<a id="args-cb6ecb077c0b2c"></a> `if defined(CUTLASS_ENABLE_SYNCLOG)`：参与 lane 掩码为 `__VA_ARGS__`。 [synclog.hpp 第 1288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L1288)

<a id="args-cfca2002e47c5a"></a> `ncclCoopLanes`：参与 lane 掩码为 `lmask`。 [coop.h 第 114 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/coop.h#L114)

<a id="args-fa1adc32442243"></a> `ncclCoopTile`：参与 lane 掩码为 `laneMask()`。 [coop.h 第 88 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/coop.h#L88)

[返回__syncwarp 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
