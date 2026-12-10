# SM100 · 配置与计算方式（3）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-9985df323f8f115"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L384)

<a id="contract-a4dc516adb53929"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L374)

<a id="contract-e8de75b928c5730"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L384)

<a id="contract-171648e0ba1ca5f"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L384)

<a id="contract-9b0845d0a93485b"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_d / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L340)

<a id="contract-3a11eb91c8f9a24"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_d / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L345)

<a id="contract-d2d0b46863ba3fe"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_d / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L345)

<a id="contract-35fa5e6c94891e2"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_d / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L338)

<a id="contract-21c091a3ce29e2b"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_d / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L340)

<a id="contract-24a14b008f8fc5c"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_d / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L300)

<a id="contract-4c32dece363f37f"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits_S / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L663)

<a id="contract-4fb410e50ea91a1"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits_S / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L666)

<a id="contract-102b07c3c81dccc"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits_S / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L663)

<a id="contract-8c80ef95e158a29"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits_S / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L663)

<a id="contract-0e3f5d8ed02bb6c"></a> `SharedStorage`。配置 `kEpilogueGridSyncIndex` 在本体取 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L328)

<a id="contract-1a9d2bee307298a"></a> `SharedStorage`。配置 `kEpilogueGridSyncIndex` 在本体取 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L285)

<a id="contract-a9876084370e79a"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。配置 `self.iter_acc_early_release_in_epilogue` 在本体取 `self.num_sf_tmem_cols // self.epi_tile_n`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L307)

<a id="contract-202adcaac42d99e"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。配置 `IsOrderLoadEpilogue` 在本体取 `std::is_same_v<OrderLoadEpilogue, cute::true_type>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L112)

<a id="contract-ec6075e6d2e5519"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。配置 `IsOrderLoadEpilogue` 在本体取 `std::is_same_v<OrderLoadEpilogue, cute::true_type>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L112)

<a id="contract-56d768b8f8a141f"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。配置 `IsOrderLoadEpilogue` 在本体取 `std::is_same_v<OrderLoadEpilogue, cute::true_type>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L112)

<a id="contract-25274c33814b8cf"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。配置 `IsOrderLoadEpilogue` 在本体取 `std::is_same_v<OrderLoadEpilogue, cute::true_type>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L112)

<a id="contract-e2c49986e5845f0"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。配置 `IsOrderLoadEpilogue` 在本体取 `std::is_same_v<OrderLoadEpilogue, cute::true_type>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L123)

<a id="contract-79834e472865911"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。配置 `IsOrderLoadEpilogue` 在本体取 `std::is_same_v<OrderLoadEpilogue, cute::true_type>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L123)

<a id="contract-15db6ae426a17d3"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。配置 `IsOrderLoadEpilogue` 在本体取 `std::is_same_v<OrderLoadEpilogue, cute::true_type>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L123)

<a id="contract-9bb8147c160a81e"></a> `Sm100SparseGemmTmaUmmaCarveout`。配置 `EpilogueThrottleStorage` 在本体取 `sizeof(arch::ClusterBarrier)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L91)

<a id="contract-1372aa9277a661c"></a> `TensorMaps`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L580)

<a id="contract-1061d6e2b271cb9"></a> `TensorMaps`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L606)

<a id="contract-20b1a3e5b8bec1b"></a> `TensorMaps`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L577)

<a id="contract-4169999feb8ba06"></a> `TensorMaps`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L577)

<a id="contract-847d6fe0f468cf0"></a> `TensorMaps`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L609)

<a id="contract-b889c7a14d46357"></a> `TensorMaps`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L606)

<a id="contract-ad4a8d2828cb046"></a> `TensorMaps`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L581)

<a id="contract-74b478971233763"></a> `TensorMaps`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L607)

<a id="contract-b1e068f259e328f"></a> `TensorMaps`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L578)

<a id="contract-f9fdb2c83b09ee8"></a> `TensorMaps`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L578)

<a id="contract-d5c2a28ccf2416e"></a> `TensorMaps`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L610)

<a id="contract-3b0291d40b3e56a"></a> `TensorMaps`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L607)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
