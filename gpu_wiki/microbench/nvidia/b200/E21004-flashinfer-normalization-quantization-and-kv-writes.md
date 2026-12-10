# E21004 B200 上 FlashInfer 的归一化、量化与 KV 写回

B200 的 RMSNorm、残差融合和 FP4/FP8 量化窗按实际产生的张量及 scale 计问题字节。FlashInfer 0.6.2 每工况热身 5 次、测 30 次、seed=42。RoPE 的 KV cache 写入还受 pos_ids、输出 dtype 和页布局约束。

**融合残差、块 scale 与 RoPE 写入各自用哪些输出与字节？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

各表均来自 NVIDIA B200、FlashInfer 0.6.2，每工况 5 次热身、30 次迭代、种子 42，采样后端默认启用 CUPTI。时间取 30 次迭代的中位数（ms），附标准差（ms）及作者按问题规模计算的 TFLOP/s 或 TB/s（问题有用字节不直接等于实际 HBM 读写量）。`refcheck` 仅表示作者是否请求参考校验。

选行对照前先对齐对应路径的参数：

- **RMSNorm 与融合量化：** 同一 BF16 宽度下，普通 RMSNorm、写量化输出和带残差加法属于三条不同的读写路径。固定形状后还须核对 scale 格式、global scale、swizzle 与激活形状；同名的 `add_rmsnorm_fp4quant` 项也可能额外输出第二份 scale factor（如 `both_sf`）。
- **独立量化：** 对齐矩阵或 batched 输入形状、scale 布局、PDL 选项、输入类型及原运行方式后，再作为复现基线。
- **RoPE 与分页 KV 写回：** 普通旋转、按位置 ID 旋转、FP8 量化及写入分页 KV 涉及不同输出，对照前须对齐 head 数、`rotary_dim`、KV 布局与形状。

<a id="rmsnorm"></a>

## rmsnorm

共同 CSV 参数为 eps=1e-06，out_dtype=fp8_e4m3，is_sf_swizzled_layout=False。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · rmsnorm_llama_hidden | batch_size=32，hidden_size=4096，input_dtype=torch.bfloat16，enable_pdl=False，refcheck=True | 0.002912 | 0.0000781201994 | 0.225054945 | 0.182857143 |
| cuda · rmsnorm_large_hidden | batch_size=64，hidden_size=8192，input_dtype=torch.bfloat16，enable_pdl=False，refcheck=True | 0.003424 | 0.0000836869564 | 0.765607477 | 0.617271028 |
| cuda · rmsnorm_3d_gqa | num_heads=32，batch_size=32，hidden_size=128，input_dtype=torch.bfloat16，enable_pdl=False，refcheck=True | 0.00256 | 0.0000779049563 | 0.256 | 0.2049 |
| cuda · rmsnorm_3d_mha | num_heads=64，batch_size=16，hidden_size=128，input_dtype=torch.float16，enable_pdl=False，refcheck=True | 0.00256 | 0.0000852402878 | 0.256 | 0.2049 |
| cuda · rmsnorm_pdl | batch_size=32，hidden_size=4096，input_dtype=torch.bfloat16，enable_pdl=True，refcheck=True | 0.002912 | 0.000113213054 | 0.225054945 | 0.182857143 |

<a id="rmsnorm-quant"></a>

## rmsnorm_quant

共同 CSV 参数为 scale=1.0，eps=1e-06，enable_pdl=False，is_sf_swizzled_layout=False。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · rmsnorm_quant_fp8_e4m3 | batch_size=32，hidden_size=4096，input_dtype=torch.bfloat16，out_dtype=torch.float8_e4m3fn，refcheck=True | 0.002944 | 0.0000503949292 | 0.222608696 | 0.136347826 |
| cuda · rmsnorm_quant_large | batch_size=64，hidden_size=8192，input_dtype=torch.bfloat16，out_dtype=torch.float8_e4m3fn，refcheck=True | 0.00347150000 | 0.0000892896971 | 0.755131787 | 0.457798646 |
| cuda · rmsnorm_quant_fp8_e5m2 | batch_size=32，hidden_size=4096，input_dtype=torch.float16，out_dtype=torch.float8_e5m2，refcheck=True | 0.002912 | 0.000101429362 | 0.225054945 | 0.137846154 |

<a id="fused-add-rmsnorm-quant"></a>

## fused_add_rmsnorm_quant

共同 CSV 参数为 scale=1.0，eps=1e-06，input_dtype=torch.bfloat16，out_dtype=torch.float8_e4m3fn，is_sf_swizzled_layout=False。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · fused_add_rmsnorm_quant_fp8_e4m3 | batch_size=32，hidden_size=4096，enable_pdl=False，refcheck=True | 0.003232 | 0.000102543373 | 0.243326733 | 0.286415842 |
| cuda · fused_add_rmsnorm_quant_large | batch_size=64，hidden_size=8192，enable_pdl=False，refcheck=True | 0.003936 | 0.0000617563402 | 0.799219512 | 0.936585366 |
| cuda · fused_add_rmsnorm_quant_pdl | batch_size=32，hidden_size=4096，enable_pdl=True，refcheck=True | 0.0032 | 0.0000837124974 | 0.24576 | 0.28928 |

<a id="rmsnorm-fp4quant"></a>

## rmsnorm_fp4quant

共同 CSV 参数为 eps=1e-06，input_dtype=torch.bfloat16，enable_pdl=False。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cute-dsl · rmsnorm_fp4quant_nvfp4 | use_global_scale=False，batch_size=32，hidden_size=4096，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.00601650000 | 0.000153779481 | 0.108927117 | 0.0571867365 |
| cute-dsl · rmsnorm_fp4quant_nvfp4_large | use_global_scale=False，batch_size=64，hidden_size=8192，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.006656 | 0.000105794187 | 0.393846154 | 0.204307692 |
| cute-dsl · rmsnorm_fp4quant_nvfp4_global | use_global_scale=True，batch_size=32，hidden_size=4096，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.004512 | 0.000125889264 | 0.145248227 | 0.0762553191 |
| cute-dsl · rmsnorm_fp4quant_nvfp4_swizzled | use_global_scale=False，batch_size=32，hidden_size=4096，out_dtype=nvfp4，is_sf_swizzled_layout=True，refcheck=False | 0.0063035 | 0.000116773327 | 0.103967637 | 0.0545830094 |
| cute-dsl · rmsnorm_fp4quant_mxfp4 | use_global_scale=False，batch_size=32，hidden_size=4096，out_dtype=mxfp4，is_sf_swizzled_layout=False，refcheck=False | 0.005344 | 0.000217729110 | 0.122634731 | 0.0636167665 |
| cute-dsl · rmsnorm_fp4quant_3d | num_heads=32，use_global_scale=False，batch_size=32，hidden_size=128，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.004032 | 0.000129551813 | 0.162539683 | 0.0833650794 |

<a id="add-rmsnorm-fp4quant"></a>

## add_rmsnorm_fp4quant

共同 CSV 参数为 eps=1e-06，input_dtype=torch.bfloat16，enable_pdl=False。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cute-dsl · add_rmsnorm_fp4quant_nvfp4 | use_global_scale=False，batch_size=32，hidden_size=4096，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.005248 | 0.000105703721 | 0.149853659 | 0.165463415 |
| cute-dsl · add_rmsnorm_fp4quant_nvfp4_large | use_global_scale=False，batch_size=64，hidden_size=8192，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.005792 | 0.000105710133 | 0.543116022 | 0.596861878 |
| cute-dsl · add_rmsnorm_fp4quant_nvfp4_global | use_global_scale=True，batch_size=32，hidden_size=4096，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.003616 | 0.0000885677644 | 0.217486726 | 0.240141593 |
| cute-dsl · add_rmsnorm_fp4quant_nvfp4_swizzled | use_global_scale=False，batch_size=32，hidden_size=4096，out_dtype=nvfp4，is_sf_swizzled_layout=True，refcheck=False | 0.005536 | 0.000109422301 | 0.142057803 | 0.156855491 |
| cute-dsl · add_rmsnorm_fp4quant_mxfp4 | use_global_scale=False，batch_size=32，hidden_size=4096，out_dtype=mxfp4，is_sf_swizzled_layout=False，refcheck=False | 0.005344 | 0.000155921879 | 0.147161677 | 0.161724551 |
| cute-dsl · add_rmsnorm_fp4quant_3d | num_heads=32，use_global_scale=False，batch_size=32，hidden_size=128，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.003968 | 0.000134402067 | 0.198193548 | 0.216838710 |
| cute-dsl · add_rmsnorm_fp4quant_both_sf | use_global_scale=False，batch_size=32，hidden_size=4096，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.005248 | 0.000135311148 | 0.149853659 | 0.167024390 |
| cute-dsl · add_rmsnorm_fp4quant_both_sf_large | use_global_scale=False，batch_size=64，hidden_size=8192，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.005632 | 0.000138227928 | 0.558545455 | 0.619636364 |
| cute-dsl · add_rmsnorm_fp4quant_both_sf_global | use_global_scale=True，batch_size=32，hidden_size=4096，out_dtype=nvfp4，is_sf_swizzled_layout=False，refcheck=False | 0.00379150000 | 0.0000935393500 | 0.207419755 | 0.231186602 |
| cute-dsl · add_rmsnorm_fp4quant_mxfp4_both_sf | use_global_scale=False，batch_size=32，hidden_size=4096，out_dtype=mxfp4，is_sf_swizzled_layout=False，refcheck=False | 0.005376 | 0.0000977930297 | 0.146285714 | 0.161523810 |

<a id="mxfp8-quantize"></a>

## mxfp8_quantize

共同 CSV 参数为 alignment=32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · mxfp8_quantize_basic | input_dtype=torch.bfloat16，m=1024，k=4096，enable_pdl=False，is_sf_swizzled_layout=True，refcheck=False | 0.006784 | 0.0000718285691 | 1.85479245 | 1.87411321 |
| cuda · mxfp8_quantize_large | input_dtype=torch.bfloat16，m=2048，k=8192，enable_pdl=False，is_sf_swizzled_layout=True，refcheck=False | 0.014832 | 0.000210556672 | 3.39344984 | 3.42879827 |
| cuda · mxfp8_quantize_fp16 | input_dtype=torch.float16，m=1024，k=4096，enable_pdl=False，is_sf_swizzled_layout=True，refcheck=False | 0.00672 | 0.000121752481 | 1.87245714 | 1.89196190 |
| cuda · mxfp8_quantize_no_swizzle | input_dtype=torch.bfloat16，m=1024，k=4096，enable_pdl=False，is_sf_swizzled_layout=False，refcheck=False | 0.00656 | 0.000157123674 | 1.91812683 | 1.93810732 |
| cuda · mxfp8_quantize_pdl | input_dtype=torch.bfloat16，m=2048，k=8192，enable_pdl=True，is_sf_swizzled_layout=True，refcheck=False | 0.014864 | 0.000174249964 | 3.38614424 | 3.42141658 |
| cuda · mxfp8_quantize_refcheck | input_dtype=torch.bfloat16，m=1024，k=4096，enable_pdl=False，is_sf_swizzled_layout=True，refcheck=True | 0.006816 | 0.000117873869 | 1.84608451 | 1.86531455 |

<a id="mxfp4-quantize"></a>

## mxfp4_quantize

共同 CSV 参数为 input_dtype=torch.bfloat16，enable_pdl=False，is_sf_swizzled_layout=True。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · mxfp4_quantize_basic | m=1024，k=4096，refcheck=False | 0.048032 | 0.000527633328 | 0.261969354 | 0.221036642 |
| cuda · mxfp4_quantize_large | m=2048，k=8192，refcheck=False | 0.123456000 | 0.00110420293 | 0.407688958 | 0.343987558 |
| cuda · mxfp4_quantize_refcheck | m=1024，k=4096，refcheck=True | 0.0486560000 | 0.000374380145 | 0.258609668 | 0.218201907 |

<a id="nvfp4-batched-quantize"></a>

## nvfp4_batched_quantize

共同 CSV 参数为 global_scale=1.0，sf_vec_size=16，enable_pdl=False，is_sf_swizzled_layout=True。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · nvfp4_batched_basic | batch_size=4，input_dtype=torch.bfloat16，m=1024，k=4096，refcheck=False | 0.021888 | 0.000148539273 | 2.29950877 | 1.96416393 |
| cuda · nvfp4_batched_large | batch_size=8，input_dtype=torch.bfloat16，m=2048，k=8192，refcheck=False | 0.0788000000 | 0.000607097356 | 5.10981198 | 4.36463112 |
| cuda · nvfp4_batched_fp16 | batch_size=4，input_dtype=torch.float16，m=1024，k=4096，refcheck=False | 0.01984 | 0.000126939010 | 2.53687742 | 2.16691633 |

<a id="apply-rope"></a>

## apply_rope

共同 CSV 参数为 head_dim=128，rotary_dim=128，rope_theta=10000.0，rope_scale=1.0，interleave=False，quant_dtype=fp8_e4m3，num_kv_heads=8，page_size=16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · apply_rope_llama | seq_len=1024，batch_size=16，input_dtype=float16，num_qo_heads=32，refcheck=False | 0.122912 | 0.000660996272 | 0 | 2.72995574 |
| cuda · apply_rope_llama70b | seq_len=2048，batch_size=32，input_dtype=bfloat16，num_qo_heads=64，refcheck=False | 0.559969000 | 0.00225329076 | 0 | 4.31438009 |

<a id="apply-rope-pos-ids"></a>

## apply_rope_pos_ids

共同 CSV 参数为 head_dim=128，rotary_dim=128，rope_theta=10000.0，rope_scale=1.0，quant_dtype=fp8_e4m3，num_kv_heads=8，page_size=16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · apply_rope_pos_ids | seq_len=1024，interleave=False，batch_size=16，input_dtype=float16，num_qo_heads=32，refcheck=False | 0.0809755 | 0.000502080637 | 0 | 4.14458516 |
| cuda · apply_rope_pos_ids_interleave | seq_len=2048，interleave=True，batch_size=32，input_dtype=bfloat16，num_qo_heads=64，refcheck=False | 0.412465000 | 0.000526059692 | 0 | 5.85790612 |

<a id="apply-llama31-rope"></a>

## apply_llama31_rope

共同 CSV 参数为 seq_len=1024，head_dim=128，rotary_dim=128，rope_theta=500000.0，rope_scale=1.0，interleave=False，batch_size=16，input_dtype=bfloat16，quant_dtype=fp8_e4m3，num_qo_heads=32，num_kv_heads=8，page_size=16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · apply_llama31_rope | refcheck=False | 0.1242245 | 0.000484101070 | 0 | 2.70111226 |

<a id="apply-llama31-rope-pos-ids"></a>

## apply_llama31_rope_pos_ids

共同 CSV 参数为 seq_len=1024，head_dim=128，rotary_dim=128，rope_theta=500000.0，rope_scale=1.0，interleave=False，batch_size=16，input_dtype=bfloat16，quant_dtype=fp8_e4m3，num_qo_heads=32，num_kv_heads=8，page_size=16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · apply_llama31_rope_pos_ids | refcheck=False | 0.081233 | 0.000597402466 | 0 | 4.13144727 |

<a id="mla-rope-quantize-fp8"></a>

## mla_rope_quantize_fp8

共同 CSV 参数为 seq_len=1024，head_dim=192，no_rope_dim=64，interleave=False，batch_size=16，input_dtype=bfloat16，quant_dtype=fp8_e4m3，num_qo_heads=128，num_kv_heads=128，page_size=16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · mla_rope_fp8_deepseek | refcheck=False | 0.441457 | 0.00144163439 | 0 | 2.75901517 |

<a id="rope-quantize-fp8"></a>

## rope_quantize_fp8

共同 CSV 参数为 head_dim=128，rotary_dim=128，no_rope_dim=0，interleave=False，input_dtype=bfloat16，quant_dtype=fp8_e4m3，num_kv_heads=8，page_size=16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · rope_fp8_llama | seq_len=1024，batch_size=16，num_qo_heads=32，refcheck=False | 0.08296 | 0.000557386935 | 0 | 3.04059865 |
| cuda · rope_fp8_llama70b | seq_len=2048，batch_size=32，num_qo_heads=64，refcheck=False | 0.5697295 | 0.00243576380 | 0 | 3.18265080 |

<a id="rope-quantize-fp8-append-paged-kv-cache"></a>

## rope_quantize_fp8_append_paged_kv_cache

共同 CSV 参数为 seq_len=64，head_dim=128，rotary_dim=128，no_rope_dim=0，interleave=False，input_dtype=bfloat16，quant_dtype=fp8_e4m3，num_kv_heads=8，page_size=16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · rope_fp8_paged_kv | kv_layout=NHD，batch_size=16，num_qo_heads=32，refcheck=False | 0.0097445 | 0.000128602009 | 0 | 1.94070830 |
| cuda · rope_fp8_paged_kv_hnd | kv_layout=HND，batch_size=32，num_qo_heads=64，refcheck=False | 0.0262405 | 0.000166484664 | 0 | 2.39917380 |

## 相关实验与规格

[B200 上 FlashInfer 的 FP8 GEMM 与专家路由计时](E21003-flashinfer-fp8-gemm-and-moe-windows.md) · [B200 上 FlashInfer 的采样原语与词表规模](E21005-flashinfer-sampling-primitives-and-vocabulary.md) · [B200 的硬件规格与适用条件](../../../hardware/nvidia/E10002-b200-hardware-specifications.md)
