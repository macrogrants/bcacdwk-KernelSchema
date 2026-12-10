# PORTABLE · 输入与测试条件（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e019afd258032"></a> `PackGQA.load_Q`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L160)

<a id="rule-a3dabe57095d5"></a> `PackGQA.load_Q`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L138)

<a id="rule-e5ed7db8b6e5d"></a> `PackGQA.store_LSE`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L203)

<a id="rule-ae533de4aa367"></a> `PackGQA.store_LSE`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L203)

<a id="rule-656ba0d3f8fd1"></a> `PackGQA.store_LSE`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L186)

<a id="rule-0a0648596c598"></a> `PackGQA.store_LSE`。断言要求 `cute.size(tLSErLSE)` 不超过 `threads_per_row`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L204)

<a id="rule-8dcea58ab048a"></a> `PackGQA.store_LSE`。断言要求 `cute.size(tLSErLSE)` 不超过 `threads_per_row`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L204)

<a id="rule-623b77be0e27b"></a> `PackGQA.store_LSE`。断言要求 `cute.size(tLSErLSE)` 不超过 `threads_per_row`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L187)

<a id="rule-b5845c41b371d"></a> `PackGQA.store_LSE`。断言要求 `cute.size(tLSErLSE)` 等于 `cute.size(taccOcO_row)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L201)

<a id="rule-8a75da724f132"></a> `PackGQA.store_LSE`。断言要求 `cute.size(tLSErLSE)` 等于 `cute.size(taccOcO_row)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L201)

<a id="rule-2e713adb599f0"></a> `PackGQA.store_LSE`。断言要求 `cute.size(tLSErLSE)` 等于 `cute.size(taccOcO_row)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L184)

<a id="rule-a3d05a03dd3cb"></a> `PackGQA.store_O`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L239)

<a id="rule-b98a973bae0af"></a> `PackGQA.store_O`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L239)

<a id="rule-b0ea7f81dcbcc"></a> `PackGQA.store_O`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L226)

<a id="rule-926c5003c1136"></a> `PagedKVManager.create`。断言要求 `cute.arch.WARP_SIZE % gmem_threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L76)

<a id="rule-b103fcf16bb1f"></a> `PagedKVManager.create`。断言要求 `cute.arch.WARP_SIZE % gmem_threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L76)

<a id="rule-c8124aa5e6f8d"></a> `PagedKVManager.create`。断言要求 `gmem_k_block_size % async_copy_elems` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L74)

<a id="rule-b9d07552cc01e"></a> `PagedKVManager.create`。断言要求 `gmem_k_block_size % async_copy_elems` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L74)

<a id="rule-31b72bedc5d58"></a> `PagedKVManager.load_KV`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L211)

<a id="rule-a7b9820591bac"></a> `PagedKVManager.load_KV`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L174)

<a id="rule-8778bcc4b83f5"></a> `PersistentDenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L521)

<a id="rule-bef720e7a06a6"></a> `PersistentDenseGemmKernel.is_valid`。返回 `False` 的分支条件为 `mma_m // (2 if self.use_2cta_instrs else 1)` 不属于 `[64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L363)

<a id="rule-600fb93ca4b6f"></a> `PersistentDenseGemmKernel.is_valid`。返回 `False` 的分支条件为 `self.cluster_shape_mn[0] % (2 if self.use_2cta_instrs else 1)` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L365)

<a id="rule-64209af437fc5"></a> `PersistentDenseGemmKernel.is_valid`。返回 `False` 的分支条件为 （`self.cluster_shape_mn[0]` 等于 `4`） 且 （`self.cluster_shape_mn[1]` 等于 `4`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L367)

<a id="rule-b724f62ad8155"></a> `PipelineTmaCpAsyncUmma.create`。抛出 `TypeError` 的分支条件为 以下条件不成立（`isinstance(barrier_storage, cute.Pointer)`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L636)

<a id="rule-e1132ed1e7700"></a> `RMSNorm.__call__`。断言要求 `mX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L115)

<a id="rule-13388713ebe04"></a> `RMSNormBackward.__call__`。断言要求 `mX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L642)

<a id="rule-33ced711b3f2f"></a> `RMSNormBackward.__init__`。抛出 `ValueError` 的分支条件为 （`self.N` 大于 `128 * 1024`） 且 （`self.dtype.width` 至少为 `32`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L610)

<a id="rule-e42380833232b"></a> `RMSNormFP4QuantKernel.__init__`。断言要求 `block_size` 属于 `(16, 32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L113)

<a id="rule-bb471783bdf4b"></a> `RMSNormFP4QuantKernel.__init__`。断言要求 `self.scale_format` 属于 `('e4m3', 'ue8m0')`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L114)

<a id="rule-6354514e6fcec"></a> `RMSNormFP4QuantKernel._compute_cluster_n`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L160)

<a id="rule-4956c31ef6f5b"></a> `ReductionBase._get_tiled_copy`。断言要求 `num_threads % cute.arch.WARP_SIZE` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L46)

<a id="rule-d6285e26530b8"></a> `ReductionBase._get_tiled_copy`。断言要求 `self.N % vecsize` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L43)

<a id="rule-e4f944b0c661b"></a> `RmsFinalReduce.__call__`。断言要求 `mX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L55)

<a id="rule-37f51dea94520"></a> `RotaryKernel.__call__`。断言要求 `cute.rank(mX)` 等于 `3 if const_expr(self.is_varlen) else 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L101)

<a id="rule-ca76d2e2550ee"></a> `RotaryKernel.__call__`。断言要求 `mCos.element_type` 等于 `mSin.element_type`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L61)

<a id="rule-34a38253f1a1e"></a> `RotaryKernel.__call__`。断言要求 `mCos.shape[1] * 2` 等于 `self.dim`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L63)

<a id="rule-096257157f113"></a> `RotaryKernel.__call__`。断言要求 `mCos.shape[1]` 等于 `mSin.shape[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L62)

<a id="rule-0574b53575124"></a> `RotaryKernel.__call__`。断言要求 `mO.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L60)

<a id="rule-2861d38543502"></a> `RotaryKernel.__call__`。断言要求 `mX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L59)

<a id="rule-aa61425822d1b"></a> `RotaryKernel.__call__`。断言要求 `tiler_mn[0] % (self.num_threads // threads_per_row_cs)` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L93)

<a id="rule-6e055bcb40e6d"></a> `RotaryKernel.__call__`。分支 `非（const_expr(not self.interleaved)）`。断言要求 `128 // mCos.element_type.width % vecsize_cs` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L76)

<a id="rule-0d77a2fa5e17b"></a> `RotaryKernel.kernel`。分支 `非（const_expr(not self.interleaved)）`。断言要求 `cute.size(tCrX_f32.shape)` 等于 `cute.size(rCos) * 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L270)

<a id="rule-2ce022d171ede"></a> `RowVecReduce.end_loop`。分支 `const_expr(epi_coord[0] == epi_tile_shape[0] - 1)`。断言要求 `lanes_in_M` 等于 `1 << int(math.log2(lanes_in_M))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1026)

<a id="rule-a52d8dacffdfc"></a> `RowVecReduce.end_loop`。分支 `const_expr(epi_coord[0] == epi_tile_shape[0] - 1)；const_expr(lanes_in_N > 1)`。断言要求 `lane_layout_MN.stride[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1030)

<a id="rule-56f2c540817f0"></a> `SeqlenInfoQK.offset_batch_Q`。分支 `非（const_expr(not ragged)）；非（const_expr(cute.rank(mQ.shape[0]) == 1)）`。断言要求 `cute.rank(mQ.shape[0])` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/seqlen_info.py#L162)

<a id="rule-8898a626bbf4e"></a> `SeqlenInfoQK.offset_batch_Q`。分支 `非（const_expr(not ragged)）；非（const_expr(cute.rank(mQ.shape[0]) == 1)）`。断言要求 `cute.rank(mQ.shape[0])` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L177)

<a id="rule-9ed222d106060"></a> `SeqlenInfoQK.offset_batch_Q`。分支 `非（const_expr(not ragged)）；非（const_expr(cute.rank(mQ.shape[0]) == 1)）`。断言要求 `cute.rank(mQ.shape[0])` 等于 `2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/seqlen_info.py#L166)

<a id="rule-1e51edcb11282"></a> `SingleTileLPTBwdScheduler.to_underlying_arguments`。断言要求 `scheduling_mode` 等于 `SchedulingMode.STATIC`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L717)

<a id="rule-103d99a2cb0ad"></a> `SingleTileLPTScheduler.Params.create`。断言要求 `scheduling_mode` 属于 `(SchedulingMode.STATIC, SchedulingMode.CLC)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L423)

<a id="rule-d5309f452012c"></a> `SingleTileScheduler.get_grid_shape`。断言要求 `params.cluster_shape_mn[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L235)

<a id="rule-877c0eb053e14"></a> `SingleTileScheduler.get_grid_shape`。断言要求 `params.cluster_shape_mn[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L113)

<a id="rule-e91e5c1a763ec"></a> `SingleTileScheduler.to_underlying_arguments`。断言要求 `scheduling_mode` 等于 `SchedulingMode.STATIC`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L211)

<a id="rule-239dd03fdf035"></a> `SingleTileVarlenScheduler.Params.create`。断言要求 `args.cluster_shape_mn[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L831)

<a id="rule-b55d3bc903efc"></a> `SingleTileVarlenScheduler.Params.create`。断言要求 `args.cluster_shape_mn[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L539)

<a id="rule-fe09dbaa67d52"></a> `SingleTileVarlenScheduler.Params.create`。断言要求 `scheduling_mode` 属于 `(SchedulingMode.STATIC, SchedulingMode.CLC)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L816)

<a id="rule-902e134023ff8"></a> `SingleTileVarlenScheduler.Params.create`。断言要求 （`args.mCuSeqlensQ` 对象不同于 `None`） 或 （`args.mSeqUsedQ` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L828)

<a id="rule-727c8ee34ac05"></a> `SingleTileVarlenScheduler.Params.create`。断言要求 （`args.mCuSeqlensQ` 对象不同于 `None`） 或 （`args.mSeqUsedQ` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L536)

<a id="rule-f88f53e132d10"></a> `SingleTileVarlenScheduler.Params.create`。断言要求 （`args.mCuSeqlensQ` 对象不同于 `None`） 或 （`args.mSeqUsedQ` 对象不同于 `None`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L540)

<a id="rule-e7b4c634c73eb"></a> `SingleTileVarlenScheduler._get_num_m_blocks`。分支 `非（cutlass.const_expr(params.mSeqUsedQ is not None)）`。断言要求 `params.mCuSeqlensQ` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L934)

<a id="rule-b6e8c5127b043"></a> `SingleTileVarlenScheduler._get_num_m_blocks`。分支 `非（cutlass.const_expr(params.mSeqUsedQ is not None)）`。断言要求 `params.mCuSeqlensQ` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L598)

<a id="rule-4a36e5884603c"></a> `SingleTileVarlenScheduler._get_num_m_blocks`。分支 `非（cutlass.const_expr(params.mSeqUsedQ is not None)）`。断言要求 `params.mCuSeqlensQ` 对象不同于 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L614)

<a id="rule-cd535cce1b93e"></a> `Sm100FmhaStaticTileScheduler.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `10`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1363)

<a id="rule-75d47476ea0b2"></a> `Softmax.__call__`。断言要求 `mX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L73)

<a id="rule-2cbea42a9d379"></a> `Softmax.finalize`。分支 `cutlass.const_expr(sink_val is not None and isinstance(sink_val, cute.Tensor))`。断言要求 `cute.size(sink_val)` 等于 `cute.size(self.row_sum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L198)

<a id="rule-268f556889a35"></a> `Softmax.finalize`。分支 `cutlass.const_expr(sink_val is not None and isinstance(sink_val, cute.Tensor))`。断言要求 `cute.size(sink_val)` 等于 `cute.size(self.row_sum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L124)

<a id="rule-ecfff44591f06"></a> `Softmax.finalize`。分支 `cutlass.const_expr(sink_val is not None and isinstance(sink_val, cute.Tensor))`。断言要求 `cute.size(sink_val)` 等于 `cute.size(self.row_sum)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L133)

<a id="rule-753e75a39475d"></a> `Softmax.rescale_O`。断言要求 `cute.size(row_scale)` 等于 `cute.size(acc_O_mn, mode=[0])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L238)

<a id="rule-aeda3edfe6823"></a> `Softmax.rescale_O`。断言要求 `cute.size(row_scale)` 等于 `cute.size(acc_O_mn, mode=[0])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L164)

<a id="rule-2f9d9436db506"></a> `Softmax.rescale_O`。断言要求 `cute.size(row_scale)` 等于 `cute.size(acc_O_mn, mode=[0])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L174)

<a id="rule-503ff1110778e"></a> `SoftmaxBackward.__call__`。断言要求 `mdY.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L261)

<a id="rule-2aecbd8e16468"></a> `SoftmaxRole.run`。断言要求 `self.o_dtype` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L480)

<a id="rule-f00c3f3c56ca9"></a> `SoftmaxRole.softmax_epilog`。断言要求 `self.epi_tile` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L385)

<a id="rule-c9a754611efb7"></a> `SoftmaxRole.softmax_epilog`。断言要求 `self.o_dtype` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L384)

<a id="rule-2fa6c13851577"></a> `SoftmaxRole.step`。断言要求 `self.o_dtype` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L142)

<a id="rule-364b2a79ea1ef"></a> `SoftmaxRole.step`。断言要求 `self.q_dtype` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L141)

<a id="rule-6b5e6cd567ef7"></a> `SoftmaxSm100.apply_exp2_convert`。断言要求 `cute.size(acc_S_row) % frg_tile` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L360)

<a id="rule-c1364bdd73f4a"></a> `SoftmaxSm100.apply_exp2_convert`。断言要求 `cute.size(acc_S_row) % frg_tile` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L250)

<a id="rule-0db1276a89772"></a> `SoftmaxSm100.apply_exp2_convert`。断言要求 `cute.size(acc_S_row.shape) % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L356)

<a id="rule-f9f9671d41f85"></a> `SoftmaxSm100.apply_exp2_convert`。断言要求 `cute.size(acc_S_row.shape) % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L246)

<a id="rule-4a51412d7b587"></a> `SoftmaxSm100.apply_exp2_convert`。断言要求 `frg_tile % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L358)

<a id="rule-ed92788827c23"></a> `SoftmaxSm100.apply_exp2_convert`。断言要求 `frg_tile % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L248)

<a id="rule-48bb893a8a8a2"></a> `SoftmaxSm100.scale_apply_exp2_convert`。断言要求 `cute.size(acc_S_row) % frg_tile` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L419)

<a id="rule-33808ce81ef0f"></a> `SoftmaxSm100.scale_apply_exp2_convert`。断言要求 `cute.size(acc_S_row) % frg_tile` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L309)

<a id="rule-c64e5679211a2"></a> `SoftmaxSm100.scale_apply_exp2_convert`。断言要求 `cute.size(acc_S_row.shape) % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L398)

<a id="rule-66dcd7895de6c"></a> `SoftmaxSm100.scale_apply_exp2_convert`。断言要求 `cute.size(acc_S_row.shape) % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L288)

<a id="rule-31b17c03a40f1"></a> `SoftmaxSm100.scale_apply_exp2_convert`。断言要求 `frg_tile % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L417)

<a id="rule-4b77ef074b5e3"></a> `SoftmaxSm100.scale_apply_exp2_convert`。断言要求 `frg_tile % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L307)

<a id="rule-a26780e7ae1ed"></a> `SoftmaxSm100.scale_subtract_rowmax`。断言要求 `cute.size(acc_S_row.shape) % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L336)

<a id="rule-b1c6c0bd2e642"></a> `SoftmaxSm100.scale_subtract_rowmax`。断言要求 `cute.size(acc_S_row.shape) % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L228)

<a id="rule-7ec6570b52ef2"></a> `StaticPersistentTileScheduler.to_underlying_arguments`。断言要求 `scheduling_mode` 等于 `SchedulingMode.STATIC`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L322)

<a id="rule-b4c47612b7d30"></a> `TailDirectStorePlan.build`。断言要求 `all((is_value == (i % 2 == 0) for i, (is_value, _, _) in enumerate(runs)))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L271)

<a id="rule-b2908698e3f50"></a> `TailDirectStorePlan.build`。断言要求 `cls.is_feasible(log_n, order, bit_shift, log_copy_vecsize, dtype_width)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L260)

<a id="rule-8939b73a84afd"></a> `TailDirectStorePlan.build`。断言要求 `order_offset` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L274)

<a id="rule-a1a34e3eeb7a4"></a> `TailDirectStorePlan.is_feasible`。返回 `False` 的分支条件为 `any((bit not in lane_thread_bits for bit in warp_thread_bits))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L242)

<a id="rule-388cd7c201e2a"></a> `TailDirectStorePlan.is_feasible`。返回 `False` 的分支条件为 `log_copy_vecsize` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L230)

<a id="rule-9da97e7d49ea3"></a> `TailDirectStorePlan.is_feasible`。返回 `False` 的分支条件为 `value_store_bits[:log_copy_vecsize]` 不等于 `vector_bits`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L240)

<a id="rule-dc47347d3bf4b"></a> `TensorMapManagerSm90.update_tensormap_shape`。分支 `is_manager_warp；非（const_expr(self.tensormap_update_mode == TensorMapUpdateMode.SMEM)）`。断言要求 `len(shapes)` 等于 `len(orders)` 等于 `len(tensormap_gmem_ptr)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tensormap_manager.py#L97)

<a id="rule-bc7667fd45055"></a> `TensorSpec.smem_T`。断言要求 `self.smem` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L365)

<a id="rule-48f58caf7cb65"></a> `TensorSpec.smem_layout`。断言要求 以下条件不成立（`self.in_rmem`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L291)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
