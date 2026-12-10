# SM100 · 内核配置如何取值（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7b6278e4f4108"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L479)

<a id="rule-0a3521ed3029b"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L479)

<a id="rule-3a89aa2411806"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L409)

<a id="rule-60b858470827b"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L479)

<a id="rule-d93fe26fa8451"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L366)

<a id="rule-32dba0ffcb526"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L365)

<a id="rule-48b09a5e39943"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L360)

<a id="rule-7c0160282640a"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L365)

<a id="rule-f5735bc9661e0"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L366)

<a id="rule-2750302c4abcd"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L420)

<a id="rule-eae71098a3101"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L421)

<a id="rule-97d7feb6de875"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L420)

<a id="rule-962efbed35b9d"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L420)

<a id="rule-7000fc62714b5"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L321)

<a id="rule-9563ed76649f5"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L320)

<a id="rule-42653a3e80b56"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L321)

<a id="rule-5db35e0c27949"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L349)

<a id="rule-c83a0fc13949e"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L348)

<a id="rule-ddafa6def58bb"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L349)

<a id="rule-e5efa5c4d1282"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L349)

<a id="rule-9ed0be4841904"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L348)

<a id="rule-dcb707f911ab0"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L348)

<a id="rule-acf348a4d25e0"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L349)

<a id="rule-707cab896e742"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L348)

<a id="rule-58048edb938a6"></a> `::is_2sm`。cluster 配置 `ClusterM` 取 `size<0>(ClusterShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1680)

<a id="rule-8e5ae75d79d82"></a> `::is_2sm`。cluster 配置 `ClusterM` 取 `size<0>(ClusterShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1647)

<a id="rule-40b3760d9b55e"></a> `::is_2sm`。cluster 配置 `ClusterM` 取 `size<0>(ClusterShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1646)

<a id="rule-a8c451035afaa"></a> `::is_2sm`。cluster 配置 `ClusterM` 取 `size<0>(ClusterShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L953)

<a id="rule-83f1cff5f7ae8"></a> `::is_2sm`。cluster 配置 `ClusterM` 取 `size<0>(ClusterShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1647)

<a id="rule-110d996f43b1b"></a> `::is_2sm`。cluster 配置 `ClusterM` 取 `size<0>(ClusterShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1701)

<a id="rule-7143412886ec5"></a> `::is_2sm`。cluster 配置 `EvenClusterM` 取 `StaticClusterM && ClusterM % 2 == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1682)

<a id="rule-4733ddef808e6"></a> `::is_2sm`。cluster 配置 `EvenClusterM` 取 `StaticClusterM && ClusterM % 2 == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1649)

<a id="rule-f407d5bf0e991"></a> `::is_2sm`。cluster 配置 `EvenClusterM` 取 `StaticClusterM && ClusterM % 2 == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1648)

<a id="rule-a07aa1b738279"></a> `::is_2sm`。cluster 配置 `EvenClusterM` 取 `StaticClusterM && ClusterM % 2 == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L955)

<a id="rule-dc17276949a5b"></a> `::is_2sm`。cluster 配置 `EvenClusterM` 取 `StaticClusterM && ClusterM % 2 == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1649)

<a id="rule-239561e34f34d"></a> `::is_2sm`。cluster 配置 `EvenClusterM` 取 `StaticClusterM && ClusterM % 2 == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1703)

<a id="rule-5b2e968399544"></a> `::is_2sm`。cluster 配置 `StaticClusterM` 取 `is_static_v<decltype(get<0>(ClusterShape_MNK{}))>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1681)

<a id="rule-7eb232105e88e"></a> `::is_2sm`。cluster 配置 `StaticClusterM` 取 `is_static_v<decltype(get<0>(ClusterShape_MNK{}))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1648)

<a id="rule-b77c285fcf95c"></a> `::is_2sm`。cluster 配置 `StaticClusterM` 取 `is_static_v<decltype(get<0>(ClusterShape_MNK{}))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1647)

<a id="rule-212bbeda1fdbc"></a> `::is_2sm`。cluster 配置 `StaticClusterM` 取 `is_static_v<decltype(get<0>(ClusterShape_MNK{}))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L954)

<a id="rule-ab06e83756cf9"></a> `::is_2sm`。cluster 配置 `StaticClusterM` 取 `is_static_v<decltype(get<0>(ClusterShape_MNK{}))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1648)

<a id="rule-2ed9959f5ffaa"></a> `::is_2sm`。cluster 配置 `StaticClusterM` 取 `is_static_v<decltype(get<0>(ClusterShape_MNK{}))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1702)

<a id="rule-7c8869658542c"></a> `::is_2sm`。tile 配置 `MmaTileM` 取 `size<0>(MmaTileShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1679)

<a id="rule-5cc3ea1485f4e"></a> `::is_2sm`。tile 配置 `MmaTileM` 取 `size<0>(MmaTileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1646)

<a id="rule-6865c2af0383f"></a> `::is_2sm`。tile 配置 `MmaTileM` 取 `size<0>(MmaTileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1645)

<a id="rule-2bf19d1374419"></a> `::is_2sm`。tile 配置 `MmaTileM` 取 `size<0>(MmaTileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L952)

<a id="rule-e21a7d82a16ef"></a> `::is_2sm`。tile 配置 `MmaTileM` 取 `size<0>(MmaTileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1646)

<a id="rule-6b1072267aff3"></a> `::is_2sm`。tile 配置 `MmaTileM` 取 `size<0>(MmaTileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1700)

<a id="rule-5e0f46d5d948d"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L411)

<a id="rule-cb4ba646a4c3c"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L569)

<a id="rule-dfb49abb0ae60"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L457)

<a id="rule-49846b8f6c22f"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L523)

<a id="rule-e55e43bc041ca"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L428)

<a id="rule-e6a3980925245"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L439)

<a id="rule-21450b1b4b9b3"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L424)

<a id="rule-7033c2e51815c"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L434)

<a id="rule-1432c77fea8d3"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L476)

<a id="rule-818f1de62dff6"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L407)

<a id="rule-e7a24ab185e58"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L410)

<a id="rule-c1d5bd64c5310"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L407)

<a id="rule-1a9ae6f2ce5d3"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L410)

<a id="rule-3003028a70636"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L407)

<a id="rule-e870515db3622"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L491)

<a id="rule-90de046e6cb1a"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L569)

<a id="rule-ca898ff521570"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L569)

<a id="rule-2b55f7aee462f"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L569)

<a id="rule-fda17827f7471"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L497)

<a id="rule-feba921647880"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L569)

<a id="rule-fb5fed4b07d9f"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L457)

<a id="rule-49238653cb631"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L440)

<a id="rule-99a7073dc6c47"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L434)

<a id="rule-1299f732971fc"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L440)

<a id="rule-3e48909af5b17"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L440)

<a id="rule-75ce7ba20b538"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L523)

<a id="rule-6fa133fc932c8"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L523)

<a id="rule-5526612c3dd19"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L523)

<a id="rule-1ccaabba76249"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L523)

<a id="rule-f91bf376c0e31"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L505)

<a id="rule-ed7b7364e943e"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L428)

<a id="rule-d82dbce93755e"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L432)

<a id="rule-959daaa8fe428"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L428)

<a id="rule-66e4b0a7bbf88"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L428)

<a id="rule-1aeddfa40aee3"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L422)

<a id="rule-70303e5aa8ad2"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L422)

<a id="rule-e0e6df8333fc4"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L439)

<a id="rule-9e1c1dda22efe"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L422)

<a id="rule-ac6da705e65a3"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L422)

<a id="rule-68bce3a4a9b70"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L424)

<a id="rule-ee3fb088095ed"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L424)

<a id="rule-50ae94883edf2"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L424)

<a id="rule-fc2b8e503874d"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L434)

<a id="rule-689245c7e316e"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L434)

<a id="rule-450d45881c8af"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L434)

<a id="rule-6e909b02f427c"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L476)

<a id="rule-e7190d7b33c9d"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L476)

<a id="rule-1ebe1deec48d8"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L476)

<a id="rule-5f9601ee80224"></a> `::operator()`。cluster 配置 `cluster_size` 取 `size(ClusterShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L391)

<a id="rule-8df576698ae8a"></a> `::operator()`。cluster 配置 `cluster_size` 取 `size(ClusterShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L485)

<a id="rule-9d82eadb21e9d"></a> `::operator()`。cluster 配置 `cluster_size` 取 `size(ClusterShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L390)

<a id="rule-2d8e1ddc47016"></a> `::operator()`。cluster 配置 `cluster_size` 取 `size(ClusterShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L391)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
