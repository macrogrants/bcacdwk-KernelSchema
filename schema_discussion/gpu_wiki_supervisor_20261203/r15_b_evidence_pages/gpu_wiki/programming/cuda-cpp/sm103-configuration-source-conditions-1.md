# SM103 · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d70fe25d79b9a"></a> `89_sm103_fp4_ultra_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L87)

<a id="rule-72d559a32d201"></a> `89_sm103_fp4_ultra_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L87)

<a id="rule-bc195e5f18d66"></a> `89_sm103_fp4_ultra_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L87)

<a id="rule-40b8a7a95f1b8"></a> `89_sm103_fp4_ultra_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L87)

<a id="rule-897ea65e424cc"></a> `90_sm103_fp4_ultra_grouped_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L114)

<a id="rule-01186db80fa21"></a> `90_sm103_fp4_ultra_grouped_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L114)

<a id="rule-4608929c75e1e"></a> `90_sm103_fp4_ultra_grouped_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L114)

<a id="rule-67ea319fb097c"></a> `89_sm103_fp4_ultra_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L93)

<a id="rule-3464b41887cc3"></a> `89_sm103_fp4_ultra_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L93)

<a id="rule-02fb1c5eeb107"></a> `89_sm103_fp4_ultra_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L93)

<a id="rule-f1822bcde4532"></a> `89_sm103_fp4_ultra_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L93)

<a id="rule-5af4c8a7f153c"></a> `90_sm103_fp4_ultra_grouped_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L119)

<a id="rule-7e3125f667fe3"></a> `90_sm103_fp4_ultra_grouped_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L119)

<a id="rule-a145d20a7683c"></a> `90_sm103_fp4_ultra_grouped_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L119)

<a id="rule-1b5dda68f7879"></a> `89_sm103_fp4_ultra_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L101)

<a id="rule-574ac12f96b78"></a> `89_sm103_fp4_ultra_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L101)

<a id="rule-a996c0e1827e0"></a> `89_sm103_fp4_ultra_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L101)

<a id="rule-8b2d1afe2ee9d"></a> `89_sm103_fp4_ultra_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L101)

<a id="rule-8a25b40cb2298"></a> `90_sm103_fp4_ultra_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L124)

<a id="rule-efebbaaedb625"></a> `90_sm103_fp4_ultra_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L124)

<a id="rule-c7e4c40984b2a"></a> `90_sm103_fp4_ultra_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L124)

<a id="rule-18336adc8df58"></a> `89_sm103_fp4_ultra_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L100)

<a id="rule-293a1e362de28"></a> `89_sm103_fp4_ultra_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L100)

<a id="rule-d6655c5873bdb"></a> `89_sm103_fp4_ultra_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L100)

<a id="rule-294522ee2e522"></a> `89_sm103_fp4_ultra_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L100)

<a id="rule-31aa6b706d2b3"></a> `90_sm103_fp4_ultra_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L125)

<a id="rule-49681a1125a4b"></a> `90_sm103_fp4_ultra_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L125)

<a id="rule-e2909d3203602"></a> `90_sm103_fp4_ultra_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L125)

<a id="rule-ade8dc46caa38"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L626)

<a id="rule-f554d03b2e191"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L516)

<a id="rule-d50ecc3c51033"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L629)

<a id="rule-b46eadd259791"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L626)

<a id="rule-f07598bc4adff"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L519)

<a id="rule-2beb9f32ca837"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L516)

<a id="rule-a6a3d0ab669bd"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L627)

<a id="rule-f2eb5378e3959"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L517)

<a id="rule-7d7887ed03597"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L630)

<a id="rule-1f41bae34a4d0"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L627)

<a id="rule-bd700b1a07237"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L520)

<a id="rule-59e9b157a084e"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L517)

<a id="rule-d133e8184ea4d"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L376)

<a id="rule-c22d7f1a2a418"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L376)

<a id="rule-0dd336e4f270b"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L377)

<a id="rule-95ed6b7f31715"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L376)

<a id="rule-521c74f5386b2"></a> `::can_implement`。缩放项 `IsBlockscaled` 取 `!cute::is_void_v<ElementSF>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L376)

<a id="rule-83e149b18458f"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L365)

<a id="rule-4ac7c83be28a2"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L365)

<a id="rule-1e617010f6db6"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L366)

<a id="rule-c02b7aad7be36"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L365)

<a id="rule-48ddca09dabac"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L365)

<a id="rule-42f1c23e59bc3"></a> `::fp4_bmm_impl`。对齐要求 `alignment` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_gemm_cutlass_sm103.cu#L141)

<a id="rule-7fc446ea2648d"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L405)

<a id="rule-a66cd744a7aa0"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L346)

<a id="rule-4a600e68636eb"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L397)

<a id="rule-2a9659cf13b3b"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L398)

<a id="rule-869a64c919ad5"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L405)

<a id="rule-4cd08198731e5"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L397)

<a id="rule-88adbd26f55d6"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L346)

<a id="rule-3e03b78b58671"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L338)

<a id="rule-df0f97c5752cf"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L339)

<a id="rule-53aa87ae339fb"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L338)

<a id="rule-2457411d68a62"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L610)

<a id="rule-84543613f3c03"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L613)

<a id="rule-ca263ec65769c"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L610)

<a id="rule-5a9e390b162ca"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L609)

<a id="rule-714c5b37647f8"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L612)

<a id="rule-8244209982ce5"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L609)

<a id="rule-fe91f179ca0d1"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L427)

<a id="rule-1db64ed0076f9"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L366)

<a id="rule-8fabd521a7afd"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L419)

<a id="rule-2ac3bd74dd070"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L420)

<a id="rule-c8bbc159244ee"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L427)

<a id="rule-a54686ef07121"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L419)

<a id="rule-2c4c4bb46bb49"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L366)

<a id="rule-a81ff4da85ea8"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L358)

<a id="rule-d48053c5b035d"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L359)

<a id="rule-168965852caf7"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L358)

<a id="rule-739f0847e0aaa"></a> `::load_ab`。缓冲区 `BuffersPerKtile` 取 `3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1023)

<a id="rule-071590f0507c9"></a> `::load_ab`。缓冲区 `BuffersPerKtile` 取 `3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L889)

<a id="rule-02946453ae6be"></a> `::load_ab`。缓冲区 `BuffersPerKtile` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1026)

<a id="rule-b34bb4f8209b7"></a> `::load_ab`。缓冲区 `BuffersPerKtile` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1023)

<a id="rule-93de16d943325"></a> `::load_ab`。缓冲区 `BuffersPerKtile` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L892)

<a id="rule-dead66176e19c"></a> `::load_ab`。缓冲区 `BuffersPerKtile` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L889)

<a id="rule-fe6499991513f"></a> `::mma`。步幅 `sf_stride` 取 `TiledMma::SFVecSize == 16 ? 6 : 3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1257)

<a id="rule-02222b4a3b029"></a> `::mma`。步幅 `sf_stride` 取 `TiledMma::SFVecSize == 16 ? 6 : 3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1115)

<a id="rule-741923d038fbc"></a> `::mma`。步幅 `sf_stride` 取 `TiledMma::SFVecSize == 16 ? 6 : 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1260)

<a id="rule-b2b9858169b3d"></a> `::mma`。步幅 `sf_stride` 取 `TiledMma::SFVecSize == 16 ? 6 : 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1257)

<a id="rule-ee9b24669d5c5"></a> `::mma`。步幅 `sf_stride` 取 `TiledMma::SFVecSize == 16 ? 6 : 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1118)

<a id="rule-bab8180bf4855"></a> `::mma`。步幅 `sf_stride` 取 `TiledMma::SFVecSize == 16 ? 6 : 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1115)

<a id="rule-5e77e4eb364ec"></a> `::mma`。缓冲区 `MmasPerSfBuffer` 取 `8 / SF_BUFFERS_PER_TILE_K`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1260)

<a id="rule-c00c616d7c4bb"></a> `::mma`。缓冲区 `MmasPerSfBuffer` 取 `8 / SF_BUFFERS_PER_TILE_K`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1118)

<a id="rule-3b4b59bb84617"></a> `::mma`。缓冲区 `MmasPerSfBuffer` 取 `8 / SF_BUFFERS_PER_TILE_K`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1263)

<a id="rule-493601293dfcb"></a> `::mma`。缓冲区 `MmasPerSfBuffer` 取 `8 / SF_BUFFERS_PER_TILE_K`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1260)

<a id="rule-f9ba838b9a60b"></a> `::mma`。缓冲区 `MmasPerSfBuffer` 取 `8 / SF_BUFFERS_PER_TILE_K`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1121)

<a id="rule-ccbd084a683a1"></a> `::mma`。缓冲区 `MmasPerSfBuffer` 取 `8 / SF_BUFFERS_PER_TILE_K`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1118)

<a id="rule-f0e4cb1dfe240"></a> `::mma_init`。MMA 组织 `MMA_K_SF` 取 `shape<2>(CtaShape_MNK{}) / 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L936)

<a id="rule-50d118c851be9"></a> `::mma_init`。MMA 组织 `MMA_K_SF` 取 `shape<2>(CtaShape_MNK{}) / 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L806)

<a id="rule-2ffd04013d9be"></a> `::mma_init`。MMA 组织 `MMA_K_SF` 取 `shape<2>(CtaShape_MNK{}) / 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L939)

<a id="rule-b19a0347aa99b"></a> `::mma_init`。MMA 组织 `MMA_K_SF` 取 `shape<2>(CtaShape_MNK{}) / 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L936)

<a id="rule-b1f5a3b7e87a8"></a> `::mma_init`。MMA 组织 `MMA_K_SF` 取 `shape<2>(CtaShape_MNK{}) / 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L809)

[返回SM103 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-7a94cf2df)
