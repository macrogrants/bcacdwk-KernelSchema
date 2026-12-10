# SM90 · 配置与计算方式（1）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-4a6b690377b5c70"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L137)

<a id="contract-40e1e9ce127b476"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L137)

<a id="contract-f176faa0ca02e18"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L129)

<a id="contract-089d423cd85e1d5"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L129)

<a id="contract-f521a862a2b318c"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L129)

<a id="contract-a5c260b737bdd5d"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L137)

<a id="contract-e23143b7826a008"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L137)

<a id="contract-cc4e34f8527414b"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L129)

<a id="contract-66e05ea55c02205"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L129)

<a id="contract-0c09469f8348643"></a> `GemmUniversal`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L137)

<a id="contract-0f48685c22af1d0"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L335)

<a id="contract-ce0d27f7a8a614b"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L380)

<a id="contract-45e34d6fad46072"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L252)

<a id="contract-38a534e02a363cc"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L351)

<a id="contract-d6ca6b049f5f706"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L569)

<a id="contract-0beba8da936f96f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L248)

<a id="contract-51350f71135ece4"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L378)

<a id="contract-b56a5b39925b248"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L330)

<a id="contract-37ce97c6807d2f2"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L234)

<a id="contract-c0f8112e837c6ff"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L465)

<a id="contract-f43f27a1ac7ba72"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L352)

<a id="contract-e7e119731978898"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L235)

<a id="contract-9db0aea0e0e99cf"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L377)

<a id="contract-71225ae8ada83e7"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L375)

<a id="contract-6e3a86f3b9ef820"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L291)

<a id="contract-1065684f5ad2a24"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L297)

<a id="contract-098509844874f5b"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L297)

<a id="contract-68f4c413412442f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L299)

<a id="contract-08f7465beca4156"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L299)

<a id="contract-8ea72874dcf8737"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L334)

<a id="contract-031d626a858ecb5"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L248)

<a id="contract-ed5a5d5df14c31f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L319)

<a id="contract-732df3fce684307"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L299)

<a id="contract-6273da86452d159"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L335)

<a id="contract-f656acac90c302f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L233)

<a id="contract-e60d4ad7f8efbab"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L237)

<a id="contract-e9c374961662207"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L297)

<a id="contract-376bdff80e83cd5"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L465)

<a id="contract-40aa719f01c6212"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L233)

<a id="contract-556fd449e57e6fb"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L291)

<a id="contract-1deec949c49fe43"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L292)

<a id="contract-b13ac8aa2737a79"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L470)

<a id="contract-39e669b9a61e588"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L375)

<a id="contract-dd0699c4864dbbd"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L234)

<a id="contract-edd70dde89ac237"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L330)

<a id="contract-86350cb3dfa4caf"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L380)

<a id="contract-38d194d99b5248d"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L248)

<a id="contract-9f3a337ef59a4eb"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L334)

<a id="contract-6077cf7b7130ba7"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L331)

<a id="contract-71aa856603eee3f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L334)

<a id="contract-5793b9a6b85e3a7"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L554)

<a id="contract-f30b5000178e46e"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L351)

<a id="contract-b4ed545ecc7d1d3"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L253)

<a id="contract-95e07ed78392eab"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L249)

<a id="contract-fa5d6fbb52a7c5a"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L279)

<a id="contract-92494451162ab26"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L252)

<a id="contract-5a7f70d3e52b776"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L377)

<a id="contract-4de1447c2dbb84f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L334)

<a id="contract-a16a29c0c1b940a"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L334)

<a id="contract-aa6fb2da3925bd2"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L569)

<a id="contract-301fff28d611d26"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L336)

<a id="contract-63f55464de9c596"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L385)

<a id="contract-c23db5f9e1076f4"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L254)

<a id="contract-e0f1690b149eb94"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L353)

<a id="contract-5b03172eda965a6"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L570)

<a id="contract-52204e72e8b65a0"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L250)

<a id="contract-d38895568a6188b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L379)

<a id="contract-078834a2eefff3b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L331)

<a id="contract-58f929acb559a85"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L236)

<a id="contract-c48c0fa6d788ca7"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L468)

<a id="contract-3c7fd7880090449"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L354)

<a id="contract-7a22833ee109692"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L237)

<a id="contract-02ab04dc36208e9"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L378)

<a id="contract-0777d130752455f"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L380)

<a id="contract-b111adb8361b05f"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L293)

<a id="contract-b92120be4d4b244"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L298)

<a id="contract-735d750f79bb896"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L298)

<a id="contract-29f6f7e39028511"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L300)

<a id="contract-1995a76ec65b0dd"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L300)

<a id="contract-fb0ebc9657853c8"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L335)

<a id="contract-64628d6e2359cb7"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L250)

<a id="contract-68e816029c1b543"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L321)

<a id="contract-7827c6b31b30c11"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L300)

<a id="contract-1d35d6805ed2d66"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L337)

<a id="contract-b3e616b38b4bb91"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L235)

<a id="contract-f65dfb35c12ff61"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L239)

<a id="contract-2a1131d818dd50c"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L298)

<a id="contract-bdaacc4f510c1be"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L468)

<a id="contract-46fbd74b9e0cc4b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L235)

<a id="contract-49de0d2bbaa00d8"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L293)

[返回SM90 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
