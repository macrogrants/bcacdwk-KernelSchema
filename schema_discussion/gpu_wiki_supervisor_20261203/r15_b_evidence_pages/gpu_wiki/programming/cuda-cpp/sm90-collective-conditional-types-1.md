# SM90 collective · 复合类型与条件选择（1）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-ad4c132fef5cbb5"></a> `sm90_gmma_builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutA, ElementB, GmemLayoutB` 成立）。 [原特化第 525 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L525)

<a id="pred-a0fb42e7693c766"></a> `sm90_gmma_builder_gated`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutA, ElementB, GmemLayoutB` 成立）。 [原特化第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L180)

<a id="pred-3f7425ffb0eefbe"></a> `sm90_gmma_builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutATag, ElementB, GmemLayoutBTag` 成立）。 [原特化第 553 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L553)

<a id="pred-0e97324a0e91074"></a> `sm90_gmma_builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutATag, ElementB, GmemLayoutBTag` 成立）。 [原特化第 553 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L553)

<a id="pred-25d2b84b87a989d"></a> `sm90_gmma_builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutATag, ElementB, GmemLayoutBTag` 成立）。 [原特化第 542 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L542)

<a id="pred-b7e4cd450b20642"></a> `sm90_gmma_builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutATag, ElementB, GmemLayoutBTag` 成立）。 [原特化第 546 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L546)

<a id="pred-e653bf4b5a9d621"></a> `sm90_gmma_builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutATag, ElementB, GmemLayoutBTag` 成立）。 [原特化第 553 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L553)

<a id="pred-92b5a556e2d9287"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `InternalSmemLayoutAtomB, InternalElementB` 成立）。 [原特化第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L184)

<a id="pred-ba224ba2b2b9455"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `InternalSmemLayoutAtomB, InternalElementB` 成立）。 [原特化第 183 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L183)

<a id="pred-0be8284d79c5a89"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `InternalSmemLayoutAtomB, InternalElementB` 成立）。 [原特化第 184 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L184)

<a id="pred-77559f87fa2f6e1"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `InternalSmemLayoutAtomB, InternalElementB` 成立）。 [原特化第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L184)

<a id="pred-366857099cd9bf2"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `InternalSmemLayoutAtomB, InternalElementB` 成立）。 [原特化第 185 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L185)

<a id="pred-1a9ca6f1bbd745a"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。排除以下情形（选择通用转置模式）。 [原特化第 202 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L202)

<a id="pred-8bc47a15c33780a"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。排除以下情形（选择通用转置模式）。 [原特化第 208 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L208)

<a id="pred-5e843a50b14a991"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。排除以下情形（选择通用转置模式）。 [原特化第 207 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L207)

<a id="pred-a926634a40e05bb"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。排除以下情形（选择通用转置模式）。 [原特化第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L207)

<a id="pred-e99f5284371a1d0"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。排除以下情形（选择通用转置模式）。 [原特化第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L207)

<a id="pred-c21745de4545c0a"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 180 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L180)

<a id="pred-83c81ea41252b75"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 179 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L179)

<a id="pred-7477bd1e8892cdf"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 188 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L188)

<a id="pred-40e1abe67f3afe0"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 194 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L194)

<a id="pred-5dfdc1a1c00fde8"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 180 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L180)

<a id="pred-4f16f5d0ff36b8a"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L180)

<a id="pred-c0da2334fe52ad0"></a> `sm90_mma_tma_gmma_rs_warpspecialized_mixed_input`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 282 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L282)

<a id="pred-fadd2b252cf073b"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 193 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L193)

<a id="pred-84e53d696779a57"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L193)

<a id="pred-2b5da22dc781510"></a> `sm90_mma_tma_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L193)

<a id="pred-1c069d5bc1fec70"></a> `sm90_mma_multistage_gmma_rs_warpspecialized`。此特化执行编译期谓词 `TransposeB xor (cute::is_same_v<SmemLayoutB, GmmaSmemLayoutB>)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 181 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L181)

<a id="pred-1bb27c2b5d2ce0c"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, cutlass::gemm::collective::detail::tma_alignment_bytes` 成立。 [原特化第 119 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L119)

<a id="pred-de80333c3252346"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, cutlass::gemm::collective::detail::tma_alignment_bytes` 成立。 [原特化第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L119)

<a id="pred-18c6180729cf029"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, cutlass::gemm::collective::detail::tma_alignment_bytes` 成立。 [原特化第 119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L119)

<a id="pred-45836bed3427a42"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 803 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L803)

<a id="pred-322d4da342cc3fa"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 906 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L906)

<a id="pred-b840af65bc444fb"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 803 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L803)

<a id="pred-d609d92fdf5846a"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 906 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L906)

<a id="pred-c9006591ad143f0"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 790 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L790)

<a id="pred-68edeb3ffa08874"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 893 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L893)

<a id="pred-67b7047efe7f236"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 764 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L764)

<a id="pred-d874bc2208d62a7"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 862 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L862)

<a id="pred-3ca3f5127b97f31"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 796 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L796)

<a id="pred-8138d403a436e9d"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 899 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L899)

<a id="pred-fe1ec196d6a1b89"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 803 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L803)

<a id="pred-0a2801c625a2af8"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::cp_async_min_alignment_bytes` 成立。 [原特化第 906 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L906)

<a id="pred-1d1698f9ddf4890"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 1107 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1107)

<a id="pred-b9eab9dcd06c500"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 237 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L237)

<a id="pred-702ffa52a0defc2"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 405 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L405)

<a id="pred-4015c8ed0050771"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 548 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L548)

<a id="pred-deae9f47694fb7b"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 652 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L652)

<a id="pred-f657662dd54e785"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 1107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1107)

<a id="pred-12191348e2169c2"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 237 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L237)

<a id="pred-f2f7e2f30a7c146"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 405 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L405)

<a id="pred-efb35b94ad51f4b"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 548 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L548)

<a id="pred-b9e077547506d3e"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 652 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L652)

<a id="pred-bfd0e724b4b39a4"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 1080 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1080)

<a id="pred-8976c69a23fce37"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 230 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L230)

<a id="pred-4570f282dbe5f4e"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 396 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L396)

<a id="pred-7e9e8e73ade7aa5"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 537 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L537)

<a id="pred-67d7b9d02189a77"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 639 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L639)

<a id="pred-02db51f8ada6bf3"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 196 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L196)

<a id="pred-e6efc9b88d7b998"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 295 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L295)

<a id="pred-8c88efb09e58321"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 416 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L416)

<a id="pred-196b6c4a38ab1cd"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 520 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L520)

<a id="pred-ed3be90e2785bd0"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 613 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L613)

<a id="pred-4dbf1fe7806d784"></a> `sm90_sparse_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L123)

<a id="pred-ec47655e871bb1e"></a> `sm90_sparse_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 224 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L224)

<a id="pred-ff66c38ab0a9f9d"></a> `sm90_gmma_builder_mixed_input`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L112)

<a id="pred-2c78524676e2339"></a> `sm90_gmma_builder_interleaved`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L79)

<a id="pred-a65e694bfc4b720"></a> `sm90_gmma_builder_gated`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L174)

<a id="pred-851d7cc0871c04b"></a> `sm90_gmma_builder_gated`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L87)

<a id="pred-ddae6d9d1011ee2"></a> `sm90_gmma_builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 1100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1100)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-767a0c528)
