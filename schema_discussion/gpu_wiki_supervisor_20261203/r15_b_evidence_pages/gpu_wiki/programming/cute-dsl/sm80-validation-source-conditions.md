# SM80 · 输入与测试条件

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ed2281115802d"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE_type is not Float32 or mD_type is not Float32)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L132)

<a id="rule-ce5719c985f4d"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mQ_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L130)

<a id="rule-a34974d413057"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mdK_type != self.dkdv_storage_dtype or mdV_type != self.dkdv_storage_dtype)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L136)

<a id="rule-f6f3ad1d73366"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(not mQ_type == mK_type == mV_type == mdO_type)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L128)

<a id="rule-f06d21c976ef1"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L140)

<a id="rule-a22da28f6075d"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L89)

<a id="rule-1eab23f54a837"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 `head_dim` 不等于 `head_dim_v`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L95)

<a id="rule-ab14d1b9cc954"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L102)

<a id="rule-8972738a94d49"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 （`dkdv_storage_dtype` 对象不同于 `None`） 且 （`dkdv_storage_dtype` 不属于 `(dtype, cutlass.Float32)`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L93)

<a id="rule-54c1909b0fc03"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 （`head_dim` 小于 `dense_min_supported_head_dim()`） 或 （`head_dim` 大于 `1024`） 或 （`head_dim % d_chunk` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L98)

<a id="rule-14514a873040a"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 （`num_stages_Q` 小于 `1`） 或 （`num_stages_dO` 小于 `1`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L104)

<a id="rule-385bf88a05c1e"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 （`tile_m % 16` 不等于 `0`） 或 （`tile_n % 16` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L100)

<a id="rule-763b526097ffe"></a> `FFPAAttnBwdDQSm80SplitDGeneric._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE_type is not Float32 or mD_type is not Float32)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L118)

<a id="rule-72d1d5d2fdda3"></a> `FFPAAttnBwdDQSm80SplitDGeneric._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mQ_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L116)

<a id="rule-57ea921964431"></a> `FFPAAttnBwdDQSm80SplitDGeneric._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mdQ_type != mQ_type)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L120)

<a id="rule-a759c0dcb17da"></a> `FFPAAttnBwdDQSm80SplitDGeneric._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(not mQ_type == mK_type == mV_type == mdO_type)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L114)

<a id="rule-268556b691151"></a> `FFPAAttnBwdDQSm80SplitDGeneric._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L121)

<a id="rule-c83e41936e80d"></a> `FFPAAttnBwdDQSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L81)

<a id="rule-6471af4d38a58"></a> `FFPAAttnBwdDQSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 `head_dim` 不等于 `head_dim_v`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L83)

<a id="rule-0558d178245df"></a> `FFPAAttnBwdDQSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L90)

<a id="rule-8c2c8210395c5"></a> `FFPAAttnBwdDQSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 （`head_dim` 小于 `dense_min_supported_head_dim()`） 或 （`head_dim` 大于 `1024`） 或 （`head_dim % d_chunk` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L86)

<a id="rule-694971b9ac6fa"></a> `FFPAAttnBwdDQSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 （`num_stages_Q` 小于 `1`） 或 （`num_stages_dO` 小于 `1`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L92)

<a id="rule-8a0e884b9f070"></a> `FFPAAttnBwdDQSm80SplitDGeneric.can_implement`。返回 `False` 的分支条件为 （`tile_m % 16` 不等于 `0`） 或 （`tile_n % 16` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L88)

<a id="rule-335e8731b0534"></a> `FFPAAttnFwdSm80SplitD._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensK_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L208)

<a id="rule-6281160df7fa2"></a> `FFPAAttnFwdSm80SplitD._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensQ_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L206)

<a id="rule-85bf3ca14629e"></a> `FFPAAttnFwdSm80SplitD._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE_type not in [None, Float32])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L204)

<a id="rule-8e7e7d7af38b4"></a> `FFPAAttnFwdSm80SplitD._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mQ_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L202)

<a id="rule-2aa6455390e2d"></a> `FFPAAttnFwdSm80SplitD._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(not mQ_type == mK_type == mV_type == mO_type)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L200)

<a id="rule-cd54555ba490e"></a> `FFPAAttnFwdSm80SplitD._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L209)

<a id="rule-88fe8f31a4d28"></a> `FFPAAttnFwdSm80SplitD.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L166)

<a id="rule-a4f6e30aa7919"></a> `FFPAAttnFwdSm80SplitD.can_implement`。返回 `False` 的分支条件为 `head_dim_v % d_chunk` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L173)

<a id="rule-f41645e4f3ddb"></a> `FFPAAttnFwdSm80SplitD.can_implement`。返回 `False` 的分支条件为 `head_dim` 不等于 `head_dim_v`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L168)

<a id="rule-4b72f8092537f"></a> `FFPAAttnFwdSm80SplitD.can_implement`。返回 `False` 的分支条件为 `num_stages` 小于 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L179)

<a id="rule-ce001f912adc8"></a> `FFPAAttnFwdSm80SplitD.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L177)

<a id="rule-2c2e798835566"></a> `FFPAAttnFwdSm80SplitD.can_implement`。返回 `False` 的分支条件为 （`head_dim` 小于 `dense_min_supported_head_dim()`） 或 （`head_dim` 大于 `1024`） 或 （`head_dim % d_chunk` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L171)

<a id="rule-423c894320381"></a> `FFPAAttnFwdSm80SplitD.can_implement`。返回 `False` 的分支条件为 （`tile_n % 16` 不等于 `0`） 或 （`tile_m % 16` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L175)

<a id="rule-1024a1792d170"></a> `FFPAAttnSm80SplitDPersistQ._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensK_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1098)

<a id="rule-3f7c6fb1d85ce"></a> `FFPAAttnSm80SplitDPersistQ._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensQ_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1096)

<a id="rule-447b3a3f430c9"></a> `FFPAAttnSm80SplitDPersistQ._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE_type not in [None, Float32])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1094)

<a id="rule-062de3516beca"></a> `FFPAAttnSm80SplitDPersistQ._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mQ_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1092)

<a id="rule-191c5e5f0c58c"></a> `FFPAAttnSm80SplitDPersistQ._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(not mQ_type == mK_type == mV_type == mO_type)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1090)

<a id="rule-48ec46db2f099"></a> `FFPAAttnSm80SplitDPersistQ._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1099)

<a id="rule-84ed1023967b9"></a> `FFPAAttnSm80SplitDPersistQ.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1056)

<a id="rule-cff86f542871e"></a> `FFPAAttnSm80SplitDPersistQ.can_implement`。返回 `False` 的分支条件为 `head_dim_v % d_chunk` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1063)

<a id="rule-610941e9de68b"></a> `FFPAAttnSm80SplitDPersistQ.can_implement`。返回 `False` 的分支条件为 `head_dim` 不等于 `head_dim_v`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1058)

<a id="rule-a97872093a877"></a> `FFPAAttnSm80SplitDPersistQ.can_implement`。返回 `False` 的分支条件为 `num_stages` 小于 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1069)

<a id="rule-121263f261b73"></a> `FFPAAttnSm80SplitDPersistQ.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1067)

<a id="rule-a973005f86c85"></a> `FFPAAttnSm80SplitDPersistQ.can_implement`。返回 `False` 的分支条件为 （`head_dim` 小于 `dense_min_supported_head_dim()`） 或 （`head_dim` 大于 `1024`） 或 （`head_dim % d_chunk` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1061)

<a id="rule-f3da6e818ffd6"></a> `FFPAAttnSm80SplitDPersistQ.can_implement`。返回 `False` 的分支条件为 （`tile_n % 16` 不等于 `0`） 或 （`tile_m % 16` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1065)

<a id="rule-b8fdf5ad2cca6"></a> `GemmSm80.__init__`。抛出 `ValueError` 的分支条件为 `(非（len(tile_shape_mnk) == 3）) and (非（len(tile_shape_mnk) == 2）)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L72)

<a id="rule-7c4b44058b237"></a> `GemmSm80.__init__`。抛出 `ValueError` 的分支条件为 `arch` 不属于 `self._supported_archs`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L47)

<a id="rule-5bb0cbd4bf613"></a> `GemmSm80.__init__`。抛出 `ValueError` 的分支条件为 `self.num_warps` 不属于 `(4, 8)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L85)

<a id="rule-7ea79484fae55"></a> `GemmSm80.__init__`。抛出 `ValueError` 的分支条件为 （`tile_k` 不超过 `0`） 或 （`tile_k % self.mma_inst_mnk[2]` 不等于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L76)

<a id="rule-980fba475fd8c"></a> `GemmSm80.__init__`。抛出 `ValueError` 的分支条件为 （`tile_m % 16` 不等于 `0`） 或 （`tile_n % 16` 不等于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L74)

<a id="rule-39c9c34df55af"></a> `GemmSm80.__init__`。断言要求 `cluster_shape_mnk` 等于 `(1, 1, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L61)

<a id="rule-f378b49385028"></a> `GemmSm80.__init__`。断言要求 以下条件不成立（`pingpong`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L60)

<a id="rule-89a31cded4a6f"></a> `_cute_large_d_available`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L17)

<a id="rule-887966cb45a28"></a> `_ffpa_attn_backward_sm80`。抛出 `NotImplementedError` 的分支条件为 `local`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L504)

<a id="rule-52372e581dd0f"></a> `_ffpa_attn_backward_sm80`。抛出 `NotImplementedError` 的分支条件为 `softcap` 不等于 `0.0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L499)

<a id="rule-7ed03ffb95e10"></a> `_ffpa_attn_backward_sm80`。抛出 `TypeError` 的分支条件为 `(非（dk is None）) and (dk.dtype not in (k.dtype, torch.float32))`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L548)

<a id="rule-ec66077828de2"></a> `_ffpa_attn_backward_sm80`。抛出 `TypeError` 的分支条件为 `(非（dv is None）) and (dv.dtype not in (v.dtype, torch.float32))`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L558)

<a id="rule-fa9a6cb26f525"></a> `_ffpa_attn_backward_sm80`。抛出 `ValueError` 的分支条件为 （（`cu_seqlens_q` 对象不同于 `None`） 或 （`cu_seqlens_k` 对象不同于 `None`）） 且 （（`cu_seqlens_q` 对象是 `None`） 或 （`cu_seqlens_k` 对象是 `None`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L567)

<a id="rule-4bc0822ffc5f6"></a> `_ffpa_attn_forward_sm80`。抛出 `NotImplementedError` 的分支条件为 `pack_gqa`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm80.py#L152)

<a id="rule-93bd3bfb3c9a3"></a> `_ffpa_attn_forward_sm80`。抛出 `NotImplementedError` 的分支条件为 `unsupported`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm80.py#L145)

<a id="rule-e061b6ebc6e1a"></a> `_ffpa_attn_forward_sm80`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`KernelClass.can_implement(dtype, head_dim, head_dim_v, SM80_FWD_TILE_M, SM80_FWD_TILE_N, actual_num_stages, SM80_FWD_NUM_THREADS, causal, smem_capacity_arch=smem_capacity_arch, d_chunk=actual_d_chunk)`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm80.py#L321)

<a id="rule-75ba1eb1389c2"></a> `test_sm80_cutedsl_dense_autograd_matches_sdpa`。测试把 `'D'` 轮换为 `[320, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L86)

<a id="rule-4cfca4a6669c2"></a> `test_sm80_cutedsl_dkdv_fp32_buffer_matches_sdpa`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L127)

<a id="rule-e65242e5483d5"></a> `test_sm80_cutedsl_forward_matches_sdpa`。测试把 `'D'` 轮换为 `[320, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L41)

<a id="rule-55f17cf34dcb4"></a> `test_sm80_cutedsl_forward_matches_sdpa`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L40)

<a id="rule-0efea8cfa8ac1"></a> `test_sm80_cutedsl_forward_matches_sdpa`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L39)

[返回SM80 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-4df04178c)
