# PORTABLE · 内核配置如何取值（45）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6bde64a983b42"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L336)

<a id="rule-bba7bd7d61fff"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L336)

<a id="rule-e51ff1ed283ff"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L336)

<a id="rule-0751310a30b8b"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L321)

<a id="rule-7f4beb8146160"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L336)

<a id="rule-ed74ffe0151ea"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L336)

<a id="rule-e189f172daf1f"></a> `CreateSparseGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L293)

<a id="rule-180f3f10661b4"></a> `CreateSparseGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L293)

<a id="rule-45c4963ad57b4"></a> `CreateSparseGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L293)

<a id="rule-9f60b21928bf8"></a> `CreateSparseGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L293)

<a id="rule-3a9f730a7e18a"></a> `CreateSparseGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L278)

<a id="rule-f4a18024c3a9a"></a> `CreateSparseGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L293)

<a id="rule-1e51d408f6315"></a> `CreateSparseGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L293)

<a id="rule-3bce5665e42d2"></a> `CreateSymmOperator`。对齐要求 `alignment_a` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L536)

<a id="rule-d4ab6a5425b48"></a> `CreateSymmOperator`。对齐要求 `alignment_a` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L536)

<a id="rule-c5426262c0b72"></a> `CreateSymmOperator`。对齐要求 `alignment_a` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L536)

<a id="rule-c9eeb9419277d"></a> `CreateSymmOperator`。对齐要求 `alignment_a` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L536)

<a id="rule-0b0161b7592ca"></a> `CreateSymmOperator`。对齐要求 `alignment_a` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L521)

<a id="rule-f824711867366"></a> `CreateSymmOperator`。对齐要求 `alignment_a` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L536)

<a id="rule-2641b2d3d0906"></a> `CreateSymmOperator`。对齐要求 `alignment_a` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L536)

<a id="rule-9d4535e9ca49e"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L524)

<a id="rule-17d0c5d822354"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L524)

<a id="rule-e75da656538f0"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L524)

<a id="rule-d9b438c285894"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L524)

<a id="rule-3f6f874c0954b"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L509)

<a id="rule-48a9db5ff6af2"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L524)

<a id="rule-db308363df39c"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L524)

<a id="rule-989ee111a5aec"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L525)

<a id="rule-ad40a1580f814"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L525)

<a id="rule-42d3f393dc9de"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L525)

<a id="rule-a3282dd4ec845"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L525)

<a id="rule-7a67063e3453f"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L510)

<a id="rule-e009e62c23b8e"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L525)

<a id="rule-fe384b2483257"></a> `CreateSymmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L525)

<a id="rule-62adaba815f0b"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L487)

<a id="rule-d509172833f67"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L487)

<a id="rule-c499e8ffb30ab"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L487)

<a id="rule-d6185cf7069d3"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L487)

<a id="rule-a6d976a598bed"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L472)

<a id="rule-0f797392a8e57"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L487)

<a id="rule-fc28fef216225"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L487)

<a id="rule-8fca6f52f3263"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L488)

<a id="rule-4f4154da1e2cc"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L488)

<a id="rule-54bf6dbde16f3"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L488)

<a id="rule-b59778d8004a7"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L488)

<a id="rule-83c6f659f7fcb"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L473)

<a id="rule-5da7d36f8aa5b"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L488)

<a id="rule-599f54d913190"></a> `CreateTrmmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L488)

<a id="rule-c48fdbc9f9d94"></a> `CubVector`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。向量宽度或组织 `MAX_VEC_ELEMENTS` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_type.cuh#L461)

<a id="rule-370bf52e976c0"></a> `CudaHostAdapter`。cluster 配置 `MaxClusterSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/cuda_host_adapter.hpp#L210)

<a id="rule-9ca93da6de213"></a> `CudaHostAdapter`。cluster 配置 `MaxClusterSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cuda_host_adapter.hpp#L210)

<a id="rule-dfebdfdd0d812"></a> `CudaHostAdapter`。cluster 配置 `MaxClusterSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cuda_host_adapter.hpp#L212)

<a id="rule-f87401844171b"></a> `CudaHostAdapter`。cluster 配置 `MaxClusterSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cuda_host_adapter.hpp#L210)

<a id="rule-219b4aabc7f78"></a> `CudaHostAdapter`。计数 `kMaximumKernelCount` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/cuda_host_adapter.hpp#L207)

<a id="rule-3dd2827332c37"></a> `CudaHostAdapter`。计数 `kMaximumKernelCount` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cuda_host_adapter.hpp#L207)

<a id="rule-6ea056bf6aaab"></a> `CudaHostAdapter`。计数 `kMaximumKernelCount` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cuda_host_adapter.hpp#L209)

<a id="rule-5e64ce1a8122b"></a> `CudaHostAdapter`。计数 `kMaximumKernelCount` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cuda_host_adapter.hpp#L207)

<a id="rule-922472d0a1353"></a> `CustomDeviceRunLengthEncode`。尺寸 `tile_size` 取 `policy_hub_t::threads * policy_hub_t::items`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_run_length_encode_non_trivial_runs.cu#L313)

<a id="rule-99e84d4c1e14e"></a> `CustomLess`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_sort.cu#L57)

<a id="rule-2c855fe8e2da1"></a> `CustomLess`。线程数 `threads_in_block` 取 `1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_sort.cu#L58)

<a id="rule-292953516e78c"></a> `CutlassFpAIntBGemmRunnerInterface`。tile 配置 `MAX_M_TILE_SM90` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm.h#L80)

<a id="rule-bb851364abccf"></a> `CutlassFpAIntBGemmRunnerInterface`。tile 配置 `MAX_N_TILE_SM90` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm.h#L81)

<a id="rule-563a6e5feb57f"></a> `CutlassFpAIntBGemmRunnerInterface`。tile 配置 `MIN_M_TILE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm.h#L77)

<a id="rule-e4f75f8a2c683"></a> `CutlassFpAIntBGemmRunnerInterface`。tile 配置 `MIN_N_TILE` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm.h#L78)

<a id="rule-d95b1a4a71e82"></a> `CutlassMoeFCRunner`。块配置 `use_block_scaling` 取 `use_fp4 &#124;&#124; use_wfp4afp8 &#124;&#124; use_mxfp8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L606)

<a id="rule-0cd7625de66d2"></a> `DecodingCGCache`。数据类型 `dtype` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L610)

<a id="rule-3b6c71905de82"></a> `DeepseekV2AttentionVanilla.__init__`。缩放项 `self.softmax_scale` 取 `self.q_head_dim ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L95)

<a id="rule-4f2dec65790ae"></a> `DefaultEpilogue`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L82)

<a id="rule-1e8736762fcd2"></a> `DefaultEpilogue`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L86)

<a id="rule-23c558b2fe8d4"></a> `DefaultEpilogue`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L87)

<a id="rule-c99bb47c86c4b"></a> `DefaultEpilogue`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L87)

<a id="rule-10ee38008a18d"></a> `DefaultEpilogueArray`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L89)

<a id="rule-cbb1fad6b5fbf"></a> `DefaultEpilogueArray`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L89)

<a id="rule-9d30de7603973"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L365)

<a id="rule-0cf25e2154199"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L365)

<a id="rule-5c73a8eaae953"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L487)

<a id="rule-fc365a59522b6"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L623)

<a id="rule-737dcdec41c80"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L686)

<a id="rule-7cf477168135d"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L878)

<a id="rule-fe84dba5485c1"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1002)

<a id="rule-73ddcb478c652"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1064)

<a id="rule-c5a7d628b5d82"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1276)

<a id="rule-8bd0f6a1d5b63"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L487)

<a id="rule-85bc744b688cc"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L623)

<a id="rule-75d4dc268dbd6"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L686)

<a id="rule-573ff748db81a"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L878)

<a id="rule-fa8c079782b62"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1002)

<a id="rule-5c057bb1c73df"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1064)

<a id="rule-e6d28dcabdd2d"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1276)

<a id="rule-3e3d8b42cd50e"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L816)

<a id="rule-f17f63ccf6c86"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L939)

<a id="rule-59bd48b088368"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1144)

<a id="rule-6110c7cd8bab3"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1210)

<a id="rule-557198909c642"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1338)

<a id="rule-61b3d373cb46a"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L816)

<a id="rule-dfe2dac74501c"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L939)

<a id="rule-593f275409eef"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1144)

<a id="rule-5fdf67ebab001"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1210)

<a id="rule-26e0ddb6a7e88"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `2`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1338)

<a id="rule-9ab3318147fb7"></a> `DefaultGemmConfigurationToCutlass3Types`。A 的对齐常量 `kAlignmentA` 取 `4`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L308)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
