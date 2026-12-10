# SM70 · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-832c380a3631b"></a> `mma_pipelined_wmma_sm70`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L704)

<a id="rule-a704cec58d7cd"></a> `mma_pipelined_wmma_sm70`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L741)

<a id="rule-4edc47035f026"></a> `Epilogue`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L87)

<a id="rule-462711a6ed54c"></a> `Epilogue`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L103)

<a id="rule-4f7d1bf7333c2"></a> `Epilogue`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L103)

<a id="rule-b7d4f22f89810"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L105)

<a id="rule-a21b133fb7b1d"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L107)

<a id="rule-a537d6918d1e9"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L111)

<a id="rule-ad4f612a40987"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L107)

<a id="rule-9acfd56f1aa1b"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L107)

<a id="rule-65cb70ef830bf"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L107)

<a id="rule-92dfda188f2ec"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L111)

<a id="rule-86accf8737abe"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L111)

<a id="rule-3da32169d4c91"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(cute::size(TiledMma{}))`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L104)

<a id="rule-0c81d65f71885"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(cute::size(TiledMma{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L106)

<a id="rule-062eb4931d733"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(cute::size(TiledMma{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L110)

<a id="rule-f4bffe55b7efc"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(cute::size(TiledMma{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L106)

<a id="rule-5717ac6217a2c"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(cute::size(TiledMma{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L106)

<a id="rule-016134d18235c"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(cute::size(TiledMma{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L106)

<a id="rule-724dfb2880b45"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(cute::size(TiledMma{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L110)

<a id="rule-1679eb2f0d478"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(cute::size(TiledMma{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L110)

[返回SM70 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2d0674909)
