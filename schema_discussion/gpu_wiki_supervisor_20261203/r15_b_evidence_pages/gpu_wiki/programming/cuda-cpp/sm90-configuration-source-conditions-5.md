# SM90 · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2b07947ef3f60"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L314)

<a id="rule-6457f3db76306"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L257)

<a id="rule-fdd08ba857217"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L375)

<a id="rule-bfe18c7ba812b"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L375)

<a id="rule-aef1fbb23cf2c"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L357)

<a id="rule-607d4359aef64"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L357)

<a id="rule-4f6c642d53db6"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L356)

<a id="rule-0ac87d9255459"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L369)

<a id="rule-d314d3e2c3a8b"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L387)

<a id="rule-13f0c88fac356"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L387)

<a id="rule-23b4c9d9bf6b0"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L369)

<a id="rule-e7562b386079e"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L368)

<a id="rule-ddaea293d7b4e"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L314)

<a id="rule-86d4e0bd0674d"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L316)

<a id="rule-857374a606831"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L316)

<a id="rule-75a5308477727"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L282)

<a id="rule-cb14d876a8689"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L300)

<a id="rule-f1c0af62731a7"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L358)

<a id="rule-512f9e4836cb1"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L370)

<a id="rule-a4479c668d128"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L315)

<a id="rule-7d9422274d038"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L314)

<a id="rule-ca188a5673d20"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L240)

<a id="rule-328fcefdf9706"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L376)

<a id="rule-f086b4d9b1617"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L376)

<a id="rule-d0ea4ec987c50"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L358)

<a id="rule-51c8693b0f4cd"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L358)

<a id="rule-a7ffe8e0f881a"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L357)

<a id="rule-247c21a36893a"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L370)

<a id="rule-c0b7064b2bb78"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L388)

<a id="rule-ac0b02fc81c8d"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L388)

<a id="rule-d89e0cfb6fad2"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L370)

<a id="rule-20967e14a85f6"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L369)

<a id="rule-437178e55e1da"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L315)

<a id="rule-edb406380247d"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L317)

<a id="rule-7d5df6af52e76"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L317)

<a id="rule-7dee5e4b7fe90"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L283)

<a id="rule-b74e35f681c31"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L301)

<a id="rule-97c960c3cdfe1"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L313)

<a id="rule-cac4d780c61f4"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L315)

<a id="rule-682f886535cda"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L316)

<a id="rule-d928658b58e45"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L292)

<a id="rule-cdf6cc382b9c6"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L316)

<a id="rule-35002d5722f0d"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L240)

<a id="rule-339167812fc10"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L239)

<a id="rule-02e4d8a74e4d6"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L242)

<a id="rule-6df904ddfa395"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L242)

<a id="rule-e3995c7461ef2"></a> `::is_use_rmem_A`。缩放项 `HasScales` 取 `cute::is_tuple<MaybeTupleElementA>::value ^ cute::is_tuple<MaybeTupleElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L336)

<a id="rule-fbe9e9296fefd"></a> `::is_use_rmem_A`。缩放项 `HasScales` 取 `cute::is_tuple<MaybeTupleElementA>::value ^ cute::is_tuple<MaybeTupleElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L400)

<a id="rule-7cdf57fc8d3f6"></a> `::is_use_rmem_A`。分支 `条件分支 (cute::is_tuple_v<MaybePairLayoutA> and cute::is_tuple_v<MaybePairLayoutB>)，前项的 else 分支`。缩放项 `HasScales` 取 `cute::is_tuple<MaybeTupleElementA>::value ^ cute::is_tuple<MaybeTupleElementB>::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L410)

<a id="rule-80de4a63e91cd"></a> `::is_use_rmem_A`。分支 `条件分支 (cute::is_tuple_v<MaybePairLayoutA> and cute::is_tuple_v<MaybePairLayoutB>)，前项的 else 分支`。缩放项 `HasScales` 取 `cute::is_tuple<MaybeTupleElementA>::value ^ cute::is_tuple<MaybeTupleElementB>::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L423)

<a id="rule-b39f01c6daa67"></a> `::is_use_rmem_A`。分支 `条件分支 (cute::is_tuple_v<MaybePairLayoutA> and cute::is_tuple_v<MaybePairLayoutB>)，前项的 else 分支`。缩放项 `HasScales` 取 `cute::is_tuple<MaybeTupleElementA>::value ^ cute::is_tuple<MaybeTupleElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L416)

<a id="rule-4cd68981c2d74"></a> `::is_use_rmem_A`。分支 `条件分支 (cute::is_tuple_v<MaybePairLayoutA> and cute::is_tuple_v<MaybePairLayoutB>)，前项的 else 分支`。缩放项 `HasScales` 取 `cute::is_tuple<MaybeTupleElementA>::value ^ cute::is_tuple<MaybeTupleElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L429)

<a id="rule-09ddc0edb4433"></a> `::is_use_rmem_A`。分支 `条件分支 (cute::is_tuple_v<MaybePairLayoutA> and cute::is_tuple_v<MaybePairLayoutB>)，前项的 else 分支`。缩放项 `HasScales` 取 `cute::is_tuple<MaybeTupleElementA>::value ^ cute::is_tuple<MaybeTupleElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L410)

<a id="rule-ce194843d3b38"></a> `::is_use_rmem_A`。分支 `条件分支 (cute::is_tuple_v<MaybePairLayoutA> and cute::is_tuple_v<MaybePairLayoutB>)，前项的 else 分支`。缩放项 `HasScales` 取 `cute::is_tuple<MaybeTupleElementA>::value ^ cute::is_tuple<MaybeTupleElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L423)

<a id="rule-55e5b68deb2a4"></a> `::is_warpspecialized_transpose_B`。warp 数 `IsWarpSpecializedTransposeB` 取 `!IsInputSizeTwoBytes && IsLayoutAmnBmn && IsWarpSpecialized`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L148)

<a id="rule-de0ceb56af513"></a> `::is_warpspecialized_transpose_B`。warp 数 `IsWarpSpecializedTransposeB` 取 `!IsInputSizeTwoBytes && IsLayoutAmnBmn && IsWarpSpecialized`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L187)

<a id="rule-24b76d2438c3e"></a> `::is_warpspecialized_transpose_B`。warp 数 `IsWarpSpecializedTransposeB` 取 `!IsInputSizeTwoBytes && IsLayoutAmnBmn && IsWarpSpecialized`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L180)

<a id="rule-378c0adb6f2be"></a> `::is_warpspecialized_transpose_B`。warp 数 `IsWarpSpecializedTransposeB` 取 `!IsInputSizeTwoBytes && IsLayoutAmnBmn && IsWarpSpecialized`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L187)

<a id="rule-8a1391654d91a"></a> `::kernel_mha`。分支 `编译分支 !(IS_MLA)`。MMA 组织 `gmmaInstK` 取 `gmma::instK<MathElem>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L764)

<a id="rule-378af561bd5c6"></a> `::kernel_mha`。分支 `编译分支 !(IS_MLA)`。warp 数 `nbMathWarps` 取 `gemm0NbWarps + gemm1NbWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1444)

<a id="rule-bd4f22fbfdc4f"></a> `::kernel_mha`。分支 `编译分支 !(IS_MLA)`。尺寸 `tileSize` 取 `gemm0CtaTileNbTokens`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L663)

<a id="rule-ae44124975dda"></a> `::kernel_mha`。分支 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)`。MMA 组织 `nbGmmaInstK` 取 `exactDiv(cacheHeadPartElems, gmmaInstK)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L831)

<a id="rule-ef9006fba993c"></a> `::kernel_mha`。分支 `编译分支 !(IS_MLA)，条件分支 (warpIdx.z == 0)`。MMA 组织 `nbGmmaInstM` 取 `exactDiv(gemm0CtaTileNbTokens, gmma::instM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L773)

<a id="rule-953e01e722e55"></a> `::kernel_mha`。分支 `编译分支 !(IS_MLA)，条件分支 (wid < nbMathWarps)`。warp 配置 `headsPerWarp` 取 `divUp(ctaNbValidQHeads, nbMathWarps)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1459)

<a id="rule-65fa1fe54e540"></a> `::launch_gemm_bf16xfp32_kernel`。访存 swizzle `kBlockSwizzle` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L418)

<a id="rule-1f8d0e4317cc9"></a> `::launch_smallm_bf16_dim128_static_splitk_kernel`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L119)

<a id="rule-aecb4180da353"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernel`。warp 数 `kCombineWarps` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L182)

<a id="rule-bc72a3a0edd8e"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernel`。参与组或分组 `kWarpGroupN` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L58)

<a id="rule-53faea663a136"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernel`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L132)

<a id="rule-e532fbda4c248"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernel`。缩放项 `kScaleByteSize` 取 `sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L85)

<a id="rule-d698bba726768"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernel`。缩放项 `kTileScale` 取 `kTileK / sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L106)

<a id="rule-117da990bf7cf"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernel`。缩放项 `num_scale_per_row` 取 `num_dim_qk / kScaleByteSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L86)

<a id="rule-d58d80b1de4f3"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernel`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L154)

<a id="rule-849a8fe69a6b2"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernel`。缩放项 `kScaleByteSize` 取 `sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L93)

<a id="rule-3853ed70343b7"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernel`。缩放项 `kTileScale` 取 `kTileK / sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L122)

<a id="rule-0496dc9676fc7"></a> `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernel`。缩放项 `num_scale_per_row` 取 `num_dim_qk / kScaleByteSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L94)

<a id="rule-c9ca5303ecd47"></a> `::launch_smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernel`。warp 数 `kCombineWarps` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L166)

<a id="rule-91446a41dbad8"></a> `::launch_smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernel`。参与组或分组 `kWarpGroupN` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L58)

<a id="rule-2db47db93ae53"></a> `::launch_smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernel`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L118)

<a id="rule-b00b9e79086c1"></a> `::launch_smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernel`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L139)

<a id="rule-ded8fa08fbfd7"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L637)

<a id="rule-c8f7346e7cfa1"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L637)

<a id="rule-9abaaa7133d37"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L642)

<a id="rule-ccdbef34d621f"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L380)

<a id="rule-db8096211d02c"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L738)

<a id="rule-f5cc281ea98c7"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L726)

<a id="rule-02581e35bb479"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L726)

<a id="rule-809a5a3e82259"></a> `::load`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_load_k` 取 `*k_tile_iter / mainloop_params.reload_factor`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L799)

<a id="rule-b655a188fd63a"></a> `::load`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_load_k` 取 `*k_tile_iter / mainloop_params.reload_factor`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L799)

<a id="rule-c1c593c8d3808"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L396)

<a id="rule-f72732f278718"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L708)

<a id="rule-1a6a7f3668e5d"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L311)

<a id="rule-b3a07e89f1044"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized_fp8.hpp#L329)

<a id="rule-5b095359ca6cf"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L716)

<a id="rule-03993d3dc62a8"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L566)

<a id="rule-0def8524469fa"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L549)

<a id="rule-be4ff2f3e6134"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L566)

<a id="rule-987a8d4db9f9e"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L477)

<a id="rule-e8b54aa858e24"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L476)

<a id="rule-669824f711ed3"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L474)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
