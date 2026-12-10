# 缓存驻留与驱逐：按拼法选择计量窗口

驱逐策略、cache operator 与工作集决定实际驻留。可汇编的 cache hint 仍需用命中率、流量或延迟检验。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#cache-control) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 缓存驻留与驱逐：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-6d342099ff50"></a>`createpolicy.fractional.L2::evict_last` | 实测 speedup 2.32 x | 原变体未单列测法 · 独立试验 f:cache_control/M017 · ncu + clock64 · fractional evict_last 配 cache_hint 后热读约 197K→85K cyc、DRAM 1.21→1.05 GB。 · f:cache_control/M019 · ncu dram__bytes · 32 MB 热缓冲跨 6 次读，驻留少读回约 160 MB。 | `get i:createpolicy.fractional.L2::evict_last/merged` · memory_bandwidth.csv:45 |
| <a id="v-0c2bd622afd3"></a>`discard.global.L2` | 判词 note net-negative | 原变体未单列测法 · 独立试验 f:cache_control/M016 · ncu + timing · 丢冷行使热数据 L2 hit 33.99%→58.18%，逐条 CCTL 让总耗时增至约 5–7 倍。 | `get i:discard.global.L2/merged` · memory_bandwidth.csv:48 |
| <a id="v-eecfaebb2e60"></a>`ld.global.L1::evict_last` | 实测 l1-promote 45.3 percent | 原变体未单列测法 · 独立试验 f:cache_control/M027 · ncu + timing · 倾斜样本把热权重标 evict_last、冷权重留常规替换，L1 hit 由 1.2% 升到 45.3%。 | `get i:ld.global.L1::evict_last/merged` · memory_bandwidth.csv:47 |
| <a id="v-57e355c7212c"></a>`prefetch.global.L2` | 实测 speedup 2.56 x | 原变体未单列测法 · 独立试验 f:cache_control/M011 · clock64 · 128 个 block 把并行计算从 0 加到 200000 次，预取的后继读加速由 1.74 倍升至 2.56 倍。 | `get i:prefetch.global.L2/merged` · memory_bandwidth.csv:46 |

## 缓存驻留与驱逐：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-42bca4901347"></a>`discard.global.L2 [b], 128;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-discard) | rc=0 · 0020: CCTL.E.RML2 [R2] · `fd6851b63b83b62d` | rc=0 · 0020: CCTL.E.RML2 [R2] · `6316db39f51c4318` | rc=0 · 0020: CCTL.E.RML2 [R2] · `f591d25c1ba87b01` |

## 缓存驻留与驱逐 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-934db277530c"></a>L1/L2 预取、L2 evict_last 预取、丢弃与降级分别对应 CCTL 的 PF1/PF2/PML2/RML2/DML2。 | cuobjdump SASS；SASS 静态检查 | `get f:cache_control/M001` |
| <a id="v-38d20cdbafe3"></a>createpolicy 用 uniform ALU 打包 64 位描述符，常数 fraction 可折叠。 | SASS；SASS 静态检查 | `get f:cache_control/M005` |
| <a id="v-760e09f09f15"></a>带 L2 hint 的读写仍是 LDG/STG，策略在 descriptor；bulk prefetch 用 UBLKPF.L2。 | SASS；SASS 静态检查 | `get f:cache_control/M006` |
| <a id="v-555ba9987f4e"></a>L1 evict_normal/last/first/unchanged/no_allocate 分别对应缺省、EL、EF、EU、NA 的 LDG。 | SASS；SASS 静态检查 | `get f:cache_control/M007` |
| <a id="v-876721c007f8"></a>sm_100a 的 ptxas 12.8.93/13.2 对缓存操作编码一致；12.8 不接受 sm_103a。 | SASS diff；SASS 静态检查 · gpu=[sm_100a, sm_103a]，toolkit=[ptxas 12.8.93] | `get f:cache_control/M008` |
| <a id="v-c5f62854b703"></a>discard 对整条 128 B L2 行失效且不回写。 | SASS；SASS 静态检查 · dimensions=[128B] | `get f:cache_control/M014` |

## 缓存驻留与驱逐 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-8a5661a8aabd"></a>受测 discard 长度参数只接受 128 B。 | compile probe；编译可接受性 | `get f:cache_control/M002` |
| <a id="v-e70a7f2f2021"></a>fractional policy 需要 eviction 修饰且仅接收一个 fraction；range 的次级优先级为 evict_unchanged、长度寄存器为 u32。 | compile probe；编译可接受性 | `get f:cache_control/M003` |
| <a id="v-b88566da952b"></a>applypriority 可设置 evict_normal 以降级缓存行。 | compile + ncu；编译可接受性、NCU 计数器 | `get f:cache_control/M004` |
| <a id="v-845290a2dd3a"></a>512 MB、单 warp、领先 32 次预取将 L2 sector hit 从 2.88% 提到 20.15%。 | ncu -c1 -s1；NCU 计数器 · [single-warp]；workload=[warp lead]，dimensions=[512MB] | `get f:cache_control/M009` |
| <a id="v-bedc32d1304c"></a>128 个 block 把并行计算从 0 加到 200000 次，预取的后继读加速由 1.74 倍升至 2.56 倍。 | clock64；clock64 计时 · timing=[clock64] · 初次冷态 | `get f:cache_control/M011` |
| <a id="v-7837751562c5"></a>脏写后立刻 discard 再读，约 99.9999% 不符；先以 512 MB 逐出再丢弃的对照通过。 | random hash write/read compare, 2 seeds；随机输入/种子 · dimensions=[512MB] | `get f:cache_control/M015` |
| <a id="v-35e6488c3576"></a>丢冷行使热数据 L2 hit 33.99%→58.18%，逐条 CCTL 让总耗时增至约 5–7 倍。 | ncu + timing；NCU 计数器、运行前后计时 · timing=[ncu]，dimensions=[128B] · 初次冷态 | `get f:cache_control/M016` |
| <a id="v-0c1f380566f0"></a>32 MB 热缓冲跨 6 次读，驻留少读回约 160 MB。 | ncu dram__bytes；NCU 计数器 · dimensions=[1.05GB, 160MB, 32MB] | `get f:cache_control/M019` |
| <a id="v-3d748f9f90fc"></a>64×2 MB tile、MT=8，改变网格遍历次序使 3.10→1.55 ms，叠加驻留后 0.62 ms。 | ncu + timing；NCU 计数器、运行前后计时 · workload=[Grid swizzle]，timing=[ncu]，dimensions=[64×2, 128MB, 1.06GB, 137MB] | `get f:cache_control/M022` |
| <a id="v-f607b419111f"></a>24 个专家的 Zipf 样本中只保护热专家 5.23→3.78 ms，再对冷数据 discard 为 4.68 ms。 | ncu + timing；NCU 计数器、运行前后计时 · timing=[ncu]，dimensions=[6MB, 144MB, 582MB, 569MB] · 初次冷态 | `get f:cache_control/M025` |
| <a id="v-e8cf2c576486"></a>均匀专家分布中使用热保护后 6.39→5.74 ms。 | timing；运行前后计时 · dimensions=[1.11GB] | `get f:cache_control/M026` |
| <a id="v-c602bdd8783d"></a>倾斜样本把热权重标 evict_last、冷权重留常规替换，L1 hit 由 1.2% 升到 45.3%。 | ncu + timing；NCU 计数器、运行前后计时 · timing=[ncu] · 初次冷态 | `get f:cache_control/M027` |
| <a id="v-27afa0e51f6c"></a>512 个工作项中最热三个专家占 239；按 token 计数识别热集合。 | sampling；方法类别见本行报告方法/试验名 | `get f:cache_control/M028` |
| <a id="v-50e5fcddeeab"></a>倾斜权重时 LRU 基线已约 75% L2 hit；约 30% 改善上限为作者估算。 | analysis + ncu；NCU 计数器 · timing=[ncu] | `get f:cache_control/M029` |
| <a id="v-3460ef95d3f0"></a>越界 64 GB 的预取完成，同地址全局负载触发访问错误。 | run；运行返回/正确性 · dimensions=[64GB] | `get f:cache_control/M031` |
| <a id="v-63178637320b"></a>设备查询报告 L2 126 MB、最大持久化 79 MB、最大 access policy window 128 MB（原单位）。 | cudaDeviceGetAttribute；方法类别见本行报告方法/试验名 · dimensions=[126MB, 79MB, 128MB] | `get f:cache_control/M033` |

## 缓存驻留与驱逐 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-80eb9e258406"></a>128 次/线程的 L2 预取发射约 3090 cyc，128 KB 的 DRAM 取数约 17800 cyc。 | clock64；clock64 计时 · dimensions=[128KB] | `get f:cache_control/M010` |
| <a id="v-d990734105c4"></a>单 warp 领先距离扫描每次读约 708 cyc，禁用预取约 534 cyc；共享 GPU 的命中率波动。 | ncu, honest limitation；NCU 计数器 · [Single-warp, single-warp]；workload=[warp lead, warp throughput]，timing=[ncu] | `get f:cache_control/M012` |
| <a id="v-c8f042fe3c25"></a>128 KB 的逐访问 CCTL 与块 UBLKPF 发射分别约 3090、1533 cyc，后继读分别提速 1.74–2.56、1.47 倍。 | SASS + clock64；SASS 静态检查、clock64 计时 · [single-thread]；workload=[tile issue]，timing=[clock64]，dimensions=[128KB, 128×1024] | `get f:cache_control/M013` |
| <a id="v-05f4a99e2e44"></a>fractional evict_last 配 cache_hint 后热读约 197K→85K cyc、DRAM 1.21→1.05 GB。 | ncu + clock64；clock64 计时、NCU 计数器 · dimensions=[1.05GB] | `get f:cache_control/M017` |
| <a id="v-fb6b85fae926"></a>range evict_last 的热读约 86K cyc，DRAM 1.05 GB。 | ncu；NCU 计数器 · dimensions=[1.05GB] | `get f:cache_control/M018` |
| <a id="v-f97be27fcfae"></a>host 持久化窗口 hitRatio=1 时热读 197K→133K cyc，DRAM 1.21→1.05 GB。 | ncu + clock64；clock64 计时、NCU 计数器 · timing=[ncu, clock64]，dimensions=[1.05GB] | `get f:cache_control/M020` |
| <a id="v-62dbfac51b2d"></a>把缓存行从 evict_last 降至 evict_normal 后复读约 95K cyc，维持优先级约 56K cyc。 | clock64；clock64 计时 | `get f:cache_control/M021` |
| <a id="v-9b2c5b8964ea"></a>该指针链 L1/L2 为约 206/296 cyc；cg/no_allocate 走 L2，保留与另一指针链的独立口径。 | clock64 pointer-chase；clock64 计时 · timing=[clock64] · 依赖结果的回读 | `get f:cache_control/M023` |
| <a id="v-485cb9b76dd2"></a>同一线程对不同地址连续发 CCTL，每条 L2/L1 预取、discard、降级各约 106/107/133/123 cyc；range policy 227 cyc。 | clock64；clock64 计时 · [single-thread]；timing=[clock64] · 背靠背 | `get f:cache_control/M024` |
| <a id="v-bd30633a50c6"></a>持久化上限约 79 MB，热集从 48 增至 110 MB，耗时 154K→646K cyc。 | clock64；clock64 计时 · dimensions=[48MB, 79MB, 110MB] | `get f:cache_control/M030` |

## 缓存驻留与驱逐 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-63fd69add422"></a>无效 L2 policy 句柄测试未见结果差异或错误。 | random hash compare；随机输入/种子 | `get f:cache_control/M032` |
| <a id="v-c76058e75c9c"></a>64/128/256 B 的 L2 预取长度提示生成带 LTC 的负载；store 汇编拒绝相应修饰。 | SASS/compile；SASS 静态检查、编译可接受性 · dimensions=[64B, 128B, 256B] | `get f:cache_control/M034` |

## discard.global.L2 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-d9ea75ff06ab"></a>`discard.global.L2` | pointer-chase cache control、旁路或 scratch sweep 是测量工况，不是 CCTL.E.RML2 指令 issue/latency。 | `原字段复核` · `get i:discard.global.L2/merged` |
