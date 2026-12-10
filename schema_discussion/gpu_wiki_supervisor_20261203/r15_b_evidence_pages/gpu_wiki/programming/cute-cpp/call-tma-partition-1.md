# tma_partition · 调用时的参数与作用域（1）

按 TMA atom 及参与 CTA 取得 shared/global 两侧对应分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e86780c6c2bd2b"></a> `Alpha`：TMA 或 CTA 坐标为 `tma_a`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sA)`，`group_modes<0`，`2>(gA)`。 [wgmma_tma_sm90.cu 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L128)

<a id="args-7f359db264a9ed"></a> `Alpha`：TMA 或 CTA 坐标为 `tma_atom_A`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(tCsA)`，`group_modes<0`，`3>(tCgA)`。 [02_mma_tma_sm100.cu 第 266 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/02_mma_tma_sm100.cu#L266)

<a id="args-ec2f4ef5de97a9"></a> `Alpha`：TMA 或 CTA 坐标为 `tma_atom_A`，CTA 布局或分片为 `get<2>(cta_in_cluster_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cluster_layout_vmnk))`，`group_modes<0`，`3>(tCsA)`，`group_modes<0`，`3>(tCgA)`。 [04_mma_tma_2sm_sm100.cu 第 283 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/04_mma_tma_2sm_sm100.cu#L283)

<a id="args-24f33399e94518"></a> `Alpha`：TMA 或 CTA 坐标为 `tma_atom_B`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(tCsB)`，`group_modes<0`，`3>(tCgB)`。 [02_mma_tma_sm100.cu 第 270 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/02_mma_tma_sm100.cu#L270)

<a id="args-65adb11642aff6"></a> `Alpha`：TMA 或 CTA 坐标为 `tma_atom_B`，CTA 布局或分片为 `get<1>(cta_in_cluster_coord_vmnk)`，其余操作数为 `make_layout(size<1>(cluster_layout_vmnk))`，`group_modes<0`，`3>(tCsB)`，`group_modes<0`，`3>(tCgB)`。 [04_mma_tma_2sm_sm100.cu 第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/04_mma_tma_2sm_sm100.cu#L289)

<a id="args-60a2d2fd335583"></a> `Alpha`：TMA 或 CTA 坐标为 `tma_atom_C`，CTA 布局或分片为 `sC_epi`，其余操作数为 `gC_epi`。 [05_mma_tma_epi_sm100.cu 第 405 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L405)

<a id="args-a2cc329088fc5a"></a> `Alpha`：TMA 或 CTA 坐标为 `tma_atom_D`，CTA 布局或分片为 `sD_epi`，其余操作数为 `gD_epi`。 [05_mma_tma_epi_sm100.cu 第 406 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L406)

<a id="args-84c14bde7e54b9"></a> `Alpha`：TMA 或 CTA 坐标为 `tma_b`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sB)`，`group_modes<0`，`2>(gB)`。 [wgmma_tma_sm90.cu 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L131)

<a id="args-d384f7892cdc04"></a> `CopyAtom`：TMA 或 CTA 坐标为 `tma`，CTA 布局或分片为 `cta_rank_in_cluster`，其余操作数为 `make_layout(cluster_size)`，`sA_x`，`gA`。 [tma_mcast_load_testbed.hpp 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L104)

<a id="args-26658ea6b0aa25"></a> `GEngine`：TMA 或 CTA 坐标为 `Copy_Atom<Args...>      const& copy_atom`，CTA 布局或分片为 `CtaCoord                const& cta_coord`，其余操作数为 `Layout<TShape`，`TStride>  const& cta_layout`，`Tensor<SEngine`，`SLayout> const& stensor`，`Tensor<GEngine`，`GLayout> const& gtensor`。 [copy_traits_sm90_tma.hpp 第 1403 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L1403)

<a id="args-97489892002d44"></a> `GEngine`：TMA 或 CTA 坐标为 `Copy_Atom<Args...>      const& copy_atom`，CTA 布局或分片为 `Tensor<SEngine`，其余操作数为 `SLayout> const& stensor`，`Tensor<GEngine`，`GLayout> const& gtensor`。 [copy_traits_sm90_tma.hpp 第 1460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1460)

<a id="args-ff7085ebb338ff"></a> `GEngine`：TMA 或 CTA 坐标为 `copy_atom`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1`，`_0>{}`，`stensor`，`gtensor`。 [copy_traits_sm90_tma.hpp 第 1464 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1464)

<a id="args-7da18f0238434c"></a> `Gather`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_c_latent`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sKC)`，`group_modes<0`，`3>(tSgCL)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1226)

<a id="args-c57cf58907259c"></a> `Gather`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_c_latent_transpose`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sVC)`，`group_modes<0`，`3>(tOgCLT)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1234)

<a id="args-0c93a20332bdf9"></a> `Gather`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_k_rope`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sKC)`，`group_modes<0`，`3>(tSgKR)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1230)

<a id="args-ae27443d61a84a"></a> `Gather`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_q_latent`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sQ)`，`group_modes<0`，`3>(tSgQL)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1218)

<a id="args-8b969a1b9d24b8"></a> `Gather`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_q_rope`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sQ)`，`group_modes<0`，`3>(tSgQR)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1222)

<a id="args-fba97406ea03e5"></a> `KTileIterator`：TMA 或 CTA 坐标为 `*observed_tma_load_a_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sA)`，`group_modes<0`，`3>(tCgA_mk)`。 [sm100_implicit_gemm_umma_warpspecialized.hpp 第 803 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L803)

<a id="args-5c8ce6297a528e"></a> `KTileIterator`：TMA 或 CTA 坐标为 `*observed_tma_load_a_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sA)`，`group_modes<0`，`3>(tCgA_mkl)`。 [sm100_mma_warpspecialized_emulated.hpp 第 556 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L556)

<a id="args-6b19e79a9c340a"></a> `KTileIterator`：TMA 或 CTA 坐标为 `*observed_tma_load_b_`，CTA 布局或分片为 `get<1>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_vmnk))`，`group_modes<0`，`3>(sB)`，`group_modes<0`，`3>(tCgB_nk)`。 [sm100_implicit_gemm_umma_warpspecialized.hpp 第 808 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L808)

<a id="args-965c435e78cd3b"></a> `KTileIterator`：TMA 或 CTA 坐标为 `*observed_tma_load_b_`，CTA 布局或分片为 `get<1>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_vmnk))`，`group_modes<0`，`3>(sB)`，`group_modes<0`，`3>(tCgB_nkl)`。 [sm100_mma_warpspecialized_emulated.hpp 第 561 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L561)

<a id="args-c8b88800a327cf"></a> `KTileIterator`：TMA 或 CTA 坐标为 `params.tma_load_scale`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sS)`，`group_modes<0`，`3>(tCgS_mkl)`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 940 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L940)

<a id="args-afca1ea2e238f4"></a> `KTileIterator`：TMA 或 CTA 坐标为 `params.tma_load_scale`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(tCsS)`，`group_modes<0`，`3>(tCgS_mkl)`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 938 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L938)

<a id="args-a64235816aae49"></a> `KTileIterator`：TMA 或 CTA 坐标为 `params.tma_load_zero`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sZ)`，`group_modes<0`，`3>(tCgZ_mkl)`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 959 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L959)

<a id="args-359d81c50b5a23"></a> `KTileIterator`：TMA 或 CTA 坐标为 `params.tma_load_zero`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(tCsZ)`，`group_modes<0`，`3>(tCgZ_mkl)`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 958 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L958)

<a id="args-c251cb210a0f8e"></a> `MainloopParams`：TMA 或 CTA 坐标为 `*observed_tma_load_a_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sA)`，`group_modes<0`，`3>(tCgA_mkl)`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 674 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L674)

<a id="args-e2ff83c770668b"></a> `MainloopParams`：TMA 或 CTA 坐标为 `*observed_tma_load_b_`，CTA 布局或分片为 `get<1>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_vmnk))`，`group_modes<0`，`3>(sB)`，`group_modes<0`，`3>(tCgB_nkl)`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 679 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L679)

<a id="args-b29a0ecd11c8a3"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_a_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sA)`，`group_modes<0`，`1>(tCgA_mkl)`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 643 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L643)

<a id="args-1b0c3c6243bdd8"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_a_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sA)`，`group_modes<0`，`3>(tCgA_mkl)`。 [sm100_mma_warpspecialized.hpp 第 530 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L530)

<a id="args-6ba1580a1071bd"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_a_imag_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sA_imag)`，`group_modes<0`，`3>(tCgA_imag_mkl)`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 585 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L585)

<a id="args-82472f94206204"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_a_real_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sA_real)`，`group_modes<0`，`3>(tCgA_real_mkl)`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 582 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L582)

<a id="args-f1f143edf2ebd5"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_b_`，CTA 布局或分片为 `get<1>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_vmnk))`，`group_modes<0`，`3>(sB)`，`group_modes<0`，`1>(tCgB_nkl)`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 648 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L648)

<a id="args-7e89f717ca9dd4"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_b_`，CTA 布局或分片为 `get<1>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_vmnk))`，`group_modes<0`，`3>(sB)`，`group_modes<0`，`3>(tCgB_nkl)`。 [sm100_mma_warpspecialized.hpp 第 535 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L535)

<a id="args-9c9bc9df27b4d9"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_b_imag_`，CTA 布局或分片为 `get<1>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_vmnk))`，`group_modes<0`，`3>(sB_imag)`，`group_modes<0`，`3>(tCgB_imag_nkl)`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 593 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L593)

<a id="args-29b320c1a5dd9c"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_b_real_`，CTA 布局或分片为 `get<1>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_vmnk))`，`group_modes<0`，`3>(sB_real)`，`group_modes<0`，`3>(tCgB_real_nkl)`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 590 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L590)

<a id="args-29c610acaf76b0"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_e_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sE)`，`group_modes<0`，`3>(tCgE_mkl)`。 [sm100_sparse_mma_warpspecialized.hpp 第 691 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L691)

<a id="args-7b2f2b63bd4cde"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_sfa_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sSFA)`，`group_modes<0`，`3>(tCgSFA_mkl)`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 781 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L781)

<a id="args-3c371db9c8f7cf"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_sfa_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(tCsSFA)`，`group_modes<0`，`3>(tCgSFA_mkl)`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 717 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L717)

<a id="args-246b438bd8c681"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_sfb_`，CTA 布局或分片为 `get<1>(cta_coord_sfb_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_sfb_vmnk))`，`group_modes<0`，`3>(sSFB)`，`group_modes<0`，`3>(tCgSFB_nkl)`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 786 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L786)

<a id="args-8d2d944478e923"></a> `Params`：TMA 或 CTA 坐标为 `*observed_tma_load_sfb_`，CTA 布局或分片为 `get<1>(cta_coord_sfb_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_sfb_vmnk))`，`group_modes<0`，`3>(tCsSFB)`，`group_modes<0`，`3>(tCgSFB_nkl)`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 722 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L722)

<a id="args-787ce742362c7f"></a> `Params`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_K`，CTA 布局或分片为 `_0{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sK)`，`group_modes<0`，`2>(gK)`。 [mainloop.cuh 第 187 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L187)

<a id="args-1ea59596ab735f"></a> `Params`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_Q`，CTA 布局或分片为 `_0{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sQ_x)`，`group_modes<0`，`2>(gQ_x)`。 [mainloop.cuh 第 184 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L184)

<a id="args-7907f8a599e8f2"></a> `Params`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_V`，CTA 布局或分片为 `_0{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sV)`，`group_modes<0`，`2>(gV)`。 [mainloop.cuh 第 190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L190)

<a id="args-4c5ec1e6183a31"></a> `Params`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_do`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sDO)`，`group_modes<0`，`3>(tDPTgDO)`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 498 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L498)

<a id="args-5ece9346145360"></a> `Params`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_k`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sK)`，`group_modes<0`，`3>(tSTgK)`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 489 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L489)

<a id="args-bc9d9e4209e617"></a> `Params`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_q`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sQ)`，`group_modes<0`，`3>(tSTgQ)`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 492 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L492)

<a id="args-eb5e3642bed1e3"></a> `Params`：TMA 或 CTA 坐标为 `mainloop_params.tma_load_v`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sV)`，`group_modes<0`，`3>(tDPTgV)`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 495 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L495)

<a id="args-bee289eb9ef3dd"></a> `Params`：TMA 或 CTA 坐标为 `params.tma_load_K`，CTA 布局或分片为 `_0{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sK_x)`，`group_modes<0`，`2>(gK_x)`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 492 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L492)

<a id="args-617fa98cef41b3"></a> `Params`：TMA 或 CTA 坐标为 `params.tma_load_K`，CTA 布局或分片为 `_0{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(sK)`，`group_modes<0`，`3>(tSgK_kdl)`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_tma_warpspecialized.hpp#L185)

<a id="args-72e325cc134e9f"></a> `Params`：TMA 或 CTA 坐标为 `params.tma_load_Q`，CTA 布局或分片为 `_0{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(sQ)`，`group_modes<0`，`3>(tSgQ_qdl)`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_tma_warpspecialized.hpp#L183)

<a id="args-729686f07200d3"></a> `Params`：TMA 或 CTA 坐标为 `params.tma_load_V`，CTA 布局或分片为 `_0{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`2>(sV_x)`，`group_modes<0`，`2>(gV_x)`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 494 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L494)

<a id="args-0b75cc621d6d60"></a> `Params`：TMA 或 CTA 坐标为 `params.tma_load_V`，CTA 布局或分片为 `_0{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(sV)`，`group_modes<0`，`3>(tOgV_dkl)`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 187 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_tma_warpspecialized.hpp#L187)

<a id="args-9a9e547842f639"></a> `Params`：TMA 或 CTA 坐标为 `params.tma_load_k`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sK)`，`group_modes<0`，`3>(tSgK_kdl)`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L211)

<a id="args-73484dfa0ffb21"></a> `Params`：TMA 或 CTA 坐标为 `params.tma_load_q`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sQ)`，`group_modes<0`，`3>(tSgQ_qdl)`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L187)

<a id="args-c8d45cb53d5929"></a> `Params`：TMA 或 CTA 坐标为 `params.tma_load_v`，CTA 布局或分片为 `_0{}`，其余操作数为 `make_layout(_1{})`，`group_modes<0`，`3>(sV)`，`group_modes<0`，`3>(tOgV_dkl)`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L226)

<a id="args-61ed3779067423"></a> `ProducerLoadCallbacks`：TMA 或 CTA 坐标为 `params_ptr->tma_load_alpha`，CTA 布局或分片为 `group_modes<0`，其余操作数为 `2>(sAlpha)`，`group_modes<0`，`2>(gAlpha)`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 266 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L266)

<a id="args-4fbcfbc4cce932"></a> `ProducerLoadCallbacks`：TMA 或 CTA 坐标为 `params_ptr->tma_load_bias`，CTA 布局或分片为 `group_modes<0`，其余操作数为 `2>(sBias)`，`group_modes<0`，`2>(gBias)`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L267)

<a id="args-adfb171c737fa3"></a> `ProducerLoadCallbacks`：TMA 或 CTA 坐标为 `params_ptr->tma_load_inv_stddev`，CTA 布局或分片为 `group_modes<0`，其余操作数为 `2>(sInvStddev)`，`group_modes<0`，`2>(gInvStddev)`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 269 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L269)

<a id="args-4abe63d8e8d4f0"></a> `ProducerLoadCallbacks`：TMA 或 CTA 坐标为 `params_ptr->tma_load_mean`，CTA 布局或分片为 `group_modes<0`，其余操作数为 `2>(sMean)`，`group_modes<0`，`2>(gMean)`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 268 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L268)

<a id="args-663665c854b93b"></a> `SEngine`：TMA 或 CTA 坐标为 `Copy_Atom<Args...>      const& copy_atom`，CTA 布局或分片为 `CtaCoord                const& cta_coord`，其余操作数为 `Layout<TShape`，`TStride>  const& cta_layout`，`Tensor<SEngine`，`SLayout> const& stensor`，`GTensors                const&... gtensors`。 [copy_traits_sm90_tma.hpp 第 1419 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1419)

<a id="args-2bd2b9573912cd"></a> `SharedStorage`：TMA 或 CTA 坐标为 `*tma_atom_A`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(tCsA)`，`group_modes<0`，`3>(tCgA)`。 [tgv_gemm.cuh 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L247)

<a id="args-44724db7218dc4"></a> `SharedStorage`：TMA 或 CTA 坐标为 `*tma_atom_B`，CTA 布局或分片为 `Int<0>{}`，其余操作数为 `Layout<_1>{}`，`group_modes<0`，`3>(tCsB)`，`group_modes<0`，`3>(tCgB)`。 [tgv_gemm.cuh 第 346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L346)

<a id="args-14669c80197ac2"></a> `TensorMaps`：TMA 或 CTA 坐标为 `*observed_tma_load_a_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sA)`，`group_modes<0`，`3>(tCgA_mkl)`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 780 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L780)

<a id="args-703d63fd5ae4eb"></a> `TensorMaps`：TMA 或 CTA 坐标为 `*observed_tma_load_b_`，CTA 布局或分片为 `get<1>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<1>(cta_layout_vmnk))`，`group_modes<0`，`3>(sB)`，`group_modes<0`，`3>(tCgB_nkl)`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 785 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L785)

<a id="args-44365811446481"></a> `TensorMaps`：TMA 或 CTA 坐标为 `*observed_tma_load_sfa_`，CTA 布局或分片为 `get<2>(cta_coord_vmnk)`，其余操作数为 `make_layout(size<2>(cta_layout_vmnk))`，`group_modes<0`，`3>(sSFA)`，`group_modes<0`，`3>(tCgSFA_mkl)`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 790 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L790)

[返回tma_partition 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
