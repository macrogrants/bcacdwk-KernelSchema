# BLACKWELL · 类型如何绑定到实现

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-fb687eaa0cef6c"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L239)

<a id="body-60b08fee2ab260"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L239)

<a id="body-16350b556daf5c"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L239)

<a id="body-4e4ead9ce5f32b"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L182)

<a id="body-d28df199cbd984"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L182)

<a id="body-74d93be81d96a9"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L222)

<a id="body-2d2476e99aa8bd"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L222)

<a id="body-818caf24194cce"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementB`, `LayoutB`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L240)

<a id="body-bd569848cb9124"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementB`, `LayoutB`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L240)

<a id="body-dad69803b5a76a"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementB`, `LayoutB`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L240)

<a id="body-c7d1487d384031"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L183)

<a id="body-f91c2b404f4bcb"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L183)

<a id="body-ae3e326d7308f5"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L223)

<a id="body-e6883738a11bce"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L223)

<a id="body-476d999136cb07"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementC`, `LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L241)

<a id="body-66490ea68fba5a"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementC`, `LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L241)

<a id="body-588dda281cf5d2"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementC`, `LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L241)

<a id="body-043e20e583024d"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L184)

<a id="body-41bf139e019e2e"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L184)

<a id="body-7f694189858750"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L225)

<a id="body-cff3dddf373424"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L225)

<a id="body-8efcde8af3c9c5"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementD`, `LayoutD`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L242)

<a id="body-5eb26330deea92"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementD`, `LayoutD`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L242)

<a id="body-68add2d6d0c3dd"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementD`, `LayoutD`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L242)

<a id="body-446718768abfd7"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L185)

<a id="body-2e5f8ef921e507"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L226)

<a id="body-eb63e12ce53893"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L185)

<a id="body-a49fc0ec7f0a9e"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L226)

<a id="body-83f0db8d0425e3"></a> `HostTensorSFA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementAccumulator`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L186)

<a id="body-4d65c6aafe2e18"></a> `HostTensorSFA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementAccumulator`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L186)

<a id="body-3ccddbf57e41c0"></a> `HostTensorSFB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementAccumulator`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L187)

<a id="body-685ff2f199d6b2"></a> `HostTensorSFB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementAccumulator`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L187)

<a id="body-ac00b13c41bff5"></a> `HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::CollectiveMainloop::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L224)

<a id="body-d487b3427fb8f7"></a> `HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::CollectiveMainloop::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L224)

<a id="body-5b3fc846bfc86c"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L73)

<a id="body-37adc0c1af120e"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L73)

<a id="body-72ede093475fe4"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L73)

<a id="body-c169fe5cf7d92b"></a> `BwdRunner`。`ProblemShape` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `kIsVarlen`, `cute::tuple<VariableLength, VariableLength, int, int, cute::tuple<cute::tuple<int, int>, int>>`, `cute::tuple<int, int, int, int, cute::tuple<cute::tuple<int, int>, int>>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L413)

<a id="body-b1ad32c744affa"></a> `BwdRunner`。`ProblemShape` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `kIsVarlen`, `cute::tuple<VariableLength, VariableLength, int, int, cute::tuple<cute::tuple<int, int>, int>>`, `cute::tuple<int, int, int, int, cute::tuple<cute::tuple<int, int>, int>>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L413)

<a id="body-26e59432f114e5"></a> `FwdRunner`。`Mainloop` 通过 `Sm100FmhaFwdMainloopTmaWarpspecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShape`, `StrideQ`, `StrideK`, `StrideV`, `ActiveMask`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L355)

<a id="body-4f6494d4891459"></a> `FwdRunner`。`Mainloop` 通过 `Sm100FmhaFwdMainloopTmaWarpspecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShape`, `StrideQ`, `StrideK`, `StrideV`, `ActiveMask`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L436)

<a id="body-df9b6079d8faec"></a> `FwdRunner`。`Mainloop` 通过 `Sm100FmhaFwdMainloopTmaWarpspecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShape`, `StrideQ`, `StrideK`, `StrideV`, `ActiveMask`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L436)

<a id="body-2a74d5f26ff543"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L242)

<a id="body-e1f3aad2ba9056"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L242)

<a id="body-ee20c47493676b"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L228)

<a id="body-37a9145f150633"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L242)

<a id="body-4adf373aa4515b"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L242)

<a id="body-77107564c31c2a"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L228)

<a id="body-26fe77cc776bd4"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L242)

<a id="body-bacbef2f477b2d"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L243)

<a id="body-c5a6c9301c22a6"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L243)

<a id="body-e8eb18bda160d2"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L229)

<a id="body-77cedaae24b826"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L243)

<a id="body-7beabc4afdd753"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L243)

<a id="body-3fd6e66ebe679f"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L229)

<a id="body-0e62f27f162b6e"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L243)

<a id="body-efad0e27a9bbe9"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L245)

<a id="body-5c0ba0c7238896"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L245)

<a id="body-94ad688c14cf9d"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L231)

<a id="body-25e4230e336274"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L245)

<a id="body-98d0b931bcf018"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L245)

<a id="body-aa78b7e8efdee4"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L231)

<a id="body-b04fb3ffd79ffe"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L245)

<a id="body-6802310cb5f5a2"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L246)

<a id="body-ac4b41998c1d15"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L246)

<a id="body-3c16c2e6e09976"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L232)

<a id="body-d1856bcd421507"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L246)

<a id="body-8df52e9dc503a1"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L246)

<a id="body-8a30fc3e52303b"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L232)

<a id="body-a142596691e04f"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L246)

<a id="body-3764ac4075bab1"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L244)

<a id="body-a286c781c71296"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L244)

<a id="body-c265dfac102db0"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L230)

<a id="body-818cf8752ae944"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L244)

<a id="body-d6536d22938db3"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L244)

<a id="body-5fb6eff640fb1f"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L230)

<a id="body-d1f0a362068d58"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L244)

<a id="body-22450067838971"></a> `MlaFwdRunner`。`Mainloop` 通过 `Sm100MlaFwdMainloopTmaWarpspecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShape`, `StrideQ`, `StrideK`, `StrideV`, `ActiveMask`, `Shape<_2, _1, _1>`, `OrderLoadEpilogue`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L413)

<a id="body-ef8330e7246b29"></a> `MlaFwdRunner`。`Mainloop` 通过 `Sm100MlaFwdMainloopTmaWarpspecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShape`, `StrideQ`, `StrideK`, `StrideV`, `ActiveMask`, `Shape<_2, _1, _1>`, `OrderLoadEpilogue`。 [具体调用点](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L404)

<a id="body-53d20467e6e4c2"></a> `MlaFwdRunner`。`Mainloop` 通过 `Sm100MlaFwdMainloopTmaWarpspecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShape`, `StrideQ`, `StrideK`, `StrideV`, `ActiveMask`, `Shape<_2, _1, _1>`, `OrderLoadEpilogue`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L413)

<a id="body-b4216ec71737f5"></a> `Result`。`DistGemmArguments` 在编译时由 `DistGemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L482)

<a id="body-d04637c03a710c"></a> `Result`。`DistGemmArguments` 在编译时由 `DistGemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L484)

<a id="body-57ab449733379a"></a> `Result`。`DistGemmArguments` 在编译时由 `DistGemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L484)

<a id="body-c2c059b108f4c3"></a> `Result`。`GemmArguments` 在编译时由 `Gemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L466)

<a id="body-317f1f6397308c"></a> `Result`。`GemmArguments` 在编译时由 `Gemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L465)

<a id="body-49f9cd654e976d"></a> `Result`。`GemmArguments` 在编译时由 `Gemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L465)

[返回BLACKWELL 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
