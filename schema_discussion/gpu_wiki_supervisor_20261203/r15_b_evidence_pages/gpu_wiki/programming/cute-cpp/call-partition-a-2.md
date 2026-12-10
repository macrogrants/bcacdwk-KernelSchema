# partition_A · 调用时的参数与作用域（2）

按所选 MMA 的 A 操作数映射取当前线程分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c0930fade60306"></a> `TiledBMM2`：A tensor为 `gK`。 [tgv_gqa.cuh 第 646 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L646)

<a id="args-7350642a8a2a13"></a> `TiledBMM2`：A tensor为 `gV`。 [tgv_gqa.cuh 第 678 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L678)

<a id="args-e3a1771bad4b48"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：A tensor为 `smem_att`。 [decode_mla_cute_sm80.cuh 第 292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L292)

<a id="args-5187324296e264"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：A tensor为 `sK`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 217 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L217)

<a id="args-7b78f73b621860"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：A tensor为 `sVTma(_, _, 0)`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 219 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L219)

<a id="args-dcd1f601d9ca36"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：A tensor为 `sK`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 210 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L210)

<a id="args-213d94b6c74813"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：A tensor为 `sVTma(_, _, 0)`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 212 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L212)

<a id="args-78a69ebe8fe6e7"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：A tensor为 `sK`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 214 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L214)

<a id="args-c68d08cb8a8668"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：A tensor为 `sV`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 216 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L216)

<a id="args-1733f52ba78674"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：A tensor为 `sK`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 234 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L234)

<a id="args-0a964724e46231"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：A tensor为 `sVTma(_, _, 0)`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 236 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L236)

<a id="args-31cb056339a86f"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：A tensor为 `sK`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 223 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L223)

<a id="args-bbe060fd34365d"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：A tensor为 `sVTma(_, _, 0)`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 225 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L225)

<a id="args-602f7f71572a27"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：A tensor为 `gAtt`。 [kernels.cuh 第 409 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L409)

<a id="args-797e2ad42221ae"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：A tensor为 `sQ`。 [kernels.cuh 第 306 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L306)

<a id="args-72a211bd843e8d"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：A tensor为 `sB`。 [kernels.cuh 第 405 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L405)

<a id="args-21737f45174cf2"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：A tensor为 `sQ`。 [stem_kernels.cuh 第 842 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L842)

[返回partition_A 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
