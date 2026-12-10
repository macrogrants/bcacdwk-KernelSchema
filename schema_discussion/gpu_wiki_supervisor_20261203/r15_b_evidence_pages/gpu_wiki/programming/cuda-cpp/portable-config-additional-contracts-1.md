# PORTABLE · 配置与计算方式（1）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-04a4fc43730ab2f"></a> 配置 `TRTLLM_BATCH_PREFILL_SHAPES` 在本体取 `[(4, 16, 2, 1), (4, 32, 4, 5), (4, 64, 4, 8), (128, 16, 2, 5), (128, 32, 4, 1), (128, 64, 2, 8), (256, 16, 4, 8), (256, 32, 2, 8), (256, 64, 4, 1), (256, 64, 4, 5)]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L408)

<a id="contract-6a19a51597a6260"></a> 配置 `_SHAPES` 在本体取 `[(192, 256, 4096, 256), (192, 256, 4096, 192), (192, 42, 4096, 256), (192, 42, 4096, 192), (192, 32, 4096, 256), (192, 16, 4096, 256), (192, 8, 4096, 256)]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_cp_async.py#L53)

<a id="contract-872344e0ab9d3aa"></a> 配置 `kElementsPerElementE` 在本体取 `Gemm::kElementsPerElementE`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L127)

<a id="contract-a29d30cd2b242fc"></a> 配置 `kElementsPerElementE` 在本体取 `Gemm::kElementsPerElementE`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L127)

<a id="contract-ffecef0e7e4b6e6"></a> 配置 `kElementsPerElementE` 在本体取 `Gemm::kElementsPerElementE`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L175)

<a id="contract-c546f450247ebb8"></a> 配置 `kElementsPerElementE` 在本体取 `Gemm::kElementsPerElementE`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L127)

<a id="contract-d273e9449030bae"></a> 配置 `kElementsPerElementE` 在本体取 `Gemm::kElementsPerElementE`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L127)

<a id="contract-0c118cc6b26dd21"></a> 配置 `kElementsPerElementE` 在本体取 `Gemm::kElementsPerElementE`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L175)

<a id="contract-32a360211b1c04d"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L135)

<a id="contract-42c32036021c7bd"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L135)

<a id="contract-146143804103a3e"></a> 配置 `kMaxDForSmallDKernel` 在本体取 `128`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L7)

<a id="contract-f09324d85fe8d83"></a> `AgentRle`。配置 `SYNC_AFTER_LOAD` 在本体取 `(AgentRlePolicyT::LOAD_ALGORITHM != BLOCK_LOAD_DIRECT)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L175)

<a id="contract-babd7b87eafcf28"></a> `Array`。配置 `kElementsPerStoredItem` 在本体取 `int(sizeof(Storage) * 8) / sizeof_bits<T>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array_subbyte.h#L69)

<a id="contract-b0556b895f095c6"></a> `Array`。配置 `kElementsPerStoredItem` 在本体取 `int(sizeof(Storage) * 8) / sizeof_bits<T>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array_subbyte.h#L69)

<a id="contract-1a5ff48d6c2a2ff"></a> `Array`。配置 `kElementsPerStoredItem` 在本体取 `int(sizeof(Storage) * 8) / sizeof_bits<T>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array_subbyte.h#L69)

<a id="contract-61aa6165478525a"></a> `Conv2d.run`。配置 `epilogue_args` 在本体取 `[alpha, beta]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L826)

<a id="contract-dd0246289017079"></a> `Conv2d.run`。配置 `epilogue_args` 在本体取 `[alpha, beta]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L826)

<a id="contract-9ee05fcec7e22fc"></a> `Conv2d.run`。配置 `epilogue_args` 在本体取 `[alpha, beta]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L820)

<a id="contract-818ebdbccbb0b5d"></a> `CtaLaunchParams`。配置 `kMaxKernelSelectionPasses` 在本体取 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L246)

<a id="contract-b142687a10b9b89"></a> `DefaultMmaTensorOp`。配置 `LoadInstructionK` 在本体取 `128 / sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/default_mma_tensor_op.h#L67)

<a id="contract-b3d9f08fba7aab4"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L1135)

<a id="contract-9fa3b0fc9287036"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L1168)

<a id="contract-564f254941c3a99"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1392)

<a id="contract-ff130da31b38254"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1425)

<a id="contract-b87fe77196e859b"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1477)

<a id="contract-26704195e0b302b"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1510)

<a id="contract-bae7972b4196c6a"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1477)

<a id="contract-8acedf681899325"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1510)

<a id="contract-03796bffd64da8f"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1501)

<a id="contract-c84c2b40686b3be"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1534)

<a id="contract-6be42d615ecd608"></a> `Direct2dConvFixedStrideDilationTileDescription.__init__`。配置 `self.threadblock_shape` 在本体取 `[threadblock_output_shape[0] * threadblock_output_shape[1] * threadblock_output_shape[2], threadblock_output_shape[3], filter_shape[0] * filter_shape[1]]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L1316)

<a id="contract-eb73d9ace7b5290"></a> `DqMmaBase`。配置 `BiasElementsPerStage` 在本体取 条件 `hasZero(DequantOp)` 成立时选 `Shape::kN`，否则选 `0`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L75)

<a id="contract-70fc241a3db69bc"></a> `EVTFrontendBase.add_imm`。配置 `load_node.tensor` 在本体取 `{'tensor': value, 'is_constant': True}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L202)

<a id="contract-3ded2efb98acd80"></a> `EVTFrontendBase.add_imm`。配置 `load_node.tensor` 在本体取 `{'tensor': value, 'is_constant': True}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L202)

<a id="contract-3244907bd672171"></a> `EVTFrontendBase.add_imm`。配置 `load_node.tensor` 在本体取 `{'tensor': value, 'is_constant': True}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L192)

<a id="contract-0f203c95ec43611"></a> `EVTFrontendBase.add_load_node`。配置 `load_node.tensor` 在本体取 `{'tensor': example}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L178)

<a id="contract-aed9c03d1e0e752"></a> `EVTFrontendBase.add_load_node`。配置 `load_node.tensor` 在本体取 `{'tensor': example}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L178)

<a id="contract-593b857ef81fb63"></a> `EVTFrontendBase.add_load_node`。配置 `load_node.tensor` 在本体取 `{'tensor': example}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L169)

<a id="contract-f09a851fd2d9aae"></a> `EVTFrontendBase.set_store_tensor`。配置 `meta.store_tensor` 在本体取 `{'tensor': example}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L150)

<a id="contract-f8c1e28c4a54c5d"></a> `EVTFrontendBase.set_store_tensor`。配置 `meta.store_tensor` 在本体取 `{'tensor': example}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L150)

<a id="contract-739ef596d49ed17"></a> `EVTFrontendBase.set_store_tensor`。配置 `meta.store_tensor` 在本体取 `{'tensor': example}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L141)

<a id="contract-28af4a1afb57795"></a> `EVTTestBed.verify`。配置 `epilogue_args` 在本体取 `{}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/evt/utils/evt_testbed.py#L151)

<a id="contract-18cd9b3cc2dd106"></a> `EVTTestBed.verify`。配置 `epilogue_args` 在本体取 `{}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/evt/utils/evt_testbed.py#L151)

<a id="contract-ba15504fd9c7f9d"></a> `EVTTestBed.verify`。配置 `epilogue_args` 在本体取 `{}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/evt/utils/evt_testbed.py#L151)

<a id="contract-dbf62ab45d17fad"></a> `EmitGemmUniversal3xInstance.emit`。配置 `alignment_c` 在本体取 `get_tma_alignment(operation.C.element) if is_tma_epilogue(operation.epilogue_schedule) and opcode_class_epi != OpcodeClass.Simt else operation.C.alignment`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1024)

<a id="contract-6723513407c851c"></a> `EmitGemmUniversal3xInstance.emit`。配置 `alignment_c` 在本体取 `get_tma_alignment(operation.C.element) if is_tma_epilogue(operation.epilogue_schedule) and opcode_class_epi != OpcodeClass.Simt else operation.C.alignment`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1042)

<a id="contract-2e1762b9d0c4d84"></a> `EmitGemmUniversal3xInstance.emit`。配置 `alignment_c` 在本体取 `get_tma_alignment(operation.C.element) if is_tma_epilogue(operation.epilogue_schedule) and opcode_class_epi != OpcodeClass.Simt else operation.C.alignment`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1042)

<a id="contract-309944deaa1c4f4"></a> `EmitGemmUniversal3xInstance.emit`。配置 `alignment_d` 在本体取 `get_tma_alignment(operation.D.element) if is_tma_epilogue(operation.epilogue_schedule) and opcode_class_epi != OpcodeClass.Simt else operation.D.alignment`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1027)

<a id="contract-c508d9f3ab5b6a5"></a> `EmitGemmUniversal3xInstance.emit`。配置 `alignment_d` 在本体取 `get_tma_alignment(operation.D.element) if is_tma_epilogue(operation.epilogue_schedule) and opcode_class_epi != OpcodeClass.Simt else operation.D.alignment`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1045)

<a id="contract-fbd3b2d52a34240"></a> `EmitGemmUniversal3xInstance.emit`。配置 `alignment_d` 在本体取 `get_tma_alignment(operation.D.element) if is_tma_epilogue(operation.epilogue_schedule) and opcode_class_epi != OpcodeClass.Simt else operation.D.alignment`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1045)

<a id="contract-a0c6731d969056d"></a> `Fused_Moe_Kernel_traits_sm80`。配置 `kGmemElementPerLoad` 在本体取 `sizeof(cute::uint128_t) / sizeof(ElementOutput)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L145)

<a id="contract-1fb6ab621e340e4"></a> `GemvBlockScaled`。配置 `kElementsPerAccess` 在本体取 `kElementsPerAccess_`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L140)

<a id="contract-29e85c6e740e262"></a> `GemvBlockScaled`。配置 `kElementsPerAccess` 在本体取 `kElementsPerAccess_`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L140)

<a id="contract-47e74c9fe1d71e7"></a> `LayoutDetailsB`。配置 `ElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<bfloat16_t>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L59)

<a id="contract-5451441ba2a8089"></a> `LayoutDetailsB`。配置 `ElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<cutlass::float_e4m3_t>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L73)

<a id="contract-ccdc2a6453e03d0"></a> `LayoutDetailsB`。配置 `ElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<half_t>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L50)

<a id="contract-2b43247279d0c6b"></a> `LayoutDetailsB`。配置 `ElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<uint4b_t>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L108)

<a id="contract-87789bfb80fb49c"></a> `LayoutDetailsB`。配置 `ElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<uint8_t>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L93)

<a id="contract-216709e401449b6"></a> `LayoutDetailsB`。配置 `ElementsPerCacheLine` 在本体取 `128 * 8 / sizeof_bits<uint4b_t>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L103)

<a id="contract-efd17f401c8fd14"></a> `LayoutDetailsB`。配置 `ElementsPerCacheLine` 在本体取 `128 * 8 / sizeof_bits<uint8_t>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L68)

<a id="contract-d3adc8417741b7f"></a> `LayoutDetailsB`。配置 `ElementsPerCacheLine` 在本体取 `128 * 8 / sizeof_bits<uint8_t>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L88)

<a id="contract-8e94f9e0019cd8c"></a> `LayoutOut`。配置 `DstElementsPerReg` 在本体取 `32 / sizeof_bits_v<DstType>`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L999)

<a id="contract-573599502fa4faa"></a> `LayoutOut`。配置 `DstElementsPerReg` 在本体取 `32 / sizeof_bits_v<DstType>`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L999)

<a id="contract-e01cb91bd6381a4"></a> `LayoutOut`。配置 `DstElementsPerReg` 在本体取 `32 / sizeof_bits_v<DstType>`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1016)

<a id="contract-8550f16a3a32f6f"></a> `LayoutOut`。配置 `DstElementsPerReg` 在本体取 `32 / sizeof_bits_v<DstType>`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L999)

<a id="contract-694e0f91353f7bc"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessA` 在本体取 `128 / cutlass::sizeof_bits<TypeA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L73)

<a id="contract-22484d3b87a23d6"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessA` 在本体取 `128 / cutlass::sizeof_bits<TypeA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L98)

<a id="contract-d5731844d4942ea"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessA` 在本体取 `128 / cutlass::sizeof_bits<TypeA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L123)

<a id="contract-4ea9142f10b5946"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessA` 在本体取 `128 / cutlass::sizeof_bits<TypeA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L152)

<a id="contract-fc937b1918e9c3f"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessA` 在本体取 `1`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L45)

<a id="contract-50f4941c2877c0e"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessB` 在本体取 `1`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L46)

<a id="contract-cda0f89377cab56"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessB` 在本体取 `LayoutDetails::ElementsPerAccess`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L74)

<a id="contract-5d7bdd1e75a1c1d"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessB` 在本体取 `LayoutDetails::ElementsPerAccess`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L99)

<a id="contract-80f0dea559da13c"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessB` 在本体取 `LayoutDetails::ElementsPerAccess`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L124)

<a id="contract-8982a6741074335"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessB` 在本体取 `LayoutDetails::ElementsPerAccess`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L153)

<a id="contract-1c16f9d88780275"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessC` 在本体取 `128 / cutlass::sizeof_bits<TypeA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L75)

<a id="contract-957e9a8ee11ef82"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessC` 在本体取 `128 / cutlass::sizeof_bits<TypeA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L100)

<a id="contract-1bf0c7e8ce976c1"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessC` 在本体取 `128 / cutlass::sizeof_bits<TypeA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L125)

<a id="contract-fa15f45f00b84fb"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessC` 在本体取 `128 / cutlass::sizeof_bits<TypeC>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L154)

<a id="contract-21b3aa04159b2c8"></a> `MixedGemmArchTraits`。配置 `ElementsPerAccessC` 在本体取 `1`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L47)

<a id="contract-48aaaa6a21b2bbe"></a> `Options`。配置 `kElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L820)

<a id="contract-99326e378827ff8"></a> `Options`。配置 `kElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L820)

<a id="contract-404056a7cf95e10"></a> `OutputTileThreadLayout`。配置 `kElementsPerAccess` 在本体取 `ElementsPerAccess`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L397)

<a id="contract-6cb0a07c47d9f11"></a> `OutputTileThreadLayout`。配置 `kElementsPerAccess` 在本体取 `ElementsPerAccess`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L397)

<a id="contract-a27f79b0f3a0ca0"></a> `OutputTileThreadLayout`。配置 `kElementsPerAccess` 在本体取 `ElementsPerAccess`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L397)

<a id="contract-805c395d8e03697"></a> `TestbedGrouped`。配置 `ElementsPerAccessA` 在本体取 `128 / cutlass::sizeof_bits<ElementA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1142)

<a id="contract-8f9d05f2fb40f99"></a> `TestbedGrouped`。配置 `ElementsPerAccessA` 在本体取 `128 / cutlass::sizeof_bits<ElementA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1142)

<a id="contract-c05e2a6281614f7"></a> `TestbedGrouped`。配置 `ElementsPerAccessA` 在本体取 `128 / cutlass::sizeof_bits<ElementA>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1142)

<a id="contract-44fd4964e727dd9"></a> `TestbedGrouped`。配置 `ElementsPerAccessB` 在本体取 `128 / cutlass::sizeof_bits<ElementB>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1143)

<a id="contract-9c97d67c0fb9752"></a> `TestbedGrouped`。配置 `ElementsPerAccessB` 在本体取 `128 / cutlass::sizeof_bits<ElementB>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1143)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
