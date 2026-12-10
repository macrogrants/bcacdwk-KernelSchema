# E21006 B200 attention 的 MFU、时钟与矩阵工作量

假设峰值随频率线性变，校正后的 MFU=名义 MFU×参考频率/实际频率。2048³ 得 46.63%×1965/1939≈47.26%，4096³ 得 58.50%×1965/1586≈72.48%。TCA 的 active/elapsed 计数独立保留。

**同一 shape 的两种后端、padding 与 TCA 怎样归一？**

<a id="flashmla"></a>

## FlashMLA 在 B200 的稀疏与稠密报告分别用了什么？

作者报告未充分优化的 FP8 cache 稀疏 decode 可达 350 TFLOP/s，稀疏 MLA prefill 前向在 B200 / CUDA 12.9 报 1,450 TFLOP/s；另有 NVIDIA 报告的稠密 MHA prefill 前向/反向 1,460/1,000 TFLOP/s。两者源码入口和任务口径均不同，且汇总未给这些峰值对应的逐点形状，不能直接折算同形状速度比。

<a id="clock-corrected-mfu"></a>

## B200 研究记录的 clock-corrected MFU 应按哪个方向归一？

原文定义名义 MFU 为 `F / (t × peak_nom)`。在指令构成相同且峰值随频率线性变化的假设下，换用实际时钟对应的峰值须乘 `f_ref / f_actual`：2048³ 得 `46.63% × 1965 / 1939 ≈ 47.26%`，4096³ 得 `58.50% × 1965 / 1586 ≈ 72.48%`（原文旧公式反写成 `f_actual / f_ref`，会算出相反方向的值）。TCA 仍由各自的 `active/elapsed` 计数定义，不从该折算推得。参考表中 2048³ 与 4096³ 的 TCA 分别为 50.0% 与 74.25%（功耗 964 W 与 984 W），与校正后 MFU 分别相差约 2.74 与 1.77 个百分点。

<a id="matrix-work"></a>

## 为什么不能把 B200 这两次 FA2/cuDNN 的“四倍”当每条 HMMA 的普适实际吞吐？

作者同表给出两组相同的 34,359,738,368 FLOPs：分别除以指令数 8,388,608 和 65,536，得 4,096 和 524,288 FLOP/instruction；分别除以各自 TC active cycles 67,108,864 和 16,777,216，得 512 和 2,048 FLOP/active-cycle。这个 4 倍仅对应这两次观测；同章用原始 MFU 7.63% 除以 TCA 51% 约得 0.150，并不能直接复出另一列印出的 0.254。

原笔记用 Tensor Core 忙周期占观测周期定义 TCA，用 `模型有效 FLOP / (时间 × 选定峰值)` 定义 MFU（FMA 按 2 FLOP，矩阵乘有效工作按 2MNK；attention 训练还须注明是否包含重算 score）。作者的 B200 模型按每 SM 四个 SMSP、每 SMSP 16,384 个 32-bit 寄存器（64 KiB/SMSP），SM 层含 TMA 与 256 KB L1/shared 描述。原章混用了 Tensor Core 个数、warp 投递与微架构归因，分析时须分别核对实际 MMA 指令、tile 与发射粒度，不能单凭 `active/elapsed` 一列反推忙槽数。

<a id="nvml-and-kernel-clock"></a>

## NVML 与内核时钟的时间窗怎样影响 MFU？

低负载 1024³ 原表报 409 W、1965 MHz、MFU 9.66%、TCA 9.6%；重负载下作者观测到 1643 MHz、1 kW，并引用空冷 1.2 kW 参照。在峰值随时钟线性且指令路径不变的模型下，将名义分母换为实际频率须乘 `f_ref / f_actual`——按表内 1939 与 1586 MHz 复算恰好得到印出的 47.26% 与 72.48%。原文亦说明 200 Hz 的 NVML 采样与另一组 `clock64` 时间窗口径不同，下表分别保留原值。

**固定参考时钟（1965 MHz）下的功耗与校正 MFU**

| Config | MFU | TCA | Avg Clock | Power | Corrected MFU | Gap |
| --- | --- | --- | --- | --- | --- | --- |
| 1024³ | 9.66% | 9.6% | 1965 MHz | 409W | 9.66% | -0.06% |
| 2048³ | 46.63% | 50.0% | 1939 MHz | 964W | 47.26% | 2.74% |
| 4096³ | 58.50% | 74.25% | 1586 MHz | 984W | 72.48% | 1.77% |

**NVML 采样时钟与 `clock64` 实测时钟对比**

| Config | NVML Clock | clock64 Actual | Overclock % | TCA | Corrected MFU | Gap |
| --- | --- | --- | --- | --- | --- | --- |
| 4096³ | 1515 MHz | 1376 MHz | 10.1% | 90.26% | 89.68% | 0.58% |
| 16384×4K×16K | 1471 MHz | 1340 MHz | 9.8% | 94.70% | 93.07% | 1.63% |

<a id="padding"></a>

## padding 对计量的影响能否从同一形状复算？

在作者的 4096³（`256×128` tile）中，`tensor_active` 与 `FLOPs/FPC` 理论值同为 134,217,728；而在 `16384×4K×16K`（`320×128` tile）中，两列分别为 2,181,038,080 与 2,147,483,648，比值约 1.01563。大 tile 的复用收益与尾部填充浪费可同时存在，而有效 FLOP 分子不包含填充元素。该表对第二组另报 corrected MFU 94.52%、gap 0.18 个百分点，与上一时钟表的 93.07%、1.63 个百分点属不同测窗，应分别保留。

| Config | Kernel | Tile | tensor_active | Theoretical (FLOPs/FPC) | Ratio | Corrected MFU | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4096³ | nvjet_tst_256x128 | 256×128 | 134,217,728 | 134,217,728 | 1.000000 | 89.68% | 0.58% |
| 16384×4K×16K | nvjet_tst_320x128 | 320×128 | 2,181,038,080 | 2,147,483,648 | 1.01563 | 94.52% | 0.18% |

<a id="instruction-counts"></a>

## 不同比例列能否直接证明 HMMA 只用四分之一资源？

不能。下面三张表分别来自模型层统计、分离的两次 batch matmul 与单 attention 测量。原始 `7.63% / 51% ≈ 0.150`，并非表内印出的 `0.254`；第一张表虽把列头标作 `MFU/(TCA×0.588)`，但多行数值接近 `MFU/TCA`，无法按表头公式一致复算。在未对齐时钟口径、有效工作量与实际执行路径前，不可把这些比值推广为所有 D、S、B、H 下的普适常数。

**1. 模型层统计（Clock: 1965 MHz）**

| Config | Attn % | MFU | TCA | MFU/(TCA×0.588) |
| --- | --- | --- | --- | --- |
| d=1024, seq=512 | 7.7% | 19.91% | 24.45% | 0.814 |
| d=256, seq=1024 | 40% | 7.13% | 14.36% | 0.496 |
| d=256, seq=2048 | 57% | 8.20% | 20.68% | 0.396 |
| d=128, seq=2048 | 73% | 6.49% | 18.19% | 0.357 |

**2. 分离 batch matmul 与 Flash Attention 2 对比**

| Component | MFU | TCA | Ratio (clock-corrected) |
| --- | --- | --- | --- |
| bmm Q@K^T (N=512) | 9.28% | 15.7% | 1.005 |
| bmm P@V (N=64) | 11.67% | 39% | 0.509 |
| Flash Attention 2 | 7.65% | 51% | 0.255 |

**3. 单 attention 不同形状与实现**

| Config | D | B×H | MFU | TCA | Ratio |
| --- | --- | --- | --- | --- | --- |
| S512_D64_H16 | 64 | 512 | 7.63% | 51% | 0.254 |
| S512_D128_H8 | 128 | 256 | 8.81% | 59% | 0.254 |
| S512_D32_H32 | 32 | 1024 | 5.81% | 39% | 0.253 |
| S1024_D64_H16 | 64 | 1024 | 6.68% | 45% | 0.252 |
| S2048_D64_H16 | 64 | 256 | 8.57% | 57% | 0.256 |
| S4096_D64_H4 | 64 | 16 | 7.92% | 53% | 0.254 |
| flash_attn_v2 (Dao) | 64 | 512 | 8.49% | 57% | 0.253 |
| pytorch_sdpa_flash | 64 | 512 | 7.63% | 51% | 0.254 |

<a id="residency"></a>

## 相同 FLOP 数为何对应不同指令条数和驻留形态？

原 FA2 launch 每 block 128 线程、255 寄存器/线程，裸乘为 32,640 寄存器/block，按 65,536 寄存器/SM 最多驻留 2 块；66,560 B/CTA 按 233,472 B/SM 可放 3 块，因此该简化模型首先受寄存器限制。原文此处另用 256 块、160 SM×2 槽，与本章他处所用的 148 SM 矛盾，不能据此标定具体板卡。两组路径执行相同的 34,359,738,368 FLOP，除以各自指令数得 4,096 与 524,288 FLOP/instruction，除以各自 active cycles 得 512 与 2,048 FLOP/active-cycle。同窗对比中 65.25% 的 Tensor Inst Rate 与 TCA 数值相等，单凭这两个派生指标无法识别物理内部闲置 lane。

**单块与双块驻留对比（SMSP 指标）**

| SMSP Metric | min (1-block SM) | max (2-block SM) | Ratio |
| --- | --- | --- | --- |
| TCA | 37.75% | 75.50% | 2.0x |
| Warps Active | 0.66 | 2.04 | 3.1x |
| Tensor Instructions | 8,192 | 16,384 | 2.0x |
| HMMA FLOPs | 134,217,728 | 268,435,456 | 2.0x |

**HMMA 与 UTCHMMA 运算路径计数**

| Counter | FA2 | cuDNN |
| --- | --- | --- |
| ops_path_tensor_op_hmma (per-warp) | 34,359,738,368 | 0 |
| ops_path_tensor_op_utchmma (per-warp-group) | 0 | 34,359,738,368 |

**指令条数与活跃周期换算**

| Metric | FA2 (HMMA) | cuDNN (UTCHMMA) | Ratio |
| --- | --- | --- | --- |
| Tensor Instructions | 8,388,608 | 65,536 | 128x |
| FLOPs/Instruction | 4,096 | 524,288 | 1/128 |
| TC Active Cycles | 67,108,864 | 16,777,216 | 4x |
| FLOPs/Active-Cycle | 512 | 2,048 | 1/4 |

**线程块资源配置**

| Metric | FA2 | cuDNN |
| --- | --- | --- |
| Block Size | 128 (4 warps) | 512 (16 warps) |
| Registers/Thread | 255 | 128 |
| SharedMem/Block | 66,560 B | 233,472 B |
| SMSP Warps Active (avg) | 1.64 | 3.99 |

<a id="inferred-clock"></a>

## 由指令数反推时钟需要哪些额外假设？

在 `F = 2,250 TFLOP/s`、148×4 个等价单元、2,048 FLOP/active-cycle 且全活跃的假设下，反算时钟约 1,856 MHz；它与 1,965 MHz 之间的差值仍需实机频率和指令调度条件解释。原笔记将 HMMA 与 UTCHMMA 的差异归因为“lane”利用率，这属作者解释，不能由两次测量推为普适代际效率。下表四条路径（0.200、0.180、0.100、0.425 ms/step）各有其 MFU/TCA/ratio 适用范围。

| Backend | ms/step | Corrected MFU | TCA | Corrected Ratio |
| --- | --- | --- | --- | --- |
| FA2 (PyTorch SDPA) | 0.200 | 7.63% | 51% | 0.254 |
| FA2 (Dao flash_attn) | 0.180 | 8.49% | 57% | 0.253 |
| cuDNN Attention | 0.100 | 15.25% | 26% | 0.997 |
| Efficient (xFormers) | 0.425 | 3.59% | 48% | 0.127 |

<a id="matched-shapes"></a>

## 同一后端的形状、耗时和 MFU 应怎样配对？

按相同的 S、D 逐格配对 MFU 与单步耗时，才能把形状变化与后端差异分开（该组未列 Hopper-specific FA3 在 B200 上的执行）。作者另报 fused 路径峰值显存为 224–225 MB 或 12–64 MB，未融合 math 为 160–1,272 MB，对照时亦须对齐 shape。整组数字按作者的计算和内核身份解读，前端名次与“代际普适”概括不作设备常数；复核时应分别核对频率功耗、实际指令与 padding 无效工作。

**各后端 MFU**

| Backend | S=512 D=64 | S=1024 D=128 | S=2048 D=128 | S=4096 D=128 |
| --- | ---: | ---: | ---: | ---: |
| cuDNN | 23.98% | 40.98% | 43.80% | 47.64% |
| FA4 (CuTe-DSL) | 16.84% | 16.82% | 16.90% | 33.53% |
| FA2 (Dao) | 14.03% | 15.06% | 15.46% | 16.01% |
| SDPA Flash | 12.73% | 13.80% | 14.06% | 14.48% |
| Flex (Triton) | 12.50% | 12.73% | 13.55% | 14.52% |
| Efficient | 5.97% | 7.04% | 6.16% | 6.21% |
| Math (unfused) | 0.78% | 1.20% | 1.24% | 1.25% |

**各后端耗时（ms）**

| Backend | S=512 D=64 | S=1024 D=128 | S=2048 D=128 | S=4096 D=128 |
| --- | ---: | ---: | ---: | ---: |
| cuDNN | 0.064 | 0.037 | 0.035 | 0.064 |
| FA4 (CuTe-DSL) | 0.091 | 0.091 | 0.090 | 0.091 |
| FA2 (Dao) | 0.109 | 0.101 | 0.099 | 0.191 |
| SDPA Flash | 0.120 | 0.111 | 0.109 | 0.211 |
| Flex (Triton) | 0.122 | 0.120 | 0.113 | 0.210 |
| Efficient | 0.256 | 0.217 | 0.248 | 0.492 |
| Math (unfused) | 1.955 | 1.276 | 1.232 | 2.450 |

<a id="paged-decode-backends"></a>

## B200 的 1-token 与 4-token paged decode 各计了哪些字节？

FlashInfer 的公开基准以 B200 为图表设备，固定 BF16、页大小 16、64 个 Q 头、8 个 KV 头、D=128，扫描 B=1/8/64 与 KV 长度 1024/4096/16384；输出中的 `MTP=0/3` 对应每请求 1/4 个 Q token。流程为先 plan 并预分配输出，再在 CUDA Graph、冷 L2、启用 PDL 条件下做 10 次 dry run、50 次 repeat 取 run 均值（TRT-LLM 路径清空 64 MiB workspace、CuTe DSL 路径将输出置零，均在计时窗之前）。当 Q token 多于 1 时程序跳过 FA2。

在 `B=1、KV=1024、MTP=0` 下，FA2、TRT-LLM、CuTe DSL 分别为 12.243、6.301、4.862 µs。脚本分子计两份 Q（Q 与输出）加 K/V 缓冲，共 `2×1×64×128×2 + 1×1024×2×8×128×2 = 4,227,072 B`；除以 4.862 µs 得约 0.87 TB/s（原表按一位小数印为 0.9）。保持 B=1 而将 KV 增至 4096 时，TRT-LLM 与 CuTe DSL 变为 8.128 与 11.002 µs，快慢排序翻转。完整 18 个形状、45 个有效后端组合的原始耗时、一位小数带宽与逻辑分子见同目录附表（未附物理 DRAM 读写或运行时钟）：[B200 paged decode 逐形状和后端（TSV）](E21006-paged-decode-backends.tsv)。

## 相关实验与规格

[B200 的硬件规格与适用条件](../../../hardware/nvidia/E10002-b200-hardware-specifications.md)
