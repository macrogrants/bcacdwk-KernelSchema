# PORTABLE · 内核配置如何取值（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8008d6f5f2349"></a> `hgemm_mma_stage`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L365)

<a id="rule-7c6c572a1c146"></a> `hgemm_mma_stage`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L667)

<a id="rule-bb7c2c3b4ef97"></a> `hgemm_mma_stage`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1090)

<a id="rule-9c7606ff43fc5"></a> `hgemm_mma_stage`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1494)

<a id="rule-d7dee8aa63ff5"></a> `hgemm_mma_stage_tn`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L151)

<a id="rule-3c9589fb17b7b"></a> `hgemm_mma_stage_swizzle`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L204)

<a id="rule-b8e739fac3fcb"></a> `hgemm_mma_stage_tn_swizzle`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L227)

<a id="rule-863f1ac540910"></a> `hgemm_mma_stage_tn_swizzle_x2`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L231)

<a id="rule-480d75c1e731c"></a> `hgemm_mma_stage_tn_swizzle_x4`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L236)

<a id="rule-d97ee4e4e57b8"></a> `hgemm_mma_swizzle`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L185)

<a id="rule-1b58dfd6bb332"></a> `hgemm_mma_swizzle`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L418)

<a id="rule-9690274d66750"></a> `hgemm_wmma`。warp 配置 `warp_smem_a_m` 取 `warp_m * (WMMA_M * WARP_TILE_M) + i * WMMA_M`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L235)

<a id="rule-994102e5d45e4"></a> `hgemm_wmma`。warp 配置 `warp_smem_a_m` 取 `warp_m * (WMMA_M * WARP_TILE_M) + i * WMMA_M`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L374)

<a id="rule-b9ffdcc90e723"></a> `hgemm_wmma`。warp 配置 `warp_smem_a_m` 取 `warp_m * (WMMA_M * WARP_TILE_M) + i * WMMA_M`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L413)

<a id="rule-a69f18d2b3639"></a> `hgemm_wmma`。warp 配置 `warp_smem_a_m` 取 `warp_m * (WMMA_M * WARP_TILE_M) + i * WMMA_M`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L550)

<a id="rule-fdd096a054b81"></a> `hgemm_wmma`。warp 配置 `warp_smem_a_m` 取 `warp_m * (WMMA_M * WARP_TILE_M) + i * WMMA_M`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L589)

<a id="rule-183b40ad2b419"></a> `hgemm_wmma_stage`。warp 配置 `warp_smem_a_m` 取 `warp_m * (WMMA_M * WARP_TILE_M) + i * WMMA_M`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L184)

<a id="rule-7405be3599544"></a> `hgemm_wmma_stage`。warp 配置 `warp_smem_a_m` 取 `warp_m * (WMMA_M * WARP_TILE_M) + i * WMMA_M`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L230)

<a id="rule-87b36f5a773f2"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_smem_a_m` 取 `warp_m * (WMMA_M * WARP_TILE_M) + i * WMMA_M`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L178)

<a id="rule-e4f4f5e044010"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_smem_a_m` 取 `warp_m * (WMMA_M * WARP_TILE_M) + i * WMMA_M`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L223)

<a id="rule-e18d3f4606484"></a> `hgemm_wmma`。warp 配置 `warp_smem_b_n` 取 `warp_n * (WMMA_N * WARP_TILE_N) + j * WMMA_N`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L243)

<a id="rule-f6935878c286d"></a> `hgemm_wmma`。warp 配置 `warp_smem_b_n` 取 `warp_n * (WMMA_N * WARP_TILE_N) + j * WMMA_N`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L382)

<a id="rule-338a5c4010b15"></a> `hgemm_wmma`。warp 配置 `warp_smem_b_n` 取 `warp_n * (WMMA_N * WARP_TILE_N) + j * WMMA_N`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L420)

<a id="rule-75cdcbcfd7e58"></a> `hgemm_wmma`。warp 配置 `warp_smem_b_n` 取 `warp_n * (WMMA_N * WARP_TILE_N) + j * WMMA_N`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L558)

<a id="rule-94fa1b07f8e7f"></a> `hgemm_wmma`。warp 配置 `warp_smem_b_n` 取 `warp_n * (WMMA_N * WARP_TILE_N) + j * WMMA_N`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L596)

<a id="rule-be5a389a6ae95"></a> `hgemm_wmma_stage`。warp 配置 `warp_smem_b_n` 取 `warp_n * (WMMA_N * WARP_TILE_N) + j * WMMA_N`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L192)

<a id="rule-5962f57f292e4"></a> `hgemm_wmma_stage`。warp 配置 `warp_smem_b_n` 取 `warp_n * (WMMA_N * WARP_TILE_N) + j * WMMA_N`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L238)

<a id="rule-7351245545344"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_smem_b_n` 取 `warp_n * (WMMA_N * WARP_TILE_N) + j * WMMA_N`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L186)

<a id="rule-bc4c410a04277"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_smem_b_n` 取 `warp_n * (WMMA_N * WARP_TILE_N) + j * WMMA_N`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L231)

<a id="rule-ccbe40876a3eb"></a> `hgemm_wmma_stage`。warp 配置 `warp_smem_k` 取 `warp_k * WMMA_K`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L867)

<a id="rule-978e2b6eb16bc"></a> `hgemm_wmma_stage`。warp 配置 `warp_smem_k` 取 `warp_k * WMMA_K`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L923)

<a id="rule-c4982dc58e4b9"></a> `launch_templates`。共享内存配置 `kKSmemMaxSize` 取 `K_smem_size * 2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L234)

<a id="rule-c44c303e86ed8"></a> `launch_templates`。共享内存配置 `kQKSmemMaxSize` 取 `(Q_smem_size + K_smem_size)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L252)

<a id="rule-fd0d92a75fc1f"></a> `launch_templates`。共享内存配置 `kQKSmemMaxSize` 取 `(Q_smem_size + K_smem_size)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L273)

<a id="rule-72c6e037d63e8"></a> `launch_templates`。共享内存配置 `kQSmemMaxSize` 取 `Q_smem_size * 2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L233)

<a id="rule-a00e227d6a6b1"></a> `launch_templates`。共享内存配置 `kVSmemMaxSize` 取 `V_smem_size * 2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L235)

<a id="rule-caa7b06edae2e"></a> `launch_templates`。共享内存配置 `kVSmemMaxSize` 取 `V_smem_size`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L253)

<a id="rule-be34c9d3053d6"></a> `launch_templates`。共享内存配置 `kVSmemMaxSize` 取 `V_smem_size`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L274)

<a id="rule-5ba8d74e6fbd7"></a> `test_modular_fmha_prefill`。几何形状 `ALIBI_SHAPE_PARAMS` 取 `[(1, 128, 128), (1, 177, 977), (9, 256, 256), (9, 177, 544)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1321)

<a id="rule-495e3be9979ae"></a> `test_ffpa_bwd`。几何形状 `BASIC_BWD_SHAPES` 取 `[(1, 8, 4096, 64), (1, 8, 4096, 320), (1, 8, 4096, 512), (1, 16, 8192, 64), (1, 16, 8192, 320), (1, 16, 16384, 512)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L878)

<a id="rule-97db71fd82c1f"></a> `test_fp4_quantize`。几何形状 `BATCH_SHAPES` 取 `[(1, 256, 128), (2, 128, 64), (3, 256, 128), (1, 120, 64), (128, 2048, 2048)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L52)

<a id="rule-9b189c17644d5"></a> `bench_fused_dit_layernorm`。几何形状 `BENCH_SHAPES` 取 `[(1, 1920, 'bs=1 seq=1920 (production)'), (1, 768, 'bs=1 seq=768'), (2, 1920, 'bs=2 seq=1920'), (2, 768, 'bs=2 seq=768'), (4, 1920, 'bs=4 seq=1920')]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_fused_dit_layernorm.py#L29)

<a id="rule-4231628ea3319"></a> `test_fused_dit_layernorm`。几何形状 `BF16_SHAPES` 取 `[(1, 1920), (1, 768), (2, 1920), (2, 768), (4, 1920)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L26)

<a id="rule-6301f22eb88d6"></a> `test_ffpa_compile`。几何形状 `BWD_SHAPES` 取 `[(1, 8, 512, 320), (1, 8, 512, 512)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L37)

<a id="rule-abbd4d182df84"></a> `test_ffpa_bwd`。几何形状 `CAUSAL_BWD_SHAPES` 取 `[(4096, 64), (4096, 320), (8192, 512), (16384, 64), (16384, 320)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L911)

<a id="rule-e57d2bb9a81c4"></a> `test_ffpa_fwd`。几何形状 `CAUSAL_CROSS_SHAPES` 取 `[(1, 8192, 128), (128, 1024, 128), (128, 8192, 256), (1024, 4096, 128), (129, 2048, 512), (128, 4096, 512), (64, 2048, 1024)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1226)

<a id="rule-40be5989beee6"></a> `test_ffpa_fwd`。几何形状 `CAUSAL_SELF_SHAPES` 取 `[(64, 128), (128, 64), (1024, 128), (1024, 256), (4096, 128), (127, 128), (129, 256), (512, 320), (1024, 512), (512, 1024)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1212)

<a id="rule-5a23a53d8b1ed"></a> `test_ffpa_fwd`。几何形状 `CORRECTNESS_SHAPES` 取 `[(1, 8, 1024, 64), (1, 8, 1024, 128), (1, 16, 1024, 320), (1, 16, 1024, 512), (1, 32, 1024, 640), (1, 32, 4096, 128), (1, 48, 4096, 320)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L29)

<a id="rule-8358a9202c02d"></a> `test_ffpa_bwd`。几何形状 `CROSS_BWD_SHAPES` 取 `[(256, 4096, 64), (256, 8192, 320), (256, 16384, 512), (1024, 8192, 320)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1096)

<a id="rule-ceb7ca4efec0b"></a> `test_ffpa_fwd`。几何形状 `CROSS_SHAPES` 取 `[(128, 1024), (128, 8192), (1024, 128), (1024, 8192), (8191, 8192), (8192, 8191), (1, 4096)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1096)

<a id="rule-d4d5a35dbb6a6"></a> `test_modular_fmha_prefill`。几何形状 `FP16_SHAPE_PARAMS` 取 `[(1, 128, 128), (9, 256, 256), (1, 177, 977)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L733)

<a id="rule-3e958fd54214d"></a> `test_modular_fmha_prefill`。几何形状 `FUSION_SHAPE_PARAMS` 取 `[(1, 177, 977), (9, 177, 64), (9, 256, 256), (9, 177, 128)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L373)

<a id="rule-e794d3ecaa569"></a> `test_ffpa_compile`。几何形状 `FWD_SHAPES` 取 `[(1, 8, 1024, 320), (1, 8, 512, 512)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L32)

<a id="rule-00be2dde347d0"></a> `test_modular_fmha_prefill`。几何形状 `HEAD64_SHAPE_PARAMS` 取 `[(1, 128, 128), (9, 256, 256), (1, 177, 977)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L917)

<a id="rule-5480e0d4c78c2"></a> `test_fused_qk_rmsnorm_rope`。几何形状 `INTERLEAVED_SHAPES` 取 `[(1, 5, 12, 32), (1, 5, 12, 8), (1, 5, 48, 32), (2, 5, 12, 32), (1, 5, 6, 4), (4, 5, 12, 32), (1, 5, 12, 16), (1, 10, 12, 32)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_qk_rmsnorm_rope.py#L262)

<a id="rule-3ff8611a06676"></a> `test_fp4_quantize`。几何形状 `MXFP4_SHAPES` 取 `[(1, 128), (1, 1024), (3, 256), (16, 128), (64, 128), (128, 128), (256, 128), (512, 256), (128, 1024), (1024, 2048), (128, 16384)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L362)

<a id="rule-eb02288105b52"></a> `test_fused_qk_rmsnorm_rope`。几何形状 `NEOX_SHAPES` 取 `[(1, 5, 12, 8), (1, 5, 6, 4), (2, 5, 12, 32)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_qk_rmsnorm_rope.py#L273)

<a id="rule-9b6e4f984502f"></a> `test_fp4_quantize`。几何形状 `NVFP4_FP8_SHAPES` 取 `[(128, 64), (256, 128), (512, 256), (128, 1024)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1122)

<a id="rule-6b4b1828ca979"></a> `test_fp4_quantize`。几何形状 `NVFP4_SHAPES` 取 `[(1, 64), (1, 1024), (3, 128), (16, 64), (64, 128), (128, 64), (256, 128), (512, 256), (128, 1024), (1024, 2048), (128, 16384)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L606)

<a id="rule-cd4c791fb6f92"></a> `test_fp4_quantize`。几何形状 `NVFP4_TMA_SHAPES` 取 `[(4096, 8192), (8192, 4096), (16384, 2048), (32768, 1024), (16384, 4096), (8192, 8192)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1251)

<a id="rule-6d9153afdb157"></a> `test_fused_rmsnorm_silu`。几何形状 `RANDOM_SHAPES_FP8` 取 `[(32, 256), (1024, 512), (2048, 1024), (4096, 128), (8192, 640), (1560, 48), (24960, 48)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L330)

<a id="rule-3d20b901ddb64"></a> `test_fused_rmsnorm_silu`。几何形状 `RANDOM_SHAPES_NVFP4` 取 `[(32, 256), (1024, 512), (2048, 1024), (4096, 128)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L379)

<a id="rule-cf256a86b5733"></a> `test_fused_rmsnorm_silu`。几何形状 `ROUNDTRIP_SHAPES` 取 `[(1560, 256), (6240, 512), (24960, 1024)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L609)

<a id="rule-d30b7f5a1ca23"></a> `test_modular_fmha_prefill`。几何形状 `RPE_SHAPE_PARAMS` 取 `[(1, 128, 128), (1, 177, 977), (9, 256, 256)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1454)

<a id="rule-aeccf3d2a538e"></a> `test_fp4_kv_quantization`。几何形状 `SHAPES` 取 `[(128, 64), (256, 128), (1, 32), (2048, 2048)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L75)

<a id="rule-bafdba0dc6f5b"></a> `test_fp4_quantize`。几何形状 `SHAPES` 取 `[(128, 64), (256, 128), (120, 64), (200, 256), (2048, 2048)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L51)

<a id="rule-e983c0031fe3d"></a> `test_modular_fmha_prefill`。几何形状 `SINK_MHA_SHAPE_PARAMS` 取 `[(9, 256, 256), (1, 177, 977)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1201)

<a id="rule-11ef6603f47a5"></a> `test_modular_fmha_prefill`。几何形状 `SOFTCAP_SHAPE_PARAMS` 取 `[(1, 128, 200), (1, 200, 200), (2, 128, 300)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1586)

<a id="rule-d6e9196804b48"></a> `test_ffpa_fwd`。几何形状 `TRITON_FORWARD_SHAPES` 取 `[(1, 4, 128, 128, 320, False), (1, 4, 129, 257, 320, False), (1, 4, 128, 128, 512, True), (1, 8, 64, 512, 512, True)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L850)

<a id="rule-849e5a366a5ab"></a> `test_fp4_quantize_padding`。几何形状 `UNALIGNED_M_SHAPES` 取 `[(17, 512), (33, 1024), (1025, 1024), (1025, 6144)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L19)

<a id="rule-eb5de7d782bb0"></a> `gemm_base`。几何形状 `_OVERRIDE_SHAPE_CACHE_M` 取 `8192`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2508)

<a id="rule-a3e6c77d29af0"></a> `gemm_bf16_fp4_cudnn`。几何形状 `_OVERRIDE_SHAPE_CACHE_M` 取 `8192`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L43)

<a id="rule-28cd7993f7af7"></a> `bench_mxfp4_quantize_backend_comparison`。坐标布局 `LAYOUTS_BY_NAME` 取 `{'swizzled_128x4': SfLayout.layout_128x4, 'swizzled_8x4': SfLayout.layout_8x4, 'linear': SfLayout.layout_linear}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp4_quantize_backend_comparison.py#L53)

<a id="rule-2b637ab1da848"></a> `bench_mxfp8_quantize_backend_comparison`。坐标布局 `LAYOUTS_BY_NAME` 取 `{'swizzled_128x4': SfLayout.layout_128x4, 'swizzled_8x4': SfLayout.layout_8x4, 'linear': SfLayout.layout_linear}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp8_quantize_backend_comparison.py#L52)

<a id="rule-c349ffa5591dc"></a> `bench_nvfp4_quantize_backend_comparison`。坐标布局 `LAYOUTS_BY_NAME` 取 `{'swizzled_128x4': SfLayout.layout_128x4, 'swizzled_8x4': SfLayout.layout_8x4, 'linear': SfLayout.layout_linear}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L68)

<a id="rule-e15cf0f143fcd"></a> `test_fp4_quantize`。坐标布局 `MXFP4_SF_LAYOUTS` 取 `[SfLayout.layout_128x4, SfLayout.layout_8x4, SfLayout.layout_linear]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L520)

<a id="rule-c71e07eea843b"></a> `test_fp8_quantize`。坐标布局 `MXFP8_SF_LAYOUTS` 取 `[SfLayout.layout_128x4, SfLayout.layout_8x4, SfLayout.layout_linear]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L889)

<a id="rule-becde849b9f71"></a> `test_fp4_quantize`。坐标布局 `NVFP4_ROUNDTRIP_SF_LAYOUTS` 取 `[SfLayout.layout_128x4, SfLayout.layout_linear]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L627)

<a id="rule-ff699c0d5aaf9"></a> `test_fp4_quantize`。坐标布局 `NVFP4_SF_LAYOUTS` 取 `[SfLayout.layout_128x4, SfLayout.layout_8x4, SfLayout.layout_linear]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L625)

<a id="rule-df97de899d5c4"></a> `mxfp4_quantize`。坐标布局 `SF_LAYOUT_128x4` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L71)

<a id="rule-763958ccba4ff"></a> `mxfp8_quantize`。坐标布局 `SF_LAYOUT_128x4` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L90)

<a id="rule-2d82d21442221"></a> `nvfp4_quantize`。坐标布局 `SF_LAYOUT_128x4` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L81)

<a id="rule-d2563da0f5245"></a> `mxfp4_quantize`。坐标布局 `SF_LAYOUT_8x4` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L72)

<a id="rule-f9840545c2ac1"></a> `mxfp8_quantize`。坐标布局 `SF_LAYOUT_8x4` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L91)

<a id="rule-a61737a795f4f"></a> `nvfp4_quantize`。坐标布局 `SF_LAYOUT_8x4` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L82)

<a id="rule-469c1d5b77d79"></a> `mxfp4_quantize`。坐标布局 `SF_LAYOUT_LINEAR` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L73)

<a id="rule-1914bbc06c446"></a> `mxfp8_quantize`。坐标布局 `SF_LAYOUT_LINEAR` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L92)

<a id="rule-3b1babaf409c4"></a> `nvfp4_quantize`。坐标布局 `SF_LAYOUT_LINEAR` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L83)

<a id="rule-d5287d537ce94"></a> `dlpack_to_mdspan`。坐标布局 `__is_layout_left` 取 `::cuda::std::is_same_v<_LayoutPolicy, ::cuda::std::layout_left>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L90)

<a id="rule-548b4777105a4"></a> `dlpack_to_mdspan`。坐标布局 `__is_layout_left` 取 `::cuda::std::is_same_v<_LayoutPolicy, ::cuda::std::layout_left>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L146)

<a id="rule-4696fb46eb28b"></a> `dlpack_to_mdspan`。坐标布局 `__is_layout_right` 取 `::cuda::std::is_same_v<_LayoutPolicy, ::cuda::std::layout_right>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L89)

<a id="rule-835e7af11498b"></a> `dlpack_to_mdspan`。坐标布局 `__is_layout_right` 取 `::cuda::std::is_same_v<_LayoutPolicy, ::cuda::std::layout_right>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L145)

<a id="rule-d716fe26f3a08"></a> `global_memory_coalescing`。块配置 `BLOCK_PERM_TILE_BYTES` 取 `BLOCK_PERM_THREADS * VEC_BYTES`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L327)

<a id="rule-3d96b308bf81d"></a> `global_memory_coalescing`。块配置 `BLOCK_PERM_UNIT8` 取 `8`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L325)

<a id="rule-b37f7bdd5da0f"></a> `global_memory_coalescing`。块配置 `BLOCK_PERM_UNITS8` 取 `BLOCK_PERM_THREADS // BLOCK_PERM_UNIT8`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L326)

<a id="rule-352c6d98239ac"></a> `clc_bench`。块配置 `BLOCK_SIZE_K` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L42)

<a id="rule-e2a84b9d5ff33"></a> `clc_bench`。块配置 `BLOCK_SIZE_Q` 取 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L41)

<a id="rule-19d57322668af"></a> `fp4_kv_dequantization`。块配置 `BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_dequantization.cu#L161)

<a id="rule-7cc78bfcda208"></a> `fp4Quantize`。块配置 `BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp4Quantize.cpp#L231)

<a id="rule-b7efb05e55b8f"></a> `test_fp4_quantize`。块配置 `BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L65)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
