# E50007　FP8、FP4 与分组 GEMM 的缩放轴

将 payload、scale、旧 C 和目的 D 各写一份 shape/stride。FP8 的两端 scale 可能沿不同轴广播；MXFP4 的 K32、NVFP4 的 K16 和 blockwise 的二维分组不能由相同 dtype 自动推知。只改一个 K 组的 A scale，正确结果只改变涉及该组点积的输出项。

适用条件为 CUDA C++，device API 与历史 L20D 实例，以每个变体的 dtype/stride 为准。

<a id="contract"></a>

## 输入和验证

DeepGEMM 的 NT 用 A×Bᵀ；该版本的 SM90 接 FP32 scale，SM100 接四个 UE8M0 打包于一个整型字。LHS scale 需转置和满足 TMA 对齐。masked grouped 的有效 M 小于 backing 的 M 时，用非零哨兵检查无效行是否被改写。

<a id="format"></a>

## 从 SM90 转到 SM100，只换编译目标够吗

DeepGEMM 的 NT 接口表示使用 A、Bᵀ。左右操作数与 scale 有不同布局：该版要求 LHS scale 做转置并达到 TMA 对齐，SM90 读取 FP32 scale，SM100 读取 UE8M0、每四个 scale 打进一个 torch.int。即便两套权重的 FP8 payload 一致，直接把 SM90 的 FP32 scale 指针传给 SM100 仍会错误地解释数据。先对小块做解码对照，再查实际分发与 kernel。

<a id="mla-nvfp4"></a>

## mla_nvfp4

分块 KV 的部分输出和 LSE 需按归一化权重合并。先核 K16 的 NVFP4 解码，再核不同 KV 分片合并时是否重复乘 scale。

<a id="fi-trace-segment-gemm-run-k128-n64"></a>

## segment_gemm_run_k128_n64

固定入口 `flashinfer.gemm.gemm_base.SegmentGEMMWrapper.run`（FlashInfer 0cb2bc9b）。

```python
def run(x, weights, batch_size, weight_column_major, out=None, seg_lens=None, seg_indptr=None, weight_indices=None):
    ...
```

该工况记录 SegmentGEMMWrapper.run(): variable-size batched GEMM over concatenated row segments. x is a ragged stack of per-segment inputs; weights may be shared or per-segment.

声明返回 `Tensor`。

快照轴为 total_rows 可变（Total rows across all segments），K=128，N=64，batch_size 可变（Number of segments）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | x | [total_rows, K] · bfloat16 · Stacked segment inputs, row-concatenated. |
| 输入 | weights | [batch_size, K, N] · bfloat16 · Per-segment weight tensors (may be shared across segments). |
| 输出 | output | [total_rows, N] · bfloat16 |

<a id="bf16-gemm"></a>

## bf16_gemm

A、B 用 BF16，参考在 FP32 沿 K 归约；alpha、可选 C 在最后转换前作用于结果。保留调用前的 C 以测试别名。原位写指定输出，返回 None。

<a id="bf16-nvfp4-gemm"></a>

## bf16_nvfp4_gemm

A 是 BF16；B 的每个字节先取低 nibble，再取高 nibble，按 K16 广播 scale。帮助函数的 swizzled 默认 True，实际参考调用显式为 False。换编码时要验证这一支。返回输出 tensor。

<a id="fp8-mxfp4-gemm"></a>

## fp8_mxfp4_gemm

激活为 FP8，权重为 packed FP4。分别按本操作数的 K32 scale 解码后计算 mk,nk→mn；相同缩放长度并不令 A/B 的字节表示相同。原位写指定输出，返回 None。

<a id="fp8-scaled-gemm"></a>

## fp8_scaled_gemm

A 的 scale 沿 K 以 128 重复；B 的 scale 在两个维度都以 128 展开。不要把 B 误当每行一个标量。返回输出 tensor。

<a id="mxfp8-gemm"></a>

## mxfp8_gemm

A/B 均从 FP8 和各自的 K32 scale 还原。输出写入传入的 D，须按目的 dtype 在最终步骤转换。原位写指定输出，返回 None。

<a id="fi-trace-gemm-bf16-n256-k7168"></a>

## gemm_bf16_N256_K7168

固定入口 `flashinfer.gemm.gemm_base.mm_bf16`（FlashInfer 0cb2bc9b）。

```python
def mm_bf16(a, b, bias=None, pdl=False, out=None, out_dtype=torch.bfloat16, backend='cudnn'):
    ...
```

该工况记录 General matrix multiply (GEMM) C = A @ B (B is column-major [K, N]).

声明返回 `Tensor`。

快照轴为 M 可变，N=256，K=7168。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | A | [M, K] · bfloat16 |
| 输入 | B | [K, N] · bfloat16 · Weight matrix in column-major layout (physical shape [K, N]). |
| 输出 | C | [M, N] · bfloat16 |

<a id="fi-trace-gemm-bf16-n4096-k4096"></a>

## gemm_bf16_N4096_K4096

固定入口 `flashinfer.gemm.gemm_base.mm_bf16`（FlashInfer 0cb2bc9b）。

```python
def mm_bf16(a, b, bias=None, pdl=False, out=None, out_dtype=torch.bfloat16, backend='cudnn'):
    ...
```

该工况记录 General matrix multiply (GEMM) C = A @ B (B is column-major [K, N]).

声明返回 `Tensor`。

快照轴为 M 可变，N=4096，K=4096。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | A | [M, K] · bfloat16 |
| 输入 | B | [K, N] · bfloat16 · Weight matrix in column-major layout (physical shape [K, N]). |
| 输出 | C | [M, N] · bfloat16 |

<a id="fi-trace-mm-bf16-fp4-cudnn-n2048-k7168-block-size16"></a>

## mm_bf16_fp4_cudnn_N2048_K7168_block_size16

固定入口 `flashinfer.gemm.gemm_bf16_fp4.mm_bf16_fp4`（FlashInfer 0cb2bc9b）。

```python
def mm_bf16_fp4(a, b, b_descale, alpha=None, *, backend, out_dtype=None, out=None, block_size=16, enable_pdl=True):
    ...
```

该工况记录 bf16 x fp4 GEMM C = (A @ dequant(B).T) * alpha, cuDNN-prepared weights. A is bf16; B is fp4 (e2m1fn_x2 packed as uint8) with fp8-e4m3 per-block scales in linear [N, K//block_size] layout.

声明返回 `Tensor`。

快照轴为 M 可变，N=2048，K=7168，block_size=16（FP4 quantization block size (16 for nvfp4)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | A | [M, K] · bfloat16 · Activation, bfloat16. |
| 输入 | B | [N, K_div_2] · uint8 · Weight, fp4 e2m1fn_x2 packed as uint8, [N, K//2]. |
| 输入 | b_descale | [N, K_div_block_size] · float8_e4m3fn · Per-block scales, float8_e4m3fn, [N, K//block_size]. |
| 输入 | alpha | [1] · float32 · 快照可省 · Optional global scale, float32, shape (1,). |
| 输入 | block_size | shape:null · int32 · FP4 block size (always 16). · 调用形参 int |
| 输出 | C | [M, N] · bfloat16 |

<a id="fi-trace-mm-bf16-fp4-cute-dsl-n2048-k7168-block-size16"></a>

## mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16

固定入口 `flashinfer.gemm.gemm_bf16_fp4.mm_bf16_fp4`（FlashInfer 0cb2bc9b）。

```python
def mm_bf16_fp4(a, b, b_descale, alpha=None, *, backend, out_dtype=None, out=None, block_size=16, enable_pdl=True):
    ...
```

该工况记录 bf16 x fp4 GEMM C = (A @ dequant(B).T) * alpha, cute-DSL-prepared weights. A is bf16; B is fp4 repacked into (16K x 64N) MMA tiles as int32 [K//16, N*2] with S0E5M3 per-block scales [K//block_size, N].

声明返回 `Tensor`。

快照轴为 M 可变，N=2048，K=7168，block_size=16（FP4 quantization block size (16 for nvfp4)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | A | [M, K] · bfloat16 · Activation, bfloat16. |
| 输入 | B | [K_div_16, N_mul_2] · int32 · Weight, fp4 tile-packed as int32, [K//16, N*2]. |
| 输入 | b_descale | [K_div_block_size, N] · uint8 · Per-block scales, S0E5M3 as uint8, [K//block_size, N]. |
| 输入 | alpha | [1] · float32 · 快照可省 · Optional global scale, float32, shape (1,). |
| 输入 | block_size | shape:null · int32 · FP4 block size (always 16). · 调用形参 int |
| 输出 | C | [M, N] · bfloat16 |

<a id="fi-trace-gemm-fp4-n2048-k7168-block-size16"></a>

## gemm_fp4_N2048_K7168_block_size16

固定入口 `flashinfer.gemm.gemm_base.mm_fp4`（FlashInfer 0cb2bc9b）。

```python
def mm_fp4(
    a, b, a_descale, b_descale, alpha=None, out_dtype=torch.bfloat16, out=None, block_size=16,
    use_8x4_sf_layout=False, backend='auto', use_nvfp4=True, enable_pdl=True,
):
    ...
```

该工况记录 FP4 GEMM C = A @ B. A and B are fp4 (e2m1fn_x2 packed as uint8); scale tensors use block_size.

声明返回 `Tensor`。

快照轴为 M 可变，N=2048，K=7168，block_size=16（FP4 quantization block size (16 for nvfp4, 32 for mxfp4)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | A | [M, K] · uint8 · Input A tensor, fp4 e2m1fn_x2 packed as uint8. |
| 输入 | B | [K, N] · uint8 · Input B tensor, fp4 e2m1fn_x2 packed as uint8, column-major. |
| 输入 | a_descale | [M, K_div_block_size] · float8_e4m3fn · Block scale for A, shape [M, K//block_size], float8_e4m3fn or uint8. |
| 输入 | b_descale | [K, N_div_block_size] · float8_e4m3fn · Block scale for B, shape [K, N//block_size], float8_e4m3fn or uint8. |
| 输入 | block_size | shape:null · int32 · FP4 quantization block size (16 for nvfp4, 32 for mxfp4). · 调用形参 int |
| 输出 | C | [M, N] · bfloat16 |

<a id="fi-trace-gemm-fp8-n1536-k7168"></a>

## gemm_fp8_N1536_K7168

固定入口 `flashinfer.gemm.gemm_base.mm_fp8`（FlashInfer 0cb2bc9b）。可传 out 指定输出缓冲；返回该结果张量。

```python
def mm_fp8(a, b, alpha=None, out_dtype=torch.bfloat16, out=None, backend='trtllm_low_latency'):
    ...
```

快照轴为 M 可变，N=1536，K=7168。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | A | [M, K] · float8_e4m3fn |
| 输入 | B | [K_div_block_size, N, block_size] · float8_e4m3fn · FP8 weight in TRT-LLM block layout [K//block_size, N, block_size]. |
| 输出 | C | [M, N] · bfloat16 |

<a id="fi-trace-gemm-fp8-nt-groupwise-n1536-k7168"></a>

## gemm_fp8_nt_groupwise_n1536_k7168

固定入口 `flashinfer.gemm.gemm_base.gemm_fp8_nt_groupwise`（FlashInfer 0cb2bc9b）。

```python
def gemm_fp8_nt_groupwise(
    a, b, a_scale, b_scale, scale_major_mode=None, mma_sm=1, scale_granularity_mnk=(1, 128, 128),
    out=None, out_dtype=None, backend='cutlass',
):
    ...
```

该工况记录 FP8 group-wise GEMM C = A @ B.T with per-block scales. Backends: ``cutlass`` (SM100/SM120) and ``trtllm`` (SM90+/SM100). Block granularity defaults to (1, 128, 128). Template captures the trtllm canonical layout: ``a_scale=[M, K//bk]``, ``b_scale=[N//bk, K//bk]`` (note: this is the transposed form of the layout described in flashinfer's gemm_base.py docstring; the kernel actually expects the transpose, matching tests/gemm/test_groupwise_scaled_gemm_fp8.py:128-129 which does ``b_scale.t().contiguous()`` for the trtllm path). The cutlass scale layouts differ; their calls won't axis-match this template and will be skipped by the auto-dump.

声明返回 `Tensor`。

快照轴为 M 可变，N=1536，K=7168，K_div_block 可变（K // scale_block_size_k），N_div_block 可变（N // scale_block_size_n）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | a | [M, K] · float8_e4m3fn |
| 输入 | b | [N, K] · float8_e4m3fn |
| 输入 | a_scale | [M, K_div_block] · float32 |
| 输入 | b_scale | [N_div_block, K_div_block] · float32 |
| 输出 | out | [M, N] · bfloat16 |

<a id="fi-trace-gemm-mxfp8-n4096-k4096"></a>

## gemm_mxfp8_N4096_K4096

固定入口 `flashinfer.gemm.gemm_base.mm_mxfp8`（FlashInfer 0cb2bc9b）。

```python
def mm_mxfp8(a, b, a_descale, b_descale, out=None, out_dtype=torch.bfloat16, use_8x4_sf_layout=False, backend='auto'):
    ...
```

该工况记录 MXFP8 GEMM C = A @ B (MX block size 32). A and B are float8_e4m3fn; scale tensors use block size 32.

声明返回 `Tensor`。

快照轴为 M 可变，N=4096，K=4096。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | A | [M, K] · float8_e4m3fn · Input A tensor, float8_e4m3fn. |
| 输入 | B | [K, N] · float8_e4m3fn · Input B tensor, float8_e4m3fn, column-major. |
| 输入 | a_descale | [M, K_div_32] · uint8 · Block scale for A, shape [M, K//32], uint8. |
| 输入 | b_descale | [K_div_32, N] · uint8 · Block scale for B, shape [K//32, N], uint8. |
| 输出 | C | [M, N] · bfloat16 |

<a id="fi-trace-mxfp8-grouped-quantize-k4096"></a>

## mxfp8_grouped_quantize_k4096

固定入口 `flashinfer.quantization.fp8_quantization.mxfp8_grouped_quantize`（FlashInfer 0cb2bc9b）。

```python
def mxfp8_grouped_quantize(a, mask):
    ...
```

该工况记录 Grouped MXFP8 quantization (cuTile, SM100+): [B, M, K] bf16/fp16 -&gt; fp8_e4m3fn activations + UE8M0 block scales, laid out for the masked grouped GEMM. K is padded up to a multiple of 128 for the kernel.

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 B 可变（Number of groups），M 可变（Rows per group），K=4096（Input columns (divisible by 32)），padded_K 可变（K rounded up to a multiple of 128），rm 可变（padded_M // 128 (row scale tiles)），rk 可变（padded_K // 128 (column scale tiles)），m32 可变（MXFP8 scale swizzle dim (32)），m4 可变（MXFP8 scale swizzle dim (4)），k4 可变（MXFP8 scale swizzle dim (4)）。 约束为 `padded_K == ((K + 127) // 128) * 128`、`rm == (M + 127) // 128`、`rk == padded_K // 128`、`m32 == 32`、`m4 == 4`、`k4 == 4`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | a | [B, M, K] · bfloat16 · Input tensor, fp16/bf16. |
| 输入 | mask | [B] · int32 · Valid rows per group (int32). |
| 输出 | x_q | [M, padded_K, B] · float8_e4m3fn · Quantized activations, permuted for the grouped GEMM. |
| 输出 | sf | [m32, m4, rm, k4, rk, B] · uint8 · UE8M0 swizzled block scales (1 byte per 32-element block). |

<a id="detail-19"></a>

## E2M1 的 16 个 bit pattern 与 NVFP4 两级 scale 怎样解释

单个 E2M1 nibble 的绝对值为 0、0.5、1、1.5、2、3、4、6，另有符号位（包括负零），没有 NaN/∞。MXFP4 每 32 个元素用一个共享 E8M0 二次幂，NVFP4 每 16 个用 E4M3 局部 scale 并配 FP32 张量级 scale。块越小可降低离群值污染，但 scale 元数据更多；对一组值要分别看 clip、舍入、scale 本身的量化误差。INT4 的均匀格点与 E2M1 的非均匀格点不能用同一反量化公式。

<a id="detail-20"></a>

## packing、scale 布局与物理 MMA 的类型怎样核

每字节有两个 4 bit 元素，逻辑 K 与存储 K/2 要分开。按原库定义检查高低 nibble 顺序及 satfinite/rounding；寄存器容器 u32 并不把数据变为 int32 算术。FP32 累加的结果是对每个 K-block 的 A/B 各自局部缩放乘积求和，最后才按该方案应用全局因子。CUTE/CUTLASS 数值、传输和 MMA 类型分层，scale 的 K-major/128-row 分块是相应 scale layout 合同，不能当普通 row-major 二维矩阵。

<a id="detail-21"></a>

## 以 E8M0 的模拟器可否宣称复现 NVFP4 训练

MXINT4-128、MXFP8 训练、NVFP4 PTQ 与 FP4 全训练的 scale 分组、统计与时机不同。NVFP4 要保留全局/局部比例、舍入策略；梯度还可能用随机舍入、额外变换或较高精度累加。文中 OsciReset 针对量化格点振荡、OutControl 单独处理异常通道，所谓梯度范数小于 √3 倍噪声的阈值属于所述研究配方。只以 E8M0、block_size=16 模拟不能代表 E4M3 局部比例，自称相近趋势限定于相应输入。旧 PTQ 例在 Hessian 引导的块内 GPTQ 更新之前做平滑；FP32 张量 scale 由约 20 个校准样本估，局部尺度以 16 元素求。另述 MXFP8 的 8B/15T 对 BF16 差异<0.5%，NVFP4 的 12B/10T 对 FP8 差异<1%，比较对象不同。所列训练组合是随机 Hadamard、2D 量化、随机舍入和敏感层高精度，不能直接转成任意推理 workload 的误差保证。

<a id="detail-22"></a>

## Cutex 的 GEMM 计划怎样区分目标值和当前时间

原 Blackwell 方案表把 cuBLAS 约 1700、稠密 GEMM 教学实现约 1730、dense_gemm_4 634.07 TFLOP/s 与目标约 1100 分列（另有 620→750、其余约 620、340）。4 号方案组合 Pair-UMMA/cluster 与 SIMT store。尝试 2×2 cluster 或增 stage 都是实验输入；4 个 CTA 不等于 4×实测加速，stage=1/4 也不是芯片固定最优数。TMA 的数据、描述符和 tile 各有不同对齐要求。

<a id="detail-23"></a>

## CUDA_VERSION>=12080 与 microbench 的 SM103 诊断怎样区分

TRT-LLM residual RMSNorm FP4 quant 分派同时要求非 float 与 CUDA_VERSION>=12080，MoE quant 的另一入口在 CUDA_VERSION<12080 且 QUANT 时检查失败/返回 cudaErrorNotSupported。QuACK microbench 内 compute_103a,code=sm_103a 是缺目标时打印的构建提示；字符串本身没有编译或运行该 ISA。

<a id="detail-24"></a>

## SM120 的 quant、head size 与 model 开关在哪里生效

BOOL_SWITCH 将运行条件绑定成 true/false 的 constexpr，PREC_SWITCH 与 HEADDIM_SWITCH 再以真实枚举和 head size 实例化，SEQLEN_SWITCH 区分固定/变长及越界检查。ModelType 的 DSV3_2、DSV4、GLM_NSA，ScaleFormat 的 POW2_FP32、UE8M0_BYTE、ARBITRARY_FP32，与 ComputeMode FP8/BF16 属三个轴。FP4 scale 的 128×4 FP8 block 占 512 B，padding/交错布局随所选 QuantizationSFLayout。attention_sink_decl 将 fa2/fa3 映到各自声明，JIT 的 -DENABLE_FP8/FP4 是构建选择；类前置声明不证明 allreduce 已运行。

<a id="detail-25"></a>

## DeepGEMM 的 scale layout 和输入转换如何随架构变化

此修订规定 D=C+A@B，SM90 只支持该版本的 NT 布局，SM100 的输入布局沿所选入口；LHS scale 要 TMA 对齐且转置。SM90 用 FP32 scale，SM100 将四个 UE8M0 合打包成一个 torch.int。FP8 casting、转置或 scale 重排是调用者显式工作。旧 NVCC 12.9 自动 FFMA interleaving 的说明只适用于该版的后处理。该修订为早期的 layout 对齐查询保留函数别名。

<a id="detail-26"></a>

## 向量宽度和 .ca/.cg 如何分别影响 NVFP4 GEMV

每个 u32 承载 8 个 nibble，一次 128-bit 连续访问覆盖 32 个 4-bit 值，需地址/尾部满足宽读。把重复向量或 scale 留在合适 cache 层，让一次性权重避免挤占复用数据；.ca/.cg 是缓存提示而不是内存序。换加载宽度、解包和寄存器上限可能一起改变指令数。该示例 443→27 μs 约 16.4×，缺逐项消融不能把全部收益归给缓存策略。

<a id="fi-trace-gemma-fused-add-rmsnorm-h4608"></a>

## gemma_fused_add_rmsnorm_h4608

固定入口 `flashinfer.norm.gemma_fused_add_rmsnorm`（FlashInfer 0cb2bc9b）。原位累加 residual，再把归一化结果写回 input，Python 返回 None。

```python
def gemma_fused_add_rmsnorm(input, residual, weight, eps=1e-06, enable_pdl=None):
    ...
```

声明返回 `None`。

快照轴为 batch_size 可变，hidden_size=4608。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | hidden_states | [batch_size, hidden_size] · bfloat16 |
| 输入 | residual | [batch_size, hidden_size] · bfloat16 |
| 输入 | weight | [hidden_size] · bfloat16 |
| 输出 | output | [batch_size, hidden_size] · bfloat16 |
| 输出 | residual | [batch_size, hidden_size] · bfloat16 · Updated residual (in-place: residual += input). |

<a id="fi-trace-gemma-rmsnorm-h4608"></a>

## gemma_rmsnorm_h4608

固定入口 `flashinfer.norm.gemma_rmsnorm`（FlashInfer 0cb2bc9b）。

```python
def gemma_rmsnorm(input, weight, eps=1e-06, out=None, enable_pdl=None):
    ...
```

该工况记录 Gemma-style RMSNorm: out = rmsnorm(x) * (weight + 1).

声明返回 `Tensor`。

快照轴为 batch_size 可变，hidden_size=4608。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | hidden_states | [batch_size, hidden_size] · bfloat16 |
| 输入 | weight | [hidden_size] · bfloat16 |
| 输出 | output | [batch_size, hidden_size] · bfloat16 |

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E50007-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

## 相关条目

[例 89 的 SFA、SFB 地址与容量](../cute-cpp/E60001-blockscaled-scale-layout.md) · [块级 GEMM 的尺度粒度与转置](../cute-cpp/E60007-blockwise-scale-granularity.md) · [MXFP4 GEMM 的解包、缩放与写回](E50001-mxfp4-gemm-writeback.md)
