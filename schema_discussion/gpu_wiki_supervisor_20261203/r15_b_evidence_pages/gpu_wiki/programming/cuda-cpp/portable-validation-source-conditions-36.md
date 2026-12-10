# PORTABLE · 输入与测试条件（36）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-005825f2e012a"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L280)

<a id="rule-6007505e91162"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L272)

<a id="rule-5f4ebace79c16"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L280)

<a id="rule-8f61a55016e34"></a> 测试要求 `tensor_D_hash` 等于 `cached_test_result.D`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L443)

<a id="rule-c90c576780a7c"></a> 测试要求 `tensor_D_hash` 等于 `cached_test_result.D`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L443)

<a id="rule-0a8005b51fc69"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L312)

<a id="rule-2141acfc9cdc8"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L320)

<a id="rule-d825a81af0222"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L312)

<a id="rule-3b4df6e59bb57"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L320)

<a id="rule-faaafd865559c"></a> `KernelMap.init_indices`。断言要求 `get_artifact(indice_path, self.KERNEL_MAP_HASH)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1596)

<a id="rule-69f953c516468"></a> `KernelMap.init_indices`。断言要求 `path.exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1600)

<a id="rule-9d08719022955"></a> `LibcxxTestFormat._evaluate_pass_test`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/format.py#L296)

<a id="rule-f83392b256650"></a> `LibcxxTestFormat._execute`。断言要求 （`is_sh_test`） 或 （`name_ext` 等于 `'.cpp'`） 或 （`name_ext` 等于 `'.mm'`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/format.py#L110)

<a id="rule-d674d5bc154da"></a> `LibcxxTestFormat._execute`。分支 `非（is_sh_test）；非（is_fail_test）；非（is_pass_test）；非（is_runfail_test）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/format.py#L234)

<a id="rule-b79c800def3ea"></a> `LibcxxTestFormat._get_parser`。断言要求 （`False`） 且 （`'parser not found'`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/format.py#L73)

<a id="rule-c90322fc423a7"></a> `MXFP4QuantizeLinearKernel.__init__`。断言要求 `K % MXFP4_SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L189)

<a id="rule-eac5ef12c1879"></a> `MXFP4QuantizeSwizzledKernel.__init__`。断言要求 `K % MXFP4_SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L411)

<a id="rule-ed97f464d2b86"></a> `MXFP8QuantizeLinearKernel.__init__`。断言要求 `K % SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L196)

<a id="rule-43e00c5fc9c17"></a> `MXFP8QuantizeSwizzledKernel.__init__`。断言要求 `K % SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L383)

<a id="rule-cb4a5ba2cce42"></a> `Mamba2SSDTileScheduler.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_tile_scheduler.py#L107)

<a id="rule-9d388a1fa4b5e"></a> `MnnvlMemory.open_mnnvl_memory`。断言要求 `MnnvlMemory.current_mem_offset + aligned_size` 不超过 `MnnvlMemory.current_rank_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L513)

<a id="rule-71a62a0a95507"></a> `MnnvlMemory.open_mnnvl_memory`。断言要求 `all((x == size for x in all_rank_allocate_sizes))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L501)

<a id="rule-c1f602ddbd688"></a> `MnnvlMemory.open_mnnvl_memory`。断言要求 `dev_id` 等于 `MnnvlMemory.dev_id`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L493)

<a id="rule-07e239d9fe635"></a> `MnnvlMemory.open_mnnvl_memory`。断言要求 `len(all_rank_allocate_sizes)` 等于 `comm_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L500)

<a id="rule-557ab1201b820"></a> `MulticastConfig.get_ab_load_block_m`。断言要求 `get_device_arch()` 不等于 `'90a'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L320)

<a id="rule-df8325eea756c"></a> `MulticastConfig.get_ab_load_block_n`。断言要求 `get_device_arch()` 不等于 `'90a'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L325)

<a id="rule-f19921ee4d9be"></a> 测试要求 `errors` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L204)

<a id="rule-0ec4b13e5df85"></a> 测试要求 `errors` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L204)

<a id="rule-8ab01e70d0dcd"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed_interleaved.h#L186)

<a id="rule-e8cf0f8d9fece"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed_interleaved.h#L186)

<a id="rule-2ec2be5b765ab"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed_interleaved.h#L187)

<a id="rule-041ae8109b9fe"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed_interleaved.h#L187)

<a id="rule-dcc0de98fb540"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed_interleaved.h#L188)

<a id="rule-9f08120717bef"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed_interleaved.h#L188)

<a id="rule-49e6f0ef49953"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed_interleaved.h#L259)

<a id="rule-8e61414700157"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed_interleaved.h#L259)

<a id="rule-3615758f18a3f"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed_interleaved.h#L219)

<a id="rule-d752ecda8d85e"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed_interleaved.h#L227)

<a id="rule-c02a086b738aa"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed_interleaved.h#L219)

<a id="rule-da629fcf1bfc4"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed_interleaved.h#L227)

<a id="rule-e97bc0153dbde"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed.h#L168)

<a id="rule-6f2a41b997161"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/multistage_testbed.h#L168)

<a id="rule-f755fe8a47ed3"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed.h#L168)

<a id="rule-c4e4832fb9c06"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed.h#L169)

<a id="rule-4fe42ec678bd3"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/multistage_testbed.h#L169)

<a id="rule-ed0a90316eeff"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed.h#L169)

<a id="rule-4215baa20102b"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed.h#L170)

<a id="rule-715b1ae705c4c"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/multistage_testbed.h#L170)

<a id="rule-60f93ba6c4277"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed.h#L170)

<a id="rule-52a155d87289c"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed.h#L229)

<a id="rule-cf7a47e7223f5"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/multistage_testbed.h#L229)

<a id="rule-82f462022e335"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed.h#L229)

<a id="rule-d9e8ace012bae"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed.h#L204)

<a id="rule-a945b581d1e43"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/multistage_testbed.h#L204)

<a id="rule-c7d1ab1d803c4"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed.h#L204)

<a id="rule-7a7d77612cb41"></a> `NDTensor.as_torch`。断言要求 `view.numel()` 等于 `numel`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/moe_ep/nccl_ep/ndtensor.py#L288)

<a id="rule-b3683712a9224"></a> `NVFP4QuantizeLinearKernel.__init__`。断言要求 `K % NVFP4_SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L181)

<a id="rule-edb5a9981d7e2"></a> `NVFP4QuantizePerTokenKernel.__init__`。断言要求 `K % NVFP4_SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L625)

<a id="rule-4c376d0b6a4e7"></a> `NVFP4QuantizePerTokenKernel.__init__`。断言要求 `dtype` 不等于 `cutlass.Float8E4M3FN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L622)

<a id="rule-6d139e9b80f73"></a> `NVFP4QuantizeSwizzledKernel.__init__`。断言要求 `K % NVFP4_SF_VEC_SIZE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L337)

<a id="rule-2032fc1e5bd1d"></a> `NVFP4QuantizeTMAKernel.__init__`。断言要求 `K % _TMA_COLS_PER_STAGE` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L850)

<a id="rule-0bd30516abcef"></a> `NVFP4QuantizeTMAKernel.__init__`。断言要求 以下条件不成立（`self.is_fp8`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L849)

<a id="rule-dbcbeac59afb1"></a> `NodeBase.broadcast_propagation`。抛出 `RuntimeError` 的分支条件为 `self.tensor` 对象是 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L255)

<a id="rule-6a5e56bea4959"></a> `NodeBase.broadcast_propagation`。抛出 `RuntimeError` 的分支条件为 `self.tensor` 对象是 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L268)

<a id="rule-0d8281b67e956"></a> `NodeBase.broadcast_propagation`。抛出 `RuntimeError` 的分支条件为 `self.tensor` 对象是 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L268)

<a id="rule-ac5fdc465e3d7"></a> `NodeBase.get_underlying_impl`。抛出 `NotImplementedError` 的分支条件为 `self.underlying_impl` 对象是 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L272)

<a id="rule-c277312ada5c5"></a> `NodeBase.get_underlying_impl`。抛出 `NotImplementedError` 的分支条件为 `self.underlying_impl` 对象是 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L285)

<a id="rule-d5e95e32cc894"></a> `NodeBase.get_underlying_impl`。抛出 `NotImplementedError` 的分支条件为 `self.underlying_impl` 对象是 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L285)

<a id="rule-0725110742909"></a> `NodeBase.get_underlying_impl`。抛出 `RuntimeError` 的分支条件为 `self.tensor` 对象是 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L264)

<a id="rule-86e3e1dc6d528"></a> `NodeBase.get_underlying_impl`。抛出 `RuntimeError` 的分支条件为 `self.tensor` 对象是 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L277)

<a id="rule-e0f3abf03315d"></a> `NodeBase.get_underlying_impl`。抛出 `RuntimeError` 的分支条件为 `self.tensor` 对象是 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L277)

<a id="rule-9c7887c7140da"></a> `NodeBase.shape_propagation`。抛出 `RuntimeError` 的分支条件为 `(非（shape is None）) and (非（shape_dim == 1）) and (非（src_dim == 1）) and (非（shape_dim == src_dim）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L228)

<a id="rule-965aa8cf9856e"></a> `NodeBase.shape_propagation`。抛出 `RuntimeError` 的分支条件为 `(非（shape is None）) and (非（shape_dim == 1）) and (非（src_dim == 1）) and (非（shape_dim == src_dim）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L241)

<a id="rule-69afb5a8f4d1d"></a> `NodeBase.shape_propagation`。抛出 `RuntimeError` 的分支条件为 `(非（shape is None）) and (非（shape_dim == 1）) and (非（src_dim == 1）) and (非（shape_dim == src_dim）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L241)

<a id="rule-d686f0dba60df"></a> `PersistentDenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L498)

<a id="rule-d5953f9ebd993"></a> `PersistentDenseGemmKernel.can_implement`。返回 `False` 的分支条件为 以下条件不成立（`self.is_valid_dtypes(ab_dtype, c_dtype)`）。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1730)

<a id="rule-fc38db5a533d8"></a> `PersistentDenseGemmKernel.can_implement`。返回 `False` 的分支条件为 以下条件不成立（`self.is_valid_epilog_store_option(m, n)`）。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1745)

<a id="rule-d1f47936d129f"></a> `PersistentDenseGemmKernel.can_implement`。返回 `False` 的分支条件为 以下条件不成立（`self.is_valid_mma_tiler_and_cluster_shape()`）。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1734)

<a id="rule-4e449a91441fc"></a> `PersistentDenseGemmKernel.can_implement`。返回 `False` 的分支条件为 以下条件不成立（`self.is_valid_tensor_alignment(m, n, k, l, ab_dtype, c_dtype, a_major, b_major, c_major)`）。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1742)

<a id="rule-49bf5de888c01"></a> `PersistentDenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `ab_dtype` 不属于 `acc_ab_compatibility[self.acc_dtype]`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1559)

<a id="rule-cdf55f64045a0"></a> `PersistentDenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `ab_dtype` 不属于 `valid_ab_dtypes`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1536)

<a id="rule-bc9e9c8ba9c3b"></a> `PersistentDenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `c_dtype` 不属于 `acc_c_compatibility[self.acc_dtype]`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1588)

<a id="rule-043eb2007b8fd"></a> `PersistentDenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `self.acc_dtype` 不属于 `{cutlass.Float32, cutlass.Float16, cutlass.Int32}`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1539)

<a id="rule-706e0fa4f74a1"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.use_tma_store)`。断言要求 （`tma_atom_c` 对象不同于 `None`） 且 （`sC` 对象不同于 `None`）。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1064)

<a id="rule-5d8619740cd47"></a> 测试要求 `i` 等于 `host_visited_tiles[indices[idx]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L309)

<a id="rule-69f0138686398"></a> 测试要求 `i` 等于 `host_visited_tiles[indices[idx]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L309)

<a id="rule-877753a25b335"></a> 测试要求 `i` 等于 `host_visited_tiles[indices[idx]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L267)

<a id="rule-07eccc5d89781"></a> 测试要求 `i` 等于 `host_visited_tiles[indices[idx]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_scheduler.h#L267)

<a id="rule-cccfeaa9c05d7"></a> 测试要求 `problem_idx` 等于 `host_visited_problems[indices[idx]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L308)

<a id="rule-dd957764f37dc"></a> 测试要求 `problem_idx` 等于 `host_visited_problems[indices[idx]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L308)

<a id="rule-ef22bab01c7a9"></a> 测试要求 `problem_idx` 等于 `host_visited_problems[indices[idx]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L266)

<a id="rule-b89e2d9087c55"></a> 测试要求 `problem_idx` 等于 `host_visited_problems[indices[idx]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_scheduler.h#L266)

<a id="rule-e69328ebd1894"></a> `QKRMSNormKernel.__init__`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L466)

<a id="rule-97283337678ad"></a> `RMSNormKernel.__init__`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L101)

<a id="rule-61c8e2bbc73da"></a> `RMSNormKernel._compute_cluster_n`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L112)

<a id="rule-7ad9b371e5a57"></a> `RMSNormQuantKernel.__init__`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L732)

<a id="rule-285a5e1d4a4e7"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L203)

<a id="rule-14352f53adb32"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L203)

<a id="rule-cbc054c82228a"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L169)

<a id="rule-8665a5df7d0d2"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L169)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
