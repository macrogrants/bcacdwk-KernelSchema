# BLACKWELL · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-511ea803197c6"></a> `dense_gemm_3`。cluster 配置 `cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L89)

<a id="rule-d7728187043b1"></a> `dense_gemm_4`。cluster 配置 `cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L93)

<a id="rule-ad676bab28c3e"></a> `dense_gemm_5`。cluster 配置 `cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L89)

<a id="rule-b21ec976680a0"></a> `dense_gemm_6`。cluster 配置 `cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L90)

<a id="rule-dc5de34880bdd"></a> `dense_gemm_7`。cluster 配置 `cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L101)

<a id="rule-8bb7aa1b92134"></a> `dense_gemm_7min`。cluster 配置 `cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L88)

<a id="rule-263c6142c9c03"></a> `dense_gemm_8_tracer`。cluster 配置 `cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L93)

<a id="rule-216b2f541bfd5"></a> `dense_gemm_1`。tile 配置 `mma_tiler_mnk` 取 `(128, 256, 64)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L80)

<a id="rule-8d6c442d99865"></a> `dense_gemm_2`。tile 配置 `mma_tiler_mnk` 取 `(128, 256, 64)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L78)

<a id="rule-6662c34ac0b3f"></a> `dense_gemm_3`。tile 配置 `mma_tiler_mnk` 取 `(128, 256, 64)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L81)

<a id="rule-76a1f69d138aa"></a> `dense_gemm_4`。tile 配置 `mma_tiler_mnk` 取 `(256, 256, 64)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L81)

<a id="rule-06cbfb4f52d21"></a> `dense_gemm_5`。tile 配置 `mma_tiler_mnk` 取 `(256, 256, 64)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L76)

<a id="rule-bfdae01e5d97f"></a> `dense_gemm_6`。tile 配置 `mma_tiler_mnk` 取 `(256, 256, 64)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L77)

<a id="rule-8e60a5447ac7d"></a> `dense_gemm_7`。tile 配置 `mma_tiler_mnk` 取 `(256, 256, 64)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L77)

<a id="rule-6d368de1a1612"></a> `dense_gemm_7min`。tile 配置 `mma_tiler_mnk` 取 `(256, 256, 64)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L68)

<a id="rule-93aa19ba69517"></a> `dense_gemm_8_tracer`。tile 配置 `mma_tiler_mnk` 取 `(256, 256, 64)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L73)

<a id="rule-3f50755bfc30b"></a> `dense_gemm_7`。warp 配置 `epilogue_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L86)

<a id="rule-9dfe7934a0706"></a> `dense_gemm_7min`。warp 配置 `epilogue_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L75)

<a id="rule-90b1b3cb52082"></a> `dense_gemm_8_tracer`。warp 配置 `epilogue_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L80)

<a id="rule-ca7e465555892"></a> `dense_gemm_7`。warp 配置 `mma_warp_id` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L87)

<a id="rule-bb05ec846098b"></a> `dense_gemm_7min`。warp 配置 `mma_warp_id` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L76)

<a id="rule-3fb9506ca2d87"></a> `dense_gemm_8_tracer`。warp 配置 `mma_warp_id` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L81)

<a id="rule-afdd82c819bfe"></a> `dense_gemm_7`。warp 配置 `tma_warp_id` 取 `5`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L88)

<a id="rule-b7860f83402e2"></a> `dense_gemm_7min`。warp 配置 `tma_warp_id` 取 `5`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L77)

<a id="rule-b5e039a225722"></a> `dense_gemm_8_tracer`。warp 配置 `tma_warp_id` 取 `5`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L82)

<a id="rule-b034784ed96f6"></a> `dense_gemm_1`。几何形状 `mma_inst_shape_mnk` 取 `(128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L79)

<a id="rule-097c9e3b7dc24"></a> `dense_gemm_2`。几何形状 `mma_inst_shape_mnk` 取 `(128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L77)

<a id="rule-4f2af0e8e73bc"></a> `dense_gemm_3`。几何形状 `mma_inst_shape_mnk` 取 `(128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L80)

<a id="rule-fd311d66c121c"></a> `dense_gemm_4`。几何形状 `mma_inst_shape_mnk` 取 `(128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L80)

<a id="rule-a0ec68073e63a"></a> `dense_gemm_5`。几何形状 `mma_inst_shape_mnk` 取 `(128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L75)

<a id="rule-42948d7d591bd"></a> `dense_gemm_6`。几何形状 `mma_inst_shape_mnk` 取 `(128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L76)

<a id="rule-ca2655b052d09"></a> `dense_gemm_7`。几何形状 `mma_inst_shape_mnk` 取 `(128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L76)

<a id="rule-a2af098c2e54b"></a> `dense_gemm_7min`。几何形状 `mma_inst_shape_mnk` 取 `(128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L67)

<a id="rule-726c2e9a14214"></a> `dense_gemm_8_tracer`。几何形状 `mma_inst_shape_mnk` 取 `(128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L72)

<a id="rule-bbd45462d9394"></a> `76_blackwell_conv_dgrad`。对齐要求 `AlignmentFlt` 取 `128 / cutlass::sizeof_bits<ElementFlt>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L97)

<a id="rule-d34b26a6eb629"></a> `76_blackwell_conv_dgrad`。对齐要求 `AlignmentFlt` 取 `128 / cutlass::sizeof_bits<ElementFlt>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L97)

<a id="rule-b76651df91acb"></a> `76_blackwell_conv_dgrad`。对齐要求 `AlignmentFlt` 取 `128 / cutlass::sizeof_bits<ElementFlt>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L97)

<a id="rule-f6c6fb5209d3f"></a> `76_blackwell_conv_fprop`。对齐要求 `AlignmentFlt` 取 `128 / cutlass::sizeof_bits<ElementFlt>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L97)

<a id="rule-43058feb558f6"></a> `76_blackwell_conv_fprop`。对齐要求 `AlignmentFlt` 取 `128 / cutlass::sizeof_bits<ElementFlt>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L97)

<a id="rule-a5173c02baf78"></a> `76_blackwell_conv_fprop`。对齐要求 `AlignmentFlt` 取 `128 / cutlass::sizeof_bits<ElementFlt>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L97)

<a id="rule-2f93e494c6e6b"></a> `76_blackwell_conv_wgrad`。对齐要求 `AlignmentFlt` 取 `128 / cutlass::sizeof_bits<ElementFlt>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L97)

<a id="rule-660d241408e76"></a> `76_blackwell_conv_wgrad`。对齐要求 `AlignmentFlt` 取 `128 / cutlass::sizeof_bits<ElementFlt>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L97)

<a id="rule-dac8facf0d3a5"></a> `76_blackwell_conv_wgrad`。对齐要求 `AlignmentFlt` 取 `128 / cutlass::sizeof_bits<ElementFlt>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L97)

<a id="rule-c7124b426cb87"></a> `76_blackwell_conv_dgrad`。对齐要求 `AlignmentXformedAct` 取 `128 / cutlass::sizeof_bits<ElementXformedAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L101)

<a id="rule-adf6e63a9118b"></a> `76_blackwell_conv_dgrad`。对齐要求 `AlignmentXformedAct` 取 `128 / cutlass::sizeof_bits<ElementXformedAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L101)

<a id="rule-bd85f0eeb78e7"></a> `76_blackwell_conv_dgrad`。对齐要求 `AlignmentXformedAct` 取 `128 / cutlass::sizeof_bits<ElementXformedAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L101)

<a id="rule-20d728a3cc714"></a> `76_blackwell_conv_fprop`。对齐要求 `AlignmentXformedAct` 取 `128 / cutlass::sizeof_bits<ElementXformedAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L101)

<a id="rule-2a196300cac27"></a> `76_blackwell_conv_fprop`。对齐要求 `AlignmentXformedAct` 取 `128 / cutlass::sizeof_bits<ElementXformedAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L101)

<a id="rule-f76a62de012b2"></a> `76_blackwell_conv_fprop`。对齐要求 `AlignmentXformedAct` 取 `128 / cutlass::sizeof_bits<ElementXformedAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L101)

<a id="rule-d2984c09a430f"></a> `76_blackwell_conv_wgrad`。对齐要求 `AlignmentXformedAct` 取 `128 / cutlass::sizeof_bits<ElementXformedAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L101)

<a id="rule-b916d24abf6e9"></a> `76_blackwell_conv_wgrad`。对齐要求 `AlignmentXformedAct` 取 `128 / cutlass::sizeof_bits<ElementXformedAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L101)

<a id="rule-5d6a913405e9c"></a> `76_blackwell_conv_wgrad`。对齐要求 `AlignmentXformedAct` 取 `128 / cutlass::sizeof_bits<ElementXformedAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L101)

<a id="rule-49df8ad7663e8"></a> `dense_gemm_5`。数量 `num_c_stage` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L86)

<a id="rule-528db3346b0f4"></a> `dense_gemm_6`。数量 `num_c_stage` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L87)

<a id="rule-ac929a0c05794"></a> `dense_gemm_7`。数量 `num_c_stage` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L98)

<a id="rule-cda273d5909b6"></a> `dense_gemm_7min`。数量 `num_c_stage` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L86)

<a id="rule-f9825d00abf42"></a> `dense_gemm_8_tracer`。数量 `num_c_stage` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L91)

<a id="rule-8556d392539b8"></a> `dense_gemm_1`。流水级数 `ab_stages` 取 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L84)

<a id="rule-99a7b72f23454"></a> `dense_gemm_2`。流水级数 `ab_stages` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L82)

<a id="rule-2c7a49d294827"></a> `dense_gemm_3`。流水级数 `ab_stages` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L85)

<a id="rule-a4ebb8de48dbf"></a> `dense_gemm_5`。流水级数 `ab_stages` 取 `6`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L84)

<a id="rule-1f24f7b1bafdf"></a> `dense_gemm_6`。流水级数 `ab_stages` 取 `6`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L85)

<a id="rule-ff67096800a0b"></a> `dense_gemm_7`。流水级数 `ab_stages` 取 `6`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L96)

<a id="rule-6c97e6560df71"></a> `dense_gemm_4`。流水级数 `ab_stages` 取 `7`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L89)

<a id="rule-850343876131b"></a> `dense_gemm_1`。线程数 `threads_per_cta` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L81)

<a id="rule-5e6c6480300ee"></a> `dense_gemm_2`。线程数 `threads_per_cta` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L79)

<a id="rule-0db43aa0f08e9"></a> `dense_gemm_3`。线程数 `threads_per_cta` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L82)

<a id="rule-e38493ffa6206"></a> `dense_gemm_4`。线程数 `threads_per_cta` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L86)

<a id="rule-4c981b3c99b59"></a> `dense_gemm_5`。线程数 `threads_per_cta` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L81)

<a id="rule-972d9817a980d"></a> `dense_gemm_6`。线程数 `threads_per_cta` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L82)

<a id="rule-58d517c7db648"></a> `dense_gemm_7`。线程数 `threads_per_cta` 取 `32 * len((mma_warp_id, tma_warp_id, *epilogue_warp_id))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L89)

<a id="rule-0e70e3c7c8690"></a> `dense_gemm_7min`。线程数 `threads_per_cta` 取 `32 * len((mma_warp_id, tma_warp_id, *epilogue_warp_id))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L78)

<a id="rule-4bba1a742381c"></a> `dense_gemm_8_tracer`。线程数 `threads_per_cta` 取 `32 * len((mma_warp_id, tma_warp_id, *epilogue_warp_id))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L83)

<a id="rule-fa849b5e560f0"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L179)

<a id="rule-473c176d8fb3e"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L179)

<a id="rule-0f581814c6ef8"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L179)

<a id="rule-6bff18abba91c"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L180)

<a id="rule-5ecd639b5644b"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L180)

<a id="rule-b48b3823c8db2"></a> `81_blackwell_gemm_groupwise`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L105)

<a id="rule-bc889e34fa9b9"></a> `81_blackwell_gemm_groupwise`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L105)

<a id="rule-c600c5d7b2773"></a> `81_blackwell_grouped_gemm_groupwise`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L107)

<a id="rule-66643d78cb072"></a> `81_blackwell_grouped_gemm_groupwise`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L107)

<a id="rule-74b32aa6f9afe"></a> `86_blackwell_mixed_dtype`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L115)

<a id="rule-2e41795271dda"></a> `86_blackwell_mixed_dtype`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L115)

<a id="rule-51a2dacf3c460"></a> `86_blackwell_mixed_dtype`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L115)

<a id="rule-2e470a9bbfa63"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L129)

<a id="rule-a5c83c818541e"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L129)

<a id="rule-806b3b5e7f932"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L126)

<a id="rule-bac8fce27fed2"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L126)

<a id="rule-8df693b5ea817"></a> `81_blackwell_gemm_groupwise`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L103)

<a id="rule-39594d0a7f4a9"></a> `81_blackwell_gemm_groupwise`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L103)

<a id="rule-7fc328a21f0f2"></a> `81_blackwell_grouped_gemm_groupwise`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L105)

<a id="rule-a739df76765e9"></a> `81_blackwell_grouped_gemm_groupwise`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L105)

<a id="rule-489ea657a8dab"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L127)

<a id="rule-e49894f1d000c"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L127)

<a id="rule-9f32d0bdba86f"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L124)

<a id="rule-326b8cb7a6b30"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L124)

<a id="rule-ca5c9d5d0a31a"></a> `81_blackwell_gemm_groupwise`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L104)

<a id="rule-5ba9c983b3805"></a> `81_blackwell_gemm_groupwise`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L104)

<a id="rule-6958bd896b95a"></a> `81_blackwell_grouped_gemm_groupwise`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L106)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
