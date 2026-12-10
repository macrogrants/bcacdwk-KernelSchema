# PORTABLE · 配置、输入和返回的关系（3）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-47aa344a56830f"></a> `emit_gemm_kernel_testlist`。该输入/中间配置 `reference_device_archs` 从 `['100a', '103a']` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L282)

<a id="body-8acabc0b8a9834"></a> `emit_gemm_kernel_testlist`。该输入/中间配置 `reference_device_archs` 从 `['100a', '103a']` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L282)

<a id="body-4eccd109cc6688"></a> `emit_gemm_kernel_testlist`。该输入/中间配置 `reference_device_archs` 从 `['100a', '103a']` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L282)

<a id="body-c840e8cd8f57c8"></a> `emit_gemm_kernel_testlist`。该输入/中间配置 `run_reference_on_device` 从 `True if arch in reference_device_archs and mode in ['functional_L0', 'functional_L1'] else False` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L284)

<a id="body-33201a60463c73"></a> `emit_gemm_kernel_testlist`。该输入/中间配置 `run_reference_on_device` 从 `True if arch in reference_device_archs and mode in ['functional_L0', 'functional_L1'] else False` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L284)

<a id="body-38c494aad2445d"></a> `emit_gemm_kernel_testlist`。该输入/中间配置 `run_reference_on_device` 从 `True if arch in reference_device_archs and mode in ['functional_L0', 'functional_L1'] else False` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L283)

<a id="body-e4e7afff99d810"></a> `emit_gemm_kernel_testlist`。该输入/中间配置 `run_reference_on_device` 从 `True if arch in reference_device_archs and mode in ['functional_L0', 'functional_L1'] else False` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L283)

<a id="body-2d6480c8283675"></a> `emit_gemm_kernel_testlist`。该输入/中间配置 `run_reference_on_device` 从 `True if arch in reference_device_archs and mode in ['functional_L0', 'functional_L1'] else False` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L283)

<a id="body-e250f5086791c4"></a> `end`。返回 `end` 中的 `iterator(*this, total_positions)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/cyclic_shape.cuh#L195)

<a id="body-e83cf9dd928904"></a> `equal`。返回 `equal` 中的 `this->base() + offset_value() == other.base() + other.offset_value()`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/offset_iterator.h#L137)

<a id="body-7a22bcda9170f1"></a> `finalize_workflow_dispatch_groups`。该输入/中间配置 `all_two_stage_jobs` 从 `[]` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L836)

<a id="body-df3eaea0badcc8"></a> `finalize_workflow_dispatch_groups`。该输入/中间配置 `two_stage_jobs` 从 `group_json['two_stage'] if 'two_stage' in group_json else []` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L816)

<a id="body-2799833e919c19"></a> `finalize_workflow_dispatch_groups`。该输入/中间配置 `two_stage_json` 从 `[]` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L797)

<a id="body-888215e80a247e"></a> `float_eq`。返回 `float_eq` 中的 `__bfloat162float(x) == __bfloat162float(y)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L121)

<a id="body-a2631039f8f30f"></a> `float_eq`。返回 `float_eq` 中的 `__half2float(x) == __half2float(y)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L110)

<a id="body-9177ad8373ca56"></a> `float_eq`。返回 `float_eq` 中的 `x == y`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L23)

<a id="body-67925996ef5f54"></a> `float_eq`。返回 `float_eq` 中的 `x.__x == y.__x`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L35)

<a id="body-420b47b28a6c06"></a> `float_eq`。返回 `float_eq` 中的 `x.__x == y.__x`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L48)

<a id="body-703335ae9b7d50"></a> `float_eq`。返回 `float_eq` 中的 `x.__x == y.__x`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L61)

<a id="body-56049abb024f24"></a> `float_eq`。返回 `float_eq` 中的 `x.__x == y.__x`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L74)

<a id="body-9b4da82f3d3e55"></a> `float_eq`。返回 `float_eq` 中的 `x.__x == y.__x`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L87)

<a id="body-bceb7087141d1a"></a> `float_eq`。返回 `float_eq` 中的 `x.__x == y.__x`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L100)

<a id="body-e92ac64fe8f813"></a> `fork_revision`。该输入/中间配置 `staged` 从 `Path(temporary) / 'repository'` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/candidate_workspace/retention.py#L56)

<a id="body-df7d458d1bf6d1"></a> `gate_index`。返回 `gate_index` 中的 `errors[:25]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/check_kernel_wiki.py#L505)

<a id="body-f747d42a16b300"></a> `gdn_decode_kernel_big_batch_nontranspose`。该输入/中间配置 `next_stage` 从 `next_v_tile % NUM_STAGES_NT` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L453)

<a id="body-0796de31c0ba8e"></a> `gdn_decode_kernel_big_batch_nontranspose`。该输入/中间配置 `stage` 从 `v_tile % NUM_STAGES_NT` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L354)

<a id="body-d48f2170d05f88"></a> `gdn_decode_kernel_big_batch_nontranspose`。该输入/中间配置 `stage` 从 `v_tile % NUM_STAGES_NT` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L446)

<a id="body-8d41ca30e1df8f"></a> `gdn_decode_kernel_big_batch_pretranspose`。该输入/中间配置 `next_stage` 从 `next_v_tiles % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L596)

<a id="body-c97b1c1e9373d7"></a> `gdn_decode_kernel_big_batch_pretranspose`。该输入/中间配置 `stage` 从 `v_tiles % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L493)

<a id="body-6dbd0abe8457db"></a> `gdn_decode_kernel_big_batch_pretranspose`。该输入/中间配置 `stage` 从 `v_tiles % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L587)

<a id="body-c09b2ea5c9dfbc"></a> `gdn_decode_kernel_small_batch_nontranspose`。该输入/中间配置 `next_stage` 从 `next_v_tile_offset % NUM_STAGES_NT` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L225)

<a id="body-4e1106a1338e24"></a> `gdn_decode_kernel_small_batch_nontranspose`。该输入/中间配置 `stage` 从 `v_tile_offset % NUM_STAGES_NT` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L124)

<a id="body-5e387415fb8cf9"></a> `gdn_decode_kernel_small_batch_nontranspose`。该输入/中间配置 `stage` 从 `v_tile_offset % NUM_STAGES_NT` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L217)

<a id="body-3dbe5f0a9b8936"></a> `gdn_decode_kernel_small_batch_pretranspose`。该输入/中间配置 `next_stage` 从 `(next_v_tiles - start_v_tiles) % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L285)

<a id="body-792abfd5f256b8"></a> `gdn_decode_kernel_small_batch_pretranspose`。该输入/中间配置 `stage` 从 `(v_tiles - start_v_tiles) % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L181)

<a id="body-5f0b4038ab3ee9"></a> `gdn_decode_kernel_small_batch_pretranspose`。该输入/中间配置 `stage` 从 `(v_tiles - start_v_tiles) % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L276)

<a id="body-fcd24feee6f5ed"></a> `gen_device.__init__`。该输入/中间配置 `self.first_use_1stage` 从 `False` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L63)

<a id="body-e674a5261fc7b1"></a> `gen_device.__init__`。该输入/中间配置 `self.first_use_1stage` 从 `False` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L63)

<a id="body-c642a4f53178b4"></a> `gen_device.__init__`。该输入/中间配置 `self.first_use_1stage` 从 `False` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L63)

<a id="body-858eaab7687cac"></a> `gen_test.gen_cpp_sample`。该输入/中间配置 `bias_shape` 从 `helper.get_epilogue_bias_shape(self.fuse_gemm_info[i])` 得到。若变更 shape 或 stride，须按本次逻辑坐标重新核验。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_sample.py#L92)

<a id="body-0b971ef90d3956"></a> `gen_test.gen_cpp_sample`。该输入/中间配置 `bias_shape` 从 `helper.get_epilogue_bias_shape(self.fuse_gemm_info[i])` 得到。若变更 shape 或 stride，须按本次逻辑坐标重新核验。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_sample.py#L92)

<a id="body-180beacaccfc4a"></a> `generate_dispatch_group_jobs`。该输入/中间配置 `two_stage` 从 `{}` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L651)

<a id="body-09ecc15505e35d"></a> `get_cuda_stream`。该输入/中间配置 `device` 从 `get_cuda_device(device)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/cuda.py#L57)

<a id="body-2b378412993662"></a> `get_cuda_stream`。该输入/中间配置 `device` 从 `get_cuda_device(device)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/cuda.py#L64)

<a id="body-6a7d37a8b8f6a3"></a> `get_gpu_memory_bandwidth`。该输入/中间配置 `device_index` 从 `device.index if device.index is not None else 0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L293)

<a id="body-6cea0a9cf20087"></a> `get_local_buffer_tensor`。接口 `get_local_buffer_tensor` 在省略对应参数时使用 `use_rdma_buffer`=`false`。显式调用值优先。 [具体调用点](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.hpp#L199)

<a id="body-551d46b48c0e46"></a> `get_wide_temp_file_name`。返回 `get_wide_temp_file_name` 中的 `std::wstring_convert<std::codecvt_utf8_utf16<wchar_t>>().from_bytes(get_temp_file_name())`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/platform_support.h#L102)

<a id="body-50c5d102bcfeea"></a> `gettime`。返回 `gettime` 中的 `duration_cast<duration<double>>(now).count()`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/stress/many_read.cu#L22)

<a id="body-e33cd76a5d5f54"></a> `gettime`。返回 `gettime` 中的 `duration_cast<duration<double>>(now).count()`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/cfd.cu#L31)

<a id="body-cf6e4be712fea3"></a> `h`。返回 `h` 中的 `::cuda::std::is_assignable_v<thrust::detail::it_reference_t<OI>, thrust::detail::it_reference_t<InputIterator>>`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/general_copy.h#L41)

<a id="body-aea7a131284b8d"></a> `initialize_cuda_context`。该输入/中间配置 `device_id` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_cppgen/__init__.py#L206)

<a id="body-b2a2a0fd2df5f9"></a> `initialize_cuda_context`。该输入/中间配置 `device_id` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_cppgen/__init__.py#L206)

<a id="body-77db608e980102"></a> `initialize_cuda_context`。该输入/中间配置 `device_id` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/__init__.py#L206)

<a id="body-0dd429c34caf26"></a> `initialize_cuda_context`。该输入/中间配置 `device_id` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/__init__.py#L206)

<a id="body-a16c8325a4c78c"></a> `initialize_cuda_context`。该输入/中间配置 `device_id` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_cppgen/__init__.py#L206)

<a id="body-a18f531a55357a"></a> `initialize_cuda_context`。该输入/中间配置 `device_id` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_cppgen/__init__.py#L206)

<a id="body-284c8d6dd386e2"></a> `initialize_cuda_context`。该输入/中间配置 `device_id` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/__init__.py#L206)

<a id="body-a191a96ea9087c"></a> `initialize_cuda_context`。该输入/中间配置 `device_id` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/__init__.py#L183)

<a id="body-3ef57f362c74db"></a> `la_decode_kernel_big_batch_pretranspose`。该输入/中间配置 `next_stage` 从 `next_v_tiles % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L348)

<a id="body-4026c15a6238dc"></a> `la_decode_kernel_big_batch_pretranspose`。该输入/中间配置 `stage` 从 `v_tiles % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L308)

<a id="body-626bfa15492775"></a> `la_decode_kernel_big_batch_pretranspose`。该输入/中间配置 `stage` 从 `v_tiles % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L339)

<a id="body-105bd49d01767b"></a> `la_decode_kernel_small_batch_pretranspose`。该输入/中间配置 `next_stage` 从 `(next_v_tiles - start_v_tiles) % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L182)

<a id="body-8c65301abd7e17"></a> `la_decode_kernel_small_batch_pretranspose`。该输入/中间配置 `stage` 从 `(v_tiles - start_v_tiles) % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L146)

<a id="body-dc0c4e168fb53d"></a> `la_decode_kernel_small_batch_pretranspose`。该输入/中间配置 `stage` 从 `(v_tiles - start_v_tiles) % NUM_STAGES` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L173)

<a id="body-454f14c9e9ddba"></a> `main`。该输入/中间配置 `device_name` 从 `FALLBACK_DEVICE_NAME if fallback else _device_name()` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L1456)

<a id="body-59a1ae633e5c44"></a> `main`。该输入/中间配置 `device` 从 `torch.device(f'cuda:{rank % torch.cuda.device_count()}')` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/examples/01_basic/01_allreduce.py#L46)

<a id="body-fe5de5329ebfc1"></a> `main`。该输入/中间配置 `device` 从 `torch.device(f'cuda:{rank % torch.cuda.device_count()}')` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/examples/01_basic/02_send_recv.py#L52)

<a id="body-160ed3c5e47d69"></a> `malloc`。该输入/中间配置 `device_index` 从 `device.index if device.index is not None else torch.cuda.current_device()` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/nvshmem.py#L76)

<a id="body-5de57ceeb6d784"></a> `map`。返回 `map` 中的 `*reinterpret_cast<ptr_t*>(&mapped_ptr)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/sym_buffer.cuh#L39)

<a id="body-f51130642d791d"></a> `nested_object_rows`。返回 `nested_object_rows` 中的 `[]`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/schema/kernel/render_template.py#L106)

<a id="body-3e28c92cb1c6cb"></a> `offset_value`。返回 `offset_value` 中的 `static_cast<difference_type>(*m_offset)`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/offset_iterator.h#L120)

<a id="body-2deda6d9888972"></a> `operator`。返回 `operator` 中的 `static_cast<T>(+x)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_arithmetic.cu#L81)

<a id="body-7a1b5320268429"></a> `operator`。返回 `operator` 中的 `static_cast<TargetT>((x % mod) + (x / div))`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_common.cuh#L57)

<a id="body-b939aae386c939"></a> `operator*`。返回 `operator*` 中的 `bfloat16_t(float(*this) * float(other))`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L143)

<a id="body-3991b2e4e0aa2f"></a> `operator+`。返回 `operator+` 中的 `T{ \ static_cast<V>(a.x + b.x), static_cast<V>(a.y + b.y), static_cast<V>(a.z + b.z), static_cast<V>(a.w + b.w)}`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/test_util_vec.h#L243)

<a id="body-87c4524e6e81cd"></a> `operator+`。返回 `operator+` 中的 `T{static_cast<V>(a.x + b.x), static_cast<V>(a.y + b.y), static_cast<V>(a.z + b.z)}`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/test_util_vec.h#L181)

<a id="body-e24f1816cc1940"></a> `operator+`。返回 `operator+` 中的 `T{static_cast<V>(a.x + b.x), static_cast<V>(a.y + b.y)}`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/test_util_vec.h#L128)

<a id="body-92df1d5f8967a5"></a> `operator+`。返回 `operator+` 中的 `T{static_cast<V>(a.x + b.x)}`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/test_util_vec.h#L83)

<a id="body-8f0faf60d3b6ec"></a> `operator+`。返回 `operator+` 中的 `bfloat16_t(float(*this) + float(other))`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L149)

<a id="body-ff1b0b7d60d0d8"></a> `operator-`。返回 `operator-` 中的 `bfloat16_t(float(*this) - float(other))`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L155)

<a id="body-79399d3f5f412e"></a> `operator<`。返回 `operator<` 中的 `float(*this) < float(other)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L161)

<a id="body-de02444593b909"></a> `operator<=`。返回 `operator<=` 中的 `float(*this) <= float(other)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L167)

<a id="body-1c7dc065d34285"></a> `operator==`。返回 `operator==` 中的 `((itr == rhs.itr) && (offset == rhs.offset))`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/iterator/arg_index_input_iterator.cuh#L211)

<a id="body-9b803381d537b3"></a> `operator==`。返回 `operator==` 中的 `shape == other.shape && index == other.index`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/cyclic_shape.cuh#L168)

<a id="body-20615d6c56e86a"></a> `operator>`。返回 `operator>` 中的 `float(*this) > float(other)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L173)

<a id="body-0034cad494eba9"></a> `operator>=`。返回 `operator>=` 中的 `float(*this) >= float(other)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L179)

<a id="body-451b7fb9bf8146"></a> `parseMemorySize`。返回 `parseMemorySize` 中的 `static_cast<size_t>(value * multiplier)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/envUtils.cpp#L110)

<a id="body-2a66acb402ab44"></a> `plot_speedup`。该输入/中间配置 `title_device` 从 `_display_device_name(device_name) if cutedsl else device_name` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L977)

<a id="body-399d74cb02f036"></a> `plot_tflops`。该输入/中间配置 `title_device` 从 `_display_device_name(device_name) if cutedsl else device_name` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L1146)

<a id="body-aa156480b113a3"></a> `ptr`。返回 `ptr` 中的 `reinterpret_cast<void *>(static_cast<std::uintptr_t>(ptr_))`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/vmm.hpp#L41)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
