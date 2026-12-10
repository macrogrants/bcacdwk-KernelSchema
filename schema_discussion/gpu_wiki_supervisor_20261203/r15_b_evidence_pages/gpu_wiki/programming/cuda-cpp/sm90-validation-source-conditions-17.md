# SM90 · 输入与测试条件（17）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-06ed6239126f7"></a> 测试要求 `status` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L245)

<a id="rule-a6af1e4fde20c"></a> 测试要求 `status` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L245)

<a id="rule-6818f9fe57e51"></a> `::warpgroup_fence_operand`。测试失败的条件是该谓词不成立：`is_static<Layout>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L45)

<a id="rule-ad36aa875cb86"></a> `::warpgroup_fence_operand`。测试失败的条件是该谓词不成立：`is_static<Layout>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L50)

<a id="rule-11dfde7f3127c"></a> `::warpgroup_fence_operand`。测试失败的条件是该谓词不成立：`is_static<Layout>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L50)

<a id="rule-0493721148737"></a> `::warpgroup_fence_operand`。测试失败的条件是该谓词不成立：`is_static<Layout>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L50)

<a id="rule-e77268cb117d1"></a> `::warpgroup_fence_operand`。分支 `条件分支 (is_same_v<typename Engine::value_type, float>)，前项的 else 分支`。测试失败的条件是该谓词不成立：`is_rmem<Engine>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L54)

<a id="rule-837b00730579b"></a> `::warpgroup_fence_operand`。分支 `条件分支 (is_same_v<typename Engine::value_type, float>)，前项的 else 分支`。测试失败的条件是该谓词不成立：`is_rmem<Engine>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L59)

<a id="rule-6bcd13bca1763"></a> `::warpgroup_fence_operand`。分支 `条件分支 (is_same_v<typename Engine::value_type, float>)，前项的 else 分支`。测试失败的条件是该谓词不成立：`is_rmem<Engine>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L59)

<a id="rule-70ec41bd07c76"></a> `::warpgroup_fence_operand`。分支 `条件分支 (is_same_v<typename Engine::value_type, float>)，前项的 else 分支`。测试失败的条件是该谓词不成立：`is_rmem<Engine>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L59)

<a id="rule-534dbbca685cb"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_f32_align16_blockwise / 128x128x128_1x1x1_1x128x128_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L266)

<a id="rule-fc69cfb9bd58d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_f32_align16_blockwise / 128x128x128_1x1x1_1x1x128_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L278)

<a id="rule-f36b0fc256339"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_f32_align16_blockwise / 128x128x128_1x1x1_1x128x128_k_maj_k_maj_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L291)

<a id="rule-37612357ddcad"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_f32_align16_blockwise / 128x128x128_1x1x1_1x128x128_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L266)

<a id="rule-a9f5289bbd186"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_f32_align16_blockwise / 128x128x128_1x1x1_1x1x128_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L278)

<a id="rule-a3528260f42a9"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_f32_align16_blockwise / 128x128x128_1x1x1_1x128x128_k_maj_k_maj_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L291)

<a id="rule-b4e72f6aa390c"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_data_parallel( 4, 4, tile_shape, cluster_shape, 16)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L314)

<a id="rule-edb970646e93b"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_data_parallel( 4, 4, tile_shape, cluster_shape, 16)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L314)

<a id="rule-c94cdf035a1c8"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_data_parallel( 8, 27, tile_shape, cluster_shape, 108)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L316)

<a id="rule-bba6218f2e08b"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_data_parallel( 8, 27, tile_shape, cluster_shape, 108)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L316)

<a id="rule-d3d44c59b9ec4"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_data_parallel( 16, 4, tile_shape, cluster_shape, 64)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L315)

<a id="rule-28d20dd875dcc"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_data_parallel( 16, 4, tile_shape, cluster_shape, 64)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L315)

<a id="rule-498f662ebae83"></a> `SM90_Device_Gemm_stream_k_scheduler / 128x128x64_2x1x1`。测试要求 `test_scheduler({128, 512, 2048, 1}, tile_shape, cluster_shape, 114)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L333)

<a id="rule-6c61ca459fd7a"></a> `SM90_Device_Gemm_stream_k_scheduler / 128x128x64_2x1x1`。测试要求 `test_scheduler({128, 512, 2048, 1}, tile_shape, cluster_shape, 114)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L333)

<a id="rule-309b6b6ea69ca"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_stream_k(tile_shape, cluster_shape, 16)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L319)

<a id="rule-59ef0a118f459"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_stream_k(tile_shape, cluster_shape, 16)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L319)

<a id="rule-056cc8fe7242e"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_stream_k(tile_shape, cluster_shape, 64)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L320)

<a id="rule-43d81c38e57d5"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_stream_k(tile_shape, cluster_shape, 64)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L320)

<a id="rule-f0384a325aa2f"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_stream_k(tile_shape, cluster_shape, 108)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L321)

<a id="rule-55e3d3fdfbbf0"></a> `SM90_Device_Gemm_stream_k_scheduler / 256x128x64_2x1x1`。测试要求 `test_stream_k(tile_shape, cluster_shape, 108)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L321)

<a id="rule-7bbe24cb6f1ee"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<TensorEAtom>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L327)

<a id="rule-b2e09f40842a4"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<TensorEAtom>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L327)

<a id="rule-b8d51a4af23bb"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<TensorEAtom>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L326)

<a id="rule-77520372b610a"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<TensorEAtom>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L327)

<a id="rule-137c247bbaafe"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<TensorEAtom>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L327)

<a id="rule-ed2d93186da82"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cACsAC_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L329)

<a id="rule-35131e1fefb10"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cACsAC_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L329)

<a id="rule-77d38ffb75cb9"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cACsAC_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L328)

<a id="rule-b1c229583f040"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cACsAC_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L329)

<a id="rule-8cc47c5e0393f"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cACsAC_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L329)

<a id="rule-ebba9c2f0275e"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cAsA_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L328)

<a id="rule-c592f0db2cca8"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cAsA_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L328)

<a id="rule-853aa24a6a25f"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cAsA_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L327)

<a id="rule-cb70cd3daad26"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cAsA_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L328)

<a id="rule-4597a411a4e2b"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cAsA_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L328)

<a id="rule-8201d08d25a02"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cEsE_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L330)

<a id="rule-2cf9a58ce31b7"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cEsE_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L330)

<a id="rule-32d5c75cb14b5"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cEsE_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L329)

<a id="rule-eb8f7faccb800"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cEsE_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L330)

<a id="rule-1bd81dd0662e0"></a> `MetadataOneChunk2to4`。测试失败的条件是该谓词不成立：`cute::is_static_v<cEsE_layout>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L330)

<a id="rule-2b45c7b4b2074"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`ElementEBitsPerChunk == 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L86)

<a id="rule-87a32b42ebd72"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`ElementEBitsPerChunk == 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L86)

<a id="rule-b5777bf354405"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`ElementEBitsPerChunk == 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L85)

<a id="rule-86a7b04daa724"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`ElementEBitsPerChunk == 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L86)

<a id="rule-1de5b2dc5c1e3"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`ElementEBitsPerChunk == 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L86)

<a id="rule-dd99d67e335b5"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`cute::is_same_v<ElementEChunk, cute::uint4_t>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L88)

<a id="rule-d647f1ed69141"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`cute::is_same_v<ElementEChunk, cute::uint4_t>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L88)

<a id="rule-15e8d39c7e8a1"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`cute::is_same_v<ElementEChunk, cute::uint4_t>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L87)

<a id="rule-521e61b6830b4"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`cute::is_same_v<ElementEChunk, cute::uint4_t>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L88)

<a id="rule-c42e888a6df06"></a> `SM90StructuredSparseCompressor`。测试失败的条件是该谓词不成立：`cute::is_same_v<ElementEChunk, cute::uint4_t>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L88)

<a id="rule-9c2e4c4450bed"></a> `can_tile_desc_use_shmem_in_epilogue`。返回 `False` 的分支条件为 `shmem_bits_total` 大于 `2 ** 20`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L431)

<a id="rule-6fd982cf538e9"></a> `can_tile_desc_use_shmem_in_epilogue`。返回 `False` 的分支条件为 `shmem_bits_total` 大于 `2 ** 20`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L438)

<a id="rule-c40807d47f5c6"></a> `can_tile_desc_use_shmem_in_epilogue`。返回 `False` 的分支条件为 `shmem_bits_total` 大于 `2 ** 20`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L438)

<a id="rule-1cd7367495404"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `alpha.shape[1]` 不等于 `num_sab_heads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3904)

<a id="rule-2b551f7e24d3f"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `beta.shape[1]` 不等于 `num_sab_heads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3908)

<a id="rule-1dff4275389b3"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `cp_chunk_len % 64` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3888)

<a id="rule-50e75a81f965b"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `cu_seqlens.dtype` 不等于 `torch.int64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3890)

<a id="rule-a455c00456a9a"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `max_seqlen` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3856)

<a id="rule-623b1e589b734"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `max_seqlen` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3854)

<a id="rule-ca47e2f891af3"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `o.shape[1]` 不等于 `num_sab_heads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3900)

<a id="rule-5989462a03e27"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `q.dtype` 不属于 `(torch.float16, torch.bfloat16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3930)

<a id="rule-cbe5c62f343fd"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `q.ndim` 不等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3867)

<a id="rule-18a8dd4eaeca2"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `q.shape[-1]` 不等于 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3928)

<a id="rule-ae856d6076252"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `state.shape` 不等于 `expected_state_shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3920)

<a id="rule-68957396a0ab6"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`_FullyFusedDeltaRuleSm90.can_implement(num_q_heads, num_k_heads, num_v_heads, d, q.element_size())`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3914)

<a id="rule-b66433492a387"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`cu_seqlens.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3894)

<a id="rule-ae66cc6de1baf"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`tensor.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3959)

<a id="rule-180a416421dbe"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`alpha.dtype` 不等于 `torch.float32`） 或 （`beta.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3939)

<a id="rule-66b15e8a32ad9"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`alpha.ndim` 不等于 `2`） 或 （`alpha.shape[0]` 不等于 `q.shape[0]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3880)

<a id="rule-80696c53fbb97"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`beta.ndim` 不等于 `2`） 或 （`beta.shape[0]` 不等于 `q.shape[0]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3884)

<a id="rule-c39991d023f8f"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`initial_state` 对象不同于 `None`） 且 （`initial_state.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3943)

<a id="rule-eba0bcdb226a0"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`initial_state` 对象不同于 `None`） 且 （`initial_state.shape` 不等于 `expected_state_shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3924)

<a id="rule-7a927c41493fe"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`k.dtype` 不等于 `q.dtype`） 或 （`v.dtype` 不等于 `q.dtype`） 或 （`o.dtype` 不等于 `q.dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3934)

<a id="rule-046e3cdc7eac7"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`k.ndim` 不等于 `3`） 或 （`v.ndim` 不等于 `3`） 或 （`o.ndim` 不等于 `3`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3871)

<a id="rule-69d4320f06d1c"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`k.shape[0]` 不等于 `q.shape[0]`） 或 （`v.shape[0]` 不等于 `q.shape[0]`） 或 （`o.shape[0]` 不等于 `q.shape[0]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3876)

<a id="rule-5cd9995d15e82"></a> `cp_delta_rule_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`k.shape[2]` 不等于 `q.shape[2]`） 或 （`v.shape[2]` 不等于 `q.shape[2]`） 或 （`o.shape[2]` 不等于 `q.shape[2]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3878)

<a id="rule-b104efc596f13"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`cp_chunk_len` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2316)

<a id="rule-94c53db2fcbd4"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`cu_seqlens.dtype` 不等于 `torch.int64`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2318)

<a id="rule-3047eb5b1ac51"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`expected_chunks` 不等于 `total_cp_chunks`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2325)

<a id="rule-f842e493c8d2e"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`initial_state` 对象不同于 `None`） 且 （`initial_state.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2301)

<a id="rule-1d04fea2692c1"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`initial_state` 对象不同于 `None`） 且 （`initial_state.shape` 不等于 `(cu_seqlens.shape[0] - 1, local_transfer.shape[1], 128, 128)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2296)

<a id="rule-7c2bf3fb15f56"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`local_state.shape` 不等于 `local_transfer.shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2276)

<a id="rule-e6c410a729847"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`local_transfer.ndim` 不等于 `4`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2271)

<a id="rule-4debfcc1f2792"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`local_transfer.shape[-2:]` 不等于 `(128, 128)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2281)

<a id="rule-0e073964b105d"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （以下条件不成立（`cu_seqlens.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2330)

<a id="rule-83ff8b4c63552"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （以下条件不成立（`tensor.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2312)

<a id="rule-67b377c9f7791"></a> `cp_delta_rule_fixup_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`local_transfer.dtype` 不等于 `torch.float32`） 或 （`local_state.dtype` 不等于 `torch.float32`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2285)

<a id="rule-c154838876f3a"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `max_seqlen` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1639)

<a id="rule-8002f8229da50"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`cp_chunk_len % 64` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1628)

<a id="rule-a7f4dd9c92896"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`cu_seqlens.dtype` 不等于 `torch.int64`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1632)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
