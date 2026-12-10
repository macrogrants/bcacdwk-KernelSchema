# SM90 · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-14a51687273c0"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `expected_stride_10` 取 `W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L251)

<a id="rule-51ae7dc7cd7b8"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `expected_stride_10` 取 `W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L251)

<a id="rule-e2ba05673dc2a"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `expected_stride_10` 取 `W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L252)

<a id="rule-674275f27b05a"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L247)

<a id="rule-ac6c0ccc5a0f5"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L247)

<a id="rule-fa9404bde832e"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L248)

<a id="rule-9a4bae1a41b28"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L255)

<a id="rule-9b257302caba7"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L255)

<a id="rule-af45b1b4debb3"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L256)

<a id="rule-0ec6972e36bc8"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L250)

<a id="rule-38943a9c87cae"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L250)

<a id="rule-8705dd8abf5b4"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L251)

<a id="rule-2ba61b865b893"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_11` 取 `stride<1,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L256)

<a id="rule-6f9917acc4fa7"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_11` 取 `stride<1,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L256)

<a id="rule-e2d34813c7eea"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `stride_11` 取 `stride<1,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L257)

<a id="rule-f72e9b69e6117"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `expected_stride_00` 取 `W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L282)

<a id="rule-6c28e91871809"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `expected_stride_00` 取 `W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L282)

<a id="rule-fd67953dd119e"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `expected_stride_00` 取 `W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L284)

<a id="rule-38790c190aff9"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `expected_stride_10` 取 `(LAYOUT_TYPE == LayoutType::INTERLEAVE) ? stride<1,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L285)

<a id="rule-86d4957f6a1fc"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `expected_stride_10` 取 `(LAYOUT_TYPE == LayoutType::INTERLEAVE) ? stride<1,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L285)

<a id="rule-674ff71eb07ed"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `expected_stride_10` 取 `(LAYOUT_TYPE == LayoutType::INTERLEAVE) ? stride<1,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L287)

<a id="rule-97cec6d22f52d"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L281)

<a id="rule-f647160c8cdd4"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L281)

<a id="rule-8dccb10a8bae6"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L283)

<a id="rule-bfe0a5b57488c"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L289)

<a id="rule-9ddc80f64d914"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L289)

<a id="rule-4bdafb5ea601f"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L291)

<a id="rule-6b872d6d7602a"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L284)

<a id="rule-51ee46573b890"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L284)

<a id="rule-7e65cf0b5167b"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L286)

<a id="rule-8013cfe2b760c"></a> `::KernelTemplate<D_QK, HAVE_TOPK_LENGTH>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。warp 配置 `warp_idx` 取 `cutlass::canonical_warp_idx_sync()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L49)

<a id="rule-db49af64f73dc"></a> `::KernelTemplate<D_QK, HAVE_TOPK_LENGTH>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。参与组或分组 `idx_in_warpgroup` 取 `threadIdx.x % 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L50)

<a id="rule-ed961b9be0ff2"></a> `::KernelTemplate<D_QK, HAVE_TOPK_LENGTH>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。参与组或分组 `warpgroup_idx` 取 `cutlass::canonical_warp_group_idx()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L48)

<a id="rule-db1e5a52d9510"></a> `::KernelTemplate<D_QK, HAVE_TOPK_LENGTH>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。块配置 `num_topk_blocks` 取 `HAVE_TOPK_LENGTH ? ku::ceil_div(topk_length, (int)B_TOPK) : (int)((unsigned int)params.topk/(unsigned int)B_TOPK)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L81)

<a id="rule-6ce09987520e5"></a> `::KernelTemplate<D_QK, HAVE_TOPK_LENGTH>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0 &#124;&#124; warpgroup_idx == 1)`。tile 配置 `NUM_ELEMS_EACH_TILE` 取 `B_H*64 / 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L224)

<a id="rule-2a547dbb50de5"></a> `::KernelTemplate<MODEL_TYPE, NUM_HEADS>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。cluster 配置 `idx_in_cluster` 取 `CLUSTER_SIZE == 1 ? 0 : head_block_idx % 2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L93)

<a id="rule-77544d5e97a89"></a> `::KernelTemplate<MODEL_TYPE, NUM_HEADS>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。warp 配置 `warp_idx` 取 `cutlass::canonical_warp_idx_sync()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L96)

<a id="rule-e152b38b8978e"></a> `::KernelTemplate<MODEL_TYPE, NUM_HEADS>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。参与组或分组 `idx_in_warpgroup` 取 `threadIdx.x % 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L95)

<a id="rule-12c3f0264475c"></a> `::KernelTemplate<MODEL_TYPE, NUM_HEADS>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。参与组或分组 `warpgroup_idx` 取 `cutlass::canonical_warp_group_idx()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L94)

<a id="rule-253b5c8b55ad8"></a> `::KernelTemplate<MODEL_TYPE, NUM_HEADS>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。块配置 `head_block_idx` 取 `NUM_M_BLOCKS == 1 ? 0 : blockIdx.x`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L90)

<a id="rule-e31d0aafa948f"></a> `::KernelTemplate<MODEL_TYPE, NUM_HEADS>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支`。块配置 `IS_EXTRA_BLOCK` 取 `std::is_same_v<decltype(is_extra_block_t), IsExtraBlock>`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L484)

<a id="rule-3e7dc2029d40c"></a> `::KernelTemplate<MODEL_TYPE, NUM_HEADS>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支`。块配置 `IS_FIRST_EXTRA_BLOCK` 取 `std::is_same_v<decltype(is_first_extra_block_t), IsFirstExtraBlock>`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L485)

<a id="rule-85b9b2728eb10"></a> `::KernelTemplate<MODEL_TYPE, NUM_HEADS>::devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支`。线程布局 `NUM_TOKENS_PER_THREAD` 取 `CLUSTER_SIZE == 1 ? 2 : 1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L459)

<a id="rule-08cc5e879b548"></a> `::PrefillWithKVCacheKernel`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_`。线程数 `NUM_COPY_THREADS` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L62)

<a id="rule-e56c6c5df5ef0"></a> `::PrefillWithKVCacheKernel`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_`。线程数 `NUM_MMA_THREADS` 取 `Ktraits::NUM_MMA_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L61)

<a id="rule-3eb80a1aad12f"></a> `::SinglePrefillWithKVCacheDispatched`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_`。尺寸 `CTA_TILE_SIZE` 取 `getCTATileSize<HEAD_DIM_QK, HEAD_DIM_VO, CAUSAL>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L535)

<a id="rule-edfc872b5c949"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L284)

<a id="rule-f0b190f75401b"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L298)

<a id="rule-1e7010a72897e"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L314)

<a id="rule-6d3dab42c2c46"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L549)

<a id="rule-8de8c68b4042b"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L228)

<a id="rule-cd30aec936502"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L232)

<a id="rule-eb75452439e6b"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L228)

<a id="rule-42696c281a9db"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L570)

<a id="rule-fe770c1782033"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L231)

<a id="rule-2d64c04ed4d4e"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized_fp8.hpp#L222)

<a id="rule-68adcc57e034f"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L552)

<a id="rule-46f17844b4663"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L287)

<a id="rule-439b2dd79efac"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L287)

<a id="rule-8881b65cb44d4"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L288)

<a id="rule-7a87849320d61"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L346)

<a id="rule-5decae061725a"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L347)

<a id="rule-9fef79bcdd318"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L346)

<a id="rule-00d9e0a8dfe1a"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L568)

<a id="rule-b6c1495310419"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L568)

<a id="rule-dc2ee1c5e4a21"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L298)

<a id="rule-23cd6b486af87"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L298)

<a id="rule-cec89f9b27e08"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L296)

<a id="rule-29ce8b662f228"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L296)

<a id="rule-83f302321e0d9"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L296)

<a id="rule-a9a822c5968fc"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L377)

<a id="rule-c8f1b89de4c68"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L376)

<a id="rule-a889b68e66b63"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L374)

<a id="rule-22496d096ba0f"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L376)

<a id="rule-00dd09ef41338"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L330)

<a id="rule-991361d74baa4"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L329)

<a id="rule-acf3df2e2f45d"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L329)

<a id="rule-a960011e8d50f"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L461)

<a id="rule-c8fc2a7beec4a"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L461)

<a id="rule-11b5380fa6036"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L466)

<a id="rule-73dcc8ff539a8"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L229)

<a id="rule-c780011e95433"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L230)

<a id="rule-ef188b4bd3ebb"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L229)

<a id="rule-77fd34cb1b1c3"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L247)

<a id="rule-93fe4ea6b27de"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L248)

<a id="rule-c29448fa622f5"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L247)

<a id="rule-ff87145320f8e"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L243)

<a id="rule-31eb6020cf431"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L243)

<a id="rule-e461fb7057c27"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L243)

<a id="rule-fd385efdcb974"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L244)

<a id="rule-3f30abfc40cc7"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L274)

<a id="rule-12a28224d2e00"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L329)

<a id="rule-749af4668d3fb"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L329)

<a id="rule-ed6d09e415b41"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L330)

<a id="rule-ca0e7574f07b0"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L334)

<a id="rule-6faae4a366cbe"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L333)

<a id="rule-8ef5513df1d84"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L333)

<a id="rule-41b860f291b18"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L333)

<a id="rule-90811f67584af"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L566)

<a id="rule-9cdc87f76cd81"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L482)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
