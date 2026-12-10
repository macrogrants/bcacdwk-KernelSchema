# PORTABLE · 返回与资源条件

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-e1115384298036"></a> `CuteDslMoEInputsHelper.generate_token_selected_experts`。`CuteDslMoEInputsHelper.generate_token_selected_experts` 将 `token_selected_experts.to(device=device, dtype=dtype)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/_inputs_helper.py#L171)

<a id="site-8cc8b7eae74c97"></a> `named_barrier.py`。不同 kernel 类用具名枚举分配 barrier 槽；按本文件独立类及源码顺序读，不跨类拼号。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L7)

<a id="site-991ad126a8ee69"></a> `utils/named_barrier.py`。FFPA 的前向与后向具名 barrier 枚举不同；保留各类的实际取值顺序。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L7)

<a id="site-cca1f37b804cba"></a> `NamedBarrierFwd.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L8)

<a id="site-f333b82019b566"></a> `NamedBarrierFwd.WarpSchedulerWG1`。2（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L10)

<a id="site-61642fd31ffe50"></a> `NamedBarrierFwd.WarpSchedulerWG2`。3（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L11)

<a id="site-c370c8fa5f6fec"></a> `NamedBarrierFwd.WarpSchedulerWG3`。4（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L12)

<a id="site-7e28d6d07ff26a"></a> `NamedBarrierFwd.PFull`。5（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L13)

<a id="site-9ce7bc53301883"></a> `NamedBarrierFwd.PEmpty`。6（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L14)

<a id="site-c69128b437bdc1"></a> `NamedBarrierFwd.VZero`。7（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L15)

<a id="site-425b24b5626440"></a> `NamedBarrierFwd.QueryEmpty`。8（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L16)

<a id="site-7f3f04765dd076"></a> `NamedBarrierFwd.ScaleReady`。9（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L17)

<a id="site-1d6828aaa620fe"></a> `NamedBarrierBwd.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L22)

<a id="site-2a81ba44c6fa4d"></a> `NamedBarrierBwd.WarpSchedulerWG1`。2（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L23)

<a id="site-8d91459288299e"></a> `NamedBarrierBwd.WarpSchedulerWG2`。3（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L24)

<a id="site-3e8def38d33e84"></a> `NamedBarrierBwd.WarpSchedulerWG3`。4（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L25)

<a id="site-601270080f7d2b"></a> `NamedBarrierBwd.PdS`。5（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L26)

<a id="site-9361ea847e0fa3"></a> `NamedBarrierBwd.dSFull`。6（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L29)

<a id="site-e5350b339affdd"></a> `NamedBarrierBwd.dSEmpty`。7（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L30)

<a id="site-b29d958a4fc720"></a> `NamedBarrierBwd.dQFullWG2`。8（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L31)

<a id="site-a0b23deb623ecd"></a> `NamedBarrierBwd.dQEmptyWG0`。9（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L32)

<a id="site-8b90654d29a8a8"></a> `NamedBarrierBwd.dQEmptyWG1`。10（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L33)

<a id="site-3d38a0d3484c01"></a> `NamedBarrierBwd.dQEmptyWG2`。11（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L34)

<a id="site-535abb11d3244d"></a> `NamedBarrierBwd.VTailZero`。12（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L35)

<a id="site-c47b3a9c570935"></a> `NamedBarrierBwd.PFull`。13（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L37)

<a id="site-6cfe815e8c4702"></a> `NamedBarrierBwd.PEmpty`。14（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L38)

<a id="site-bf2bcf1208a06b"></a> `NamedBarrierBwd.dSLocal`。15（enum.auto）。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/named_barrier.py#L40)

<a id="site-0b632d8576f043"></a> `MLAConfig.mma_qk_tiler`。`MLAConfig.mma_qk_tiler` 将 `(self.mma_qk_tiler_mn[0], self.mma_qk_tiler_mn[1], k)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L80)

<a id="site-b95f463dad633a"></a> `MLAConfig.mma_qk_rope_tiler`。`MLAConfig.mma_qk_rope_tiler` 将 `(self.mma_qk_tiler_mn[0], self.mma_qk_tiler_mn[1], self.rope_dim)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L85)

<a id="site-8fd58e972d1f80"></a> `MLAConfig.mma_pv_tiler`。`MLAConfig.mma_pv_tiler` 将 `(self.mma_pv_tiler_mn[0], self.mma_pv_tiler_mn[1], self.mma_qk_tiler[1] * self.mma_qk_tiler[2] // self.mma_pv_tiler_mn[1])` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L89)

<a id="site-c0cbf83b378f49"></a> `MLAConfig.iterations_qk_latent`。`MLAConfig.iterations_qk_latent` 将 `self.latent_dim // self.mma_qk_tiler[2]` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L97)

<a id="site-092912b345cc82"></a> `MLAConfig.iterations_qk_rope`。`MLAConfig.iterations_qk_rope` 将 `1 if self.is_fp8 else self.rope_dim // self.mma_qk_tiler[2]` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L102)

<a id="site-8f645581438c72"></a> `MLAConfig.iterations_pv_k`。`MLAConfig.iterations_pv_k` 将 `self.mma_qk_tiler[1] // self.mma_pv_tiler[2]` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L110)

<a id="site-3a0a7d3803284c"></a> `MLAConfig.iterations_pv_n`。`MLAConfig.iterations_pv_n` 将 `self.latent_dim // self.mma_pv_tiler[1]` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L114)

<a id="site-f0728163af5b5f"></a> `MLAConfig.tmem_o_offset`。`MLAConfig.tmem_o_offset` 将 `self.mma_s_stage * self.mma_qk_tiler[1] // self.warps_in_n` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L118)

<a id="site-6c14a5a5836b75"></a> `MLAConfig.correction_factor_offset`。`MLAConfig.correction_factor_offset` 将 `self.tmem_o_offset + self.latent_dim // self.warps_in_n` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L122)

<a id="site-33a1194d94fe2d"></a> `MLAConfig.num_compute_warps`。`MLAConfig.num_compute_warps` 将 `4` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L126)

<a id="site-bc1a1386f3e3f7"></a> `MLAConfig.per_iteration_mma_o`。`MLAConfig.per_iteration_mma_o` 将 `self.mma_o_stage > 1` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L131)

<a id="site-94ea713a626447"></a> `named_barrier.py`。不同 kernel 类用具名枚举分配 barrier 槽；按本文件独立类及源码顺序读，不跨类拼号。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L6)

<a id="site-3303b0fcb06770"></a> `NamedBarrierFwd.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L7)

<a id="site-30f3a5721fdaa9"></a> `NamedBarrierFwd.WarpSchedulerWG1`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L8)

<a id="site-1771142512842a"></a> `NamedBarrierFwd.WarpSchedulerWG2`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L9)

<a id="site-66b3c32133af87"></a> `NamedBarrierFwd.WarpSchedulerWG3`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L10)

<a id="site-8dac352a95a768"></a> `NamedBarrierFwd.PFull`。5（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L11)

<a id="site-e19a367fa4a7ff"></a> `NamedBarrierFwd.PEmpty`。6（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L12)

<a id="site-55b27d84ba4b36"></a> `NamedBarrierFwdSm100.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L16)

<a id="site-2e5877210afe43"></a> `NamedBarrierFwdSm100.TmemPtr`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L17)

<a id="site-6f50a85ac8cc06"></a> `NamedBarrierFwdSm100.SoftmaxStatsW0`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L18)

<a id="site-a61edc6b7d5400"></a> `NamedBarrierFwdSm100.SoftmaxStatsW1`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L19)

<a id="site-b4b6248dfa33c7"></a> `NamedBarrierFwdSm100.SoftmaxStatsW2`。5（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L20)

<a id="site-281ba79a24a669"></a> `NamedBarrierFwdSm100.SoftmaxStatsW3`。6（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L21)

<a id="site-46cfecf2e3f4d9"></a> `NamedBarrierFwdSm100.SoftmaxStatsW4`。7（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L22)

<a id="site-5f838c83f86760"></a> `NamedBarrierFwdSm100.SoftmaxStatsW5`。8（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L23)

<a id="site-6acbad09e1934f"></a> `NamedBarrierFwdSm100.SoftmaxStatsW6`。9（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L24)

<a id="site-0d1fcbfe8264d5"></a> `NamedBarrierFwdSm100.SoftmaxStatsW7`。10（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L25)

<a id="site-d4c9f314f07713"></a> `NamedBarrierBwd.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L29)

<a id="site-bd6d2ffe39e301"></a> `NamedBarrierBwd.WarpSchedulerWG1`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L30)

<a id="site-099f4df77a1239"></a> `NamedBarrierBwd.WarpSchedulerWG2`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L31)

<a id="site-fe4e88dd06a150"></a> `NamedBarrierBwd.WarpSchedulerWG3`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L32)

<a id="site-cf980958a0bda4"></a> `NamedBarrierBwd.PdS`。5（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L33)

<a id="site-3fe0ecaee97973"></a> `NamedBarrierBwd.dQFullWG0`。6（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L34)

<a id="site-b6717ad1d09f25"></a> `NamedBarrierBwd.dQFullWG1`。7（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L35)

<a id="site-cf0c8e47fb25bc"></a> `NamedBarrierBwd.dQFullWG2`。8（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L36)

<a id="site-0c678fd3ea8174"></a> `NamedBarrierBwd.dQEmptyWG0`。9（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L37)

<a id="site-1dd34252a6fd0e"></a> `NamedBarrierBwd.dQEmptyWG1`。10（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L38)

<a id="site-3494f9f9c2b770"></a> `NamedBarrierBwd.dQEmptyWG2`。11（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L39)

<a id="site-10c6a6a49ff33d"></a> `NamedBarrierBwdSm100.EpilogueWG1`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L43)

<a id="site-0ed7b95d9f3bfd"></a> `NamedBarrierBwdSm100.EpilogueWG2`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L44)

<a id="site-4d5dc0b1ef60d5"></a> `NamedBarrierBwdSm100.Compute`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L45)

<a id="site-b3e644b90f5b62"></a> `NamedBarrierBwdSm100.dQaccReduce`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L46)

<a id="site-ebbeea5a8ded18"></a> `NamedBarrierBwdSm100.TmemPtr`。5（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L47)

<a id="site-d20af9d0b078f3"></a> `NamedBarrierFwdSm100_MLA2CTA.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L51)

<a id="site-f0cc56c9afa1bd"></a> `NamedBarrierFwdSm100_MLA2CTA.TmemPtr`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L52)

<a id="site-78df6385b7b765"></a> `NamedBarrierFwdSm100_MLA2CTA.Cpasync`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L53)

<a id="site-29c3b8c1897922"></a> `NamedBarrierFwdSm100_MLA2CTA.Softmax`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L54)

<a id="site-361fef647b27ac"></a> `NamedBarrierFwdSm100_MLA2CTA.SoftmaxStatsFull`。5（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L55)

<a id="site-a8cfdf0a4547fb"></a> `NamedBarrierFwdSm100_MLA2CTA.SoftmaxStatsEmpty`。6（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L56)

<a id="site-14bd47622bcd0f"></a> `NamedBarrierBwdSm100_MLA2CTA.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L60)

<a id="site-eb2100ef9d3446"></a> `NamedBarrierBwdSm100_MLA2CTA.TmemPtr`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L61)

<a id="site-fdc5b07e67bf49"></a> `NamedBarrierBwdSm100_MLA2CTA.Cpasync`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L62)

<a id="site-b12e2053767f61"></a> `NamedBarrierBwdSm100_MLA2CTA.Softmax`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/named_barrier.py#L63)

<a id="site-effc8824932183"></a> `named_barrier.py`。不同 kernel 类用具名枚举分配 barrier 槽；按本文件独立类及源码顺序读，不跨类拼号。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L6)

<a id="site-0d15869bee3ee5"></a> `NamedBarrierFwd.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L7)

<a id="site-492335785a319a"></a> `NamedBarrierFwd.WarpSchedulerWG1`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L8)

<a id="site-961fdfb4c1d47c"></a> `NamedBarrierFwd.WarpSchedulerWG2`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L9)

<a id="site-7c85fc7bbbc318"></a> `NamedBarrierFwd.WarpSchedulerWG3`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L10)

<a id="site-4b5f8a81f6aac7"></a> `NamedBarrierFwd.PFull`。5（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L11)

<a id="site-1f9f23bc431673"></a> `NamedBarrierFwd.PEmpty`。6（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L12)

<a id="site-20ba37db9648e1"></a> `NamedBarrierFwdSm100.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L16)

<a id="site-fc8e62a00604ad"></a> `NamedBarrierFwdSm100.TmemPtr`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L17)

<a id="site-fc51c9adb3664e"></a> `NamedBarrierFwdSm100.SoftmaxStatsW0`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L18)

<a id="site-169e30ddda981f"></a> `NamedBarrierFwdSm100.SoftmaxStatsW1`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L19)

<a id="site-38d7905ebae6df"></a> `NamedBarrierFwdSm100.SoftmaxStatsW2`。5（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L20)

<a id="site-2bc069bd387683"></a> `NamedBarrierFwdSm100.SoftmaxStatsW3`。6（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L21)

<a id="site-c9616caa6fe8c6"></a> `NamedBarrierFwdSm100.SoftmaxStatsW4`。7（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L22)

<a id="site-9e0e1956909afb"></a> `NamedBarrierFwdSm100.SoftmaxStatsW5`。8（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L23)

<a id="site-af8e309fc84a4e"></a> `NamedBarrierFwdSm100.SoftmaxStatsW6`。9（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L24)

<a id="site-8dba11649e86f9"></a> `NamedBarrierFwdSm100.SoftmaxStatsW7`。10（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L25)

<a id="site-7adfbdfd57233d"></a> `NamedBarrierBwd.Epilogue`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L29)

<a id="site-6a23051eea0f06"></a> `NamedBarrierBwd.WarpSchedulerWG1`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L30)

<a id="site-cf62bcb9d38083"></a> `NamedBarrierBwd.WarpSchedulerWG2`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L31)

<a id="site-255ce2faa70ffd"></a> `NamedBarrierBwd.WarpSchedulerWG3`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L32)

<a id="site-870b05d931b619"></a> `NamedBarrierBwd.PdS`。5（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L33)

<a id="site-c9a980477d6e6a"></a> `NamedBarrierBwd.dQFullWG0`。6（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L34)

<a id="site-3128c3442afe13"></a> `NamedBarrierBwd.dQFullWG1`。7（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L35)

<a id="site-f5c3d5fe7b32e0"></a> `NamedBarrierBwd.dQFullWG2`。8（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L36)

<a id="site-97acceff5e8cb3"></a> `NamedBarrierBwd.dQEmptyWG0`。9（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L37)

<a id="site-4e9713ade66a63"></a> `NamedBarrierBwd.dQEmptyWG1`。10（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L38)

<a id="site-5ffd77fdf465f8"></a> `NamedBarrierBwd.dQEmptyWG2`。11（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L39)

<a id="site-c46f257b4dc58a"></a> `NamedBarrierBwdSm100.EpilogueWG1`。1（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L43)

<a id="site-e5ec26b4504e2e"></a> `NamedBarrierBwdSm100.EpilogueWG2`。2（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L44)

<a id="site-c072a3ebfadbed"></a> `NamedBarrierBwdSm100.Compute`。3（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L45)

<a id="site-cbd602c8ac79e0"></a> `NamedBarrierBwdSm100.dQaccReduce`。4（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L46)

<a id="site-fd7beb309485ef"></a> `NamedBarrierBwdSm100.TmemPtr`。5（enum.auto）。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/named_barrier.py#L47)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-827dc408d)
