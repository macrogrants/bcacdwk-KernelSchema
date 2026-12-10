# B300 的 warp 归约与 shuffle

<a id="credux-max-f32"></a>

## 一个 warp 的浮点最大值需要多久？

后续步骤若依赖这个最大值，先看 ATH 上一个 warp 的依赖链，`redux.sync.max.f32` 为 **31 cyc**。若多条独立归约可交错，QuACK 的 B300 / SM103a 程序在每 SM 每时钟完成 **1.70–1.71 条 warp 指令**。两组来自不同运行，回答的分别是等待结果和持续发射的问题。ATH 选读供原授权受众，QuACK 的独立测法可从公开项目回查。[QuACK 原结果 L48–56][quack] · [ATH 回查方法](#lookup) · [通用指令表](instructions.md#timing-windows) · [卡页](../../../hardware/nvidia/B300_hardware_datasheet.md#execution-limits)

| 记录 | 原机、形态和测量边界 | 原值及可复查位置 |
|---|---|---|
| 浮点最大值，独立吞吐 | QuACK B300 / SM103a，1 CTA/SM、256 threads，50,000 次循环，每轮 16 个交错步。独立 r4 配置每步 4 次归约，8 条寄存器链轮用，`clock64` 围住热循环，按最慢 CTA 的周期归一 | **1.70–1.71 warp-inst/clk/SM**。设备、独立峰、成对的单测在 [L40–56][settings]、[L104–118][paired]，最慢 CTA 分母在[计时实现 L451–485][clock]。 |
| 同一吞吐的输入量 | 每条 full-warp FP32 归约含 32 × 4 B = 128 input B。把指令数换成处理过的输入数 | **217–218 input B/clk/SM**，沿用作者近似值与舍入。操作数来自寄存器，这一列不能给出 shared 或 DRAM 实传字节。[输入单位 L28–35][input] · [原表 L56][quack] |
| 浮点最大值，依赖等待 | ATH 的独立实机探针，设备原报 NVIDIA B300，1 CTA × 32 threads，上一条输出形成下一条输入，`clock64`，多次取最小 | **31 cyc**。原变体 `get i:redux.sync.max.f32/merged`；方法和同 warp 对照 `get f:warp_reduction/M030`。[查询](#lookup) |
| 静态编码 | 独立示例 `test`，PTX 9.1、ptxas 13.1.115、目标 `sm_103a`，full mask `0xffffffff` | cubin SHA-256 `f911fc6cbbb8e6e08a82f2cd2202781859123bf0839c32b6646bf255c48d13be`，相对 PC `0x40 CREDUX.MAX.F32 UR6, R0`。历史两个计时程序与该对象尚无同二进制证明。[对象复核](#static-probe) |

<a id="warp-variants"></a>

### 在同一依赖链协议下换变体

下列测时行都来自 ATH 上的单 warp、1×32、`clock64` 依赖链，多次取最小。M030 是同一批对照，`i:` 键按原拼法定位，不能把同批对照算作更多独立样本。

| PTX 或实现 | SASS / 工作量 | 原结果 | 授权键或原件 |
|---|---|---:|---|
| <a id="redux-sync-add-u32"></a>`redux.sync.add.u32` | `REDUX.SUM`，一次全 warp 整数和 | 71 cyc | `get i:redux.sync.add.u32/merged`、`get f:warp_reduction/M031` |
| <a id="shfl-sync-bfly-b32"></a>`shfl.sync.bfly.b32` | `SHFL.BFLY`，一个蝶形步骤 | 53 cyc | `get i:shfl.sync.bfly.b32/merged`、`get f:warp_reduction/M030` |
| 五级 shuffle 加法树 | 原整数和对照共 10 条指令 | 161 cyc/整树 | `get f:warp_reduction/M031` |
| <a id="match-sync-any-b32"></a>`match.sync.any.b32` | `MATCH.ANY` | 94 cyc | `get i:match.sync.any.b32/merged`、`get f:warp_reduction/M030` |
| <a id="redux-sync-add-f32"></a>`redux.sync.add.f32` | 对给定 FP32 操作数，ptxas 13.1.115 在 `sm_103`、`sm_103f`、`sm_103a` 均拒绝 | 无可执行计时 | `get f:warp_reduction/M006`；独立对象的源文件与日志目录为下文 `sm_103{,f,a}/redux_sync_add_f32`。[PTX 9.1 支持类型][ptx] |

QuACK 另在 B300 上配对运行 conflict-free shared load/store 与同一 CREDUX r4。实际时间除以“完全重叠预测时间（两个单测所需周期取大）”，read 为约 **1.03**、write 约 **1.00**；若分母改为两段时间相加，则分别为 **0.65、0.66**。这一现象依赖归约种类、访问地址及交错比例。对于 SMEM + 四条 **SHFL**，原作者另有一组具名 H100 的结果。[B300 混跑表][paired] · [H100 / SM90 原测](../H100/warp-collectives.md#warp-mix)

<a id="grid"></a>

### 网格尾部：最后一波只有一个 CTA 时多久结束？

ATH 的普通多波次网格（`plain_multi_wave`）没有跨 CTA 同步，每 CTA 128 threads、动态共享内存 232,448 B，限制为 1 CTA/SM，全卡 148 个槽。取 `work_iters_ffma=20000`。下表分别列整个 kernel 的 `m_wall_us_med`、单 CTA 的最长用时与原探针的利用率。四个长尾格是 GPU5 各 5 次。185 CTA 的均匀格能读到这三个结果及形状，其正式返回保留了完整 claim，附带源段在 argv 尾截取，未给出该行的 GPU 序号与重复数。

| CTA 数量 | 负载分布 | 整核 wall 中位（µs） | 最长 CTA（µs） | 利用率（原比例） | 授权原键 |
|---|---|---:|---:|---:|---|
| <a id="grid-b7a08ff1"></a>148 | 单个长尾，其余 CTA 早退 | 695.456 | 689.504 | 0.0076 | `get c:grid_sched/b7a08ff1` |
| <a id="grid-7e54a4a2"></a>149 | 单个长尾，其余 CTA 早退 | 695.936 | 689.536 | 0.0076 | `get c:grid_sched/7e54a4a2` |
| <a id="grid-e8d862d0"></a>185 | 均匀 | 144.96 | 69.696 | 0.6243 | `get c:grid_sched/e8d862d0` |
| <a id="grid-dcf26af8"></a>296 | 单个长尾，其余 CTA 早退 | 695.712 | 689.536 | 0.0083 | `get c:grid_sched/dcf26af8` |
| <a id="grid-d4b8056b"></a>592 | 单个长尾，其余 CTA 早退 | 695.84 | 689.536 | 0.0094 | `get c:grid_sched/d4b8056b` |

148→149 跨过一波的容量，单长尾组的 wall 中位仍约 696 µs，最长 CTA 已用去约 690 µs。185 个均匀 CTA 的第二波有 37 个 CTA，wall 中位为 144.96 µs。估 tail 时应先知道 CTA 的工作量分布，两种负载的波数本身不足以预测时间。

<a id="lookup"></a>

### 附表 · 授权探针原行

ATH 检出 `4b36474c3b9525e96d13427d5a241792c306bb60`。定义一次 `ath`，用表中的完整动作和键取原行。查看 `measured_via`，以及 `claim` 或 `source_text` 给出的输入与单位。

```bash
ath() { bash "$HOME/athanor/b300kb/tools/query.sh" "$@"; }
ath get i:redux.sync.max.f32/merged
ath get f:warp_reduction/M030
```

<a id="static-probe"></a>

### 附表 · 在原归档复核静态对象

原归档 `h3/local/r8-sm103` 中同目录保留 `probe.ptx`、`probe.cubin`、`probe.sass` 和 `assemble.log`。如下可直接核绑定的函数和位址，再按需要对照另两个目标。确切工具版与编码的关系见[PTX 编译页](../../../programming/ptx/b300-blockscaled-mma.md#build-target)。

```bash
probe_root="$HOME/gpu_wiki_collect_20261203/h3/local/r8-sm103"
sha256sum "$probe_root/sm_103a/redux_sync_max_f32/probe.cubin"
rg -n 'Function|\.text\.test|0040.*CREDUX' "$probe_root/sm_103a/redux_sync_max_f32/probe.sass"
```

[quack]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L48-L56
[settings]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L40-L56
[paired]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L104-L118
[input]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L28-L35
[clock]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L451-L485
[ptx]: https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-redux-sync
