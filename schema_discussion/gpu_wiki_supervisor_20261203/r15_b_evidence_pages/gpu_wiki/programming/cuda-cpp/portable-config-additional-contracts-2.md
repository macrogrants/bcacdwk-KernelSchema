# PORTABLE · 配置与计算方式（2）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-91dd1021ce6c1c7"></a> `TestbedGrouped`。配置 `ElementsPerAccessB` 在本体取 `128 / cutlass::sizeof_bits<ElementB>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1143)

<a id="contract-7ab52fe4602c879"></a> `WorkspaceCache`。配置 `kMaxDevices` 在本体取 `16`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L374)

<a id="contract-f384e912342a91a"></a> `XQAKernelFullHasher`。配置 `kCudaMemAlign` 在本体取 `128`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/decoder_impl_common.h#L171)

<a id="contract-d5b15dc154e1970"></a> `_install_patched_ptx_loader._load_cuda_library`。配置 `cuda_load_args` 在本体取 `[pointer_to_pointer_to_library, pointer_to_device_id, pointer_to_err]`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/custom_compile_cache.py#L187)

<a id="contract-3ca2f823d25c3fd"></a> `aligned_base_ptr`。配置 `max_alignment` 在本体取 `::cuda::std::max({int{alignof(InTs)}...})`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L735)

<a id="contract-c1f33637889ec2c"></a> `arch`。配置 `synclog_enable_tma_load` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L183)

<a id="contract-3d14abae65180e0"></a> `arch`。配置 `synclog_enable_tma_load` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L301)

<a id="contract-0f824aecf6f3896"></a> `arch`。配置 `synclog_enable_tma_load` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L183)

<a id="contract-3c88c0004fa535a"></a> `arch`。配置 `synclog_enable_tma_load` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L193)

<a id="contract-1dd3a71390c5732"></a> `arch`。配置 `synclog_enable_tma_load` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L187)

<a id="contract-c8237dae20f201d"></a> `arch`。配置 `synclog_enable_tma_store_arrive` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L191)

<a id="contract-3cc05e6b7432780"></a> `arch`。配置 `synclog_enable_tma_store_arrive` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L309)

<a id="contract-ac3800ddbe88c7a"></a> `arch`。配置 `synclog_enable_tma_store_arrive` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L191)

<a id="contract-99d8aea58a1c48e"></a> `arch`。配置 `synclog_enable_tma_store_arrive` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L201)

<a id="contract-7fc02c58dc607e0"></a> `arch`。配置 `synclog_enable_tma_store_arrive` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L195)

<a id="contract-9f62f3289814d0b"></a> `arch`。配置 `synclog_enable_tma_store_wait` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L195)

<a id="contract-21d8b27642adf85"></a> `arch`。配置 `synclog_enable_tma_store_wait` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L313)

<a id="contract-219bb55e2e14c35"></a> `arch`。配置 `synclog_enable_tma_store_wait` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L195)

<a id="contract-03dc9bc8e76b041"></a> `arch`。配置 `synclog_enable_tma_store_wait` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L205)

<a id="contract-466b636ba151f3d"></a> `arch`。配置 `synclog_enable_tma_store_wait` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L199)

<a id="contract-d17dee311e04337"></a> `arch`。配置 `synclog_enable_tma_store` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L187)

<a id="contract-7102253a93d37bd"></a> `arch`。配置 `synclog_enable_tma_store` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L305)

<a id="contract-18644c40910ab80"></a> `arch`。配置 `synclog_enable_tma_store` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L187)

<a id="contract-a3c066fc011c974"></a> `arch`。配置 `synclog_enable_tma_store` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L197)

<a id="contract-77851243ba0ec27"></a> `arch`。配置 `synclog_enable_tma_store` 在本体取 `true`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L191)

<a id="contract-21a964972a39c56"></a> `arch`。配置 `synclog_length_tma_load` 在本体取 `synclog_length_prefix` 加上 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L185)

<a id="contract-a3a711d823086fa"></a> `arch`。配置 `synclog_length_tma_load` 在本体取 `synclog_length_prefix` 加上 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L303)

<a id="contract-a3586caebd543cc"></a> `arch`。配置 `synclog_length_tma_load` 在本体取 `synclog_length_prefix` 加上 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L185)

<a id="contract-502777b9bc1f20f"></a> `arch`。配置 `synclog_length_tma_load` 在本体取 `synclog_length_prefix` 加上 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L195)

<a id="contract-5a6d49fcbd2b592"></a> `arch`。配置 `synclog_length_tma_load` 在本体取 `synclog_length_prefix` 加上 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L189)

<a id="contract-fb634e2382bdcac"></a> `arch`。配置 `synclog_length_tma_store_arrive` 在本体取 `synclog_length_prefix` 加上 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L193)

<a id="contract-f52f6849d070ec6"></a> `arch`。配置 `synclog_length_tma_store_arrive` 在本体取 `synclog_length_prefix` 加上 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L311)

<a id="contract-e47d9428918fcf1"></a> `arch`。配置 `synclog_length_tma_store_arrive` 在本体取 `synclog_length_prefix` 加上 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L193)

<a id="contract-27d39c8415f7d84"></a> `arch`。配置 `synclog_length_tma_store_arrive` 在本体取 `synclog_length_prefix` 加上 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L203)

<a id="contract-329f816466e7e07"></a> `arch`。配置 `synclog_length_tma_store_arrive` 在本体取 `synclog_length_prefix` 加上 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L197)

<a id="contract-e8e16e0a39abc71"></a> `arch`。配置 `synclog_length_tma_store_wait` 在本体取 `synclog_length_prefix` 加上 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L197)

<a id="contract-5252c720182fad1"></a> `arch`。配置 `synclog_length_tma_store_wait` 在本体取 `synclog_length_prefix` 加上 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L315)

<a id="contract-4f97b70cecb2f0c"></a> `arch`。配置 `synclog_length_tma_store_wait` 在本体取 `synclog_length_prefix` 加上 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L197)

<a id="contract-1b79a0ba9119e43"></a> `arch`。配置 `synclog_length_tma_store_wait` 在本体取 `synclog_length_prefix` 加上 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L207)

<a id="contract-ea4b5872f566105"></a> `arch`。配置 `synclog_length_tma_store_wait` 在本体取 `synclog_length_prefix` 加上 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L201)

<a id="contract-8ba0323b506e278"></a> `arch`。配置 `synclog_length_tma_store` 在本体取 `synclog_length_prefix` 加上 `3`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L189)

<a id="contract-d5af985b49abfbd"></a> `arch`。配置 `synclog_length_tma_store` 在本体取 `synclog_length_prefix` 加上 `3`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L307)

<a id="contract-c4dbfe6b2dc58eb"></a> `arch`。配置 `synclog_length_tma_store` 在本体取 `synclog_length_prefix` 加上 `3`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L189)

<a id="contract-ef0c29f1405a0c3"></a> `arch`。配置 `synclog_length_tma_store` 在本体取 `synclog_length_prefix` 加上 `3`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L199)

<a id="contract-e9965919c16dc7a"></a> `arch`。配置 `synclog_length_tma_store` 在本体取 `synclog_length_prefix` 加上 `3`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L193)

<a id="contract-7fa6e0894b6157f"></a> `bench_gdn_decode_bf16_state`。配置 `accepted_steps_tensor[0]` 在本体取 `T - 1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L1662)

<a id="contract-f1364787078d358"></a> `cutlass_kernels`。配置 `ElementsPerAccessC` 在本体取 `128 / cutlass::sizeof_bits<CutlassOutputType>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L95)

<a id="contract-c6ecba8796b1f0f"></a> `fused_sampler_kernels`。配置 `elements_per_load_loop` 在本体取 `n_blocks_per_row * kLoaderThreads * kItemsPerThread`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L221)

<a id="contract-d7ae222d19b3528"></a> `gen_default_b2b_mma.gen_threadblockmma`。配置 `epilogue_name` 在本体取 `'EpilogueOutputOp' + str(i)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L164)

<a id="contract-7fdff6893b87159"></a> `gen_default_b2b_mma.gen_threadblockmma`。配置 `epilogue_name` 在本体取 `'EpilogueOutputOp' + str(i)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L164)

<a id="contract-08f638974b3a1b9"></a> `gen_default_b2b_mma.gen_threadblockmma`。配置 `epilogue_name` 在本体取 `'FusedAddBiasEpilogue' + str(i)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L168)

<a id="contract-4440e5d4f634ad1"></a> `gen_default_b2b_mma.gen_threadblockmma`。配置 `epilogue_name` 在本体取 `'FusedAddBiasEpilogue' + str(i)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L168)

<a id="contract-a879b6c7f58f049"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L228)

<a id="contract-c5b8aa23f978f49"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L228)

<a id="contract-78e4a956bd5aa3f"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L228)

<a id="contract-cab8600eaf2efbe"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `2`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L234)

<a id="contract-af18aeb0e1c634f"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `2`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L234)

<a id="contract-19208326e7ad077"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `2`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L234)

<a id="contract-494e7d8d8669e38"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L232)

<a id="contract-11fa282d3563169"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L232)

<a id="contract-689db5a351c8ef9"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L232)

<a id="contract-f66fea1ba177236"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `8`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L230)

<a id="contract-3471a075466a1f5"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `8`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L230)

<a id="contract-7811e67068402c1"></a> `gen_device.update_b2b_args`。配置 `N_align_elements` 在本体取 `8`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L230)

<a id="contract-1f8f2423af4133f"></a> `gen_device.update_b2b_args`。配置 `epilogue_str` 在本体取 `'EpilogueOutputOp' + cnt_str`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L220)

<a id="contract-7d80959423879f2"></a> `gen_device.update_b2b_args`。配置 `epilogue_str` 在本体取 `'EpilogueOutputOp' + cnt_str`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L220)

<a id="contract-c0b8c0d334d7e75"></a> `gen_device.update_b2b_args`。配置 `epilogue_str` 在本体取 `'EpilogueOutputOp' + cnt_str`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L220)

<a id="contract-02e1bb421b7c407"></a> `gen_device.update_b2b_args`。配置 `self.args[epilogue_str]` 在本体取 `'cutlass::epilogue::thread::' + cutlass_epilogue_name + '<ElementC0_, ' + str(Fragments) + ', ElementAccumulator0_, ElementAccumulator0_>'`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L224)

<a id="contract-9438c95212afec6"></a> `gen_device.update_b2b_args`。配置 `self.args[epilogue_str]` 在本体取 `'cutlass::epilogue::thread::' + cutlass_epilogue_name + '<ElementC0_, ' + str(Fragments) + ', ElementAccumulator0_, ElementAccumulator0_>'`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L224)

<a id="contract-d76244757c58e64"></a> `gen_device.update_b2b_args`。配置 `self.args[epilogue_str]` 在本体取 `'cutlass::epilogue::thread::' + cutlass_epilogue_name + '<ElementC0_, ' + str(Fragments) + ', ElementAccumulator0_, ElementAccumulator0_>'`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L224)

<a id="contract-336160350c5c854"></a> `gen_device.update_b2b_args`。配置 `self.args[epilogue_str]` 在本体取 `'cutlass::epilogue::thread::' + cutlass_epilogue_name + '<ElementC0_, ' + str(N_align_elements) + ', ElementAccumulator0_, ElementAccumulator0_>'`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L236)

<a id="contract-d372856865803c4"></a> `gen_device.update_b2b_args`。配置 `self.args[epilogue_str]` 在本体取 `'cutlass::epilogue::thread::' + cutlass_epilogue_name + '<ElementC0_, ' + str(N_align_elements) + ', ElementAccumulator0_, ElementAccumulator0_>'`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L236)

<a id="contract-ee4d7314c6777b8"></a> `gen_device.update_b2b_args`。配置 `self.args[epilogue_str]` 在本体取 `'cutlass::epilogue::thread::' + cutlass_epilogue_name + '<ElementC0_, ' + str(N_align_elements) + ', ElementAccumulator0_, ElementAccumulator0_>'`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L236)

<a id="contract-3a405160e40a989"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `N_align_elements` 在本体取 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L203)

<a id="contract-f5692c9423a23a3"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `N_align_elements` 在本体取 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L203)

<a id="contract-1049ba85ee9a293"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `N_align_elements` 在本体取 `2`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L209)

<a id="contract-45b835c9cda6d72"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `N_align_elements` 在本体取 `2`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L209)

<a id="contract-fdac6d3d1670d5f"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `N_align_elements` 在本体取 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L207)

<a id="contract-5a488f5e8c34ccd"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `N_align_elements` 在本体取 `4`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L207)

<a id="contract-bface1cf6307433"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `N_align_elements` 在本体取 `8`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L205)

<a id="contract-4f228a1afa4219d"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `N_align_elements` 在本体取 `8`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L205)

<a id="contract-0fc35f797df71d0"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `epilogue_str` 在本体取 `'cutlass::epilogue::thread::' + cutlass_epilogue_name + '<' + C_tp + ', ' + str(N_align_elements) + ', ' + Acc_tp + ', ' + Acc_tp + '>'`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L211)

<a id="contract-ea4e158f791334c"></a> `gen_volta_turing_fuse_act_impl.process_epilogue`。配置 `epilogue_str` 在本体取 `'cutlass::epilogue::thread::' + cutlass_epilogue_name + '<' + C_tp + ', ' + str(N_align_elements) + ', ' + Acc_tp + ', ' + Acc_tp + '>'`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L211)

<a id="contract-bda66ed997ebcef"></a> `select_packing`。配置 `DstElementsPerReg` 在本体取 `32 / sizeof_bits_v<DstType>`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L754)

<a id="contract-6d984db541a3599"></a> `tensorrt_llm`。配置 `kCudaMemAlign` 在本体取 `128`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/workspace.h#L22)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
