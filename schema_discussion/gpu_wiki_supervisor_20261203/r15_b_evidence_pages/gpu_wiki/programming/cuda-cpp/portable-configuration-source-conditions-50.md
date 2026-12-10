# PORTABLE · 内核配置如何取值（50）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4581b459f4a51"></a> `DispatchScan::Invoke`。tile 配置 `num_tiles` 取 `static_cast<int>(::cuda::ceil_div(num_items, tile_size))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan.cuh#L254)

<a id="rule-311af3feb2565"></a> `DispatchScan::Invoke`。尺寸 `tile_size` 取 `policy.Scan().BlockThreads() * policy.Scan().ItemsPerThread()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan.cuh#L253)

<a id="rule-c81b218a3b1e5"></a> `DispatchScanByKey`。线程数 `INIT_KERNEL_THREADS` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan_by_key.cuh#L231)

<a id="rule-fc942e711c8fe"></a> `DispatchScanByKey::Invoke`。tile 配置 `num_tiles` 取 `static_cast<int>(::cuda::ceil_div(num_items, tile_size))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan_by_key.cuh#L347)

<a id="rule-ca01be4e96939"></a> `DispatchScanByKey::Invoke`。尺寸 `tile_size` 取 `Policy::BLOCK_THREADS * Policy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan_by_key.cuh#L346)

<a id="rule-c9b9f04a4b7a9"></a> `DispatchSelectIf`。线程数 `INIT_KERNEL_THREADS` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_select_if.cuh#L437)

<a id="rule-a1510bc082ff1"></a> `DispatchSelectIf::Invoke`。尺寸 `tile_size` 取 `static_cast<OffsetT>(block_threads * items_per_thread)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_select_if.cuh#L559)

<a id="rule-31013f24d1ccb"></a> `DispatchSelectIf::Invoke`。线程布局 `items_per_thread` 取 `VsmemHelperT::agent_policy_t::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_select_if.cuh#L558)

<a id="rule-9d4931b673d1b"></a> `DispatchSelectIf::Invoke`。线程数 `block_threads` 取 `VsmemHelperT::agent_policy_t::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_select_if.cuh#L557)

<a id="rule-4b3fb4514f4af"></a> `DispatchStreamingReduceByKey::Invoke`。线程布局 `items_per_thread` 取 `AgentReduceByKeyPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_streaming_reduce_by_key.cuh#L161)

<a id="rule-6084b60f0c8d6"></a> `DispatchStreamingReduceByKey::Invoke`。线程数 `block_threads` 取 `AgentReduceByKeyPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_streaming_reduce_by_key.cuh#L160)

<a id="rule-26fc5bf894e81"></a> `DispatchStreamingReduceByKey::namespace detail::reduce`。线程数 `init_kernel_threads` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_streaming_reduce_by_key.cuh#L109)

<a id="rule-7cded849a2c0b"></a> `DispatchThreeWayPartitionIf`。线程数 `INIT_KERNEL_THREADS` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_three_way_partition.cuh#L117)

<a id="rule-1e6b3d5aa802c"></a> `DispatchThreeWayPartitionIf::Invoke`。尺寸 `tile_size` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_three_way_partition.cuh#L147)

<a id="rule-0fb135d2f1940"></a> `DispatchThreeWayPartitionIf::Invoke`。线程布局 `items_per_thread` 取 `policy.ThreeWayPartition().ItemsPerThread()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_three_way_partition.cuh#L146)

<a id="rule-3eb6606b8400e"></a> `DispatchThreeWayPartitionIf::Invoke`。线程数 `block_threads` 取 `policy.ThreeWayPartition().BlockThreads()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_three_way_partition.cuh#L145)

<a id="rule-72817bc9f930f"></a> `DispatchTopK::InvokePasses`。尺寸 `tile_size` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_topk.cuh#L297)

<a id="rule-7faef6e8ef4a2"></a> `DispatchTopK::InvokePasses`。线程布局 `items_per_thread` 取 `policy_t::items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_topk.cuh#L296)

<a id="rule-71d605979e2d8"></a> `DispatchTopK::InvokePasses`。线程数 `block_threads` 取 `policy_t::block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_topk.cuh#L295)

<a id="rule-92d99515c460a"></a> `DispatchUniqueByKey`。线程数 `INIT_KERNEL_THREADS` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_unique_by_key.cuh#L131)

<a id="rule-391cff1b71e51"></a> `DistributedGemmUniversalAdapter`。A 的对齐常量 `kAlignmentA` 取 `DeviceGemm::kAlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L102)

<a id="rule-0a1344797d054"></a> `DistributedGemmUniversalAdapter`。A 的对齐常量 `kAlignmentA` 取 `DeviceGemm::kAlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L102)

<a id="rule-ef4f62b1e0b5d"></a> `DistributedGemmUniversalAdapter`。A 的对齐常量 `kAlignmentA` 取 `DeviceGemm::kAlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L102)

<a id="rule-e332554494545"></a> `DistributedGemmUniversalAdapter`。A 的对齐常量 `kAlignmentA` 取 `DeviceGemm::kAlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L102)

<a id="rule-7f8153ce0e2ed"></a> `DistributedGemmUniversalAdapter`。B 的对齐常量 `kAlignmentB` 取 `DeviceGemm::kAlignmentB`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L103)

<a id="rule-f76b031cd33df"></a> `DistributedGemmUniversalAdapter`。B 的对齐常量 `kAlignmentB` 取 `DeviceGemm::kAlignmentB`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L103)

<a id="rule-03d851e08dfab"></a> `DistributedGemmUniversalAdapter`。B 的对齐常量 `kAlignmentB` 取 `DeviceGemm::kAlignmentB`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L103)

<a id="rule-f7f7ebdfb340c"></a> `DistributedGemmUniversalAdapter`。B 的对齐常量 `kAlignmentB` 取 `DeviceGemm::kAlignmentB`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L103)

<a id="rule-525eefb3630d1"></a> `DistributedGemmUniversalAdapter`。C 的对齐常量 `kAlignmentC` 取 `DeviceGemm::kAlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L104)

<a id="rule-6e005952474e7"></a> `DistributedGemmUniversalAdapter`。C 的对齐常量 `kAlignmentC` 取 `DeviceGemm::kAlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L104)

<a id="rule-1e4a1f0d64bb2"></a> `DistributedGemmUniversalAdapter`。C 的对齐常量 `kAlignmentC` 取 `DeviceGemm::kAlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L104)

<a id="rule-52dd5f9c6afac"></a> `DistributedGemmUniversalAdapter`。C 的对齐常量 `kAlignmentC` 取 `DeviceGemm::kAlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L104)

<a id="rule-fc980d79536cb"></a> `DistributedGemmUniversalAdapter`。D 的对齐常量 `kAlignmentD` 取 `DeviceGemm::kAlignmentD`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L105)

<a id="rule-163d51def1b3e"></a> `DistributedGemmUniversalAdapter`。D 的对齐常量 `kAlignmentD` 取 `DeviceGemm::kAlignmentD`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L105)

<a id="rule-ba277f20ffa1d"></a> `DistributedGemmUniversalAdapter`。D 的对齐常量 `kAlignmentD` 取 `DeviceGemm::kAlignmentD`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L105)

<a id="rule-4b2aa2e392944"></a> `DistributedGemmUniversalAdapter`。D 的对齐常量 `kAlignmentD` 取 `DeviceGemm::kAlignmentD`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L105)

<a id="rule-8e15d72346efd"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `DeviceGemm::WarpsInMmaM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L94)

<a id="rule-d3884ea9219a4"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `DeviceGemm::WarpsInMmaM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L94)

<a id="rule-bddb57da30ce5"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `DeviceGemm::WarpsInMmaM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L94)

<a id="rule-70a21eba07507"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `DeviceGemm::WarpsInMmaM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L94)

<a id="rule-1d82d1c920af9"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `DeviceGemm::WarpsInMmaN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L95)

<a id="rule-826ad231b4f43"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `DeviceGemm::WarpsInMmaN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L95)

<a id="rule-ea340427ce985"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `DeviceGemm::WarpsInMmaN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L95)

<a id="rule-5662123c97145"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `DeviceGemm::WarpsInMmaN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L95)

<a id="rule-d84bad4257352"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMma` 取 `DeviceGemm::WarpsInMma`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L93)

<a id="rule-07cb9eadcca8d"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMma` 取 `DeviceGemm::WarpsInMma`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L93)

<a id="rule-dabc3cdba9ebf"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMma` 取 `DeviceGemm::WarpsInMma`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L93)

<a id="rule-6bccedd3e2079"></a> `DistributedGemmUniversalAdapter`。warp 数 `WarpsInMma` 取 `DeviceGemm::WarpsInMma`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L93)

<a id="rule-5d5a3c860a95d"></a> `DistributedGemmUniversalAdapter`。对齐要求 `kSplitKAlignment` 取 `DeviceGemm::kSplitKAlignment`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L109)

<a id="rule-b9ada296859b0"></a> `DistributedGemmUniversalAdapter`。对齐要求 `kSplitKAlignment` 取 `DeviceGemm::kSplitKAlignment`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L109)

<a id="rule-3c47c4673a3dd"></a> `DistributedGemmUniversalAdapter`。对齐要求 `kSplitKAlignment` 取 `DeviceGemm::kSplitKAlignment`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L109)

<a id="rule-e30d7cf033d97"></a> `DistributedGemmUniversalAdapter`。对齐要求 `kSplitKAlignment` 取 `DeviceGemm::kSplitKAlignment`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L109)

<a id="rule-1ceb1199b18a2"></a> `DistributedGemmUniversalAdapter`。流水级数 `kStages` 取 `DeviceGemm::kStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L100)

<a id="rule-18baca618017e"></a> `DistributedGemmUniversalAdapter`。流水级数 `kStages` 取 `DeviceGemm::kStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L100)

<a id="rule-e39ad3e4b5c6e"></a> `DistributedGemmUniversalAdapter`。流水级数 `kStages` 取 `DeviceGemm::kStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L100)

<a id="rule-fa9b2f570bf99"></a> `DistributedGemmUniversalAdapter`。流水级数 `kStages` 取 `DeviceGemm::kStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L100)

<a id="rule-bc8be45dbf29b"></a> `DqMma`。tile 配置 `RowsPerTile` 取 `LayoutB::kRowsPerTile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L262)

<a id="rule-cd083b3cebcbe"></a> `DqMma`。tile 配置 `RowsPerTile` 取 `LayoutB::kRowsPerTile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L239)

<a id="rule-85fd0efd7e1e2"></a> `DqMmaBase`。warp 配置 `kWarpGemmIterationsForB` 取 `kWarpGemmIterations / kNumKIterationsPerWarpBLoad`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L99)

<a id="rule-25737ca9b202a"></a> `DqMmaBase`。流水级数 `ScalebiasStages` 取 `isFinegrained(DequantOp) ? Stages : 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L71)

<a id="rule-23d09a209ad80"></a> `DqMmaBase`。缩放项 `ScaleElementsPerStage` 取 `Shape::kN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L73)

<a id="rule-a5d6dd8035f70"></a> `DualEpilogue::operator()`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/45_dual_gemm/threadblock/dual_epilogue.h#L181)

<a id="rule-85c262243580c"></a> `DualEpilogue::operator()`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_epilogue.h#L179)

<a id="rule-f3b67fe125375"></a> `DualEpilogue::operator()`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_epilogue.h#L179)

<a id="rule-58551db7c9301"></a> `EVTFrontendBase`。坐标布局 `layout_fns` 取 `{'permute': permute, 'reshape': reshape}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L65)

<a id="rule-bfc9349ac689f"></a> `EVTFrontendBase`。坐标布局 `layout_fns` 取 `{'permute': permute, 'reshape': reshape}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L66)

<a id="rule-ab5798d9e37a6"></a> `EVTFrontendBase`。坐标布局 `layout_fns` 取 `{'permute': permute, 'reshape': reshape}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L66)

<a id="rule-1a468f7d2408f"></a> `EVTFrontendBase.__init__`。坐标布局 `self.layout_cnt` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L75)

<a id="rule-31c28d8218095"></a> `EVTFrontendBase.__init__`。坐标布局 `self.layout_cnt` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L76)

<a id="rule-26ee9e8de5b1c"></a> `EVTFrontendBase.__init__`。坐标布局 `self.layout_cnt` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L76)

<a id="rule-80140571ffba2"></a> `EVTFrontendBase.__init__`。分支 `self.cc == 80`。流水级数 `self._epilogue_stages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L90)

<a id="rule-29304c55d8c63"></a> `EVTFrontendBase.__init__`。分支 `self.cc == 80`。流水级数 `self._epilogue_stages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L92)

<a id="rule-da2853bdf87a7"></a> `EVTFrontendBase.__init__`。分支 `self.cc == 80`。流水级数 `self._epilogue_stages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L92)

<a id="rule-f62ba96af31c6"></a> `EVTFrontendBase.__init__`。分支 `非（self.cc == 80）`。流水级数 `self._epilogue_stages` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L92)

<a id="rule-a16d99548e9c7"></a> `EVTFrontendBase.__init__`。分支 `非（self.cc == 80）`。流水级数 `self._epilogue_stages` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L94)

<a id="rule-c37f891bd9a33"></a> `EVTFrontendBase.__init__`。分支 `非（self.cc == 80）`。流水级数 `self._epilogue_stages` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L94)

<a id="rule-1c7b3fedbb4f2"></a> `ElemTypeConverter<0>`。尺寸 `QuantVectorSize` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/defines.h#L209)

<a id="rule-6ac70d39a30d3"></a> `ElemTypeConverter<1>`。尺寸 `QuantVectorSize` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/defines.h#L219)

<a id="rule-b28492627815a"></a> `ElemTypeConverter<2>`。尺寸 `QuantVectorSize` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/defines.h#L229)

<a id="rule-076a40e1f4d4c"></a> `ElemTypeConverter<3>`。分支 `编译分支 ENABLE_4BIT_KV_CACHE`。尺寸 `QuantVectorSize` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/defines.h#L240)

<a id="rule-7da224558db04"></a> `EltPack`。对齐要求 `Alignment` 取 `(Bytes & -Bytes)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__types.h#L38)

<a id="rule-e696d716e0ee3"></a> `EltPack<T, 0>`。对齐要求 `Alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__types.h#L52)

<a id="rule-5e7026328e11d"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100`。MMA 组织 `cta_m_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv3x_emitter.py#L122)

<a id="rule-b16999beffa21"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100`。MMA 组织 `cta_m_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv3x_emitter.py#L122)

<a id="rule-ae6e10736ee9f"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100`。MMA 组织 `mma_m` 取 `cta_m * cta_m_per_mma_instruction`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv3x_emitter.py#L129)

<a id="rule-c7d24a9191fe4"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100`。MMA 组织 `mma_m` 取 `cta_m * cta_m_per_mma_instruction`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv3x_emitter.py#L129)

<a id="rule-599aeed2bccff"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100；'2sm' in operation.procedural_name()`。MMA 组织 `cta_m_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv3x_emitter.py#L124)

<a id="rule-1fc9f4bf7ad46"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100；'2sm' in operation.procedural_name()`。MMA 组织 `cta_m_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv3x_emitter.py#L124)

<a id="rule-7601ba66570bb"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100；非（'2sm' in operation.procedural_name()）；'1sm' in operation.procedural_name()`。MMA 组织 `cta_m_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv3x_emitter.py#L126)

<a id="rule-00ca25ff8a295"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100；非（'2sm' in operation.procedural_name()）；'1sm' in operation.procedural_name()`。MMA 组织 `cta_m_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv3x_emitter.py#L126)

<a id="rule-ae2d313fb5f9e"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100；非（'2sm' in operation.procedural_name()）；非（'1sm' in operation.procedural_name()）；operation.tile_description.cluster_shape[0] > 0 and operation.tile_description.cluster_shape[0] % 2 == 0 and (cta_m % 64 == 0)`。MMA 组织 `cta_m_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv3x_emitter.py#L128)

<a id="rule-8e7461ad95d8c"></a> `EmitConv3xInstance.mma_tile_shape`。分支 `operation.arch >= 100；非（'2sm' in operation.procedural_name()）；非（'1sm' in operation.procedural_name()）；operation.tile_description.cluster_shape[0] > 0 and operation.tile_description.cluster_shape[0] % 2 == 0 and (cta_m % 64 == 0)`。MMA 组织 `cta_m_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv3x_emitter.py#L128)

<a id="rule-0b82cefe7c5a8"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L2095)

<a id="rule-8d44a7d529247"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L2102)

<a id="rule-ac42b2a3bedc1"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L2102)

<a id="rule-cf38d5dec342b"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1401)

<a id="rule-2a1864bd4cca0"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L1310)

<a id="rule-f272afa65ff8c"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1419)

<a id="rule-e31f1585883ad"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1419)

<a id="rule-59777491d82cc"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `transpose_layouts` 取 `{LayoutType.ColumnMajor: LayoutType.RowMajor, LayoutType.RowMajor: LayoutType.ColumnMajor}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1396)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
