# SM90 · 内核配置如何取值（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c6c5ce5419bed"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L41)

<a id="rule-829a1bf76b91a"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。步幅 `kTaskStride` 取 `dynamic::kTaskScheduleInfoStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L42)

<a id="rule-d88ee9e3d0361"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。线程数 `kMathThreads` 取 `size(TiledMmaQK{}) * kWarpGroupN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L40)

<a id="rule-d78106531679a"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)`。tile 配置 `num_tile_full` 取 `task.num_tile_full`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L149)

<a id="rule-67ef140f2a200"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)`。tile 配置 `num_tile_kv` 取 `task.num_tile_kv`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L148)

<a id="rule-65b03d9269220"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)`。块配置 `num_blocks` 取 `task.num_blocks`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L147)

<a id="rule-ad46b7a3bbb54"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。tile 配置 `num_tile_causal` 取 `task.num_tile_causal`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L273)

<a id="rule-5fe039f2b69a1"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。tile 配置 `num_tile_full` 取 `task.num_tile_full`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L272)

<a id="rule-da0a2375da6f1"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。tile 配置 `num_tile_kv` 取 `task.num_tile_kv`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L271)

<a id="rule-4752d085a665a"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。参与组或分组 `idx_in_warpgroup` 取 `idx % 128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L197)

<a id="rule-cdaaaf76c2a8f"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。参与组或分组 `ilane_in_warpgroup` 取 `idx_in_warpgroup % 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L199)

<a id="rule-f354ab86c8a2a"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。参与组或分组 `iwarp_in_warpgroup` 取 `idx_in_warpgroup / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L198)

<a id="rule-b2f0ccd369a6c"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。参与组或分组 `kIWarpgroup` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L202)

<a id="rule-61e82140a5320"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，条件分支 (is_leader_in_load)`。块配置 `kBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L168)

<a id="rule-21f705f36fe50"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`。warp 数 `kMathWarps` 取 `kMathThreads / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L48)

<a id="rule-4bef11490a1ba"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L49)

<a id="rule-7ab611c09d52a"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`。线程数 `kMathThreads` 取 `size(TiledMmaQK{}) * kWarpGroupN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L47)

<a id="rule-02e2fd48aab8a"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)`。块配置 `kBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L176)

<a id="rule-09c3da3f652a2"></a> `::smallm_bf16_dim128_static_async`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L159)

<a id="rule-1334de97503bf"></a> `::smallm_bf16_dim128_static_async`。tile 配置 `kTileM` 取 `decltype(tilem_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L175)

<a id="rule-3f7a15775b0ff"></a> `::smallm_bf16_dim128_static_async`。tile 配置 `kTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L158)

<a id="rule-f14ce20109cb2"></a> `::smallm_bf16_dim128_static_async`。tile 配置 `kTileV` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L160)

<a id="rule-73e60958d7ce5"></a> `::smallm_bf16_dim128_static_async`。块配置 `kBlockSize` 取 `decltype(block_size_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L176)

<a id="rule-057d55c385239"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_async`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L222)

<a id="rule-ef8882291c0ec"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_async`。tile 配置 `kTileM` 取 `decltype(tilem_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L242)

<a id="rule-052b2b8b2acc9"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_async`。tile 配置 `kTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L221)

<a id="rule-48b9d67f9230e"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_async`。tile 配置 `kTileV` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L223)

<a id="rule-62a7be01de185"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_async`。块配置 `kBlockSize` 取 `decltype(block_size_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L243)

<a id="rule-573ec87fa773e"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_async`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L200)

<a id="rule-652f4cc0d5d6d"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_async`。tile 配置 `kTileM` 取 `decltype(tilem_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L221)

<a id="rule-699c92b2ee5cd"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_async`。tile 配置 `kTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L199)

<a id="rule-2380afd05ea2d"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_async`。tile 配置 `kTileV` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L201)

<a id="rule-688a00114ff37"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_async`。参与组或分组 `kWarpGroupN` 取 `decltype(wgn_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L224)

<a id="rule-c16cf94e90be8"></a> `::smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_async`。块配置 `kBlockSize` 取 `decltype(block_size_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L222)

<a id="rule-e40c6baf2678c"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_async`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L206)

<a id="rule-c1b557c70570c"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_async`。tile 配置 `kTileM` 取 `decltype(tilem_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L226)

<a id="rule-61006a81f4bc9"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_async`。tile 配置 `kTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L205)

<a id="rule-8ef14b2c4dfd7"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_async`。tile 配置 `kTileV` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L207)

<a id="rule-3c14c4b15160c"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_async`。块配置 `kBlockSize` 取 `decltype(block_size_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L227)

<a id="rule-8b2c0b03b2a97"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_async`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L183)

<a id="rule-9a7d6f39621c3"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_async`。tile 配置 `kTileM` 取 `decltype(tilem_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L204)

<a id="rule-5b7b8bbe274e2"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_async`。tile 配置 `kTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L182)

<a id="rule-81b8f54a4f088"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_async`。tile 配置 `kTileV` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L184)

<a id="rule-af29c349318b4"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_async`。参与组或分组 `kWarpGroupN` 取 `decltype(wgn_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L208)

<a id="rule-4f2fb8c1e9e11"></a> `::smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_async`。块配置 `kBlockSize` 取 `decltype(block_size_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L205)

<a id="rule-7bed82ec9462d"></a> `::splitk_reduce`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_UTIL_KERNELS_CUH_`。线程布局 `kItemsPerThread` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/util_kernels.cuh#L659)

<a id="rule-cedbd48a62f75"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaMPerEpiM` 取 `epi_tile_m / mma_tile_m`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L904)

<a id="rule-e4a3843ba6932"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaMPerEpiM` 取 `epi_tile_m / mma_tile_m`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L827)

<a id="rule-4bbb38347e685"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaMPerEpiM` 取 `epi_tile_m / mma_tile_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L940)

<a id="rule-b1f740bac90ca"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaMPerEpiM` 取 `epi_tile_m / mma_tile_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L904)

<a id="rule-48d7dfd4b96f8"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaMPerEpiM` 取 `epi_tile_m / mma_tile_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L827)

<a id="rule-e2548f85b9148"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaMPerEpiM` 取 `epi_tile_m / mma_tile_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L827)

<a id="rule-e4a9cfdb05c97"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaMPerEpiM` 取 `epi_tile_m / mma_tile_m`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L827)

<a id="rule-2b812a7d28736"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaNPerEpiN` 取 `epi_tile_n / mma_tile_n`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L905)

<a id="rule-8e413ec02f34d"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaNPerEpiN` 取 `epi_tile_n / mma_tile_n`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L828)

<a id="rule-db93b7ebba166"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaNPerEpiN` 取 `epi_tile_n / mma_tile_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L941)

<a id="rule-baa08349303f2"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaNPerEpiN` 取 `epi_tile_n / mma_tile_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L905)

<a id="rule-fb1753505d2bc"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaNPerEpiN` 取 `epi_tile_n / mma_tile_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L828)

<a id="rule-749c9464803d8"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaNPerEpiN` 取 `epi_tile_n / mma_tile_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L828)

<a id="rule-7de7d17fb1688"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。MMA 组织 `MmaNPerEpiN` 取 `epi_tile_n / mma_tile_n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L828)

<a id="rule-6976cd9199fc7"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L1011)

<a id="rule-ff1de7a617104"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L775)

<a id="rule-b053e31f55b4e"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L938)

<a id="rule-ae437cf0a5e72"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L1088)

<a id="rule-3510fcce276c1"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L1011)

<a id="rule-aaf06c1c663f9"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L976)

<a id="rule-8fb33d7905585"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L933)

<a id="rule-3a957fcfeacd8"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L938)

<a id="rule-8837862e17af8"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L938)

<a id="rule-a0b73d1deb188"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(CtaTileMNK{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L897)

<a id="rule-ee79c55dbcd4c"></a> `::tensormaps_init`。数量 `NumInputTensors` 取 `(is_destination_supported ? NumEpilogueWarpGroups : 0) + (is_source_supported ? 1 : 0)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L1135)

<a id="rule-f6ed10a1d9177"></a> `::tensormaps_init`。数量 `NumInputTensors` 取 `NumEpilogueWarpGroups + (cute::is_void_v<ElementC> ? 0 : 1)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L1055)

<a id="rule-c6485a29d59a5"></a> `::tensormaps_init`。数量 `NumInputTensors` 取 `NumEpilogueWarpGroups + (cute::is_void_v<ElementC> ? 0 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L1055)

<a id="rule-36a9f4add2ed9"></a> `::tensormaps_init`。数量 `NumInputTensors` 取 `NumEpilogueWarpGroups + (cute::is_void_v<ElementC> ? 0 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L1020)

<a id="rule-83aa55a96d725"></a> `::testEVTAuxStoreWithoutD`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。几何形状 `TileShapeK` 取 `cute::size<2>(typename Gemm::GemmKernel::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L103)

<a id="rule-7f77ffb893ebb"></a> `::testEVTAuxStoreWithoutD`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。几何形状 `TileShapeK` 取 `cute::size<2>(typename Gemm::GemmKernel::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L103)

<a id="rule-767cfa9c1e4b5"></a> `::testEVTAuxStoreWithoutD`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。流水级数 `Stages` 取 `Gemm::GemmKernel::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L102)

<a id="rule-9e4d9ce4f524b"></a> `::testEVTAuxStoreWithoutD`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。流水级数 `Stages` 取 `Gemm::GemmKernel::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L102)

<a id="rule-0b767d4eee876"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L295)

<a id="rule-f88316bd27178"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L264)

<a id="rule-bc6d03bee63f3"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L207)

<a id="rule-dc56fba655a4d"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L264)

<a id="rule-dfe065a127072"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L295)

<a id="rule-13b40ad126c75"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L313)

<a id="rule-a633d9899fc4e"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L313)

<a id="rule-533a72dd7ab93"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L295)

<a id="rule-e33edf934c199"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L294)

<a id="rule-e785c060b570f"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L264)

<a id="rule-4e3905e4a7e69"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L266)

<a id="rule-bf6961aeddd5b"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L266)

<a id="rule-c32385ec00163"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L232)

<a id="rule-daaec7a7a1425"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L250)

<a id="rule-43dd61ae0c14c"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L263)

<a id="rule-07d0539c6418b"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L265)

<a id="rule-dcbe742875745"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L266)

<a id="rule-54c9cdf4be28e"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L242)

<a id="rule-2046c4c2af189"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L266)

<a id="rule-0d62428bf177f"></a> `::warpGrpApplyMask`。分支 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，前项的 else 分支，编译分支 SPEC_DEC`。尺寸 `tileSize` 取 `gemm0CtaTileNbTokens`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L2102)

<a id="rule-b9fccbdd45464"></a> `::warpGrpApplyMask`。分支 `编译分支 !(IS_MLA)，编译分支 SWAP_AB，编译分支 SPEC_DEC`。尺寸 `tileSize` 取 `gemm0CtaTileNbTokens`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1760)

<a id="rule-487659f915e47"></a> `Arguments`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L192)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
