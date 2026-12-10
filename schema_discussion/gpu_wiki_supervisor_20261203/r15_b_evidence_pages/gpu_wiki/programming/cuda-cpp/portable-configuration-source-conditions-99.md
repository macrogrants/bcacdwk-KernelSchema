# PORTABLE · 内核配置如何取值（99）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-fb7072219f2cd"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_enable_syncwarp` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L105)

<a id="rule-551f335f0e251"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_enable_syncwarp` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L105)

<a id="rule-13bb823fc57ad"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_header_syncwarp` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L210)

<a id="rule-037db2786b1e2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_header_syncwarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L106)

<a id="rule-9c6cfc2af7ef2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_header_syncwarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L106)

<a id="rule-e2400a820f79e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_header_syncwarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L106)

<a id="rule-84cb31c9a3045"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_header_syncwarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L106)

<a id="rule-daad5b4a49d99"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_length_syncwarp` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L211)

<a id="rule-96a30c7fa564f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_length_syncwarp` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L107)

<a id="rule-fdc91390a729d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_length_syncwarp` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L107)

<a id="rule-ad1192fdef77a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_length_syncwarp` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L107)

<a id="rule-3c1befe1a690a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_length_syncwarp` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L107)

<a id="rule-e7846cfdb810e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_fence_view_async_shared` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L273)

<a id="rule-b8b442ad6ea62"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_fence_view_async_shared` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L155)

<a id="rule-0423778e5b590"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_fence_view_async_shared` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L155)

<a id="rule-806bcd446b2bd"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_fence_view_async_shared` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L165)

<a id="rule-e14494059dfaa"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_fence_view_async_shared` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L155)

<a id="rule-5a807f567a3da"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_fence_view_shared` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L159)

<a id="rule-92c438ad1ea3a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_wgmma_reg_smem` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L329)

<a id="rule-6e2c5e5b4790e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_wgmma_reg_smem` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L211)

<a id="rule-7eee91e5d4ceb"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_wgmma_reg_smem` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L211)

<a id="rule-4b93dc458704d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_wgmma_reg_smem` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L221)

<a id="rule-bb6891f7e6374"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_enable_wgmma_reg_smem` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L215)

<a id="rule-037c594fce77d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_fence_view_async_shared` 取 `17`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L274)

<a id="rule-b466b6f657934"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_fence_view_async_shared` 取 `17`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L156)

<a id="rule-1a92cf28bf4c4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_fence_view_async_shared` 取 `17`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L156)

<a id="rule-032779d67ce91"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_fence_view_async_shared` 取 `17`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L166)

<a id="rule-f7c01cace16bc"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_fence_view_async_shared` 取 `17`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L156)

<a id="rule-579e0d4e60235"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_fence_view_shared` 取 `39`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L160)

<a id="rule-5c93a6a4561de"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_wgmma_reg_smem` 取 `31`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L330)

<a id="rule-055a3a6b7e26e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_wgmma_reg_smem` 取 `31`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L212)

<a id="rule-a0a949b8b8687"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_wgmma_reg_smem` 取 `31`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L212)

<a id="rule-e999fc0d55648"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_wgmma_reg_smem` 取 `31`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L222)

<a id="rule-ce50138f256e1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_header_wgmma_reg_smem` 取 `31`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L216)

<a id="rule-09c8bb9ecacf2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_fence_view_async_shared` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L275)

<a id="rule-7dfa1986a64bc"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_fence_view_async_shared` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L157)

<a id="rule-323552991dce6"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_fence_view_async_shared` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L157)

<a id="rule-3b56313ff7d85"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_fence_view_async_shared` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L167)

<a id="rule-7d43ad247baf6"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_fence_view_async_shared` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L157)

<a id="rule-1a88adee447b5"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_fence_view_shared` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L161)

<a id="rule-dfe2f1234ff8c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_wgmma_reg_smem` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L331)

<a id="rule-f50b4b1c664f8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_wgmma_reg_smem` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L213)

<a id="rule-30bf5e5ec985a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_wgmma_reg_smem` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L213)

<a id="rule-098b7edebf714"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_wgmma_reg_smem` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L223)

<a id="rule-ae070f61c50c5"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。共享内存配置 `synclog_length_wgmma_reg_smem` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L217)

<a id="rule-3613c62b534c4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_arrive` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L317)

<a id="rule-82da3a3e99828"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L199)

<a id="rule-4c74c775b3f9a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L199)

<a id="rule-d16859c1a9f07"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L209)

<a id="rule-1db70dd969ca4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L203)

<a id="rule-bfb792253bbd1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_commit_batch` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L325)

<a id="rule-940ee53a7f8ff"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_commit_batch` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L207)

<a id="rule-1ac792e9ffc23"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_commit_batch` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L207)

<a id="rule-ccd151594ee41"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_commit_batch` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L217)

<a id="rule-d4eb90ceddd20"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_commit_batch` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L211)

<a id="rule-b6e1ac50cdddc"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_wait` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L321)

<a id="rule-4e134fd023616"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L203)

<a id="rule-7edaae87cfe2e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L203)

<a id="rule-928b0221645b4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L213)

<a id="rule-9cbe185b64d26"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_enable_warpgroup_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L207)

<a id="rule-a09029de6251c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_arrive` 取 `28`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L318)

<a id="rule-ec82b577b0234"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_arrive` 取 `28`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L200)

<a id="rule-33eccc75fbbdb"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_arrive` 取 `28`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L200)

<a id="rule-6af2bea51d49a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_arrive` 取 `28`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L210)

<a id="rule-7ddaffacd37e9"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_arrive` 取 `28`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L204)

<a id="rule-2b57c60378c07"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_commit_batch` 取 `30`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L326)

<a id="rule-16298e6c43bfc"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_commit_batch` 取 `30`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L208)

<a id="rule-7c6f55809bcae"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_commit_batch` 取 `30`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L208)

<a id="rule-5c1433be4d89f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_commit_batch` 取 `30`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L218)

<a id="rule-377345ea7bcfe"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_commit_batch` 取 `30`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L212)

<a id="rule-c46a628fc37c6"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_wait` 取 `29`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L322)

<a id="rule-7f0cac1dbe810"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_wait` 取 `29`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L204)

<a id="rule-8c29465c6be90"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_wait` 取 `29`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L204)

<a id="rule-5fb208fcdd271"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_wait` 取 `29`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L214)

<a id="rule-baef11cd7065b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_header_warpgroup_wait` 取 `29`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L208)

<a id="rule-1e150b641cc1a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_arrive` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L319)

<a id="rule-2609255b8ea0b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_arrive` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L201)

<a id="rule-aa715b3bf75fa"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_arrive` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L201)

<a id="rule-173e5ae4cb00c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_arrive` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L211)

<a id="rule-57b6f96d03873"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_arrive` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L205)

<a id="rule-f15a98c6d62ce"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_commit_batch` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L327)

<a id="rule-e38b90190d2b0"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_commit_batch` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L209)

<a id="rule-2383e63e4771f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_commit_batch` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L209)

<a id="rule-eeec88149f0f2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_commit_batch` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L219)

<a id="rule-87e06c27459fc"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_commit_batch` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L213)

<a id="rule-febd67826cc5b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_wait` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L323)

<a id="rule-72436550f1209"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_wait` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L205)

<a id="rule-917705e7ab731"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_wait` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L205)

<a id="rule-efba1dad294af"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_wait` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L215)

<a id="rule-e24b38ac8db4f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。参与组或分组 `synclog_length_warpgroup_wait` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L209)

<a id="rule-f671e450c8b8e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive_cluster` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L237)

<a id="rule-3be68a5f635ee"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive_cluster` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L130)

<a id="rule-b5ce527062d53"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive_cluster` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L130)

<a id="rule-5917c177187ff"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive_cluster` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L133)

<a id="rule-5c4d6a06044aa"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive_cluster` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L130)

<a id="rule-00d4becc323ee"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L241)

<a id="rule-d6f50c013144f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L133)

<a id="rule-1ceb48ace7f96"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L133)

<a id="rule-b320de964ec4e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L137)

<a id="rule-9514d2bbd7ad2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L133)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
