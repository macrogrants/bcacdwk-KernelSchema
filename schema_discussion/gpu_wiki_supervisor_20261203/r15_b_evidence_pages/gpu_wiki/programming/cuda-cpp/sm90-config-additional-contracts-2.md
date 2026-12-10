# SM90 · 配置与计算方式（2）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-81c91d1ccd08907"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L294)

<a id="contract-38fedfe7251e82b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L473)

<a id="contract-a1315313edfae01"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L376)

<a id="contract-45dbe509e33b336"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L236)

<a id="contract-e193cf744ddf5f8"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L331)

<a id="contract-6b431918b8e038b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L385)

<a id="contract-002b0023690040b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L250)

<a id="contract-3a5e3b74f6dac35"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L335)

<a id="contract-6e1c9ba29143564"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L332)

<a id="contract-a3850cb63f1a675"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L335)

<a id="contract-72028aa826b4546"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L556)

<a id="contract-707b0ffd3e0e96b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L353)

<a id="contract-9eda25a9f7d677b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L255)

<a id="contract-bdcfcba1c1e9b81"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L251)

<a id="contract-4a7cf962fde990c"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L281)

<a id="contract-3eb79b877ce2a95"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L254)

<a id="contract-36848de0f45ef1a"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L378)

<a id="contract-37b04c2c1b5a479"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L336)

<a id="contract-5d6a7db9e1f6379"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L336)

<a id="contract-919d687b5ceaf60"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L570)

<a id="contract-0637b2692eae106"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L295)

<a id="contract-d33f56f541e8d5d"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L345)

<a id="contract-07ee2adb4ad56d2"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L345)

<a id="contract-1b3a2182116f6df"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L414)

<a id="contract-46e160af6db9968"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L413)

<a id="contract-cada52df841120f"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L345)

<a id="contract-fd155744ab612f1"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L414)

<a id="contract-4cbb4ab76720a94"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L344)

<a id="contract-00e38eb9fc2dd64"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L345)

<a id="contract-090dbedf9fccb99"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L414)

<a id="contract-b0e799a04674453"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L290)

<a id="contract-e4681e651843647"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L334)

<a id="contract-8b8b3547f3eaac2"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L334)

<a id="contract-1558f8b214ab7b0"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L408)

<a id="contract-117e8318c9f920b"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L407)

<a id="contract-9080a2d6215a50f"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L334)

<a id="contract-0c240896476422b"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L408)

<a id="contract-a1dfe61b3ac0fe2"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L333)

<a id="contract-ab6014ee2581d08"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L334)

<a id="contract-854fe13bb584d4e"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L408)

<a id="contract-f8a47308a9b5b92"></a> `Params`。配置 `min_tma_aligned_elements_S` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementBlockScale>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L390)

<a id="contract-0bea2b355c7ee04"></a> `Params`。配置 `min_tma_aligned_elements_S` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementBlockScale>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L385)

<a id="contract-3e2749f62e133bb"></a> `Params`。配置 `min_tma_aligned_elements_S` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementBlockScale>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L390)

<a id="contract-6a4d07ec6dcdcc0"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L606)

<a id="contract-bf82ab0a0e50085"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L492)

<a id="contract-8fc152b47b3513f"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L492)

<a id="contract-968807b1dcf71b9"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L497)

<a id="contract-5451e37632c045e"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L576)

<a id="contract-e36779c9fad6fc4"></a> `Params`。配置 `min_tma_aligned_elements_zero` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementZero>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L606)

<a id="contract-647cf265a069cee"></a> `SM90StructuredSparseCompressor`。配置 `ElementEBitsPerChunk` 在本体取 `typename SparseConfig::ElementEBitsPerChunk{}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L85)

<a id="contract-994b79412d4c149"></a> `SM90StructuredSparseCompressor`。配置 `ElementEBitsPerChunk` 在本体取 `typename SparseConfig::ElementEBitsPerChunk{}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L85)

<a id="contract-83a57710cff9ed1"></a> `SM90StructuredSparseCompressor`。配置 `ElementEBitsPerChunk` 在本体取 `typename SparseConfig::ElementEBitsPerChunk{}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L84)

<a id="contract-0b8dea77f5f813b"></a> `SM90StructuredSparseCompressor`。配置 `ElementEBitsPerChunk` 在本体取 `typename SparseConfig::ElementEBitsPerChunk{}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L85)

<a id="contract-c409349ba4d3503"></a> `SM90StructuredSparseCompressor`。配置 `ElementEBitsPerChunk` 在本体取 `typename SparseConfig::ElementEBitsPerChunk{}`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L85)

<a id="contract-643d70fe016a691"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L169)

<a id="contract-eca1ea41982c8ad"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L168)

<a id="contract-bc4498d986c8d68"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L169)

<a id="contract-53bdbfaa0b13fe1"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L169)

<a id="contract-3d21a90177205dd"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L168)

<a id="contract-e3fa69bf5a506fa"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L168)

<a id="contract-8d6baf73e4faef9"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L169)

<a id="contract-ce7a127f909c28e"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L168)

<a id="contract-45aec623affaf4b"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L168)

<a id="contract-178f1cb8d81aeaf"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L169)

<a id="contract-5bc4a75082b2a2e"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L168)

<a id="contract-b01f3f919a5226f"></a> `TileSchedulerResponseGetter`。配置 `IsMainloopAuxiliaryLoadNeeded` 在本体取 `detail::HasAuxiliaryLoad_v<typename CollectiveMainloop::DispatchPolicy>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L167)

<a id="contract-3ec3f66d2d300dd"></a> `get_valid_schedules`。配置 `auto_epilogue` 在本体取 `EpilogueScheduleType.ScheduleAuto if not requires_transposed_epilogue else EpilogueScheduleType.EpilogueTransposed`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L462)

<a id="contract-d9412e7f4e5bf4f"></a> `get_valid_schedules`。配置 `auto_epilogue` 在本体取 `EpilogueScheduleType.ScheduleAuto if not requires_transposed_epilogue else EpilogueScheduleType.EpilogueTransposed`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L469)

<a id="contract-f62ef58072be4f6"></a> `get_valid_schedules`。配置 `auto_epilogue` 在本体取 `EpilogueScheduleType.ScheduleAuto if not requires_transposed_epilogue else EpilogueScheduleType.EpilogueTransposed`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L469)

<a id="contract-48728a38cb8daa1"></a> `get_valid_schedules`。配置 `default_epilogue` 在本体取 `EpilogueScheduleType.NoSmemWarpSpecialized if not requires_transposed_epilogue else EpilogueScheduleType.EpilogueTransposed`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L461)

<a id="contract-68ad1b7fde44f69"></a> `get_valid_schedules`。配置 `default_epilogue` 在本体取 `EpilogueScheduleType.NoSmemWarpSpecialized if not requires_transposed_epilogue else EpilogueScheduleType.EpilogueTransposed`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L468)

<a id="contract-b39624c5d6ca9b7"></a> `get_valid_schedules`。配置 `default_epilogue` 在本体取 `EpilogueScheduleType.NoSmemWarpSpecialized if not requires_transposed_epilogue else EpilogueScheduleType.EpilogueTransposed`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L468)

[返回SM90 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
