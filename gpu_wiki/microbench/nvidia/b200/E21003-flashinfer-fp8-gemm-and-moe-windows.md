# E21003 B200 上 FlashInfer 的 FP8 GEMM 与专家路由计时

FlashInfer 0.6.2 在 NVIDIA B200 每配置热身 5 次、测 30 次、seed=42。FP8 GEMM 要固定转置、分组、M/N/K；MoE 还要固定每 token 的路由数、scale 方式、专家数和 EP/TP。表列中位与标准差均为 ms。

**给定 shape 与路由、权重格式时 FlashInfer 如何比较后端？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

每个 run 日志均打印 `NVIDIA_B200`、FlashInfer 0.6.2，采用 5 次 dry run、30 次迭代、种子 42。表中中位数与标准差单位为 ms，TFLOP/s 与 TB/s 按作者为各例程定义的问题运算量和有用字节计算（不直接等于实际 HBM 读写量，实际 DRAM 字节需独立采集）。CSV 中的 `use_cupti=True` 对应同窗日志初始 Namespace 的 `False`，因固定源码在解析参数后默认启用 CUPTI。表中 `0` 为原值，日志里打印为 `0.000` 的标准差在表中保留了 CSV 原始精度。

对同一 `B=64、M=4、N=1024、K=7168` 的 FP8 BMM，cuDNN、cuBLAS、CUTLASS 的中位数分别为 0.084528、0.084641、0.086208 ms；后两种 groupwise 例程改变了 M 和缩放方式，属不同工况。比较 MoE 时，须先对齐 token 数、专家数、top-k 与路由方式，再对照精度、分片与量化位置——两组 TRT-LLM FP4 虽共用 `trtllm_moe_sample` 标签，但专家数与路由方式并不相同。

<a id="bmm-fp8"></a>

## bmm_fp8

共同 CSV 参数为 n=1024，batch_size=64，input_dtype=torch.float8_e4m3fn，out_dtype=torch.bfloat16，m=4，k=7168。

同行变更／参考开关：refcheck=True。

| 后端 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- |
| cudnn | 0.0845280000 | 0.000442383073 | 44.4597812 | 0.0872716260 |
| cublas | 0.084641 | 0.000445384807 | 44.4004251 | 0.0871551140 |
| cutlass | 0.0862085 | 0.000424943140 | 43.5931072 | 0.0855704020 |

<a id="gemm-fp8-nt-groupwise"></a>

## gemm_fp8_nt_groupwise

共同 CSV 参数为 n=1024，tile_size=128，scale_major_mode=MN，mma_sm=1，batch_size=1，input_dtype=fp8_e4m3，out_dtype=torch.bfloat16，m=16，k=7168。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cutlass | refcheck=True | 0.016048 | 0.000118207652 | 14.6361555 | 0.466568295 |

<a id="group-gemm-fp8-nt-groupwise"></a>

## group_gemm_fp8_nt_groupwise

共同 CSV 参数为 n=1024，group_size=2，tile_size=128，scale_major_mode=MN，mma_sm=1，batch_size=1，input_dtype=fp8_e4m3，out_dtype=torch.bfloat16，m=16，k=7168。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cutlass | refcheck=True | 0.0228325 | 0.000197622898 | 20.5742712 | 0.655862302 |

<a id="trtllm-fp4-block-scale-moe"></a>

## trtllm_fp4_block_scale_moe

共同 CSV 参数为 num_tokens=1024，intermediate_size=1024，top_k=8，routed_scaling_factor=2.5，local_expert_offset=0，use_shuffled_weight=True，weight_layout=0，use_routing_scales_on_input=False，weight_dtype=torch.bfloat16，gated_act=swiglu，hidden_size=1024，input_dtype=torch.bfloat16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| trtllm · trtllm_moe_sample | num_experts=256，n_group=8，topk_group=4，local_num_experts=256，routing_method=deepseek_v3，use_routing_bias=True，refcheck=False | 0.131376 | 0.000772055643 | 392.306110 | 3.47643697 |
| trtllm · trtllm_moe_sample | num_experts=128，local_num_experts=128，routing_method=renormalize_naive，use_routing_bias=False，refcheck=False | 0.0968960000 | 0.000823255195 | 531.906452 | 2.36791546 |

<a id="trtllm-fp8-block-scale-moe"></a>

## trtllm_fp8_block_scale_moe

共同 CSV 参数为 num_tokens=1024，intermediate_size=1024，num_experts=256，top_k=8，n_group=8，topk_group=4，routed_scaling_factor=2.5，local_expert_offset=0，local_num_experts=256，routing_method=deepseek_v3，use_shuffled_weight=True，weight_layout=0，use_routing_bias=True，use_routing_scales_on_input=False，weight_dtype=torch.bfloat16，hidden_size=1024，input_dtype=torch.bfloat16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| trtllm · trtllm_moe_sample | refcheck=False | 0.303024500 | 0.00174124633 | 170.083962 | 2.67140337 |

<a id="trtllm-fp8-per-tensor-scale-moe"></a>

## trtllm_fp8_per_tensor_scale_moe

共同 CSV 参数为 num_tokens=1024，intermediate_size=1024，num_experts=128，top_k=1，routed_scaling_factor=2.5，local_expert_offset=0，local_num_experts=128，routing_method=llama4，use_routing_bias=True，use_routing_scales_on_input=True，weight_dtype=torch.bfloat16，hidden_size=1024，input_dtype=torch.bfloat16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| trtllm · trtllm_moe_sample | refcheck=False | 0.092 | 0.000381245632 | 70.0266407 | 4.41370713 |

<a id="cutlass-fused-moe"></a>

## cutlass_fused_moe

共同 CSV 参数为 num_tokens=32，intermediate_size=128，top_k=2，use_shuffled_weight=False，weight_layout=0，use_routing_scales_on_input=False，weight_dtype=torch.float16，tp_rank=0，ep_rank=0，hidden_size=128，input_dtype=torch.float16。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cutlass · cutlass_moe_base | num_experts=2，cutlass_variant=base，quantized_input=False，tp_size=1，ep_size=1，refcheck=False | 0.027808 | 0.000271681147 | 0.226246260 | 0.00766398159 |
| cutlass · cutlass_moe_fp8_scale | num_experts=2，cutlass_variant=fp8，quantized_input=False，tp_size=1，ep_size=1，refcheck=False | 0.028432 | 0.000192735135 | 0.221280810 | 0.00389420371 |
| cutlass · cutlass_moe_nvfp4_weights | num_experts=2，cutlass_variant=nvfp4，quantized_input=False，tp_size=1，ep_size=1，refcheck=False | 0.029984 | 0.000341667415 | 0.209827108 | 0.00219850587 |
| cutlass · cutlass_moe_nvfp4_weights_quantized | num_experts=2，cutlass_variant=nvfp4，quantized_input=True，tp_size=1，ep_size=1，refcheck=False | 0.0283200000 | 0.000310337658 | 0.222155932 | 0.00232768362 |
| cutlass · cutlass_moe_nvfp4_ep_tp | num_experts=8，cutlass_variant=base，quantized_input=False，tp_size=2，ep_size=4，refcheck=False | 0.026368 | 0.000292574399 | 0.238601942 | 0.0304660194 |

## 相关实验与规格

[B200 上 FlashInfer 的归一化、量化与 KV 写回](E21004-flashinfer-normalization-quantization-and-kv-writes.md) · [B200 上 FlashInfer 的采样原语与词表规模](E21005-flashinfer-sampling-primitives-and-vocabulary.md) · [B200 的硬件规格与适用条件](../../../hardware/nvidia/E10002-b200-hardware-specifications.md) · [attention 的计时边界和资源预算](../../../programming/cuda-cpp/E50010-attention-timing-windows.md#b200-rejected)
