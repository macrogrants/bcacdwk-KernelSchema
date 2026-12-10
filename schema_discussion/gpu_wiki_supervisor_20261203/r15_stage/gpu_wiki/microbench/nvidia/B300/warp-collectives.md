# B300 的 warp 归约与 shuffle

<a id="credux-max-f32"></a>

[查看此题的其他工况与出处](#details-credux-max-f32)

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

[查看此题的其他工况与出处](#details-grid)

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
ath() { bash "${ATHANOR_ROOT:?请设为获准的 athanor 工作树}/b300kb/tools/query.sh" "$@"; }
ath get i:redux.sync.max.f32/merged
ath get f:warp_reduction/M030
```

<a id="static-probe"></a>

### 用相同的 PTX 复核 CREDUX

保存下面的独立入口为 `probe.ptx`。取 ptxas / nvdisasm 13.1.115 对同一目标编译，`test` 的相对 PC 0x40 应为 `CREDUX.MAX.F32`。这是静态编译检查，吞吐与延迟仍各回本页实际计时窗。[PTX 编译版本](../../../programming/ptx/b300-blockscaled-mma.md#build-target)

```ptx
.version 9.1
.target sm_103a
.address_size 64
.visible .entry test(.param .u64 out_ptr,.param .u64 desc_b,.param .u64 desc_a,.param .u64 x64,.param .align 16 .b8 args[16]) {
 .reg .b8 u; .reg .b16 h0,h1; .reg .b32 r<10>; .reg .b64 a,b,c,d,t; .reg .b128 q; .reg .pred p;
 ld.param.u64 a,[out_ptr]; ld.param.u64 b,[desc_b]; ld.param.u64 c,[desc_a]; ld.param.u64 d,[x64];
 ld.param.v4.b32 {r1,r2,r3,r4},[args]; cvt.u16.u32 h1,r1; setp.ne.u32 p,r4,0;
 redux.sync.max.f32 r0,r1,0xffffffff;
 st.global.b32 [a], r0;
 ret;
}
```

```bash
ptxas -O3 -arch=sm_103a probe.ptx -o probe.cubin
nvdisasm probe.cubin > probe.sass
sha256sum probe.cubin
rg -n 'Function|\.text\.test|0040.*CREDUX' probe.sass
```

[quack]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L48-L56
[settings]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L40-L56
[paired]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L104-L118
[input]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L28-L35
[clock]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L451-L485
[ptx]: https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-redux-sync

## 按原拼法查指令

| 指令或特定变体 | 作者 SASS | 原返回的字段与单位 | 工况与回证 |
|---|---|---|---|
| <a id="atom-shared-cluster-add-u32"></a>`atom.shared::cluster.add.u32` | 作者未给 | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-cluster-dsmem.md#v-4e6f5833b976) |
| <a id="bar-arrive"></a>`bar.arrive` | 作者未给 | latency=29 cyc [cyc] | [原测窗口与静态条件](opcode-named-barrier.md#v-6429508de826) |
| <a id="bar-sync"></a>`bar.sync` | 作者未给 | latency=38 cyc [cyc] &#124; id-space=16 count [count] | [原测窗口与静态条件](opcode-named-barrier.md#v-6d134475a5ba) |
| <a id="bar-sync-subset"></a>`bar.sync-subset` | 作者未给 | speedup=58.9 x [x] | [原测窗口与静态条件](opcode-named-barrier.md#v-abe7d22399ca) |
| <a id="bar-warp-sync"></a>`bar.warp.sync` | 作者未给 | sass-cost=0 instr [instr] | [原测窗口与静态条件](opcode-named-barrier.md#v-c253bae9e675) |
| <a id="barrier-cluster-arrive-wait"></a>`barrier.cluster.arrive+wait` | 作者未给 | latency=356.46 cyc/barrier [cyc/barrier] | [原测窗口与静态条件](opcode-cluster-dsmem.md#v-11424611a5cf) |
| <a id="barrier-cluster-wait"></a>`barrier.cluster.wait` | 作者未给 | 判词 semantics=acquire-only [verdict] | [原测窗口与静态条件](opcode-cluster-dsmem.md#v-b997883ebc77) |
| <a id="barrier-red-popc-u32"></a>`barrier.red.popc.u32` | 作者未给 | 判词 semantics=pass [verdict] | [原测窗口与静态条件](opcode-named-barrier.md#v-e9f84194a53e) |
| <a id="elect-sync"></a>`elect.sync` | 作者未给 | latency=9 cyc [cyc] &#124; marginal-cost=1 cyc [cyc] &#124; 判词 semantics=lowest-active-lane [verdict] &#124; 判词 divergence=no-deadlock [verdict] | [原测窗口与静态条件](opcode-elect-sync.md#v-f2c889ae7b3d) · [elect sync的方法与判读](probe-methods-warp-collectives.md#v-48efe25a01df) |
| <a id="ld-shared-cluster"></a>`ld.shared::cluster` | 作者未给 | latency=199 cyc/load [cyc/load] &#124; bandwidth=10.6 B/cyc [B/cyc] | [原测窗口与静态条件](opcode-cluster-dsmem.md#v-dc096d750bf9) |
| <a id="mapa-shared-cluster"></a>`mapa.shared::cluster` | 作者未给 | latency=13 cyc/op [cyc/op] | [原测窗口与静态条件](opcode-cluster-dsmem.md#v-08661c290218) |
| <a id="vote-sync-ballot-b32"></a>`vote.sync.ballot.b32` | VOTE.ANY | latency=30 cyc [cyc] | [原测窗口与静态条件](opcode-warp-reduction.md#v-393515f40e3d) |


<a id="cluster-dsmem"></a>

### cluster dsmem


[cluster 间读写 的探针判断](opcode-cluster-dsmem.md#v-1b8cba468910) · [cluster 间读写的方法与判读](probe-methods-warp-collectives.md#v-161d70fcc9a6)


<a id="coexistence"></a>

### 如何读 coexistence


[coexistence 的参数与测量口径](parameters-coexistence.md#v-25a5981b9997)


<a id="collector-ws"></a>

### collector ws


[collector_ws.throughput_benefit](arithmetic-parameters.md#v-58348205103c)


<a id="details-credux-max-f32"></a>

### credux max f32 · [正文](#credux-max-f32)


<a id="reading-credux"></a>

QuACK 的 B300/SM103a 独立 CREDUX.MAX.F32 为 1.70–1.71 warp-inst/clk/SM。每条 32×4 B 的输入折算为 217–218 input B/clk/SM。ATH 的单 warp 依赖链报 31 cycles。0x40 的离线 CREDUX.MAX.F32 另属静态例。 QuACK 每 SM 1 CTA、256 线程、每轮 16 交错步、50,000 轮、clock64。缺同 cubin、匹配时钟、依赖图与动态回边，不能用吞吐倒数估计 ATH 依赖时延。

<a id="result-redux"></a>

H1 1.70–1.71 warp-inst/clk/SM，等价 217–218 input B/clk/SM；H2 31 cyc。前期资料 同对象 PC 0x40，只给静态编码 同 CREDUX.MAX.F32，独立链或单 warp 真依赖分别测。H1 1 CTA/SM、256 threads、50000 iters、16 交错、最慢 CTA clock64；H2 1 warp/1 CTA 取多次最小 clock64。上游 QuACK 同两个 blob 属 H1 主行；同一 cubin 不同链的两组原样本、动态回边仍缺

[同变体语义与不同测窗](../../../programming/ptx/operand-and-synchronization-contracts.md#operands)


**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-fc8966a2b6a5"></a>CREDUX.MAX.F32 | 1.70–1.71 warp-inst/clk/SM | B300 / SM103a · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L56](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L56) |
| <a id="v-737ffdd05b60"></a>CREDUX.MAX.F32 | 217–218 input B/clk/SM | B300 / SM103a · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L56](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L56) |
| <a id="v-3cbf88409527"></a>paired isolated CREDUX.MAX.F32 r4 | ~1.71 warp-inst/clk/SM | B300 / SM103a · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L110](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L110) |
| <a id="v-54db9ccba22a"></a>SMEM read + CREDUX.MAX.F32 r4, observed/perfect-overlap | ~1.03 ratio | B300 / SM103a · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L117](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L117) |
| <a id="v-a06b29568a19"></a>SMEM read + CREDUX.MAX.F32 r4, observed/additive | ~0.65 ratio | B300 / SM103a · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L117](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L117) |
| <a id="v-b038a8b346ff"></a>SMEM write + CREDUX.MAX.F32 r4, observed/perfect-overlap | ~1.00 ratio | B300 / SM103a · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L118](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L118) |
| <a id="v-a4ac931e5fcc"></a>SMEM write + CREDUX.MAX.F32 r4, observed/additive | ~0.66 ratio | B300 / SM103a · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L118](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L118) |


[warp reduction 的探针判断](opcode-warp-reduction.md#v-9844e6065feb)


<a id="dependency-shape"></a>

### dependency shape


[dependency_shape：已返回的原曲线能回答什么？](parameters-dependency-shape.md#v-08ee65be1041)


<a id="estimate2"></a>

### 如何读 estimate2


[estimate2 的参数与测量口径](arithmetic-parameters.md#v-0f36de46c59d)


<a id="facts"></a>

### 如何读 facts


[facts 的参数与测量口径](arithmetic-parameters.md#v-4409543cbd96)


<a id="fp32-throughput"></a>

### fp32 throughput


[fp32_throughput 的参数与测量口径](arithmetic-parameters.md#v-340fdb335487)


<a id="details-grid"></a>

### grid · [正文](#grid)


[网格屏障的计时对照](probe-grid-sched-raw.md#v-00b923ba49a8) · [波次、尾部与跨 CTA 同步](probe-grid-sched.md#missing-066d3bb4260a)


<a id="issue-ffma-ilp1-p4"></a>

### issue ffma ilp1 p4


[warp 调度与发射](probe-sched-issue.md#v-211a6cc2fefc)


<a id="issue-ffma-ilp32"></a>

### issue ffma ilp32


[warp 调度与发射](probe-sched-issue.md#v-15858fac92e9)


<a id="issue-imad-ilp32"></a>

### issue imad ilp32


[warp 调度与发射](probe-sched-issue.md#v-a60a367c1cec)


<a id="issue-ld-shared-v4"></a>

### issue ld shared v4


[warp 调度与发射](probe-sched-issue.md#v-ad4391a9d771)


<a id="issue-mufu-chain-p4"></a>

### issue mufu chain p4


[warp 调度与发射](probe-sched-issue.md#v-cd51976491e9)


<a id="issue-none-baseline"></a>

### issue none baseline


[warp 调度与发射](probe-sched-issue.md#missing-1901f0f0761a)


<a id="details-match-sync-any-b32"></a>

### match sync any b32 · [正文](#match-sync-any-b32)


[match.sync.any.b32 · MATCH.ANY](opcode-warp-reduction.md#v-0450a3296fb0)


<a id="mma-accumulate-vs-overwrite"></a>

### mma accumulate vs overwrite


[mma_accumulate_vs_overwrite.cost_difference](arithmetic-parameters.md#v-24b95c254204)


<a id="mma-handshake"></a>

### mma handshake


[mma_handshake 的参数与测量口径](parameters-mma-handshake.md#v-0d25b5132786)


<a id="mma-sync-path"></a>

### mma sync path


[mma_sync_path 的参数与测量口径](scheduling-parameters.md#v-b0d82ebdf99c)


<a id="mma-tmem-write-port"></a>

### mma tmem write port


[mma_tmem_write_port.contends_with_tcgen05_st](memory-parameters.md#v-a1fc5cc8b314)


<a id="named-barrier"></a>

### named barrier


[named barrier 的探针判断](opcode-named-barrier.md#v-5734f505e224) · [named barrier的方法与判读](probe-methods-warp-collectives.md#v-082e3349c138)


<a id="predication-divergence"></a>

### predication divergence


[predication_divergence：已返回的原曲线能回答什么？](arithmetic-parameters.md#v-30155ce4c406)


<a id="details-redux-sync-add-f32"></a>

### redux sync add f32 · [正文](#redux-sync-add-f32)


[redux.sync.add.f32 · none](opcode-warp-reduction.md#v-df3b59d92d59)


<a id="details-redux-sync-add-u32"></a>

### redux sync add u32 · [正文](#redux-sync-add-u32)


[redux.sync.add.u32 · REDUX.SUM](opcode-warp-reduction.md#v-8167b00fbe3a)


<a id="scheduler-placement"></a>

### scheduler placement


[per_scheduler_placement 的参数与测量口径](parameters-per-scheduler-placement.md#v-5bdc0c43593e)


<a id="details-shfl-sync-bfly-b32"></a>

### shfl sync bfly b32 · [正文](#shfl-sync-bfly-b32)


[shfl.sync.bfly.b32 · SHFL.BFLY](opcode-warp-reduction.md#v-3b24e442621a)


<a id="synchronization"></a>

### 同步与参与条件



**ATH 原授权实例与模型**

适用范围：ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="ath-021fce994355"></a>gpu.cluster_cga.dsmem_network.scope | text_chars=65 | `get q:l2/gpu.cluster_cga.dsmem_network.scope` |
| <a id="ath-9d505cffa96a"></a>gpu.cluster_cga.role | text_chars=104 | `get q:l2/gpu.cluster_cga.role` |
| <a id="ath-b028dc5a79b0"></a>gpu.cluster_launch_control.role | text_chars=89 | `get q:l2/gpu.cluster_launch_control.role` |


[facts 的参数与测量口径](arithmetic-parameters.md#v-05f2fc52c287) · [grid_sched 的参数与测量口径](parameters-grid-sched.md#v-194c7372d4d6) · [sched_remaining 的参数与测量口径](parameters-sched-remaining.md#v-1a3d1c24e0f0) · [sync的方法与判读](probe-methods-warp-collectives.md#v-97d528a6041f) · [fence_cost 的参数与测量口径](scheduling-parameters.md#v-41bba85a9825)


<a id="warp-reduction"></a>

### warp reduction


[warp reduction 的探针判断](opcode-warp-reduction.md#v-2dd9b5126e06) · [warp reduction的方法与判读](probe-methods-warp-collectives.md#v-03e69d8ad2e5)
