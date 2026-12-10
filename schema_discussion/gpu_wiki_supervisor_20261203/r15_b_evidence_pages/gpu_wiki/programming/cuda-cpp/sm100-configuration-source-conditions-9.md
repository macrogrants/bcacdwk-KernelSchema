# SM100 · 内核配置如何取值（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-027ae44f41305"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L607)

<a id="rule-410db92c28007"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L578)

<a id="rule-56166394f9b20"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L575)

<a id="rule-4ea8309669872"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L446)

<a id="rule-931d3de9d6a8d"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L446)

<a id="rule-49e4e397ae65b"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L449)

<a id="rule-0ab46f4ef80f3"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L448)

<a id="rule-1c28e80ffefe3"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L430)

<a id="rule-0a4722a27e327"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L443)

<a id="rule-1a14be06aac73"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L435)

<a id="rule-7fb1a66f20925"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L440)

<a id="rule-b76a62af702c6"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L519)

<a id="rule-549c80c29e5eb"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L516)

<a id="rule-673fe5024a492"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L425)

<a id="rule-2ac2c47370307"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L428)

<a id="rule-3ac34084a0e6f"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L333)

<a id="rule-1fa141644c3ad"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L333)

<a id="rule-dcb92e55527b2"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L332)

<a id="rule-a621d5eb7c16f"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L330)

<a id="rule-46acef40c7744"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L637)

<a id="rule-34ba0226dc3bf"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L637)

<a id="rule-a31438f67ea8d"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L640)

<a id="rule-e8d94722e3028"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L637)

<a id="rule-050fad4a09e06"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L605)

<a id="rule-d14b26ccb6ee6"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L576)

<a id="rule-e9951e0a5ef12"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L441)

<a id="rule-14cb1c49d0fce"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L517)

<a id="rule-83dc53e5cd14f"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L426)

<a id="rule-83ef7f54a1122"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L595)

<a id="rule-2e00f4236fb28"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L593)

<a id="rule-e61095d090762"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L605)

<a id="rule-de93fc810f7fe"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L608)

<a id="rule-ba98a9cab9e0d"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L579)

<a id="rule-dfc4a70b26bda"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L576)

<a id="rule-622e07ff6bf9e"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L431)

<a id="rule-777b0d1c22d4b"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L444)

<a id="rule-c894bdbd2c3af"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L436)

<a id="rule-65a7c5ffa0316"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L441)

<a id="rule-ce71197f95d98"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L520)

<a id="rule-ba5b99c001b2d"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L517)

<a id="rule-25275ffa643fb"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L426)

<a id="rule-aba7023836a2d"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L429)

<a id="rule-20dfb46db8e2e"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L638)

<a id="rule-1070776245a36"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L638)

<a id="rule-4df83a74dd449"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L641)

<a id="rule-9bf65984910df"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L638)

<a id="rule-02d7d0b192e13"></a> `::can_implement`。对齐要求 `tma_alignment_bits_S` 取 `cutlass::detail::get_input_alignment_bits<NonVoidElementScale>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L639)

<a id="rule-fe6cce5ead727"></a> `::can_implement`。对齐要求 `tma_alignment_bits_S` 取 `cutlass::detail::get_input_alignment_bits<NonVoidElementScale>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L639)

<a id="rule-669f4751c5490"></a> `::can_implement`。对齐要求 `tma_alignment_bits_S` 取 `cutlass::detail::get_input_alignment_bits<NonVoidElementScale>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L642)

<a id="rule-b312dc43d0f8a"></a> `::can_implement`。对齐要求 `tma_alignment_bits_S` 取 `cutlass::detail::get_input_alignment_bits<NonVoidElementScale>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L639)

<a id="rule-067daa5133ed0"></a> `::can_implement`。对齐要求 `tma_alignment_bits_d` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L334)

<a id="rule-42a81f0e2d7a3"></a> `::can_implement`。对齐要求 `tma_alignment_bits_d` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L336)

<a id="rule-48a105b3fee3a"></a> `::can_implement`。对齐要求 `tma_alignment_bits_d` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L296)

<a id="rule-301ab6a67e672"></a> `::can_implement`。对齐要求 `tma_alignment_bits_d` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L339)

<a id="rule-c4624f6a7ae43"></a> `::can_implement`。对齐要求 `tma_alignment_bits_d` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L339)

<a id="rule-321f09c3f8049"></a> `::can_implement`。对齐要求 `tma_alignment_bits_d` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L334)

<a id="rule-652f023e9918c"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L482)

<a id="rule-2a992ec67e46a"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L449)

<a id="rule-4afa7a172b472"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L459)

<a id="rule-dfb566914da46"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L417)

<a id="rule-965dacc81b8ca"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L428)

<a id="rule-dd5df003ff99d"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L423)

<a id="rule-54ce7b5b2ca0a"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L396)

<a id="rule-41eab01784925"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L471)

<a id="rule-0971d04e00922"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L485)

<a id="rule-6087ffc1fd815"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L482)

<a id="rule-31fc7691029bc"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L444)

<a id="rule-5842707c3f175"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L452)

<a id="rule-29a8351eb191a"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L445)

<a id="rule-3fcfd0d114a51"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L444)

<a id="rule-da709924ab20c"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L462)

<a id="rule-5aef15c59f365"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L420)

<a id="rule-928e259676149"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L431)

<a id="rule-bf75fddd515ee"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L423)

<a id="rule-e4d3c684a2d9c"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L423)

<a id="rule-ac70348a60f21"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L424)

<a id="rule-d60a4ac03bb24"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L426)

<a id="rule-6517fa59aaac0"></a> `::can_implement`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L399)

<a id="rule-faa8fe03a0ecd"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L436)

<a id="rule-168bd707f8195"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L377)

<a id="rule-7f44d81a037bf"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L319)

<a id="rule-2fafafb1300dc"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L455)

<a id="rule-638f04e859240"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L359)

<a id="rule-3c95ddfa24919"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L436)

<a id="rule-9d2c7355dcc4c"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L436)

<a id="rule-343912155a011"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L436)

<a id="rule-90b63f1f7af56"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L366)

<a id="rule-db8618dd75a13"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L436)

<a id="rule-c7a81424c523c"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L377)

<a id="rule-bc1dad4842538"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L378)

<a id="rule-829019c50b354"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L377)

<a id="rule-9650195cf27db"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L377)

<a id="rule-1468e631640de"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L319)

<a id="rule-a7d06d394ae38"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L323)

<a id="rule-4230a65a191ad"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L319)

<a id="rule-8638a40f23657"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L320)

<a id="rule-df97c563b6c63"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L276)

<a id="rule-4eeae17b4f361"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L426)

<a id="rule-e0f7a61ca8084"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L330)

<a id="rule-e5b225b2f643f"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L367)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
