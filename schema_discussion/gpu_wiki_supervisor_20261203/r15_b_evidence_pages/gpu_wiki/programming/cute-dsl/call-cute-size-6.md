# cute.size · 调用时的参数与作用域（6）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-87707f401908a3"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdKrdK_t2r`，`mode=[1]`。 [flash_bwd_sm100.py 第 3833 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3833)

<a id="args-52221ea2636f7a"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdVrdV_t2r`，`mode=[1]`。 [flash_bwd_sm100.py 第 3779 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3779)

<a id="args-291fc5e97af004"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tdKVgdKV.shape[1]`。 [flash_bwd_sm100.py 第 3939 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3939)

<a id="args-f3667501cce86f"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tdKVrdKV_t2r`。 [flash_bwd_sm100.py 第 3981 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3981)

<a id="args-fc9d7c81b9ec41"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tdKVrdKV_t2r.shape`。 [flash_bwd_sm100.py 第 3991 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3991)

<a id="args-247e11bf08923d"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`acc_S_mn`，`mode=[0]`。 [flash_bwd.py 第 914 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L914)

<a id="args-ea58ee5181d3ec"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`acc_dP_mn`，`mode=[0]`。 [flash_bwd.py 第 956 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L956)

<a id="args-852fd988dd1c28"></a> `FlashAttentionBackwardSm80.compute_one_m_block.dQ_mma`：`acc_dQ_atomic`。 [flash_bwd.py 第 1020 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1020)

<a id="args-98e2ab6f6970af"></a> `FlashAttentionBackwardSm80.epilogue`：`acc_dK_atomic`。 [flash_bwd.py 第 1172 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1172)

<a id="args-20b72e92e77a37"></a> `FlashAttentionBackwardSm80.epilogue`：`acc_dV_atomic`。 [flash_bwd.py 第 1171 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1171)

<a id="args-e923905699acc4"></a> `FlashAttentionBackwardSm80.epilogue`：`tdKrdK.shape[1]`。 [flash_bwd.py 第 1136 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1136)

<a id="args-2bebe19fab7457"></a> `FlashAttentionBackwardSm80.epilogue`：`tdVrdV.shape[1]`。 [flash_bwd.py 第 1144 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1144)

<a id="args-704c10f75d42c2"></a> `FlashAttentionBackwardSm80.load_K`：`predicate.shape[0]`。 [flash_bwd.py 第 1204 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1204)

<a id="args-1521b65937e3df"></a> `FlashAttentionBackwardSm80.load_K`：`predicate.shape[1]`。 [flash_bwd.py 第 1203 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1203)

<a id="args-fd3a7d3ccda179"></a> `FlashAttentionBackwardSm80.load_K`：`tKsK.shape[1]`。 [flash_bwd.py 第 1196 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1196)

<a id="args-945bbcfc8ee5ce"></a> `FlashAttentionBackwardSm80.load_Q_LSE`：`predicate.shape[0]`。 [flash_bwd.py 第 1264 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1264)

<a id="args-a3489aac41e17e"></a> `FlashAttentionBackwardSm80.load_Q_LSE`：`predicate.shape[1]`。 [flash_bwd.py 第 1263 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1263)

<a id="args-d654a9b7eb0b7c"></a> `FlashAttentionBackwardSm80.load_Q_LSE`：`tLSEsLSE.shape[1]`。 [flash_bwd.py 第 1275 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1275)

<a id="args-56072401b9c5e7"></a> `FlashAttentionBackwardSm80.load_Q_LSE`：`tQsQ.shape[1]`。 [flash_bwd.py 第 1256 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1256)

<a id="args-45bc3bedec5ffb"></a> `FlashAttentionBackwardSm80.load_V`：`predicate.shape[0]`。 [flash_bwd.py 第 1233 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1233)

<a id="args-3cd1af1ea0e2b6"></a> `FlashAttentionBackwardSm80.load_V`：`predicate.shape[1]`。 [flash_bwd.py 第 1232 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1232)

<a id="args-e44e7f31b890d7"></a> `FlashAttentionBackwardSm80.load_V`：`tVsV.shape[1]`。 [flash_bwd.py 第 1225 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1225)

<a id="args-f996ef453bf61e"></a> `FlashAttentionBackwardSm80.load_dO_dPsum`：`predicate.shape[0]`。 [flash_bwd.py 第 1308 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1308)

<a id="args-782d663364d1e5"></a> `FlashAttentionBackwardSm80.load_dO_dPsum`：`predicate.shape[1]`。 [flash_bwd.py 第 1307 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1307)

<a id="args-ebb4f355efd494"></a> `FlashAttentionBackwardSm80.load_dO_dPsum`：`tdOsdO.shape[1]`。 [flash_bwd.py 第 1300 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1300)

<a id="args-c818348c4cd5a7"></a> `FlashAttentionBackwardSm80.load_dO_dPsum`：`tdPsumgdPsum.shape[1]`。 [flash_bwd.py 第 1319 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1319)

<a id="args-6e26c2ef748afd"></a> `FlashAttentionBackwardSm90.__call__`：`mCuSeqlensK.shape[0] - 1`。 [flash_bwd_sm90.py 第 524 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L524)

<a id="args-ac4cfef95aca29"></a> `FlashAttentionBackwardSm90.__call__`：`mK.shape[0]`。 [flash_bwd_sm90.py 第 520 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L520)

<a id="args-35033d458ecb64"></a> `FlashAttentionBackwardSm90.__call__`：`mK.shape[3]`。 [flash_bwd_sm90.py 第 522 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L522)

<a id="args-53120f7d0b4c1f"></a> `FlashAttentionBackwardSm90.__call__`：`mQ.shape[0]`。 [flash_bwd_sm90.py 第 526 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L526)

<a id="args-1f4b45de15a1f8"></a> `FlashAttentionBackwardSm90.__call__`：`mQ.shape[2]`。 [flash_bwd_sm90.py 第 521 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L521)

<a id="args-0a18ad6d7d5b3e"></a> `FlashAttentionBackwardSm90._get_stat`：`tSrS`，`mode=[0, 0]`。 [flash_bwd_sm90.py 第 1456 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1456)

<a id="args-8f2563edbbd14e"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`acc_S_mn`，`mode=[0]`。 [flash_bwd_sm90.py 第 1517 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1517)

<a id="args-9ed1e164a4a20a"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`acc_S_mn`，`mode=[1]`。 [flash_bwd_sm90.py 第 1519 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1519)

<a id="args-52ff148e89534d"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`acc_dP_mn`，`mode=[0]`。 [flash_bwd_sm90.py 第 1537 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1537)

<a id="args-1523e5bb3cd0fa"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`acc_dP_mn`，`mode=[1]`。 [flash_bwd_sm90.py 第 1539 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1539)

<a id="args-a83fc95f7258dd"></a> `FlashAttentionForwardBase.epilogue`：`tOrO.shape[1]`。 [flash_fwd.py 第 435 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L435)

<a id="args-f61f0e1a0adf25"></a> `FlashAttentionForwardBase.epilogue`：`taccOgLSE`，`mode=[0]`。 [flash_fwd.py 第 378 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L378)

<a id="args-fe723baae8be70"></a> `FlashAttentionForwardBase.epilogue`：`taccOgLSE.shape[1]`。 [flash_fwd.py 第 383 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L383)

<a id="args-b06f62da600308"></a> `FlashAttentionForwardBase.load_K`：`tKsK.shape[1]`。 [flash_fwd.py 第 509 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L509)

<a id="args-2a7cad15537a54"></a> `FlashAttentionForwardBase.load_Q`：`tQsQ.shape[1]`。 [flash_fwd.py 第 470 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L470)

<a id="args-d7a09beaa7d230"></a> `FlashAttentionForwardBase.load_V`：`predicate.shape[0]`。 [flash_fwd.py 第 558 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L558)

<a id="args-bda70a26d991ad"></a> `FlashAttentionForwardBase.load_V`：`predicate.shape[1]`。 [flash_fwd.py 第 557 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L557)

<a id="args-8161b00e96a5af"></a> `FlashAttentionForwardBase.load_V`：`tVsV.shape[1]`。 [flash_fwd.py 第 545 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L545)

<a id="args-102ed5d9119867"></a> `FlashAttentionForwardCombine.kernel`：`gmem_tiled_copy_O.layout_tv_tiled[1]`。 [flash_fwd_combine.py 第 653 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L653)

<a id="args-00b381e522bf60"></a> `FlashAttentionForwardCombine.kernel`：`tLSEcLSE`，`mode=[1]`。 [flash_fwd_combine.py 第 428 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L428)

<a id="args-a0ca62fae6ee05"></a> `FlashAttentionForwardCombine.kernel`：`tLSEcLSE`，`mode=[2]`。 [flash_fwd_combine.py 第 417 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L417)

<a id="args-0c99eda23524a4"></a> `FlashAttentionForwardCombine.kernel`：`tOcO`，`mode=[1]`。 [flash_fwd_combine.py 第 452 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L452)

<a id="args-44ccd6f8d884f4"></a> `FlashAttentionForwardCombine.kernel`：`tOcO`，`mode=[2]`。 [flash_fwd_combine.py 第 472 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L472)

<a id="args-0b5a96b5db34be"></a> `FlashAttentionForwardCombine.kernel`：`tOpO`。 [flash_fwd_combine.py 第 473 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L473)

<a id="args-596a259372ae99"></a> `FlashAttentionForwardCombine.kernel`：`ts2rrLSE`，`mode=[0]`。 [flash_fwd_combine.py 第 520 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L520)

<a id="args-b1639984b295d9"></a> `FlashAttentionForwardCombine.kernel`：`ts2rrLSE`，`mode=[1]`。 [flash_fwd_combine.py 第 534 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L534)

<a id="args-e4efe57084b3ba"></a> `FlashAttentionForwardCombine.kernel`：`ts2rrLSE`，`mode=[2]`。 [flash_fwd_combine.py 第 516 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L516)

<a id="args-857cb34695295b"></a> `FlashAttentionForwardCombine.load_O_partial`：`gmem_tiled_copy_O_partial.layout_tv_tiled[1]`。 [flash_fwd_combine.py 第 680 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L680)

<a id="args-ac74e7adf361b6"></a> `FlashAttentionForwardCombine.load_O_partial`：`tOcO`，`[1]`。 [flash_fwd_combine.py 第 682 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L682)

<a id="args-8485261df3cbe8"></a> `FlashAttentionForwardCombine.load_O_partial`：`tOcO`，`mode=[2]`。 [flash_fwd_combine.py 第 691 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L691)

<a id="args-a8aa1a7ac649d5"></a> `FlashAttentionForwardSm100.__call__`：`mCuSeqlensQ.shape[0] - 1`。 [flash_fwd_sm100.py 第 693 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L693)

<a id="args-65ffa56c6271f2"></a> `FlashAttentionForwardSm100.__call__`：`mK.shape[0]`。 [flash_fwd_sm100.py 第 695 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L695)

<a id="args-77bb7057633359"></a> `FlashAttentionForwardSm100.__call__`：`mQ.shape[0]`。 [flash_fwd_sm100.py 第 689 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L689)

<a id="args-46b625a26cbd51"></a> `FlashAttentionForwardSm100.__call__`：`mQ.shape[2]`。 [flash_fwd_sm100.py 第 690 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L690)

<a id="args-40a898a628eca0"></a> `FlashAttentionForwardSm100.__call__`：`mQ.shape[3]`。 [flash_fwd_sm100.py 第 691 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L691)

<a id="args-0bea1f4dfcc918"></a> `FlashAttentionForwardSm100.__call__`：`self.cluster_shape_mnk`。 [flash_fwd_sm100.py 第 843 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L843)

<a id="args-bfce4696a851bd"></a> `FlashAttentionForwardSm100._store_O_to_gmem`：`tOrO.shape[1]`。 [flash_fwd_sm100.py 第 3020 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3020)

<a id="args-bfdf5dd94a3fd7"></a> `FlashAttentionForwardSm100.correction_epilogue`：`tOrO_frg`。 [flash_fwd_sm100.py 第 2967 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2967)

<a id="args-8a8c2629b785bc"></a> `FlashAttentionForwardSm100.correction_rescale`：`tOrO_frg`。 [flash_fwd_sm100.py 第 2872 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2872)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
