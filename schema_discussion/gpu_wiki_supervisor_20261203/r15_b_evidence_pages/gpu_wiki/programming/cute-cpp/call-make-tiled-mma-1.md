# make_tiled_mma · 调用时的参数与作用域（1）

用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-092310b3855667"></a> atom为 `MMA_ATOM{}`。 [gemm_bf16xfp32.cu 第 452 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L452)

<a id="args-f5f2c447c67bdc"></a> atom为 `MMA_Atom{}`，线程布局为 `make_layout(Shape<Int<NWarpPerBlock>, _1, _1>{}, GenColMajor{})`。 [hgemv_cute.cu 第 30 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L30)

<a id="args-8e6be6144a9ea1"></a> atom为 `SM90_64x128x16_F32BF16BF16_SS<GMMA::Major::K`，线程布局为 `GMMA::Major::K>{}`，排列为 `warpgroup_layout`。 [stem_oam_gemm_dim128.cu 第 85 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L85)

<a id="args-0bdf36a4fbff8d"></a> atom为 `mma_atom{}`，线程布局为 `MMA_EU_RepeatT{}`，排列为 `MMA_P_T{}`。 [hgemm_mma_stage_tn_cute.cu 第 271 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L271)

<a id="args-7e12e315901a6a"></a> atom为 `mma_atom{}`，线程布局为 `MmaThrLayout{}`，排列为 `MmaPermutation{}`。 [naive_ws_hgemm_sm8x.cu 第 46 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L46)

<a id="args-d0ee6612ecd288"></a> atom为 `qk_mma_atom`。 [smallm_bf16_dim128_static.cu 第 113 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L113)

<a id="args-6fd8084a239c18"></a> atom为 `sv_mma_atom`。 [smallm_bf16_dim128_static.cu 第 114 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L114)

<a id="args-1165ac7318e87b"></a> `Alpha`：atom为 `SM100_MMA_F16BF16_2x1SM_SS<TypeA`，线程布局为 `TypeB`，排列为 `TypeC`，`256`，`256`，`UMMA::Major::K`，`UMMA::Major::K>{}`。 [04_mma_tma_2sm_sm100.cu 第 450 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/04_mma_tma_2sm_sm100.cu#L450)

<a id="args-99c4507cd3e76f"></a> `Alpha`：atom为 `SM100_MMA_F16BF16_SS<TypeA`，线程布局为 `TypeB`，排列为 `TypeC`，`128`，`256`，`UMMA::Major::K`，`UMMA::Major::K>{}`。 [01_mma_sm100.cu 第 371 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L371)

<a id="args-2faace21330ed1"></a> `Alpha`：atom为 `SM80_16x8x16_F16F16F16F16_TN{}`，线程布局为 `Layout<Shape<_2`，排列为 `_2>>{}`，`Tile<_32`，`_32`，`_16>{}`。 [sgemm_sm80.cu 第 375 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L375)

<a id="args-c3c8df2a958a62"></a> `Alpha`：atom为 `SM90_64x64x16_F16F16F16_SS<GMMA::Major::K`，线程布局为 `GMMA::Major::K>{}`。 [wgmma_sm90.cu 第 424 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L424)

<a id="args-12a6309f007b4d"></a> `Alpha`：atom为 `SM90_64x64x16_F16F16F16_SS<GMMA::Major::MN`，线程布局为 `GMMA::Major::MN>{}`。 [wgmma_sm90.cu 第 332 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L332)

<a id="args-51a58e7dda159c"></a> `Alpha`：atom为 `UniversalFMA<TC`，线程布局为 `TA`，排列为 `TB>{}`，`Layout<Shape<_16`，`_16`，`_1>>{}`。 [sgemm_2.cu 第 297 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L297)

<a id="args-695fe99731957a"></a> `AttentionKVCachePrefillConfig`：atom为 `TiledMmaPVAtom{}`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 145 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L145)

<a id="args-4397c677dd9232"></a> `AttentionKVCachePrefillConfig`：atom为 `TiledMmaQKAtom{}`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 144 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L144)

<a id="args-2827bbb578e582"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：atom为 `TiledMmaPVAtom{}`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 284 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L284)

<a id="args-f50c342c773d9a"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：atom为 `TiledMmaQKAtom{}`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 283 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L283)

<a id="args-9addc2ecf1b515"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：atom为 `TiledMmaPVAtom{}`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 208 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L208)

<a id="args-63e46fe37f559d"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：atom为 `TiledMmaQKAtom{}`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 207 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L207)

<a id="args-460da9c5b08136"></a> `AttentionKernelTraits`：atom为 `cute::GMMA::rs_op_selector<DTypeKV`，线程布局为 `DTypeKV`，排列为 `/*ElementAccum=*/float`，`TileShape_PDV`，`GMMA::Major::K`，`GMMA::Major::MN>()`，`AtomLayoutQKD{}`。 [kernel_traits.cuh 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L77)

<a id="args-f95460ec0ee2a4"></a> `AttentionKernelTraits`：atom为 `cute::GMMA::ss_op_selector<DTypeQ`，线程布局为 `DTypeKV`，排列为 `DTypeQKAccum`，`TileShape_QKD>()`，`AtomLayoutQKD{}`。 [kernel_traits.cuh 第 75 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L75)

<a id="args-86fe94e8bc6a23"></a> `AttentionPrefillConfig`：atom为 `TiledMmaPVAtom{}`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 86 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L86)

<a id="args-2e0b115d89e82e"></a> `AttentionPrefillConfig`：atom为 `TiledMmaQKAtom{}`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 85 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L85)

<a id="args-558774d39e92a8"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_F16BF16_2x1SM_SS_SCALED<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`Scale>{}`。 [sm100_common.inl 第 592 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L592)

<a id="args-7b31aa4b2160c4"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_F16BF16_2x1SM_TS_SCALED<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`Scale>{}`。 [sm100_common.inl 第 588 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L588)

<a id="args-e19b5048b45541"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_F16BF16_SS_SCALED<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`Scale>{}`。 [sm100_common.inl 第 606 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L606)

<a id="args-a0c5139fbd2c74"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_F16BF16_TS_SCALED<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`Scale>{}`。 [sm100_common.inl 第 602 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L602)

<a id="args-e9444b6e973437"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_MXF4NVF4_2x1SM_SS_SPARSE<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`SfVectorSize`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 918 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L918)

<a id="args-1a3b8eb9be709a"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_MXF4NVF4_SS_SPARSE<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`SfVectorSize`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 859 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L859)

<a id="args-5b4c412f561d1a"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_MXF4_2x1SM_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`SfVectorSize`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 922 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L922)

<a id="args-60acb2b2113a47"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_MXF4_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`SfVectorSize`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 863 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L863)

<a id="args-af15b4adc8ed3c"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_MXF8F6F4_2x1SM_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 911 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L911)

<a id="args-2bf10326dfea0f"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_MXF8F6F4_2x1SM_SS_SPARSE<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 907 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L907)

<a id="args-03d54cc277cc0a"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_MXF8F6F4_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 852 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L852)

<a id="args-3e8a2e14a9e8c0"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_MXF8F6F4_SS_SPARSE<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 848 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L848)

<a id="args-815c8ffc56b230"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_TF32_2x1SM_TS_INTERLEAVED_CF32CTF32CTF32CF32_TN<M`，线程布局为 `N`，排列为 `cute::UMMA::Major::K`，`cute::UMMA::Major::K>{}`。 [sm100_common.inl 第 673 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L673)

<a id="args-ea03a4aa5bbf6f"></a> `BuilderScheduleTag`：atom为 `cute::SM100_MMA_TF32_TS_INTERLEAVED_CF32CTF32CTF32CF32_TN<M`，线程布局为 `N`，排列为 `cute::UMMA::Major::K`，`cute::UMMA::Major::K>{}`。 [sm100_common.inl 第 682 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L682)

<a id="args-154a68bb607f2a"></a> `CheckpointingSsuStorage`：atom为 `MMA_Atom<MMA_Traits<MMA_prop::AtomK16>>{}`，线程布局为 `Layout<Shape<_1`，排列为 `_4>>{}`。 [kernel_checkpointing_ssu.cuh 第 514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L514)

<a id="args-e5d085a0588670"></a> `CheckpointingSsuStorage`：atom为 `MMA_Atom<MMA_Traits<MmaAtomOld>>{}`，线程布局为 `Layout<Shape<_1`，排列为 `_4>>{}`。 [kernel_checkpointing_ssu.cuh 第 713 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L713)

<a id="args-c62c849c4cb3ee"></a> `CheckpointingSsuStorage`：atom为 `MMA_Atom<MMA_Traits<MmaAtomType>>{}`，线程布局为 `Layout<Shape<_1`，排列为 `_4>>{}`。 [kernel_checkpointing_ssu.cuh 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L302)

<a id="args-425befec940ab7"></a> `CheckpointingSsuStorage8bit`：atom为 `MMA_Atom<MMA_Traits<MMA_prop::AtomK16>>{}`，线程布局为 `Layout<Shape<_1`，排列为 `_4>>{}`。 [kernel_checkpointing_ssu_8bit.cuh 第 1064 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1064)

<a id="args-5c2d157b9d3ba6"></a> `CheckpointingSsuStorage8bit`：atom为 `MMA_Atom<MMA_Traits<MMA_prop::AtomK16>>{}`，线程布局为 `Layout<Shape<_4`，排列为 `_1>>{}`。 [kernel_checkpointing_ssu_8bit.cuh 第 298 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L298)

<a id="args-ddf9072328550f"></a> `CheckpointingSsuStorage8bit`：atom为 `MMA_Atom<MMA_Traits<MmaAtomOld>>{}`，线程布局为 `Layout<Shape<_1`，排列为 `_4>>{}`。 [kernel_checkpointing_ssu_8bit.cuh 第 1074 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1074)

<a id="args-a1ebaad6931809"></a> `CheckpointingSsuStorage8bit`：atom为 `MMA_Atom<MMA_Traits<MmaAtomReplayType>>{}`，线程布局为 `Layout<Shape<_4`，排列为 `_1>>{}`。 [kernel_checkpointing_ssu_8bit.cuh 第 291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L291)

<a id="args-f14cae77559d94"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F16BF16_2x1SM_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAMmaccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L389)

<a id="args-f6cbc04b1ba005"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F16BF16_2x1SM_SS_SPARSE<ElementAMmaRaw`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_sparse_umma_builder.inl 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L194)

<a id="args-7d5357fb979e2e"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F16BF16_2x1SM_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 551 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L551)

<a id="args-c2dc1c325ecaf5"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F16BF16_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAMmaccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 323 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L323)

<a id="args-5e2e331ab7337d"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F16BF16_SS_SPARSE<ElementAMmaRaw`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_sparse_umma_builder.inl 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L142)

<a id="args-3c5dd44bcb4eda"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F16BF16_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 508 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L508)

<a id="args-9d26ce3863d7a4"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F8F6F4_2x1SM_SS< ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAMmaccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 407 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L407)

<a id="args-9c7c549c3461a3"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F8F6F4_2x1SM_SS_SPARSE<ElementAMmaRaw`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_sparse_umma_builder.inl 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L210)

<a id="args-dd24bd97bad648"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F8F6F4_SS< ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAMmaccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 341 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L341)

<a id="args-4e7f74e5a08fc0"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_F8F6F4_SS_SPARSE<ElementAMmaRaw`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_sparse_umma_builder.inl 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L158)

<a id="args-68c955ebd327b3"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_S8_2x1SM_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAMmaccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 394 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L394)

<a id="args-70e21c6143e066"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_S8_2x1SM_SS_SPARSE<ElementAMmaRaw`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_sparse_umma_builder.inl 第 199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L199)

<a id="args-4effed3d1cdabf"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_S8_2x1SM_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 556 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L556)

<a id="args-6e8bec5aad47c9"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_S8_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAMmaccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L328)

<a id="args-b89d5d25e70f54"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_S8_SS_SPARSE<ElementAMmaRaw`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_sparse_umma_builder.inl 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L147)

<a id="args-ef3c4387d1b14a"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_S8_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 513 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L513)

<a id="args-3780ee6d0ccdb6"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_TF32_2x1SM_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAMmaccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 383 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L383)

<a id="args-7a0c6c7a3712a9"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_TF32_2x1SM_SS_SPARSE<ElementAMmaRaw`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_sparse_umma_builder.inl 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L188)

<a id="args-f554c0a68ddad5"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_TF32_2x1SM_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 545 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L545)

<a id="args-abbe11ff7663f0"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_TF32_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAMmaccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 317 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L317)

<a id="args-2bb726dfe33ac2"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_TF32_SS_SPARSE<ElementAMmaRaw`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_sparse_umma_builder.inl 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L136)

[返回make_tiled_mma 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
