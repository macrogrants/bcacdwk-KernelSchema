# E21702 Attention 在不同设备上的方向、精度与计时窗

<a id="by-device"></a>

## 同一张卡怎样分别查前向、反向与基线？

同样的 self-attention，历史图给四个整数柱标，FFPA 技术报告给明确的 BF16 计时条件。图中 dtype 按指标、方向和 case 聚合，作图程序优先选 BF16，否则选其余输入 dtype 的最大值；缺少当次逐 dtype 日志。附表的 Nq/Nkv 由同版 bench 的 case 规则给出，cross 取 1024/N，原图只标全局 N。[原图各输入的四个柱标](E21702-attention-windows.tsv)

技术报告 §4.1 使用 PyTorch 2.11、CUDA 13.0，B=1、H=32，默认 BF16 计算、FP32 累加。对照 PyTorch SDPA 的 efficient 后端，预热 2 次、计时 10 次取中位。self 前向、反向分别计每头 4N²D、10N²D 的主矩阵 FLOP，乘 B×H 得整次运算量。速度比为同方向 SDPA 时间除以 FFPA 时间。吞吐和倍数各有独立的显示精度。[论文按卡、后端、方向与缓冲精度合并的工况](E21702-report-conditions.tsv)

<a id="h800-pcie"></a>

## H800 PCIe：原图与 BF16 self 的两个窗口

8K、D=512，原图中 self 的 FFPA / SDPA 前向 222 / 79、反向 90 / 34 TFLOP/s。技术报告表 4 同名板的 Triton BF16 self 前向 203 / 77、反向 87 / 34 TFLOP/s，作者报 2.64×、2.53×。表中 FFPA 的 21.7 ms、126.3 ms 由吞吐反推；例如 4×32×8192²×512/(203×10¹²)≈21.7 ms。[SXM5 的稠密与稀疏 MLA 设备条件](../../../hardware/nvidia/E10009-h800-sxm5-hardware-specifications.md)

同为 B=1、H=32、N=8192，旧 D=320 图的 self 前向 FFPA / SDPA 为 290 / 93，反向 115 / 33 TFLOP/s。与 D=512 图比较时须保留头维。

<a id="h20z"></a>

## H20Z：8K 的 CuTe DSL 图题

在图题 **NVIDIA H20Z**、B=1、H=32、D=512、N=8192 的 self 上，前向 FFPA / SDPA 384 / 134，反向 234 / 45 TFLOP/s。GQA 对应 395 / 133、242 / 45。另一张 N=16384 图的文件名含 h20z，图内却写 H200；例如 self 的 417 / 122、239 / 47 留在附表的“身份冲突”行。[原图各输入的四个柱标](E21702-attention-windows.tsv)

<a id="h20"></a>

## H20：技术报告中的 BF16 与 decode

表 4 点名 H20，Triton 的 8K self 前向 FFPA / SDPA 112 / 64，反向 92 / 28 TFLOP/s；FFPA 分别 39.1、119.3 ms。表 6 在 Nq=1、Nkv=8192 的 decode 前向/反向为 3.31× / 6.05×，其工作量比 self 小。[H20 设备与模型的 148 TFLOP/s 分母](../../../hardware/nvidia/E10008-h20-hardware-specifications.md)

<a id="h200"></a>

## H200 SXM：头维、后端与原表差异

CuTe DSL 的 D=512、8K/16K 逐 dtype 时长见 H200 原表。8K non-aligned 用 Nq=Nkv=8191，BF16 反向从 70.83/11.81 ms 得 6.00×，对应报告表 6；表 7 同位置写 6.05×。D=320、16K 的 GQA（8 个 KV 头）前向为 335 / 128 TFLOP/s、2.61×，non-aligned 反向为 170 / 42 TFLOP/s、4.03×。同卡表 9 的 Triton baseline 禁用 TMA 和 warp specialization，8K、D=512 的 self 仅为前 259 / 136、反 134 / 46 TFLOP/s，另有 Decode 的 2.1 / 0.70、1.7 / 0.38。CuTe DSL 在表 6 的 decode、mask、dropout 格空缺。[H200 的 40 行 FP16/BF16 逐方向毫秒与吞吐](../h200/E21202-ffpa-attention-forward-and-backward.md#measurement-conditions)

<a id="l20"></a>

## L20：改变反向梯度缓冲的代价

表 5 的 BF16 self、8K、D=512 不变，前向 FFPA / SDPA 为 45.4 / 74.8 ms。反向用 BF16 梯度缓冲为 192.1 / 353.2 ms，用 FP32 为 250.0 / 373.6 ms；成对速度分别约 1.84×（作者列 1.83×）及 1.49×。表 10 给出的精度范围针对架构与缓冲组合，SM≤89 的 BF16 causal 在 BF16 梯度缓冲下 max |ΔdV| 约 8×10⁻²，FP32 缓冲时 ≤2×10⁻²。[论文按卡、后端、方向与缓冲精度合并的工况](E21702-report-conditions.tsv)

另一张 L20 原图在 D=320、8K self 下标出前向 FFPA / SDPA 为 97 / 56，反向 55 / 30 TFLOP/s，未标梯度缓冲精度。

<a id="l20-merge"></a>

## L20：只合并两段 attention 状态需要多久？

另一个基准将 prefix/suffix 两段的输出和 LSE 合并；D=128。下表取其 L20 原始性能表里相同 4,096 个 token 的三组头数，以及同条件 BF16 的一组。附带的测试程序对每条实现预热 2 次，20 次 CUDA event 区间逐次同步并算平均；程序默认同时输出 LSE。读速度比须用 Triton 时间除以 CUDA 时间。

| tokens | heads | dtype | Torch（ms） | Triton（ms） | CUDA（ms） | 作者速度比 |
| --- | --- | --- | --- | --- | --- | --- |
| 4096 | 16 | FP16 | 0.32471 | 0.08289 | 0.01981 | 4.1841× |
| 4096 | 32 | FP16 | 0.71306 | 0.15442 | 0.06354 | 2.4304× |
| 4096 | 48 | FP16 | 1.02671 | 0.30397 | 0.23511 | 1.2929× |
| 4096 | 16 | BF16 | 0.32445 | 0.08197 | 0.01986 | 4.1272× |

在同文的 R1 671B 部署测试（PP=3、TP=8、最大并发 16、32 个成功请求）中，4K 输入、1K 输出，启用 CUDA 合并前后平均 TTFT 为 5,687.80 / 5,654.02 ms，下降约 0.59%；这项量涵盖完整服务请求。[两段局部输出与 LSE 的合并方法](../../../programming/cuda-cpp/E50008-attention-backends-and-split-kv.md)

<a id="rtx-5090"></a>

## RTX 5090：保持后端时改变 D

报告 §4.3 的 Triton self 结果在 D=512 为前向 2.08×、反向 2.49×，D=320 分别为 1.72×、2.20×，每一项以同 D、同方向的 SDPA 为分母。[RTX 5090 设备与片上资源](../../../hardware/nvidia/E10014-rtx-5090-hardware-specifications.md)

**D=1024 的 SDPA 能否用作分母？** 技术报告 §4.3 描述其 D=1024 环境中 SDPA 编译失败或溢出过重；同项目另一张图题为 RTX 5090、B=1、N=8192、H=32、D=1024，却给 self 前向 FFPA / SDPA **133 / 78**、反向 **83 / 32** TFLOP/s。D=640 图为 136 / 79、105 / 37。图未附本次 dtype、后端选择或编译记录，两个来源的适用条件无法对齐，不能从报告推断所有 RTX 5090 的 D=1024 都无法运行 SDPA。

<a id="t4"></a>

## Tesla T4：三个 masking/dropout 条件

早期 FlashAttention 图题只写 T4，纵轴是速度倍数。项目性能说明以 PyTorch standard attention 的前向+反向为基线，该旧图没有独立标出测量方向、batch、头维、PyTorch 版或 dtype。下表按柱高约读；完整条件只限于图例与横轴。

| 序列长度 | dropout + masking | 仅 masking | 无 masking、无 dropout |
| --- | --- | --- | --- |
| 128 | 3.76× | 3.42× | 2.71× |
| 256 | 3.21× | 2.88× | 2.24× |
| 512 | 3.19× | 2.87× | 1.84× |
| 1024 | 3.31× | 2.89× | 1.59× |
| 2048 | 3.16× | 2.83× | 1.49× |

另两幅图各写 “T4 (Forward Only)” 和 “GTX 3090”。5 个长度×3 个系列的 15 个柱顶逐一相同，缺少能区分两次采集的记录。

<a id="figure-speedups"></a>

## 同一个 N、D 的速度图和吞吐图怎样核对？

倍率图标出八种 case，蓝柱是前向、红柱是反向，灰柱 SDPA 基线恒为 1。RTX 5090、D=320 的 decode 在 N=8192 为前 2.3×、反 1.8×，N=16384 为前 3.3×、反 2.8×。L20、N=1024、D=512 的图题仅给反向，decode 为 1.1×，non-aligned 为 2.0×。十张图共 80 组、152 个方向读数。表中空格表示图中无该方向，Nq/Nkv 沿用本节前述 case 规则。[三种卡的全部倍率标签](E21702-figure-speedups.tsv)

同图题和形状可以做舍入核验。例如 RTX 5090、N=8192、D=1024 的 self，吞吐图给 133/78≈1.71 和 83/32≈2.59，与倍率图 1.7×、2.6×相容。D=512 的 self 倍率图为 2.3×、2.8×，论文的 BF16 对照为 2.08×、2.49×。逐 case、逐方向的聚合优先选 BF16，缺 BF16 时才从余下 dtype 取最大值。只有原运行日志才能关联单次计时。

同版绘图器另有仅为演示的固定倍率模式。它把设备名设为 RTX 5090，可按参数改变 N 和 D 的图题，BF16 self 仍为前 2.08×、反 2.49×，两个延迟和正确性字段均空，也跳过吞吐图。十张存档倍率图各自的标签见表，单凭设备名或倍率一致不能判定某次真实设备运行。
