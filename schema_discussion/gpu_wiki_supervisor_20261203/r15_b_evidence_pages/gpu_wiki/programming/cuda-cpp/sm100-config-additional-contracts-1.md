# SM100 · 配置与计算方式（1）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-3017dce349b1862"></a> 配置 `force_legacy_epilogue` 在本体取 `false`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_vector_alpha_beta.cu#L331)

<a id="contract-b9349e38fb8290a"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `2`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_kernel_bwd_sum_OdO.hpp#L85)

<a id="contract-ca5aa4b6eecf5db"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `4`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_kernel_bwd_convert.hpp#L84)

<a id="contract-eea92daed22acaa"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L1180)

<a id="contract-b790db3541c9b7b"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L1030)

<a id="contract-f2ba802339b0d5a"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L1074)

<a id="contract-b80bab98db484cf"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L967)

<a id="contract-a1c3eb563416750"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L1006)

<a id="contract-a683dd74d81063c"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L947)

<a id="contract-4cd1d1217589431"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L1074)

<a id="contract-f2c7a59dafd3fc0"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L1176)

<a id="contract-d9a40ada86b4929"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L1057)

<a id="contract-05dd2f8d4ee8ba0"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L1006)

<a id="contract-ed2688fd6ee41c6"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L1006)

<a id="contract-7e03d183d7e65a3"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L1180)

<a id="contract-9b0844f83984933"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L1011)

<a id="contract-fbe86374fa0d9ea"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L967)

<a id="contract-8840d7e62eff9cb"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L1057)

<a id="contract-e6abaaaeb772874"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L1054)

<a id="contract-32761066aa192e4"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L947)

<a id="contract-c0e51889ebc268e"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L965)

<a id="contract-1a7f984fe542858"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L967)

<a id="contract-b2b6b5a63afe95c"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L1180)

<a id="contract-36fac2646a545b7"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L900)

<a id="contract-69da2e29dfa16b8"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L967)

<a id="contract-28f36cb07fe616f"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L1180)

<a id="contract-ee5f4a06838efaa"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L946)

<a id="contract-1c37f44aee77843"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L965)

<a id="contract-d0e8243d3b3ac2a"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L1006)

<a id="contract-6be09050c2a7f38"></a> `IsParticipant`。配置 `epilogue_throttle_phase_bit` 在本体取 `0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L947)

<a id="contract-77b8c8eb34ec56e"></a> `KDAChunkwise.__init__`。配置 `self.threads_per_cta` 在本体取 `self.threads_per_warp * len((*self.cuda_warp_ids, *self.cuda_subchunk_warp_ids, self.mma_warp_id, self.load_warp_id, self.epilogue_warp_id, self.load_beta_warp_id))`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L210)

<a id="contract-12704b7b375d37a"></a> `KdaChunkFwdRecompWUSm100NamedBarriers`。配置 `EpilogueCudaCore` 在本体取 `1`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L29)

<a id="contract-b2460fc1cf7d46e"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `128 / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L466)

<a id="contract-90b46d4222f0f41"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `128 / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L448)

<a id="contract-4b3b1725d87ef68"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `128 / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L453)

<a id="contract-25724b9660827fe"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `128 / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L469)

<a id="contract-2587676fdcd89d6"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L448)

<a id="contract-1c2e0ca042044ff"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L453)

<a id="contract-564eda63345cb8f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L436)

<a id="contract-a1c0857386c7b87"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L433)

<a id="contract-117ceaa35a821aa"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L421)

<a id="contract-e0755eb69657825"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L463)

<a id="contract-822e8e825a913f1"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L488)

<a id="contract-816d337163645de"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L428)

<a id="contract-fc8cf31ecda513f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L428)

<a id="contract-195adb46ee00fd4"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L477)

<a id="contract-c08f2762bb7d56c"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L429)

<a id="contract-d19f78a76f29d46"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L456)

<a id="contract-747ef719f502c39"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L491)

<a id="contract-848fea8c8c06c3e"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L431)

<a id="contract-d9286a11894810e"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L401)

<a id="contract-450af0d8c57613f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L428)

<a id="contract-b0736e43c5dc3ae"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L449)

<a id="contract-b504302d0809f58"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L448)

<a id="contract-6ebcb0a22a02d9d"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L404)

<a id="contract-bc38adf991d34ff"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L488)

<a id="contract-d24dc2d70225595"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L424)

<a id="contract-99594f200e4915e"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L466)

<a id="contract-f0e91b97bba4579"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L563)

<a id="contract-0ec0eaa9b0b370d"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L601)

<a id="contract-a543131a1e46f6f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L427)

<a id="contract-c11b04325291757"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L447)

<a id="contract-e9cc9cbab57b136"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L596)

<a id="contract-c8e414a5bbac356"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L518)

<a id="contract-56b119039c037d4"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L331)

<a id="contract-97fa2c6f296ca98"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L442)

<a id="contract-9ed099ec52f7366"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L432)

<a id="contract-3c65c03dd18d7c9"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L521)

<a id="contract-e4b0bb81e619f52"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L447)

<a id="contract-950ffa75e7e69de"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L563)

<a id="contract-51e96ff35103fde"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L429)

<a id="contract-6f2d55e3e1370d5"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L566)

<a id="contract-38171d4b88f1e3a"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L601)

<a id="contract-959a61f9f41a053"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L594)

<a id="contract-0b56eced57bc794"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L518)

<a id="contract-a781dd8b952fdda"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L447)

<a id="contract-9f0704d54bfcccf"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L334)

<a id="contract-6f9506b46d54b1e"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L427)

<a id="contract-727ead17788549a"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L334)

<a id="contract-b5eb38e31fa5895"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L430)

<a id="contract-0cc20f9d67f594a"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L432)

<a id="contract-62fd8b540ef6942"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L450)

<a id="contract-b8ad1f2ae572e6a"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L333)

<a id="contract-7dcbd269e2d3dbe"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L445)

<a id="contract-fd5c4eb22e72d44"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L604)

<a id="contract-1468f62bf3a0cf8"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L331)

<a id="contract-04f91b02cf593fa"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L437)

<a id="contract-e96745c457165f9"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L442)

<a id="contract-258210b8c6fc89e"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L601)

<a id="contract-dc6196c774d7f89"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L430)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
