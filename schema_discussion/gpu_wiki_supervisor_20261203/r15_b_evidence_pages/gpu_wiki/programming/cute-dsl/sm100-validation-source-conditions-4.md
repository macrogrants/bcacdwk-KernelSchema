# SM100 · 输入与测试条件（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-557acc6a399b4"></a> `GemmSm100.mma`。分支 `const_expr(blockscaled)`。断言要求 `all((x is not None for x in (tCtSFA, tCtSFB)))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1889)

<a id="rule-0fb88216f39ae"></a> `GemmSm100.mma`。分支 `const_expr(blockscaled)`。断言要求 `copy_s2t_sfb` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1890)

<a id="rule-ec8e8dc9741d0"></a> `TestRMSNormArchitecture.test_get_sm_version`。断言要求 `sm_version` 至少为 `70`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L58)

<a id="rule-177e6755e6ed1"></a> `TestRMSNormArchitecture.test_get_sm_version`。断言要求 `sm_version` 至少为 `70`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L57)

<a id="rule-e750559c26fa7"></a> `TestRMSNormArchitecture.test_supports_cluster`。断言要求 `supports_cluster()` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L64)

<a id="rule-4799faedfc9b0"></a> `TestRMSNormArchitecture.test_supports_cluster`。断言要求 `supports_cluster()` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L63)

<a id="rule-57be505519432"></a> `TestRMSNormClusterPath.test_cluster_path_correctness`。测试把 `'N'` 轮换为 `[32768, 65536]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L108)

<a id="rule-8d32a58d009d3"></a> `TestRMSNormClusterPath.test_cluster_path_correctness`。测试把 `'N'` 轮换为 `[32768, 65536]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L109)

<a id="rule-abf9cf991d371"></a> `TestRMSNormCorrectness.test_rmsnorm_correctness`。测试把 `'M'` 轮换为 `[1, 8, 32, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L70)

<a id="rule-77f5c476bdced"></a> `TestRMSNormCorrectness.test_rmsnorm_correctness`。测试把 `'M'` 轮换为 `[1, 8, 32, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L69)

<a id="rule-1e45836879482"></a> `TestRMSNormCorrectness.test_rmsnorm_correctness`。测试把 `'N'` 轮换为 `[256, 512, 1024, 2048, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L71)

<a id="rule-adfc23b3d691e"></a> `TestRMSNormCorrectness.test_rmsnorm_correctness`。测试把 `'N'` 轮换为 `[256, 512, 1024, 2048, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L70)

<a id="rule-d05fe56481aad"></a> `TestRMSNormCorrectness.test_rmsnorm_correctness`。测试把 `'dtype'` 轮换为 `[cutlass.Float16, cutlass.BFloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L72)

<a id="rule-1f8f42d0e1007"></a> `TestRMSNormCorrectness.test_rmsnorm_correctness`。测试把 `'dtype'` 轮换为 `[cutlass.Float16, cutlass.BFloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L71)

<a id="rule-68ff0d28f0406"></a> `TestRMSNormCorrectness.test_rmsnorm_without_weight`。测试把 `'N'` 轮换为 `[256, 1024, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L89)

<a id="rule-08aa145c9149c"></a> `TestRMSNormCorrectness.test_rmsnorm_without_weight`。测试把 `'N'` 轮换为 `[256, 1024, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L88)

<a id="rule-d6123806c9c24"></a> `TestRMSNormFloat32.test_float32_correctness`。测试把 `'N'` 轮换为 `[256, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L188)

<a id="rule-ef81935a9a4fd"></a> `TestRMSNormFloat32.test_float32_correctness`。测试把 `'N'` 轮换为 `[256, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L189)

<a id="rule-eb15d52b740d2"></a> `TestRMSNormLargeN.test_large_batch_dim`。测试把 `'M'` 轮换为 `[1024, 4096, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L139)

<a id="rule-b788abb72aa54"></a> `TestRMSNormLargeN.test_large_batch_dim`。测试把 `'M'` 轮换为 `[1024, 4096, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L141)

<a id="rule-5de10628b0719"></a> `TestRMSNormLargeN.test_large_hidden_dim`。测试把 `'N'` 轮换为 `[8192, 16384, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L125)

<a id="rule-077185a4ee401"></a> `TestRMSNormLargeN.test_large_hidden_dim`。测试把 `'N'` 轮换为 `[8192, 16384, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_rmsnorm.py#L127)

<a id="rule-3ae8015f1cd6a"></a> `_as_bshkrd_tensor`。断言要求 `cutlass.const_expr(cute.rank(tensor.layout) == 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L51)

<a id="rule-fd031d639855b"></a> `_as_bshkrd_tensor`。断言要求 `cutlass.const_expr(varlen)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L52)

<a id="rule-593baa71502f7"></a> `_as_shhb_tensor`。断言要求 `cutlass.const_expr(cute.rank(tensor.layout) == 2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L87)

<a id="rule-6c7bbb344dcbe"></a> `_as_shhb_tensor`。断言要求 `cutlass.const_expr(varlen)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L88)

<a id="rule-b86d5dc4efdcc"></a> `_layout_type`。抛出 `ValueError` 的分支条件为 （`M` 等于 `4`） 且 （`S` 不等于 `3`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L196)

<a id="rule-e6ae9c9b713c7"></a> `_layout_type`。抛出 `ValueError` 的分支条件为 （`M` 等于 `4`） 且 （`S` 不等于 `3`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L196)

<a id="rule-80e11828459ec"></a> `_layout_type`。抛出 `ValueError` 的分支条件为 （`M` 等于 `5`） 且 （`(B, S)` 不等于 `(2, 2)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L205)

<a id="rule-1635054cc8e99"></a> `_layout_type`。抛出 `ValueError` 的分支条件为 （`M` 等于 `5`） 且 （`(B, S)` 不等于 `(2, 2)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L205)

<a id="rule-d0146c34ac87d"></a> `dKGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.ab_dtype != Q.element_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L142)

<a id="rule-10c84aa7b8bcd"></a> `dKGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.ab_dtype != dS.element_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L140)

<a id="rule-9df818a480c2d"></a> `dKGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.c_dtype != dKaccum.element_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L144)

<a id="rule-77ce825a04055"></a> `dKGemmKernel.__call__`。断言要求 `const_expr(self.mma_tiler_dK[1] * self.num_Q_stage == self.dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L227)

<a id="rule-a50b518b2079a"></a> `dKGemmKernel.__call__`。断言要求 `self.num_clc_stage` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L337)

<a id="rule-bfdda37bf56a1"></a> `dKGemmKernel.__call__`。分支 `const_expr(self.varlen)`。断言要求 `cuSeqlensK` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L148)

<a id="rule-431790ff9515f"></a> `dKGemmKernel.__call__`。分支 `const_expr(self.varlen)`。断言要求 `cuSeqlensQ` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L147)

<a id="rule-86e9b3399867b"></a> `dKGemmKernel.check_can_implement`。抛出 `testing.CantImplementError` 的分支条件为 `self.cluster_shape_mn[0] % (2 if self.use_2cta_instrs else 1)` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1158)

<a id="rule-51fed643c1b6b"></a> `dKGemmKernel.check_can_implement`。抛出 `testing.CantImplementError` 的分支条件为 `self.dim` 不等于 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1145)

<a id="rule-dddba08724293"></a> `dKGemmKernel.check_can_implement`。抛出 `testing.CantImplementError` 的分支条件为 `self.mma_tiler_dK[1]` 不属于 `range(32, 257, 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1155)

<a id="rule-77039655bd621"></a> `dKGemmKernel.check_can_implement`。抛出 `testing.CantImplementError` 的分支条件为 以下条件不成立（（（以下条件不成立（`self.use_2cta_instrs`）） 且 （`self.mma_tiler_dK[0]` 属于 `[64, 128]`）） 或 （（`self.use_2cta_instrs`） 且 （`self.mma_tiler_dK[0]` 属于 `[128, 256]`）））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1151)

<a id="rule-97911008a2200"></a> `dKGemmKernel.check_can_implement`。抛出 `testing.CantImplementError` 的分支条件为 （以下条件不成立（`check_contiguous_16B_alignment(self.ab_dtype, self.topk)`）） 或 （以下条件不成立（`check_contiguous_16B_alignment(self.ab_dtype, self.dim)`）） 或 （以下条件不成立（`check_contiguous_16B_alignment(self.c_dtype, self.dim)`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1181)

<a id="rule-90f3e512a4d1e"></a> `dKGemmKernel.kernel`。断言要求 `const_expr(k_tile_cnt == 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L607)

<a id="rule-e24cf01332cb0"></a> `dQdQvGemmKernel.__call__`。断言要求 `sdQ_size` 不超过 `sK_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L341)

<a id="rule-4205940e7fbaf"></a> `dQdQvGemmKernel.__call__`。断言要求 `sdQv_size` 不超过 `sV_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L342)

<a id="rule-3defc7b7d443e"></a> `dQdQvGemmKernel.__call__`。分支 `const_expr(self.compute_dQ)`。断言要求 `self.dq_dtype` 等于 `mdQ.element_type`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L146)

<a id="rule-ec1f38279d974"></a> `dQdQvGemmKernel.__call__`。分支 `const_expr(self.compute_dQ)`。断言要求 `self.dq_layout` 等于 `utils.LayoutEnum.from_tensor(mdQ)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L203)

<a id="rule-45f56ef0aa254"></a> `dQdQvGemmKernel.__call__`。分支 `const_expr(self.compute_dQ)`。断言要求 `self.kv_dtype` 等于 `mV.element_type`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L145)

<a id="rule-7ca87380dce54"></a> `dQdQvGemmKernel.__init__`。断言要求 `self.nheads` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L62)

<a id="rule-4e8b607e0876f"></a> `make_instr_desc`。抛出 `ValueError` 的分支条件为 `M` 不属于 `(64, 128, 256)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L137)

<a id="rule-8d16bb33855e6"></a> `make_instr_desc`。抛出 `ValueError` 的分支条件为 `M` 不属于 `(64, 128, 256)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L137)

<a id="rule-291965048b96e"></a> `make_instr_desc`。抛出 `ValueError` 的分支条件为 （`N` 小于 `8`） 或 （`N` 大于 `256`） 或 （`N & 7`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L139)

<a id="rule-6bb8e088521bf"></a> `make_instr_desc`。抛出 `ValueError` 的分支条件为 （`N` 小于 `8`） 或 （`N` 大于 `256`） 或 （`N & 7`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L139)

<a id="rule-777f24664e8f5"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (layout_type == LayoutType.SWIZZLE_128B_BASE32B)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L252)

<a id="rule-20573ddcdb0a0"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (layout_type == LayoutType.SWIZZLE_128B_BASE32B)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L252)

<a id="rule-0fdea471a5645"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (layout_type is not LayoutType.SWIZZLE_NONE and stride_10 != 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L263)

<a id="rule-9e28dd02a6dec"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (layout_type is not LayoutType.SWIZZLE_NONE and stride_10 != 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L263)

<a id="rule-55eb255382aed"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (not cute.is_congruent(canonical_layout, ((1, 1), (1, 1))))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L257)

<a id="rule-45941e52b0e34"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (not cute.is_congruent(canonical_layout, ((1, 1), (1, 1))))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L257)

<a id="rule-c0cda6db9a19e"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (not cute.size(layout.shape[0]) % 8 == 0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L254)

<a id="rule-1ea9982312d1a"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (not cute.size(layout.shape[0]) % 8 == 0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L254)

<a id="rule-81827eaa1dbd9"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (stride_00 != swizzle_atom_mn_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L260)

<a id="rule-d2ee056bdcaa5"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 `(非（major is Major.MN）) and (stride_00 != swizzle_atom_mn_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L260)

<a id="rule-3f2660d3f1499"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 （`major` 对象是 `Major.MN`） 且 （`stride_10` 不等于 `swizzle_atom_mn_size`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L244)

<a id="rule-9613109dd92b2"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 （`major` 对象是 `Major.MN`） 且 （`stride_10` 不等于 `swizzle_atom_mn_size`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L244)

<a id="rule-81a44e6bde665"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 （`major` 对象是 `Major.MN`） 且 （以下条件不成立（`cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L238)

<a id="rule-ac9c018936729"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 （`major` 对象是 `Major.MN`） 且 （以下条件不成立（`cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L238)

<a id="rule-0ebeb966a4040"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 （`major` 对象是 `Major.MN`） 且 （（`layout_type` 对象不同于 `LayoutType.SWIZZLE_NONE`） 且 （`stride_00` 不等于 `1`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L241)

<a id="rule-770cc8037ba23"></a> `make_smem_desc_base`。抛出 `ValueError` 的分支条件为 （`major` 对象是 `Major.MN`） 且 （（`layout_type` 对象不同于 `LayoutType.SWIZZLE_NONE`） 且 （`stride_00` 不等于 `1`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L241)

<a id="rule-6ab4c1946efa0"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'a_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L158)

<a id="rule-2dff363b44908"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'a_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L106)

<a id="rule-f45a8f5ec2603"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'a_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L106)

<a id="rule-5542a1d04fd74"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'a_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L110)

<a id="rule-fb31ab93d3790"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'b_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L159)

<a id="rule-9a07b31e6bd2a"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'b_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L107)

<a id="rule-fe37216b8fa4e"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'b_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L107)

<a id="rule-8841fcae9e2d6"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'b_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L111)

<a id="rule-a635892550a33"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'c_major'` 轮换为 `['n', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L160)

<a id="rule-13f57d7357513"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'c_major'` 轮换为 `['n', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L108)

<a id="rule-33f338855f9bd"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'c_major'` 轮换为 `['n', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L108)

<a id="rule-164bd349a9aa6"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'c_major'` 轮换为 `['n', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L112)

<a id="rule-d8bc71c1322f0"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 1), (1, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L150)

<a id="rule-18a941b893d38"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 1), (1, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L98)

<a id="rule-497259d66db79"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 1), (1, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L98)

<a id="rule-410db14d4c6d5"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 1), (1, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L102)

<a id="rule-6e0f77fada468"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 64), (128, 128), (256, 64), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L141)

<a id="rule-6059319d90407"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 64), (128, 128), (256, 64), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L89)

<a id="rule-1552cd36eb43d"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 64), (128, 128), (256, 64), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L89)

<a id="rule-64c33eff81467"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 64), (128, 128), (256, 64), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L93)

<a id="rule-8624e6a4db833"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (512, 512, 128, 2), (64, 64, 32, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L121)

<a id="rule-da633dc8ee336"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (512, 512, 128, 2), (64, 64, 32, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L69)

<a id="rule-2b4541df746d6"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (512, 512, 128, 2), (64, 64, 32, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L69)

<a id="rule-d1dd1988e7f77"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (512, 512, 128, 2), (64, 64, 32, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L73)

<a id="rule-0f2bc5e8bde3b"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'prefetch_dist'` 轮换为 `[None, 0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L161)

<a id="rule-79d0c2fa911ee"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'prefetch_dist'` 轮换为 `[None, 0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L109)

<a id="rule-b33730ad52bc1"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'prefetch_dist'` 轮换为 `[None, 0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L109)

<a id="rule-7f9141506724c"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'prefetch_dist'` 轮换为 `[None, 0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L113)

<a id="rule-781c747c19bfc"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'sf_vec_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L140)

<a id="rule-f1dd944bec7c3"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'sf_vec_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L88)

<a id="rule-f7ad57a71aed3"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'sf_vec_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L88)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
