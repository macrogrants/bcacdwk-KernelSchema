# SM100 · 配置与计算方式（2）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-17bee676246536f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L449)

<a id="contract-8a0a38fb8cabb9d"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L429)

<a id="contract-80352d35064c0fa"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L603)

<a id="contract-b366b52b24a8805"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits_v<ElementA>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L541)

<a id="contract-0ca6e6bcb4b7edd"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits_v<ElementA>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L738)

<a id="contract-acd6a7b6fb9687f"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits_v<ElementA>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L544)

<a id="contract-6736dddb0d7ceb1"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits_v<ElementA>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L738)

<a id="contract-b770961d0490e4a"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits_v<ElementA>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L741)

<a id="contract-dfe8d3e94f603fd"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits_v<ElementA>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L541)

<a id="contract-cf5260eade0cfd8"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cute::sizeof_bits_v<ElementA>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L738)

<a id="contract-eadf43bae8995dc"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L641)

<a id="contract-d1097f4d19fb3b5"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L644)

<a id="contract-14cb4fefa239cf8"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L641)

<a id="contract-5109baddfa35f37"></a> `Params`。配置 `min_tma_aligned_elements_A` 在本体取 `tma_alignment_bits_A / cutlass::sizeof_bits<ElementA>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L641)

<a id="contract-bccda341d3e5738"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `128 / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L468)

<a id="contract-8615c62f3556126"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `128 / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L450)

<a id="contract-0e0e2c8db875990"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `128 / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L455)

<a id="contract-60a4b82737ec875"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `128 / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L471)

<a id="contract-d864e0a3d4894f1"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L450)

<a id="contract-377be23b1fe0a94"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L455)

<a id="contract-4414a3e16270c9e"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L438)

<a id="contract-d72ab2c548237c3"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L435)

<a id="contract-59880fddb4fe96d"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L423)

<a id="contract-53efd0b0fc77097"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L465)

<a id="contract-d90a4c64adf38af"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L497)

<a id="contract-1a314e8f33eaf9d"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L430)

<a id="contract-961af9225a6b2b2"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L430)

<a id="contract-1a69c5ddc3794d4"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L486)

<a id="contract-76fe3b0936b48b2"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L431)

<a id="contract-377cb42a2392c00"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L458)

<a id="contract-3646ea4d37e32e5"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L500)

<a id="contract-7b0d4e898c13db9"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L433)

<a id="contract-59ef3b710ddf629"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L403)

<a id="contract-9d4cf47bc7d547e"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L430)

<a id="contract-0a782cbb0b836db"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L451)

<a id="contract-927365d38513923"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L450)

<a id="contract-df499e64facc2df"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L406)

<a id="contract-8f9b89faad73140"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L497)

<a id="contract-2b4abec09e8e71b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L426)

<a id="contract-b53a292eebd7611"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L468)

<a id="contract-2135fd8e90316c1"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L567)

<a id="contract-5154759682d1108"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L603)

<a id="contract-07b3a290a268eb5"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L428)

<a id="contract-98806983f8c1c08"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L597)

<a id="contract-83d665f68072d7e"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L519)

<a id="contract-3410ea582313962"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L443)

<a id="contract-2eb62a69d6ddf84"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L436)

<a id="contract-4a878279ac0a3ff"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L522)

<a id="contract-6fe97259ce8a63f"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L567)

<a id="contract-a27f0de988743f8"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L433)

<a id="contract-20f7f0f1430c28c"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L570)

<a id="contract-3054b328995960b"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L603)

<a id="contract-c67246b317d6d14"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L595)

<a id="contract-0410514e769ad38"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L519)

<a id="contract-295f3e23fcc6586"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L428)

<a id="contract-4ce6c1f33b6ec4c"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L431)

<a id="contract-242fea224940cdc"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L433)

<a id="contract-1473e439064f132"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L446)

<a id="contract-5f393cb700947f6"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L606)

<a id="contract-f4f8b4501dca25c"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L438)

<a id="contract-221329175e7af12"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L443)

<a id="contract-bef536ba77acf98"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L603)

<a id="contract-0c890a2c8998d88"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L434)

<a id="contract-788f00d40d01566"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L433)

<a id="contract-78ed851d47a1e7e"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L605)

<a id="contract-d0f310c282d6280"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits_v<ElementB>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L558)

<a id="contract-ef398e7017e3592"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits_v<ElementB>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L755)

<a id="contract-ec8a18b3db61f1d"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits_v<ElementB>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L561)

<a id="contract-1ecb526bcfde80c"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits_v<ElementB>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L755)

<a id="contract-87ff3286f39d009"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits_v<ElementB>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L758)

<a id="contract-32d7c34f7811fb2"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits_v<ElementB>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L558)

<a id="contract-2bd1c4e6909cbe8"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cute::sizeof_bits_v<ElementB>`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L755)

<a id="contract-4b74e7ac1355500"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L643)

<a id="contract-516e1fc96435804"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L646)

<a id="contract-fb9786973d7423d"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L643)

<a id="contract-3c7b0d5a24348e0"></a> `Params`。配置 `min_tma_aligned_elements_B` 在本体取 `tma_alignment_bits_B / cutlass::sizeof_bits<ElementB>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L643)

<a id="contract-3b8050c9b85332f"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L390)

<a id="contract-25e6499984bd1e2"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L366)

<a id="contract-2679fe04f0be987"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L390)

<a id="contract-e3a4a175240c8aa"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L380)

<a id="contract-d32a944a0070ce3"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L390)

<a id="contract-148ace069835c31"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_C / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L390)

<a id="contract-a8200905e895540"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_c / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L345)

<a id="contract-9bd4fea89db416f"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_c / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L355)

<a id="contract-f48f30b85914323"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_c / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L355)

<a id="contract-79963a13d0dd048"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_c / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L343)

<a id="contract-bd8a0904da250a8"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_c / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L350)

<a id="contract-1ad0db22ad7cf9a"></a> `Params`。配置 `min_tma_aligned_elements_C` 在本体取 `tma_alignment_bits_c / cutlass::sizeof_bits<ElementC>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L305)

<a id="contract-f9acf3b92560903"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L384)

<a id="contract-e176138b0dca43f"></a> `Params`。配置 `min_tma_aligned_elements_D` 在本体取 `tma_alignment_bits_D / cutlass::sizeof_bits<ElementD>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L361)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
