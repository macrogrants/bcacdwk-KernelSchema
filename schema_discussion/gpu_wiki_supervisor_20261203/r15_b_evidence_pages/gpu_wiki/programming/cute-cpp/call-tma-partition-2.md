# tma_partition · 调用时的参数与作用域（2）

按 TMA atom 及参与 CTA 取得 shared/global 两侧对应分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-99f16595dabd48"></a> `TensorMaps`：TMA 或 CTA 坐标为 `*observed_tma_load_sfb_`，CTA 布局或分片为 `get<1>(cta_coord_sfb_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_sfb_vmnk))`，`group_modes<0`，`3>(sSFB)`，`group_modes<0`，`3>(tCgSFB_nkl)`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 795 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L795)

<a id="args-fb9f535256c35d"></a> `TensorStorage`：TMA 或 CTA 坐标为 `params.tma_load_b`，CTA 布局或分片为 `group_modes<0`，其余操作数为 `3>(sB)`，`group_modes<0`，`3>(tCgB_mk)`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 498 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L498)

<a id="args-86a53159e91211"></a> `TensorStorage`：TMA 或 CTA 坐标为 `params.tma_load_c`，CTA 布局或分片为 `group_modes<0`，其余操作数为 `3>(sC)`，`group_modes<0`，`3>(tCgC_mk)`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 494 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L494)

<a id="args-d74b74969ab964"></a> `TensorStorage`：TMA 或 CTA 坐标为 `params.tma_load_x`，CTA 布局或分片为 `group_modes<0`，其余操作数为 `3>(sX)`，`group_modes<0`，`3>(tCgX_mk)`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 374 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L374)

<a id="args-3a569f82a76747"></a> `TensorStorage`：TMA 或 CTA 坐标为 `params.tma_load_z`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sZ)`，`group_modes<0`，`2>(gZ)`。 [sm90_ssd_epilogue.hpp 第 305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L305)

<a id="args-07601f2ba88a42"></a> `TensorStorage`：TMA 或 CTA 坐标为 `params.tma_store_p`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sP_epi)`，`group_modes<0`，`2>(gP_epi)`。 [sm90_ssd_epilogue.hpp 第 767 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L767)

<a id="args-86ec82a0dcd833"></a> `TensorStorage`：TMA 或 CTA 坐标为 `params.tma_store_y`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sY_epi)`，`group_modes<0`，`2>(gY_epi)`。 [sm90_ssd_epilogue.hpp 第 584 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L584)

<a id="args-8de7cc6299955a"></a> `TiledBMM1`：TMA 或 CTA 坐标为 `*tma_atom_Q`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(tCsQ)`，`group_modes<0`，`3>(tCgQ)`。 [tgv_gqa.cuh 第 542 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L542)

<a id="args-bfc3ba935d2f6a"></a> `TiledBMM2`：TMA 或 CTA 坐标为 `*tma_atom_K`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(tCsK)`，`group_modes<0`，`3>(tCgK)`。 [tgv_gqa.cuh 第 649 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L649)

<a id="args-ef2166765dbcfc"></a> `TiledBMM2`：TMA 或 CTA 坐标为 `*tma_atom_V`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(tCsV)`，`group_modes<0`，`3>(tCgV)`。 [tgv_gqa.cuh 第 681 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L681)

<a id="args-20a922eb393d03"></a> `TmaAtomV`：TMA 或 CTA 坐标为 `*tma_atom_K`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sK_paged)`，`group_modes<0`，`2>(gK)`。 [tgv_gqa_paged.cuh 第 254 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L254)

<a id="args-c1edb2f34a2a97"></a> `TmaAtomV`：TMA 或 CTA 坐标为 `*tma_atom_V`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sV_paged)`，`group_modes<0`，`2>(gV)`。 [tgv_gqa_paged.cuh 第 279 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L279)

[返回tma_partition 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
