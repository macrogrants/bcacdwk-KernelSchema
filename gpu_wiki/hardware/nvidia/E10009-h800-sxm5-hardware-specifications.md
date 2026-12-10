# E10009 H800 SXM5 的 FlashMLA 预算与 H800 SXM 的算子实测

本页分两类 H800 记录，不跨板混用：前半部分为 **H800 SXM5** 上的 FlashMLA 预算（稀疏解码每 token 存 512 个 E4M3、4 个 FP32 scale 和 64 个 BF16 RoPE，共 656 B；稠密 BF16 解码另报 3,000 GB/s 带宽窗与 660 TFLOP/s 计算窗，来自不同输入）；末尾为 **[仅标作 H800 SXM 的 Mamba2 chunk-scan](#h800-sxm-chunk-scan)**（未给 SXM 代际）。另有 [仅标 H800 SXM 的 FP16/FP8 GEMM](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h800-sxm-gemm) 与 [具名 H800 PCIe 的 attention](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#h800-pcie)。

**怎样计算 FlashMLA 每 token 的流量并选带宽分母？**

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| author nominal compute basis | 990 TFlops |
| reported throttled clock | ~1600 MHz |
| practical peak under throttling | ~865 TFlops |

<a id="memory"></a>

## 显存、带宽与缓存

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| author nominal HBM efficiency basis | 3.35 TB/s | H800 SXM5（库或项目条件），作者 MLA roofline 分析，频率依具体运行，计算原段，不跨作额定或发布规格。 |

<a id="specifications"></a>

## 规格与适用边界

H800 SXM5 项目的工作负载估算依赖它的实际时钟与运行形状。 频率改变时应重算依赖该时钟的上界。

<a id="flashmla-sparse-decode"></a>

## FlashMLA 稀疏解码：每 token 字节与双 CTA 协作

每个 token 有 512 个 E4M3、4 个 FP32 scale 和 64 个 BF16 RoPE 元素，共 656 B。每个 CTA 管 64 个 query head。按作者 132 SM、1.83 GHz 和 989 TFLOP/s 的工作模型，MMA 每 token 约 34 cycles，而对全 512 个量独立转换约需 50 cycles（均按指令吞吐推算）。作者把两个 CTA 放在同一 cluster，各以 128-bit load 取一半 KV、解量化并用 `st.async` 写入对方的 shared memory，完成后用 cluster transaction barrier 同步。

B=128、128 heads、s_q=2、topk=2048 时，作者报告 crossover 版本 410 TFLOP/s，先前的 FP8 sparse kernel 为 250 TFLOP/s；topk=32768 的另一次报告上至 460 TFLOP/s。640 TFLOP/s 属此前 BF16 dense 路径，输入工作量另计。

<a id="flashmla-dense-roof"></a>

## H800 稠密 MLA 在什么条件下从带宽转为计算受限？

对 BF16、KV 长度大于活跃 query 数很多时，作者取运算量约 `2 h_q s_q s_k (d_k + d_v)`，主要读量约 `2 s_k d_k B`，算术强度为 `h_q s_q (d_k + d_v) / d_k`；若 K、V 维度近似，可用约 `2 h_q s_q` FLOP/B 初筛。H800 SXM5 标称 3.35 TB/s、990 TFLOP/s，作者该机降频约 1,600 MHz，将理论算力改为约 865 TFLOP/s，分界约 `h_q s_q = 128`；应按实际运行时钟和维度复算。

老版 compute-bound 约 580 TFLOP/s、带宽受限约 3,000 GB/s。新排程将占 32,768 寄存器的输出拆成两个 64×256 块交给不同 warpgroup，新版计算窗可达 660 TFLOP/s（作者按降频理论峰值称最高约 80%），带宽窗仍约 3 TB/s（较旧 ping-pong 版约慢 2%）。两组极值分别属于不同输入。

<a id="flashmla-published-shapes"></a>

## 同一项目的稀疏预填、稠密解码和稀疏解码该选哪组数据？

FlashMLA 在 H800 SXM5 / CUDA 12.8 的不同报告中，稠密解码的带宽窗可达 3,000 GB/s、计算窗可达 660 TFLOP/s，稀疏 decode 的 FP8 cache、BF16 MMA 计算窗为 410 TFLOP/s，稀疏 prefill 前向另报 640 TFLOP/s。2025-04-22 版的 5%–15% 仅是开发者对该版计算受限负载的报告。前向/反向、稀疏/稠密和数据类型应分别保留。

<a id="flashmla-kv-bytes"></a>

## 稀疏 MQA 的 FP8 cache 每 token 为什么恰为 656 B？

该版本将稀疏 decode 的架构支持写为 SM90/SM100、MQA、带 scale 的 FP8 KV。按 token 顺序先存 512 B 的未加 RoPE 的 E4M3，再存 16 B、4 个 FP32 scale（每 128 个量一个），最后 128 B 存 64 个保持 BF16 的 RoPE 元素。合计 656 B，载入后才解量化为 BF16 参与矩阵乘。

<a id="mla-task-length"></a>

## 稀疏 decode 的 top-k 与稠密 decode 的长度怎样对应？

FlashMLA 的 H800 SXM5 对照在 batch=128、128 个 query 头、每请求 2 个 query、top-k=2048 时，将稀疏 FP8 KV decode 的时间与同项目稠密 decode 的**约 3,000 个 KV token**相比，作者报告两者时间接近；未给该交点的绝对毫秒。3,000 在此处是稠密序列长度，与另一实验 3,000 GB/s 的带宽单位不同。对于单独的 BF16 稠密排程，64×576 个 K 元素分成九次 64×64 TMA，消费者可在一块完成后开始对应 GEMM。按 BF16 算每次 8,192 B，九次为 73,728 B。

在固定 dense 版本中，初始 K 块由 CTA 线程 0 发九次，交替阶段由两个 warpgroup 的组内线程 0 分工。[FlashMLA 预热与主循环的发起者](../../programming/cute-cpp/E60018-blackwell-fmha-forward-and-backward.md#flashmla-dense-consumers)

<a id="h800-sxm-chunk-scan"></a>

## 仅标作 H800 SXM 的记录里，chunk-scan 前向随序列长度怎样变化？

Tile-AI 的 Mamba2 chunk-scan 表将运行设备标为 **NVIDIA H800 SXM**，driver **560.35.05**，运行提交 `8a5eb569`。对默认调优空间，作者固定 batch=8、heads=80、groups=1、chunk_size=256、每头 dim=64、dstate=128，仅改 seq_len。该记录未给 SXM 代际或运行实钟。上文 SXM5 的 FlashMLA 板型与降频假设各只用于上文的实验。后附比较图的**图内标题写 NVIDIA H800**，横轴只有 CC0…CC5；README 的替代文本和图注却写 **NVIDIA H100**。比较段点名 Triton v3.5.0、mamba-ssm v2.2.6.post3、Helion v0.2.1。图没有区分 SXM 板型，也没有把六个 CC 标签逐个对应到 seq_len，现有材料无法将柱子与本表配成同卡同一次采样。[Tile-AI 的原表、计算式与图注](https://github.com/tile-ai/tilelang/blob/46f3d1c92471d5abe6eaaa36e075ad78d98bd42f/benchmark/mamba2/README.md)

原工作量分两项。每个序列位置先计块内三角部分 `2×batch×chunk_size×heads×dim×0.5`，再加状态项 `2×batch×heads×dim×dstate`，合计 20,971,520 FLOP，整次再乘 seq_len。下表以显示的毫秒分别复算，原报吞吐保留三位小数。

| seq_len | 每序列块数 | 原表 ms | 原报 TFLOP/s | 用所列 ms 复算 TFLOP/s |
| ---: | ---: | ---: | ---: | ---: |
| 1024 | 4 | 0.169 | 126.477 | 127.070 |
| 2048 | 8 | 0.329 | 130.195 | 130.546 |
| 4096 | 16 | 0.645 | 133.054 | 133.177 |
| 8192 | 32 | 1.278 | 134.362 | 134.428 |
| 16384 | 64 | 2.531 | 135.711 | 135.756 |
| 32768 | 128 | 5.076 | 135.379 | 135.381 |

seq_len=1024 时，21,474,836,480 FLOP ÷ (0.169×10⁹) = **127.070 TFLOP/s**，原报 **126.477**。按原报吞吐反推为约 0.16979 ms，源表未给逐次时间、取整方式或足以解释差额的记录。六点的最高原报值在 16384，为 135.711 TFLOP/s。发布表所在版本的程序定义 FP16 张量、FP32 累加；每个历史运行实际选择的配置未披露。[计量程序](https://github.com/tile-ai/tilelang/blob/46f3d1c92471d5abe6eaaa36e075ad78d98bd42f/benchmark/mamba2/benchmark_mamba_chunk_scan.py#L361-L373) · [同标 H800 SXM 的 FP16、FP8 GEMM 七个 K](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h800-sxm-gemm)
