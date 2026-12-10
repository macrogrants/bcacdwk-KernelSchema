# SM100 · 内核配置如何取值（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9826ed08f7e99"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L457)

<a id="rule-59376961d04e1"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L457)

<a id="rule-050c690c6403f"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L457)

<a id="rule-bfcf499c55ae6"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L387)

<a id="rule-c27b7735563e8"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L457)

<a id="rule-20d12509160f0"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L341)

<a id="rule-9cd229bde8cd0"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L340)

<a id="rule-eba992266d9dd"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L335)

<a id="rule-3e68c8c9edefd"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L340)

<a id="rule-f1ca69963ab02"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L341)

<a id="rule-fa937cbb7ba88"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L398)

<a id="rule-f9f9cc9921e8b"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L399)

<a id="rule-029b16f7ae49c"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L398)

<a id="rule-4b4656cc6f4ff"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L398)

<a id="rule-a5d3f20341197"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L300)

<a id="rule-fc59991e2a65d"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L299)

<a id="rule-21a9e37d50b58"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L300)

<a id="rule-9042711edb774"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L328)

<a id="rule-503b4da0a6c4a"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L327)

<a id="rule-63ea25481a8bf"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L328)

<a id="rule-52673bd8ba4c7"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L328)

<a id="rule-6794841bfa5d3"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L327)

<a id="rule-123b7605cd17f"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L327)

<a id="rule-a063935491561"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L328)

<a id="rule-7189462ed708d"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L327)

<a id="rule-5fca6a9815125"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L317)

<a id="rule-808de9b794ebe"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L356)

<a id="rule-f3e19ff0d6b5c"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L423)

<a id="rule-b25ef7be91422"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L499)

<a id="rule-10e5858330b45"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L433)

<a id="rule-cba917d52ade8"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L443)

<a id="rule-e7f2d86f3e10d"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L401)

<a id="rule-4548747f03a5d"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L429)

<a id="rule-d732dacc4c229"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L408)

<a id="rule-117e28de46398"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L319)

<a id="rule-93663cf5501fa"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L356)

<a id="rule-c58fd78c835db"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L335)

<a id="rule-2cc8679ffaf71"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L356)

<a id="rule-bb4973be8e73f"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L347)

<a id="rule-d259bc5828f86"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L356)

<a id="rule-33ba75a17db7d"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L578)

<a id="rule-e53d41470b23e"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L576)

<a id="rule-557026247d3e1"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L413)

<a id="rule-49b02a05ae263"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L426)

<a id="rule-a1fd5bde5a95f"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L418)

<a id="rule-4a2f250775e44"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L423)

<a id="rule-abcb1a61ab8ba"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L502)

<a id="rule-1b420a15b4147"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L499)

<a id="rule-ef12b6d03b35c"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L428)

<a id="rule-0dc19cecddd51"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L436)

<a id="rule-bf4b0950f2ae1"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L429)

<a id="rule-d97f59679e54f"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L428)

<a id="rule-dc7bfcf0aba89"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L446)

<a id="rule-0ad643d55da14"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L404)

<a id="rule-91fc848d48797"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L434)

<a id="rule-8f60774ddf8aa"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L408)

<a id="rule-84713672f6940"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L411)

<a id="rule-b8e9e3b09a6ff"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L407)

<a id="rule-65dc1f7570876"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L407)

<a id="rule-ffe40e3a7a997"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L410)

<a id="rule-dce22bc1c8d09"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L422)

<a id="rule-1873fa8d2d100"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L498)

<a id="rule-701069f52d1a5"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L432)

<a id="rule-07be72621e2be"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L442)

<a id="rule-6fa75279f0861"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L400)

<a id="rule-ad4b9335e0fed"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L412)

<a id="rule-920a2406488fe"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L425)

<a id="rule-68eaa4d257495"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L417)

<a id="rule-c5a8005069377"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L422)

<a id="rule-c4920d67d2f97"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L501)

<a id="rule-e36537efc74a1"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L498)

<a id="rule-7fd958538b24d"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L427)

<a id="rule-52e29ae0ff5da"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L435)

<a id="rule-266094df3348d"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L428)

<a id="rule-00647a2f73b91"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L427)

<a id="rule-2bee8adb52044"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L445)

<a id="rule-29c829a814f0b"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L403)

<a id="rule-e2eb821ff71aa"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L428)

<a id="rule-fa764526d7cad"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L577)

<a id="rule-91e3b1ff47b0a"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L575)

<a id="rule-a75ae19d1550c"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L433)

<a id="rule-54b64cded4dc6"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `cute::is_void_v<ElementC> ? 1 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L355)

<a id="rule-f4d17b8fb70d9"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `cute::is_void_v<ElementC> ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L355)

<a id="rule-cb39669d367af"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `cute::is_void_v<ElementC> ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L334)

<a id="rule-4fd5d111adb4f"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `cute::is_void_v<ElementC> ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L355)

<a id="rule-9d4e0dc5df6d2"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `cute::is_void_v<ElementC> ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L346)

<a id="rule-329438e4ad9dc"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `cute::is_void_v<ElementC> ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L355)

<a id="rule-3771912375e6c"></a> `::get_workspace_size`。数量 `NumTensors` 取 `cute::is_void_v<ElementC> ? 2 : 4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L316)

<a id="rule-efa37f5ae3a0d"></a> `::get_workspace_size`。数量 `NumTensors` 取 `cute::is_void_v<ElementC> ? 2 : 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L318)

<a id="rule-3d6367980d307"></a> `::init_barriers`。分支 `条件分支 (warp_idx == params.initializing_warp)`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L354)

<a id="rule-8d449570ab645"></a> `::init_barriers`。分支 `条件分支 (warp_idx == params.initializing_warp)`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L354)

<a id="rule-9aa5c27937992"></a> `::init_barriers`。分支 `条件分支 (warp_idx == params.initializing_warp)`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L354)

<a id="rule-224a87dd880af"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L479)

<a id="rule-76edeb37136d0"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L366)

<a id="rule-c8dd6131a55a4"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L420)

<a id="rule-0ec9651e4570e"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L320)

<a id="rule-026d560c7ce5b"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L349)

<a id="rule-6045fdd8f43ae"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L348)

<a id="rule-9f76241eef19d"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L402)

<a id="rule-ddbaeff06f523"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L479)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
