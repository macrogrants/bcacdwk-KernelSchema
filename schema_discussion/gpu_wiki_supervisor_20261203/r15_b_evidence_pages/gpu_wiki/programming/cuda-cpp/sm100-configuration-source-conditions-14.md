# SM100 · 内核配置如何取值（14）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ed7a44ce805ca"></a> `::sm100_cluster_shape_to_tma_atom_A`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L201)

<a id="rule-624f9460682b5"></a> `::sm100_cluster_shape_to_tma_atom_A`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L201)

<a id="rule-d5fed81c6dfc6"></a> `::sm100_cluster_shape_to_tma_atom_A`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L201)

<a id="rule-738c82fd283d5"></a> `::sm100_cluster_shape_to_tma_atom_A`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L201)

<a id="rule-75dd72428723b"></a> `::sm100_cluster_shape_to_tma_atom_A`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L210)

<a id="rule-4dad5ff87daf7"></a> `::sm100_cluster_shape_to_tma_atom_A`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L201)

<a id="rule-b39f7caad813b"></a> `::sm100_cluster_shape_to_tma_atom_B`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L237)

<a id="rule-128c7c90b3a20"></a> `::sm100_cluster_shape_to_tma_atom_B`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L237)

<a id="rule-4ce9bdadf0cce"></a> `::sm100_cluster_shape_to_tma_atom_B`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L237)

<a id="rule-71d538bf919a3"></a> `::sm100_cluster_shape_to_tma_atom_B`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L237)

<a id="rule-6fcac6f76745e"></a> `::sm100_cluster_shape_to_tma_atom_B`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L246)

<a id="rule-7562cc077fb4d"></a> `::sm100_cluster_shape_to_tma_atom_B`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L237)

<a id="rule-33788828953ff"></a> `::sm100_cluster_shape_to_tma_atom_SFB`。分支 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L278)

<a id="rule-26e86c83f3408"></a> `::sm100_cluster_shape_to_tma_atom_SFB`。分支 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L278)

<a id="rule-f23aa21e69cf3"></a> `::sm100_cluster_shape_to_tma_atom_SFB`。分支 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L278)

<a id="rule-292ba705eab5d"></a> `::sm100_cluster_shape_to_tma_atom_SFB`。分支 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L278)

<a id="rule-2cec607227c5d"></a> `::sm100_cluster_shape_to_tma_atom_SFB`。分支 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L278)

<a id="rule-aaafff623bb79"></a> `::sm100_compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(MainloopPipelineStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L90)

<a id="rule-5fbc367b69d7a"></a> `::sm100_compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(MainloopPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L90)

<a id="rule-f2ec7b525dac4"></a> `::sm100_compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(MainloopPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L90)

<a id="rule-a02a84bbb3d5b"></a> `::sm100_compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(MainloopPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L90)

<a id="rule-523b5bccbb72d"></a> `::sm100_compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(MainloopPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L90)

<a id="rule-f7535a57f688c"></a> `::sm100_compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(MainloopPipelineStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L90)

<a id="rule-ec951c4ebd5df"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L79)

<a id="rule-aaf37cf2784bc"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L82)

<a id="rule-c46e0d7b6dd53"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L79)

<a id="rule-5a317e3ed2e80"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L79)

<a id="rule-f0728a702844b"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L79)

<a id="rule-9f706bf1f1378"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L79)

<a id="rule-2970697784752"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L79)

<a id="rule-c94f51594ecab"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L80)

<a id="rule-8b1bd31a5db43"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L83)

<a id="rule-502a577a1fd9a"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L80)

<a id="rule-a908e17f15af0"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L80)

<a id="rule-162509162c03e"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L80)

<a id="rule-8f4547b69b4b1"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L80)

<a id="rule-b6f8e023452c4"></a> `::sm100_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L80)

<a id="rule-16d159104a2fb"></a> `::sm100_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `cutlass::round_up(sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage), 128)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L76)

<a id="rule-8f696c75709b2"></a> `::sm100_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `cutlass::round_up(sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage), 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L76)

<a id="rule-36860136b12a8"></a> `::sm100_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `cutlass::round_up(sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage), 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L76)

<a id="rule-154bad75a7df8"></a> `::sm100_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L79)

<a id="rule-530de1c00a4c4"></a> `::sm100_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L76)

<a id="rule-b2648bd4fb61e"></a> `::sm100_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L76)

<a id="rule-86aaa817a8245"></a> `::sm100_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L76)

<a id="rule-307f9b9656e0c"></a> `::sm100_compute_stage_count_or_override_blockscaled_mixed_tma_cpasync`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L80)

<a id="rule-6a912594e5050"></a> `::sm100_compute_stage_count_or_override_blockscaled_mixed_tma_cpasync`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L80)

<a id="rule-fa3366cd977f6"></a> `::sm100_compute_stage_count_or_override_blockscaled_mixed_tma_cpasync`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L80)

<a id="rule-b24b0307b1231"></a> `::sm100_compute_stage_count_or_override_blockscaled_mixed_tma_cpasync`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L80)

<a id="rule-b33b7f773663e"></a> `::sm100_compute_stage_count_or_override_blockscaled_mixed_tma_cpasync`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L81)

<a id="rule-0baefecdf79ff"></a> `::sm100_compute_stage_count_or_override_blockscaled_mixed_tma_cpasync`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L81)

<a id="rule-2cb6a690aee62"></a> `::sm100_compute_stage_count_or_override_blockscaled_mixed_tma_cpasync`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L81)

<a id="rule-6967ab041adbf"></a> `::sm100_compute_stage_count_or_override_blockscaled_mixed_tma_cpasync`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L81)

<a id="rule-c43101dc0a347"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfa_bytes` 取 `cute::size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L101)

<a id="rule-68d6bd7532c17"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfa_bytes` 取 `cute::size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L101)

<a id="rule-76b39ed1e1387"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfa_bytes` 取 `cute::size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L101)

<a id="rule-41bf8f4ae9b9d"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfa_bytes` 取 `cute::size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L99)

<a id="rule-dda2e666a0853"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfb_bytes` 取 `cute::size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L102)

<a id="rule-955f15a7b77dd"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfb_bytes` 取 `cute::size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L102)

<a id="rule-7ad9c4998c260"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfb_bytes` 取 `cute::size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L102)

<a id="rule-0b79d0adf7fea"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。scale factor 配置 `stage_sfb_bytes` 取 `cute::size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L100)

<a id="rule-33d9aa65e909d"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。共享内存配置 `EpilogueSharedStorage` 取 `carveout_bytes`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L113)

<a id="rule-b585fbd2ecebc"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。共享内存配置 `EpilogueSharedStorage` 取 `carveout_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L113)

<a id="rule-e4f3e89d948a9"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。共享内存配置 `EpilogueSharedStorage` 取 `carveout_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L113)

<a id="rule-1c4114ca03e6b"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。共享内存配置 `EpilogueSharedStorage` 取 `carveout_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L111)

<a id="rule-4812c8a6b5f13"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。流水模式 `MainloopPipelineStorage_per_Stage_aligned` 取 `static_cast<int>(cutlass::round_up(sizeof(cutlass::arch::ClusterBarrier) * 2, 16))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L94)

<a id="rule-771af7e1a8fe5"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。流水模式 `MainloopPipelineStorage_per_Stage_aligned` 取 `static_cast<int>(cutlass::round_up(sizeof(cutlass::arch::ClusterBarrier) * 2, 16))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L94)

<a id="rule-f6aa86a3c953a"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。流水模式 `MainloopPipelineStorage_per_Stage_aligned` 取 `static_cast<int>(cutlass::round_up(sizeof(cutlass::arch::ClusterBarrier) * 2, 16))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L94)

<a id="rule-611d4ad741dbc"></a> `::sm100_compute_stage_count_or_override_blockscaled_sparse`。流水模式 `MainloopPipelineStorage_per_Stage_aligned` 取 `static_cast<int>(cutlass::round_up(sizeof(cutlass::arch::ClusterBarrier) * 2, 16))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L92)

<a id="rule-a95ff5eced734"></a> `::sm100_compute_stage_count_or_override_blockwise`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementScalar>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L101)

<a id="rule-34f289ae7053e"></a> `::sm100_compute_stage_count_or_override_blockwise`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementScalar>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L101)

<a id="rule-dcde6382acefd"></a> `::sm100_compute_stage_count_or_override_blockwise`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementScalar>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L101)

<a id="rule-44b6402a3e601"></a> `::sm100_compute_stage_count_or_override_blockwise`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementScalar>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L101)

<a id="rule-da72ddda1048a"></a> `::sm100_compute_stage_count_or_override_blockwise`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementScalar>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L101)

<a id="rule-e498b3de2b499"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。共享内存配置 `SmemCapacityAfterMma2AccumCarveout` 取 `CapacityBytes - (carveout_bytes + AccumulatorStageCount * 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L70)

<a id="rule-d7143be632436"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。共享内存配置 `SmemCapacityAfterMma2AccumCarveout` 取 `CapacityBytes - (carveout_bytes + AccumulatorStageCount * 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L72)

<a id="rule-9c9b4909f3661"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。共享内存配置 `SmemCapacityAfterMma2AccumCarveout` 取 `CapacityBytes - (carveout_bytes + AccumulatorStageCount * 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L72)

<a id="rule-1639039cd68c3"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。共享内存配置 `SmemCapacityAfterMma2AccumCarveout` 取 `CapacityBytes - (carveout_bytes + AccumulatorStageCount * 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L72)

<a id="rule-0fae5a776e39f"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L88)

<a id="rule-7a73c91139084"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L82)

<a id="rule-e32832a2af232"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L88)

<a id="rule-3e9a5848efa2e"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L84)

<a id="rule-64afd92c5fa12"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L84)

<a id="rule-9eb583fb377da"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L84)

<a id="rule-fbcdf92aed828"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L97)

<a id="rule-464ad25944514"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L90)

<a id="rule-67e5b98c15178"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L97)

<a id="rule-824051489f6e7"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L92)

<a id="rule-6c5c64c9f2968"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L92)

<a id="rule-db3e3f0eec907"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L92)

<a id="rule-476e7d40ef912"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? (((TmemAccWordsPerDP * ComplexComponent == 128) ? 2 : 3) * ComplexComponent) : (512 / TmemAccWordsPerDP)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L68)

<a id="rule-cc3def25ac5fa"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? (((TmemAccWordsPerDP * ComplexComponent == 128) ? 2 : 3) * ComplexComponent) : (TmemColumns / TmemAccWordsPerDP)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L73)

<a id="rule-5566a3ea20d4d"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? (((TmemAccWordsPerDP * ComplexComponent == 128) ? 2 : 3) * ComplexComponent) : (TmemColumns / TmemAccWordsPerDP)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L73)

<a id="rule-0ce943456980a"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? (((TmemAccWordsPerDP * ComplexComponent == 128) ? 2 : 3) * ComplexComponent) : (TmemColumns / TmemAccWordsPerDP)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L70)

<a id="rule-cac7ea78accd1"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? (((TmemAccWordsPerDP * ComplexComponent == 128) ? 2 : 3) * ComplexComponent) : (TmemColumns / TmemAccWordsPerDP)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L70)

<a id="rule-476d52ede3b11"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? (((TmemAccWordsPerDP * ComplexComponent == 128) ? 2 : 3) * ComplexComponent) : (TmemColumns / TmemAccWordsPerDP)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L70)

<a id="rule-bfc7baefdbe4e"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L103)

<a id="rule-ebaebbb30cab9"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L96)

<a id="rule-fce343b5d6b24"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L103)

<a id="rule-898fc3287f4a2"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L98)

<a id="rule-0666dc19fcd7a"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L98)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
