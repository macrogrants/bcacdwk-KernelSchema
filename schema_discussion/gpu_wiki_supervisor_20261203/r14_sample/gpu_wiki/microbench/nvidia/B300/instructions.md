# B300 指令实测 · 从结果依赖到批量发射

<a id="timing-windows"></a>

## 估一段热点指令要用哪个数？

同一个 warp 的下一次 MMA 若读取上一次写的累加器，ATH 的 m16n8k16 F16 探针给 **39.9 cyc/op**。把工作拆成八份独立累加后，均摊降到 **9.6 cyc/op**。估串行工作时读前一列，估流水循环还应核对独立累加器数量和循环末等待。下面各行都给可直接回查的键。板卡标识以各探针所报 B300 为限，运行 cubin 或后端版本未随所有行返回。[warp 归约](warp-collectives.md#credux-max-f32) · [访存依赖](memory.md#pointer-chase) · [GPU 资源](../../../hardware/nvidia/B300_hardware_datasheet.md#execution-limits) · [目录](../../../README.md)

以下 ATH 读数适用于原授权环境与固定检出 `4b36474c3b9525e96d13427d5a241792c306bb60`。先定义一次命令，然后把表尾的 `get` 和键接在 `ath` 之后。例如：

```bash
ath() { bash "$HOME/athanor/b300kb/tools/query.sh" "$@"; }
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

### FFMA 的活动 warp、独立累加器和共跑

原机为 ATH 的 GPU1。各行都用满 32 lane，计热循环，表中的 op/cyc/SM 采用原探针的操作计数。block 启动了多少线程和实际有多少 warp 做 FFMA 需分开读。

| 调度条件 | FFMA 一侧的实测 | 源行 |
|---|---|---|
| <a id="ffma-9616cb27"></a>32 threads，warp 0 在 scheduler 0 上单跑，mask `0x1`；16 个独立累加器，6,144 轮 | 15.996 op/cyc/SM；2.0005 cyc/unit/warp；原 SASS 回边含 16 条 FFMA | `get c:compute_units_ext/9616cb27` |
| <a id="ffma-8c5f18bd"></a>160 threads，warp 0、4 都在 scheduler 0，mask `0x11`；8 个独立累加器，12,288 轮 | 17.064 op/cyc/SM；3.7505 cyc/unit/warp。相对上一行还同时改变了累加器数 | `get c:compute_units_ext/8c5f18bd` |
| <a id="ffma-88cc8ec2"></a>128 threads，8 个累加器；FFMA 在 warp 0，与另外三个 scheduler 上的 IMAD 共跑（mask A/B 为 `0x1/0xe`） | FFMA 单跑及共跑均为 2.8755 cyc/unit、11.129 op/cyc/SM；共跑 IMAD 一侧为 29.534 op/cyc/SM | `get c:compute_units_ext/88cc8ec2` |

<a id="units-hfma2"></a>

### HFMA2 中的一个 op 含几个元素？

这里是 GPU1 的 FP16×2 数据。一个线程操作可以处理两个元素；与 FFMA 共跑时，要从对应 warp 子集的计时窗取数。

| 实际工作与原 phase | 原计数与分母 | 源行 |
|---|---|---|
| <a id="hfma2-38bcb409"></a>`chain`，32 threads、1 个满 warp，8 条独立链、每链长度 1，12,288 轮 | 7.757 op/cyc/SM，15.514 elem/cyc/SM；4.1254 cyc/unit/warp | `get c:compute_units_ext/38bcb409` |
| <a id="hfma2-f6ec7879"></a>`sched`，相同 block、mask `0x1`、8 个独立累加器，warp 0 放在 scheduler 0，12,288 轮 | 同样为 7.757 op/cyc/SM、15.514 elem/cyc/SM。两个 phase 各有原行，同值只展示各自实验目的，独立采样身份未证 | `get c:compute_units_ext/f6ec7879` |
| <a id="hfma2-1696571b"></a>`coex`，512 threads，HFMA2 的 warp 4/8/12 都在 scheduler 0、mask `0x1110`，与 FFMA 的 warp 0 共跑；两侧各 8 累加器 | HFMA2 单跑 8.6274、共跑 12.3764 cyc/unit，后者约为前者 1.435 倍；共跑 7.757 op/cyc/SM，此格未报 elem/cyc/SM | `get c:compute_units_ext/1696571b` |

<a id="mma-issue"></a>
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
