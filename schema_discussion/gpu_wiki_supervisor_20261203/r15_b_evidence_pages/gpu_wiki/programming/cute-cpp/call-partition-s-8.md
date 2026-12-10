# partition_S · 调用时的参数与作用域（8）

以 Copy 的线程/值布局取得源端分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1a108c53100929"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：源 tensor为 `sO_divided(_, _, k)`。 [phase1.cuh 第 370 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L370)

<a id="args-b5f3a747223664"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：源 tensor为 `sO_divided(_, _, k2)`。 [phase1.cuh 第 378 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L378)

<a id="args-c798230fc22f9e"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`：源 tensor为 `sO`。 [epilogue.cuh 第 35 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L35)

<a id="args-c5a5cb7ecfc3eb"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：源 tensor为 `smem_ckv_local_tiles`。 [decode_mla_cute_sm80.cuh 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L260)

<a id="args-d2136597a2aeac"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：源 tensor为 `smem_ckv_trans`。 [decode_mla_cute_sm80.cuh 第 305 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L305)

<a id="args-64e529c5e264b3"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：源 tensor为 `smem_kpe_local_tiles`。 [decode_mla_cute_sm80.cuh 第 275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L275)

<a id="args-0ff68d679d977e"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：源 tensor为 `smem_q_nope_local_tiles`。 [decode_mla_cute_sm80.cuh 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L254)

<a id="args-c6f67392e2999b"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：源 tensor为 `smem_q_pe_local_tiles`。 [decode_mla_cute_sm80.cuh 第 272 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L272)

<a id="args-fe24287b283cfc"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gK`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 104 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L104)

<a id="args-c751bfc155171e"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gKS`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 106 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L106)

<a id="args-21191cdedd6872"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gQ`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 103 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L103)

<a id="args-7f51ffb7466d8a"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gV`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 105 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L105)

<a id="args-3f1f5784c855ae"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `sKS`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 111 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L111)

<a id="args-34d69252bb4636"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `sVTma`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 255 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L255)

<a id="args-3d87f0ff816f77"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gK`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 96 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L96)

<a id="args-32f68b15069c53"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gQ`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 95 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L95)

<a id="args-775c5b5033920e"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gV`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 97 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L97)

<a id="args-52d731aa9dd0f0"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：源 tensor为 `sVTma`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 244 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L244)

<a id="args-18bf7085ae0fde"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gK`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 121 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L121)

<a id="args-a4a02065aa263e"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gQ`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 120 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L120)

<a id="args-72e430adf619f9"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gV`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 122 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L122)

<a id="args-467eee27bbe9c7"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gK`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 139 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L139)

<a id="args-365fa03c84be7f"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gKS`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L141)

<a id="args-c4a937a7dcf538"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gQ`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 138 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L138)

<a id="args-6ae3e26e27eb7c"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gV`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 140 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L140)

<a id="args-5881516b3604bf"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `sKS`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 146 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L146)

<a id="args-7f042f31fc7ceb"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `sVTma`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 288 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L288)

<a id="args-ba9cefafbdc0c8"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gK`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 130 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L130)

<a id="args-a1b641edbde0f6"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gQ`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L129)

<a id="args-836959d60c1c92"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `gV`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 131 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L131)

<a id="args-78681d9dbd2a45"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：源 tensor为 `sVTma`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 273 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L273)

<a id="args-2331195bc07ad3"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：源 tensor为 `gK`。 [kernels.cuh 第 293 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L293)

<a id="args-44831ca463e077"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：源 tensor为 `gKS`。 [kernels.cuh 第 1561 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1561)

<a id="args-6622fbe5714af5"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：源 tensor为 `gQ`。 [kernels.cuh 第 292 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L292)

<a id="args-aaf739bcdd4828"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：源 tensor为 `gQS`。 [kernels.cuh 第 1065 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1065)

<a id="args-6748a71ac742e8"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：源 tensor为 `gV`。 [kernels.cuh 第 294 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L294)

<a id="args-af2c905f0afb33"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：源 tensor为 `sY`。 [kernels.cuh 第 559 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L559)

<a id="args-20223392740d54"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：源 tensor为 `gA`。 [kernels.cuh 第 269 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L269)

<a id="args-8dcc17efbf1108"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：源 tensor为 `gAS`。 [kernels.cuh 第 607 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L607)

<a id="args-6604d7c0b733b4"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：源 tensor为 `gB`。 [kernels.cuh 第 272 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L272)

<a id="args-845ed335d297a9"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：源 tensor为 `gBS`。 [kernels.cuh 第 610 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L610)

<a id="args-f1b05b7af093ed"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：源 tensor为 `sCT`。 [kernels.cuh 第 516 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L516)

<a id="args-09bec1d0be6325"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：源 tensor为 `gK`。 [stem_kernels.cuh 第 748 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L748)

<a id="args-f46c10c59c7a64"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：源 tensor为 `gQ`。 [stem_kernels.cuh 第 745 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L745)

<a id="args-cecdd7dd38d353"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：源 tensor为 `sLogits`。 [stem_kernels.cuh 第 1003 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1003)

<a id="args-d94ef6c02ef3a0"></a> `traits_vec_t`：源 tensor为 `sV_tile`。 [utils.cuh 第 503 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L503)

<a id="args-725241e9c6524c"></a> `traits_vec_t`：源 tensor为 `sVt_tile`。 [utils.cuh 第 508 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L508)

[返回partition_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
