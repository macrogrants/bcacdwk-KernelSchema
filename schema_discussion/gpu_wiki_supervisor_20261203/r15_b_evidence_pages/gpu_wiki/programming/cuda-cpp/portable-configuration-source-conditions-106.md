# PORTABLE · 内核配置如何取值（106）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-382a8fe71db38"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_k_fallback` 取 `1 if enable_fallback_cluster else cluster_shape_k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L796)

<a id="rule-3b71125e279d9"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_m_fallback` 取 `ctas_per_mma_instruction if dynamic_cluster else cluster_shape_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L792)

<a id="rule-db64f8b9559f1"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_m_fallback` 取 `ctas_per_mma_instruction if dynamic_cluster else cluster_shape_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L721)

<a id="rule-4f5c4f3c17a74"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_m_fallback` 取 `ctas_per_mma_instruction if dynamic_cluster else cluster_shape_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L737)

<a id="rule-54d6adb1d4efe"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_m_fallback` 取 `ctas_per_mma_instruction if dynamic_cluster else cluster_shape_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L737)

<a id="rule-3f125a8c02c83"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_m_fallback` 取 `ctas_per_mma_instruction if dynamic_cluster else cluster_shape_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L738)

<a id="rule-733067490b49a"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_m_fallback` 取 `ctas_per_mma_instruction if enable_fallback_cluster else cluster_shape_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L794)

<a id="rule-cb1d6952813b3"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_n_fallback` 取 `1 if dynamic_cluster else cluster_shape_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L793)

<a id="rule-b8e8a7a236ee8"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_n_fallback` 取 `1 if dynamic_cluster else cluster_shape_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L722)

<a id="rule-c2fc32df24c61"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_n_fallback` 取 `1 if dynamic_cluster else cluster_shape_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L738)

<a id="rule-e67b428ca3f33"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_n_fallback` 取 `1 if dynamic_cluster else cluster_shape_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L738)

<a id="rule-8d87ddb015d8a"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_n_fallback` 取 `1 if dynamic_cluster else cluster_shape_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L739)

<a id="rule-2d6d91b329b0f"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_n_fallback` 取 `1 if enable_fallback_cluster else cluster_shape_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L795)

<a id="rule-65fc8b373a6b9"></a> `emit_gemm_kernel_testlist`。cluster 配置 `dynamic_cluster_flag` 取 `'Y' if kernel_features[hashed_kernel_name]['is_support_dynamic_cluster'] else 'N'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L877)

<a id="rule-2319a4f6b9f34"></a> `emit_gemm_kernel_testlist`。cluster 配置 `dynamic_cluster_flag` 取 `'Y' if kernel_features[hashed_kernel_name]['is_support_dynamic_cluster'] else 'N'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L802)

<a id="rule-cc3f03c029520"></a> `emit_gemm_kernel_testlist`。cluster 配置 `dynamic_cluster_flag` 取 `'Y' if kernel_features[hashed_kernel_name]['is_support_dynamic_cluster'] else 'N'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L879)

<a id="rule-1cd831538abed"></a> `emit_gemm_kernel_testlist`。cluster 配置 `dynamic_cluster_flag` 取 `'Y' if kernel_features[hashed_kernel_name]['is_support_dynamic_cluster'] else 'N'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L822)

<a id="rule-248c658f966d9"></a> `emit_gemm_kernel_testlist`。cluster 配置 `dynamic_cluster_flag` 取 `'Y' if kernel_features[hashed_kernel_name]['is_support_dynamic_cluster'] else 'N'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L822)

<a id="rule-c8bee9e5e691b"></a> `emit_gemm_kernel_testlist`。cluster 配置 `dynamic_cluster_flag` 取 `'Y' if kernel_features[hashed_kernel_name]['is_support_dynamic_cluster'] else 'N'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L823)

<a id="rule-90b7fb220d70e"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。MMA 组织 `ctas_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L678)

<a id="rule-268e940e5e90a"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。MMA 组织 `ctas_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L615)

<a id="rule-c75680893e8e0"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。MMA 组织 `ctas_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L678)

<a id="rule-fe234bc963f89"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。MMA 组织 `ctas_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L623)

<a id="rule-a25c3d39ab37a"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。MMA 组织 `ctas_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L623)

<a id="rule-d0a609b7056b8"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。MMA 组织 `ctas_per_mma_instruction` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L624)

<a id="rule-713c434289d82"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。cluster 配置 `valid_cluster_shapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L679)

<a id="rule-1f4db1b997990"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。cluster 配置 `valid_cluster_shapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L616)

<a id="rule-9f0f20217d9ba"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。cluster 配置 `valid_cluster_shapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L679)

<a id="rule-3cb8b6963a634"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。cluster 配置 `valid_cluster_shapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L624)

<a id="rule-51df9f53d66c3"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。cluster 配置 `valid_cluster_shapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L624)

<a id="rule-457e8a3130427"></a> `emit_gemm_kernel_testlist`。分支 `'_2sm' in kernel_name`。cluster 配置 `valid_cluster_shapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L625)

<a id="rule-a167929d94a35"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；mode == 'functional_L0'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [2, 1, 1], [2, 2, 1], [4, 1, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L595)

<a id="rule-62d82d7280dce"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；mode == 'functional_L0'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [2, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L655)

<a id="rule-ff1909a689b3e"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；mode == 'functional_L0'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [2, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L655)

<a id="rule-1f9dc9a9a74c3"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；mode == 'functional_L0'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [2, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L600)

<a id="rule-8203fe4f3dc0e"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；mode == 'functional_L0'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [2, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L600)

<a id="rule-0d3d01d35e630"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；mode == 'functional_L0'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [2, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L601)

<a id="rule-3346f079c2937"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1], [2, 4, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L657)

<a id="rule-0fd740c68472e"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1], [2, 4, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L597)

<a id="rule-a102399dcd5f8"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1], [2, 4, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L657)

<a id="rule-86924fdd5fe9a"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1], [2, 4, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L602)

<a id="rule-f890a8203d025"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1], [2, 4, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L602)

<a id="rule-c8cef4dfbe865"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1], [2, 4, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L603)

<a id="rule-21006e834ecbb"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）；profiler_flags_for_verification == 'host'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L660)

<a id="rule-d14ce8f990890"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）；profiler_flags_for_verification == 'host'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L660)

<a id="rule-b653cfe989889"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）；profiler_flags_for_verification == 'host'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L605)

<a id="rule-a92c8240432ee"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）；profiler_flags_for_verification == 'host'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L605)

<a id="rule-af63688f3c610"></a> `emit_gemm_kernel_testlist`。分支 `dynamic_cluster；非（mode == 'functional_L0'）；profiler_flags_for_verification == 'host'`。cluster 配置 `runtime_cluster_shapes` 取 `[[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1], [1, 4, 1], [4, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L606)

<a id="rule-031990140269f"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `block_scaled_cluster_size` 取 `['4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L361)

<a id="rule-31027eac31489"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `block_scaled_cluster_size` 取 `['4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L372)

<a id="rule-fd0c816df5559"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `block_scaled_cluster_size` 取 `['4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L361)

<a id="rule-2b6cec7ed3218"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `block_scaled_cluster_size` 取 `['4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L360)

<a id="rule-a620fda853dbd"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `block_scaled_cluster_size` 取 `['4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L360)

<a id="rule-e5fc42fe1590b"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `block_scaled_cluster_size` 取 `['4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L360)

<a id="rule-fc0c427b924ab"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `sm100_mma_cluster_size` 取 `['8x1x1', '4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L320)

<a id="rule-34bf6ee8ad74a"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `sm100_mma_cluster_size` 取 `['8x1x1', '4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L320)

<a id="rule-40c7444113191"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `sm100_mma_cluster_size` 取 `['8x1x1', '4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L320)

<a id="rule-9cc8a6f7bb191"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `sm100_mma_cluster_size` 取 `['8x1x1', '4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L319)

<a id="rule-4f836fa7e77c5"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `sm100_mma_cluster_size` 取 `['8x1x1', '4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L319)

<a id="rule-2fe0917baddc2"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。cluster 配置 `sm100_mma_cluster_size` 取 `['8x1x1', '4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L319)

<a id="rule-e8b4f2350ed66"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。几何形状 `block_scaled_instruction_shape` 取 `[['128x128', '128x192', '128x256'], ['256x128', '256x192', '256x256']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L378)

<a id="rule-8da1782880bdf"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。几何形状 `sm100_mma_instruction_shape` 取 `[['64x128', '128x128', '128x256'], ['128x128', '256x128', '256x256']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L332)

<a id="rule-d079a1efb039c"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L366)

<a id="rule-91c61d3953bd7"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L377)

<a id="rule-2e1e8f19a0d84"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L366)

<a id="rule-de3c8fa7c730a"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L365)

<a id="rule-04a639d02eda7"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L365)

<a id="rule-2503286a92fb7"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L365)

<a id="rule-2a74982e903ca"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L327)

<a id="rule-0dc9a3e3217ea"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L327)

<a id="rule-3f8621f435018"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L327)

<a id="rule-7409cf24a397b"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L326)

<a id="rule-665125818b06a"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L326)

<a id="rule-04f4556a0af50"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L326)

<a id="rule-b7f8019df43d9"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。数据类型 `sm100_mma_data_type_runtime_dtype` 取 `['gemm.*f4_f4_f32_f32_f32', 'gemm.*f6_f6_f32_f32_f32', 'gemm.*f8_f8_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L314)

<a id="rule-1cf2045d80542"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。数据类型 `sm100_mma_data_type_runtime_dtype` 取 `['gemm.*f4_f4_f32_f32_f32', 'gemm.*f6_f6_f32_f32_f32', 'gemm.*f8_f8_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L314)

<a id="rule-efd76867f0cdc"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。数据类型 `sm100_mma_data_type_runtime_dtype` 取 `['gemm.*f4_f4_f32_f32_f32', 'gemm.*f6_f6_f32_f32_f32', 'gemm.*f8_f8_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L313)

<a id="rule-4692feaa9e55b"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。数据类型 `sm100_mma_data_type_runtime_dtype` 取 `['gemm.*f4_f4_f32_f32_f32', 'gemm.*f6_f6_f32_f32_f32', 'gemm.*f8_f8_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L313)

<a id="rule-a6e84084c6327"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。数据类型 `sm100_mma_data_type_runtime_dtype` 取 `['gemm.*f4_f4_f32_f32_f32', 'gemm.*f6_f6_f32_f32_f32', 'gemm.*f8_f8_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L313)

<a id="rule-c6ef7c923fb11"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。数据类型 `sm100_mma_data_type_runtime_dtype` 取 `['x32gemm_f4_f4_f32_f32_f32', 'x32gemm_f6_f6_f32_f32_f32', 'x32gemm_f8_f8_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L308)

<a id="rule-ef4d9995ab95f"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。类型 `sm100_mma_data_type_general` 取 `['gemm_f16_f16_f16_f16_f16', 'gemm_f16_f16_f16_void_f16', 'tf32gemm_f32_f32_f32_f32_f32', 'bf16gemm_f32_f32_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L302)

<a id="rule-16b2e9f6ea967"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。类型 `sm100_mma_data_type_general` 取 `['gemm_f16_f16_f16_f16_f16', 'gemm_f16_f16_f16_void_f16', 'tf32gemm_f32_f32_f32_f32_f32', 'bf16gemm_f32_f32_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L302)

<a id="rule-046ce63afbff4"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。类型 `sm100_mma_data_type_general` 取 `['gemm_f16_f16_f16_f16_f16', 'gemm_f16_f16_f16_void_f16', 'tf32gemm_f32_f32_f32_f32_f32', 'bf16gemm_f32_f32_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L301)

<a id="rule-54b70bd6d7dc6"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。类型 `sm100_mma_data_type_general` 取 `['gemm_f16_f16_f16_f16_f16', 'gemm_f16_f16_f16_void_f16', 'tf32gemm_f32_f32_f32_f32_f32', 'bf16gemm_f32_f32_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L301)

<a id="rule-2a7d74109a715"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。类型 `sm100_mma_data_type_general` 取 `['gemm_f16_f16_f16_f16_f16', 'gemm_f16_f16_f16_void_f16', 'tf32gemm_f32_f32_f32_f32_f32', 'bf16gemm_f32_f32_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L301)

<a id="rule-2230a42108477"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。类型 `sm100_mma_data_type_mergeable` 取 `['x32gemm_e4m3_e4m3_f32_f32_f32', 'x32gemm_e2m1_e2m1_f32_f32_f32', 'x32gemm_e3m2_e3m2_f32_f32_f32']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L314)

<a id="rule-889af96dadef6"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `block_scaled_data_type` 取 `block_scaled_data_type_base + block_scaled_data_type_mergeable`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L370)

<a id="rule-bafe7b67b9d07"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `block_scaled_tile_k` 取 `['x128_', 'x256_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L352)

<a id="rule-4ab99f625227b"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `block_scaled_tile_k` 取 `['x128_', 'x256_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L352)

<a id="rule-0a79794c79f79"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `block_scaled_tile_k` 取 `['x128_', 'x256_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L351)

<a id="rule-15ceef0e5808c"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `block_scaled_tile_k` 取 `['x128_', 'x256_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L351)

<a id="rule-862b5b8910307"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `block_scaled_tile_k` 取 `['x128_', 'x256_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L351)

<a id="rule-3fb8511523318"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_data_type` 取 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf4_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L354)

<a id="rule-f8198ddd13383"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_data_type` 取 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf4_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L354)

<a id="rule-532ccec06652b"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_data_type` 取 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf4_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L353)

<a id="rule-20400ed7aba45"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_data_type` 取 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf4_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L353)

<a id="rule-71bba125c3de4"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_data_type` 取 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf4_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L353)

<a id="rule-9f9fc079650dd"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_prefetch_policy` 取 `['tmapf']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L371)

<a id="rule-a75c279b61613"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_prefetch_policy` 取 `['tmapf']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L371)

<a id="rule-3a8fccf4314dc"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_prefetch_policy` 取 `['tmapf']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L370)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
