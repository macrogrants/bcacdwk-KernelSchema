# SM100 · 内核配置如何取值（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-104fb3239a43b"></a> `::KernelTemplate<D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)`。warp 数 `NUM_WARPS` 取 `4, NUM_LOCAL_ROWS_PER_WARP = (B_TOPK/2)/4/NUM_WARPS`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L391)

<a id="rule-43d3ad17fc77a"></a> `::KernelTemplate<D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支，条件分支 (warpgroup_idx == 2)`。warp 数 `NUM_WARPS` 取 `4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L451)

<a id="rule-fb986e8075651"></a> `::KernelTemplate<FWD_MODE, D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `编译分支 KERUTILS_ENABLE_SM100A`。warp 配置 `warp_idx` 取 `cutlass::canonical_warp_idx_sync()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L28)

<a id="rule-bc50c3869ac7c"></a> `::KernelTemplate<FWD_MODE, D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `编译分支 KERUTILS_ENABLE_SM100A`。参与组或分组 `idx_in_warpgroup` 取 `threadIdx.x % 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L31)

<a id="rule-2987a148eac1b"></a> `::KernelTemplate<FWD_MODE, D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `编译分支 KERUTILS_ENABLE_SM100A`。参与组或分组 `warpgroup_idx` 取 `cutlass::canonical_warp_group_idx()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L30)

<a id="rule-804db8be9c6c1"></a> `::KernelTemplate<FWD_MODE, D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `编译分支 KERUTILS_ENABLE_SM100A，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支，条件分支 (warpgroup_idx == 2)，前项的 else 分支`。线程布局 `NUM_ELEMS_PER_THREAD` 取 `B_TOPK / 2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L800)

<a id="rule-445634bfede91"></a> `::KernelTemplate<FWD_MODE, D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `编译分支 KERUTILS_ENABLE_SM100A，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，条件分支 (!IS_DECODE)`。warp 配置 `warp_idx` 取 `cutlass::canonical_warp_idx()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L403)

<a id="rule-974ce156c25e3"></a> `::KernelTemplate<FWD_MODE, D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `编译分支 KERUTILS_ENABLE_SM100A，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，条件分支 (!IS_DECODE)，条件分支 (elect_one_sync())`。线程布局 `NUM_ROWS_PER_THREAD` 取 `B_TOPK / 4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L410)

<a id="rule-ea3e327ce196c"></a> `::KernelTemplate<FWD_MODE, D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `该源位置选中的条件分支`。块配置 `IS_EXTRA_BLOCK` 取 `std::is_same_v<decltype(is_extra_block_t), IsExtraBlock>`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L685)

<a id="rule-bd3b8fbb8de9b"></a> `::KernelTemplate<MODEL_TYPE> ::flash_fwd_splitkv_mla_fp8_sparse_kernel_devfunc`。分支 `编译分支 defined(KERUTILS_ENABLE_SM100A)`。warp 配置 `warp_idx` 取 `cutlass::canonical_warp_idx_sync()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L29)

<a id="rule-858583f59c28d"></a> `::KernelTemplate<MODEL_TYPE> ::flash_fwd_splitkv_mla_fp8_sparse_kernel_devfunc`。分支 `编译分支 defined(KERUTILS_ENABLE_SM100A)`。参与组或分组 `idx_in_warpgroup` 取 `threadIdx.x % 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L28)

<a id="rule-02117c4e6a5d3"></a> `::KernelTemplate<MODEL_TYPE> ::flash_fwd_splitkv_mla_fp8_sparse_kernel_devfunc`。分支 `编译分支 defined(KERUTILS_ENABLE_SM100A)`。参与组或分组 `warpgroup_idx` 取 `cutlass::canonical_warp_group_idx()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L27)

<a id="rule-02b82028403a2"></a> `::KernelTemplate<MODEL_TYPE> ::flash_fwd_splitkv_mla_fp8_sparse_kernel_devfunc`。分支 `编译分支 defined(KERUTILS_ENABLE_SM100A)，条件分支 (warp_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)`。warp 配置 `warp_idx` 取 `cutlass::canonical_warp_idx_sync()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L429)

<a id="rule-480ddef52cc02"></a> `::KernelTemplate<MODEL_TYPE> ::flash_fwd_splitkv_mla_fp8_sparse_kernel_devfunc`。分支 `该源位置选中的条件分支`。块配置 `IS_EXTRA_BLOCK` 取 `std::is_same_v<decltype(is_extra_block_t), IsExtraBlock>`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L676)

<a id="rule-84db8e8af1113"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_00` 取 `LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE ? stride<0,0>(canonical_layout) : 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L258)

<a id="rule-9d7e6fd3dac1f"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_00` 取 `LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE ? stride<0,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L258)

<a id="rule-2b6c731a30a7b"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_00` 取 `LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE ? stride<0,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L258)

<a id="rule-b0ea1d41c9995"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_00` 取 `LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE ? stride<0,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L258)

<a id="rule-72a4aae49ac72"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_00` 取 `LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE ? stride<0,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L227)

<a id="rule-297c1576eb05d"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_10` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L261)

<a id="rule-ed5e464ddb998"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_10` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L261)

<a id="rule-c53127ed4402a"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_10` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L261)

<a id="rule-cf5d258ff6c3b"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_10` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L261)

<a id="rule-641579ddbbbf0"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `expected_stride_10` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L230)

<a id="rule-fe2f9396291de"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L257)

<a id="rule-7426ac039dfae"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L257)

<a id="rule-778497760317f"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L257)

<a id="rule-ba83ba141ad93"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L257)

<a id="rule-a006568b4af02"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L226)

<a id="rule-763a856110b35"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L265)

<a id="rule-17a06745ae35c"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L265)

<a id="rule-26757d23b0009"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L265)

<a id="rule-eb6ffb536ec79"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L265)

<a id="rule-45ec36d3bb16f"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L234)

<a id="rule-723bb5c982590"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L260)

<a id="rule-986e7442d9257"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L260)

<a id="rule-086db937fd3d7"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L260)

<a id="rule-3f5aada91f61c"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L260)

<a id="rule-eed95517f53bb"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L229)

<a id="rule-a2593fb478090"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_11` 取 `stride<1,1>(canonical_layout)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L266)

<a id="rule-e06d7218e6865"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_11` 取 `stride<1,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L266)

<a id="rule-3fd628111bf1d"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_11` 取 `stride<1,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L266)

<a id="rule-982d7b4019165"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_11` 取 `stride<1,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L266)

<a id="rule-6fe5461fc7807"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)`。步幅 `stride_11` 取 `stride<1,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L235)

<a id="rule-f664af00558fc"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_00` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L293)

<a id="rule-0341466203a63"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_00` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L293)

<a id="rule-b50e9969c6548"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_00` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L293)

<a id="rule-8c2f35e2a7478"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_00` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L293)

<a id="rule-9cf66a78fcad1"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_00` 取 `SwizzleAtomMNSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L263)

<a id="rule-dd0e179e372e8"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_10` 取 `(LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE) ? stride<1,0>(canonical_layout) : 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L296)

<a id="rule-2f40a1b825013"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_10` 取 `(LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE) ? stride<1,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L296)

<a id="rule-e4d4bd1419c5f"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_10` 取 `(LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE) ? stride<1,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L296)

<a id="rule-e9753f5e3587c"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_10` 取 `(LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE) ? stride<1,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L296)

<a id="rule-c05ab1bc40580"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `expected_stride_10` 取 `(LAYOUT_TYPE == UMMA::LayoutType::SWIZZLE_NONE) ? stride<1,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L266)

<a id="rule-b383c430b7c52"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L292)

<a id="rule-a307cd91fecc2"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L292)

<a id="rule-b16d178f16cd4"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L292)

<a id="rule-d8c6a0f1a8483"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L292)

<a id="rule-31ef7b4c87e5c"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L262)

<a id="rule-83f1141696249"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L300)

<a id="rule-1a6fbbfdaa122"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L300)

<a id="rule-b85eb19987542"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L300)

<a id="rule-38fd6a97f6c8a"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L300)

<a id="rule-c91dffbab815e"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L270)

<a id="rule-3219674a7c3c9"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L295)

<a id="rule-a98ed8649194f"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L295)

<a id="rule-7b45e2faacf94"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L295)

<a id="rule-fcf67b8fe8538"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L295)

<a id="rule-64ee60e517088"></a> `::SmemDescriptor make_umma_desc`。分支 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L265)

<a id="rule-a6914b2893435"></a> `cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_128x128x128_1x1x1_0_tnt_align16_1sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_128x128x128_1x1x1_0_tnt_align16_1sm_stage6::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f32_void_f8_stage.cu#L214)

<a id="rule-2dfb0acb75e4c"></a> `cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_128x256x128_1x1x1_0_tnt_align16_1sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_128x256x128_1x1x1_0_tnt_align16_1sm_stage4::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f32_void_f8_stage.cu#L220)

<a id="rule-aacd7360a8cdd"></a> `cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_256x128x128_2x1x1_0_tnt_align16_2sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_256x128x128_2x1x1_0_tnt_align16_2sm_stage9::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f32_void_f8_stage.cu#L226)

<a id="rule-a115218019147"></a> `cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_256x256x128_2x1x1_0_tnt_align16_2sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_256x256x128_2x1x1_0_tnt_align16_2sm_stage6::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f32_void_f8_stage.cu#L232)

<a id="rule-d41309a925f06"></a> `cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_128x128x64_1x1x1_0_tnt_align8_1sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_128x128x64_1x1x1_0_tnt_align8_1sm_stage6::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_void_f16_stage.cu#L213)

<a id="rule-ee988e4998579"></a> `cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_128x256x64_1x1x1_0_tnt_align8_1sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_128x256x64_1x1x1_0_tnt_align8_1sm_stage4::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_void_f16_stage.cu#L219)

<a id="rule-a4f9470ac5099"></a> `cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_256x128x64_2x1x1_0_tnt_align8_2sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_256x128x64_2x1x1_0_tnt_align8_2sm_stage8::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_void_f16_stage.cu#L225)

<a id="rule-24e3f451e2df3"></a> `cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_256x256x64_2x1x1_0_tnt_align8_2sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_256x256x64_2x1x1_0_tnt_align8_2sm_stage6::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_void_f16_stage.cu#L231)

<a id="rule-bca3143399a7a"></a> `cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_128x128x32_1x1x1_0_tnt_align4_1sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_128x128x32_1x1x1_0_tnt_align4_1sm_stage6::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f32_f32_f32_void_f32_stage.cu#L214)

<a id="rule-eefafd6d7ef60"></a> `cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_128x256x32_1x1x1_0_tnt_align4_1sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_128x256x32_1x1x1_0_tnt_align4_1sm_stage4::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f32_f32_f32_void_f32_stage.cu#L220)

<a id="rule-716ecac91df00"></a> `cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_256x128x32_2x1x1_0_tnt_align4_2sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_256x128x32_2x1x1_0_tnt_align4_2sm_stage8::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f32_f32_f32_void_f32_stage.cu#L226)

<a id="rule-8fe41938722b6"></a> `cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_256x256x32_2x1x1_0_tnt_align4_2sm / stage_check`。流水级数 `Stages` 取 `cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_256x256x32_2x1x1_0_tnt_align4_2sm_stage6::CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f32_f32_f32_void_f32_stage.cu#L232)

<a id="rule-42f206617e309"></a> `::can_implement`。cluster 配置 `IsDynamicCluster` 取 `!cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L453)

<a id="rule-37ed47234e6db"></a> `::can_implement`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L291)

<a id="rule-8b046d158414b"></a> `::can_implement`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L376)

<a id="rule-4d591d0f519ed"></a> `::can_implement`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L292)

<a id="rule-ad2b938b55e26"></a> `::can_implement`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L291)

<a id="rule-e354c4a931d48"></a> `::can_implement`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L292)

<a id="rule-af9f4b9c05836"></a> `::can_implement`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L376)

<a id="rule-56115ee2fbe1d"></a> `::can_implement`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L379)

<a id="rule-5acd03f43adf9"></a> `::can_implement`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L392)

<a id="rule-1e9cf2e429ed0"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L604)

<a id="rule-3b1e4d7379252"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L575)

<a id="rule-7d4fc5a1d1868"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L446)

<a id="rule-0afb02dd3abd1"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L440)

<a id="rule-45140368ee449"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L516)

<a id="rule-8d4afb14e72b8"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L425)

<a id="rule-1490f7891e030"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L330)

<a id="rule-1aafbd59b68bb"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L594)

<a id="rule-a0648ce0cd4ce"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L592)

<a id="rule-cabd79f614936"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L604)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
