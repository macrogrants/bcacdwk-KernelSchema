# cute.group_modes · 调用时的参数与作用域（4）

合并指定半开区间内的 mode 并保留嵌套逻辑。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-369db1cbfff167"></a> `LoaderRole.run`：`tSgQ_qdl`，`0`，`3`。 [loader_tma.py 第 229 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L229)

<a id="args-8544fb20125491"></a> `LoaderRole.run`：`tSgV_dkl`，`0`，`3`。 [loader_tma.py 第 255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L255)

<a id="args-1f33e966907fd8"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`qk_params.sQ`，`0`，`3`。 [mla_loader_fp8.py 第 125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L125)

<a id="args-1145353476e5a4"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`qk_params.sQ_rope`，`0`，`3`。 [mla_loader_fp8.py 第 132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L132)

<a id="args-00f87146a0b774"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`tSgQL`，`0`，`3`。 [mla_loader_fp8.py 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L126)

<a id="args-203b9c8cd6695a"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`tSgQR`，`0`，`3`。 [mla_loader_fp8.py 第 133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L133)

<a id="args-0be058ea899d03"></a> `MLALoaderRole._setup_tma_partitions`：`qk_params.sQ`，`0`，`3`。 [mla_loader.py 第 288 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L288)

<a id="args-5db57bc452b322"></a> `MLALoaderRole._setup_tma_partitions`：`qk_params.sQ_rope`，`0`，`3`。 [mla_loader.py 第 296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L296)

<a id="args-6c7608e713baa8"></a> `MLALoaderRole._setup_tma_partitions`：`tSgQL`，`0`，`3`。 [mla_loader.py 第 289 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L289)

<a id="args-cd0333e2f13625"></a> `MLALoaderRole._setup_tma_partitions`：`tSgQR`，`0`，`3`。 [mla_loader.py 第 297 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L297)

<a id="args-9e8862d85e762d"></a> `MoEDynamicKernel.kernel`：`gA`，`0`，`2`。 [moe_dynamic_kernel.py 第 1543 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1543)

<a id="args-d4f05b3230f4a9"></a> `MoEDynamicKernel.kernel`：`gB_down`，`0`，`2`。 [moe_dynamic_kernel.py 第 1605 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1605)

<a id="args-7a74ed3fb0eb23"></a> `MoEDynamicKernel.kernel`：`gB_w13_tiled`，`0`，`2`。 [moe_dynamic_kernel.py 第 1561 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1561)

<a id="args-88488e5c3c8378"></a> `MoEDynamicKernel.kernel`：`gSFA`，`0`，`2`。 [moe_dynamic_kernel.py 第 1550 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1550)

<a id="args-dd02b8acb4e9b8"></a> `MoEDynamicKernel.kernel`：`gSFB_down`，`0`，`2`。 [moe_dynamic_kernel.py 第 1612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1612)

<a id="args-2fc99089495314"></a> `MoEDynamicKernel.kernel`：`gSFB_w13_tiled`，`0`，`2`。 [moe_dynamic_kernel.py 第 1575 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1575)

<a id="args-ab2c160aec5741"></a> `MoEDynamicKernel.kernel`：`sA`，`0`，`2`。 [moe_dynamic_kernel.py 第 1542 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1542)

<a id="args-4f17094ce61c57"></a> `MoEDynamicKernel.kernel`：`sB`，`0`，`2`。 [moe_dynamic_kernel.py 第 1560 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1560)

<a id="args-d1cb1c6886b3c3"></a> `MoEDynamicKernel.kernel`：`sB_up`，`0`，`2`。 [moe_dynamic_kernel.py 第 1567 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1567)

<a id="args-11cfa6c5ce62c8"></a> `MoEDynamicKernel.kernel`：`sSFA`，`0`，`2`。 [moe_dynamic_kernel.py 第 1549 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1549)

<a id="args-3b8933b8e32703"></a> `MoEDynamicKernel.kernel`：`sSFB`，`0`，`2`。 [moe_dynamic_kernel.py 第 1574 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1574)

<a id="args-3046c9bae3dd1e"></a> `MoEDynamicKernel.kernel`：`sSFB_up`，`0`，`2`。 [moe_dynamic_kernel.py 第 1581 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1581)

<a id="args-d1a5d5079b41a1"></a> `MoEMicroKernel.kernel`：`gA`，`0`，`2`。 [moe_micro_kernel.py 第 1190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1190)

<a id="args-24b5d2f50f7357"></a> `MoEMicroKernel.kernel`：`gB_down`，`0`，`2`。 [moe_micro_kernel.py 第 1250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1250)

<a id="args-0d54b1d0d9a20d"></a> `MoEMicroKernel.kernel`：`gB_w13_tiled`，`0`，`2`。 [moe_micro_kernel.py 第 1208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1208)

<a id="args-e40049a79b09af"></a> `MoEMicroKernel.kernel`：`gSFA`，`0`，`2`。 [moe_micro_kernel.py 第 1197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1197)

<a id="args-ccc203f61a4e0f"></a> `MoEMicroKernel.kernel`：`gSFB_down`，`0`，`2`。 [moe_micro_kernel.py 第 1257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1257)

<a id="args-a4fa47a3c2c9ea"></a> `MoEMicroKernel.kernel`：`gSFB_w13_tiled`，`0`，`2`。 [moe_micro_kernel.py 第 1222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1222)

<a id="args-5680ab81b066fd"></a> `MoEMicroKernel.kernel`：`sA`，`0`，`2`。 [moe_micro_kernel.py 第 1189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1189)

<a id="args-483838f2190805"></a> `MoEMicroKernel.kernel`：`sB`，`0`，`2`。 [moe_micro_kernel.py 第 1207 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1207)

<a id="args-d487e38721f40c"></a> `MoEMicroKernel.kernel`：`sB_up`，`0`，`2`。 [moe_micro_kernel.py 第 1214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1214)

<a id="args-e37eaaa34891c6"></a> `MoEMicroKernel.kernel`：`sSFA`，`0`，`2`。 [moe_micro_kernel.py 第 1196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1196)

<a id="args-39d3f0858b84a9"></a> `MoEMicroKernel.kernel`：`sSFB`，`0`，`2`。 [moe_micro_kernel.py 第 1221 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1221)

<a id="args-05b3a62ba2694a"></a> `MoEMicroKernel.kernel`：`sSFB_up`，`0`，`2`。 [moe_micro_kernel.py 第 1228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1228)

<a id="args-67365bd22bdcc2"></a> `MoEStaticKernel.kernel`：`gA`，`0`，`2`。 [moe_static_kernel.py 第 1139 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1139)

<a id="args-94db1e8e0d6e81"></a> `MoEStaticKernel.kernel`：`gB_down`，`0`，`2`。 [moe_static_kernel.py 第 1199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1199)

<a id="args-fc8942853ad89a"></a> `MoEStaticKernel.kernel`：`gB_w13_tiled`，`0`，`2`。 [moe_static_kernel.py 第 1157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1157)

<a id="args-b166df71d6ae7c"></a> `MoEStaticKernel.kernel`：`gSFA`，`0`，`2`。 [moe_static_kernel.py 第 1146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1146)

<a id="args-2fbdd56820ac45"></a> `MoEStaticKernel.kernel`：`gSFB_down`，`0`，`2`。 [moe_static_kernel.py 第 1206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1206)

<a id="args-30aa39b8e4ae29"></a> `MoEStaticKernel.kernel`：`gSFB_w13_tiled`，`0`，`2`。 [moe_static_kernel.py 第 1171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1171)

<a id="args-cab0a62f600af6"></a> `MoEStaticKernel.kernel`：`sA`，`0`，`2`。 [moe_static_kernel.py 第 1138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1138)

<a id="args-f683ca5cfe6748"></a> `MoEStaticKernel.kernel`：`sB`，`0`，`2`。 [moe_static_kernel.py 第 1156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1156)

<a id="args-86327d8d974ca6"></a> `MoEStaticKernel.kernel`：`sB_up`，`0`，`2`。 [moe_static_kernel.py 第 1163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1163)

<a id="args-c029cbcdea534e"></a> `MoEStaticKernel.kernel`：`sSFA`，`0`，`2`。 [moe_static_kernel.py 第 1145 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1145)

<a id="args-228c850ec5befb"></a> `MoEStaticKernel.kernel`：`sSFB`，`0`，`2`。 [moe_static_kernel.py 第 1170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1170)

<a id="args-f618c1ef9edff8"></a> `MoEStaticKernel.kernel`：`sSFB_up`，`0`，`2`。 [moe_static_kernel.py 第 1177 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1177)

<a id="args-aed190a6ca0aef"></a> `NVFP4QuantizeTMAKernel.kernel`：`gSrc_tiled`，`0`，`3`。 [nvfp4_quantize.py 第 1140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1140)

<a id="args-7bb8694119700d"></a> `NVFP4QuantizeTMAKernel.kernel`：`sData_staged`，`0`，`3`。 [nvfp4_quantize.py 第 1139 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1139)

<a id="args-987227d6c22636"></a> `PagedKVManager.load_KV`：`sX`，`0`，`1`。 [paged_kv.py 第 218 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L218)

<a id="args-34bccf3161e9a5"></a> `PersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`gC_epi`，`0`，`2`。 [gemm_allreduce_two_shot.py 第 1654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1654)

<a id="args-e37fc4e8d73b03"></a> `PersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`sC`，`0`，`2`。 [gemm_allreduce_two_shot.py 第 1653 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1653)

<a id="args-5eab771a00c872"></a> `PersistentDenseGemmKernel.epilogue`：`tTR_gC`，`3`，`cute.rank(tTR_gC)`。 [dense_gemm_persistent_prefetch.py 第 1306 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1306)

<a id="args-5e27aeecba61e7"></a> `PersistentDenseGemmKernel.epilogue`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [dense_gemm_persistent_prefetch.py 第 1305 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1305)

<a id="args-e74e944a81b45f"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`bSG_gC`，`1`，`cute.rank(bSG_gC)`。 [dense_gemm_persistent_prefetch.py 第 1186 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1186)

<a id="args-9115e9d697640b"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`sC`，`0`，`2`。 [dense_gemm_persistent_prefetch.py 第 1136 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1136)

<a id="args-91c0d4c9b0ac2d"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tCgC_epi`，`0`，`2`。 [dense_gemm_persistent_prefetch.py 第 1137 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1137)

<a id="args-6ae2e7bd43ecf1"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [dense_gemm_persistent_prefetch.py 第 1185 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1185)

<a id="args-66499f3c0c20ff"></a> `PersistentDenseGemmKernel.kernel`：`bSG_gC`，`1`，`cute.rank(bSG_gC)`。 [gemm_allreduce_two_shot.py 第 1251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1251)

<a id="args-4f3306306de724"></a> `PersistentDenseGemmKernel.kernel`：`sA`，`0`，`3`。 [dense_gemm_persistent.py 第 731 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L731)

<a id="args-d1d3494af337df"></a> `PersistentDenseGemmKernel.kernel`：`sB`，`0`，`3`。 [dense_gemm_persistent.py 第 744 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L744)

<a id="args-d39dc324501961"></a> `PersistentDenseGemmKernel.kernel`：`tCgA`，`0`，`3`。 [dense_gemm_persistent.py 第 732 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L732)

<a id="args-cddc5e6bd019c5"></a> `PersistentDenseGemmKernel.kernel`：`tCgB`，`0`，`3`。 [dense_gemm_persistent.py 第 745 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L745)

<a id="args-d9eb025dc852a8"></a> `PersistentDenseGemmKernel.kernel`：`tTR_gC`，`3`，`cute.rank(tTR_gC)`。 [gemm_allreduce_two_shot.py 第 1253 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1253)

<a id="args-cdf65383281f78"></a> `PersistentDenseGemmKernel.kernel`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [gemm_allreduce_two_shot.py 第 1249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1249)

<a id="args-bd0962b79a27ff"></a> `QKRMSNormKernel.kernel`：`gX_3d`，`0`，`2`。 [rmsnorm.py 第 569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L569)

[返回cute.group_modes 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
