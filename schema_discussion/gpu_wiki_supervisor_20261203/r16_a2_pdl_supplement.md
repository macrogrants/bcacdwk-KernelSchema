设备端 wait 保护真正依赖上游的读取；launch_dependents 表示允许下游 grid 提前开始，并不等于当前函数后续的每次写都已经完成。下表以同一函数的源码次序列前后访问，遇到 producer/consumer 或 elect-one 分支，它们不等于跨 warp 的实际执行先后。另核宿主 use_pdl、设备/目标与两次 launch 的流。

<details>
<summary>flash_attn/cute/flash_bwd_preprocess.py</summary>

**FlashAttentionBackwardPreprocess.kernel**　原函数 221–350 行。同类可定位的宿主 launch 参数为 use_pdl=self.use_pdl。 [宿主调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L199-L218)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-ddcbb53ec137"></a>允许后续 grid 提前发起 | work_tile.is_valid_tile ∧ const_expr(self.use_pdl) | 该函数此侧未另见显式 copy/store 等访问 | tOrO.load()（L302） | [L300](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L300) |

**FlashAttentionBackwardPreprocess.kernel**　原函数 289–465 行。同类可定位的宿主 launch 参数为 use_pdl=self.use_pdl。 [宿主调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L264-L286)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-d8e73a477aeb"></a>等待上游 | const_expr(self.use_pdl) | 该函数此侧未另见显式 copy/store 等访问 | tOrO.load()（L388） | [L321](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L321) |
| <a id="pdl-window-71e13abf01eb"></a>允许后续 grid 提前发起 | work_tile.is_valid_tile ∧ const_expr(self.use_pdl) | 该函数此侧未另见显式 copy/store 等访问 | tOrO.load()（L388） | [L386](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L386) |

</details>

<details>
<summary>flash_attn/cute/flash_bwd_sm90.py</summary>

**FlashAttentionBackwardSm90.load**　原函数 833–998 行。同类可定位的宿主 launch 参数为 use_pdl=True。 [宿主调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L561-L610)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-f715e95ce4f7"></a>等待上游 | warp_idx_in_wg == 0 ∧ while work_tile.is_valid_tile ∧ process_tile ∧ const_expr(not self.use_block_sparsity) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L943](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L943) |

**FlashAttentionBackwardSm90.load**　原函数 848–1013 行。同类可定位的宿主 launch 参数为 use_pdl=True。 [宿主调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L570-L621)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-8a644f051762"></a>等待上游 | warp_idx_in_wg == 0 ∧ while work_tile.is_valid_tile ∧ process_tile ∧ const_expr(not self.use_block_sparsity) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L958](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L958) |

</details>

<details>
<summary>flash_attn/cute/flash_fwd_combine.py</summary>

**FlashAttentionForwardCombine.kernel**　原函数 324–665 行。

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-2092d5e8dc7b"></a>等待上游 | const_expr(semaphore_to_reset is not None) ∧ tidx == 0 and m_block == cute.arch.grid_dim()[0] - 1 and (k_block == cute.arch.grid_dim()[1] - 1) and (maybe_virtual_batch == cute.arch.grid_dim()[2] - 1) | 该函数此侧未另见显式 copy/store 等访问 | semaphore_to_reset[0] = 0（L375） | [L374](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_combine.py#L374) |
| <a id="pdl-window-9494f43e8824"></a>等待上游 | (const_expr(num_splits_dynamic_ptr is None) or num_splits &gt; 1) and (const_expr(not varlen) or m_block * self.tile_m &lt; max_idx) | semaphore_to_reset[0] = 0（L375） | cute.copy(gmem_thr_copy_LSE, mLSE_partial_cur_copy[None, si], tLSEsLSE[None, s, m])（L431） | [L402](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_combine.py#L402) |

**FlashAttentionForwardCombine.kernel**　原函数 324–665 行。

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-62690b9ad7f6"></a>等待上游 | const_expr(semaphore_to_reset is not None) ∧ tidx == 0 and m_block == cute.arch.grid_dim()[0] - 1 and (k_block == cute.arch.grid_dim()[1] - 1) and (maybe_virtual_batch == cute.arch.grid_dim()[2] - 1) | 该函数此侧未另见显式 copy/store 等访问 | semaphore_to_reset[0] = 0（L375） | [L374](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L374) |
| <a id="pdl-window-c71feede0517"></a>等待上游 | (const_expr(num_splits_dynamic_ptr is None) or num_splits &gt; 1) and (const_expr(not varlen) or m_block * self.tile_m &lt; max_idx) | semaphore_to_reset[0] = 0（L375） | cute.copy(gmem_thr_copy_LSE, mLSE_partial_cur_copy[None, si], tLSEsLSE[None, s, m])（L431） | [L402](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L402) |

</details>

<details>
<summary>flashinfer/cute_dsl/add_rmsnorm_fp4quant.py</summary>

**AddRMSNormFP4QuantKernel.kernel**　原函数 340–904 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L315-L337)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-d23c8fe2ac39"></a>等待上游 | enable_pdl | 该函数此侧未另见显式 copy/store 等访问 | cute.arch.mbarrier_init(mbar_ptr, 1)（L437） | [L369](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L369) |
| <a id="pdl-window-d7bf889f885d"></a>允许后续 grid 提前发起 | enable_pdl | mS[actual_row_idx, sf_idx] = scale_u8（L889） | 该函数此侧未另见显式 copy/store 等访问 | [L904](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L904) |

</details>

<details>
<summary>flashinfer/cute_dsl/attention/gqa_decode.py</summary>

**GroupedQueryAttentionDecode.decode**　原函数 499–1606 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L444-L482)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-e5df1d18aa6c"></a>等待上游 | ¬(exit_early) ∧ warp_idx == tma_kv_warp_id | sL[i + lane_idx] = Float32(0)（L822） | cute.copy(tma_atom_k, tGSgK_s[None, sm, dk], tGSsK[None, kv_handle.index], tma_bar_ptr=kv_handle.barrier)（L951） | [L938](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L938) |
| <a id="pdl-window-e5c196a8d909"></a>等待上游 | ¬(exit_early) ∧ ¬(warp_idx == tma_kv_warp_id) ∧ warp_idx == tma_qo_warp_id | cute.copy(tma_atom_v, tGSgV_s[None, dm, sk], tGSsV[None, kv_handle.index], tma_bar_ptr=kv_handle.barrier)（L965） | cute.copy(tma_atom_q, tBgQ_tma, tBsQ_tma, tma_bar_ptr=q_load_mbar)（L1005） | [L1002](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1002) |
| <a id="pdl-window-924194b5983e"></a>允许后续 grid 提前发起 | warp_idx == reduction_warp_id | tOsO.store(output_final.to(o_dtype).reshape(tOsO.shape))（L1549） | 该函数此侧未另见显式 copy/store 等访问 | [L1604](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1604) |

**GroupedQueryAttentionDecode.reduction_kernel**　原函数 1872–1970 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L444-L482)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-5e16d8765556"></a>等待上游 | 无局部 enable if | 该函数此侧未另见显式 copy/store 等访问 | cute.copy(cpasync_atom, gM, sM)（L1931） | [L1928](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1928) |
| <a id="pdl-window-cb1ed82aa836"></a>允许后续 grid 提前发起 | 无局部 enable if | tCgO_partial[None, split_idx].load()（L1958） | tCgO.store(tCrO_final.to(o_dhsb.dtype))（L1964） | [L1961](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1961) |

</details>

<details>
<summary>flashinfer/cute_dsl/attention/gqa_decode_paged.py</summary>

**GroupedQueryAttentionDecodePaged.decode**　原函数 496–1859 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L434-L479)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-29e15a066871"></a>等待上游 | cutlass.const_expr(is_varlen) ∧ warp_idx == init_warp | 该函数此侧未另见显式 copy/store 等访问 | cute.copy(cpasync_atom, seqlen_gmem, seqlen_smem)（L654） | [L652](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L652) |
| <a id="pdl-window-40f7df60941d"></a>等待上游 | ¬(exit_early) ∧ warp_idx == tma_qk_warp_id | sL[i + lane_idx] = Float32(0)（L887） | cute.copy(cpasync_atom, tPTgPT[None, kv_split_idx], tPTsPT[None, 0, 0])（L1031） | [L1025](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1025) |
| <a id="pdl-window-a10a2c320b50"></a>允许后续 grid 提前发起 | warp_idx == reduction_warp_id | tOsO.store(output_final.to(o_dtype).reshape(tOsO.shape))（L1792） | 该函数此侧未另见显式 copy/store 等访问 | [L1857](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1857) |

</details>

<details>
<summary>flashinfer/cute_dsl/attention/mla_decode.py</summary>

**BlackwellMultiLatentAttentionForward.split_kv_kernel**　原函数 319–612 行。同类可定位的宿主 launch 参数为 use_pdl=self.config.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L234-L276)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-bf7f4b5d4016"></a>等待上游 | cutlass.const_expr(self.config.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L436](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L436) |
| <a id="pdl-window-09e0e0c67d79"></a>允许后续 grid 提前发起 | warp_idx == self.schedule.mma_warp_id ∧ cutlass.const_expr(self.config.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L540](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L540) |

**BlackwellMultiLatentAttentionForward.reduction_kernel**　原函数 615–710 行。同类可定位的宿主 launch 参数为 use_pdl=self.config.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L234-L276)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-69c504d8f5b7"></a>等待上游 | cutlass.const_expr(self.config.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | local_lse[i] = gLSE[split_kv_idx] if cute.elem_less(split_kv_idx, local_split_kv) else -self.config.lse_dtype.inf（L656） | [L644](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L644) |
| <a id="pdl-window-dd325ae5942c"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.config.enable_pdl) | mO[blk_coord[0], element_idx, blk_coord[1], blk_coord[2]] = rO[j]（L707） | 该函数此侧未另见显式 copy/store 等访问 | [L709](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L709) |

</details>

<details>
<summary>flashinfer/cute_dsl/attention/mla_decode_fp8.py</summary>

**BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel**　原函数 321–631 行。同类可定位的宿主 launch 参数为 use_pdl=self.config.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L235-L279)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-d5e5b092049a"></a>等待上游 | cutlass.const_expr(self.config.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L448](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L448) |
| <a id="pdl-window-afe9a33a4e4e"></a>允许后续 grid 提前发起 | warp_idx == self.schedule.mma_warp_id ∧ cutlass.const_expr(self.config.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L549](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L549) |

**BlackwellMultiLatentAttentionForwardFP8.reduction_kernel**　原函数 634–728 行。同类可定位的宿主 launch 参数为 use_pdl=self.config.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L235-L279)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-924ea23c699c"></a>等待上游 | cutlass.const_expr(self.config.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | local_lse[i] = gLSE[split_kv_idx] if cute.elem_less(split_kv_idx, local_split_kv) else -self.config.lse_dtype.inf（L674） | [L663](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L663) |
| <a id="pdl-window-5280ff0212de"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.config.enable_pdl) | mO[blk_coord[0], element_idx, blk_coord[1], blk_coord[2]] = rO[j]（L725） | 该函数此侧未另见显式 copy/store 等访问 | [L727](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L727) |

</details>

<details>
<summary>flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py</summary>

**BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel**　原函数 814–1372 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L715-L756)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-73a74ca3010f"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L1028](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1028) |
| <a id="pdl-window-563812a0a268"></a>允许后续 grid 提前发起 | warp_idx == self.mma_warp_id ∧ cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L1239](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1239) |

**BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel**　原函数 1375–1490 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L715-L756)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-1290940f9c7f"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | local_lse[i] = gLSE[split_kv_idx] if cute.elem_less(split_kv_idx, local_split_kv) else -self.lse_dtype.inf（L1434） | [L1420](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1420) |
| <a id="pdl-window-ff10ecfcf810"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mO[blk_coord[0], element_idx, blk_coord[1], blk_coord[2]] = rO[j]（L1487） | 该函数此侧未另见显式 copy/store 等访问 | [L1489](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1489) |

</details>

<details>
<summary>flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py</summary>

**BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel**　原函数 925–1602 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L824-L867)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-ff74d4c8a04a"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L1153](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1153) |
| <a id="pdl-window-e437b142d208"></a>允许后续 grid 提前发起 | warp_idx == self.mma_pv_warp_id ∧ cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L1393](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1393) |

**BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel**　原函数 1605–1720 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L824-L867)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-10d5053aa25d"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | local_lse[i] = gLSE[split_kv_idx] if cute.elem_less(split_kv_idx, local_split_kv) else -self.lse_dtype.inf（L1664） | [L1650](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1650) |
| <a id="pdl-window-3ba67854ca97"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mO[blk_coord[0], element_idx, blk_coord[1], blk_coord[2]] = rO[j]（L1717） | 该函数此侧未另见显式 copy/store 等访问 | [L1719](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1719) |

</details>

<details>
<summary>flashinfer/cute_dsl/rmsnorm_fp4quant.py</summary>

**RMSNormFP4QuantKernel.kernel**　原函数 308–655 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L294-L305)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-dd1c0af74564"></a>等待上游 | enable_pdl | 该函数此侧未另见显式 copy/store 等访问 | cute.arch.mbarrier_init(mbar_ptr, 1)（L389） | [L331](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L331) |
| <a id="pdl-window-0a3c6dca0e49"></a>允许后续 grid 提前发起 | enable_pdl | mS[actual_row_idx, sf_idx] = scale_u8（L636） | 该函数此侧未另见显式 copy/store 等访问 | [L655](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L655) |

</details>

<details>
<summary>flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py</summary>

**BlackwellDenseGemmBf16Fp4Kernel.kernel**　原函数 466–1087 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L438-L462)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-0d7cab1c5750"></a>等待上游 | 无局部 enable if | 该函数此侧未另见显式 copy/store 等访问 | mainloop_pipeline.consumer_wait(mainloop_consumer_state, peek_ab_full_status)（L705） | [L645](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L645) |
| <a id="pdl-window-290813828c00"></a>允许后续 grid 提前发起 | 无局部 enable if | mainloop_pipeline.producer_commit(mainloop_producer_state)（L1081） | 该函数此侧未另见显式 copy/store 等访问 | [L1086](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1086) |

</details>

<details>
<summary>flashinfer/norm/kernels/fused_add_rmsnorm.py</summary>

**FusedAddRMSNormKernel.kernel**　原函数 219–415 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L209-L216)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-dedead97ba98"></a>等待上游 | enable_pdl | 该函数此侧未另见显式 copy/store 等访问 | cute.arch.mbarrier_init(mbar_ptr, 1)（L283） | [L235](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L235) |
| <a id="pdl-window-268dfe1356f5"></a>允许后续 grid 提前发起 | enable_pdl | cute.copy(copy_atom_store, tXrO, tXgO, pred=tXpX)（L411） | 该函数此侧未另见显式 copy/store 等访问 | [L415](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L415) |

**FusedAddRMSNormQuantKernel.kernel**　原函数 534–870 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L524-L531)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-5f42afaf2949"></a>等待上游 | enable_pdl | 该函数此侧未另见显式 copy/store 等访问 | cute.arch.mbarrier_init(mbar_ptr, 1)（L605） | [L552](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L552) |
| <a id="pdl-window-71b7d88ad6e6"></a>允许后续 grid 提前发起 | enable_pdl | tYrY_f32.store(y)（L731） | 该函数此侧未另见显式 copy/store 等访问 | [L870](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L870) |

</details>

<details>
<summary>flashinfer/norm/kernels/layernorm.py</summary>

**LayerNormKernel.kernel**　原函数 120–256 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L101-L117)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-95ec0aaf24dc"></a>等待上游 | enable_pdl | 该函数此侧未另见显式 copy/store 等访问 | tXrX.store(cute.zeros_like(tXrX, dtype=mX.element_type))（L185） | [L137](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L137) |
| <a id="pdl-window-ae83e9b73fb3"></a>允许后续 grid 提前发起 | enable_pdl | cute.copy(copy_atom_load, tXrY, tXgY, pred=tXpX)（L252） | 该函数此侧未另见显式 copy/store 等访问 | [L256](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L256) |

</details>

<details>
<summary>flashinfer/norm/kernels/rmsnorm.py</summary>

**RMSNormKernel.kernel**　原函数 235–414 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L225-L232)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-d16d101f6f1c"></a>等待上游 | enable_pdl | 该函数此侧未另见显式 copy/store 等访问 | cute.arch.mbarrier_init(mbar_ptr, 1)（L294） | [L251](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L251) |
| <a id="pdl-window-6a388a2efc80"></a>允许后续 grid 提前发起 | enable_pdl | cute.copy(copy_atom_store, tXrO, tXgO, pred=tXpX)（L411） | 该函数此侧未另见显式 copy/store 等访问 | [L414](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L414) |

**QKRMSNormKernel.kernel**　原函数 510–676 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L501-L507)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-37383f9ebb38"></a>等待上游 | enable_pdl | 该函数此侧未另见显式 copy/store 等访问 | cute.copy(copy_atom_async, tXgX, tXsX, pred=tXpX)（L632） | [L527](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L527) |
| <a id="pdl-window-7ad7c02a8ee9"></a>允许后续 grid 提前发起 | enable_pdl | cute.copy(copy_atom_store, tXrO, tXgO, pred=tXpX)（L672） | 该函数此侧未另见显式 copy/store 等访问 | [L676](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L676) |

**RMSNormQuantKernel.kernel**　原函数 788–1095 行。同类可定位的宿主 launch 参数为 use_pdl=enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L778-L785)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-6a0cdf9c5319"></a>等待上游 | enable_pdl | 该函数此侧未另见显式 copy/store 等访问 | cute.arch.mbarrier_init(mbar_ptr, 1)（L853） | [L805](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L805) |
| <a id="pdl-window-12017ce6fd9a"></a>允许后续 grid 提前发起 | enable_pdl | tYrY_f32.store(y)（L956） | 该函数此侧未另见显式 copy/store 等访问 | [L1095](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1095) |

</details>

<details>
<summary>flashinfer/quantization/kernels/mxfp4_quantize.py</summary>

**MXFP4QuantizeLinearKernel.kernel**　原函数 215–363 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L205-L212)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-4a0f0fcd8c8a"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | mScales[sf_offset] = ue.to(Uint8)（L309） | [L237](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L237) |
| <a id="pdl-window-eda63916859e"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mScales[sf_offset] = scale_ue8m0（L349） | 该函数此侧未另见显式 copy/store 等访问 | [L363](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L363) |

**MXFP4QuantizeSwizzledKernel.kernel**　原函数 461–782 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L451-L458)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-6e4ef94e856b"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | mScales[sf_offset] = Uint8(0)（L516） | [L480](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L480) |
| <a id="pdl-window-28a73c669925"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mScales[sf_offset] = Uint8(0)（L774） | 该函数此侧未另见显式 copy/store 等访问 | [L782](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L782) |

</details>

<details>
<summary>flashinfer/quantization/kernels/mxfp8_quantize.py</summary>

**MXFP8QuantizeLinearKernel.kernel**　原函数 221–330 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L211-L218)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-512023a583ac"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | mScales[sf_idx] = scale_ue8m0（L324） | [L233](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L233) |
| <a id="pdl-window-572913f1393f"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mScales[sf_idx] = scale_ue8m0（L324） | 该函数此侧未另见显式 copy/store 等访问 | [L330](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L330) |

**MXFP8QuantizeSwizzledKernel.kernel**　原函数 439–731 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L429-L436)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-259992d0da3e"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | mScales[sf_offset] = Uint8(0)（L488） | [L458](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L458) |
| <a id="pdl-window-d3302cf594d3"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mScales[sf_offset] = Uint8(0)（L722） | 该函数此侧未另见显式 copy/store 等访问 | [L731](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L731) |

</details>

<details>
<summary>flashinfer/quantization/kernels/nvfp4_quantize.py</summary>

**NVFP4QuantizeLinearKernel.kernel**　原函数 208–288 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L198-L205)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-67e5995b33dc"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | mScales[sf_offset] = scale_fp8（L276） | [L228](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L228) |
| <a id="pdl-window-932bdeb31075"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mScales[sf_offset] = scale_fp8（L276） | 该函数此侧未另见显式 copy/store 等访问 | [L288](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L288) |

**NVFP4QuantizeSwizzledKernel.kernel**　原函数 385–584 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L375-L382)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-46852f02a69f"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | mScales[sf_offset] = Uint8(0)（L433） | [L405](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L405) |
| <a id="pdl-window-659cdfc8c7d3"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mScales[sf_offset] = Uint8(0)（L575） | 该函数此侧未另见显式 copy/store 等访问 | [L584](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L584) |

**NVFP4QuantizePerTokenKernel.kernel**　原函数 702–796 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L690-L699)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-457b7a1a892b"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | mPerTokenScale[row_idx] = per_token_scale（L753） | [L715](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L715) |
| <a id="pdl-window-80771d05500b"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mScales[sf_offset] = Uint8(0)（L792） | 该函数此侧未另见显式 copy/store 等访问 | [L796](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L796) |

**NVFP4QuantizeTMAKernel.kernel**　原函数 1064–1322 行。同类可定位的宿主 launch 参数为 use_pdl=self.enable_pdl。 [宿主调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1038-L1061)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-76cf0695bf75"></a>等待上游 | cutlass.const_expr(self.enable_pdl) | 该函数此侧未另见显式 copy/store 等访问 | cute.copy（完整操作数见 L1162）（L1162） | [L1087](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1087) |
| <a id="pdl-window-ef7ed09f0cf1"></a>允许后续 grid 提前发起 | cutlass.const_expr(self.enable_pdl) | mScales[sf_offset] = Uint8(0)（L1316） | 该函数此侧未另见显式 copy/store 等访问 | [L1322](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1322) |

</details>

<details>
<summary>quack/gemm_sm100.py</summary>

**GemmSm100.kernel**　原函数 852–1690 行。同类可定位的宿主 launch 参数为 use_pdl=self.use_pdl。 [宿主调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L811-L847)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-4b7c7ba5fb72"></a>等待上游 | warp_idx &gt;= self.ab_load_warp_id and warp_idx &lt; self.ab_load_warp_id + self.num_ab_load_warps ∧ const_expr(self.use_pdl) | 该函数此侧未另见显式 copy/store 等访问 | a_prefetch_pipeline.consumer_wait(a_prefetch_consumer_state)（L1156） | [L1046](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1046) |
| <a id="pdl-window-9b82bafe2854"></a>等待上游 | const_expr(self.is_persistent or self.gather_A) ∧ warp_idx == self.scheduler_warp_id ∧ const_expr(self.use_pdl) | a_prefetch_pipeline.consumer_release(a_prefetch_consumer_state)（L1171） | tApAIdx_m[0, m] = tAcAIdx[0, m] &lt; m_limit（L1314） | [L1267](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1267) |
| <a id="pdl-window-ffa7fbabc385"></a>等待上游 | warp_idx == self.epi_load_warp_id ∧ const_expr(self.use_pdl and has_epi_load) | a_prefetch_pipeline.producer_commit(a_prefetch_producer_state)（L1352） | epi_pipeline.producer_commit(epi_producer_state)（L1413） | [L1364](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1364) |
| <a id="pdl-window-859cc29a1c83"></a>允许后续 grid 提前发起 | warp_idx == self.mma_warp_id ∧ const_expr(self.use_pdl) | epi_pipeline.producer_commit(epi_producer_state)（L1413） | acc_pipeline.consumer_wait(acc_consumer_state)（L1614） | [L1551](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1551) |

</details>

<details>
<summary>quack/gemm_sm90.py</summary>

**GemmSm90.kernel**　原函数 527–954 行。同类可定位的宿主 launch 参数为 use_pdl=self.use_pdl。 [宿主调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L496-L522)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-8a0a6bd0f883"></a>等待上游 | warp_idx &gt;= self.ab_load_warp_id ∧ warp_idx &gt;= self.ab_load_warp_id and warp_idx &lt; self.ab_load_warp_id + self.num_ab_load_warps ∧ const_expr(self.use_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L659](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L659) |
| <a id="pdl-window-aecabfb66a44"></a>允许后续 grid 提前发起 | warp_idx &lt; self.ab_load_warp_id ∧ const_expr(self.use_pdl) | 该函数此侧未另见显式 copy/store 等访问 | 该函数此侧未另见显式 copy/store 等访问 | [L949](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L949) |

</details>

<details>
<summary>src/ffpa_attn/cute/_bwd_preprocess.py</summary>

**FFPAAttnBwdPreprocess.kernel**　原函数 228–364 行。同类可定位的宿主 launch 参数为 use_pdl=self.use_pdl。 [宿主调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L206-L225)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-293d63424bf5"></a>允许后续 grid 提前发起 | work_tile.is_valid_tile ∧ const_expr(self.use_pdl) | 该函数此侧未另见显式 copy/store 等访问 | tOrO.load()（L310） | [L308](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L308) |

</details>

<details>
<summary>src/ffpa_attn/cute/_dkdv_d384_sm90.py</summary>

**FFPAAttnBwdDKDVSm90SplitDD384.load**　原函数 952–1348 行。同类可定位的宿主 launch 参数为 use_pdl=self.use_pdl。 [宿主调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L607-L662)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-163e2da2f20d"></a>等待上游 | while work_tile.is_valid_tile ∧ process_tile ∧ d_pass ∈ cutlass.range_constexpr(self.num_d_passes) ∧ q_head_offset ∈ cutlass.range(self.qhead_per_kvhead, unroll=1) ∧ const_expr(self.use_pdl) | pipeline_V.producer_commit(producer_state_V)（L1109） | pipeline_A.producer_commit(producer_state_A)（L1163） | [L1138](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1138) |

</details>

<details>
<summary>src/ffpa_attn/cute/_dkdv_d512_sm90.py</summary>

**FFPAAttnBwdDKDVSm90SplitD.load**　原函数 724–980 行。同类可定位的宿主 launch 参数为 use_pdl=self.use_pdl。 [宿主调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L451-L488)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-36f43475b92b"></a>等待上游 | while work_tile.is_valid_tile ∧ process_tile ∧ d_pass ∈ cutlass.range_constexpr(self.num_d_passes) ∧ q_head_offset ∈ cutlass.range(self.qhead_per_kvhead, unroll=1) ∧ const_expr(self.use_pdl) | pipeline_V.producer_commit(producer_state_V)（L822） | pipeline_A.producer_commit(producer_state_A)（L883） | [L847](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L847) |

</details>

<details>
<summary>src/ffpa_attn/cute/_dq_d384_sm90.py</summary>

**FFPAAttnBwdDQSm90SplitDD384.load**　原函数 856–1172 行。同类可定位的宿主 launch 参数为 use_pdl=self.use_pdl。 [宿主调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L538-L585)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-62995eed8e7f"></a>等待上游 | while work_tile.is_valid_tile ∧ const_expr(self.use_pdl) | 该函数此侧未另见显式 copy/store 等访问 | pipeline_QdO.producer_commit(producer_state_QdO)（L973） | [L944](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L944) |

</details>

<details>
<summary>src/ffpa_attn/cute/_dq_d512_sm90.py</summary>

**FFPAAttnBwdDQSm90SplitD.load**　原函数 740–998 行。同类可定位的宿主 launch 参数为 use_pdl=self.use_pdl。 [宿主调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L463-L500)

| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |
|---|---|---|---|---|
| <a id="pdl-window-f29c936af21c"></a>等待上游 | while work_tile.is_valid_tile ∧ const_expr(self.use_pdl) | 该函数此侧未另见显式 copy/store 等访问 | pipeline_QdO.producer_commit(producer_state_QdO)（L855） | [L810](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L810) |

</details>

