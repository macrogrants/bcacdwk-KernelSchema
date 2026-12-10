# SM120 · 内核配置如何取值

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b249cce1edc96"></a> `GemmSm120.__init__`。MMA 组织 `self.mma_inst_mnk` 取 `(16, 8, 16)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L77)

<a id="rule-5524013dd0e26"></a> `GemmSm120.__init__`。tile 配置 `self.epi_tile` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L123)

<a id="rule-3128b60b696bb"></a> `GemmSm120.__init__`。warp 数 `self.num_ab_load_warps` 取 `1 if not self.gather_A else 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L107)

<a id="rule-41cb003cb24c6"></a> `GemmSm120.__init__`。warp 数 `self.num_epi_warps` 取 `(self.mma_warp_groups if not self.pingpong else 1) * 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L102)

<a id="rule-d013e4d3f9c19"></a> `GemmSm120.__init__`。warp 数 `self.num_mma_warps` 取 `math.prod(self.atom_layout_mnk) * (1 if not self.pingpong else 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L80)

<a id="rule-5498150fdf8ba"></a> `GemmSm120.__init__`。几何形状 `self.cta_tile_shape_mnk` 取 `tuple(tile_shape_mnk) if len(tile_shape_mnk) == 3 else (*tile_shape_mnk, 0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L70)

<a id="rule-546fb84c29efc"></a> `GemmSm120.__init__`。参与组或分组 `self.mma_warp_groups` 取 `self.num_mma_warps // 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L84)

<a id="rule-70b52139dbb82"></a> `GemmSm120.__init__`。坐标布局 `self.a_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L120)

<a id="rule-6e7eef2c02617"></a> `GemmSm120.__init__`。坐标布局 `self.atom_layout_mnk` 取 `(4, 2, 1) if not self.pingpong else (2, 2, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L78)

<a id="rule-455fc584e97b6"></a> `GemmSm120.__init__`。坐标布局 `self.b_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L121)

<a id="rule-36064b1b19333"></a> `GemmSm120.__init__`。坐标布局 `self.epi_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L122)

<a id="rule-a54259ec9d806"></a> `GemmSm120.__init__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L82)

<a id="rule-8004c272e5e38"></a> `GemmSm120.__init__`。线程数 `self.threads_per_cta` 取 `(self.mma_warp_groups + 1) * self.num_threads_per_warp_group`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L89)

<a id="rule-1500f3e017eb3"></a> `GemmSm120.__init__`。分支 `not self.gather_A`。寄存器数 `self.num_regs_mma` 取 `232`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L112)

<a id="rule-0ac2c9baaa8b5"></a> `GemmSm120.__init__`。分支 `非（not self.gather_A）`。寄存器数 `self.num_regs_mma` 取 `224`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L115)

<a id="rule-5cdbf41c7d1ef"></a> `GemmSm120._setup_tiled_mma`。tile 配置 `tile_k` 取 `self.cta_tile_shape_mnk[2] if self.cta_tile_shape_mnk[2] > 0 else self.mma_inst_mnk[2] * 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L144)

<a id="rule-3e75bfdfaea18"></a> `GemmSm120._setup_tiled_mma`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.cta_tile_shape_mnk[0], self.cta_tile_shape_mnk[1], tile_k)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L153)

<a id="rule-d995279c46717"></a> `GemmSm120.kernel`。分支 `warp_idx < self.num_mma_warps`。坐标布局 `d_dtype_for_layout` 取 `self.d_dtype if self.d_dtype is not None else cutlass.BFloat16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L493)

<a id="rule-eff7e40380815"></a> `GemmSm120.kernel`。分支 `warp_idx < self.num_mma_warps；非（const_expr(has_C)）`。tile 配置 `(tiled_copy_s2r, tSR_sC, tRS_rC, tSR_rC)` 取 `(None, None, None, None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L505)

<a id="rule-257f84dccd172"></a> `moe_gemm_mxfp8_nt_groupwise`。分支 `out_dtype is None`。数据类型 `out_dtype` 取 `out.dtype if out is not None else torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cute_sm120_mxfp8_groupwise/core.py#L188)

[返回SM120 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-261ba1053)
