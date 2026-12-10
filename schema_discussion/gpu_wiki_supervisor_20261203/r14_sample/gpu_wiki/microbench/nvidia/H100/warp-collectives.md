# H100 / SM90 · 共享内存与 warp shuffle

<a id="warp-mix"></a>

## 在同一个循环中交错 SMEM 和四条 SHFL

QuACK 首版把设备标为 **H100 / SM90**，256 threads、50,000 次迭代。满 warp 的 `uint4` shared 操作每 lane 16 B，共 512 实传 B。四条满 warp 的 32-bit SHFL 按每条 32 × 4 B，以 512 useful B 计。混合表把这两部分相加再除以最慢 CTA 的热循环时钟，因此其中只有一部分是 SMEM 流量。[首版设备和设置 L24–39][original] · [计时与单位实现 L451–485][code]

| 访问模式 | 实测 | 如何读分母 |
|---|---:|---|
| 独立 conflict-free SMEM read / write | 各约 128 B/clk/SM | 统计 shared 读或写的实传字节。[首版 L28–32][original] |
| 独立 `SHFL.BFLY.B32` | 约 1.00 warp-inst/clk/SM，折 128 useful B/clk/SM | 用 32 lanes × 4 B 把寄存器间传值折成 useful bytes。[作者逐卡表 L52–55][new] |
| 每步 1 个 SMEM read + 4 条 SHFL | 约 120 total useful B/clk/SM；observed/additive 约 1.06 | 混跑时间除以按两种单测吞吐预测的时间之和。[首版 L39–46][mix] |
| 每步 1 个 SMEM write + 4 条 SHFL | 约 122 total useful B/clk/SM；observed/additive 约 1.05 | 同一测试改读为写。[首版 L39–46][mix] |

在该指令配比下，两类操作共用的时间接近分别执行所需的时间之和。结果能帮助估算这一软件排程，具体争用哪个物理端口仍是作者解释。源报告未给 H100 的 PCIe/SXM 板型。B300 的成对记录测的是 FP32 最大归约配 shared load/store，分母定义相通，原卡、指令和数值各自保存。[B300 / SM103a 归约与 SMEM](../B300/warp-collectives.md#credux-max-f32) · [目录](../../../README.md)

[original]: https://github.com/Dao-AILab/quack/blob/0dbc1ac12ba3df8a951ba3adb0aa5dbd230e7f03/AI/gpu_pipe_microbench_notes.md#L24-L39
[mix]: https://github.com/Dao-AILab/quack/blob/0dbc1ac12ba3df8a951ba3adb0aa5dbd230e7f03/AI/gpu_pipe_microbench_notes.md#L39-L46
[new]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L48-L65
[code]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L451-L485
