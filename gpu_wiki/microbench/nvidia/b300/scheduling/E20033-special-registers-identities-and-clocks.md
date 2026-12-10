# E20033 特殊寄存器身份与读时钟

单一 clock64 实验读 %smid 和 %warpid 约 10.5/29 cyc，读 %ntid/%nctaid 约 3.8 cyc。被编译器移出循环的标识只给出循环的剩余成本。globaltimer 记全局时间，clock64 随发起 SM 的时钟。

**如何区分虚拟 SM/warp 标识、全局时间和局部周期？**

<a id="clock-domain-evidence"></a>

## 双计时能否判定张量核有独立 PLL？

同一发起 SM 的 clock64 差除以同窗 globaltimer 时间能估计该段运行频率。两份设备描述对张量域的说法有分歧：一份组件图将它列为与 SM 不同的逻辑域，另一份参数说明把它归到 SM 时钟并称无独立 PLL。两者都没有随附能解析物理振荡器或独立调频的板级测量。比较两个 workload 时可报告各自的有效频率；硬件时钟树的连接仍待有对应规格或独立控制实验确认。

<a id="special-registers-variants"></a>

## special registers · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `mov.u32 %nsmid` | LDC | value=148 SM [SM] |
| `mov.u32 %ntid` | LDC c[0x0] | latency=3.8 cyc [cyc] |
| `mov.u32 %nwarpid` | SR_VIRTCFG | value=64 warp-slots/SM [warp-slots/SM] |
| `mov.u32 %smid` | S2R SR_VIRTUALSMID | latency=10.5 cyc [cyc] |
| `mov.u32 %warpid` | S2R SR_VIRTID | latency=29 cyc [cyc] |
| `mov.u64 %globaltimer` | none | skew=256 ns [ns] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `mov.u32 %nsmid` · `LDC` | 实测 value 148 SM | cudaGetDeviceProperties · 独立试验 · cross-verify · 线程/块的维度寄存器与启动参数逐字段对应，SM ID 范围 0–147 · clock64 (G1) · smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14，部分不变量被提出循环 |
| `mov.u32 %ntid` · `LDC c[0x0]` | 实测 latency 3.8 cyc | clock64 · 独立试验 · clock64 (G1) · smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14，部分不变量被提出循环 |
| `mov.u32 %nwarpid` · `SR_VIRTCFG` | 实测 value 64 warp-slots/SM | cuobjdump · 独立试验 · SASS + sweep · 块从 32 到 1024 线程时 nwarpid 一直为 64，计每 SM 槽位 |
| `mov.u32 %smid` · `S2R SR_VIRTUALSMID` | 实测 latency 10.5 cyc | clock64 · 独立试验 · clock64 (G1) · smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14，部分不变量被提出循环 · SASS + run (D1/D5) · 整卡观察到 148 个连续虚拟 SM ID，不将该映射外推分区环境 |
| `mov.u32 %warpid` · `S2R SR_VIRTID` | 实测 latency 29 cyc | clock64 · 独立试验 · clock64 (G1) · smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14，部分不变量被提出循环 · verify + spec · 该测例 warpid 等于 threadIdx.x/32，软件身份仍宜选 CTA 内逻辑编号 |
| `mov.u64 %globaltimer` · `none` | 实测 skew 256 ns | clock64 · 独立试验 · verify · 跨 296 CTA 的 globaltimer 散布 256 ns，可作跨 SM 时基 |

<a id="special-registers"></a>

## special registers：按拼法选择计量窗口

读取 special register 时应核身份域、计时器频率和是否为全 GPU 公共时基。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| special registers | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| special registers | 寄存器读法与开销，持久 tile/cluster 坐标和缓存局部性。 [sm_103a, CUDA 13.2, ncu 2026.1]，[10.3, 148 SM, 2048, 126 MB, 13.2, 2026.1] |
| special registers | 原页此处自报本族范围内无另列缺项。 |
| special registers | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

<a id="special-registers-operands-and-participants"></a>

## special registers · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 本探针设备为 CC10.3、148 SM、2048 线程/SM、64 warp 槽/SM，L2 标称 126 MB，支持 cluster | 设备属性，cudaGetDeviceProperties · [64 warp] |
| 线程/块的维度寄存器与启动参数逐字段对应，SM ID 范围 0–147 | 运行返回/正确性，cross-verify |
| smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14，部分不变量被提出循环 | clock64 计时，clock64 (G1) · 显式依赖链 |
| persistent 网格按 CTA 编号起步、网格宽度为步长，余块也恰被访问一次 | 随机输入/种子、运行返回/正确性，random verify + cover-count (B1) |
| 一维测例 nctaid.x 与 gridDim.x 均为 296 | 运行返回/正确性，verify (B3) |
| 每 CTA 分得 floor/ceil 个 tile，取 148 的整倍时本次每 SM 的 CTA 数平衡 | 运行返回/正确性，verify (B2/D3) |
| TMEM 可跨 tile 复用，每 CTA 分配/释放各一次，二者需整个 warp 参加 | 随机输入/种子、运行返回/正确性，random verify (B4) · [single-lane] |
| 只有固定准备成本较高时 persistent 获益，所测从准备成本约 256 起胜出，理论摊薄上限 27.7 倍 | 运行前后计时，timing (B5/B5b) |
| 此套编译环境的架构专有路径使用显式 compute_103a→sm_103a，普通寄存器读取兼容一般目标 | 编译可接受性，compile |
| M/N 主序和 panel 三种二维 tile 映射在五组随机配置均为双射 | 随机输入/种子、运行返回/正确性，random verify (C1/C2) |
| 按 m-tile 的 expert 表映射，M-major 可连续复用同 expert 权重 | 运行返回/正确性，verify (C4) |
| 对称两侧各 80MB 时 panel4–8 命中约 96.8%，DRAM 1.87→0.82GB | NCU 计数器，ncu lts__t_sector_hit_rate (C3/G3) |
| A=6MB、B=160MB 时复用大操作数的遍历路径命中 94%，相反约 34%，DRAM 流量可差 22 倍 | NCU 计数器，ncu (C3) |
| 单 CTA 读取两百万轮，三个 grid 均未迁移 SM | 运行返回/正确性，run (D2) · [grid=148/296/444] |
| 148/296/444 CTA 对应每 SM 1/2/3，500 CTA 时为 3–4 | 运行返回/正确性，run (D3) |
| 本次 CTA→SM 是可重复但不连续的置换，有亲和需求须运行时读 smid | 运行返回/正确性，run (D3) · [2 SM] · 估算/外推 |
| 以 smid 索引本 SM scratch 的随机原子累积对齐 host | 随机输入/种子、运行返回/正确性，random verify (D4) |
| 296 CTA 复用 160KB 表，smid/ctaid 索引分别 1.10/2.56 ms，L1 命中 99.87%/91% | NCU 计数器，ncu (G4) · [grid=296, Two CTAs] |
| cluster 的 rank、CTA 总数、局部坐标、网格坐标分别由对应特寄存器给出 | 运行返回/正确性，verify (E1/E2) |
| 一维全局 CTA 编号等于 cluster 编号乘规模再加 rank，rank0 为本 cluster leader | 运行返回/正确性，verify (E3/E5) |
| 探针的四 CTA cluster0 落在 SM 0/1/16/17，反映同 GPC 调度 | 运行返回/正确性，run |
| cluster 编号起步按总 cluster 数跨步的 persistent 循环可覆盖所有 tile 和尾数 | 随机输入/种子、运行返回/正确性，random verify + cover-count (E4) |
| 启动 CTA 总数须等于 cluster 数乘每组 CTA 数 | 运行返回/正确性，run (F2) |
| panel 宽 1/4/8 的 cluster+persistent+expert 组合随机地址链逐项正确 | 随机输入/种子、运行返回/正确性，random verify (F1/F3/F4) |
| 普通 persistent 的宽度调性能，协作式全 grid 同步启动须满足可同时驻留 CTA 上限 | 运行返回/正确性，run () · [SM × 148] |
| lanemask_lt/eq/le/gt/ge 可由 lane 位的一热掩码和取反组合得到 | 运行返回/正确性，verify |
| 该测例 warpid 等于 threadIdx.x/32，软件身份仍宜选 CTA 内逻辑编号 | 与规格/库对照、运行返回/正确性，verify + spec |
| gridid 在连续 kernel launch 中按次递增 | 运行返回/正确性，verify |
| 跨 296 CTA 的 globaltimer 散布 256 ns，可作跨 SM 时基 | 运行返回/正确性，verify |
| 动态/总 SMEM 大小寄存器读回启动值，4096 字节对照通过 | 运行返回/正确性，verify |
| 二维 CTA 与网格维度的 x/y 坐标对齐 blockIdx/gridDim | 运行返回/正确性，verify |

<a id="special-registers-machine-code"></a>

## special registers · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 动态线程/块/lane/SM/warp 坐标走 S2R，虚拟 warp ID 和容量再提取位域 | SASS 静态检查，SASS cuobjdump |
| 网格、块和 SM 数等维度从常量区 LDC 获取 | SASS 静态检查，SASS cuobjdump |
| 块从 32 到 1024 线程时 nwarpid 一直为 64，计每 SM 槽位 | SASS 静态检查、参数扫量，SASS + sweep |
| 整卡观察到 148 个连续虚拟 SM ID，不将该映射外推分区环境 | SASS 静态检查、运行返回/正确性，SASS + run (D1/D5) |

<a id="special-registers-dependency-latency"></a>

## special registers · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 依赖读取 S2R/LDC 分别约 10.5/3.8 cyc/read | clock64 计时，clock64 dependency-chain latency · 显式依赖链 |

<a id="special-registers-invalid-inputs"></a>

## special registers · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| grid 大小不能被 cluster_dim 整除会在启动时失败 | 运行返回/正确性，run () |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
