# SM90 · 内核配置如何取值（20）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-030f33655660e"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L105)

<a id="rule-45719a5fa8947"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L104)

<a id="rule-754a061e8514d"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L105)

<a id="rule-43fadd7a76f7b"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L105)

<a id="rule-877613ae0d674"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L106)

<a id="rule-bafe697e38f51"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L106)

<a id="rule-7c5880bf8c79c"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L105)

<a id="rule-787076e0eadd4"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L106)

<a id="rule-61cfbb2df2a09"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L106)

<a id="rule-b70c5b75ead7e"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L104)

<a id="rule-3a1340f9c440e"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L104)

<a id="rule-a2d3db54e0029"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L103)

<a id="rule-fba7adb9f8147"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L104)

<a id="rule-4cb91b87857e2"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L104)

<a id="rule-5aa419216ff22"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L103)

<a id="rule-e1abdb97fc9b6"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L103)

<a id="rule-d66b10f672a3c"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L102)

<a id="rule-68530be328aa2"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L103)

<a id="rule-d06defb7c206c"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L103)

<a id="rule-7f40d425808df"></a> `SM90StructuredSparseCompressor`。线程数 `MaxThreadsPerBlock` 取 `TensorEAtomM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L109)

<a id="rule-082a322861d41"></a> `SM90StructuredSparseCompressor`。线程数 `MaxThreadsPerBlock` 取 `TensorEAtomM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L109)

<a id="rule-148ba3ef7144f"></a> `SM90StructuredSparseCompressor`。线程数 `MaxThreadsPerBlock` 取 `TensorEAtomM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L108)

<a id="rule-e13b6cff8b923"></a> `SM90StructuredSparseCompressor`。线程数 `MaxThreadsPerBlock` 取 `TensorEAtomM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L109)

<a id="rule-3fb1446953be0"></a> `SM90StructuredSparseCompressor`。线程数 `MaxThreadsPerBlock` 取 `TensorEAtomM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L109)

<a id="rule-d1ac4af98832f"></a> `SM90StructuredSparseCompressorLegacy`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L245)

<a id="rule-37528f4202737"></a> `SM90StructuredSparseCompressorLegacy`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L247)

<a id="rule-57aad9b98d5bf"></a> `SM90StructuredSparseCompressorLegacy`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L247)

<a id="rule-7783182e504c6"></a> `SM90StructuredSparseCompressorLegacy`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L248)

<a id="rule-80752a7534c28"></a> `SM90StructuredSparseCompressorLegacy`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L250)

<a id="rule-2311c3e14bc2e"></a> `SM90StructuredSparseCompressorLegacy`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L250)

<a id="rule-d88708f8511fe"></a> `SM90StructuredSparseCompressorLegacy`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L249)

<a id="rule-19d62b09f3340"></a> `SM90StructuredSparseCompressorLegacy`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L251)

<a id="rule-e250bc2cbf1ba"></a> `SM90StructuredSparseCompressorLegacy`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L251)

<a id="rule-85aedd99c7349"></a> `SM90StructuredSparseCompressorLegacy`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L259)

<a id="rule-b7a6bf0b0872f"></a> `SM90StructuredSparseCompressorLegacy`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L261)

<a id="rule-691892b1d7a82"></a> `SM90StructuredSparseCompressorLegacy`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L261)

<a id="rule-35c7c194810bc"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L254)

<a id="rule-7dda7214702c1"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L256)

<a id="rule-f2608a0715881"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L256)

<a id="rule-d87ab7f3f0046"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L255)

<a id="rule-824b60bbe1c5b"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L257)

<a id="rule-6aad07fcd098b"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L257)

<a id="rule-f95ab9cf9d645"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L253)

<a id="rule-41c7788ddf26c"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L255)

<a id="rule-b3ae075260502"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L255)

<a id="rule-4220daf1e20e8"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L252)

<a id="rule-fd8d033ca3a30"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L254)

<a id="rule-fa6931ac598c3"></a> `SM90StructuredSparseCompressorLegacy`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L254)

<a id="rule-7850ebeff3eea"></a> `SM90StructuredSparseCompressorLegacy`。线程数 `MaxThreadsPerBlock` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L258)

<a id="rule-a560486c69c23"></a> `SM90StructuredSparseCompressorLegacy`。线程数 `MaxThreadsPerBlock` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L260)

<a id="rule-4238b7e7956ec"></a> `SM90StructuredSparseCompressorLegacy`。线程数 `MaxThreadsPerBlock` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L260)

<a id="rule-7b7a0a4c94841"></a> `ScaledAccPerColBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L386)

<a id="rule-cbbe4f8394c05"></a> `ScaledAccPerColBiasPerRowScaleScatter`。A 的元素对齐 `AlignmentAux` 取 `AlignmentOutput`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L426)

<a id="rule-fe1b03647823c"></a> `ScaledAccPerRowBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L370)

<a id="rule-691c84ed10b67"></a> `ScaledAccPerRowBiasPerColScaleScatter`。A 的元素对齐 `AlignmentAux` 取 `AlignmentOutput`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L406)

<a id="rule-7c5e3409a03ca"></a> `ScratchMem::ScratchMem`。分支 `编译分支 !(IS_MLA)`。对齐要求 `alignment` 取 `sizeof(Vec<IOHead, ctaNbValidQHeads>)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L505)

<a id="rule-26d1616438b97"></a> `SharedStorage`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L403)

<a id="rule-f2bf672938fef"></a> `SharedStorage`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L398)

<a id="rule-571a6fc461aa1"></a> `SharedStorage`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L403)

<a id="rule-5b4c8cea3b9ff"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L274)

<a id="rule-dad75c409f3ff"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L268)

<a id="rule-b25db73d0dd74"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L268)

<a id="rule-3c3a86d8765be"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L288)

<a id="rule-3740513f89665"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L288)

<a id="rule-5ebc3ea58d167"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L293)

<a id="rule-2cb27713a04bb"></a> `SharedStorage`。缩放项 `scale_elements` 取 `elements_per_smem_scale()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L376)

<a id="rule-88609804c4245"></a> `SharedStorage`。缩放项 `scale_elements` 取 `elements_per_smem_scale()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L368)

<a id="rule-8c82ef753885a"></a> `SharedStorage::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L375)

<a id="rule-0fa8ccc6137ca"></a> `SharedStorage::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L370)

<a id="rule-636b03b7a72b4"></a> `SharedStorage::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L375)

<a id="rule-4bb1f344f0342"></a> `SharedStorage::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L501)

<a id="rule-a4d1a123da95f"></a> `SharedStorage::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L496)

<a id="rule-be24f8d96e91a"></a> `SharedStorage::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L501)

<a id="rule-52a64c96c9c29"></a> `SharedStorage::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L819)

<a id="rule-cdfb251dceab7"></a> `SharedStorage::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L812)

<a id="rule-cfcbe5c37f6b3"></a> `SharedStorage::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L819)

<a id="rule-8a32a5c2b35c0"></a> `SharedStorage::mma`。缩放项 `ScaleMsPerWave` 取 `ScaleMsPerTile == 1 ? 1 : ScaleMsPerTile / NumSplitsM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L865)

<a id="rule-12fcc22677273"></a> `SharedStorage::mma`。缩放项 `ScaleMsPerWave` 取 `ScaleMsPerTile == 1 ? 1 : ScaleMsPerTile / NumSplitsM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L865)

<a id="rule-b35719b4fb1a1"></a> `Sm90AuxAllReduce`。对齐要求 `kAlignment` 取 `128 / sizeof_bits_v<ElementT>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L41)

<a id="rule-0d733ede31a8d"></a> `Sm90AuxAllReduce::get_consumer_store_callbacks`。线程数 `NumThreads` 取 `size(decltype(args.tiled_mma){})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L289)

<a id="rule-e4930ad4dd93d"></a> `Sm90AuxArrayLoad`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideMNL, StrideMNL>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L621)

<a id="rule-6907609c54a13"></a> `Sm90AuxArrayStore`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideMNL, StrideMNL>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L514)

<a id="rule-1dcfe4f9bbd3b"></a> `Sm90AuxStore`。步幅 `IsHierarchicalStride` 取 `cute::is_tuple<cute::tuple_element_t<0, StrideMNL>>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L107)

<a id="rule-43fb05818994c"></a> `Sm90GatedActivation::get_consumer_store_callbacks`。tile 配置 `TileM` 取 `CUTE_STATIC_V(size(tiler_m))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/sm90_visitor_gated_act.hpp#L239)

<a id="rule-a6685ffccc42a"></a> `Sm90GatedActivation::get_consumer_store_callbacks`。tile 配置 `TileN` 取 `CUTE_STATIC_V(size(tiler_n))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/sm90_visitor_gated_act.hpp#L240)

<a id="rule-e83877785793f"></a> `Sm90LinCombAuxAllReduce`。A 的元素对齐 `AlignmentAux` 取 `128 / cute::sizeof_bits_v<ElementAux_>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L308)

<a id="rule-420e195741114"></a> `Sm90RowBroadcast::get_consumer_store_callbacks`。tile 配置 `EpiTiles` 取 `decltype(size(shape_div(take<0,2>(args.tile_shape_mnk), args.epi_tile)))::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L679)

<a id="rule-895fcb98f5b62"></a> `Sm90RowBroadcast::get_producer_load_callbacks`。tile 配置 `EpiTiles` 取 `decltype(size(shape_div(take<0,2>(args.tile_shape_mnk), args.epi_tile)))::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L617)

<a id="rule-2988cded7656e"></a> `Sm90ScalarBroadcastImpl.__init__`。计数 `self.broadcast_count` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/backend/sm90_nodes.py#L137)

<a id="rule-727f12e7bd03b"></a> `Sm90ScalarBroadcastImpl.__init__`。计数 `self.broadcast_count` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm90_nodes.py#L137)

<a id="rule-5973e9062e393"></a> `Sm90ScalarBroadcastImpl.__init__`。计数 `self.broadcast_count` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm90_nodes.py#L137)

<a id="rule-1db34adbf1436"></a> `Sm90ScatterPtrArray::get_consumer_store_callbacks`。tile 配置 `NumValTile` 取 `product(take<0,2>(shape(cD_epi)))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L289)

<a id="rule-bf72624c9e6fa"></a> `Sm90ScatterPtrArray::get_consumer_store_callbacks`。线程数 `NumThreads` 取 `CUTE_STATIC_V(size(args.tiled_copy))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L288)

<a id="rule-159fcaf35aa61"></a> `Sm90ScatterPtrArray::get_consumer_store_callbacks`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideOutput>())`。线程数 `ThreadsMajor` 取 `size<1>(args.epi_tile) / VecSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L301)

<a id="rule-925917060cca3"></a> `Sm90ScatterPtrArray::get_consumer_store_callbacks`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideOutput>())`。线程数 `ThreadsMinor` 取 `NumThreads / ThreadsMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L302)

<a id="rule-f86b52f0aca63"></a> `Sm90ScatterPtrArray::get_consumer_store_callbacks`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideOutput>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideOutput>())`。线程数 `ThreadsMajor` 取 `size<0>(args.epi_tile) / VecSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L308)

<a id="rule-57722776cc29e"></a> `Sm90ScatterPtrArray::get_consumer_store_callbacks`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideOutput>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideOutput>())`。线程数 `ThreadsMinor` 取 `NumThreads / ThreadsMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L309)

<a id="rule-a2b7a6c27bf53"></a> `Sm90SsdBuilder`。tile 配置 `epi_tile_m` 取 `size<0>(EpilogueTile{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L95)

<a id="rule-7203b4145b59c"></a> `Sm90SsdBuilder`。tile 配置 `epi_tile_n` 取 `size<1>(EpilogueTile{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L96)

<a id="rule-c347292fc3122"></a> `Sm90SsdBuilder`。流水级数 `StagesX` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L67)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
