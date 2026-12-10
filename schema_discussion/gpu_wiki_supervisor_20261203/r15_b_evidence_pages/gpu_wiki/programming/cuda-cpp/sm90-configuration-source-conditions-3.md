# SM90 · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-50197e96616ae"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L482)

<a id="rule-8a61d48ec61a7"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L487)

<a id="rule-43b510129d7a0"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_k` 取 `(K + args.group_size - 1) / args.group_size`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L565)

<a id="rule-4d1f76576087f"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_k` 取 `(K + args.group_size - 1) / args.group_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L486)

<a id="rule-db8a807e1a1f1"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_k` 取 `ceil_div(K, args.group_size)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L481)

<a id="rule-dbfa9f3f18f4d"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_k` 取 `ceil_div(K, args.group_size)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L481)

<a id="rule-c9393be99b1e9"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_mn` 取 `SwapAB ? N : M`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L564)

<a id="rule-99de99b986a90"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_mn` 取 `SwapAB ? N : M`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L480)

<a id="rule-48a3405017df5"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_mn` 取 `SwapAB ? N : M`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L480)

<a id="rule-78603c63749ce"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_mn` 取 `SwapAB ? N : M`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L485)

<a id="rule-9d5f50dcd3ac9"></a> `::can_implement`。分支 `条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L333)

<a id="rule-7ed1c3bff94cc"></a> `::can_implement`。分支 `条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L333)

<a id="rule-78946b13ff106"></a> `::can_implement`。分支 `条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L333)

<a id="rule-7f1a8ca6084d1"></a> `::can_implement`。分支 `条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L333)

<a id="rule-60c39974ebe9b"></a> `::can_implement`。分支 `条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L332)

<a id="rule-5ea11db4ca83f"></a> `::can_implement`。分支 `条件分支 (not cute::is_void_v<ElementC>)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L344)

<a id="rule-f13abe932f665"></a> `::can_implement`。分支 `条件分支 (not cute::is_void_v<ElementC>)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L344)

<a id="rule-8261aa0659b91"></a> `::can_implement`。分支 `条件分支 (not cute::is_void_v<ElementC>)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L344)

<a id="rule-8344a98971eab"></a> `::can_implement`。分支 `条件分支 (not cute::is_void_v<ElementC>)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L344)

<a id="rule-85d22bff1cb87"></a> `::can_implement`。分支 `条件分支 (not cute::is_void_v<ElementC>)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L343)

<a id="rule-6fcab2eb439c8"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L407)

<a id="rule-f62958edb6d03"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L406)

<a id="rule-94f51658166a9"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L407)

<a id="rule-99790a9ae5f3a"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L407)

<a id="rule-0a33142d9a7a4"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L413)

<a id="rule-9a5fe6a9b1af7"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L412)

<a id="rule-b83a629d20cc9"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L413)

<a id="rule-dd6bfa847a6c5"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L413)

<a id="rule-b1f93c8d56e0e"></a> `::can_implement`。分支 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L597)

<a id="rule-2022d1ecf94d9"></a> `::can_implement`。分支 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L597)

<a id="rule-9308d180fe096"></a> `::can_implement`。分支 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_k` 取 `ceil_div(K, args.chunk_size)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L596)

<a id="rule-bf91afd1e43cb"></a> `::can_implement`。分支 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_k` 取 `ceil_div(K, args.chunk_size)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L596)

<a id="rule-ecccefc362bd7"></a> `::can_implement`。分支 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_mn` 取 `SwapAB ? N : M`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L595)

<a id="rule-0d52b59a25d80"></a> `::can_implement`。分支 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_mn` 取 `SwapAB ? N : M`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L595)

<a id="rule-1392432d7e8b8"></a> `::compress_two_chunks_legacy`。MMA 组织 `ElementEBitsPerElementAMma` 取 `typename SparseConfig::ElementEBitsPerElementAMma{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L112)

<a id="rule-d1144ea5e3438"></a> `::compress_two_chunks_legacy`。MMA 组织 `ElementEBitsPerElementAMma` 取 `typename SparseConfig::ElementEBitsPerElementAMma{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L112)

<a id="rule-15b4ad37a6889"></a> `::compress_two_chunks_legacy`。MMA 组织 `ElementEBitsPerElementAMma` 取 `typename SparseConfig::ElementEBitsPerElementAMma{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L112)

<a id="rule-214c6bc99b46c"></a> `::compress_two_chunks_legacy`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L111)

<a id="rule-2ac7a8f594e60"></a> `::compress_two_chunks_legacy`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L111)

<a id="rule-0a6e480572a5a"></a> `::compress_two_chunks_legacy`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L111)

<a id="rule-5f766a786e7b3"></a> `::compute_stage_count_or_override`。屏障 `stage_barrier_bytes` 取 `32`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L71)

<a id="rule-0b53c9483c359"></a> `::compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L65)

<a id="rule-598ad7db1225a"></a> `::compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L65)

<a id="rule-aef6d84f1cdc9"></a> `::compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L72)

<a id="rule-c9ab216ce3ce8"></a> `::compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L72)

<a id="rule-6af542398ffea"></a> `::compute_stage_count_or_override`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L72)

<a id="rule-1494643905d64"></a> `::compute_stage_count_or_override_gated`。屏障 `stage_barrier_bytes` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L45)

<a id="rule-54924b42d80b6"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。屏障 `stage_barrier_bytes` 取 `32`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L105)

<a id="rule-50c0d8b6d90eb"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L139)

<a id="rule-aa2cf5692ca1e"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L132)

<a id="rule-6b26a85bb68ac"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L139)

<a id="rule-56bf5e1464c83"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。缩放项 `scale_bytes` 取 `(s_bits * size<0>(TileShapeMNK{}) * scale_zero_k_tile) / 8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L112)

<a id="rule-42d6aa478ce5c"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。缩放项 `scale_bytes` 取 `cutlass::bits_to_bytes(s_bits * size<0>(TileShapeMNK{}) * scale_zero_k_tile)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L146)

<a id="rule-e501c731d6621"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。缩放项 `scale_bytes` 取 `cutlass::bits_to_bytes(s_bits * size<0>(TileShapeMNK{}) * scale_zero_k_tile)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L139)

<a id="rule-cd48109e1cb8c"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。缩放项 `scale_bytes` 取 `cutlass::bits_to_bytes(s_bits * size<0>(TileShapeMNK{}) * scale_zero_k_tile)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L146)

<a id="rule-3196f704ea1ca"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。缩放项 `scale_zero_k_tile` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L106)

<a id="rule-c2e07366131f0"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。缩放项 `scale_zero_k_tile` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L140)

<a id="rule-9e8888ff5313e"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。缩放项 `scale_zero_k_tile` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L133)

<a id="rule-e5057df6ed2de"></a> `::compute_stage_count_or_override_single_affine_transformed_input`。缩放项 `scale_zero_k_tile` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L140)

<a id="rule-cbd5f0bb6325d"></a> `::compute_stage_count_or_override_sparse`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L67)

<a id="rule-d798bacc54c9a"></a> `::compute_stage_count_or_override_sparse`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L67)

<a id="rule-d14c063a93ecd"></a> `::compute_stage_count_with_blockwise_scale`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L91)

<a id="rule-2770b4a444e68"></a> `::compute_stage_count_with_blockwise_scale`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L91)

<a id="rule-b7964501c214d"></a> `::compute_stage_count_with_blockwise_scale`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L91)

<a id="rule-d73f87e107bd7"></a> `::compute_stage_count_with_blockwise_scale`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementBlockScale>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L94)

<a id="rule-1162597db2a65"></a> `::compute_stage_count_with_blockwise_scale`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementBlockScale>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L94)

<a id="rule-84fa87cae6bb3"></a> `::compute_stage_count_with_blockwise_scale`。缩放项 `scale_bits` 取 `cute::sizeof_bits_v<ElementBlockScale>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L94)

<a id="rule-6c17de977fa98"></a> `::compute_tma_transaction_bytes`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_tx_bytes` 取 `(size<0>(SmemLayoutScale{}) * size<1>(SmemLayoutScale{}) * static_cast<uint32_t>(cute::sizeof_bits_v<ElementScale>) / 8)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L344)

<a id="rule-d20687e442b6d"></a> `::copy_vec_pred`。MMA 组织 `IsQmmaF6` 取 `cute::sizeof_bits_v<Element> == 6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L540)

<a id="rule-dd9f543780a75"></a> `::copy_vec_pred`。MMA 组织 `IsQmmaF6` 取 `cute::sizeof_bits_v<Element> == 6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L509)

<a id="rule-489b658bb2b68"></a> `::copy_vec_pred`。MMA 组织 `IsQmmaF6` 取 `cute::sizeof_bits_v<Element> == 6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L540)

<a id="rule-6f8562889656a"></a> `::copy_vec_pred`。MMA 组织 `IsQmmaF6` 取 `cute::sizeof_bits_v<Element> == 6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L539)

<a id="rule-3dd9b0a22d49e"></a> `::copy_vec_pred`。几何形状 `ValueShapeCols` 取 `shape<1>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L558)

<a id="rule-0cf5a6f11a2dd"></a> `::copy_vec_pred`。几何形状 `ValueShapeCols` 取 `shape<1>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L527)

<a id="rule-1e9f6bcc9c8cc"></a> `::copy_vec_pred`。几何形状 `ValueShapeCols` 取 `shape<1>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L506)

<a id="rule-9247bb3ba1281"></a> `::copy_vec_pred`。几何形状 `ValueShapeCols` 取 `shape<1>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L558)

<a id="rule-8cd45976813f0"></a> `::copy_vec_pred`。几何形状 `ValueShapeCols` 取 `shape<1>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L557)

<a id="rule-8b3b736391339"></a> `::copy_vec_pred`。几何形状 `ValueShapeRows` 取 `shape<0>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L557)

<a id="rule-cf3f2e1ed146c"></a> `::copy_vec_pred`。几何形状 `ValueShapeRows` 取 `shape<0>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L526)

<a id="rule-32ed500628eea"></a> `::copy_vec_pred`。几何形状 `ValueShapeRows` 取 `shape<0>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L505)

<a id="rule-53d009f60d1f0"></a> `::copy_vec_pred`。几何形状 `ValueShapeRows` 取 `shape<0>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L557)

<a id="rule-3f053000793ae"></a> `::copy_vec_pred`。几何形状 `ValueShapeRows` 取 `shape<0>(ValueShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L556)

<a id="rule-9464a07fcc50e"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_col` 取 `threadIdx_X % ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L575)

<a id="rule-f3676e74c1372"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_col` 取 `threadIdx_X % ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L544)

<a id="rule-93655521aa540"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_col` 取 `threadIdx_X % ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L519)

<a id="rule-c8bc76e39c183"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_col` 取 `threadIdx_X % ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L575)

<a id="rule-413fde1f768d0"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_col` 取 `threadIdx_X % ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L574)

<a id="rule-7d45641b32b40"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_row` 取 `threadIdx_X / ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L574)

<a id="rule-3218206a485a9"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_row` 取 `threadIdx_X / ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L543)

<a id="rule-9dff329a8aa5a"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_row` 取 `threadIdx_X / ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L518)

<a id="rule-7994cb4931bc7"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_row` 取 `threadIdx_X / ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L574)

<a id="rule-55607b202aa5a"></a> `::copy_vec_pred`。线程布局 `threadIdx_X_row` 取 `threadIdx_X / ThreadShapeCols`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L573)

<a id="rule-7755dab7ace0a"></a> `::copy_vec_pred`。线程数 `ThreadShapeCols` 取 `shape<1>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L572)

<a id="rule-6aeeb7db90336"></a> `::copy_vec_pred`。线程数 `ThreadShapeCols` 取 `shape<1>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L541)

<a id="rule-4925714ef7878"></a> `::copy_vec_pred`。线程数 `ThreadShapeCols` 取 `shape<1>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L516)

<a id="rule-82b88ea023f4f"></a> `::copy_vec_pred`。线程数 `ThreadShapeCols` 取 `shape<1>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L572)

<a id="rule-6b999590bf3fd"></a> `::copy_vec_pred`。线程数 `ThreadShapeCols` 取 `shape<1>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L571)

<a id="rule-59dd7d8392900"></a> `::copy_vec_pred`。线程数 `ThreadShapeRows` 取 `shape<0>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L571)

<a id="rule-75ebbd58a5b8e"></a> `::copy_vec_pred`。线程数 `ThreadShapeRows` 取 `shape<0>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L540)

<a id="rule-917a22b979391"></a> `::copy_vec_pred`。线程数 `ThreadShapeRows` 取 `shape<0>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L515)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
