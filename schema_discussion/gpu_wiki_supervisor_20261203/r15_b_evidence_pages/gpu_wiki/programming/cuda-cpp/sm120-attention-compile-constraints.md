# SM120 attention · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## cute_extension · `::thrfrg_SFA`

<a id="gate-47311cbfe749df75"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [flashinfer@0cb2bc9b 第 399 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L399)

## cute_extension · `::thrfrg_SFB`

<a id="gate-1f7e58c866ca908c"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [flashinfer@0cb2bc9b 第 426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L426)

## decode_dsv3_2_kernel · `::sparse_mla_decode_dsv3_2_kernel`

<a id="gate-165e0b89e5c1b4fa"></a> `KV::D_QK` 必须等于 `576`。 [flashinfer@0cb2bc9b 第 129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L129)

## decode_dsv4_kernel · `::sparse_mla_decode_dsv4_kernel`

<a id="gate-38010ac18aed898b"></a> `MT` 必须等于 `ModelType::DSV4`。 [flashinfer@0cb2bc9b 第 138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L138)

## decode_dsv4_kernel · `::sparse_mla_decode_dsv4_merge_kernel`

<a id="gate-e49acabbcee2e65e"></a> `BLOCK_THREADS` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 803 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L803)

<a id="gate-411ddce6cff9e329"></a> `BLOCK_THREADS * DIMS_PER_THREAD` 必须等于 `D_V_VAL`。 [flashinfer@0cb2bc9b 第 805 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L805)

<a id="gate-71a7fd5498713489"></a> `DIMS_PER_THREAD` 可被 `8` 整除。 [flashinfer@0cb2bc9b 第 804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L804)

## decode_dsv4_kernel · `DecodeDsv4Smem`

<a id="gate-23052e712589a699"></a> `MT` 必须等于 `ModelType::DSV4`。 [flashinfer@0cb2bc9b 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L49)

## fp4_convert · `FP4E2M1Converter`

<a id="gate-07b0119bcbdf8c97"></a> `N` 可被 `8` 整除。 [flashinfer@0cb2bc9b 第 52 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_convert.cuh#L52)

## fp4_convert · `FP8E4M3Converter`

<a id="gate-02eb600f813e2e07"></a> `N` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 39 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_convert.cuh#L39)

## kv_cache_io · `KVIOTraits`

<a id="gate-ecbc6926296024d4"></a> `IO_STRIDE` 可被 `16` 整除。 [flashinfer@0cb2bc9b 第 57 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/kv_cache_io.cuh#L57)

## kv_cache_traits · `KVCacheTraits`

<a id="gate-5471aa8c58c4db2d"></a> `KVCacheTraits<ModelType::DSV3_2>::D_ROPE` 必须等于 `D_ROPE`。 [flashinfer@0cb2bc9b 第 155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L155)

<a id="gate-9083a3ef2b497892"></a> `KVCacheTraits<ModelType::DSV3_2>::D_V` 必须等于 `D_V`。 [flashinfer@0cb2bc9b 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L156)

<a id="gate-cbd17e91eb66d22d"></a> `KVCacheTraits<ModelType::DSV4>::D_ROPE` 必须等于 `D_ROPE`。 [flashinfer@0cb2bc9b 第 157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L157)

<a id="gate-90b0fa14ec72de47"></a> `KVCacheTraits<ModelType::DSV4>::D_V` 必须等于 `D_V`。 [flashinfer@0cb2bc9b 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L158)

<a id="gate-ab1f36d11f18a4b1"></a> `KVCacheTraits<ModelType::GLM_NSA>::D_ROPE` 必须等于 `D_ROPE`。 [flashinfer@0cb2bc9b 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L159)

<a id="gate-1c324b1705c31ec9"></a> `KVCacheTraits<ModelType::GLM_NSA>::D_V` 必须等于 `D_V`。 [flashinfer@0cb2bc9b 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L160)

## launcher · `::run_mha_fwd_`

<a id="gate-6c2e63d0702f8f0c"></a> 当 `条件分支 (Headdim == 64 &#124;&#124; Headdim == 128)，前项的 else 分支` 生效时，以下任选一项：（`Headdim` 必须等于 `64`）；（`Headdim` 必须等于 `128`）。 [flashinfer@0cb2bc9b 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/api/launcher.h#L140)

## layout · `::convert_to_conversion_layout`

<a id="gate-c1f3c40066cc53cf"></a> `MmaAtomM` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 45 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L45)

<a id="gate-5ae72fb221927bae"></a> `MmaAtomN` 可被 `8` 整除。 [flashinfer@0cb2bc9b 第 44 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L44)

<a id="gate-57c2abfb0301507e"></a> `MmaN` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 46 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L46)

<a id="gate-b2d3609e1dcf35a2"></a> `rank(get<0>(shape(mma_layout)))` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 37 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L37)

<a id="gate-2ec5a0440d090d26"></a> `mma_layout 的秩` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L36)

## layout · `::convert_to_reduction_layout`

<a id="gate-adb7e6d7c77ef6f9"></a> `rank(get<0>(shape(mma_layout)))` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 28 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L28)

<a id="gate-3596207d8a9d516f"></a> `mma_layout 的秩` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 27 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L27)

## mainloop · `CollectiveMainloopFwd::mma`

<a id="gate-309394b969435d8a"></a> `FrgTensorO` 必须满足寄存器存储条件。 [flashinfer@0cb2bc9b 第 520 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L520)

## mainloop · `CollectiveMainloopFwd::thrfrg_SFA`

<a id="gate-b9fc4b56fead1ca4"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [flashinfer@0cb2bc9b 第 249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L249)

## mainloop · `CollectiveMainloopFwd::thrfrg_SFB`

<a id="gate-befdb6f5baccf26f"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [flashinfer@0cb2bc9b 第 276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L276)

## nvfp4_attention_sm120_quantize · `::scaled_fp4_quant_kernel`

<a id="gate-75dcc2fdab5a346b"></a> 以下任选一项：（`CVT_FP4_ELTS_PER_THREAD` 必须等于 `8`）；（`CVT_FP4_ELTS_PER_THREAD` 必须等于 `16`）。 [flashinfer@0cb2bc9b 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L121)

<a id="gate-2e7e20bcfcb5aaa1"></a> `PackedVec 的字节数` 必须等于 `T 的字节数 * CVT_FP4_ELTS_PER_THREAD`。 [flashinfer@0cb2bc9b 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L123)

<a id="gate-546e2758c577aedd"></a> 以下任选一项：（`T`、`half` 必须满足“类型相同”）；（`T`、`nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L113)

## nvfp4_attention_sm120_quantize · `::scaled_fp4_quant_trans_kernel`

<a id="gate-7af7c771c956b80e"></a> 以下任选一项：（`CVT_FP4_ELTS_PER_THREAD` 必须等于 `8`）；（`CVT_FP4_ELTS_PER_THREAD` 必须等于 `16`）。 [flashinfer@0cb2bc9b 第 242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L242)

<a id="gate-2e8a962b9fe27892"></a> `PackedVec 的字节数` 必须等于 `T 的字节数 * CVT_FP4_ELTS_PER_THREAD`。 [flashinfer@0cb2bc9b 第 244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L244)

<a id="gate-df228b5855b509df"></a> 以下任选一项：（`T`、`half` 必须满足“类型相同”）；（`T`、`nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 234 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L234)

## prefill_kernel · `::prefill_mg_impl`

<a id="gate-487e2685eb589de9"></a> `NUM_HEADS` 可被 `MG_HEADS_PER_CTA` 整除。 [flashinfer@0cb2bc9b 第 680 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L680)

## smem_layout · `SmemLayout`

<a id="gate-94f210154ac4532d"></a> `TOTAL` 最大为 `101376`。 [flashinfer@0cb2bc9b 第 98 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L98)

## smem_layout · `SmemLayoutMG`

<a id="gate-0eba4c9233124728"></a> `N_HG * HPB * D_ROPE * bf16 的字节数` 最大为 `SMEM_W_FP8_MG`。 [flashinfer@0cb2bc9b 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L126)

<a id="gate-6c90dacfbb21f3d2"></a> `TOTAL` 最大为 `101376`。 [flashinfer@0cb2bc9b 第 148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L148)

## traits · `Flash_fwd_kernel_traits`

<a id="gate-db11ce2938de2990"></a> 以下任选一项：（`kBlockM` 必须等于 `64`）；（`kBlockM` 必须等于 `128`）。 [flashinfer@0cb2bc9b 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L79)

<a id="gate-aa84fc12327bbf9d"></a> `kHeadDim` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L78)

[返回SM120 attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
