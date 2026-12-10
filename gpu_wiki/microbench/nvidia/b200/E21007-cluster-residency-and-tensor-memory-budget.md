# E21007 B200 双 CTA 的驻留与 TMEM 预算

B200 双 CTA 的 tile、寄存器、SMEM 与 TMEM 必须同时允许目标驻留数。按每个 SM 的工作而非 pair 的总工作核算 MAC，末尾不完整波次再按实际常驻 CTA 数和 CLC 工作分派解释。

**tile、寄存器、stage 与 CLC 尾波何时改变实际驻留或时长？**

<a id="hadamard-ceiling"></a>

## Hadamard 屋顶随最后一次 shared 交换怎样变化？

作者对 `N = 2ᴸ` 的每行计 `N×L` 次加减，BF16 输入输出共搬 `4N B`，并假定 SM-local 屋顶为 128 B/clk/SM。每轮 staged shared 交换消耗 `8N B`：8K/16K 尾部直接写回使 `S = 2`，32K 下 `S = 3`；旧 shuffle-heavy 路径需 `48N B`。模型对 B200 取 148 SM、1.85 GHz、GMEM 8.0 TB/s（即 29.22 B/clk/SM），全设备 SMEM 估为 35.05 TB/s（`SMEM/GMEM = 4.38×`）。各点预测取 GMEM 与 SM-local 等上界的最小值，括号内标注限制该点的资源：

| 归约宽度 N | staged-SMEM (op/clk/SM) | 旧 shuffle-heavy (op/clk/SM) | 预测速度比 |
| --- | --- | --- | ---: |
| 8K | 95.0（GMEM） | 34.7（SM-local） | 2.74× |
| 16K | 102.3（GMEM） | 37.3（SM-local） | 2.74× |
| 32K | 80.0（SM-local） | 40.0（SM-local） | 2.00× |

以上为分析模型结果，真实耗时仍受驻留、数据依赖与末段可行性影响。

<a id="cross-generation-ports"></a>

## 为什么跨代 MMA 不能只替换助记符？

`m16n8k16` 按满 tile 计每条 2×16×8×16 = 4,096 FLOP。原技术说明以 A100 的 warp 协作、Hopper 的四 warp WGMMA、Blackwell 的 `tcgen05`/TMEM 解释跨代布局与同步差异：Blackwell 的 `tcgen05` 须区分单线程发射、CTA group、A/B 操作数来源及 D 驻留于 TMEM，不能把“4 个 warp 协作”套作所有 SM100 单条指令的发射主体。示意中出现的 256 KB TMEM、寄存器、32/128 线程或约 30 cycles 须各自回查对应规格或实测。FP64 GEMM 的 80.7% 与 H200 的 55.6%（相差约 25.1 个百分点）出自另一报告的 workload，与 attention 速度无关；原章所列 100%、约 63%、约 25% 均为未附同源码同窗的历史概括。

<a id="two-cta-shared"></a>

## 双 CTA 的 shared 预算错误怎样同时影响 wall 与 NCU？

旧 Verda B200 的 LoRA shared 被多计约 16 KB，挤压主路 stage 并按 CTA group 再分摊一次；修正后作者报生产 shape 从 566 提至 1,685 TFLOP/s，MFU 从 4.2% 提至 16.9%。同一 launch 的 NCU 显示 Duration −31.2%、SM 吞吐 +11.99 个百分点、SM Active Cycles −36.3%。注意 UTCQMMA 的精度 ops-path 与 HMMA subpipe active cycles 属两类量，`sm__pipe_tensor_subpipe_hmma_cycles_active.avg.pct_of_peak_sustained_active` 不等于某种精度的指令条数。

<a id="registers-and-stages"></a>

## 降低寄存器或多加一级 stage 何时真的改变驻留？

需按单 CTA 的 threads/warps、寄存器与动态 shared 分别计算驻留上限，再结合实际 waves、eligible warps 与端到端时间验证。资源上限、MMA 指令形态以及调用它的高级 API 分属不同层次的问题。

<a id="tile-and-synchronization"></a>

## 双 CTA 怎样在更大 tile 与同步代价间取舍？

`cta_group::2` 按指定 cluster 和配对约束协作（示例把 M=256 拆为各 128 行），取舍还取决于 A/B 布局、两侧 TMEM 资源与生命周期以及 leader/peer 完成握手。单 CTA 同样可完成满足条件的工作；技术说明中“单 SM 只达约 50%”缺少通用同窗实证。

<a id="mbarrier-completion"></a>

## 怎样确认 mbarrier 已满足本阶段的两个完成条件？

在目标 shared 地址以匹配的 expected arrivals 初始化，并在发布点确保初始化可见；每个阶段分别满足到达计数与异步事务的预期字节数，`try_wait` 的 phase/parity 与当前 slot 对齐后再消费；跨 CTA 还须核对 cluster 可见性。

<a id="memory-traffic"></a>

## 定位访存瓶颈时应先查哪种流量？

global request 的 sector 合并、L2 命中、DRAM 字节与 shared-bank wavefront 位于不同层级。先对齐同一次运行、相同请求分母和读/写方向，再决定做重排、tiling、向量化或 shared swizzle。原博客索引仅作示例出处。

<a id="tensor-memory-columns"></a>

## TMEM 数据列、可分配列和旧延迟读数怎样区分？

TMEM 组织为 128 行 × 512 列 × 4 B = 256 KiB（每列 512 B）。128×192 的 FP32 数据占 192 列，实际申请须按所选指令的合法 `nCols` 取整；两份 128×256 FP32 恰好占满 512 列。申请与释放按集体参与和对应 CTA group 执行，分配句柄、列偏移与 `ld`/`st` 真正完成须分别确认。参考表中的约 420/30/4 cycles 未附同卡原件、依赖链或时钟，不能当作 TMEM/shared/register 的固定访问延迟。

<a id="tensor-map"></a>

## TMA 描述符、目标地址和完成量怎样相互约束？

host tensor map 的 rank、元素类型、全局 byte stride、box 与 swizzle 共同决定寻址；32/64/128 B swizzle 须与 MMA 的 SMEM descriptor 匹配，原技术说明中“每个元素 256 B”“所有 tcgen05 必须 128 B”不能当作通则。G2S load 依赖正确的 barrier/phase 与期望事务字节，S2G store 按 bulk group 完成；multicast 要求收件 CTA 在同一 cluster 且 mask 与 barrier 匹配。两个 CTA 共用 B tile 并不保证实测 DRAM 流量恰好减半。

<a id="assembly-targets"></a>

## 怎样将 SM100 示例拼法接到可靠的汇编形式？

示例中的 `tcgen05` 分配、MMA、取回与释放围绕同一 TMEM 生命周期。完整汇编形式须逐项核对数据类型、CTA group、地址与 predicate，FP4 打包转换另涉及 rounding/`satfinite`。缓存 hint 只表达请求倾向，实际耗时与命中率以原报告为准。

<a id="whole-kernel-denominator"></a>

## 255 至 1,476 TFLOP/s 的各阶段与分母

同一作者序列依次给出 255、695、940、1,476 TFLOP/s，对照 cuBLAS 1,507 TFLOP/s（末项约 97.94%）。最后一步同时引入 persistent 与 CLC，不能把全部增益单独归因于取消调度。1/2 CTA、A 来源、block scale、指令 kind 及 TMEM 结果须与目标版本分开核对：elected thread 发出 MMA，`commit`/`mbarrier` 完成与可见性 fence 分开，alloc/dealloc 另有集体参与约定。示例位域及“128 B swizzle 必需”不推广到全部合法描述符。

<a id="launch-configuration"></a>

## 技术笔记的“默认开启”怎样落到一次实际 launch？

需逐版本、逐 kernel、逐 stream 检查 launch attribute、producer 是否调用触发以及 consumer 是否在首次依赖读前等待。单条注释或架构名既不能证明本次 launch 启用了 PDL，也无法给出实际重叠时长。

<a id="clc-tail"></a>

## CLC 的利用率、尾波和 GFLOP 分母来自哪种试验？

原示例假定 132 SM、每 SM 1 CTA、256 个 tile：第二波剩 124 个 tile，8/132 ≈ 6.06% 的空槽仅存在于第二波（示意的 16×16 网格不含 `(0,131)`）。用 CLC 接管尚未启动的工作须依次执行 `try_cancel`、等待异步响应、检查成功谓词并读取 CTA 坐标；若只按每 SM 1 个常驻块发射普通任务队列，则须另配独立工作来源。作者给出 2048²、4096²、8192² 的利用率分别为 86→98%、92→98%、97→99%（绝对变化 +12/+6/+2 个百分点，相对变化约 +14.0%/+6.5%/+2.1%）；`M=32, N=K=8192` 是独立的 decode 示例。缺少配套设备与计数窗时仅作历史示例。

<a id="historical-comparisons"></a>

## 同次基线、版本和计时分母

下列历史标题包含独立数字、分母或易误读结论。请保留作者的版本标签和单位，并结合同节的测试输入、正确性与对照方法解读。

85% 以该教程的 cuBLAS SOTA 对照为分母，路径组合 multicast、2-SM、warp-specialization 与输出双缓冲，各项无独立归因。

| 实现与限制 |
| --- |
| Blackwell Matrix Multiplication Part 3: Achieving 85% SOTA |

讲义同时写目标/参考 1640 TFLOP/s 与 1.35 GHz，各阶段结合 tile/输入、GPU 及实际表行，不能把转述的参考值当这次 GPU 采样。

| 实现与限制 |
| --- |
| 5.1 Compute-Bound Optimization Summary (Baseline: 1640 TFLOPS @ 1.35 GHz) |

原 B200 教程的 1476/1507 TFLOP/s≈97.94%，基线 cuBLAS 与最终 kernel 的 tile/调度组合限定该比值。

| 实现与限制 |
| --- |
| Building a tcgen05 GEMM from Scratch: Reaching 98% of cuBLAS on Blackwell |

## 相关实验与规格

[B200 的硬件规格与适用条件](../../../hardware/nvidia/E10002-b200-hardware-specifications.md)
