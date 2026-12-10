# SM100 · 内核配置如何取值（24）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c228f93d02d2b"></a> `CollectiveMma`。寄存器项 `GenericRegisterRequirement` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L189)

<a id="rule-83536217af7ef"></a> `CollectiveMma`。寄存器项 `GenericRegisterRequirement` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L188)

<a id="rule-bfe92b5879493"></a> `CollectiveMma`。寄存器项 `GenericRegisterRequirement` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L196)

<a id="rule-ba925c4686958"></a> `CollectiveMma`。寄存器项 `GenericRegisterRequirement` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L199)

<a id="rule-e2dcc4f3881a7"></a> `CollectiveMma`。寄存器项 `GenericRegisterRequirement` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L192)

<a id="rule-1de5770134818"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `184`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L186)

<a id="rule-8275c298ab923"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `184`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L194)

<a id="rule-cd7dc8b1ede1e"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `184`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L197)

<a id="rule-d0e9ed77386a9"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `184`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L190)

<a id="rule-761fbe50ce468"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `184`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L189)

<a id="rule-81e504a999cf2"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `184`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L197)

<a id="rule-0e23d0de19a3d"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `184`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L200)

<a id="rule-b0703debff946"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `184`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L193)

<a id="rule-69bcb355e9290"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `200`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L178)

<a id="rule-4fe6f9df5dd45"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `200`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L189)

<a id="rule-59e9dc95bac49"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L181)

<a id="rule-217873eba85ee"></a> `CollectiveMma`。寄存器项 `TransformRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L192)

<a id="rule-79c5482575c56"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFA` 取 `GmemTiledCopySFA::AtomNumVal::value * sizeof(typename GmemTiledCopySFA::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L192)

<a id="rule-effb4cf3c753c"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFA` 取 `GmemTiledCopySFA::AtomNumVal::value * sizeof(typename GmemTiledCopySFA::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L203)

<a id="rule-8095422f4ea49"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFA` 取 `GmemTiledCopySFA::AtomNumVal::value * sizeof(typename GmemTiledCopySFA::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L195)

<a id="rule-c17d3cec2b6c7"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFA` 取 `GmemTiledCopySFA::AtomNumVal::value * sizeof(typename GmemTiledCopySFA::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L192)

<a id="rule-cad10a7c8b406"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFA` 取 `GmemTiledCopySFA::AtomNumVal::value * sizeof(typename GmemTiledCopySFA::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L203)

<a id="rule-39116e884d204"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFA` 取 `GmemTiledCopySFA::AtomNumVal::value * sizeof(typename GmemTiledCopySFA::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L206)

<a id="rule-2ab27b4802eff"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFB` 取 `GmemTiledCopySFB::AtomNumVal::value * sizeof(typename GmemTiledCopySFB::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L193)

<a id="rule-3d5eefb76a04c"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFB` 取 `GmemTiledCopySFB::AtomNumVal::value * sizeof(typename GmemTiledCopySFB::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L204)

<a id="rule-a4f921e89a316"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFB` 取 `GmemTiledCopySFB::AtomNumVal::value * sizeof(typename GmemTiledCopySFB::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L196)

<a id="rule-e6d65b3f3655c"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFB` 取 `GmemTiledCopySFB::AtomNumVal::value * sizeof(typename GmemTiledCopySFB::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L193)

<a id="rule-c5d8c07f63179"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFB` 取 `GmemTiledCopySFB::AtomNumVal::value * sizeof(typename GmemTiledCopySFB::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L204)

<a id="rule-3493cebc6ad54"></a> `CollectiveMma`。对齐要求 `CopyAlignmentSFB` 取 `GmemTiledCopySFB::AtomNumVal::value * sizeof(typename GmemTiledCopySFB::ValType) / sizeof(ElementAccumulator)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L207)

<a id="rule-0b2d2a3d2fb32"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L364)

<a id="rule-72bd63c314f86"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L366)

<a id="rule-16675d5d9751d"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L367)

<a id="rule-8c45d57bea304"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L364)

<a id="rule-acc3c515ddf21"></a> `CollectiveMma`。线程布局 `NumMainloopSFProducerThreadEvents` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L216)

<a id="rule-8be4fe10a7fc0"></a> `CollectiveMma`。线程布局 `NumMainloopSFProducerThreadEvents` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L213)

<a id="rule-385a6a35ed8f0"></a> `CollectiveMma`。线程布局 `NumMainloopSFProducerThreadEvents` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L219)

<a id="rule-55581cc51ab18"></a> `CollectiveMma`。线程布局 `NumMainloopSFProducerThreadEvents` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L216)

<a id="rule-ec41cc5880f55"></a> `CollectiveMma`。线程布局 `NumMainloopSFProducerThreadEvents` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L213)

<a id="rule-851312e0d18cd"></a> `CollectiveMma`。线程布局 `NumMainloopSFProducerThreadEvents` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L216)

<a id="rule-995c481bc818a"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L182)

<a id="rule-95dea452635fd"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L190)

<a id="rule-e82a5492df11c"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L174)

<a id="rule-5a3656cd6782d"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L193)

<a id="rule-9484de7eec127"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L186)

<a id="rule-e974d077b6cf6"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L185)

<a id="rule-a97976bb4a363"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L294)

<a id="rule-aca1f9f1fe80c"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L182)

<a id="rule-0955dfb6a56a2"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L185)

<a id="rule-c0c27f8e7d98c"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L183)

<a id="rule-2aeee64f96ddb"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L182)

<a id="rule-6c4385b06660c"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L193)

<a id="rule-c399644559bfe"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L177)

<a id="rule-a4934057ccc4f"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L196)

<a id="rule-f27b316addbb6"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L193)

<a id="rule-4cec9d4be82e4"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L193)

<a id="rule-1b336bae6fcf3"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L194)

<a id="rule-afed6d47bf47c"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L189)

<a id="rule-55ed13d84cc06"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L188)

<a id="rule-8b1f31fc3ca93"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L296)

<a id="rule-12967015b7d98"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L297)

<a id="rule-1f141e048a075"></a> `CollectiveMma`。线程数 `NumAccumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L294)

<a id="rule-0e5f4e98406f0"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L209)

<a id="rule-466c849ef8517"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="rule-309986b93d8f2"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L209)

<a id="rule-7b7a787970f8b"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L209)

<a id="rule-2f346159351b4"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L212)

<a id="rule-1fbf52c530bbd"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L210)

<a id="rule-495069f128311"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L167)

<a id="rule-cf00863be648a"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="rule-ecfe71ee90078"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="rule-2e3fd95bc95f2"></a> `CollectiveMma`。线程数 `NumLoadThreadsCpAsync` 取 `size(GmemTiledCopyB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="rule-2ad5f24c84bd6"></a> `CollectiveMma`。线程数 `NumLoadThreads` 取 `size(GmemTiledCopyA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L157)

<a id="rule-3b09a01859293"></a> `CollectiveMma`。线程数 `NumLoadThreads` 取 `size(GmemTiledCopyA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L160)

<a id="rule-f6621a6e7dedb"></a> `CollectiveMma`。线程数 `NumLoadThreads` 取 `size(GmemTiledCopyA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L157)

<a id="rule-d4eb365697736"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L181)

<a id="rule-5ac6e7fd65317"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L189)

<a id="rule-2cc6a64da1f2c"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L173)

<a id="rule-13c2de8c6735a"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L192)

<a id="rule-0b2d0d6b6004e"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L185)

<a id="rule-cefc83611e98f"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L184)

<a id="rule-96e3253a1a29d"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L293)

<a id="rule-a67cbb2c39b20"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L181)

<a id="rule-4620b978bff41"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L184)

<a id="rule-a928ddf341f15"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L182)

<a id="rule-b317e7be79cf1"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L181)

<a id="rule-a69bdf312ca6a"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L192)

<a id="rule-256deb1ce4b42"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L176)

<a id="rule-a778992d90f38"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L195)

<a id="rule-60df30d165cee"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L192)

<a id="rule-576ba4ed7296c"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L192)

<a id="rule-2f30a1ddc91be"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L193)

<a id="rule-f1e9284cc9d9c"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L188)

<a id="rule-fb9af834864fd"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L187)

<a id="rule-2b9e6ecd16bfb"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L295)

<a id="rule-567e2f9c512f0"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L296)

<a id="rule-d0c04688ac135"></a> `CollectiveMma`。线程数 `NumTransformationThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L293)

<a id="rule-1cb4e0d7ddcac"></a> `CollectiveMma`。缩放项 `K_BLOCK_MMAS_PER_SCALE_K` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L162)

<a id="rule-2915eef3d57e0"></a> `CollectiveMma`。缩放项 `K_BLOCK_MMAS_PER_SCALE_K` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L142)

<a id="rule-4ad05a5e2efc7"></a> `CollectiveMma`。缩放项 `K_BLOCK_MMAS_PER_SCALE_K` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L165)

<a id="rule-d2dc2ad37e5a1"></a> `CollectiveMma`。缩放项 `K_BLOCK_MMAS_PER_SCALE_K` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L162)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
