# PORTABLE · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7ee31acb31922"></a> `hgemm_mma_stage_tn_swizzle`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L647)

<a id="rule-fefe2357b5273"></a> `hgemm_mma_stage_tn_swizzle_x2`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L652)

<a id="rule-03e3f5b6b4bcf"></a> `hgemm_mma_stage_tn_swizzle_x2`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L834)

<a id="rule-cc832e1e21b29"></a> `hgemm_mma_stage_tn_swizzle_x4`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L684)

<a id="rule-a27bce268b9ac"></a> `hgemm_mma_stage_tn_swizzle_x4`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L905)

<a id="rule-54f9d8b1e4756"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L532)

<a id="rule-b035dfab87bb8"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L544)

<a id="rule-76959655fa32a"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L556)

<a id="rule-eb3f1819444eb"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L586)

<a id="rule-59794e06f8469"></a> `mma_simple_swizzle`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mma_simple_swizzle.cu#L226)

<a id="rule-688511a0472ed"></a> `utils`。MMA 组织 `NUM_MMA_KV` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L105)

<a id="rule-85e78fa84fc38"></a> `utils`。MMA 组织 `NUM_MMA_KV` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L102)

<a id="rule-3ef1a88ea8482"></a> `utils`。MMA 组织 `NUM_MMA_KV` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L99)

<a id="rule-c8762ab5431d8"></a> `utils`。MMA 组织 `NUM_MMA_KV` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L96)

<a id="rule-b4b442bdc62ee"></a> `utils`。MMA 组织 `NUM_MMA_Q` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L83)

<a id="rule-dbed389855d81"></a> `utils`。MMA 组织 `NUM_MMA_Q` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L86)

<a id="rule-d331dd4bd22f3"></a> `hgemm_wmma`。MMA 组织 `WMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L655)

<a id="rule-d7ef96a044907"></a> `hgemm_wmma`。MMA 组织 `WMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L679)

<a id="rule-9bc9bb75d0058"></a> `hgemm_wmma`。MMA 组织 `WMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L709)

<a id="rule-a913d79673006"></a> `hgemm_wmma`。MMA 组织 `WMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L744)

<a id="rule-51560535b3c76"></a> `hgemm_wmma`。MMA 组织 `WMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L779)

<a id="rule-88b0907939d33"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1036)

<a id="rule-a5b2faeb17de0"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1158)

<a id="rule-b086f75df7e27"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1296)

<a id="rule-d1b8788620bf5"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1416)

<a id="rule-6b3dacff9c1b8"></a> `sgemm_wmma_tf32_stage`。MMA 组织 `WMMA_K` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L601)

<a id="rule-0756e840aceec"></a> `sgemm_wmma_tf32_stage`。MMA 组织 `WMMA_K` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L685)

<a id="rule-7c320b4509325"></a> `hgemm_wmma`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L653)

<a id="rule-14631b520389c"></a> `hgemm_wmma`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L677)

<a id="rule-3ef82bc04fbf8"></a> `hgemm_wmma`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L707)

<a id="rule-3276929aa11ea"></a> `hgemm_wmma`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L742)

<a id="rule-70ac079bfcf67"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1034)

<a id="rule-03b2f870c213b"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1156)

<a id="rule-6db6ec0d9a284"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1294)

<a id="rule-8d5fff811b99c"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1414)

<a id="rule-492a68c9f0ade"></a> `sgemm_wmma_tf32_stage`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L599)

<a id="rule-f0ad451717b69"></a> `sgemm_wmma_tf32_stage`。MMA 组织 `WMMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L683)

<a id="rule-1a384fdfb86a0"></a> `hgemm_wmma`。MMA 组织 `WMMA_M` 取 `32`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L777)

<a id="rule-780beb52e3621"></a> `hgemm_wmma`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L654)

<a id="rule-a8ca45bc8b703"></a> `hgemm_wmma`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L678)

<a id="rule-77214e1e4e587"></a> `hgemm_wmma`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L708)

<a id="rule-2b1b5954a222f"></a> `hgemm_wmma`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L743)

<a id="rule-fe0e1639f2ed0"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1035)

<a id="rule-ddc466cb67fb3"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1157)

<a id="rule-aac4ff289dc6d"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1295)

<a id="rule-bc100ad5a953a"></a> `hgemm_wmma_stage`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1415)

<a id="rule-6e36e215f815a"></a> `sgemm_wmma_tf32_stage`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L600)

<a id="rule-12cfd3582917b"></a> `sgemm_wmma_tf32_stage`。MMA 组织 `WMMA_N` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L684)

<a id="rule-bbfb129481fcd"></a> `hgemm_wmma`。MMA 组织 `WMMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L778)

<a id="rule-f3127d80eb1d7"></a> `conf`。MMA 组织 `autosummary_generate` 取 `True`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/conf.py#L237)

<a id="rule-c6d2298e9cf35"></a> `conf`。MMA 组织 `autosummary_generate` 取 `True`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/conf.py#L45)

<a id="rule-aa36f1b67bbcb"></a> `conf`。MMA 组织 `autosummary_imported_members` 取 `False`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/conf.py#L236)

<a id="rule-57247db7255d7"></a> `example`。MMA 组织 `gemma_h` 取 `4608`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/example.py#L135)

<a id="rule-7d7043458e91f"></a> `ffpa_attn_fwd_fp16_hdim1024`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim1024.cu#L20)

<a id="rule-141c244ec1305"></a> `ffpa_attn_fwd_fp16_hdim1024`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim1024.cu#L60)

<a id="rule-3425e0c9d1a09"></a> `ffpa_attn_fwd_fp16_hdim256`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim256.cu#L20)

<a id="rule-b997bc526db2e"></a> `ffpa_attn_fwd_fp16_hdim256`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim256.cu#L60)

<a id="rule-9c0479806215a"></a> `ffpa_attn_fwd_fp16_hdim320`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim320.cu#L20)

<a id="rule-4fb1d5ef70648"></a> `ffpa_attn_fwd_fp16_hdim320`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim320.cu#L60)

<a id="rule-688648322709b"></a> `ffpa_attn_fwd_fp16_hdim384`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim384.cu#L20)

<a id="rule-00501d157208e"></a> `ffpa_attn_fwd_fp16_hdim384`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim384.cu#L60)

<a id="rule-f67fe3f802cb5"></a> `ffpa_attn_fwd_fp16_hdim448`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim448.cu#L20)

<a id="rule-7e352a25166cd"></a> `ffpa_attn_fwd_fp16_hdim448`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim448.cu#L60)

<a id="rule-1acd1c9e55d06"></a> `ffpa_attn_fwd_fp16_hdim512`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim512.cu#L20)

<a id="rule-d12170abe02e9"></a> `ffpa_attn_fwd_fp16_hdim512`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim512.cu#L60)

<a id="rule-9c2c0ed39e48f"></a> `ffpa_attn_fwd_fp16_hdim576`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim576.cu#L20)

<a id="rule-0d083a521e5db"></a> `ffpa_attn_fwd_fp16_hdim576`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim576.cu#L60)

<a id="rule-40b63146bc8ae"></a> `ffpa_attn_fwd_fp16_hdim640`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim640.cu#L20)

<a id="rule-36352605f7ef6"></a> `ffpa_attn_fwd_fp16_hdim640`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim640.cu#L60)

<a id="rule-5911d6c979bf8"></a> `ffpa_attn_fwd_fp16_hdim704`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim704.cu#L20)

<a id="rule-56769928615f7"></a> `ffpa_attn_fwd_fp16_hdim704`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim704.cu#L60)

<a id="rule-c0059df9483c6"></a> `ffpa_attn_fwd_fp16_hdim768`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim768.cu#L20)

<a id="rule-8c0b16e7b3be8"></a> `ffpa_attn_fwd_fp16_hdim768`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim768.cu#L60)

<a id="rule-d59a12773bf99"></a> `ffpa_attn_fwd_fp16_hdim832`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim832.cu#L20)

<a id="rule-fc88541cd5bdf"></a> `ffpa_attn_fwd_fp16_hdim832`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim832.cu#L60)

<a id="rule-2106f466d16c0"></a> `ffpa_attn_fwd_fp16_hdim896`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim896.cu#L20)

<a id="rule-844dc02f23181"></a> `ffpa_attn_fwd_fp16_hdim896`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim896.cu#L60)

<a id="rule-047bf3a981723"></a> `ffpa_attn_fwd_fp16_hdim960`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim960.cu#L20)

<a id="rule-12428b42899ed"></a> `ffpa_attn_fwd_fp16_hdim960`。MMA 组织 `kMmaAccFloat32PV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim960.cu#L60)

<a id="rule-5efc3312aab9c"></a> `ffpa_attn_fwd_bf16_hdim1024`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim1024.cu#L20)

<a id="rule-7b36dce4ab647"></a> `ffpa_attn_fwd_bf16_hdim256`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim256.cu#L20)

<a id="rule-8b6941f5e6be2"></a> `ffpa_attn_fwd_bf16_hdim320`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim320.cu#L20)

<a id="rule-693974b5ce803"></a> `ffpa_attn_fwd_bf16_hdim384`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim384.cu#L20)

<a id="rule-ed9838a02c8a9"></a> `ffpa_attn_fwd_bf16_hdim448`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim448.cu#L20)

<a id="rule-411fe896fe1b8"></a> `ffpa_attn_fwd_bf16_hdim512`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim512.cu#L20)

<a id="rule-9d3554422c940"></a> `ffpa_attn_fwd_bf16_hdim576`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim576.cu#L20)

<a id="rule-182800592f966"></a> `ffpa_attn_fwd_bf16_hdim640`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim640.cu#L20)

<a id="rule-0b6956ed1d333"></a> `ffpa_attn_fwd_bf16_hdim704`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim704.cu#L20)

<a id="rule-3f2b5b1b97123"></a> `ffpa_attn_fwd_bf16_hdim768`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim768.cu#L20)

<a id="rule-f0a88597441f1"></a> `ffpa_attn_fwd_bf16_hdim832`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim832.cu#L20)

<a id="rule-dce6d56041747"></a> `ffpa_attn_fwd_bf16_hdim896`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim896.cu#L20)

<a id="rule-dbe31c2d7a475"></a> `ffpa_attn_fwd_bf16_hdim960`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim960.cu#L20)

<a id="rule-c988a6bd10aa4"></a> `ffpa_attn_fwd_fp16_hdim1024`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim1024.cu#L62)

<a id="rule-9bee19bb22406"></a> `ffpa_attn_fwd_fp16_hdim256`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim256.cu#L62)

<a id="rule-52caa8cf7a7f8"></a> `ffpa_attn_fwd_fp16_hdim320`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim320.cu#L62)

<a id="rule-3dda9ea17e819"></a> `ffpa_attn_fwd_fp16_hdim384`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim384.cu#L62)

<a id="rule-e672d07be6a31"></a> `ffpa_attn_fwd_fp16_hdim448`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim448.cu#L62)

<a id="rule-da444611e936b"></a> `ffpa_attn_fwd_fp16_hdim512`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim512.cu#L62)

<a id="rule-6189fa4c0702e"></a> `ffpa_attn_fwd_fp16_hdim576`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim576.cu#L62)

<a id="rule-154e21979eaca"></a> `ffpa_attn_fwd_fp16_hdim640`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim640.cu#L62)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
