# partition_D · 调用时的参数与作用域（7）

以同一 Copy 的目标 TV 布局取得目标分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4fbf63fc47ee9f"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sK`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 125 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L125)

<a id="args-a660d8507614bc"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sP`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 251 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L251)

<a id="args-d4e9223c278699"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sQ`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 124 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L124)

<a id="args-cef4323ccc7263"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sV`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 126 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L126)

<a id="args-29014fad222d21"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sK`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 144 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L144)

<a id="args-58b988cbd33a9a"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sP(_, _, iwarpgroup)`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 284 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L284)

<a id="args-fb248ece225052"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sQ`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 143 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L143)

<a id="args-88afae61e6a160"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sVTma`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 145 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L145)

<a id="args-3504a0bc1ab8aa"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sVTma(_, _, 0)`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 289 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L289)

<a id="args-fc76077d541600"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sK`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 134 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L134)

<a id="args-c240eff8e97d3a"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sP(_, _, iwarpgroup)`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 269 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L269)

<a id="args-34b7d61db6bff9"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sQ`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L133)

<a id="args-ead5978f5a9cae"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sVTma`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L135)

<a id="args-0685be90dfd208"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sVTma(_, _, 0)`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 274 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L274)

<a id="args-dd5a2dde020e59"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：目标 tensor为 `cY`。 [kernels.cuh 第 560 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L560)

<a id="args-228496cfc5192e"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：目标 tensor为 `sK`。 [kernels.cuh 第 297 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L297)

<a id="args-c2de325068ef49"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：目标 tensor为 `sKSC`。 [kernels.cuh 第 1567 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1567)

<a id="args-b379512db36f4c"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：目标 tensor为 `sQ`。 [kernels.cuh 第 296 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L296)

<a id="args-08035f24ddb8aa"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：目标 tensor为 `sQS`。 [kernels.cuh 第 1070 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1070)

<a id="args-fc6c05e8eda963"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：目标 tensor为 `sV`。 [kernels.cuh 第 298 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L298)

<a id="args-2096ac64d2a7c1"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：目标 tensor为 `sY`。 [kernels.cuh 第 548 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L548)

<a id="args-019f6606d61a4f"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：目标 tensor为 `gD`。 [kernels.cuh 第 517 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L517)

<a id="args-41ed924b2a378b"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：目标 tensor为 `sA`。 [kernels.cuh 第 270 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L270)

<a id="args-b6ed263141e432"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：目标 tensor为 `sAS`。 [kernels.cuh 第 608 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L608)

<a id="args-de1fdad22d35a3"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：目标 tensor为 `sB`。 [kernels.cuh 第 273 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L273)

<a id="args-38d809e280fddf"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：目标 tensor为 `sBS`。 [kernels.cuh 第 611 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L611)

<a id="args-b4d2c164f3c2be"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：目标 tensor为 `sCT`。 [kernels.cuh 第 503 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L503)

<a id="args-39d9ade6dc4051"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：目标 tensor为 `gLogits`。 [stem_kernels.cuh 第 1005 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1005)

<a id="args-9d7bd7592e9c59"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：目标 tensor为 `sK`。 [stem_kernels.cuh 第 749 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L749)

<a id="args-f94ec9fda169f6"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：目标 tensor为 `sLogits`。 [stem_kernels.cuh 第 990 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L990)

<a id="args-ca85611c99de47"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：目标 tensor为 `sQ`。 [stem_kernels.cuh 第 746 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L746)

<a id="args-0c549a2dc2ba25"></a> `traits_vec_t`：目标 tensor为 `sV_tile`。 [utils.cuh 第 504 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L504)

<a id="args-aef14a92d2936d"></a> `traits_vec_t`：目标 tensor为 `sVt_tile`。 [utils.cuh 第 509 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L509)

[返回partition_D 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
