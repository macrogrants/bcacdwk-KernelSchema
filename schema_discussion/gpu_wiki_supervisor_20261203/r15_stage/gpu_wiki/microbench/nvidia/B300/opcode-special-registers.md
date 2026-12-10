# special registers：按拼法选择计量窗口

读取 special register 时应核身份域、计时器频率和是否为全 GPU 公共时基。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#mov-u32-nsmid) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## special registers：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-37ef684cb2ca"></a>`mov.u32 %nsmid` · `LDC` | 实测 value 148 SM | cudaGetDeviceProperties · 独立试验 f:special_registers/M002 · cross-verify · 线程/块的维度寄存器与启动参数逐字段对应，SM ID 范围 0–147 · f:special_registers/M007 · clock64 (G1) · smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14；部分不变量被提出循环 | `get i:mov.u32%20%nsmid/merged` · instruction_measured.csv:48 |
| <a id="v-36431b9e154c"></a>`mov.u32 %ntid` · `LDC c[0x0]` | 实测 latency 3.8 cyc | clock64 · 独立试验 f:special_registers/M007 · clock64 (G1) · smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14；部分不变量被提出循环 | `get i:mov.u32%20%ntid/merged` · instruction_measured.csv:47 |
| <a id="v-740cd321c17c"></a>`mov.u32 %nwarpid` · `SR_VIRTCFG` | 实测 value 64 warp-slots/SM | cuobjdump · 独立试验 f:special_registers/M005 · SASS + sweep · 块从 32 到 1024 线程时 nwarpid 一直为 64，计每 SM 槽位 | `get i:mov.u32%20%nwarpid/merged` · instruction_measured.csv:49 |
| <a id="v-a8f9b7bb1f87"></a>`mov.u32 %smid` · `S2R SR_VIRTUALSMID` | 实测 latency 10.5 cyc | clock64 · 独立试验 f:special_registers/M007 · clock64 (G1) · smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14；部分不变量被提出循环 · f:special_registers/M018 · SASS + run (D1/D5) · 整卡观察到 148 个连续虚拟 SM ID；不将该映射外推分区环境 | `get i:mov.u32%20%smid/merged` · instruction_measured.csv:45 |
| <a id="v-c2debd56954c"></a>`mov.u32 %warpid` · `S2R SR_VIRTID` | 实测 latency 29 cyc | clock64 · 独立试验 f:special_registers/M007 · clock64 (G1) · smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14；部分不变量被提出循环 · f:special_registers/M033 · verify + spec · 该测例 warpid 等于 threadIdx.x/32，软件身份仍宜选 CTA 内逻辑编号 | `get i:mov.u32%20%warpid/merged` · instruction_measured.csv:46 |
| <a id="v-c9d571010b0a"></a>`mov.u64 %globaltimer` · `none` | 实测 skew 256 ns | clock64 · 独立试验 f:special_registers/M035 · verify · 跨 296 CTA 的 globaltimer 散布 256 ns，可作跨 SM 时基 | `get i:mov.u64%20%globaltimer/merged` · instruction_measured.csv:50 |

## special registers 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-e08f9deeb99b"></a>本探针设备为 CC10.3、148 SM、2048 线程/SM、64 warp 槽/SM，L2 标称 126 MB，支持 cluster | 设备属性；cudaGetDeviceProperties · [64 warp] | `get f:special_registers/M001` |
| <a id="v-32eecc27477f"></a>线程/块的维度寄存器与启动参数逐字段对应，SM ID 范围 0–147 | 运行返回/正确性；cross-verify | `get f:special_registers/M002` |
| <a id="v-a68b6e2d13ba"></a>smid/warpid 分别约 10.5/29，ntid/nctaid 3.8，nsmid 0.14；部分不变量被提出循环 | clock64 计时；clock64 (G1) · 显式依赖链 | `get f:special_registers/M007` |
| <a id="v-257c4ba5c9ce"></a>persistent 网格按 CTA 编号起步、网格宽度为步长，余块也恰被访问一次 | 随机输入/种子、运行返回/正确性；random verify + cover-count (B1) | `get f:special_registers/M008` |
| <a id="v-20e48470c014"></a>一维测例 nctaid.x 与 gridDim.x 均为 296 | 运行返回/正确性；verify (B3) | `get f:special_registers/M009` |
| <a id="v-acd52ae9333f"></a>每 CTA 分得 floor/ceil 个 tile，取 148 的整倍时本次每 SM 的 CTA 数平衡 | 运行返回/正确性；verify (B2/D3) | `get f:special_registers/M010` |
| <a id="v-94de8d183cc5"></a>TMEM 可跨 tile 复用，每 CTA 分配/释放各一次，二者需整个 warp 参加 | 随机输入/种子、运行返回/正确性；random verify (B4) · [single-lane] | `get f:special_registers/M011` |
| <a id="v-0f858d4400a7"></a>只有固定准备成本较高时 persistent 获益，所测从准备成本约 256 起胜出，理论摊薄上限 27.7 倍 | 运行前后计时；timing (B5/B5b) | `get f:special_registers/M012` |
| <a id="v-cf101b12895b"></a>此套编译环境的架构专有路径使用显式 compute_103a→sm_103a，普通寄存器读取兼容一般目标 | 编译可接受性；compile | `get f:special_registers/M013` |
| <a id="v-34f05a2c7666"></a>M/N 主序和 panel 三种二维 tile 映射在五组随机配置均为双射 | 随机输入/种子、运行返回/正确性；random verify (C1/C2) | `get f:special_registers/M014` |
| <a id="v-8d979e97241a"></a>按 m-tile 的 expert 表映射，M-major 可连续复用同 expert 权重 | 运行返回/正确性；verify (C4) | `get f:special_registers/M015` |
| <a id="v-f08870cc0b5c"></a>对称两侧各 80MB 时 panel4–8 命中约 96.8%，DRAM 1.87→0.82GB | NCU 计数器；ncu lts__t_sector_hit_rate (C3/G3) | `get f:special_registers/M016` |
| <a id="v-29c8628cb2fb"></a>A=6MB、B=160MB 时复用大操作数的遍历路径命中 94%，相反约 34%，DRAM 流量可差 22 倍 | NCU 计数器；ncu (C3) | `get f:special_registers/M017` |
| <a id="v-d934d919db16"></a>单 CTA 读取两百万轮，三个 grid 均未迁移 SM | 运行返回/正确性；run (D2) · [grid=148/296/444] | `get f:special_registers/M019` |
| <a id="v-4cadf197799a"></a>148/296/444 CTA 对应每 SM 1/2/3，500 CTA 时为 3–4 | 运行返回/正确性；run (D3) | `get f:special_registers/M020` |
| <a id="v-2109b51770e5"></a>本次 CTA→SM 是可重复但不连续的置换；有亲和需求须运行时读 smid | 运行返回/正确性；run (D3) · [2 SM] · 估算/外推 | `get f:special_registers/M021` |
| <a id="v-51bf728bcac6"></a>以 smid 索引本 SM scratch 的随机原子累积对齐 host | 随机输入/种子、运行返回/正确性；random verify (D4) | `get f:special_registers/M022` |
| <a id="v-f224dc5bf30a"></a>296 CTA 复用 160KB 表，smid/ctaid 索引分别 1.10/2.56 ms，L1 命中 99.87%/91% | NCU 计数器；ncu (G4) · [grid=296, Two CTAs] | `get f:special_registers/M023` |
| <a id="v-53b81b0bb202"></a>cluster 的 rank、CTA 总数、局部坐标、网格坐标分别由对应特寄存器给出 | 运行返回/正确性；verify (E1/E2) | `get f:special_registers/M024` |
| <a id="v-15bd067cf14b"></a>一维全局 CTA 编号等于 cluster 编号乘规模再加 rank；rank0 为本 cluster leader | 运行返回/正确性；verify (E3/E5) | `get f:special_registers/M025` |
| <a id="v-d29010ed2c49"></a>探针的四 CTA cluster0 落在 SM 0/1/16/17，反映同 GPC 调度 | 运行返回/正确性；run | `get f:special_registers/M026` |
| <a id="v-d074bdd60f78"></a>cluster 编号起步按总 cluster 数跨步的 persistent 循环可覆盖所有 tile 和尾数 | 随机输入/种子、运行返回/正确性；random verify + cover-count (E4) | `get f:special_registers/M027` |
| <a id="v-5e89c3cb0e43"></a>启动 CTA 总数须等于 cluster 数乘每组 CTA 数 | 运行返回/正确性；run (F2) | `get f:special_registers/M028` |
| <a id="v-9fd9d97e64b7"></a>panel 宽 1/4/8 的 cluster+persistent+expert 组合随机地址链逐项正确 | 随机输入/种子、运行返回/正确性；random verify (F1/F3/F4) | `get f:special_registers/M029` |
| <a id="v-5eb492937b9c"></a>普通 persistent 的宽度调性能；协作式全 grid 同步启动须满足可同时驻留 CTA 上限 | 运行返回/正确性；run (H1) · [SM × 148] | `get f:special_registers/M030` |
| <a id="v-f40e1d1ac29c"></a>lanemask_lt/eq/le/gt/ge 可由 lane 位的一热掩码和取反组合得到 | 运行返回/正确性；verify | `get f:special_registers/M032` |
| <a id="v-df1c8bf65d9f"></a>该测例 warpid 等于 threadIdx.x/32，软件身份仍宜选 CTA 内逻辑编号 | 与规格/库对照、运行返回/正确性；verify + spec | `get f:special_registers/M033` |
| <a id="v-d58f66334d11"></a>gridid 在连续 kernel launch 中按次递增 | 运行返回/正确性；verify | `get f:special_registers/M034` |
| <a id="v-30a93589a587"></a>跨 296 CTA 的 globaltimer 散布 256 ns，可作跨 SM 时基 | 运行返回/正确性；verify | `get f:special_registers/M035` |
| <a id="v-d1b50bb1b43a"></a>动态/总 SMEM 大小寄存器读回启动值，4096 字节对照通过 | 运行返回/正确性；verify | `get f:special_registers/M036` |
| <a id="v-2c458d29dc24"></a>二维 CTA 与网格维度的 x/y 坐标对齐 blockIdx/gridDim | 运行返回/正确性；verify | `get f:special_registers/M037` |

## special registers 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-9d576d86907d"></a>动态线程/块/lane/SM/warp 坐标走 S2R，虚拟 warp ID 和容量再提取位域 | SASS 静态检查；SASS cuobjdump | `get f:special_registers/M003` |
| <a id="v-d572f289e458"></a>网格、块和 SM 数等维度从常量区 LDC 获取 | SASS 静态检查；SASS cuobjdump | `get f:special_registers/M004` |
| <a id="v-736fc391de91"></a>块从 32 到 1024 线程时 nwarpid 一直为 64，计每 SM 槽位 | SASS 静态检查、参数扫量；SASS + sweep | `get f:special_registers/M005` |
| <a id="v-dbf3e0eae714"></a>整卡观察到 148 个连续虚拟 SM ID；不将该映射外推分区环境 | SASS 静态检查、运行返回/正确性；SASS + run (D1/D5) | `get f:special_registers/M018` |

## special registers 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-6d7a34ffee55"></a>依赖读取 S2R/LDC 分别约 10.5/3.8 cyc/read | clock64 计时；clock64 dependency-chain latency · 显式依赖链 | `get f:special_registers/M006` |

## special registers 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-39942b573820"></a>grid 大小不能被 cluster_dim 整除会在启动时失败 | 运行返回/正确性；run (H3) | `get f:special_registers/M031` |
