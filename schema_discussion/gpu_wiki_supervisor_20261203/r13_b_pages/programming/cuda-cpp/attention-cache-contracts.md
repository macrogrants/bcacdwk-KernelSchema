# 注意力的页表、量化与输出合同

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="dual-cache-latent-bf16"></a>

## dual_cache_latent_bf16

按 sparse indices 在滑窗/压缩 KV cache 中选有效条目；score mask、可选 sink 与输出缩放一起核；top-k 的生成属于题外。 调用定位到 solution.py 第 178 行；_run→self.ext.run@123。参考位置 reference.py:12。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="dual-cache-latent-fp8"></a>

## dual_cache_latent_fp8

按 sparse indices 在滑窗/压缩 KV cache 中选有效条目；score mask、可选 sink 与输出缩放一起核；top-k 的生成属于题外。 调用定位到 solution.py 第 40 行；run_cake_dsv4@94。参考位置 reference.py:12。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="fmha-bf16"></a>

## fmha_bf16

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 1450 行；self._fast_cache.get@1513。参考位置 reference.py:75。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="fmha-bf16-fp8"></a>

## fmha_bf16_fp8

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 274 行；self._general@393。参考位置 reference.py:75。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="fmha-fp16"></a>

## fmha_fp16

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 33 行；self._ext.fmha_compat_context@257。参考位置 reference.py:75。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="fmha-fp8"></a>

## fmha_fp8

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 92 行；self._run@146。参考位置 reference.py:75。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="fmha-fp8-per-token-head"></a>

## fmha_fp8_per_token_head

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 1787 行；self._cache.get@1836。参考位置 reference.py:71。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="fmha-mxfp8-qkv"></a>

## fmha_mxfp8_qkv

按 Q/K/V 各自的 scale 排布解码 MXFP8，处理页式 KV、attention 输出及 LSE；P 量化路径由 reference 的 attention_p 决定。 调用定位到 solution.py 第 213 行；_stream_handle@253。参考位置 reference.py:120。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="fmha-nvfp4-kv"></a>

## fmha_nvfp4_kv

KV 按各自 scale 和 V 的布局解包 NVFP4，按请求重建 K/V；对 mask 后的 logits 归一，再累计 V。 调用定位到 solution.py 第 33 行；self._ext.fmha_compat_context@191。参考位置 reference.py:106。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="fmha-nvfp4-qkpv"></a>

## fmha_nvfp4_qkpv

独立解包 E2M1，按 NVFP4 缩放。QK、概率转换与 PV 分开核精度，最终与 buffer 内容比较。 调用定位到 solution.py 第 22 行；_runtime.minimax_h3_varlen_nvfp4_attention@35。参考位置 reference.py:77。内部合同自述，原有权读者按「用户接受该题的性能豁免」回读原件。

<a id="mla-absorbed-fp8"></a>

## mla_absorbed_fp8

按页表恢复 KV、映射 query heads 后规约 logits 并加权累积 V；absorbed/expanded 的输入表示从本题入口取。 调用定位到 solution.py 第 96 行；ext.mla_v0_forward@198。参考位置 reference.py:83。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="mla-expanded-bf16"></a>

## mla_expanded_bf16

按页表恢复 KV、映射 query heads 后规约 logits 并加权累积 V；absorbed/expanded 的输入表示从本题入口取。 调用定位到 solution.py 第 1735 行；_build_all@1789。参考位置 reference.py:78。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="mla-expanded-fp8"></a>

## mla_expanded_fp8

按页表恢复 KV、映射 query heads 后规约 logits 并加权累积 V；absorbed/expanded 的输入表示从本题入口取。 调用定位到 solution.py 第 2082 行；_build@2114。参考位置 reference.py:78。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="mla-nvfp4"></a>

## mla_nvfp4

处理分块 KV 的 partial output/LSE，解包 FP4 后按段归一并合并。 调用定位到 solution.py 第 55 行；self.runner@56。参考位置 reference.py:135。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="paged-indexed-latent-fp8"></a>

## paged_indexed_latent_fp8

用给定索引、页表与长度读取有效 KV，按 bmm1/bmm2 scale 与 softmax 生成输出，workspace/计数器按 ABI 处理。 调用定位到 solution.py 第 70 行；self._call@88。参考位置 reference.py:19。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="paged-latent-mxfp8-nvfp4"></a>

## paged_latent_mxfp8_nvfp4

从主/附加 cache 的索引读 KV，解包 MXFP8/NVFP4 行，按行的 softmax 和 sink 归一，再写输出。 调用定位到 solution.py 第 42 行；_fwd→_EXT.forward@40。参考位置 reference.py:40。内部合同自述，原有权读者按「用户接受该题的性能豁免」回读原件。

编辑原证索引。[r11_a_operator_paths.tsv](../../../r11_a_operator_paths.tsv) · [r11_a_operators.tsv](../../../r11_a_operators.tsv) · [r12_b_contracts.tsv](../../../r12_b_contracts.tsv) · [r11_b_private_contracts.tsv](../../../r11_b_private_contracts.tsv)
