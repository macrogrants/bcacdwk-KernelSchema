# cute.size · 调用时的参数与作用域（4）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0671c73a4c924f"></a> `DenseGemmKernel._get_layoutSFB_TV`：`thr_layout_vmnk[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 687 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L687)

<a id="args-cf17bbc640113b"></a> `DenseGemmKernel._get_layoutSFB_TV`：`thr_layout_vmnk[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 688 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L688)

<a id="args-2751c9f6df764c"></a> `DenseGemmKernel._get_layoutSFB_TV`：`tile_shape_mnk[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 676 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L676)

<a id="args-145a7925f638ad"></a> `DenseGemmKernel._get_layoutSFB_TV`：`tile_shape_mnk[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 677 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L677)

<a id="args-4d7482432018b4"></a> `DenseGemmKernel._predicate_cpasync_rows`：`tCc`，`mode=[0, 1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 750 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L750)

<a id="args-7efce375fc6ef6"></a> `DenseGemmKernel._predicate_cpasync_rows`：`tCc`，`mode=[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 751 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L751)

<a id="args-3469e9e0c8cee4"></a> `DenseGemmKernel._predicate_cpasync_rows`：`tCc`，`mode=[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 752 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L752)

<a id="args-a9523b274d06a2"></a> `DenseGemmKernel._scale_copy_2d`：`tP`。 [dense_blockscaled_gemm_sm120_b12x.py 第 800 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L800)

<a id="args-515ac3033a5fb4"></a> `DenseGemmKernel._scale_copy_2d`：`tS.shape[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 802 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L802)

<a id="args-dc675dd0136508"></a> `DenseGemmKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[1]`。 [dense_gemm.py 第 265 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L265)

<a id="args-3220652998734f"></a> `DenseGemmKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[2]`。 [dense_gemm.py 第 264 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L264)

<a id="args-58f67e7f6224df"></a> `DenseGemmKernel._setup_attributes`：`tiled_mma.shape_mnk`，`mode=[2]`。 [dense_gemm.py 第 244 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L244)

<a id="args-4314fe24fc516a"></a> `DenseGemmKernel._setup_attributes`：`tiled_mma.thr_id.shape`。 [dense_gemm.py 第 252 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L252)

<a id="args-36282d56376ed4"></a> `DenseGemmKernel._thrfrg_SFA`：`thr_layout_vmnk[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 594 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L594)

<a id="args-b589f6680a33e8"></a> `DenseGemmKernel._thrfrg_SFA`：`thr_layout_vmnk[3]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 595 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L595)

<a id="args-b466281c1ae951"></a> `DenseGemmKernel._thrfrg_SFB`：`thr_layout_vmnk[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 627 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L627)

<a id="args-df706e0dc2e4e0"></a> `DenseGemmKernel._thrfrg_SFB`：`thr_layout_vmnk[3]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 628 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L628)

<a id="args-249629c4607859"></a> `DenseGemmKernel.epilogue`：`tTR_tAcc.shape`，`mode=[3]`。 [dense_gemm.py 第 1103 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1103)

<a id="args-de697cdc7a62fb"></a> `DenseGemmKernel.epilogue_tma_store`：`tTR_tAcc.shape`，`mode=[3]`。 [dense_gemm.py 第 1013 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1013)

<a id="args-c10bafc6c9c1e8"></a> `DenseGemmKernel.kernel`：`acc_mn.shape[0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1515 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1515)

<a id="args-6847c9a1aa81b4"></a> `DenseGemmKernel.kernel`：`acc_mn.shape[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1517 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1517)

<a id="args-495ea39ff71c48"></a> `DenseGemmKernel.kernel`：`gA_mkl`，`mode=[3]`。 [dense_gemm.py 第 634 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L634)

<a id="args-42393feb9b5dc6"></a> `DenseGemmKernel.kernel`：`tCrA`，`mode=[2]`。 [dense_gemm.py 第 778 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L778)

<a id="args-f185173e4a2ce2"></a> `DenseGemmKernel.kernel`：`tRS_rAcc`，`mode=[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1612)

<a id="args-1a5f64ed507a9f"></a> `DenseGemmKernel.kernel`：`tRS_rAcc`，`mode=[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1613 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1613)

<a id="args-12851468c3c83d"></a> `DenseGemmKernel.kernel`：`tRS_rD_slice`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1643 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1643)

<a id="args-8419ce16f7e63e"></a> `DenseGemmKernel.kernel`：`tRS_sD`，`mode=[3]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1786 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1786)

<a id="args-95c1e09072dc38"></a> `DenseGemmKernel.kernel`：`tiled_mma.permutation_mnk[0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1202)

<a id="args-d23b03ced66e83"></a> `DenseGemmKernel.kernel`：`tiled_mma.permutation_mnk[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1210)

<a id="args-a38b78b920e81d"></a> `DenseGemmKernel.kernel`：`tiled_mma.permutation_mnk[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1203)

<a id="args-8addb48e713dac"></a> `DenseGemmKernel.kernel`：`tiled_mma.thr_id.shape`。 [dense_gemm.py 第 488 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L488)

<a id="args-22cd26bea983ca"></a> `DenseGemmKernel.wrapper`：`mA`，`mode=[0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2441 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2441)

<a id="args-927d9b33578d08"></a> `DenseGemmKernel.wrapper`：`mA`，`mode=[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2442)

<a id="args-65e47cd32420fe"></a> `DenseGemmKernel.wrapper`：`mB`，`mode=[0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2443)

<a id="args-e7fbeab7d2be79"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.load_m_tile`：`tSsS.shape[1]`。 [_dkdv_generic_sm80.py 第 801 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L801)

<a id="args-32a7c68c4c221a"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.load_n_tile`：`tSsS.shape[1]`。 [_dkdv_generic_sm80.py 第 819 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L819)

<a id="args-eb32b855eefb39"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.make_p_and_ds`：`tScS_mn.shape[0]`。 [_dkdv_generic_sm80.py 第 732 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L732)

<a id="args-22ae3382d23738"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.make_p_and_ds`：`tScS_mn.shape[1]`。 [_dkdv_generic_sm80.py 第 748 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L748)

<a id="args-bb4eefa2a32a4b"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`tRgDK.shape[1]`。 [_dkdv_generic_sm80.py 第 902 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L902)

<a id="args-55014132d5293b"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`mCuSeqlensK.shape[0] - 1`。 [_dkdv_d512_sm90.py 第 426 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L426)

<a id="args-a19e8cf85ba3ee"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`mK.shape[0]`。 [_dkdv_d512_sm90.py 第 423 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L423)

<a id="args-69bc6efc7bb648"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`mK.shape[2]`。 [_dkdv_d512_sm90.py 第 429 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L429)

<a id="args-38d4934c04f1d0"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`mK.shape[3]`。 [_dkdv_d512_sm90.py 第 424 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L424)

<a id="args-a785626f3e5bb7"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`mQ.shape[0]`。 [_dkdv_d512_sm90.py 第 432 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L432)

<a id="args-0ccdb861957559"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block`：`acc_S_mn`，`mode=[0]`。 [_dkdv_d512_sm90.py 第 1205 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1205)

<a id="args-8053d76f6e79fc"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block`：`acc_S_mn`，`mode=[1]`。 [_dkdv_d512_sm90.py 第 1207 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1207)

<a id="args-9fcfcc6d2d372a"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg2_one_m_block`：`acc_dP_mn`，`mode=[0]`。 [_dkdv_d512_sm90.py 第 1499 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1499)

<a id="args-248a265a2190a8"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg2_one_m_block`：`acc_dP_mn`，`mode=[1]`。 [_dkdv_d512_sm90.py 第 1501 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1501)

<a id="args-4f4af2d74481c3"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mCuSeqlensK.shape[0] - 1`。 [_dkdv_d384_sm90.py 第 582 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L582)

<a id="args-053a426d1be526"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mK.shape[0]`。 [_dkdv_d384_sm90.py 第 579 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L579)

<a id="args-37932f54708037"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mK.shape[2]`。 [_dkdv_d384_sm90.py 第 585 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L585)

<a id="args-f7c3ab43a24c89"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mK.shape[3]`。 [_dkdv_d384_sm90.py 第 580 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L580)

<a id="args-705d55a8d9b488"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mQ.shape[0]`。 [_dkdv_d384_sm90.py 第 588 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L588)

<a id="args-5f0d0a43a2e076"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg1_one_m_block`：`acc_S_mn`，`mode=[0]`。 [_dkdv_d384_sm90.py 第 1642 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1642)

<a id="args-db717260eeb1b7"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg1_one_m_block`：`acc_S_mn`，`mode=[1]`。 [_dkdv_d384_sm90.py 第 1644 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1644)

<a id="args-ef68298a221a86"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block`：`acc_dP_mn`，`mode=[0]`。 [_dkdv_d384_sm90.py 第 2016 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2016)

<a id="args-78bc276cf0882d"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block`：`acc_dP_mn`，`mode=[1]`。 [_dkdv_d384_sm90.py 第 2018 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2018)

<a id="args-bebf3c9c2ed4bd"></a> `FFPAAttnBwdDQSm80SplitDGeneric.load_m_tile`：`tSsS.shape[1]`。 [_dq_generic_sm80.py 第 683 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L683)

<a id="args-f284481d20004a"></a> `FFPAAttnBwdDQSm80SplitDGeneric.load_n_tile`：`tSsS.shape[1]`。 [_dq_generic_sm80.py 第 701 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L701)

<a id="args-a6fb6636e57baf"></a> `FFPAAttnBwdDQSm80SplitDGeneric.make_ds`：`tScS_mn.shape[0]`。 [_dq_generic_sm80.py 第 619 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L619)

<a id="args-68c9af373a2da6"></a> `FFPAAttnBwdDQSm80SplitDGeneric.make_ds`：`tScS_mn.shape[1]`。 [_dq_generic_sm80.py 第 634 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L634)

<a id="args-6940f612b2f84c"></a> `FFPAAttnBwdDQSm80SplitDGeneric.store_dq_tile`：`tRgDQ.shape[1]`。 [_dq_generic_sm80.py 第 769 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L769)

<a id="args-cdf43686fa062c"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mCuSeqlensQ.shape[0] - 1`。 [_dq_d512_sm90.py 第 437 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L437)

<a id="args-0a0b5718572852"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mK.shape[0]`。 [_dq_d512_sm90.py 第 443 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L443)

<a id="args-16115ec2474feb"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mQ.shape[0]`。 [_dq_d512_sm90.py 第 434 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L434)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
