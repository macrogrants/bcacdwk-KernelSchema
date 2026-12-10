# cudaFuncSetAttribute · 调用时的参数与作用域（2）

为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-bf7954ff1953f7"></a> kernel为 `kfn`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `(int)shmem`。 [moe_bgmv_impl.cuh 第 343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L343)

<a id="args-da1fbd5b50fba2"></a> kernel为 `mla_kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [splitkv_mla.cuh 第 1336 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1336)

<a id="args-56f9b0067a0f1f"></a> kernel为 `perTokenQuantization<T`，属性为 `QuantT`，值为 `true>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`dynamicSmemSz`。 [quantization.cu 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L260)

<a id="args-31a08532b34b32"></a> kernel为 `tinygemm_kernel<WARP_TILE_M`，属性为 `TILE_M`，值为 `TILE_N`，`TILE_K`，`STAGES`，`STAGE_UNROLL`，`false`，`HAS_BIAS>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_size`。 [tinygemm2.cu 第 507 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L507)

<a id="args-41c146c9d8d9f2"></a> kernel为 `tinygemm_kernel<WARP_TILE_M`，属性为 `TILE_M`，值为 `TILE_N`，`TILE_K`，`STAGES`，`STAGE_UNROLL`，`true`，`HAS_BIAS>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_size`。 [tinygemm2.cu 第 482 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L482)

<a id="args-ea9f31acc0a3e3"></a> `Alpha`：kernel为 `kernel_fptr`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [sgemm_sm80.cu 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L416)

<a id="args-115d27c1696060"></a> `Alpha`：kernel为 `kernel_fptr`，属性为 `cudaFuncAttributePreferredSharedMemoryCarveout`，值为 `100`。 [sgemm_sm80.cu 第 420 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L420)

<a id="args-be8965f0a87412"></a> `Alpha`：kernel为 `kernel_ptr`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smemBytes`。 [wgmma_sm90.cu 第 363 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L363)

<a id="args-28fef5fbe8042e"></a> `Alpha`：kernel为 `kernel_ptr`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [wgmma_sm90.cu 第 457 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L457)

<a id="args-2ea15cc71e9b07"></a> `Arguments`：kernel为 `Kernel<DualGemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [dual_gemm.h 第 458 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L458)

<a id="args-60fe17d423c457"></a> `Arguments`：kernel为 `Kernel<GemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [gemm.h 第 485 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm.h#L485)

<a id="args-973544f897eec7"></a> `Arguments`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [naive_ws_hgemm_sm8x.cu 第 435 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L435)

<a id="args-52502634adca81"></a> `B2bGemm`：kernel为 `Kernel<B2bGemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [b2b_gemm.h 第 311 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L311)

<a id="args-3938948f3480fd"></a> `B2bImplicitGemmConvolution`：kernel为 `cutlass::Kernel<B2bImplicitGemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [b2b_implicit_gemm_convolution.h 第 225 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_implicit_gemm_convolution.h#L225)

<a id="args-aea1d7f2b668a9"></a> `BSMemCopyOp`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `static_cast<int>(shared_memory_size)`。 [cooperative_gemm_common.hpp 第 562 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L562)

<a id="args-8e4ef8a50a842d"></a> `BaseGrouped`：kernel为 `Kernel<BaseKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [base_grouped.h 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L222)

<a id="args-feaeefe1ece631"></a> `BlockBatchReductionPersistent`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [persistent.cuh 第 682 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L682)

<a id="args-26680b4d045889"></a> `CSMemCopyOp`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `static_cast<int>(shared_memory_size)`。 [cooperative_gemm_common.hpp 第 434 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L434)

<a id="args-3d0dfed1d5ec06"></a> `CSMemCopyStOp`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `static_cast<int>(shared_memory_size)`。 [cooperative_gemm_common.hpp 第 438 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L438)

<a id="args-be079459beae38"></a> `ClusterLauncher`：kernel为 `kernel_function`，属性为 `cudaFuncAttributeNonPortableClusterSizeAllowed`，值为 `1`。 [cluster_launch.hpp 第 103 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cluster_launch.hpp#L103)

<a id="args-c4f1c05914749d"></a> `Consumer`：kernel为 `kernel_mha`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `size`。 [mla_sm120.cu 第 1874 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1874)

<a id="args-db504865d8df65"></a> `Consumer`：kernel为 `kernel_mha`，属性为 `cudaFuncAttributePreferredSharedMemoryCarveout`，值为 `cudaSharedmemCarveoutMaxShared`。 [mla_sm120.cu 第 1872 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1872)

<a id="args-8305853d4d72b2"></a> `ConvUniversalAdapter`：kernel为 `device_kernel<ConvKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [conv_universal_adapter.hpp 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L196)

<a id="args-ec890ae46df330"></a> `DataAndIndex`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [sampling.cuh 第 1438 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L1438)

<a id="args-5d7110d2fcfa1c"></a> `DataAndIndex`：kernel为 `phase1_kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [sampling.cuh 第 1359 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L1359)

<a id="args-18c4fe978ce64b"></a> `DataAndIndex`：kernel为 `phase2_kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [sampling.cuh 第 1391 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L1391)

<a id="args-1740d0f609218e"></a> `DefaultKernel`：kernel为 `kernel_fn`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `int(smem_bytes)`。 [fused_multi_head_attention_backward.cu 第 244 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L244)

<a id="args-53a4699fad7ca8"></a> `DeterministicCollectCountPairSum`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [topk.cuh 第 1569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L1569)

<a id="args-d2363899773621"></a> `DirectConvolution`：kernel为 `cutlass::Kernel<UnderlyingKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [direct_convolution.h 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/direct_convolution.h#L179)

<a id="args-6ba2ef0d7e4bf9"></a> `DistributedGemmState`：kernel为 `device_kernel<GemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [dist_gemm_universal_wrapper.hpp 第 468 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L468)

<a id="args-702cec150da8b9"></a> `EPException`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [macros.cuh 第 116 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/macros.cuh#L116)

<a id="args-fd9f21a0b897ba"></a> `FMHA`：kernel为 `device_kernel<Kernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [fmha.hpp 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/fmha.hpp#L120)

<a id="args-cd943d1be19016"></a> `Fp8Gemm`：kernel为 `Kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [fp8_blockscale_gemm_kernel.cuh 第 689 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L689)

<a id="args-1c9d94fdbc9929"></a> `Fp8Gemm`：kernel为 `ada_blockwise_gemm::sm89_fp8_bmm_1d1d_impl<GemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `kSmemSize`。 [fp8_blockscale_gemm_kernel.cuh 第 1623 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1623)

<a id="args-df7bc0286d8cd7"></a> `Fp8Gemm`：kernel为 `ada_blockwise_gemm::sm89_fp8_gemm_1d1d_impl<GemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `kSmemSize`。 [fp8_blockscale_gemm_kernel.cuh 第 1403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1403)

<a id="args-02e4dd8ed49997"></a> `Fp8Gemm`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [fp8_blockscale_gemm_kernel.cuh 第 1530 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1530)

<a id="args-cc74e93cafe94d"></a> `Fusion`：kernel为 `&fmha_bwd_reference_dK_kernel<ProblemShape`，属性为 `TensorQ`，值为 `TensorK`，`TensorV`，`TensorO`，`TensorLSE`，`TensorDO`，`TensorDK`，`Fusion>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shared_mem`。 [fmha_bwd_reference.hpp 第 375 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L375)

<a id="args-3aacfb4b93f704"></a> `Fusion`：kernel为 `&fmha_bwd_reference_dQ_kernel<ProblemShape`，属性为 `TensorQ`，值为 `TensorK`，`TensorV`，`TensorO`，`TensorLSE`，`TensorDO`，`TensorDQ`，`Fusion>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shared_mem`。 [fmha_bwd_reference.hpp 第 334 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L334)

<a id="args-b9d3b602028586"></a> `Fusion`：kernel为 `&fmha_bwd_reference_dV_kernel<ProblemShape`，属性为 `TensorQ`，值为 `TensorK`，`TensorV`，`TensorO`，`TensorLSE`，`TensorDO`，`TensorDV`，`Fusion>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shared_mem`。 [fmha_bwd_reference.hpp 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L416)

<a id="args-7682721c913c8a"></a> `Fusion`：kernel为 `fmha_bwd_reference_dK_kernel<ProblemShape`，属性为 `TensorQ`，值为 `TensorK`，`TensorV`，`TensorO`，`TensorLSE`，`TensorDO`，`TensorDK`，`Fusion>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shared_mem`。 [fmha_bwd_reference.hpp 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L280)

<a id="args-7010d8fa42bbad"></a> `Fusion`：kernel为 `fmha_bwd_reference_dQ_kernel<ProblemShape`，属性为 `TensorQ`，值为 `TensorK`，`TensorV`，`TensorO`，`TensorLSE`，`TensorDO`，`TensorDQ`，`Fusion>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shared_mem`。 [fmha_bwd_reference.hpp 第 240 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L240)

<a id="args-ed6701348bd14d"></a> `Fusion`：kernel为 `fmha_bwd_reference_dV_kernel<ProblemShape`，属性为 `TensorQ`，值为 `TensorK`，`TensorV`，`TensorO`，`TensorLSE`，`TensorDO`，`TensorDV`，`Fusion>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shared_mem`。 [fmha_bwd_reference.hpp 第 320 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L320)

<a id="args-8fff5cece8643f"></a> `Fusion`：kernel为 `fmha_reference_kernel<ProblemShape`，属性为 `TensorQ`，值为 `TensorK`，`TensorV`，`TensorO`，`TensorLSE`，`Fusion>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shared_mem`。 [fmha_reference.hpp 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_reference.hpp#L140)

<a id="args-067f6be889243c"></a> `GemmUniversalAdapter`：kernel为 `device_kernel<GemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [gemm_universal_adapter.h 第 279 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L279)

<a id="args-9b2e2344af1b10"></a> `GemmUniversalBase`：kernel为 `Kernel2<GemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `kSharedStorageSize`。 [gemm_universal_base.h 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_base.h#L159)

<a id="args-b41a696d581c04"></a> `HeadState`：kernel为 `kernel_mha`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `size`。 [mha_sm90.cu 第 2952 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2952)

<a id="args-990e41f0ccdce5"></a> `HopperKernelTraits`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [mla_hopper.cuh 第 1270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L1270)

<a id="args-a624adbab2aa1b"></a> `ImplicitGemmConvolution`：kernel为 `cutlass::Kernel<UnderlyingKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [implicit_gemm_convolution.h 第 291 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/implicit_gemm_convolution.h#L291)

<a id="args-b212dd3aaf5013"></a> `ImplicitGemmConvolutionFusion`：kernel为 `cutlass::Kernel<ImplicitGemmFusionKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [implicit_gemm_convolution_fusion.h 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/implicit_gemm_convolution_fusion.h#L196)

<a id="args-515c3961818470"></a> `IsExtraBlock`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [phase1.cuh 第 1080 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L1080)

<a id="args-c8b28da3d57173"></a> `IsExtraBlock`：kernel为 `mla_kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [kernel.cuh 第 956 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L956)

<a id="args-b19f17d049444d"></a> `IsNotFirstExtraBlock`：kernel为 `mla_kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [splitkv_mla.cuh 第 754 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L754)

<a id="args-5f158d30cd7c91"></a> `KdaChunkFwdIntraKernelSm100`：kernel为 `kernel_fn`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [kda_fwd_intra_kernel_sm100.hpp 第 359 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L359)

<a id="args-778f3d323553b0"></a> `KdaChunkFwdRecompWUKernelSm100`：kernel为 `kernel_fn`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [kda_fwd_recomp_w_u_kernel_sm100.hpp 第 493 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L493)

<a id="args-b7f0ccd9fc0b4a"></a> `KernelTraits`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [mla.cuh 第 1124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L1124)

<a id="args-4d60fc6a8f4479"></a> `LamportBufferLayout`：kernel为 `&rmsNormLamport<T`，属性为 `QTYPE`，值为 `USE_CGA`，`LOADS_PER_THREAD>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`\ smemSize`。 [trtllm_mnnvl_allreduce.cuh 第 1528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L1528)

<a id="args-efbd0dceca0f9a"></a> `LaunchConfig`：kernel为 `kernel_function`，属性为 `cudaFuncAttributeNonPortableClusterSizeAllowed`，值为 `1`。 [cluster_launch.hpp 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cluster_launch.hpp#L142)

<a id="args-044bbf6192fbe8"></a> `MBBuf`：kernel为 `kernel_mha`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `size`。 [mha.cu 第 2872 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2872)

<a id="args-b4a9d1de3c5d71"></a> `Mask`：kernel为 `&fmha_reference_kernel<ProblemShapeIn`，属性为 `TensorQ`，值为 `TensorK`，`TensorV`，`TensorO`，`TensorLSE`，`Mask>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shared_mem`。 [fmha_fwd_reference.hpp 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_fwd_reference.hpp#L194)

<a id="args-d5dfb9b7f04ab0"></a> `MultistageLaunchPolicy`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `shm_size`。 [group_gemm_fp8.cu 第 281 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L281)

<a id="args-3bab6b9e0267aa"></a> `NVSHMEMNDAlloc`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [mixed_comm.cu 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mixed_comm.cu#L227)

<a id="args-6e8851c583b4c8"></a> `Params`：kernel为 `cutlass::Kernel<GemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `gemm_smem_size`。 [gemm_with_softmax.h 第 584 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L584)

<a id="args-82ee88bec46bbf"></a> `Params`：kernel为 `device_kernel<Kernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [sm100_mla.hpp 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L168)

<a id="args-33767dafbdf4e5"></a> `Params`：kernel为 `run_global<GemmType>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [fused_moe_kernel.cuh 第 169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L169)

<a id="args-eb1a1e9351f12a"></a> `PipelineTest`：kernel为 `ordered_sequence_device<Stages`，属性为 `GroupCount`，值为 `ThreadsPerGroup>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_size`。 [sequence_barrier.cu 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L162)

[返回cudaFuncSetAttribute 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
