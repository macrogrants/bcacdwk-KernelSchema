# vectorized ldst：按拼法选择计量窗口

以实际地址对齐、访问宽度和生成的 load/store 条数选择数据；PTX 向量写法可能被后端拆分。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#ld-global) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## vectorized ldst：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-91ecd3b13a91"></a>`ld.global-gather` | 实测 bandwidth 1625 GB/s | 原变体未单列测法 · 独立试验 f:vectorized_ldst/M025 · event + ncu · 1600 万元素逐 lane 随机索引使顺序的 3349 GB/s 和 100% sector 利用降至 1625 GB/s 和 22.2%。 | `get i:ld.global-gather/merged` · memory_bandwidth.csv:13 |
| <a id="v-93bb25d4e743"></a>`ld.global.nc` | 实测 bandwidth 955 GB/s | 原变体未单列测法 · 独立试验 f:vectorized_ldst/M020 · ncu (GEMV broadcast, random+verify) · .nc 和普通读实测 955.5/954.8 GB/s，L1 hit 都是 87.83%；未测到独立纹理回写流量。 | `get i:ld.global.nc/merged` · memory_bandwidth.csv:11 |
| <a id="v-1553e622477f"></a>`ld.global.v1.b32` | 实测 bandwidth 4001 GB/s | 原变体未单列测法 · 独立试验 f:vectorized_ldst/M011 · cudaEvent + ncu · 连续 512 MB，1184 block×256 线程，32/64/128-bit 分别 4001/5682/5909 GB/s。 | `get i:ld.global.v1.b32/merged` · memory_bandwidth.csv:2 |
| <a id="v-52e113b81fc8"></a>`ld.global.v2.b64` | 实测 bandwidth 5682 GB/s | 原变体未单列测法 · 独立试验 f:vectorized_ldst/M011 · cudaEvent + ncu · 连续 512 MB，1184 block×256 线程，32/64/128-bit 分别 4001/5682/5909 GB/s。 | `get i:ld.global.v2.b64/merged` · memory_bandwidth.csv:3 |
| <a id="v-38d1bfa0548e"></a>`ld.global.v4-rowgather` | 实测 bandwidth 6174 GB/s | 原变体未单列测法 · 独立试验 f:vectorized_ldst/M024 · event + ncu, random idx shuffle · 16384×4096 的逐行 gather，v4 顺序/随机 token 为 6297/6174 GB/s，两者 sector 利用 98.65%。 | `get i:ld.global.v4-rowgather/merged` · memory_bandwidth.csv:14 |
| <a id="v-44d2c14638d4"></a>`ld.global.v4.b32` | 实测 bandwidth 5909 GB/s；实测 alignment 16 byte | 原变体未单列测法 · 独立试验 f:vectorized_ldst/M011 · cudaEvent + ncu · 连续 512 MB，1184 block×256 线程，32/64/128-bit 分别 4001/5682/5909 GB/s。 · f:vectorized_ldst/M012 · event + ncu calibration · 32-bit 的 4.19M 次负载受 LSU 发射约束，128-bit 的 DRAM 利用约 80.7%；7.3 TB/s 为该比例的反推。 · 原变体未单列测法 · 独立试验 f:vectorized_ldst/M015 · per-offset separate process · 128-bit 的自然对齐是 16 B，偏移 1/2/4/8/12 B 均在执行时失败。 | `get i:ld.global.v4.b32/merged` · memory_bandwidth.csv:4、memory_bandwidth.csv:6 |
| <a id="v-21dd60c8f6dc"></a>`ld.global.v8.b32` | 实测 bandwidth 6450 GB/s；实测 alignment 32 byte | 原变体未单列测法 · 独立试验 f:vectorized_ldst/M013 · inline PTX bench + ncu, random+verify · 真正 256-bit 单指令在 148 block 为 3621 GB/s，对照 128-bit 2208；4736 block 的对照为 6450/6320。 · 原变体未单列测法 · 独立试验 f:vectorized_ldst/M016 · per-offset separate process · 256-bit 要求 32 B 对齐，偏移 16 B 在该形态失败。 | `get i:ld.global.v8.b32/merged` · memory_bandwidth.csv:5、memory_bandwidth.csv:7 |
| <a id="v-30cc34178603"></a>`ld.global` | 实测 latency-L1 38 cyc/load（依赖结果的回读）；实测 latency-L2 296 cyc/load；实测 latency-DRAM 670 cyc/load；实测 latency-L1hit 206 cyc | 原变体未单列测法 · 独立试验 f:vectorized_ldst/M029 · clock64 pointer-chase · 单 warp 指针链≤128 KB 约 38–39 cyc/load，4–64 MB 约 296–382，256 MB 约 670；保留其独立探针口径。 | `get i:ld.global/merged` · memory_bandwidth.csv:8、memory_bandwidth.csv:9、memory_bandwidth.csv:10 |
| <a id="v-0c5cd7ce7fb2"></a>`st.global` | 实测 bandwidth 2335 GB/s | 原变体未单列测法 · 独立试验 f:vectorized_ldst/M022 · ncu + timing, verify OK · 512 MB 流式写各缓存操作约 2335 GB/s，L1 hit 为 0%。 | `get i:st.global/merged` · memory_bandwidth.csv:12 |

## vectorized ldst 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-25782d900e6d"></a>SASS 负载/存储宽度由向量总位数决定，8–256 位对应不同 LDG/STG 宽度修饰。 | cuobjdump SASS matrix；SASS 静态检查 | `get f:vectorized_ldst/M001` |
| <a id="v-4a399c0bd39c"></a>v4.b64 和 v8.b32 在 Blackwell 可各生成一条 256-bit 访存指令。 | SASS；SASS 静态检查 | `get f:vectorized_ldst/M003` |
| <a id="v-28df6135df7f"></a>256-bit LDG 默认 ENL2，evict_first 变为 EFL2；128-bit 形态没有对应字段。 | SASS；SASS 静态检查 | `get f:vectorized_ldst/M005` |
| <a id="v-b6792ce44aba"></a>.ca/.cg/.cs/.lu/.cv 的读各有 SASS 对应；.cg 表现 GPU 作用域并绕过 L1。 | SASS；SASS 静态检查 | `get f:vectorized_ldst/M007` |
| <a id="v-780aeb6977a7"></a>L1 normal/last/first/unchanged/no_allocate 分别为普通/EL/EF/EU/NA。 | SASS；SASS 静态检查 | `get f:vectorized_ldst/M008` |
| <a id="v-91b192bbee74"></a>原探针以 ptxas 13.0 和 13.2 对照 24 个指令编码一致；旧工具目标支持另查。 | SASS diff；SASS 静态检查 · gpu=[sm_103a]，toolkit=[ptxas 13.2] | `get f:vectorized_ldst/M010` |
| <a id="v-09407078c5a4"></a>显式 __ldg 或 const 加 restrict 可产生 LDG.E.CONSTANT，仅 const 的测试生成普通 LDG。 | SASS；SASS 静态检查 | `get f:vectorized_ldst/M019` |
| <a id="v-9eafb25e5fba"></a>向量存取周围可使用已汇编的 L1/L2 预取、丢弃与策略类指令。 | SASS；SASS 静态检查 | `get f:vectorized_ldst/M031` |

## vectorized ldst 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-408597ccc913"></a>v4.b32、v2.b64、标量 b128 均生成 128-bit LDG；测试中 b128 不能再向量化。 | compile probe；编译可接受性 | `get f:vectorized_ldst/M002` |
| <a id="v-9bc10f2b3856"></a>sm_103a 的 ptxas 13.2 在 v8.b16 用例异常退出。 | compile probe；编译可接受性 · gpu=[sm_103a]，toolkit=[ptxas 13.2] | `get f:vectorized_ldst/M004` |
| <a id="v-99e07820fdec"></a>该种直接写入指令的 L2 eviction 修饰要求 v8.b32 或 v4.b64。 | compile probe；编译可接受性 | `get f:vectorized_ldst/M006` |
| <a id="v-5899c5a487c1"></a>此组同配置比较中，256-bit 在并发线程较少时获益较大；具体扫表另见 M017。 | timing + analysis；运行前后计时 | `get f:vectorized_ldst/M014` |
| <a id="v-51d978041088"></a>64 KB 复用 64 次、148 block 时 .ca/默认/.cs 约 0.048 ms，.cg 约 0.186 ms。 | ncu, random+verify (neg-control src-offset 256/256 mismatch)；NCU 计数器、随机输入/种子、负对照、运行返回/正确性 · timing=[ncu]，dimensions=[64KB] | `get f:vectorized_ldst/M021` |
| <a id="v-803996c33d11"></a>单次访问本样本各种策略均 0.009 ms；高复用 .cg/.lu 用时约为常规策略的 3.9 倍。 | timing；运行前后计时 | `get f:vectorized_ldst/M023` |
| <a id="v-d286b8647f1c"></a>T=16384、H=4096、top4 的 v4 gather 用时 0.085 ms，unpermute gather-reduce 0.208 ms。 | event + ncu；NCU 计数器 · timing=[ncu]，dimensions=[6297 GB, 6452 GB] | `get f:vectorized_ldst/M032` |
| <a id="v-b6ad80a49d62"></a>本 MoE hidden=4096 的连续行读取，作者将 v4 作为优选宽度；需结合具体网格规模。 | event + ncu；NCU 计数器 | `get f:vectorized_ldst/M033` |
| <a id="v-b218b6be7bc2"></a>把 fp16 字节读成 float 未触发错误，示例为 −0.0423 对正确值 15.8642。 | run, self-negative-control；负对照、运行返回/正确性 | `get f:vectorized_ldst/M035` |
| <a id="v-03094926555a"></a>纯读缓存策略在该用例无数值差异；跨 kernel 的 __ldg 检验 1048576 项均无 stale，同一 kernel 写后用 __ldg 再读同址在规范中未定义。 | run, random + cross-kernel test；随机输入/种子、运行返回/正确性 | `get f:vectorized_ldst/M036` |

## vectorized ldst 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-2f0467ba57e0"></a>load 接受 L2 预取尺寸 64/128/256 B；store 拒绝该尺寸，wt 与 L1 evict_first 也不兼容。 | compile probe；编译可接受性 · dimensions=[64B, 128B, 256B] | `get f:vectorized_ldst/M009` |
| <a id="v-07605df0b78a"></a>128-bit 的自然对齐是 16 B，偏移 1/2/4/8/12 B 均在执行时失败。 | per-offset separate process；方法类别见本行报告方法/试验名 | `get f:vectorized_ldst/M015` |
| <a id="v-cfe7fe2de959"></a>256-bit 要求 32 B 对齐，偏移 16 B 在该形态失败。 | per-offset separate process；方法类别见本行报告方法/试验名 | `get f:vectorized_ldst/M016` |
| <a id="v-5dc12165f14e"></a>128-bit 未对齐和 gather/scatter 越界分别在运行时报对齐与非法内存错误。 | run；运行返回/正确性 | `get f:vectorized_ldst/M034` |

## vectorized ldst 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-e807d975816d"></a>连续 512 MB，1184 block×256 线程，32/64/128-bit 分别 4001/5682/5909 GB/s。 | cudaEvent + ncu；NCU 计数器 · timing=[cudaEvent, ncu]，dimensions=[512MB, 32b, 4001 GB, 64b, 5682 GB, 128b, 5909 GB] | `get f:vectorized_ldst/M011` |
| <a id="v-0ea951108bfb"></a>32-bit 的 4.19M 次负载受 LSU 发射约束，128-bit 的 DRAM 利用约 80.7%；7.3 TB/s 为该比例的反推。 | event + ncu calibration；NCU 计数器 | `get f:vectorized_ldst/M012` |
| <a id="v-a6eafcd4c8fa"></a>真正 256-bit 单指令在 148 block 为 3621 GB/s，对照 128-bit 2208；4736 block 的对照为 6450/6320。 | inline PTX bench + ncu, random+verify；NCU 计数器、随机输入/种子、运行返回/正确性 · timing=[ncu]，dimensions=[2208 GB, 3621 GB] | `get f:vectorized_ldst/M013` |
| <a id="v-47a9bf438184"></a>线程规模 148→4736 block 的独立扫描，v1/v4/v8 从 655/2207/3587 增至 3934/6314/6266 GB/s。 | timing sweep；运行前后计时、参数扫量 | `get f:vectorized_ldst/M017` |
| <a id="v-90c7d8b2ced6"></a>标量负载约饱和在 3900–4000 GB/s，148 block 时 256-bit 对标量约 5.5 倍。 | timing；运行前后计时 · dimensions=[4000 GB, 6300 GB] | `get f:vectorized_ldst/M018` |
| <a id="v-56854d74fb98"></a>.nc 和普通读实测 955.5/954.8 GB/s，L1 hit 都是 87.83%；未测到独立纹理回写流量。 | ncu (GEMV broadcast, random+verify)；NCU 计数器、随机输入/种子、运行返回/正确性 · timing=[ncu]，dimensions=[954.8 GB] | `get f:vectorized_ldst/M020` |
| <a id="v-f4d43e640a2c"></a>512 MB 流式写各缓存操作约 2335 GB/s，L1 hit 为 0%。 | ncu + timing, verify OK；NCU 计数器、运行前后计时、运行返回/正确性 · timing=[ncu]，dimensions=[512MB, 2335 GB] | `get f:vectorized_ldst/M022` |
| <a id="v-408654ba7c6a"></a>16384×4096 的逐行 gather，v4 顺序/随机 token 为 6297/6174 GB/s，两者 sector 利用 98.65%。 | event + ncu, random idx shuffle；NCU 计数器、随机输入/种子 · timing=[ncu]，dimensions=[3654 GB, 6297 GB, 6174 GB] | `get f:vectorized_ldst/M024` |
| <a id="v-fe2daac7c8a6"></a>1600 万元素逐 lane 随机索引使顺序的 3349 GB/s 和 100% sector 利用降至 1625 GB/s 和 22.2%。 | event + ncu；NCU 计数器 · [n=16]；timing=[ncu]，dimensions=[3349 GB, 1625 GB] | `get f:vectorized_ldst/M025` |
| <a id="v-ff4e71dd6849"></a>无复用 v4 gather 存寄存器/SMEM 的随机行结果为 6174/6185 GB/s。 | event；方法类别见本行报告方法/试验名 · dimensions=[6185 GB] | `get f:vectorized_ldst/M026` |
| <a id="v-44c1892f8493"></a>随机双射 v4 scatter 校验通过，带宽 6303 GB/s。 | event；方法类别见本行报告方法/试验名 · dimensions=[6303 GB] | `get f:vectorized_ldst/M027` |
| <a id="v-1eb3cb6c2edd"></a>top-k 合并每个输出 token 一个 block 做 gather-reduce 为 6428 GB/s；按行原子加 2320 GB/s。 | event, random bijection + neg-control (wrong mapping 63/64 mismatch)；随机输入/种子、负对照 · dimensions=[6428 GB, 2320 GB] | `get f:vectorized_ldst/M028` |
| <a id="v-1712c2515876"></a>单 warp 指针链≤128 KB 约 38–39 cyc/load，4–64 MB 约 296–382，256 MB 约 670；保留其独立探针口径。 | clock64 pointer-chase；clock64 计时 · [single-warp]；workload=[warp pointer]，timing=[clock64]，dimensions=[128KB, 256KB, 1MB, 64MB, 126MB, 256MB] · 依赖结果的回读 | `get f:vectorized_ldst/M029` |
| <a id="v-f2083df24902"></a>v4 经寄存器再写 SMEM 为 6205 GB/s；16 B cp.async.cg 为 6194 GB/s。 | SASS + event, verify OK；SASS 静态检查、运行返回/正确性 · dimensions=[6205 GB, 16B, 6194 GB] | `get f:vectorized_ldst/M030` |
