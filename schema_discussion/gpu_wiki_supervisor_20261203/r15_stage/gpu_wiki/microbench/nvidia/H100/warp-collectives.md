# H100 / SM90 · 共享内存与 warp shuffle

<a id="warp-mix"></a>

[查看此题的其他工况与出处](#details-warp-mix)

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


<a id="details-warp-mix"></a>

### warp mix · [正文](#warp-mix)


<a id="reading-quack-h100"></a>

QuACK 首版唯一具名的 H100 / SM90 实验在 L35 说明混合组的复现，紧随的 SHFL 小节列出原数。读组约 120 B/clk/SM、观察时长除两个独立执行时长之和约 1.06。写组约 122、1.05。字节合计把实际 SMEM 传送与 SHFL 的 useful bytes 按作者计法相加。 首版 L24、35、37、42–43。b2330 与锁版 0735c7 的 L64–65 逐字一致。未给 H100 PCIe/SXM，仍保留 H100 层级。


<details>
<summary>固定实验或项目说明（10 组）</summary>

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-29a656e2f017"></a>SHFL.BFLY.B32 | 1.00 warp-inst/clk/SM | H100 / SM90 · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L54](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L54) |
| <a id="v-69b9caf79190"></a>SHFL.BFLY.B32 | 128 useful B/clk/SM | H100 / SM90 · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L54](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L54) |
| <a id="v-2a34e8984910"></a>REDUX.SUM.S32 | 0.50 warp-inst/clk/SM | H100 / SM90 · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L55](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L55) |
| <a id="v-6b24565ffb7c"></a>SMEM read + 4 shuffle | ~120 total useful B/clk/SM | H100 / SM90（首版具名，板型未细分） · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。小节未明示此次混跑卡型。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；待核·卡型 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L64](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L64) |
| <a id="v-ef6101b0ff0a"></a>SMEM read + 4 shuffle, observed/additive | ~1.06 ratio | H100 / SM90（首版具名，板型未细分） · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。小节未明示此次混跑卡型。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；待核·卡型 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L64](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L64) |
| <a id="v-399e14db2bd9"></a>SMEM write + 4 shuffle | ~122 total useful B/clk/SM | H100 / SM90（首版具名，板型未细分） · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。小节未明示此次混跑卡型。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；待核·卡型 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L65](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L65) |
| <a id="v-3c87bfccedb1"></a>SMEM write + 4 shuffle, observed/additive | ~1.05 ratio | H100 / SM90（首版具名，板型未细分） · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。小节未明示此次混跑卡型。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；待核·卡型 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L65](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L65) |
| <a id="v-68157d436c37"></a>REDUX.SUM.S32 reciprocal throughput | ~2 clocks/warp inst | H100 / SM90 · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；合并到同表 L55 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L93](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L93) |
| <a id="v-3073f07758e0"></a>SMEM read + REDUX r4, observed/perfect-overlap | ~1.0 ratio | H100 / SM90 · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L100](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L100) |
| <a id="v-ef222be1643e"></a>SMEM write + REDUX r4, observed/perfect-overlap | ~1.2–1.25 ratio | H100 / SM90 · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L101](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L101) |

</details>
