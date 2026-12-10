# PORTABLE · 内核配置如何取值（47）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0bb28ee15d0b3"></a> `DefaultKernel`。块配置 `kBlockSizeI` 取 `kSupports64x128 && kMaxK > 64 ? 128 : 64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L57)

<a id="rule-6aaec97424a03"></a> `DefaultKernel`。块配置 `kBlockSizeJ` 取 `kPreload && kMaxK > 64 ? 128 : 64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L61)

<a id="rule-83f417c7a5c7f"></a> `DefaultKernel`。块配置 `kBlockSizeJ` 取 `kPreload && kMaxK > 64 ? 128 : 64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L61)

<a id="rule-40b9bb17c0bbb"></a> `DefaultMma`。对齐要求 `kAlignmentScale` 取 `128 / sizeof_bits<bfloat16_t>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma_bf16.h#L174)

<a id="rule-bb0c61b081b41"></a> `DefaultMma`。对齐要求 `kAlignmentScale` 取 `128 / sizeof_bits<bfloat16_t>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma_bf16.h#L222)

<a id="rule-ab0bf8256af2b"></a> `DefaultMma`。对齐要求 `kAlignmentScale` 取 `128 / sizeof_bits<bfloat16_t>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma_bf16.h#L273)

<a id="rule-b9060a04a9f0b"></a> `DefaultMma`。对齐要求 `kAlignmentScale` 取 `128 / sizeof_bits<bfloat16_t>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma_bf16.h#L326)

<a id="rule-6e0727ee3abc6"></a> `DefaultMma`。对齐要求 `kAlignmentScale` 取 `128 / sizeof_bits<half_t>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma.h#L56)

<a id="rule-efc5b387f6d08"></a> `DefaultMma`。对齐要求 `kAlignmentScale` 取 `128 / sizeof_bits<half_t>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma.h#L105)

<a id="rule-384e88c27a718"></a> `DefaultMma`。对齐要求 `kAlignmentScale` 取 `128 / sizeof_bits<half_t>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma.h#L159)

<a id="rule-86309fd9a5b50"></a> `DefaultMma`。对齐要求 `kAlignmentScale` 取 `128 / sizeof_bits<half_t>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma.h#L213)

<a id="rule-4eaa1edacb958"></a> `DefaultMma`。分支 `编译分支 ENABLE_FP8`。对齐要求 `kAlignmentScale` 取 `128 / sizeof_bits<half_t>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma.h#L268)

<a id="rule-951aa1ffd0787"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L202)

<a id="rule-02a6281ba2415"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L364)

<a id="rule-7a56f62f0aa9e"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L530)

<a id="rule-532b22ef95209"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L695)

<a id="rule-8cc1cf3600719"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1201)

<a id="rule-365de25f1e974"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1361)

<a id="rule-9682e972b1beb"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1520)

<a id="rule-0892bfc516415"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1680)

<a id="rule-ecfc3a2aed9d8"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L202)

<a id="rule-9bbb34405d609"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L364)

<a id="rule-9b67d0d50f156"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L530)

<a id="rule-36ae43397c985"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L695)

<a id="rule-ce8c9645e501c"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1201)

<a id="rule-d05ffd5673562"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1361)

<a id="rule-5bc95aaafe8a8"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1520)

<a id="rule-9b726b31eef95"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1680)

<a id="rule-e6e9e404c581b"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L202)

<a id="rule-c8bffd4ef344d"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L364)

<a id="rule-5e4a4c300eedf"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L530)

<a id="rule-42fd65c128f7b"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L695)

<a id="rule-9728fcd565d77"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1201)

<a id="rule-df03f6c6eade8"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1361)

<a id="rule-3dad0dab6b0a8"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1520)

<a id="rule-24e7fb898ee93"></a> `DefaultMmaCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1680)

<a id="rule-64c1c8ad074f6"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L203)

<a id="rule-79edb24dae9c2"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L365)

<a id="rule-e20b2a57693a2"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L531)

<a id="rule-ec5c59f8d4642"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L696)

<a id="rule-e5126afd5c21f"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1202)

<a id="rule-dfbc04bc17a2e"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1362)

<a id="rule-d8d815387917c"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1521)

<a id="rule-717577529e742"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1681)

<a id="rule-8998e68586f8f"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L203)

<a id="rule-7c6e433049e4b"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L365)

<a id="rule-1c4a8529a2890"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L531)

<a id="rule-ca22a65b8fbc1"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L696)

<a id="rule-fd7b1f8087b3e"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1202)

<a id="rule-9eafe83ccaade"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1362)

<a id="rule-812db2dcbd47f"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1521)

<a id="rule-c0b6125a9a653"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1681)

<a id="rule-0756f1cb5201e"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L203)

<a id="rule-d59049180d011"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L365)

<a id="rule-1c925009e5f92"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L531)

<a id="rule-e5239cb0a269b"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L696)

<a id="rule-704d96c3da524"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1202)

<a id="rule-0a9b909a31f39"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1362)

<a id="rule-878738efc74fd"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1521)

<a id="rule-8bd6b7c47dd8a"></a> `DefaultMmaCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1681)

<a id="rule-9bdf05383a44d"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L204)

<a id="rule-ce12c7eb1c9fe"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L366)

<a id="rule-b2725fe1d82ba"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L532)

<a id="rule-1de615d2fdf33"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L697)

<a id="rule-2d2343afae98a"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1203)

<a id="rule-8112201dc8778"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1363)

<a id="rule-24d57d9523513"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1522)

<a id="rule-4d082f66ac03d"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1682)

<a id="rule-c2ca8bd9a6336"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L204)

<a id="rule-a869fdfe49a47"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L366)

<a id="rule-3cfdeec85276a"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L532)

<a id="rule-6956ceca3df06"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L697)

<a id="rule-8e969164a647f"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1203)

<a id="rule-f92ae837b70b5"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1363)

<a id="rule-ec3bc5edd2cdb"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1522)

<a id="rule-4a06ae7f95f75"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1682)

<a id="rule-ad460fdbcbeb5"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L204)

<a id="rule-9870c391fee09"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L366)

<a id="rule-7d472ef99ca0c"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L532)

<a id="rule-b913e6ac4a8a3"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L697)

<a id="rule-1270a81072385"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1203)

<a id="rule-93639625c0528"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1363)

<a id="rule-773b19de1ecf2"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1522)

<a id="rule-69829573ebc00"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1682)

<a id="rule-4d829fb2e83f5"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L198)

<a id="rule-52c33b5f38c04"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L360)

<a id="rule-133c27b279978"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L526)

<a id="rule-6ae4ead4de8cf"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L691)

<a id="rule-a780e689fb8dc"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1197)

<a id="rule-d7d7391bd2cb7"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1357)

<a id="rule-2fe9808b10484"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1516)

<a id="rule-3a49a8bb9d339"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1676)

<a id="rule-a3c947064f760"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L198)

<a id="rule-1368d9cfbc06a"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L360)

<a id="rule-e5712114f03d1"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L526)

<a id="rule-5cb3540c4d16d"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L691)

<a id="rule-c667840eb7b41"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1197)

<a id="rule-cc82809a52d08"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1357)

<a id="rule-a1b85aca3d782"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1516)

<a id="rule-7f764668e2b93"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1676)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
