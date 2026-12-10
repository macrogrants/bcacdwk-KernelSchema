# E40006　占用预算、周期和计数归一化

理论驻留按各资源独立截断，取最紧的块数上界并校核分配粒度。B300 上两个 FlashKDA 实例均为 256 线程、8,192 B 静态 shared、0 B 动态 shared；每线程 128/40 个寄存器时，occupancy API 返回 2/6 CTA/SM，与每 SM 65,536 个 32 位寄存器的粗算一致。实际活跃 warp 仍须从该次 launch 的时间序列或 action 计数判断。

适用条件：Nsight Compute `2025.4.0.0`、B300 SM103（Antonio Moral 的 GB300 microbench 研究）；判读须核对 rollup、单位及采样所属实例。

<a id="measurement"></a>

## 测量与判读

计数后缀 `.sum`、`.avg`、`.min`、`.max` 聚合不同硬件实例。`pct_of_peak_sustained_active` 以活跃周期作分母，`elapsed` 包含整个测窗。`gpu__time_duration.sum` 与字节必须取自同一 action，SM 周期须保留对应 clock domain。

<a id="occupancy"></a>

## 理论可驻留与实际活跃分别查哪里

本组报告均带 `sm__maximum_warps_per_active_cycle_pct`（按 launch 资源算出的理论 occupancy），而实际活跃 warp 占比需查 `sm__warps_active.avg.pct_of_peak_sustained_active`——这批报告均缺该项。若模型预测为 `0 CTA/SM`，另须核对该 kernel 的分配粒度、动态 shared 与 launch 返回状态。

<a id="scheduler"></a>

## eligible warps 很少时，怎样判断 SMSP 的发射空泡？

Nsight Compute **2025.4.0.0 build 36690805** 的 GB110 字典与 Scheduler Statistics section 使用以下两个 SMSP 级 metric（`.avg` 跨子单元实例聚合）：

| 完整 metric | 该版单位 | 同一 action 上回答的问题 |
| --- | --- | --- |
| `smsp__warps_eligible.avg.per_cycle_active` | warp | 累计可发射 warp 数，以 SMSP 的活跃周期归一。反映每个调度器每活跃周期平均有几个候选。 |
| `smsp__issue_active.avg.pct_of_peak_sustained_active` | % | 计实际发射指令的周期，按活跃周期的持续峰值归一。section 将它列为 One or More Eligible；低值表示发射槽利用率低。 |

若候选数与 issue 百分比同时偏低，下一步查同窗等待原因。理论 occupancy 只给驻留上限，这两个平均量也无法指明哪一拍或哪个 PC 因 barrier 空转。随文 34 个 B300 action 对这两项均为 **0/34 携带**，须重新采集才能判断发射情况。[逐 PC 采样所需字段](E40007-pc-correlation-and-source-lines.md#measurement)

前两条命令可离线核对本版字典；后三条是新采集模板（将 `my_kernel` 与 `./application` 替换为目标核与程序，在具计数器权限的 B300 上取同一 range/action 的两列）：

```sh
ncu --version
ncu --query-metrics-mode suffix --chips gb110 --metrics smsp__warps_eligible,smsp__issue_active --csv
m=smsp__warps_eligible.avg.per_cycle_active,smsp__issue_active.avg.pct_of_peak_sustained_active
ncu --kernel-name my_kernel --launch-count 1 --metrics "$m" --export sched ./application
ncu --import sched.ncu-rep --page raw --csv --print-units base
```

<a id="identities"></a>

## 怎样逆查每个工况

同一 campaign 内各存在两份 `00` 和两份 `01`。定位顺序为：**先选完整路径 `campaign-N/ncu/<完整 stem>.ncu-rep`，再核文件内的 range/action、核名与几何**。C1/C2/C3 各含 6 份 copy、2 份 UMMA：例如 `C2-copy01` 对应 `campaign-2` 的 `01_tma_s2_bif16`（16 regs/thread），`C2-umma01` 对应同目录 `01_umma_2sm_n256_d256`（54 regs/thread），二者均为 range 0 / action 0、寄存器实例 ID 也同为 0。`G-00` 至 `G-08` 位于独立的 `gemm-profile-hot` 目录，`G-cal` 为同目录的 `calibration_tma_stream`。[24 次启动的完整文件名、SHA-256、核名与原始计数](E40006-campaign-actions.tsv) · [G 组输入和计时窗](E40001-gemm-action-bandwidth.md#gemm-hot)

附表单位约定：`grid.x` 与 `cluster.x` 计 CTA，`block.x` 计线程；寄存器按每线程，shared 按 B/CTA，理论 warp 占用按百分比；duration 用 ns，DRAM read/write 用 B，时钟用 cycle/s，`NA` 表示该 action 未采。例如 `C1-copy00` 为 `(17,226,318,080 + 5,102,848) B / 5,534,048 ns = 3,113.710 GB/s`（缺平均 SM 时钟）；`C1-umma00` 的平均 SM 时钟 2.019173 GHz 与各 SM 合计 298.837558 GHz 属另一个 17,288,384 ns 的 action（缺读写字节）。PC、SASS 与动态指令次数须另查对应函数与采样字段。[研究版本与测量资料](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38)

<a id="resources"></a>

## 报告的 53 个寄存器怎样对应 56 个已分配寄存器

`registers_per_thread` 与 `allocated` 分属两列：硬件按粒度向 warp/CTA 分配资源。六个 persistent BF16 工况均为 53/56 regs/thread，动态 shared 229,632 B/block，加 driver 预留后实际分配 230,656 B/block。此条件下两种 tile 用时不同，不能只用寄存器数解释差异。下表将完整资源元组相同的报告合并列示：

<a id="detail-6"></a>

| 报告（相同字段值合并列示） | 请求/分配寄存器每线程 | 动态 / 静态 / driver 预留 B/block | 实际分配 B/block |
| --- | --- | --- | --- |
| C1-copy01、C1-copy02、C1-copy05、C2-copy01、C2-copy02、C2-copy05、C3-copy01、C3-copy02、C3-copy05、G-cal | 16 / 16 | 116864 / 0 / 1024 | 117888 |
| C1-copy03、C2-copy03、C3-copy03 | 23 / 24 | 116864 / 0 / 1024 | 117888 |
| G-02、G-05 | 255 / 256 | 205120 / 0 / 1024 | 206208 |
| G-08 | 255 / 256 | 213288 / 0 / 1024 | 214400 |
| C1-copy04、C2-copy04、C3-copy04 | 26 / 32 | 116864 / 0 / 1024 | 117888 |
| C1-copy00、C2-copy00、C3-copy00 | 32 / 32 | 116864 / 0 / 1024 | 117888 |
| G-00、G-01、G-03、G-04、G-06、G-07 | 53 / 56 | 229632 / 0 / 1024 | 230656 |
| C1-umma01、C2-umma01、C3-umma01 | 54 / 56 | 8192 / 128 / 1024 | 9344 |
| C1-umma00、C2-umma00、C3-umma00 | 56 / 56 | 12288 / 128 / 1024 | 13440 |

<a id="limits"></a>

## 哪些资源先限制 block 驻留，怎样与实际活跃 warp 区分

同一 launch 对 barrier、block 上限、寄存器、shared、warp 容量各算一个允许驻留的 block 数，取最小值定位理论限制。其后两列为理论每 SM/SMSP 的 warp 和理论百分比，实际 achieved occupancy 仍需另外采键。单/双 SM 的 UMMA probe 有意只发 1 或 2 CTA；显示的 waves/SM 经 raw 四舍五入后可能接近零。

<a id="detail-8"></a>

| 报告（相同字段值合并列示） | 各上限（barrier / blocks / regs / shared / warps） | waves/SM | 理论 warps/SM、warps/SMSP | 理论 % |
| --- | --- | --- | --- | --- |
| G-00、G-01、G-03、G-04、G-06、G-07 | 21 / 32 / 6 / 1 / 10 | 1 | 6 / 1.5 | 9.38 |
| G-05 | 32 / 32 / 1 / 1 / 8 | 13.84 | 8 / 2 | 12.5 |
| G-02、G-08 | 32 / 32 / 1 / 1 / 8 | 3.46 | 8 / 2 | 12.5 |
| C1-copy00、C1-copy04、C2-copy00、C2-copy04、C3-copy00、C3-copy04 | 32 / 32 / 16 / 1 / 16 | 1 | 4 / 1 | 6.25 |
| C1-copy03、C2-copy03、C3-copy03 | 32 / 32 / 21 / 1 / 16 | 1 | 4 / 1 | 6.25 |
| C1-copy01、C1-copy02、C1-copy05、C2-copy01、C2-copy02、C2-copy05、C3-copy01、C3-copy02、C3-copy05、G-cal | 32 / 32 / 32 / 1 / 16 | 1 | 4 / 1 | 6.25 |
| C1-umma00、C2-umma00、C3-umma00 | 32 / 32 / 9 / 10 / 16 | 0 | 36 / 9 | 56.25 |
| C1-umma01、C2-umma01、C3-umma01 | 32 / 32 / 9 / 14 / 16 | 0 | 36 / 9 | 56.25 |

<a id="dimensions"></a>

## 原始 grid、block 和 cluster 字段分别以什么为单位

grid 各分量数 CTA，block 各分量数线程，cluster 各分量数 CTA。字段 0/0/0 不能直接当成每簇零个正在运行的 CTA。cluster_max_active 和 max_potential_size 是这次启动的资源模型值，cluster 与全 GPU 的百分比分母也不同。

<a id="detail-10"></a>

| 报告（相同字段值合并列示） | grid | block | cluster 原分量 | 最大 active / 潜在规模 | cluster 全 GPU / cluster % |
| --- | --- | --- | --- | --- | --- |
| C1-umma00、C2-umma00、C3-umma00 | 1×1×1 | 128×1×1 | 0×0×0 | 0 / 8 | 0 / 0 |
| C1-copy00、C1-copy01、C1-copy02、C1-copy03、C1-copy04、C1-copy05、C2-copy00、C2-copy01、C2-copy02、C2-copy03、C2-copy04、C2-copy05、C3-copy00、C3-copy01、C3-copy02、C3-copy03、C3-copy04、C3-copy05、G-cal | 148×1×1 | 128×1×1 | 0×0×0 | 0 / 8 | 0 / 0 |
| C1-umma01、C2-umma01、C3-umma01 | 2×1×1 | 128×1×1 | 2×1×1 | 74 / 8 | 1.76 / 3.12 |
| G-00、G-01、G-03、G-04、G-06、G-07 | 2×1×74 | 192×1×1 | 2×1×1 | 74 / 16 | 0.29 / 3.12 |
| G-05 | 2048×1×1 | 256×1×1 | 2×1×1 | 74 / 16 | 0.39 / 3.12 |
| G-02、G-08 | 512×1×1 | 256×1×1 | 4×1×1 | 33 / 16 | 0.35 / 2.79 |

<a id="traffic"></a>

## 如何复算各个 copy campaign 的物理速率

每格依次是同一 action 的 **(DRAM 读 B + 写 B) / GPU ns**。例如 C1 的 LDGSTS S2 / 16 KiB，可直接把两项字节相加再除最后一项。不要用某一轮 NCU 字节除另外一次 event 窗的时长。

<a id="detail-12"></a>

| stages / 在途 KiB / 方法 | C1 | C2 | C3 |
| --- | --- | --- | --- |
| 2 / 16 / ldgsts | 17,226,318,080 + 5,102,848 / 5,534,048 | 17,227,313,152 + 5,296,128 / 5,531,744 | 17,226,469,632 + 5,347,072 / 5,529,024 |
| 2 / 16 / tma | 17,226,060,032 + 5,372,672 / 5,695,040 | 17,227,451,136 + 5,337,600 / 5,693,792 | 17,226,168,832 + 5,159,936 / 5,688,960 |
| 4 / 32 / ldgsts | 17,226,031,872 + 5,133,824 / 3,359,680 | 17,226,151,680 + 5,175,296 / 3,369,664 | 17,226,024,192 + 5,261,312 / 3,372,928 |
| 4 / 32 / tma | 17,226,200,064 + 5,270,784 / 3,688,288 | 17,226,046,464 + 5,128,192 / 3,688,992 | 17,226,027,264 + 5,314,048 / 3,689,696 |
| 8 / 64 / ldgsts | 17,227,116,288 + 5,175,552 / 2,573,280 | 17,226,024,960 + 5,131,776 / 2,572,608 | 17,226,169,856 + 5,331,456 / 2,576,160 |
| 8 / 64 / tma | 17,226,094,336 + 5,213,440 / 3,594,720 | 17,227,416,832 + 5,303,552 / 3,591,072 | 17,227,416,576 + 5,345,792 / 3,591,328 |

<a id="clock"></a>

## 为何 298 GHz 的 sum 不能当作这块 GPU 的芯片时钟

Moral 的 15 份时钟采集保留所有 SM 实例的 min/avg/max/sum；把 Hz 除 10⁹ 得 GHz。单个 SM 的时钟可在约 2 GHz，而各 SM 速率相加的 sum 可达数百 GHz。选择平均 SM 时钟换算模型时，还要核时钟来自所用负载。另一方面，对同时给四个 gpu__time_duration rollup 的 15 份报告，min/avg/max/sum 在各自报告内完全相等；那是同一次采集，不是四次重复。

<a id="detail-14"></a>

| action | 最低 GHz | 平均 GHz | 最高 GHz | 各实例相加 GHz |
| --- | --- | --- | --- | --- |
| C1-umma00 | 1.920013 | 2.019173 | 2.032489 | 298.837558 |
| C1-umma01 | 1.919895 | 2.018997 | 2.032491 | 298.811540 |
| C2-umma00 | 1.916086 | 2.018117 | 2.030400 | 298.681354 |
| C2-umma01 | 1.915785 | 2.018081 | 2.030378 | 298.676015 |
| C3-umma00 | 1.919865 | 2.019221 | 2.032493 | 298.844640 |
| C3-umma01 | 1.919751 | 2.019463 | 2.032490 | 298.880521 |
| G-00 | 1.801871 | 1.822162 | 1.840898 | 269.680029 |
| G-01 | 1.809238 | 1.830701 | 1.849849 | 270.943764 |
| G-02 | 1.817070 | 1.835076 | 1.851593 | 271.591229 |
| G-03 | 1.867608 | 1.877975 | 1.885567 | 277.940356 |
| G-04 | 1.826174 | 1.836133 | 1.844432 | 271.747654 |
| G-05 | 1.830592 | 1.842310 | 1.853547 | 272.661813 |
| G-06 | 1.891287 | 1.896799 | 1.903603 | 280.726309 |
| G-07 | 1.871765 | 1.880974 | 1.890362 | 278.384147 |
| G-08 | 1.844209 | 1.853457 | 1.863328 | 274.311686 |

<a id="distribution"></a>

## 读写总字节相似时，计量实例之间分布也均匀吗

| 报告 | DRAM 读 min / avg / max（B） | DRAM 写 min / avg / max（B） | global TMA load min / avg / max（B） |
| --- | --- | --- | --- |
| C1-copy00 | 143558144 / 269161220 / 287119872 | 38912 / 79732 / 90624 | 未采 |
| C1-copy01 | 143557120 / 269157188 / 287115008 | 45056 / 83948 / 96768 | 未采 |
| C1-copy02 | 143557632 / 269159376 / 287117312 | 43264 / 82356 / 91136 | 未采 |
| C1-copy03 | 143556608 / 269156748 / 287114496 | 41984 / 80216 / 91904 | 未采 |
| C1-copy04 | 143565312 / 269173692 / 287139584 | 40448 / 80868 / 93440 | 未采 |
| C1-copy05 | 143557120 / 269157724 / 287115008 | 41728 / 81460 / 94464 | 未采 |
| C2-copy00 | 143566336 / 269176768 / 287140096 | 39936 / 82752 / 94720 | 未采 |
| C2-copy01 | 143567872 / 269178924 / 287141632 | 43776 / 83400 / 94208 | 未采 |
| C2-copy02 | 143556608 / 269156976 / 287114752 | 39936 / 80128 / 90880 | 未采 |
| C2-copy03 | 143557120 / 269158620 / 287117056 | 43008 / 80864 / 93696 | 未采 |
| C2-copy04 | 143556608 / 269156640 / 287114496 | 39424 / 80184 / 94464 | 未采 |
| C2-copy05 | 143567360 / 269178388 / 287141632 | 42752 / 82868 / 93952 | 未采 |
| C3-copy00 | 143558656 / 269163588 / 287124992 | 42496 / 83548 / 97024 | 未采 |
| C3-copy01 | 143557120 / 269158888 / 287116800 | 39424 / 80624 / 93952 | 未采 |
| C3-copy02 | 143556608 / 269156676 / 287114240 | 44032 / 83032 / 94208 | 未采 |
| C3-copy03 | 143556608 / 269156628 / 287114240 | 43264 / 82208 / 91904 | 未采 |
| C3-copy04 | 143557632 / 269158904 / 287118080 | 40704 / 83304 / 94720 | 未采 |
| C3-copy05 | 143567872 / 269178384 / 287142656 | 42752 / 83528 / 95488 | 未采 |
| G-00 | 260864 / 680464 / 760064 | 445952 / 1053392 / 1149952 | 9437184 / 10882518.49 / 11010048 |
| G-01 | 358912 / 959600 / 1082880 | 448256 / 1060132 / 1165568 | 6291456 / 7255012.32 / 8388608 |
| G-02 | 331776 / 926196 / 1036544 | 408320 / 1058804 / 1167616 | 0 / 7255012.32 / 8388608 |
| G-03 | 23610880 / 54717880 / 59428096 | 2272000 / 4257788 / 4549376 | 84934656 / 87060147.89 / 88080384 |
| G-04 | 15272960 / 32092500 / 34472960 | 2275072 / 4277340 / 4569344 | 54525952 / 58040098.59 / 58720256 |
| G-05 | 7953152 / 18186608 / 19679488 | 2260736 / 4254888 / 4558592 | 54525952 / 58040098.59 / 58720256 |
| G-06 | 8477952 / 16837456 / 18046464 | 598784 / 1125868 / 1208320 | 9437184 / 10882518.49 / 11010048 |
| G-07 | 4399616 / 8527928 / 9120000 | 574208 / 1066868 / 1155328 | 6291456 / 7255012.32 / 8388608 |
| G-08 | 2258944 / 4329020 / 4642304 | 574976 / 1072028 / 1154048 | 0 / 9068765.41 / 10485760 |
| G-cal | 143556608 / 269157864 / 287117056 | 44288 / 86064 / 97536 | 116391936 / 116391936 / 116391936 |

<a id="structure"></a>

## 哪些原始字段不能直接读成 occupancy 或链路速率

`launch__occupancy_per_block_size` 等 `occupancy_per_*` 字段是扫描曲线的数据结构；其 raw 无单位标量不能直接读成可驻留 CTA/warp 数或 occupancy 百分比，须通过 Report API 读取对应实例与相关 ID。本组 34 份报告均不含带 PC sampling 语义的原始 stall 样本，能反汇编出指令的数字 ID 也不自动等于 PC。

<a id="detail-17"></a>

主机、PID 与主机 NUMA 亲和性仅在原环境有效，报告内函数全名以 Kernel Name / `IAction.name()` 为准；已有 P2P 带宽须另按发起端、远端与方向判读。

<a id="settings"></a>

## 哪些启动选项在这批报告中没有变化

| 具名启动属性 | 这 34 个 action 共同返回的原值 |
| --- | --- |
| `launch__cluster_scheduling_policy` | `PolicySpread` |
| `launch__execution_model` | `SIMT` |
| `launch__func_cache_config` | `CachePreferNone` |
| `launch__persisting_l2_cache_size` | `24870912` |
| `launch__preferred_cluster_dim_x` | `0` |
| `launch__preferred_cluster_dim_y` | `0` |
| `launch__preferred_cluster_dim_z` | `0` |
| `launch__preferred_cluster_size` | `0` |
| `launch__sm_count` | `148` |
| `launch__stack_size` | `1024` |
| `launch__tpc_count` | `74` |
| `launch__tpc_enabled` | `all` |
| `launch__user_grid_dim_y` | `1` |
| `launch__uses_blocks_as_clusters` | `0` |
| `launch__uses_cdp` | `0` |
| `launch__uses_green_context` | `0` |
| `launch__uses_mps` | `0` |
| `launch__uses_vgpu` | `0` |

<a id="detail-19"></a>

| 会变化的其余配置 | 逐值的action |
| --- | --- |
| `launch__barrier_count` | `1`：C1-copy00, C1-umma00, C1-copy01, C1-umma01, C1-copy02, C1-copy03, C1-copy04, C1-copy05, C2-copy00, C2-umma00, C2-copy01, C2-umma01, C2-copy02, C2-copy03, C2-copy04, C2-copy05, C3-copy00, C3-umma00, C3-copy01, C3-umma01, C3-copy02, C3-copy03, C3-copy04, C3-copy05, G-cal；`3`：G-00, G-01, G-03, G-04, G-06, G-07；`2`：G-02, G-05, G-08 |
| `launch__shared_mem_config_size` | `135168`：C1-copy00, C1-umma00, C1-copy01, C1-umma01, C1-copy02, C1-copy03, C1-copy04, C1-copy05, C2-copy00, C2-umma00, C2-copy01, C2-umma01, C2-copy02, C2-copy03, C2-copy04, C2-copy05, C3-copy00, C3-umma00, C3-copy01, C3-umma01, C3-copy02, C3-copy03, C3-copy04, C3-copy05, G-cal；`233472`：G-00, G-01, G-02, G-03, G-04, G-05, G-06, G-07, G-08 |
| `launch__shared_mem_per_block` | `117888`：C1-copy00, C1-copy01, C1-copy02, C1-copy03, C1-copy04, C1-copy05, C2-copy00, C2-copy01, C2-copy02, C2-copy03, C2-copy04, C2-copy05, C3-copy00, C3-copy01, C3-copy02, C3-copy03, C3-copy04, C3-copy05, G-cal；`13440`：C1-umma00, C2-umma00, C3-umma00；`9344`：C1-umma01, C2-umma01, C3-umma01；`230656`：G-00, G-01, G-03, G-04, G-06, G-07；`206144`：G-02, G-05；`214312`：G-08 |

<a id="detail-20"></a>

## API 给出 correlation IDs 就能解释为指令 PC 吗

不能。在 `gemm-profile-hot/06` 非方阵报告的同一 action 中：`launch__block_dim_x` 值为 192、带 1 个相关实例（`ID=0`）；`launch__occupancy_per_register_count` 有 257 个实例（ID 从 0、1、2 起始）；`dram__bytes_read.sum` 有整核读量 `1,077,597,184 byte`，但 `instances=0`、无相关 ID。只有具名 per-PC 指标及对应地址/源行才能进入 SASS 轴，源码行与文件只汇总可加指标；否则原 helper 会分别报 `not-a-source-counter` 与 `non-additive-rollup`。

该公开报告（`gemm-profile-hot/06`，Range 0 / action 0）的 SHA-256 为 `c2b25bdad678e671c1efc2c0a2a47d2f285dba1aa336f76c9a54699632bc37d6`，采集端为 `2025.4.0.0`，读取端为 `2025.4.1.0`。

<a id="native-method-source-metrics"></a>

## 逐 PC、行和文件为何不能对同一列一律求和

先锁定 action 与匹配的 counter。归属规则以 `source_ref` 判断：有 SASS 但无源码的归入 `in_cubin_no_source`，cubin 外的进独立桶；相对地址仅在 `base` 已知且 `pc ≥ base` 时可算。同一相对 PC、同名 counter 的 SASS 行保留**首次有效实例**，line/file 层只累计可加指标并记录覆盖的不同地址数，缺 counter 记 `None`。文件汇总须与对应行及无归属项核对；排序、摘要或关联 ID 本身不产生新采样。

**同一相对 PC 收到两条计数会怎样？** 固定函数先对匹配过的 metric 名去重；若某可加 counter 在 `rel=32`、同一有源码行依次给出 `3` 和 `5`，SASS 轴保留首次值 `3`，源码行累加得 `8`，覆盖地址数为 `1`。因此按原始 reason 样本求某 PC 份额时，必须在该 reason 的实例轴计入全部独立命中，不能从“取首次”的 SASS 展示列反推总数。

| 人工输入 | helper 返回什么？ | 比较报告前怎样处理？ |
| --- | --- | --- |
| 同一行键，A 缺少计数，B 有 8 | 数字叶子差以空当零得 +8，原值仍为 null→8 | 先比较是否采过，不能据此认定硬件多执行八次。 |
| 同一键在 A 按序为 7、11，在 B 为 11 | 以 row key 建字典保留末项，两侧可报 same | 在进入 join 前校验键唯一；重复行应回原实例。 |
| 长 CSV，同 PID=77、ID=0、函数 F，两个 section 各报 duration 1200 ns、7 µs | 逐行读取得两值，按 (PID, ID)→metric 名聚合后为末值 7 µs，即 7000 ns | 保留 section、单位、行序和 launch 身份，冲突时查原 action。 |
| 宽 CSV 同名 duration 两列，单位和值仍为上述顺序 | 转行字典时即覆盖，逐 metric 枚举会得到两份 7 µs | 入字典前按列序检查重复表头。 |
| 同 PID、函数与 section，ID=0/1 各报 1200/2400 ns | 两个独立 launch 为 1.2/2.4 µs | 分开留存，勿因同函数名折叠。 |

上表是解析器的人工对照；查真实 H100 报告的两种视图时，按该 action 的 metric 名做集合差即可。

[H100 SDK 与 raw 的八项差集](../../nvidia-sm90/2025.1.1.0/E40008-h100-pcie-traffic-and-stall-metrics.md#export-versus-sdk) · [单一 stall reason 的 PC 原始样本](E40007-pc-correlation-and-source-lines.md#measurement)

<a id="detail-22"></a>

## 源码里列出的 NCU 指标怎样和实际采集值对齐

工具源码与旧指南常在同一文件里混排指标目录、默认查询与诊断示例，不能据此假定某次采集都带齐这些字段；实际采集版本、可用指标与计数窗口一律以具体报告的 Session 和 raw 导出为准。

<a id="green-context-normalization"></a>

## 分区只用少数 SM，profile 百分比按哪张卡归一？

先核对当前设备、green context 实配 SM 数、分区 stream 与目标 counter 的硬件归属。CUTLASS SM100 例 95 用分区 stream 调 `cudaOccupancyMaxActiveClusters` 查询该域并发 cluster 数，而通用设备查询返回的 multiprocessor count 仍可能是整卡 SM 数（该源码行为独立于 NCU 尺度，例 95 另有 CC 10.0 与构建版本准入边界）。[实际 stream、cluster 与卡资源](../../../../programming/cuda-cpp/E50012-occupancy-and-launch-geometry.md#green-partition)

NVIDIA Profiling Guide 2025.4.1 §2.7.2 定义的 NCU 归一化行为：

| 生产 NCU / driver | 解释当前报告 |
| --- | --- |
| 从 2024.1，driver ≥550 的初版支持 | green context 可采集，但按设备全部 SM 数归一。 |
| 从 2024.3，driver ≥560 | 可归属的 SM/L1 指标按分区分配的 SM 数缩放。L2 等共享单元不独占，无法把整组 L2 比率算成这个分区专有效率。 |

对比两份报告前，先用 `--print-metric-attribution` 与 Session 版本确认归属。手册 §2.3.8 另指出，跨 pass 的 hit/queries 与异步引擎共用 L2/DRAM 都可能导致比例越界：应精简同时采集的指标、尽量压进同一 pass、隔离旁路引擎，并用足够长的工作负载复测（经验线 >20 µs）；短时超过 sustained-rate 100% 属另一类峰值定义问题。`2025.4.1` 发行说明还修复了 `PmSampling.section` 中部分指标及首样本损坏引发的 timeline 失真，但单凭发行说明不能推断某份旧报告一定受影响。[Green Contexts](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html#cuda-green-contexts) · [Range and Precision](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html#range-and-precision) · [2025.4.1 修复项](https://docs.nvidia.com/nsight-compute/ReleaseNotes/topics/updates-2025-4-1.html)

## 相关条目

[启动几何、共享内存与可驻留块数](../../../../programming/cuda-cpp/E50012-occupancy-and-launch-geometry.md) · [NCU 指标阈值、缺值与标签](E40004-metric-thresholds-and-missing-values.md) · [E10001 b300-hardware-specifications](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [B300 的硬件规格与适用条件 · execution-limits](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#execution-limits) · [FP64 算术与 DFMA 启动失败 · dfma-launch-gate](../../../../microbench/nvidia/b300/arithmetic/E20008-fp64-alu-and-dfma-launch-limits.md#dfma-launch-gate) · [双卡 NVLink 读写方向 · p2p](../../../../microbench/nvidia/b300/memory/E20005-peer-transfers-and-nvlink-direction.md#p2p)
