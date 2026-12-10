# E21102 H100 shared 与 SHFL 混合归约

SHFL 的 warp 内交换和 shared 的跨 warp 交换应按同一热循环测。每 SM 每周期处理的字节、单一 warp 等依赖值的 cycles，以及归约需交换的轮数，分别决定吞吐上界、结果可用时间与总工作量。

**混合热循环中如何区分每 SM 服务率与每个 warp 的等待？**

<a id="reduction-hierarchy"></a>

## 归约为何先在低层级合并，再跨 CTA 交换？

作者在 Hopper 说明中给出教学级估算：延迟约 shared 10–20 ns、L2 150–200 ns、DRAM 400 ns；整卡带宽约 shared 20–30 TB/s、L2 5–10 TB/s、HBM3 标称 3.35 TB/s（原段未附逐级指针链的工作集与计时窗）。具体 softmax 还采用 cluster 内 DSMEM 做 CTA 间交换，单次 128-bit 连续访问承载 4 个 FP32 或 8 个 BF16；实际每 CTA 的 SMEM 上限、cluster 大小与占用率须由设备与 kernel launch 查询。

<a id="hadamard"></a>

## H100 上减少一次 shared 交换，为何整核反而慢？

H100 SXM，M=16,384、N=32,768、BF16，每 CTA 动态 shared 为 132 KB，使各方案均驻留 1 CTA/SM。下表按 EPT（每线程元素数）的真实时窗对比：

| EPT | 线程/CTA、寄存器/线程 | 平均活跃 warp / 上限 | 有效 S | DRAM 峰值占比、GB/s | long_scoreboard、mio_throttle |
| --- | --- | --- | --- | --- | --- |
| 32 | 1024、63 | 30.1 / 32 | 3 (no tail-direct) | 75%、2512 | 19.5%、19.9% |
| 64 | 512、128 | 14.9 / 16 | 2 (tail-direct on) | 63%、2102 | 35.6%、7.6% |
| 128 | 256、159 | 7.8 / 8 | 2 (tail-direct on) | 63%、2156 | 44.4%、5.2% |

在另一组 GPU 7 测量中，`torch.clone` 的 BF16 与 FP32 有效带宽分别为 3,003 与 3,029 GB/s（占 3,350 GB/s 单向 HBM 峰值的 89.6% 与 90.4%）；默认 `EPT=32` 的 Hadamard 分别为 2,530 与 3,005 GB/s（约对应 clone 的 84.2% 与 99.2%，每行每 SM 多 1.08 与 0.09 µs）。

清理 JIT cache 后重测 `EPT=32/64/128`：BF16 依次为 2,529 / 2,006 / 2,147 GB/s（每行每 SM 超出 clone 1.07 / 2.85 / 2.28 µs），FP32 依次为 3,005 / 2,998 / 2,982 GB/s（超出 0.08 / 0.11 / 0.17 µs）。该轮重测中 BF16 `EPT=64` 未通过 tail-direct 条件而改走 `S=3`（2,006 GB/s）；此前主动关闭 tail 时为 2,002 GB/s，而上表开启 tail 的 2,102 GB/s 属旧测窗。另一次将 BF16 `copy_vecsize` 改为 4 的对照为 2,486 对基线 2,519 GB/s。作者规划的 persistent CTA 加 `cp.async` 预取目标（≥2,900 GB/s）仍属改造目标。

<a id="warp-mix"></a>

## H100 / SM90 · 共享内存与 warp shuffle

原作者报告的 H100/SM90 没有细分 SXM 或 PCIe。CUDA 实现用查询到的 SM 数作为 grid.x，每个 CTA 有 256 线程，各 warp 运行 50,000 轮，每轮 16 个交错步。独立 shared 核、混合核占用相同动态 shared 申请量，纯 SHFL/REDUX 核申请 0 B。启动前的 occupancy 查询给理论上界，报告速率使用各 CTA 热循环的最大周期。

| 每个交错步的操作 | 原报吞吐 | 实测周期 / 两个单跑时间之和 |
| --- | --- | --- |
| 单独 shared 读或写 | 各约 128 实传 B/clk/SM | |
| 单独 SHFL.BFLY.B32 | 1.00 warp-inst/clk/SM，折 128 useful B/clk/SM | |
| 1 个 shared read + 4 条 SHFL | 约 120 total useful B/clk/SM | 1.06 |
| 1 个 shared write + 4 条 SHFL | 约 122 total useful B/clk/SM | 1.05 |

满 warp 每步一条 `uint4` 读/写实际传 32×16=512 B，四条 full-warp SHFL 交换 4×32×4=512 个有用字节。混合吞吐以两者之和除以同一个最慢 CTA 时间。首版具名 H100 的 SHFL 配对与后版近似读数一致；板型和具体物理端口未采集。

<a id="quack-mixed-reduction"></a>

## 混合发射时归约是否完全占用 shared 的服务时间？

H100/SM90 的独立 `REDUX.SUM.S32` 约 0.50 warp-inst/clk/SM（持续发射间隔约 `1/0.50 = 2 cycles/warp-inst`）。成对循环显示它与无 bank conflict 的 shared 读基本重叠，与 shared 写存在部分干扰：按每 CTA 的 25.6 M 条归约与 3,276.8 MB shared 实传，r4 约需 51.2 M cyc，读或写各约 25.6 M cyc；以二者最大值作完全重叠预算，混合读+r4 的实测/预算约 1.0，混合写+r4 为 1.2–1.25。成对循环的竞争数据不能直接给出相依 warp 指令的延迟周期。

<a id="quack-service-compare"></a>

## 同一热循环该选哪种 B/clk/SM？

H100/SM90 上，独立无冲突 shared 读和写均报 128 B/clk/SM（实搬的 shared 字节）；`SHFL.BFLY.B32` 报 1.00 warp-inst/clk/SM，乘 32 lanes×4 B 得 128 useful B/clk/SM（寄存器间交换）；`REDUX.SUM.S32` 报 0.50 warp-inst/clk/SM。作为跨代区分，B300/SM103a 的 `CREDUX.MAX.F32` 另报 1.70–1.71 warp-inst/clk/SM，其 217–218 为 input B/clk/SM。

## 相关实验与规格

[H100 未注明板型时的 shared 容量与在途预算](../../../hardware/nvidia/E10004-h100-hardware-specifications.md) · [QuACK 的配对分子与动态 shared 条件](../b300/arithmetic/E20001-warp-reduction-latency-and-throughput.md#conditions) · [warp 归约、shuffle 与投票](../b300/arithmetic/E20001-warp-reduction-latency-and-throughput.md#credux-max-f32)
