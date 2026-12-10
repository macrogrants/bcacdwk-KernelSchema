# E40007　NCU 的相关 ID、绝对 PC 和源码

先核对 metric 自己的实例数和 correlation ID 类型。一个 launch ID 即使恰好是可反汇编的整数，也不会变成逐 PC 样本：B300 LDGSTS 的整核 DRAM 读、写与耗时均无 IDs，`launch__registers_per_thread` 的 `(0, 32)` 只表示 launch 0 使用 32 regs/thread。

适用条件：Nsight Compute `2025.4.0.0`、B300 SM103（Antonio Moral 的 GB300 microbench 研究），以及自备的 range/action 与 metric 实例。

[Nsight Compute Report Interface](https://docs.nvidia.com/nsight-compute/PythonReportInterface/index.html) · [复算时窗或读取自己的报告](../../../../examples/profiling/ncu_action.py)

<a id="measurement"></a>

## 连接 metric 实例与 PC

在同一个 range/action 内，绝对 PC `0x100055df970` 的 SASS 为 `LDGSTS.E.BYPASS.128`，对应 `cp.async.cg.shared.global`（16 B 复制）与 `ldgsts.cu` 第 20 行，但该报告缺 long-scoreboard PC 采样。若自备采样 metric 带逐 PC IDs，应按其 `(id, value)` 对归属，重复 PC 的独立计数求和，采样率或已归一指标则按原分母合并。例如 2025.4.1 SDK 随附的 Sobel 报告有 372 个 long-scoreboard 命中，最热 PC 占 274/372（73.7%）；分母仅为该 reason 的原始 warp 采样，不代表 kernel 总周期。[本地人工输入与 SDK 命令](../../../../examples/profiling/README.md)

<a id="hotspots"></a>

## IAction 能解出一条指令就有动态样本吗

34 个 action 共 9,209 个 metric/report 项，其中 2,324 个带实例关联 ID，但按报告与各自反汇编绝对地址求交均为空，且本组无 `pcsamp` 命名指标。拿 `launch__block_size` 的 `ID=0` 调 `sass_by_pc` 虽能解码函数入口，但该 ID 来自 launch 实例，不能据此把 `block_size`、时长或 DRAM 字节分摊给指令。

<a id="detail-3"></a>
<a id="detail-4"></a>

九份 BF16 报告各含 1 个 action、共见五种符号文本（同一库在不同形状会选到不同 nvJet 符号）。各 action 均能列 SASS，但选出的 161 个地址既无对应 PTX 或可恢复源行（逐报告留空），也没有可将运行时字节或 stall 归到静态 PC 的计数。

<a id="sampling-subject"></a>

## PM 采样与 warp 采样能分别回答什么

PM Sampling 在 kernel 内按时间观测性能计数变化；warp sampling 周期性抽取 warp 状态，可按 PC 和 stall reason 做分布。单个静态地址的反汇编不能证明该地址在本次报告中被采到；报告 PC 停顿占比须给出同一 action、命中次数及分母。调整 warp sampling 参数时固定该版周期编码，分析时记录实际采样间隔。

<a id="pc-counters-or-timed-samples"></a>

## 为什么同一报告的源码行停顿数与 timed-warp 样本表会不同

- **按 stall 指标实例汇总**：固定 helper 只接收带 correlation ID 的计数，把 ID 当 PC 并累加非零值，找不到 `source_info` 的 PC 归入 `("?", 0)`。
- **按 timed-warp 逐条计数**：按实际 PC 与 stall reason 统计，并将 out-of-cubin 样本单独分桶；完整性满足 `in-cubin + out-of-cubin = 总样本数`、`有源行 + 无源行 = in-cubin`。例如 100 个样本中 4 个在模块外、7 个在模块内无源行，则源码行表只解释其余 89 个。

两条路径读取的源字段和筛选条件不同，比较前须核对报告、action、采样集合及丢失归属。

## 相关条目

[同一 cubin 的函数和相对 PC](../../../../programming/sass/E90001-cubin-function-offsets.md) · [从同一 action 的绝对 PC 找源行](../../../../programming/sass/E90002-absolute-pcs-and-line-information.md)

[Sobel 示教 action 的生产者及输入](../../nvidia-sm86/2023.3.0.0/E40018-rtx-a4500-sobel-transpose-and-double3-actions.md#samples) · [同一 PC 重复实例在 SASS 与行视图的计法](E40006-occupancy-and-counter-rollups.md#native-method-source-metrics)
