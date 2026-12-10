# B300 指令实测 · 从结果依赖到批量发射

<a id="timing-windows"></a>

[查看此题的其他工况与出处](#details-timing-windows)

## 估一段热点指令要用哪个数？

同一个 warp 的下一次 MMA 若读取上一次写的累加器，ATH 的 m16n8k16 F16 探针给 **39.9 cyc/op**。把工作拆成八份独立累加后，均摊降到 **9.6 cyc/op**。估串行工作时读前一列，估流水循环还应核对独立累加器数量和循环末等待。下面各行都给可直接回查的键。板卡标识以各探针所报 B300 为限，运行 cubin 或后端版本未随所有行返回。[warp 归约](warp-collectives.md#credux-max-f32) · [访存依赖](memory.md#pointer-chase) · [GPU 资源](../../../hardware/nvidia/B300_hardware_datasheet.md#execution-limits) · [目录](../../../README.md)

以下 ATH 读数适用于原授权环境与固定检出 `4b36474c3b9525e96d13427d5a241792c306bb60`。先定义一次命令，然后把表尾的 `get` 和键接在 `ath` 之后。例如：

```bash
ath() { bash "${ATHANOR_ROOT:?请设为获准的 athanor 工作树}/b300kb/tools/query.sh" "$@"; }
ath get f:mma_sync_ldmatrix/M029
```

| PTX 变体 / 探针记录的 SASS | 被计量的工作 | 实测（原单位） | 方法、条件和 ATH 原键 |
|---|---|---:|---|
| <a id="fma-rn-f32"></a>`fma.rn.f32` / `FFMA` | 后一条用前一条结果 | 4.06 cyc/op | `clock64`，完全展开的依赖链。读 `get f:activation_math/M018`，拼法查 `get i:fma.rn.f32/merged`。 |
| <a id="ex2-approx-f32"></a>`ex2.approx.f32` / `MUFU.EX2` | 同一依赖链 / XU 饱和时每 SM 的线程操作 | 14.0 cyc/op / 32 thread-op/cyc/SM | 两个独立窗口。前者用 `clock64`，后者用 NCU 的 `sm__inst_executed_pipe_xu`，1 warp-inst/cyc/SM × 32 lanes。读 `get f:activation_math/M019`、`get f:activation_math/M027`。 |
| <a id="rcp-approx-f32"></a>`rcp.approx.f32` / `MUFU.RCP` | 交替 RCP、FFMA，扣去 FFMA | 约 20.04 cyc/op | `clock64` 差分估计。交替是为避免往复取倒数被折叠。读 `get f:activation_math/M023`。 |
| <a id="fma-rn-bf16x2"></a>`fma.rn.bf16x2` / `HFMA2` | 每线程一次指令处理两个 BF16 元素 | 2.00 warp-inst/cyc/SM；128 bf16-elem/cyc/SM | 原作者 NCU pipe metric。按 2.00 × 32 lanes × 2 元素折算；元素数与 FLOP 数的口径不同。读 `get f:activation_math/M026`。 |
| <a id="mma-sync-m16n8k16-f16"></a>`mma.sync`，m16n8k16 F16 / `HMMA.16816.F32` | 同一累加器的依赖链 | 39.9 cyc/op | `clock64`，warp MMA。原拼法/SASS 查 `get i:mma.sync.m16n8k16.f16/merged`，方法查 `get f:mma_sync_ldmatrix/M029`。 |
| 同一 m16n8k16 F16 | 八个独立累加器 | 9.6 cyc/op | `clock64`，流水八发的均摊值。同一条 `get f:mma_sync_ldmatrix/M029` 中有这个对照。 |
| <a id="fence-sc-cta"></a>`fence.sc.cta` | CTA scope，单 warp、无竞争 | 8 clk | `clock64` 对重复发出的 fence 拟合斜率。原探针同时测 `fence.proxy.async.global` 4 clk 与 `fence.acq_rel.gpu` 265 clk，各自的地址空间、作用域和排序语义不同。读 `get f:fence/M035`、`get i:fence.sc.cta/merged`。 |

选择 dtype 时也应核对原代码走到了哪条路径。例 89 的 group 1/2 与 BLOCK16 等形态可在同一静态模块逐函数检查；不同函数命中的 opcode 不给历史 launch 增加动态计数。[CuTe C++ 例 89](../../../programming/cute-cpp/b300-blockscaled-gemm-layout.md#example-89) · [同对象的 PC](../../../programming/sass/b300-blockscaled-mma.md#same-cubin)

<a id="units-ffma"></a>

[查看此题的其他工况与出处](#details-units-ffma)

### FFMA 的活动 warp、独立累加器和共跑

原机为 ATH 的 GPU1。各行都用满 32 lane，计热循环，表中的 op/cyc/SM 采用原探针的操作计数。block 启动了多少线程和实际有多少 warp 做 FFMA 需分开读。

| 调度条件 | FFMA 一侧的实测 | 源行 |
|---|---|---|
| <a id="ffma-9616cb27"></a>32 threads，warp 0 在 scheduler 0 上单跑，mask `0x1`；16 个独立累加器，6,144 轮 | 15.996 op/cyc/SM；2.0005 cyc/unit/warp；原 SASS 回边含 16 条 FFMA | `get c:compute_units_ext/9616cb27` |
| <a id="ffma-8c5f18bd"></a>160 threads，warp 0、4 都在 scheduler 0，mask `0x11`；8 个独立累加器，12,288 轮 | 17.064 op/cyc/SM；3.7505 cyc/unit/warp。相对上一行还同时改变了累加器数 | `get c:compute_units_ext/8c5f18bd` |
| <a id="ffma-88cc8ec2"></a>128 threads，8 个累加器；FFMA 在 warp 0，与另外三个 scheduler 上的 IMAD 共跑（mask A/B 为 `0x1/0xe`） | FFMA 单跑及共跑均为 2.8755 cyc/unit、11.129 op/cyc/SM；共跑 IMAD 一侧为 29.534 op/cyc/SM | `get c:compute_units_ext/88cc8ec2` |

<a id="units-hfma2"></a>

[查看此题的其他工况与出处](#details-units-hfma2)

### HFMA2 中的一个 op 含几个元素？

这里是 GPU1 的 FP16×2 数据。一个线程操作可以处理两个元素；与 FFMA 共跑时，要从对应 warp 子集的计时窗取数。

| 实际工作与原 phase | 原计数与分母 | 源行 |
|---|---|---|
| <a id="hfma2-38bcb409"></a>`chain`，32 threads、1 个满 warp，8 条独立链、每链长度 1，12,288 轮 | 7.757 op/cyc/SM，15.514 elem/cyc/SM；4.1254 cyc/unit/warp | `get c:compute_units_ext/38bcb409` |
| <a id="hfma2-f6ec7879"></a>`sched`，相同 block、mask `0x1`、8 个独立累加器，warp 0 放在 scheduler 0，12,288 轮 | 同样为 7.757 op/cyc/SM、15.514 elem/cyc/SM。两个 phase 各有原行，同值只展示各自实验目的，独立采样身份未证 | `get c:compute_units_ext/f6ec7879` |
| <a id="hfma2-1696571b"></a>`coex`，512 threads，HFMA2 的 warp 4/8/12 都在 scheduler 0、mask `0x1110`，与 FFMA 的 warp 0 共跑；两侧各 8 累加器 | HFMA2 单跑 8.6274、共跑 12.3764 cyc/unit，后者约为前者 1.435 倍；共跑 7.757 op/cyc/SM，此格未报 elem/cyc/SM | `get c:compute_units_ext/1696571b` |

<a id="mma-issue"></a>

[查看此题的其他工况与出处](#details-mma-issue)

一次 commit/wait 包含发起和等待；连续发射并在最后等待时，可用总周期除以 MMA 条数估算热发射节奏。

<a id="tcgen05"></a>

## TCGEN05 的首发、逐次等待与末尾一次等待

| 指令与操作数 | 发起和计时边界 | 原结果与定位 |
|---|---|---|
| ATH `tcgen05.mma`，BF16，M128N128K16，累加同一 D | 每发 commit + wait，`clock64`。冷态第一发；NMMA=256 的热态均摊 | **733 cyc**；**334.6 cyc**。读 `get f:tcgen05_mma/M123`。 |
| 同形状，连续 256 发 | 批量热循环，只在末尾等一次，整段周期除以 256 | **约 65.5 cyc/mma**。作者每发按 2×128×128×16 = 524,288 FLOP。读 `get f:tcgen05_mma/M124`。 |
| ATH `.kind::f8f6f4`，单 CTA、M128N128K32 | GPU5，1,500 次。扫 burst 长度 R=1…4，比较相邻两个整窗的周期差 | 每新增一发 **45.53、46.51、45.50 cyc**；源格所报斜率 **45.51 cyc**。读 `get c:mma_shape_ext/35988d47` 的 `m_slope_points`、`m_slope_cyc`，形状与协议的独立旁证 `get q:arch/issue_cost.mma.default.issue_occupancy_cyc` 自报同形状 fresh-write、计时区内不等，GPU3/4、标量 45.8 cyc。 |
| Moral B300 SXM6 AC，BF16 M128N256K16（单 SM）/ M256N256K16（两 SM 一个组） | 每轮 depth=256、commit/wait，1,000 轮。以发起 SM 计时，双 SM 组还包含 cluster 同步。三批各 30 个样本，取每组周期/UMMA 的中位再平均 | **129.484203 / 130.547387 cyc/组内一条 UMMA**。发布包 `runs/study-20261021T202311Z/campaign-{1,2,3}/raw/umma_throughput.csv`：筛各 method、n=256、depth=256，查 `cycles_per_umma`。见[原始样本包][moral] · [计时实现][ummacode]。 |

Moral 在同一研究中还让单/双 SM work unit 铺满 148 SM，以 CUDA event 计全核 TFLOP/s。该结果对应真实负载，且已有独立 NCU 报告可以定位到一个 kernel。二者各有时间窗。[卡页的 BF16 实测](../../../hardware/nvidia/B300_hardware_datasheet.md#tensor-core) · [公开拷贝报告的复核法](../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window)

<a id="umma-group-metrics"></a>

### 两个 SM 协作时怎样读时钟和每 SM 的工作量？

Moral 的 BF16 形状对照中，`umma_2sm` 的一发由两个 SM 完成，发起 SM 记录循环周期 C 和墙钟纳秒 T。若组内共有 W FLOP，发起 SM 的有效时钟为 **1000 C/T MHz**，每 SM 每周期工作量为 **W/(2C) FLOP/cycle/SM**，每 SM 的热循环吞吐为 **W/(2000 T) TFLOP/s/SM**。单 SM 组把两个算力公式的资源分母改为 1。CUDA event 的全 kernel 窗口另列在卡页。[计时定义](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md#timing-and-effective-clock)

取双 SM、BF16 M256N128K16、depth=16、1,000 轮。发布包 `campaign-2/raw/umma_throughput.csv` 第 344 行是 sample_index=12，C=1,760,133 cycles，T=916,720 ns，W=16,777,216,000 FLOP。由这一行得 **1,920.033380 MHz**、9,531.788791 FLOP/cycle/group、18.301353 TFLOP/s/group。要给这组实验下结论，作者先按 method、N、depth 在三批中各取 30 个样本的中位，再平均三个中位。`analysis/umma_throughput.csv` 第 13 行的三项是 **1,919.988699 MHz**（发起 SM）、**4,765.894396 FLOP/cycle/SM**、**9.150463 TFLOP/s/SM**。频率的资源分母为 1，后两项的资源分母为 2。组均值分别由本列原样本得到，直接把两个均值相乘不能复算第三列。[作者的分组与归一代码 L293–316](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/analysis/analyze.py#L293-L316) · [发布包][moral]

<details>
<summary>24 个 BF16 配置的同组循环量</summary>

每行 3×30 个样本。C/T 一栏并排给 cycles、ns 两个统计值；cycle 和秒的吞吐栏依次给整个组／每个活跃 SM。末尾均摊的 cycles/UMMA=循环周期÷(1,000×depth)。全表取各列原样本中位再平均；作者发表了发起 SM 时钟、组和单 SM 的每周期工作量、单 SM 每秒吞吐，其余列为本页用原样本复算。表内显示精度用于比较，精确源值按上述 CSV 和列名回查。

| method | N / depth | C（cycles） / T（ns） | cycles/UMMA | 发起 SM（MHz） | FLOP/cycle（组 / SM） | TFLOP/s（组 / SM） |
|---|---:|---:|---:|---:|---:|---:|
| <a id="umma-1sm-64-4"></a>umma_1sm | 64 / 4 | 444,062.0 / 231,144.0 | 111.016 | 1,921.149 | 2,361.328 / 2,361.328 | 4.536 / 4.536 |
| <a id="umma-2sm-64-4"></a>umma_2sm | 64 / 4 | 932,134.0 / 485,418.7 | 233.034 | 1,920.268 | 2,249.840 / 1,124.920 | 4.320 / 2.160 |
| <a id="umma-1sm-64-16"></a>umma_1sm | 64 / 16 | 1,127,071.0 / 586,898.7 | 70.442 | 1,920.384 | 3,721.420 / 3,721.420 | 7.147 / 7.147 |
| <a id="umma-2sm-64-16"></a>umma_2sm | 64 / 16 | 1,460,134.0 / 760,437.3 | 91.258 | 1,920.124 | 5,745.095 / 2,872.547 | 11.031 / 5.516 |
| <a id="umma-1sm-64-64"></a>umma_1sm | 64 / 64 | 3,406,048.0 / 1,773,909.3 | 53.219 | 1,920.080 | 4,925.713 / 4,925.713 | 9.458 / 9.458 |
| <a id="umma-2sm-64-64"></a>umma_2sm | 64 / 64 | 3,584,122.0 / 1,866,752.0 | 56.002 | 1,919.978 | 9,361.967 / 4,680.984 | 17.975 / 8.987 |
| <a id="umma-1sm-64-256"></a>umma_1sm | 64 / 256 | 12,622,048.0 / 6,574,090.7 | 49.305 | 1,919.969 | 5,316.797 / 5,316.797 | 10.208 / 10.208 |
| <a id="umma-2sm-64-256"></a>umma_2sm | 64 / 256 | 12,032,122.0 / 6,267,045.3 | 47.000 | 1,919.903 | 11,154.951 / 5,577.475 | 21.416 / 10.708 |
| <a id="umma-1sm-128-4"></a>umma_1sm | 128 / 4 | 601,083.0 / 312,960.0 | 150.271 | 1,920.638 | 3,488.956 / 3,488.956 | 6.701 / 6.701 |
| <a id="umma-2sm-128-4"></a>umma_2sm | 128 / 4 | 987,143.0 / 514,112.0 | 246.786 | 1,920.093 | 4,248.933 / 2,124.466 | 8.158 / 4.079 |
| <a id="umma-1sm-128-16"></a>umma_1sm | 128 / 16 | 1,261,085.0 / 656,736.0 | 78.818 | 1,920.231 | 6,651.897 / 6,651.897 | 12.773 / 12.773 |
| <a id="umma-2sm-128-16"></a>umma_2sm | 128 / 16 | 1,760,133.0 / 916,741.3 | 110.008 | 1,919.989 | 9,531.789 / 4,765.894 | 18.301 / 9.150 |
| <a id="umma-1sm-128-64"></a>umma_1sm | 128 / 64 | 4,369,048.0 / 2,275,520.0 | 68.266 | 1,920.022 | 7,680.033 / 7,680.033 | 14.746 / 14.746 |
| <a id="umma-2sm-128-64"></a>umma_2sm | 128 / 64 | 4,837,123.0 / 2,519,525.3 | 75.580 | 1,919.855 | 13,873.715 / 6,936.857 | 26.636 / 13.318 |
| <a id="umma-1sm-128-256"></a>umma_1sm | 128 / 256 | 16,657,048.0 / 8,675,896.0 | 65.067 | 1,919.923 | 8,057.714 / 8,057.714 | 15.470 / 15.470 |
| <a id="umma-2sm-128-256"></a>umma_2sm | 128 / 256 | 17,125,123.0 / 8,919,978.7 | 66.895 | 1,919.861 | 15,674.951 / 7,837.475 | 30.094 / 15.047 |
| <a id="umma-1sm-256-4"></a>umma_1sm | 256 / 4 | 749,085.0 / 390,058.7 | 187.271 | 1,920.442 | 5,599.236 / 5,599.236 | 10.753 / 10.753 |
| <a id="umma-2sm-256-4"></a>umma_2sm | 256 / 4 | 1,233,134.0 / 642,234.7 | 308.284 | 1,920.068 | 6,802.674 / 3,401.337 | 13.062 / 6.531 |
| <a id="umma-1sm-256-16"></a>umma_1sm | 256 / 16 | 2,393,936.0 / 1,246,794.7 | 149.621 | 1,920.072 | 7,008.214 / 7,008.214 | 13.456 / 13.456 |
| <a id="umma-2sm-256-16"></a>umma_2sm | 256 / 16 | 2,784,154.0 / 1,450,133.3 | 174.010 | 1,919.930 | 12,051.931 / 6,025.966 | 23.139 / 11.569 |
| <a id="umma-1sm-256-64"></a>umma_1sm | 256 / 64 | 8,571,902.0 / 4,464,736.0 | 133.936 | 1,919.912 | 7,828.935 / 7,828.935 | 15.031 / 15.031 |
| <a id="umma-2sm-256-64"></a>umma_2sm | 256 / 64 | 8,940,150.0 / 4,656,853.3 | 139.690 | 1,919.783 | 15,012.917 / 7,506.458 | 28.822 / 14.411 |
| <a id="umma-1sm-256-256"></a>umma_1sm | 256 / 256 | 33,147,956.0 / 17,265,770.7 | 129.484 | 1,919.865 | 8,098.100 / 8,098.100 | 15.547 / 15.547 |
| <a id="umma-2sm-256-256"></a>umma_2sm | 256 / 256 | 33,420,131.0 / 17,408,784.0 | 130.547 | 1,919.728 | 16,064.297 / 8,032.149 | 30.839 / 15.420 |

</details>

<a id="dfma-launch-gate"></a>

[查看此题的其他工况与出处](#details-dfma-launch-gate)

## DFMA 启动失败时怎样核对寄存器

ATH GPU1 的两个 DFMA 原格有 64 个累加器，报告启动失败，吞吐为 null。函数的寄存器数按每线程 138 个记。仅用线程数乘寄存器，两者看起来都低于 65,536。把每个 warp 的 4,416 个寄存器按 256 粒度取整得到 4,608，再按四个子分区将 warp 数向上取整，就能复算准入模型。

| threads / mask | 未取整乘积 | 实际 warp 的分配记账 | 准入性检查 | ATH 失败原格 |
|---|---:|---:|---:|---|
| 416 / `0x1111` | 57,408 | 13 × 4,608 = 59,904 | 16 × 4,608 = **73,728** | `get c:compute_units_ext/862ec067` |
| 448 / `0x3333` | 61,824 | 14 × 4,608 = 64,512 | 16 × 4,608 = **73,728** | `get c:compute_units_ext/b2127ce2` |

以上分母均为 32-bit 寄存器/block。CUDA 13.1.80 的 `include/cuda_occupancy.h` 中 `cudaOccMaxBlocksPerSMRegsLimit`（L1523–1546）给取整规则。用 NCU 2025.4.1 离线模型，CC 10.3、配置 233,472 B SMEM/SM、每 block 请求 0 B、1 barrier，这两组的 `allocated_blocks` 都是 0。保持 138 regs 改为 384 threads，模型给 1；保持 416/448 threads 改为 128 regs，也各为 1。要给原设备的失败指认驱动错误，仍需同函数的资源属性与原 CUDA 错误码。[原版 CUDA 头文件归档][cudart] · [卡页资源表](../../../hardware/nvidia/B300_hardware_datasheet.md#execution-limits)

[moral]: https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz
[ummacode]: https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/umma_throughput/umma_2sm.cu
[cudart]: https://developer.download.nvidia.com/compute/cuda/redist/cuda_cudart/linux-x86_64/cuda_cudart-linux-x86_64-13.1.80-archive.tar.xz

## 按原拼法查指令

| 指令或特定变体 | 作者 SASS | 原返回的字段与单位 | 工况与回证 |
|---|---|---|---|
| <a id="bfe-u32"></a>`bfe.u32` | SHF.R+SGXT | latency=8.6 cyc [cyc] | [原测窗口与静态条件](opcode-dequant-bitops.md#v-485c487debad) |
| <a id="bfi-b32"></a>`bfi.b32` | SHF.L+LOP3.LUT | latency=10 cyc [cyc] | [原测窗口与静态条件](opcode-dequant-bitops.md#v-28db75907afe) |
| <a id="bfind-u32"></a>`bfind.u32` | FLO.U32 | latency=15 cyc [cyc] | [原测窗口与静态条件](opcode-dequant-bitops.md#v-6cdacdea3b20) |
| <a id="brev-b32"></a>`brev.b32` | BREV | latency=18 cyc [cyc] | [原测窗口与静态条件](opcode-dequant-bitops.md#v-6091f21c22ce) |
| <a id="clusterlaunchcontrol-query-cancel"></a>`clusterlaunchcontrol.query_cancel` | 作者未给 | 判词 semantics=exit-on-false [verdict] | [原测窗口与静态条件](opcode-persistent-sched.md#v-b852ee896d00) |
| <a id="clusterlaunchcontrol-try-cancel"></a>`clusterlaunchcontrol.try_cancel` | UGETNEXTWORKID.SELFCAST | latency=2554 cyc [cyc] | [原测窗口与静态条件](opcode-persistent-sched.md#v-bbc122e0e6d8) |
| <a id="clusterlaunchcontrol-try-cancel-multicast"></a>`clusterlaunchcontrol.try_cancel.multicast` | UGETNEXTWORKID.BROADCAST | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-persistent-sched.md#v-ae7ae2968240) |
| <a id="cvt-f32-bf16"></a>`cvt.f32.bf16` | SHF.L.U32 | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-cvt-quant.md#v-1f1a2ae9c5aa) |
| <a id="cvt-rn-bf16-f32"></a>`cvt.rn.bf16.f32` | F2FP | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-cvt-quant.md#v-b81f142d7d26) |
| <a id="cvt-rn-bf16x2-f32"></a>`cvt.rn.bf16x2.f32` | F2FP.PACK_AB | throughput=2.57 x-vs-scalar [x-vs-scalar] | [原测窗口与静态条件](opcode-cvt-quant.md#v-3436891f2fb1) |
| <a id="cvt-rn-satfinite-e2m1x2-f32"></a>`cvt.rn.satfinite.e2m1x2.f32` | F2FP | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-cvt-quant.md#v-b28062980a2a) |
| <a id="cvt-rn-satfinite-e4m3x2-f32"></a>`cvt.rn.satfinite.e4m3x2.f32` | F2FP | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-cvt-quant.md#v-d2409d861039) |
| <a id="cvt-rp-satfinite-ue8m0x2-f32"></a>`cvt.rp.satfinite.ue8m0x2.f32` | F2FP | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-cvt-quant.md#v-b8d28455d496) |
| <a id="cvt-rs-bf16x2-f32"></a>`cvt.rs.bf16x2.f32` | F2FP.RS | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-cvt-quant.md#v-197ca6177aaf) |
| <a id="fence-acq-rel-gpu"></a>`fence.acq_rel.gpu` | 作者未给 | latency=265 clk [clk] | [原测窗口与静态条件](opcode-fence.md#v-3b1f46deb238) |
| <a id="fence-mbarrier-init-release-cluster"></a>`fence.mbarrier_init.release.cluster` | 作者未给 | 判词 sass=no-barrier [verdict] | [原测窗口与静态条件](opcode-fence.md#v-f8260aeb6ada) |
| <a id="fence-proxy-async"></a>`fence.proxy.async` | 作者未给 | latency=145 clk [clk] &#124; 判词 necessity=redundant [verdict] | [原测窗口与静态条件](opcode-fence.md#v-ece4fa7c756d) |
| <a id="fence-proxy-async-global"></a>`fence.proxy.async.global` | 作者未给 | latency=4 clk [clk] | [原测窗口与静态条件](opcode-fence.md#v-47f6e2e6b0ce) |
| <a id="fence-sc-sys"></a>`fence.sc.sys` | 作者未给 | 判词 latency=3976-15835 [clk] | [原测窗口与静态条件](opcode-fence.md#v-ca1cd22c51fd) |
| <a id="fma-rn-f16x2"></a>`fma.rn.f16x2` | HFMA2 | throughput (fp16-elem~1cyc~1SM)=128 fp16-elem/cyc/SM [fp16-elem/cyc/SM] &#124; throughput (TElem~1s)=37 TElem/s [TElem/s] | [原测窗口与静态条件](opcode-activation-math.md#v-a0fc2e042d06) |
| <a id="fma-rn-relu-f16x2"></a>`fma.rn.relu.f16x2` | HFMA2.RELU | speedup=1.14 x [x] | [原测窗口与静态条件](opcode-packed-half-math.md#v-0b6e5d457d73) |
| <a id="griddepcontrol-launch-dependents"></a>`griddepcontrol.launch_dependents` | none | overlap-saving=11.1 percent [percent] | [原测窗口与静态条件](opcode-persistent-sched.md#v-f738a0bd4c68) |
| <a id="ldmatrix-x2-trans"></a>`ldmatrix.x2.trans` | LDSM.16.MT88.2 | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-mma-sync-ldmatrix.md#v-5afc88f1dfe7) |
| <a id="ldmatrix-x4"></a>`ldmatrix.x4` | LDSM.16.M88.4 | latency=55 cyc/op [cyc/op] | [原测窗口与静态条件](opcode-mma-sync-ldmatrix.md#v-35ad46d4e9dd) |
| <a id="lg2-approx-f32"></a>`lg2.approx.f32` | MUFU.LG2 | latency=18 cyc [cyc] | [原测窗口与静态条件](opcode-activation-math.md#v-8860a53ce210) |
| <a id="lop3-b32"></a>`lop3.b32` | LOP3.LUT | latency=4.44 cyc [cyc] | [原测窗口与静态条件](opcode-dequant-bitops.md#v-ad02142a0398) |
| <a id="mbarrier"></a>`mbarrier` | 作者未给 | max-per-cta=29040 count [count] | [原测窗口与静态条件](opcode-mbarrier.md#v-bb6c75a76b3b) · [mbarrier的方法与判读](probe-methods-instructions.md#v-5b913a2db3a4) |
| <a id="mbarrier-arrive"></a>`mbarrier.arrive` | 作者未给 | latency=24 cyc [cyc] | [原测窗口与静态条件](opcode-mbarrier.md#v-9b8bfb605625) |
| <a id="mbarrier-arrive-concurrent"></a>`mbarrier.arrive-concurrent` | 作者未给 | scaling=73 cyc [cyc] | [原测窗口与静态条件](opcode-mbarrier.md#v-1e55732cd77f) |
| <a id="mbarrier-arrive-expect-tx"></a>`mbarrier.arrive.expect_tx` | 作者未给 | latency=24 cyc [cyc] | [原测窗口与静态条件](opcode-mbarrier.md#v-3645c265fcd7) |
| <a id="mbarrier-arrive-shared-cluster"></a>`mbarrier.arrive.shared::cluster` | 作者未给 | 判词 semantics=remote-arrive [verdict] | [原测窗口与静态条件](opcode-mbarrier.md#v-de5846888f56) |
| <a id="mbarrier-init"></a>`mbarrier.init` | 作者未给 | latency=46 cyc [cyc] | [原测窗口与静态条件](opcode-mbarrier.md#v-57d84fba3f15) |
| <a id="mbarrier-pingpong"></a>`mbarrier-pingpong` | 作者未给 | round-trip=487 cyc [cyc] | [原测窗口与静态条件](opcode-mbarrier.md#v-6f4bcba32037) |
| <a id="mbarrier-test-wait-parity"></a>`mbarrier.test_wait.parity` | 作者未给 | latency=50 cyc [cyc] | [原测窗口与静态条件](opcode-mbarrier.md#v-d3fcad9f2305) |
| <a id="mbarrier-try-wait-parity"></a>`mbarrier.try_wait.parity` | 作者未给 | latency-suspend=7772 cyc [cyc] | [原测窗口与静态条件](opcode-mbarrier.md#v-8d48612644c5) |
| <a id="min-f16x2"></a>`min.f16x2` | HMNMX2 | latency=2 cyc [cyc] | [原测窗口与静态条件](opcode-packed-half-math.md#v-272620818709) |
| <a id="mma-sync-m16n8k16"></a>`mma.sync.m16n8k16` | HMMA.16816.F32 | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-dequant-bitops.md#v-19c027418686) |
| <a id="mma-sync-m16n8k256-b1"></a>`mma.sync.m16n8k256.b1` | IMMA | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-mma-sync-ldmatrix.md#v-d7addd8398d6) |
| <a id="mma-sync-m16n8k32-e4m3"></a>`mma.sync.m16n8k32.e4m3` | F2FP+HMMA.16816.F32 | 判词 note=emulated [verdict] | [原测窗口与静态条件](opcode-mma-sync-ldmatrix.md#v-54b3635d6dc1) |
| <a id="mma-sync-m16n8k32-s8"></a>`mma.sync.m16n8k32.s8` | IMMA.16832.S8.S8 | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-mma-sync-ldmatrix.md#v-4d8ce4a6feed) |
| <a id="mma-sync-vs-tcgen05"></a>`mma.sync-vs-tcgen05` | HMMA vs UTC | launch-overhead=507 cyc [cyc] | [原测窗口与静态条件](opcode-mma-sync-ldmatrix.md#v-2dc7bb22eb78) |
| <a id="mov-u32-nsmid"></a>`mov.u32 %nsmid` | LDC | value=148 SM [SM] | [原测窗口与静态条件](opcode-special-registers.md#v-37ef684cb2ca) |
| <a id="mov-u32-ntid"></a>`mov.u32 %ntid` | LDC c[0x0] | latency=3.8 cyc [cyc] | [原测窗口与静态条件](opcode-special-registers.md#v-36431b9e154c) |
| <a id="mov-u32-nwarpid"></a>`mov.u32 %nwarpid` | SR_VIRTCFG | value=64 warp-slots/SM [warp-slots/SM] | [原测窗口与静态条件](opcode-special-registers.md#v-740cd321c17c) |
| <a id="mov-u32-smid"></a>`mov.u32 %smid` | S2R SR_VIRTUALSMID | latency=10.5 cyc [cyc] | [原测窗口与静态条件](opcode-special-registers.md#v-a8f9b7bb1f87) |
| <a id="mov-u32-warpid"></a>`mov.u32 %warpid` | S2R SR_VIRTID | latency=29 cyc [cyc] | [原测窗口与静态条件](opcode-special-registers.md#v-c2debd56954c) |
| <a id="mov-u64-globaltimer"></a>`mov.u64 %globaltimer` | none | skew=256 ns [ns] | [原测窗口与静态条件](opcode-special-registers.md#v-c9d571010b0a) |
| <a id="movmatrix-m8n8-trans-b16"></a>`movmatrix.m8n8.trans.b16` | MOVM.16.MT88 | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-mma-sync-ldmatrix.md#v-dc9956b81d86) |
| <a id="mul-f16x2"></a>`mul.f16x2` | HMUL2 | latency=4 cyc [cyc] | [原测窗口与静态条件](opcode-packed-half-math.md#v-b25105a5a909) |
| <a id="popc-b32"></a>`popc.b32` | POPC | latency=13 cyc [cyc] | [原测窗口与静态条件](opcode-dequant-bitops.md#v-14ee9dd50ac1) |
| <a id="prmt-b32"></a>`prmt.b32` | PRMT | latency=4.44 cyc [cyc] | [原测窗口与静态条件](opcode-dequant-bitops.md#v-18466fc52324) |
| <a id="redux-sync-max-abs-f32"></a>`redux.sync.max.abs.f32` | CREDUX.MAXABS.F32 | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-cvt-quant.md#v-7721e4618055) |
| <a id="rsqrt-approx-f32"></a>`rsqrt.approx.f32` | MUFU.RSQ | latency=18 cyc [cyc] | [原测窗口与静态条件](opcode-activation-math.md#v-e8cbf399900f) |
| <a id="setmaxnreg-dec-sync-aligned-u32"></a>`setmaxnreg.dec.sync.aligned.u32` | USETMAXREG.DEALLOC.CTAPOOL | latency=78 cyc [cyc] | [原测窗口与静态条件](opcode-setmaxnreg.md#v-e0f9c7655ccf) |
| <a id="setmaxnreg-inc-sync-aligned-u32"></a>`setmaxnreg.inc.sync.aligned.u32` | USETMAXREG.TRY_ALLOC.CTAPOOL | latency=53 cyc [cyc] | [原测窗口与静态条件](opcode-setmaxnreg.md#v-a6669917151b) |
| <a id="shf-l-wrap-b32"></a>`shf.l.wrap.b32` | SHF.L.W.U32.HI | latency=4.44 cyc [cyc] | [原测窗口与静态条件](opcode-dequant-bitops.md#v-045e8f7d186c) |
| <a id="stmatrix-x4"></a>`stmatrix.x4` | STSM.16.M88.4 | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-mma-sync-ldmatrix.md#v-8cbb16f07011) |
| <a id="sub-f16x2"></a>`sub.f16x2` | HADD2 | latency=4 cyc [cyc] | [原测窗口与静态条件](opcode-packed-half-math.md#v-8e250535b3c6) |
| <a id="tanh-approx-f32"></a>`tanh.approx.f32` | MUFU.TANH | latency=18 cyc [cyc] | [原测窗口与静态条件](opcode-activation-math.md#v-e30e771cdf36) |
| <a id="tcgen05-alloc"></a>`tcgen05.alloc` | 作者未给 | latency=298 cyc [cyc] &#124; dealloc-wakeup=992 ns [ns] &#124; 判词 legal-nCols=32-512 [columns] | [原测窗口与静态条件](opcode-tcgen05-alloc.md#v-b90e09926184) · [tcgen05 alloc的方法与判读](probe-methods-instructions.md#v-235ff7ba2200) · [tcgen05 alloc](source-conditions.md#v-e7551288c7e5) |
| <a id="tcgen05-alloc-cta-group-2"></a>`tcgen05.alloc.cta_group::2` | 作者未给 | latency=343 cyc [cyc] | [原测窗口与静态条件](opcode-tcgen05-alloc.md#v-ccc864d7f1cd) |
| <a id="tcgen05-commit"></a>`tcgen05.commit` | 作者未给 | latency=44 cyc [cyc] &#124; mma-release=160 cyc [cyc] &#124; 判词 arrive-semantics=deferred [verdict] | [原测窗口与静态条件](opcode-tcgen05-commit.md#v-828ef06117ec) · [tcgen05 commit的方法与判读](probe-methods-instructions.md#v-4e43fe854c82) |
| <a id="tcgen05-commit-cta-group-2-multicast"></a>`tcgen05.commit.cta_group::2.multicast` | 作者未给 | 判词 semantics=required [verdict] | [原测窗口与静态条件](opcode-tcgen05-commit.md#v-1bd1755e1891) |
| <a id="tcgen05-dealloc"></a>`tcgen05.dealloc` | 作者未给 | latency=206 cyc [cyc] &#124; 判词 mandatory=yes [verdict] &#124; 判词 zeroing=cta-exit [verdict] | [原测窗口与静态条件](opcode-tcgen05-dealloc.md#v-f646a556239d) · [tcgen05 dealloc的方法与判读](probe-methods-instructions.md#v-405599c6ae7a) · [tcgen05 dealloc](source-conditions.md#v-810a6192e1c6) |
| <a id="tcgen05-fence"></a>`tcgen05.fence` | 作者未给 | 判词 necessity=not-required [verdict] | [原测窗口与静态条件](opcode-tcgen05-fence.md#v-4f0300d637c0) · [tcgen05 fence的方法与判读](probe-methods-instructions.md#v-2936944c64ff) |
| <a id="tcgen05-fence-after-thread-sync"></a>`tcgen05.fence::after_thread_sync` | 作者未给 | 判词 semantics=acquire [verdict] | [原测窗口与静态条件](opcode-tcgen05-fence.md#v-b75a0dfe56c3) |
| <a id="tcgen05-fence-before-thread-sync"></a>`tcgen05.fence::before_thread_sync` | 作者未给 | latency=2.4 clk [clk] | [原测窗口与静态条件](opcode-tcgen05-fence.md#v-14699c926680) |
| <a id="tcgen05-mma"></a>`tcgen05.mma` | UTCHMMA | latency (cyc)=334.6 cyc [cyc] &#124; latency (cyc~1mma)=130.5 cyc/mma [2 rows, 129.5-130.5] [cyc/mma] &#124; note=64 cyc/tile [cyc/tile] &#124; resource-contention=1 serialize-ratio [serialize-ratio] &#124; 判词 accumulator=F32-only [verdict] | [原测窗口与静态条件](opcode-tcgen05-mma.md#v-dc9a3fef4c27) · [dead paths的方法与判读](probe-methods-instructions.md#v-ec270156da51) |
| <a id="tcgen05-mma-block-scale"></a>`tcgen05.mma.block_scale` | UTCQMMA | throughput=64.2 cyc/tile-mma [3 rows, 64.2-64.4] [cyc/tile-mma] | [原测窗口与静态条件](opcode-tcgen05-mma.md#v-d93751b662d0) |
| <a id="tcgen05-mma-cta-group-1"></a>`tcgen05.mma.cta_group::1` | UTCHMMA | throughput=64.4 cyc/tile-mma [4 rows, 64.1-64.4] [cyc/tile-mma] | [原测窗口与静态条件](opcode-tcgen05-mma.md#v-f75953be05a5) |
| <a id="tcgen05-mma-cta-group-2"></a>`tcgen05.mma.cta_group::2` | UTCHMMA.2CTA | 判词 correctness=pass [verdict] | [原测窗口与静态条件](opcode-tcgen05-mma.md#v-badde2f347dd) |
| <a id="tcgen05-mma-kind-i8"></a>`tcgen05.mma.kind::i8` | UTCIMMA | 判词 availability=blocked [verdict] | [原测窗口与静态条件](opcode-tcgen05-mma.md#v-a9e4b1388423) |
| <a id="tcgen05-mma-sp"></a>`tcgen05.mma.sp` | UTCHMMA | throughput=110.1 cyc/mma [cyc/mma] | [原测窗口与静态条件](opcode-tcgen05-mma.md#v-faf2e8c867bf) |
| <a id="tcgen05-mma-ws"></a>`tcgen05.mma.ws` | UTCHMMA.WS | throughput=45411 cyc-per-256mma [cyc-per-256mma] | [原测窗口与静态条件](opcode-tcgen05-mma.md#v-4c618d00c26a) |
| <a id="tcgen05-relinquish-alloc-permit"></a>`tcgen05.relinquish_alloc_permit` | 作者未给 | throughput-gain=8 x [x] &#124; 判词 latency=26-36 [cyc] &#124; 判词 then-alloc=illegal [verdict] | [原测窗口与静态条件](opcode-tcgen05-relinquish.md#v-0d3d7a675ff9) |
| <a id="tcgen05-wait"></a>`tcgen05.wait` | 作者未给 | 判词 coverage=ld-only [verdict] | [原测窗口与静态条件](opcode-tcgen05-wait.md#v-a86d11474c5f) · [tcgen05 wait的方法与判读](probe-methods-instructions.md#v-11153768bd3d) |
| <a id="tcgen05-wait-ld"></a>`tcgen05.wait::ld` | 作者未给 | latency=2 cyc [cyc] &#124; 判词 partial-lane=no-hang [verdict] | [原测窗口与静态条件](opcode-tcgen05-wait.md#v-74cce349ddb9) |
| <a id="tcgen05-wait-st"></a>`tcgen05.wait::st` | 作者未给 | latency=14 cyc [cyc] | [原测窗口与静态条件](opcode-tcgen05-wait.md#v-9090b438166e) |


<a id="activation-math"></a>

### activation math


[激活函数与 MUFU 的探针判断](opcode-activation-math.md#v-5cd501cd2fbb) · [激活函数与 MUFU的方法与判读](probe-methods-instructions.md#v-026385fe3335)


<a id="aggregate-method"></a>

### aggregate method


[怎样查询一族探针的极值，并找到可解释的工况？](probe-aggregate-metrics.md#family-02957f88db2c)


<a id="compute-units-ext"></a>

### compute units ext


[dead paths的方法与判读](probe-methods-instructions.md#v-013b1722caf1)


<a id="cvt-quant"></a>

### cvt quant


[cvt quant 的探针判断](opcode-cvt-quant.md#v-09f5414c031d) · [cvt quant的方法与判读](probe-methods-instructions.md#v-8b710da8e885)


<a id="decompression-engine"></a>

### decompression engine


[decompression_engine/5ae29119](probe-methods-instructions.md#v-c1d7e5eec918)


<a id="dequant-bitops"></a>

### dequant bitops


[dequant bitops 的探针判断](opcode-dequant-bitops.md#v-88f5817256e0) · [dequant bitops的方法与判读](probe-methods-instructions.md#v-12c2e7e7305d)


<a id="details-dfma-launch-gate"></a>

### dfma launch gate · [正文](#dfma-launch-gate)


<a id="reading-dfma"></a>

ATH GPU1 两个 DFMA 配置均失败，吞吐与时延留空。138 regs/thread × 416 或 448 threads 得 57,408 或 61,824，均小于 65,536。按 warp 向上取整记账是 59,904、64,512。NCU 的四 warp 准入算法对两者均按 73,728 计，输出 0 CTA/SM。 依次保留原失败事实、错误不等式更正和离线模型。128 regs 同线程数或 138 regs×384 的模型均允许 1 CTA。同机原 CUDA 错码、实际函数资源与控制 launch 未取得。另一机的 DFMA 依赖链 64 cycles 独立引用。

<a id="result-dfma"></a>

裸需求 57408/61824；每 warp 4608；实际 13/14 warps 记 59904/64512，硬件检查 16×4608=73728&gt;65536，模型 0 CTA；128 regs 同两形状及 138×384 各 1 CTA 138 regs/thread × 416/448 threads，64 累加器，mask 0x1111/0x3333。失败探针的 cell 与 dead 共用物理行；离线准入和驻留分别计算。源 &gt; 算式错误已更正；具体 CUDA 错码、同 kernel 分配属性欠取；不同 CFBI kernel 的 occupancy API 另陈

[资源门禁与错误归因的对照](../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#occupancy)

[各发射条件下的 DFMA](probe-compute-units-ext-dfma.md#missing-ba076cef4c9b) · [dead paths的方法与判读](probe-methods-instructions.md#v-21a42ca89b4a)


<a id="details-ex2-approx-f32"></a>

### ex2 approx f32 · [正文](#ex2-approx-f32)


[ex2.approx.f32 · MUFU.EX2](opcode-activation-math.md#v-48278b448fa8)


<a id="fence"></a>

### 如何读 fence


[fence 的探针判断](opcode-fence.md#v-1958024666ab) · [fence的方法与判读](probe-methods-instructions.md#v-557773b87ea5)


<a id="details-fence-sc-cta"></a>

### fence sc cta · [正文](#fence-sc-cta)


[fence.sc.cta](opcode-fence.md#v-efb3f2094739)


<a id="flashkda-phase"></a>

### flashkda phase


[FlashKDA：哪一段占用了行处理时间？](flashkda-phase-budget.md#v-0779a6e24101)


<a id="details-fma-rn-bf16x2"></a>

### fma rn bf16x2 · [正文](#fma-rn-bf16x2)


[fma.rn.bf16x2 · HFMA2](opcode-activation-math.md#v-e59e0490b653)


<a id="details-fma-rn-f32"></a>

### fma rn f32 · [正文](#fma-rn-f32)


[fma.rn.f32 · FFMA](opcode-activation-math.md#v-7bc858f444f3)


<a id="fp4-operand-layout"></a>

### fp4 operand layout


[fp4 operand layout 的探针判断](method-fp4-operand-layout.md#v-09a440accbc4) · [fp4 operand layout的方法与判读](probe-methods-instructions.md#v-01c151a4d2bb)


<a id="gemm-shape-controls"></a>

### gemm shape controls


[gpu004 的四次 B300 测量：传输、指针链与 GEMM](gpu004-measurements.md#gemm-132340cca142)


<a id="global-ld"></a>

### global ld


[global_ld/7e611b5f](probe-methods-instructions.md#v-29925eb2cbff)


<a id="instruction-catalog"></a>

### instruction catalog


[各发射条件下的 DFMA](probe-compute-units-ext-dfma.md#dfma-669037b9) · [各发射条件下的 FFMA](probe-compute-units-ext-ffma.md#ffma-06923450) · [各发射条件下的 IMAD](probe-compute-units-ext-imad.md#imad-0c659a01) · [各发射条件下的 MUFU.RCP](probe-compute-units-ext-mufu-rcp.md#mufu-rcp-0a394084) · [INDEX的方法与判读](probe-methods-instructions.md#v-08936974e76d)


<a id="instruction-windows"></a>

### instruction windows


单链依赖、调度器发射间隔与循环回边包含哪些不同成本？

<a id="result-other-issue"></a>

复合链 24 cyc/step，扣消费 6 推得 18；held 1/2/3 pairs 为 2.01/2.26/3.03 cycles/op；13 个 TMEM shape 各自测 dependent step RCP/SIN + FADD/FMUL，FFMA2 changed pairs，TCGEN ld+wait+consume。两卡成对 slope；SMSP 四 warps×八独立 chains；held 对照 scalar 1.49 vs installed 1.007。实际观察/减法估计/控制异常及模型分别保留；不同 register operands 改分母

<a id="result-alu-windows"></a>

DFMA 两卡 64/64 cycles 是依赖链；与 H2 GPU1 138-reg 的失败发射独立。ISETP+SEL 扣 SEL 得 4 cycles；HADD2/HMUL2 吞吐源各混入 HFMA2 48 个 result、6 个 issue、10 个配对组合和 2 条 W4 half/HFMA2 混合链。W3 单 warp U 依赖 slope；部分为双指令减伙伴、单发扣 stall 或 64-bit 地址链；独立发射 W4×8、K16/32/64；每窗口随原行。逐记录标 experimental、原 SASS 与不同探针；多 opcode 的 SASS gate 和模型 resource 编号不能当独立单指令实测

[CycleScope · CycleScope](cycle-cyclescope.md#v-05b0adbf5783) · [CycleScope · wave](cycle-wave.md#v-021a8f6e874c) · [原件的适用条件](source-conditions.md#v-8f0b2d6e9c45)


<a id="latency"></a>

### 如何读 latency


[工作集与指针链延迟的方法与判读](probe-methods-instructions.md#v-14ded9bae21d)


<a id="details-mma-issue"></a>

### mma issue · [正文](#mma-issue)


<a id="reading-mma-window"></a>

ATH 的 M128N128K32、R=1…4、单 CTA 小 burst 中 45.53、46.51、45.50 各是每加一条 MMA 的周期，另拟合 45.51。Moral 的循环包含 commit/wait，双 CTA 还含协作同步。 ATH 原格 GPU5、1,500 次。Moral 的每 group 一次 UMMA，按活跃 SM 数归一的 FLOP/cycle/SM、循环 cycles/UMMA 和整卡 event TFLOP/s 各有独立分母。

<a id="result-mma-window"></a>

H2 45.53/46.51/45.50 cyc/新增 MMA；Moral 三轮各 30 样本的中位数再平均 129.484203/130.547387 cyc/UMMA；CycleScope completion 是 cross-warp 单操作基线差减 pipe 的残差 H2 F8F6F4 单 CTA M128N128K32；Moral N=256/K16、depth256、M128或256 BF16；CycleScope 一次 xw。H2 R1…4 一阶差；Moral 1000 轮 depth 条+commit/wait，双 CTA 含 cluster 同步；CycleScope U32/64/128 slope。多个真实窗分别作主行；模型格和单个样本出现相同数字仍各自留原统计

[同原作者算子的不同窗口](../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#umma)

[扫描曲线上的单点怎样归入实际工况](calibrated-sweep-points.md#v-00a9fdb97725) · [mma_shape_ext/35988d47](probe-methods-instructions.md#v-26705e26e248) · [mma_shape_ext["nrep=1500"]；measured](probe-mma-shape-ext.md#v-f3d418b45bff) · [原件的适用条件](source-conditions.md#v-2cb5991b71af) · [UMMA · 按组内 SM 数、N 与发射深度查三轮结果](umma-campaigns.md#umma-1sm-128-16-cycles-per-umma)


<a id="mma-operand-supply"></a>

### mma operand supply


[如何从原卡条件推导峰值、占用率和 stage 数](derived-quantities.md#v-27ed1f0eec4e)


<a id="mma-sync-ldmatrix"></a>

### mma sync ldmatrix


[mma sync ldmatrix 的探针判断](opcode-mma-sync-ldmatrix.md#v-cbae28f61e1f) · [mma sync ldmatrix的方法与判读](probe-methods-instructions.md#v-6a7af40db4fc)


<a id="details-mma-sync-m16n8k16-f16"></a>

### mma sync m16n8k16 f16 · [正文](#mma-sync-m16n8k16-f16)


[mma.sync.m16n8k16.f16 · HMMA.16816.F32](opcode-mma-sync-ldmatrix.md#v-df3e0f948cec)


<a id="mmu-tlb"></a>

### mmu tlb


[mmu_tlb/f32b9bd1](probe-methods-instructions.md#v-4ff8a525dd12)


<a id="model-blackwell-clc-query"></a>

### model blackwell clc query


按 `blackwell-clc-query` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · blackwell.clc.query](control-and-synchronization-models.md#v-1f45dc22b733)


<a id="model-blackwell-umma-commit"></a>

### model blackwell umma commit


按 `blackwell-umma-commit` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · blackwell.umma.commit](control-and-synchronization-models.md#v-5c8c726e4115)


<a id="model-blackwell-umma-commit-pair-skew"></a>

### model blackwell umma commit pair skew


按 `blackwell-umma-commit-pair-skew` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · blackwell.umma.commit.pair_skew](control-and-synchronization-models.md#v-5b2e9a73e6ab)


<a id="model-control-branch"></a>

### model control branch


按 `control-branch` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · control.branch](control-and-synchronization-models.md#v-0623eae97d86)


<a id="model-control-nanosleep"></a>

### model control nanosleep


按 `control-nanosleep` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · control.nanosleep](control-and-synchronization-models.md#v-39a1e462e2cb)


<a id="model-control-reconvergence"></a>

### model control reconvergence


按 `control-reconvergence` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[control.reconvergence.root](control-and-synchronization-models.md#v-e9c0afee3b23)


<a id="model-instruction-fetch"></a>

### model instruction fetch


按 `instruction-fetch` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · instruction.fetch](on-chip-models.md#v-07b331c72e76)


<a id="model-instruction-service"></a>

### model instruction service


按 `instruction-service` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · 指令何时可再次发射，结果何时可用？](model-instruction-service.md#v-01fdd0d8bd06)


<a id="model-instruction-warp-queue"></a>

### model instruction warp queue


按 `instruction-warp-queue` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · instruction.warp_queue](model-instruction-warp-queue.md#v-05af52539c25)


<a id="model-kernel-lifecycle"></a>

### model kernel lifecycle


按 `kernel-lifecycle` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · kernel.lifecycle](control-and-synchronization-models.md#v-0fc663346cc5)


<a id="model-launch-dispatch"></a>

### model launch dispatch


按 `launch-dispatch` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · launch.dispatch](control-and-synchronization-models.md#v-14ef021ac5e5)


<a id="model-register-file-operand-read"></a>

### model register file operand read


按 `register-file-operand-read` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · register_file.operand_read](on-chip-models.md#v-0b52cda91046)


<a id="model-synchronization-cluster-release"></a>

### model synchronization cluster release


按 `synchronization-cluster-release` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · synchronization.cluster.release](control-and-synchronization-models.md#v-4cf4d03a740e)


<a id="model-synchronization-cp-async-arrival"></a>

### model synchronization cp async arrival


按 `synchronization-cp-async-arrival` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · synchronization.cp_async.arrival](control-and-synchronization-models.md#v-a52de21f52da)


<a id="model-synchronization-cta-release"></a>

### model synchronization cta release


按 `synchronization-cta-release` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · synchronization.cta.release](control-and-synchronization-models.md#v-0d574f534536)


<a id="model-synchronization-descriptor-visibility"></a>

### model synchronization descriptor visibility


按 `synchronization-descriptor-visibility` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · synchronization.descriptor.visibility](control-and-synchronization-models.md#v-4c6e040edb1b)


<a id="model-synchronization-mbarrier-release"></a>

### model synchronization mbarrier release


按 `synchronization-mbarrier-release` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · synchronization.mbarrier.release](control-and-synchronization-models.md#v-18ee1a2f281b)


<a id="model-synchronization-mbarrier-trywait-timeout"></a>

### model synchronization mbarrier trywait timeout


按 `synchronization-mbarrier-trywait-timeout` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · synchronization.mbarrier.trywait_timeout](control-and-synchronization-models.md#v-68890b438f26)


<a id="model-tensor-completion"></a>

### model tensor completion


按 `tensor-completion` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · tensor.completion · f16 / CTA group 1](model-tensor-completion-f16-cg1.md#n-048a895dfa8d) · [CycleScope · tensor.completion · f16 / CTA group 2](model-tensor-completion-f16-cg2.md#n-00c4913cd373) · [CycleScope · tensor.completion · f8f6f4 / CTA group 1](model-tensor-completion-f8f6f4-cg1.md#n-021d8f50a617) · [CycleScope · tensor.completion · f8f6f4 / CTA group 2](model-tensor-completion-f8f6f4-cg2.md#n-061c0f61ea5f) · [CycleScope · tensor.completion · mxf4 / CTA group 1](model-tensor-completion-mxf4-cg1.md#n-07c390a37585) · [CycleScope · tensor.completion · mxf4 / CTA group 2](model-tensor-completion-mxf4-cg2.md#n-24a2e073826c) · [CycleScope · tensor.completion · mxf4nvf4 / CTA group 1](model-tensor-completion-mxf4nvf4-cg1.md#n-0fefc0f12b9e) · [CycleScope · tensor.completion · mxf4nvf4 / CTA group 2](model-tensor-completion-mxf4nvf4-cg2.md#n-16995f908023) · [CycleScope · tensor.completion · mxf8f6f4 / CTA group 1](model-tensor-completion-mxf8f6f4-cg1.md#n-26463ffb7124) · [CycleScope · tensor.completion · mxf8f6f4 / CTA group 2](model-tensor-completion-mxf8f6f4-cg2.md#n-1103f753ef8a) · [CycleScope · tensor.completion · tf32 / CTA group 1](model-tensor-completion-tf32-cg1.md#n-015617fef513) · [CycleScope · tensor.completion · tf32 / CTA group 2](model-tensor-completion-tf32-cg2.md#n-0f07c7bc8f66)


<a id="model-tensor-pipe"></a>

### model tensor pipe


按 `tensor-pipe` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · tensor.pipe · f16 / CTA group 1](model-tensor-pipe-f16-cg1.md#n-031cfd2e2978) · [CycleScope · tensor.pipe · f16 / CTA group 2](model-tensor-pipe-f16-cg2.md#n-075ae18f2bfb) · [CycleScope · tensor.pipe · f8f6f4 / CTA group 1](model-tensor-pipe-f8f6f4-cg1.md#n-033d9488e942) · [CycleScope · tensor.pipe · f8f6f4 / CTA group 2](model-tensor-pipe-f8f6f4-cg2.md#n-421b54abd218) · [CycleScope · tensor.pipe · mxf4 / CTA group 1](model-tensor-pipe-mxf4-cg1.md#n-681e6ecd4d03) · [CycleScope · tensor.pipe · mxf4 / CTA group 2](model-tensor-pipe-mxf4-cg2.md#n-0031035630b7) · [CycleScope · tensor.pipe · mxf4nvf4 / CTA group 1](model-tensor-pipe-mxf4nvf4-cg1.md#n-059a80621944) · [CycleScope · tensor.pipe · mxf4nvf4 / CTA group 2](model-tensor-pipe-mxf4nvf4-cg2.md#n-0f8a266dfcc0) · [CycleScope · tensor.pipe · mxf8f6f4 / CTA group 1](model-tensor-pipe-mxf8f6f4-cg1.md#n-0370e824bd2c) · [CycleScope · tensor.pipe · mxf8f6f4 / CTA group 2](model-tensor-pipe-mxf8f6f4-cg2.md#n-318b7fff767b) · [CycleScope · tensor.pipe · tf32 / CTA group 1](model-tensor-pipe-tf32-cg1.md#n-04f3e400a09c) · [CycleScope · tensor.pipe · tf32 / CTA group 2](model-tensor-pipe-tf32-cg2.md#n-2cb2a786b718)


<a id="nvlink-p2p"></a>

### nvlink p2p


[nvlink_p2p/aafaf611](probe-methods-instructions.md#v-f56a15566a96)


<a id="packed-half-math"></a>

### packed half math


[半精度打包运算 的探针判断](opcode-packed-half-math.md#v-c8ad675a687d) · [半精度打包运算的方法与判读](probe-methods-instructions.md#v-27702bf0a578)


<a id="persistent-sched"></a>

### persistent sched


[persistent sched 的探针判断](opcode-persistent-sched.md#v-7b179c822b27) · [persistent sched的方法与判读](probe-methods-instructions.md#v-685ab28a061b)


<a id="platform"></a>

### 如何读 platform



**ATH 原授权实例与模型**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="ath-d0ed3b61f643"></a>README.md | 方法、探针或资料导航；原数字按关联探针键核。 | ATH B300 / sm_103 系列 | `get p:data/arch/gb300_csv/README.md` |


[platform的方法与判读](probe-methods-instructions.md#v-066a2b02ccf8)


<a id="quantity-issue-cost"></a>

### quantity issue cost


[arch/issue_cost 的参数与测量口径](arithmetic-parameters.md#v-84d2e5763a8f) · [issue_cost 的参数与测量口径](parameters-issue-cost.md#v-00f7058de9fe)


<a id="quantity-lane-rate"></a>

### quantity lane rate


[lane_rate 的参数与测量口径](arithmetic-parameters.md#v-02b9868d2190)


<a id="quantity-mma-operand-supply"></a>

### quantity mma operand supply


[mma_operand_supply.pipe_limit_is_tensor_core_not_smem_fetch](arithmetic-parameters.md#v-8507989c5611)


<a id="quantity-per-instruction"></a>

### quantity per instruction


[cvt_unit 的参数与测量口径](arithmetic-parameters.md#v-1be0e211f381)


<a id="quantity-rates-latency"></a>

### quantity rates latency


[rates 的参数与测量口径](arithmetic-parameters.md#v-12022245b90b)


<a id="quantity-sync-cost"></a>

### quantity sync cost


[sync_cost 的参数与测量口径](scheduling-parameters.md#v-17815d693906)


<a id="details-rcp-approx-f32"></a>

### rcp approx f32 · [正文](#rcp-approx-f32)


[rcp.approx.f32 · MUFU.RCP](opcode-activation-math.md#v-60d58f1f2c1a)


<a id="setmaxnreg"></a>

### 如何读 setmaxnreg


[setmaxnreg 的探针判断](opcode-setmaxnreg.md#v-36b8deaaf9a8) · [setmaxnreg的方法与判读](probe-methods-instructions.md#v-1d150ae9ac10)


<a id="shapes"></a>

### 如何读 shapes


[MMA 形状与依赖](probe-mma-shape-ext.md#v-008245341433)


<a id="special-registers"></a>

### special registers


[special registers 的探针判断](opcode-special-registers.md#v-39942b573820) · [special registers的方法与判读](probe-methods-instructions.md#v-35d5399ba20f)

<a id="reading-cycle-k96"></a>

CycleScope 对 group2、SS、M256N160K96、normal 的 r2/r3 登记称旧 beat 80。r3 复测 82.4/82.3 未通过。固定树的 pipe 格实际为 168.73471069335938，completion 格为结构值 0。 两条登记、一对失败复测与两个实际文件坐标并列。0 不可用于设备完成时延。缺该条件的 run、SASS、计时标定与原始 fit。

<a id="result-model"></a>

旧摘要 80；r3 失败重测 82.4/82.3 未安装；实际 pipe 168.73471069335938（fc0f02e1fd95972f）；completion 0（03bbba5b4c108905）为结构值；另 408 个 MX sparse completion 占位 管线占用和完成残差。源注册摘要、固定 JSON 节点和原工作样本分别核对。12,344 模型坐标依字段列出处；场景结论应以实测主行另引，原源未注册 1 个


<a id="tcgen05-relinquish"></a>

### tcgen05 relinquish


[tcgen05 relinquish 的探针判断](opcode-tcgen05-relinquish.md#v-234f9b9446cf) · [tcgen05 relinquish的方法与判读](probe-methods-instructions.md#v-1e9a45feb6a8)


<a id="details-timing-windows"></a>

### timing windows · [正文](#timing-windows)


<a id="reading-cycle-model"></a>

CycleScope 发布的文件给出有 guard、轴和值的模型。field 对多个版本的来源键可同时引用。tensor pipe 的 beat 与完成残差、依赖链和独立链分别解释。completion 残差只在其规定基线及 SASS offset 扣除方法内有含义。 57 个文件 12,344 个坐标全部重解，318 个已登记来源。选读 static、regression、held control、experimental 等依 field 的作者状态。模型 pointer 不独自证明每个点都采过。

<a id="reading-cycle-empty"></a>

409 个 tensor completion 采用未测结构回退值，其中含该个争议 K96 格。另有 89 个各类 placeholder。归档可写模型实际内容和来源状态。硬件性能列留空。 409 中的 1 项同时属于 CYCLE-K96，排重后仍是 409。结构保底、真正测量零、模型默认值须取独立类别。

<a id="reading-cycle-unregistered"></a>

control.nanosleep 的一个字段指向 structural.nanosleep_requested。固定发布版的 sources.json 未含该键。 可陈述该 field 的结构。缺登记和原材料，无法为它指定实测作者/方法。

<a id="reading-ath-axis"></a>

30 个原投影里，18 项能回到具名 cell，3 项有明确镜像，另 2 项同为 44.0、只能与 N=32/64 成对归属。余 7 个 back-to-back 点缺原 in_flight 轴。 依每一行的分母、几何及原索引消费。相同数值不能用于决定两个旧索引的次序。

<a id="reading-ath-scalar"></a>

17 个已命名原投影须按实际响应保留 null、曲线或无原操作依赖。可引用带明确定义的具名替代工况。原精确单值保持缺测。 每个键的状态、原条件和已有替代证据列入逐项覆盖层。外部 MUFU_RCP 复合链 24 cyc/step，扣消费者 6 得出 18 是来源推导。

<a id="reading-ath-pending"></a>

42 个具名上报沿各自环境及复现条件保留 pending-review。存在相互撤回、靠静态编译成立、需进一步数值读回等不同状态。 逐键使用上报自述、当前证据与独立限制。已知反例可独立写入。正式探针复测或能对上原输入的直接运行才能提升相应命题的证据等级。

<a id="reading-ath-csv"></a>

184 条历史源行可完整定位 178 条，1 条有值但尾注截断，5 条缺行首。memory_bandwidth.csv 42/43 的键迁移顺序仍不能确定。 逐行维持指令/访存原 cite。他处数字不能代补具体物理行，完整回显需 ATH 维护者。

[原版套件测量方法](../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#active-cycles)

[CycleScope 的模型字段如何追到作者依据](model-sources-execution.md#v-0677ce603491) · [CycleScope 的模型字段如何追到作者依据](model-sources-storage.md#v-02a468292d62) · [CycleScope 的模型字段如何追到作者依据](model-sources-umma.md#v-cbb850be8ffa) · [使用者上报的条件与待验证现象](reported-observations.md#reported-compute-pr010) · [原件的适用条件](source-conditions.md#v-006286105ee5)


<a id="tma-bulk"></a>

### tma bulk


[dead paths的方法与判读](probe-methods-instructions.md#v-39faba24c0ae)


<a id="units"></a>

### 如何读 units


[dead paths的方法与判读](probe-methods-instructions.md#v-06a6584d714f)


<a id="units-bfadd2"></a>

### units bfadd2


[各发射条件下的 BFADD2](probe-compute-units-ext-bfadd2.md#missing-8be2db8ca518)


<a id="units-bffma2"></a>

### units bffma2


[各发射条件下的 BFFMA2](probe-compute-units-ext-bffma2.md#missing-9ec9e22e5be1)


<a id="units-cvt-bf16x2"></a>

### units cvt bf16x2


[各发射条件下的 CVT_BF16X2](probe-compute-units-ext-cvt-bf16x2.md#missing-9b922faa93d1)


<a id="units-cvt-ctl-xor"></a>

### units cvt ctl xor


[各发射条件下的 CVT_CTL_XOR](probe-compute-units-ext-cvt-ctl-xor.md#missing-7e17cd110780)


<a id="units-cvt-e2m1x2"></a>

### units cvt e2m1x2


[各发射条件下的 CVT_E2M1X2](probe-compute-units-ext-cvt-e2m1x2.md#missing-7ae9ae1095b0)


<a id="units-cvt-e4m3x2"></a>

### units cvt e4m3x2


[各发射条件下的 CVT_E4M3X2](probe-compute-units-ext-cvt-e4m3x2.md#missing-3a66e5464543)


<a id="units-cvt-e5m2x2"></a>

### units cvt e5m2x2


[各发射条件下的 CVT_E5M2X2](probe-compute-units-ext-cvt-e5m2x2.md#missing-4028e0699cc2)


<a id="units-cvt-rt-bf16"></a>

### units cvt rt bf16


[各发射条件下的 CVT_RT_BF16](probe-compute-units-ext-cvt-rt-bf16.md#missing-2c111b5dde94)


<a id="units-cvt-rt-f16"></a>

### units cvt rt f16


[各发射条件下的 CVT_RT_F16](probe-compute-units-ext-cvt-rt-f16.md#missing-69756c851983)


<a id="units-cvt-rt-s32"></a>

### units cvt rt s32


[各发射条件下的 CVT_RT_S32](probe-compute-units-ext-cvt-rt-s32.md#missing-00e3e29a39e5)


<a id="units-dadd"></a>

### units dadd


[各发射条件下的 DADD](probe-compute-units-ext-dadd.md#missing-40c1b4b5a6dd)


<a id="units-dfma"></a>

### units dfma


[各发射条件下的 DFMA](probe-compute-units-ext-dfma.md#missing-125ff645456b)


<a id="units-dmul"></a>

### units dmul


[各发射条件下的 DMUL](probe-compute-units-ext-dmul.md#missing-7fd53b25ccde)


<a id="units-fadd"></a>

### units fadd


[各发射条件下的 FADD](probe-compute-units-ext-fadd.md#missing-7681f0166fff)


<a id="details-units-ffma"></a>

### units ffma · [正文](#units-ffma)


[各发射条件下的 FFMA](probe-compute-units-ext-ffma.md#missing-2c40393dc6db)


<a id="units-flo"></a>

### units flo


[各发射条件下的 FLO](probe-compute-units-ext-flo.md#missing-833d093ff94c)


<a id="units-fmul"></a>

### units fmul


[各发射条件下的 FMUL](probe-compute-units-ext-fmul.md#missing-38bf1c966ae2)


<a id="units-hadd2"></a>

### units hadd2


[各发射条件下的 HADD2](probe-compute-units-ext-hadd2.md#missing-ab908291fe53)


<a id="details-units-hfma2"></a>

### units hfma2 · [正文](#units-hfma2)


[各发射条件下的 HFMA2](probe-compute-units-ext-hfma2.md#missing-49232f891048)


<a id="units-imad"></a>

### units imad


[各发射条件下的 IMAD](probe-compute-units-ext-imad.md#missing-2f32e3cafd04)


<a id="units-ld-global-v4"></a>

### units ld global v4


[各发射条件下的 LD_GLOBAL_V4](probe-compute-units-ext-ld-global-v4.md#missing-041ef29d8686)


<a id="units-ld-shared-v4"></a>

### units ld shared v4


[各发射条件下的 LD_SHARED_V4](probe-compute-units-ext-ld-shared-v4.md#missing-9123fc73b0e4)


<a id="units-lop3"></a>

### units lop3


[各发射条件下的 LOP3](probe-compute-units-ext-lop3.md#missing-083b6925365e)


<a id="units-mufu-cos"></a>

### units mufu cos


[各发射条件下的 MUFU.COS](probe-compute-units-ext-mufu-cos.md#missing-773bda5112bd)


<a id="units-mufu-ex2"></a>

### units mufu ex2


[各发射条件下的 MUFU.EX2](probe-compute-units-ext-mufu-ex2.md#missing-770edb993c1e)


<a id="units-mufu-lg2"></a>

### units mufu lg2


[各发射条件下的 MUFU.LG2](probe-compute-units-ext-mufu-lg2.md#missing-7ead8f9c4be9)


<a id="units-mufu-rcp"></a>

### units mufu rcp


[各发射条件下的 MUFU.RCP](probe-compute-units-ext-mufu-rcp.md#missing-0759ca9d41f5)


<a id="units-mufu-rcp-noftz"></a>

### units mufu rcp noftz


[各发射条件下的 MUFU.RCP_NOFTZ](probe-compute-units-ext-mufu-rcp-noftz.md#missing-53bf5b49c1ed)


<a id="units-mufu-rsq"></a>

### units mufu rsq


[各发射条件下的 MUFU.RSQ](probe-compute-units-ext-mufu-rsq.md#missing-2daff13255fc)


<a id="units-mufu-sin"></a>

### units mufu sin


[各发射条件下的 MUFU.SIN](probe-compute-units-ext-mufu-sin.md#missing-0cad655401d8)


<a id="units-mufu-tanh"></a>

### units mufu tanh


[各发射条件下的 MUFU.TANH](probe-compute-units-ext-mufu-tanh.md#missing-1b6d320aba77)


<a id="units-popc"></a>

### units popc


[各发射条件下的 POPC](probe-compute-units-ext-popc.md#missing-11842b6fbb3c)


<a id="units-prmt"></a>

### units prmt


[各发射条件下的 PRMT](probe-compute-units-ext-prmt.md#missing-1b699c56154e)


<a id="units-shf"></a>

### units shf


[各发射条件下的 SHF](probe-compute-units-ext-shf.md#missing-2bb5568acb83)


<a id="units-uniform-xor-add-xor-add-on-warp-uniform-values"></a>

### units uniform xor add xor add on warp uniform values


[各发射条件下的 UNIFORM_XOR_ADD (xor+add on warp-uniform values)](probe-compute-units-ext-uniform-xor-add-xor-add-on-warp-uniform-values.md#missing-08dfb55177f7)


<a id="v8-align"></a>

### v8 align


[dead paths的方法与判读](probe-methods-instructions.md#v-8ffdd34605df)
