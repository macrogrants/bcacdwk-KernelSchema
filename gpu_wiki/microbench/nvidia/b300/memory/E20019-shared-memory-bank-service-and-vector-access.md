# E20019 shared 访存的 bank、宽度与服务率

m8n8.x1、b16、单 warp 的 ldmatrix 返回值驱动下一行地址时为 39.54 cyc。shared 的广播、同 bank 不同字和每 lane 宽读要分别检查；一个 warp 请求拆成多个事务也会增加指令工作。

**改变 lane 到行/列的映射怎样区别 bank conflict、广播和向量负载？**

对一次全 warp 标量读，先按 4 B word 编号、再在各 bank 内去重。32 个 lane 读同一个 word 可广播，同行距 32 的列读则把 32 个不同 word 送到同一 bank。末尾的标量 stride=32 工况给出 31 个额外 bank conflicts、32 路服务和 1 条 shared load；每 lane 8/16 B 的向量访问还要考虑指令如何拆为请求。[Python 地址枚举](../../../../examples/memory/warp_addresses.py) · [H100 shared 转置和 padding 的计算](../../h100/E21101-warp-address-sectors-and-shared-memory-banks.md#shared-bank-padding)

<a id="service-and-layout"></a>

## rates 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 速率 / 带宽 / smem read | 128.0 B/cyc/SM 实测 | 每个 warp 独占 shared 区段，地址随迭代旋转，结果写入 global sink；16 个 warp、每个至少 2 路独立操作（ILP≥2）时达到此速率 |
| 速率 / 带宽 / smem write | 111.0 B/cyc/SM 实测 | workload=[warp 聚合] |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 带宽 / 速率 / 带宽 / smem read | 128.0 B/cyc/SM 未确定 / 程序/模型引用，代码/跨架构表 |
| 带宽 / 速率 / 带宽 / smem write | 111.0 B/cyc/SM 未确定 / 程序/模型引用，代码/跨架构表 |

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| `smem_bandwidth.conflict_penalty.curve` | 0→62.6，1→62.3，2→32.0，3→16.0 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |
| `smem_bandwidth.ldmatrix.by_shape.curve` | 0→123.8，1→242.6，2→255.7，3→255.6 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |
| `smem_bandwidth.ldmatrix.warp_scaling.curve` | 0→65.0，1→130.0，2→250.0，3→256.3，4→255.6 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |
| `smem_bandwidth.peak_by_access_width.by_width` | 0→62.6，1→128.3，2→173.7 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |
| `smem_bandwidth.store.peak_Bpcyc_per_sm.by_width` | 0→32.0，1→108.6 | 单位 B/cyc/SM · 未确定 |
| `smem_bandwidth.warp_scaling.curve` | 0→11.1，1→22.1，2→44.3，3→52.5，4→62.8 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |

单位、来源与测量轴：单位 B/cyc/SM · 未确定。

| 曲线 | 返回下标 → 原值 |
| --- | --- |
| `smem_read_ceiling.curve.items` | 0→8.0，1→30.3，2→32.0，3→115.6，4→124.7，5→127.9 |
| `smem_read_ceiling.curve.items` | 6→124.0，7→127.8，8→128.0，9→127.9 |
| `smem_read_ceiling.ldmatrix_same_ceiling.curve.items` | 0→9.7，1→33.8，2→127.9，3→122.2，4→127.9，5→127.9 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| shared 带宽 / bank limit scope correction | 128 B/cyc 适用于标量 b32 的重放粒度，宽访问需用自己的上限。 实测 | — |
| shared 带宽 / conflict penalty / closed form | 吞吐取指令限额与 bank 带宽除以冲突路数两者的较小值。 实测 | gpu=[cc10.3, GPU3, GPU4]，toolkit=[driver=580.105.08, nvcc=13.2.51]，workload=[ILP=8, warp 饱和, NREP=3000, NREP=6000, warp 扫描一致到]，probe=[smem_bw_probe] |
| shared 带宽 / conflict penalty / deep conflict unstable | 无单标量，未确定 | gpu=[GPU3, GPU4]，timing=[min-of-5, ncu] |
| shared 带宽 / ldmatrix / peak Bpcyc per sm | 255.7 B/cyc/SM 实测 | gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，workload=[ILP=8,, NREP=3000]，probe=[smem_bw2_probe] |
| shared 带宽 / ldmatrix / transpose is free | True 实测 | gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，workload=[ILP=8,, NREP=3000]，probe=[smem_bw2_probe] |
| shared 带宽 / store / read write asymmetry | 1.6 x 实测 | gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，workload=[ILP=8,, NREP=3000]，probe=[smem_bw2_probe] |
| shared 带宽 / swizzle recovery | 15.6 x 实测 | gpu=[cc10.3, GPU3, GPU4]，toolkit=[driver=580.105.08, nvcc=13.2.51]，workload=[ILP=8, warp 饱和, NREP=3000, NREP=6000, warp 扫描一致到]，probe=[smem_bw_probe] |
| smem layout / bank geometry | 共享内存按 32 bank、4 B/bank 编址。 实测 | probe=[smem_bw_probe]，dimensions=[32×4] |
| smem_layout.descriptor_swizzle_modes · /value/0 · smem layout / descriptor swizzle modes | none/INTER 未确定 | — |
| smem_layout.descriptor_swizzle_modes · /value/1 · smem layout / descriptor swizzle modes | SW32 未确定 | — |
| smem_layout.descriptor_swizzle_modes · /value/2 · smem layout / descriptor swizzle modes | SW64 未确定 | — |
| smem_layout.descriptor_swizzle_modes · /value/3 · smem layout / descriptor swizzle modes | SW128 未确定 | — |
| smem layout / xor swizzle / perf consequence | 此探针的 XOR 布局使吞吐恢复到无冲突对照。 未确定 | probe=[smem_bw_probe]，dimensions=[62.4 B] |
| smem read ceiling | 128.0 B/cyc/SM 实测 | workload=[warp 独占, warp 1..16, ILP 1..8, NACC 4..64, warp 计时的最大值作分母]，probe=[smem_fp32_probe]，dimensions=[4KB] |
| smem read ceiling / ldmatrix same ceiling | 128.0 B/cyc/SM 实测 | workload=[warp 独占, warp 1..16, ILP 1..8, NACC 4..64, warp 计时的最大值作分母]，probe=[smem_fp32_probe]，dimensions=[4KB] |
| smem read ceiling / ldmatrix same ceiling / 曲线 / items[6] | 128.0 B/cyc/SM 未确定 | — |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| 交叉测量 | 聚合 L1 请求的 745 B/cyc/SM、单 warp 共享读的约 86–91 B/cyc 具有不同计数范围。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / shared / smem read bw bytes per cycle per sm | 90.7 实测 | — |

<a id="on-chip-service"></a>

## 显存与带宽

Moral 与 CycleScope 都给 7,680 bit 内存接口和 132,644,864 B L2，即 126.5 MiB。 历史规格则写 4,096 bit、126 MB。 缺旧值的实物、精确 L2 口径或另一 SKU 证据。 不据此重命名历史卡。

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B300 | L2 Cache | Value = 126 MB | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications，旧 MB 与 132644864 B 的设备字段单位不同，后者为 126.5 MiB。 |
| B300 | Register File per SM | Value = 256 KB | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| B300 | L1 | Shared Memory per SM / Value = Not published on the cited DGX B300 product page，query the CUDA device attribute at runtime instead of reusing SM120's 128 KB value B, KB | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| B300 | Total Register File | Value = 40,960 KB | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| Blackwell Ultra / SM103 | Register File per SM | Value = 256 KB | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units，Core constraint for register pressure and occupancy |
| Blackwell Ultra / SM103 | Max Registers per Thread | Value = 255 | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units，Register spill threshold |
| Blackwell Ultra / SM103 | L1 | Shared Memory per SM / Value = Verify with the CUDA device attributes for the deployed B300 | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units，The cited SM100 and SM120 limits must not be silently reused for SM103 |
| B300 | TMEM | SM103 (B300 Blackwell Ultra) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra / SM103 | Shared Memory | Size = Runtime-reported SM103 value，Bandwidth/Latency = High throughput Bandwidth/Latency | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy，Query capacity before selecting pipeline depth |
| Blackwell Ultra / SM103 | L1/TEX Cache | Size = Shares physical SRAM with Shared Memory，Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy，Automatic caching of global loads |
| Blackwell Ultra / SM103 | L2 Cache | Size = 126 MB，Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy，Very large L2 benefits working set locality |

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| CC 10.x | 每 SM 与每 block 均最多 64 K × 32-bit 寄存器，每线程最多 255。 SM 共享内存 228 KB，单 block 227 KB，bank 32，统一数据缓存 256 KB，可配置 SMEM carveout。 32-bit 寄存器，KB，bank 数 | CC 10.x，原厂架构资源上限，#compute-capabilities-table-memory-information-per-compute-capability，#compute-capabilities-table-shared-memory-capacity-per-compute-capability |

Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致，设备级字段

**实机报告或工作负载**

| NCU 设备字段 | 报告值 |
| --- | --- |
| device__attribute_global_l1_cache_supported | 1.00 CSV 单位行为空 |
| device__attribute_l2s_count | 192.00 CSV 单位行为空 |
| device__attribute_local_l1_cache_supported | 1.00 CSV 单位行为空 |
| device__attribute_num_l2s_per_fbp | 12.00 CSV 单位行为空 |

适用范围：b300，arch=blackwell-ultra，sm_arch=sm_103，cc=10.3

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| shared_memory_kb_per_sm | None KB/SM |
| shared_memory_kb_per_sm | 源缺，部署时查询设备属性 KB/SM |

<a id="shared-vector"></a>

## 向量 shared 访问

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| paired isolated SMEM read | ~128 B/clk/SM | B300 / SM103a · grid.x=设备 SM 数，256 threads/CTA，50,000 iterations，16 interleaved steps/iteration，clock64 热循环，以最慢 CTA 的 cycles 为分母，uint4/active lane，独立 SMEM 为实传字节，SHFL 32-bit×32 为 useful，REDUX 折算 input。 paired 的 r4 每 step 四条归约。 · 作者独立/混跑吞吐，无依赖延迟 |
| paired isolated SMEM write | ~112 B/clk/SM | B300 / SM103a · grid.x=设备 SM 数，256 threads/CTA，50,000 iterations，16 interleaved steps/iteration，clock64 热循环，以最慢 CTA 的 cycles 为分母，uint4/active lane，独立 SMEM 为实传字节，SHFL 32-bit×32 为 useful，REDUX 折算 input。 paired 的 r4 每 step 四条归约。 · 作者独立/混跑吞吐，无依赖延迟 |

<a id="vector-issue-and-dependencies"></a>

## vector issue and dependencies

此例的加载是 LDS.128，回边含地址运算和 FADD 消费，整段循环时间包括这些指令。 该工况的静态回边为 131 条，其中包括 `FADD ×80, IADD3 ×11, LDS.128 ×16, LOP3.LUT ×16, MOV ×1, VIADD ×4`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=LSU(shared)，被测指令=LD_SHARED_V4，格式=b32x4，谓词=all-32-lane，GPU=1。

固定条件：未给定计时起止，实测，LD_SHARED_V4，独立累加器=8，依赖=all-independent，阶段=coex。

同一格的值依表头顺序排列。 — 表示该工况未给此项。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| LD_SHARED_V4 · 混合负载 · 线程=512，掩码=0x1110，活动 warp=[4, 8, 12]，调度器=[0]，共跑=with FFMA (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 2.772 / 34.6378 / 27.2061；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 34.6378 / 1.273163003885158 / 1.0026284712963316；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.2698253045208694 / 3.529 / 2.772；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 0.818 / 0.8912359550561797 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 512；全块寄存器 (reg32) = 20480 |
| LD_SHARED_V4 · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with DADD-depchain(neutral) (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 1.219 / 26.2504 / 26.2504；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 26.2504 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 1.219 / 1.219；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.723871733966746 | 每线程寄存器 (reg32/thread) = 33；每块线程数 (count) = 128；全块寄存器 (reg32) = 4224 |
| LD_SHARED_V4 · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with FFMA (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 1.59 / 20.1256 / 20.1256；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 20.1256 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 1.59 / 1.59；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.0476190476190477 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 128；全块寄存器 (reg32) = 5120 |
| LD_SHARED_V4 · 混合负载 · 线程=128，掩码=0xe，活动 warp=[1, 2, 3]，调度器=[1, 2, 3]，共跑=with FFMA (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 4.738 / 20.2604 / 20.2602；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 20.2604 / 1.000009871570863 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.000009871570863 / 4.738 / 4.738；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 0.999 / 1.4257345673465722 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 128；全块寄存器 (reg32) = 5120 |

固定条件：未给定计时起止，共跑=exclusive，阶段=ilp。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=16，依赖=all-independent | 操作率=6.263 op/cyc/SM，元素率=25.051 elem/cyc/SM，单 warp 占用=20.4386 cyc/unit/warp，回边均摊=2.4963 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 128；全块寄存器 (reg32) = 5120；回边指令数 (条) = 131；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, FADD×80, IADD3×11, LDS.128×16, LOP3.LUT×16, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×4 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=16，依赖=all-independent | 操作率=1.684 op/cyc/SM，元素率=6.737 elem/cyc/SM，单 warp 占用=19.0007 cyc/unit/warp，回边均摊=2.3207 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 32；全块寄存器 (reg32) = 1280；回边指令数 (条) = 131；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, FADD×80, IADD3×11, LDS.128×16, LOP3.LUT×16, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×4 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=8，依赖=all-independent | 操作率=2.667 op/cyc/SM，元素率=10.666 elem/cyc/SM，单 warp 占用=24.0005 cyc/unit/warp，回边均摊=2.8657 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 33；每块线程数 (count) = 64；全块寄存器 (reg32) = 2112；回边指令数 (条) = 67；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FADD×40, IADD3×3, LDS.128×8, LOP3.LUT×8, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×4 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=32，依赖=all-independent | 操作率=1.848 op/cyc/SM，元素率=7.393 elem/cyc/SM，单 warp 占用=17.3136 cyc/unit/warp，回边均摊=2.1146 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 56；每块线程数 (count) = 32；全块寄存器 (reg32) = 1792；回边指令数 (条) = 262；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FADD×160, IADD3×30, LDS.128×32, LEA×1, LOP3.LUT×32, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, USHF.L.U32×1 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率=1.049 op/cyc/SM，元素率=4.197 elem/cyc/SM，单 warp 占用=61.0005 cyc/unit/warp，回边均摊=5.5455 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 64；全块寄存器 (reg32) = 1472；回边指令数 (条) = 11；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FADD×5, LDS.128×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=2，依赖=all-independent | 操作率=3.555 op/cyc/SM，元素率=14.222 elem/cyc/SM，单 warp 占用=36.0008 cyc/unit/warp，回边均摊=3.7896 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 128；全块寄存器 (reg32) = 3072；回边指令数 (条) = 19；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, FADD×10, IMAD.MOV.U32×1, LDS.128×2, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=2，依赖=all-independent | 操作率=1.778 op/cyc/SM，元素率=7.111 elem/cyc/SM，单 warp 占用=36.0005 cyc/unit/warp，回边均摊=3.7895 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 64；全块寄存器 (reg32) = 1536；回边指令数 (条) = 19；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, FADD×10, IMAD.MOV.U32×1, LDS.128×2, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率=5.333 op/cyc/SM，元素率=21.333 elem/cyc/SM，单 warp 占用=24.0009 cyc/unit/warp，回边均摊=2.8658 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 33；每块线程数 (count) = 128；全块寄存器 (reg32) = 4224；回边指令数 (条) = 67；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FADD×40, IADD3×3, LDS.128×8, LOP3.LUT×8, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×4 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率=1.384 op/cyc/SM，元素率=5.535 elem/cyc/SM，单 warp 占用=23.1254 cyc/unit/warp，回边均摊=2.7612 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 33；每块线程数 (count) = 32；全块寄存器 (reg32) = 1056；回边指令数 (条) = 67；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FADD×40, IADD3×3, LDS.128×8, LOP3.LUT×8, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×4 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=256，掩码=0xff，活动 warp=[0…7]，调度器=[0, 1, 2, 3]，独立累加器=2，依赖=all-independent | 操作率=6.481 op/cyc/SM，元素率=25.923 elem/cyc/SM，单 warp 占用=39.5009 cyc/unit/warp，回边均摊=4.158 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 256；全块寄存器 (reg32) = 6144；回边指令数 (条) = 19；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, FADD×10, IMAD.MOV.U32×1, LDS.128×2, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=1，依赖=single-chain | 操作率=2.098 op/cyc/SM，元素率=8.393 elem/cyc/SM，单 warp 占用=61.0006 cyc/unit/warp，回边均摊=5.5455 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 128；全块寄存器 (reg32) = 2944；回边指令数 (条) = 11；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FADD×5, LDS.128×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=16，依赖=all-independent | 操作率=3.23 op/cyc/SM，元素率=12.921 elem/cyc/SM，单 warp 占用=19.813 cyc/unit/warp，回边均摊=2.4199 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 64；全块寄存器 (reg32) = 2560；回边指令数 (条) = 131；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, FADD×80, IADD3×11, LDS.128×16, LOP3.LUT×16, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×4 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=256，掩码=0xff，活动 warp=[0…7]，调度器=[0, 1, 2, 3]，独立累加器=1，依赖=single-chain | 操作率=3.938 op/cyc/SM，元素率=15.754 elem/cyc/SM，单 warp 占用=65.0007 cyc/unit/warp，回边均摊=5.9092 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 256；全块寄存器 (reg32) = 5888；回边指令数 (条) = 11；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FADD×5, LDS.128×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=2，依赖=all-independent | 操作率=0.901 op/cyc/SM，元素率=3.606 elem/cyc/SM，单 warp 占用=35.5004 cyc/unit/warp，回边均摊=3.7369 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 32；全块寄存器 (reg32) = 768；回边指令数 (条) = 19；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, FADD×10, IMAD.MOV.U32×1, LDS.128×2, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=4，依赖=all-independent | 操作率=2.695 op/cyc/SM，元素率=10.779 elem/cyc/SM，单 warp 占用=23.7505 cyc/unit/warp，回边均摊=2.7143 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 31；每块线程数 (count) = 64；全块寄存器 (reg32) = 1984；回边指令数 (条) = 35；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, FADD×20, IADD3×1, IMAD.MOV.U32×1, LDS.128×4, LOP3.LUT×4, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×2 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率=1.376 op/cyc/SM，元素率=5.505 elem/cyc/SM，单 warp 占用=23.2504 cyc/unit/warp，回边均摊=2.6572 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 31；每块线程数 (count) = 32；全块寄存器 (reg32) = 992；回边指令数 (条) = 35；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, FADD×20, IADD3×1, IMAD.MOV.U32×1, LDS.128×4, LOP3.LUT×4, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×2 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 126；每块线程数 (count) = 32；全块寄存器 (reg32) = 4032；回边指令数 (条) = 326；回边目标指令 (条) = 32；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×224, IADD3×30, LDS.128×32, LEA×1, LOP3.LUT×32, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, USHF.L.U32×1；未通过回边目标指令核对 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 126；每块线程数 (count) = 64；全块寄存器 (reg32) = 8064；回边指令数 (条) = 326；回边目标指令 (条) = 32；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×224, IADD3×30, LDS.128×32, LEA×1, LOP3.LUT×32, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, USHF.L.U32×1；未通过回边目标指令核对 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 126；每块线程数 (count) = 128；全块寄存器 (reg32) = 16128；回边指令数 (条) = 326；回边目标指令 (条) = 32；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×224, IADD3×30, LDS.128×32, LEA×1, LOP3.LUT×32, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, USHF.L.U32×1；未通过回边目标指令核对 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=256，掩码=0xff，活动 warp=[0…7]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 126；每块线程数 (count) = 256；全块寄存器 (reg32) = 32256；回边指令数 (条) = 326；回边目标指令 (条) = 32；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×224, IADD3×30, LDS.128×32, LEA×1, LOP3.LUT×32, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, USHF.L.U32×1；未通过回边目标指令核对 |
| LD_SHARED_V4 · 独立累加器数扫描 · LD_SHARED_V4 · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=512，掩码=0xffff，活动 warp=[0…15]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 126；每块线程数 (count) = 512；全块寄存器 (reg32) = 64512；回边指令数 (条) = 326；回边目标指令 (条) = 32；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×224, IADD3×30, LDS.128×32, LEA×1, LOP3.LUT×32, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, USHF.L.U32×1；未通过回边目标指令核对 |

固定条件：未给定计时起止，阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻，LD_SHARED_V4，共跑=exclusive，阶段=table。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| LD_SHARED_V4 · 汇总工况 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 126；每块线程数 (count) = 128；全块寄存器 (reg32) = 16128；回边指令数 (条) = 326；回边目标指令 (条) = 32；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×224, IADD3×30, LDS.128×32, LEA×1, LOP3.LUT×32, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, USHF.L.U32×1；未通过回边目标指令核对 |
| LD_SHARED_V4 · 汇总工况 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 依赖链斜率=4.3131 cyc/op，循环截距=56.315 cyc，拟合 R²=0.99779 R²，依赖长度4→73.0104 cyc/iter，依赖长度8→89.0104 cyc/iter，依赖长度16→129.0112 cyc/iter，依赖长度32→193.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 32；全块寄存器 (reg32) = 736；回边指令数 (条) = 73；回边目标指令 (条) = 1；期望目标指令 (条) = 32；静态回边：BRA.U×1, FADD×67, IADD3×1, LDS.128×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1；未通过回边目标指令核对 |
| LD_SHARED_V4 · 汇总工况 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 独立链斜率=4.9849 cyc/warp-instr，拟合截距=231.726 cyc，拟合 R²=0.54115 R²，独立累加器8→185.0032 cyc/iter，独立累加器16→304.0064 cyc/iter，独立累加器32→554.0128 cyc/iter，独立累加器64→482.0672 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 126；每块线程数 (count) = 32；全块寄存器 (reg32) = 4032；回边指令数 (条) = 326；回边目标指令 (条) = 32；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×224, IADD3×30, LDS.128×32, LEA×1, LOP3.LUT×32, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, USHF.L.U32×1；未通过回边目标指令核对 |

共同值：启动资源/spill_bytes = 0 B。

<a id="vector-issue-and-dependencies-missing-fields"></a>

## vector issue and dependencies · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| LD_SHARED_V4 | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed 为 null | 4 |
| LD_SHARED_V4 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 16 |
| LD_SHARED_V4 | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 8 |

<a id="smem-bank-conditions"></a>

## smem bank · 测量与输入条件

按 lane 的地址、bank 映射和每个 lane 的读写宽度区分冲突度，LDSM 的静态证据不能给出未采的冲突计数。

共同输入：稀疏性=dense。

固定条件：工况未给具体计时边界。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| ldmatrix.m8n8.x1(LDSM.16.M88) · ["LDSM.16.M88"] · SMEM→reg(matrix) / SMEM / load / default，实测 · warp=1，shape=m8n8，x=1，格式=b16(matrix)，访问模式=dependency-chain(loaded data feeds next row addr)，对齐=natural，执行单元=LSU | 返回延迟 (cyc) = 39.54 | — |
| ldmatrix.m8n8.x2 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88"] · SMEM→reg / SMEM / load / default，实测(SASS static)，conflict-metric N/A for LDSM，涉及冲突/重放，按银行冲突、进程级 wavefront、宽度、布局和并发区分。 工程中读写/归约混跑是另一窗口。 CycleScope /r2/r2b · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=1，格式=b16(matrix)，访问模式=2x 8x8 b16 matrix，对齐=2B，执行单元=LSU(shared) | 事务大小 (B) = 64 | — |
| ld.shared.b32 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=2，格式=b32，访问模式=stride S=2 (bank=(tid*2)%32)，对齐=4B，执行单元=LSU(shared) | 事务大小 (B) = 128；conflict/bank_conflicts (count) = 1.0；conflict/N_way_replay (ratio) = 2.0；conflict/shared_ld_inst (count) = 1.0 | — |
| ldmatrix.m8n8.x1 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88"] · SMEM→reg / SMEM / load / default，实测(SASS static)，conflict-metric N/A for LDSM，涉及冲突/重放，按银行冲突、进程级 wavefront、宽度、布局和并发区分。 工程中读写/归约混跑是另一窗口。 CycleScope /r2/r2b · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=1，格式=b16(matrix)，访问模式=8x8 b16 matrix load，对齐=2B，执行单元=LSU(shared) | 事务大小 (B) = 64 | — |
| ld.shared.b32 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测，涉及冲突/重放 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=1，格式=b32，访问模式=stride S=1 (bank=(tid*1)%32)，对齐=4B，执行单元=LSU(shared) | 事务大小 (B) = 128；conflict/bank_conflicts (count) = 0.0；conflict/N_way_replay (ratio) = 1.0；conflict/shared_ld_inst (count) = 1.0 | — |
| ld.shared.b32 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=4，格式=b32，访问模式=stride S=4 (bank=(tid*4)%32)，对齐=4B，执行单元=LSU(shared) | 事务大小 (B) = 128；conflict/bank_conflicts (count) = 3.0；conflict/N_way_replay (ratio) = 4.0；conflict/shared_ld_inst (count) = 1.0 | — |
| ld.shared.b32(XOR-swizzle) · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测，涉及冲突/重放 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=2，格式=b32，访问模式=stride2 + XOR swizzle，对齐=4B，执行单元=LSU(shared) | 事务大小 (B) = 128；conflict/bank_conflicts (count) = 0.0；conflict/N_way_replay (ratio) = 1.0；conflict/shared_ld_inst (count) = 1.0 | — |
| ld.shared.v4.b32 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测，涉及冲突/重放 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=1，格式=b128，访问模式=contiguous 128-bit (4-phase)，对齐=16B，执行单元=LSU(shared) | 事务大小 (B) = 512；conflict/bank_conflicts (count) = 3.0；conflict/N_way_replay (ratio) = 4.0；conflict/shared_ld_inst (count) = 1.0 | — |
| ld.shared.b32 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=16，格式=b32，访问模式=stride S=16 (bank=(tid*16)%32)，对齐=4B，执行单元=LSU(shared) | 事务大小 (B) = 128；conflict/bank_conflicts (count) = 15.0；conflict/N_way_replay (ratio) = 16.0；conflict/shared_ld_inst (count) = 1.0 | — |
| ld.shared.b32 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=8，格式=b32，访问模式=stride S=8 (bank=(tid*8)%32)，对齐=4B，执行单元=LSU(shared) | 事务大小 (B) = 128；conflict/bank_conflicts (count) = 7.0；conflict/N_way_replay (ratio) = 8.0；conflict/shared_ld_inst (count) = 1.0 | — |
| ld.shared.v2.b32 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=1，格式=b64，访问模式=contiguous 64-bit (2-phase)，对齐=8B，执行单元=LSU(shared) | 事务大小 (B) = 256；conflict/bank_conflicts (count) = 0.0；conflict/N_way_replay (ratio) = 1.0；conflict/shared_ld_inst (count) = 1.0 | — |
| ldmatrix.m8n8.x4 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88"] · SMEM→reg / SMEM / load / default，实测(SASS static)，conflict-metric N/A for LDSM，涉及冲突/重放，按银行冲突、进程级 wavefront、宽度、布局和并发区分。 工程中读写/归约混跑是另一窗口。 CycleScope /r2/r2b · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=1，格式=b16(matrix)，访问模式=4x 8x8 b16 matrix，对齐=2B，执行单元=LSU(shared) | 事务大小 (B) = 64 | — |
| ld.shared.b32(XOR-swizzle) · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测，涉及冲突/重放 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=32，格式=b32，访问模式=stride32 + XOR swizzle on bank bits，对齐=4B，执行单元=LSU(shared) | 事务大小 (B) = 128；conflict/bank_conflicts (count) = 0.0；conflict/N_way_replay (ratio) = 1.0；conflict/shared_ld_inst (count) = 1.0 | — |
| ld.shared.b32 · ["LDSM.16.M88.4","LDSM.16.M88.2","LDSM.16.M88","LDS","LDS.64"] · SMEM→reg / SMEM / load / default，实测 · 活动 warp=1，lanes=32，smem_words=8192，elem_stride=32，格式=b32，访问模式=stride S=32 (bank=(tid*32)%32)，对齐=4B，执行单元=LSU(shared) | 事务大小 (B) = 128；conflict/bank_conflicts (count) = 31.0；conflict/N_way_replay (ratio) = 32.0；conflict/shared_ld_inst (count) = 1.0 | — |

状态：核验。 执行条件或工况未给的量：sass/measured_shared_ld_inst=1.0 counter native count。

<a id="smem-bank-missing-fields"></a>

## smem bank · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| ldmatrix.m8n8.x1(LDSM.16.M88) | bw_gbps、conflict、occupancy_pct、sector_util_pct、txn_bytes 为 null | 1 |
| ldmatrix.m8n8.x2、ld.shared.b32、ldmatrix.m8n8.x1、ld.shared.b32(XOR-swizzle)、ld.shared.v4.b32、ld.shared.v2.b32、ldmatrix.m8n8.x4 | bw_gbps、latency_cyc、occupancy_pct、sector_util_pct 为 null | 13 |

[同段 TMA 写、cp.async、tcgen05.cp 对 ld.shared 的影响](../scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#tma-vs-lsu)

[独立 shared 的动态申请、访问足迹和最慢 CTA 分母](../arithmetic/E20001-warp-reduction-latency-and-throughput.md#conditions)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [TMEM 与寄存器之间的读写及等待](../tensor/E20006-tensor-memory-load-store-and-wait.md#store-issue)
