# tcgen05 st：按拼法选择计量窗口

先看 TMEM 的写入形态及何处 wait::st；单次提交、背靠背发射和可见完成分别选窗。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#tcgen05-st) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 st：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-96809bbe0fb8"></a>`tcgen05.st.32x32b.x8` | 实测 throughput 4 cyc/st（尾端等待） | 原变体未单列测法 · 独立试验 f:tcgen05_st/M030 · F2 · 256 条写末尾一次 wait，x1/x8/x32 的持续间隔约 2/4/16 cyc/st。 · f:tcgen05_st/M025 · D2 · 128×16 BF16 A 共 4096 B，四 warp 并行各写 x8；按该持续间隔约 1024 B/cyc。 | `get i:tcgen05.st.32x32b.x8/merged` · memory_bandwidth.csv:20 |
| <a id="v-4411b33bddf7"></a>`tcgen05.st.32x32b` | 实测 latency 15 cyc（显式依赖链） | 原变体未单列测法 · 独立试验 f:tcgen05_st/M029 · F1 · 32x32b.x1/x8/x32 写加 wait 的依赖完成分别约 12/15/27 cyc。 | `get i:tcgen05.st.32x32b/merged` · memory_bandwidth.csv:19 |

## tcgen05 st 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-dfdd29a61d97"></a>TMEM 写对应 STTM，受测基本编码为 0x79ed。 | cuobjdump；SASS 静态检查 | `get f:tcgen05_st/M001` |
| <a id="v-1ad1ee015d7e"></a>同族 M001 的 STTM 助记符由另一 finding 重述。 | SASS；SASS 静态检查 | `get f:tcgen05_st/M002` |
| <a id="v-e4a1b53127f0"></a>wait::st 编为 FENCE.VIEW.ASYNC.T；单独 st 后编译器没有隐式 wait。 | A6 SASS；SASS 静态检查 | `get f:tcgen05_st/M003` |
| <a id="v-27fb044ca321"></a>写的半字展开用 unpack::16b，生成 EXPAND16BIT；pack::16b 在写上被拒。 | A3 ptxas + spec §9.7.17.8.4；编译可接受性、与规格/库对照 · dimensions=[16b] | `get f:tcgen05_st/M004` |
| <a id="v-9dc71fe2957b"></a>32x32b 用基础 STTM，16x64/128/256b 对应各 datapath 宽度，xN 另给寄存器组数。 | A4 SASS；SASS 静态检查 · dimensions=[32x32, 16x64, 16x128, 16x256] | `get f:tcgen05_st/M005` |
| <a id="v-a2005f437dff"></a>16x32bx2 拆前后半 warp 两次 STTM，第二次地址有半区列偏移。 | A5 SASS；SASS 静态检查 · dimensions=[16x32] | `get f:tcgen05_st/M006` |
| <a id="v-de7418595310"></a>16x32bx2 的写按 taddr、半区立即数、源寄存器顺序排列。 | A2 ptxas；编译可接受性 · dimensions=[16x32] | `get f:tcgen05_st/M007` |
| <a id="v-8b6ef6bdd921"></a>写和读共享形状×num 上限，每线程最多 128 个寄存器。 | A1 ptxas sweep；编译可接受性、参数扫量 · dimensions=[32x32, 16x64, 16x32, 16x128, 16x256] | `get f:tcgen05_st/M008` |
| <a id="v-5ebd10b707d7"></a>st 使用 .b32、.sync.aligned；不接受 red 或 cta_group，展开用 unpack::16b。 | A7 ptxas；编译可接受性 · dimensions=[16b] | `get f:tcgen05_st/M009` |

## tcgen05 st 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-847efdc18dd1"></a>形状要求与寄存器数量不等时汇编报错。 | A8/G1；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M010` |
| <a id="v-0d8c1af383ec"></a>对同形状，写入单元按与 ld 相同的线程、寄存器到行列公式定位，见读族 M008–M012。 | B1 fingerprint decode via known `.32x32b` ld map + matched random roundtrip；随机输入/种子 · dimensions=[32x32, 16x64, 2b, 16x128, 4b, 16x256, 8b, 16x32] | `get f:tcgen05_st/M012` |
| <a id="v-1e916971319d"></a>37 个合法普通组合用两个随机种子写回再读，全数通过。 | B1a；方法类别见本行报告方法/试验名 · dimensions=[32x32] | `get f:tcgen05_st/M013` |
| <a id="v-6663cb996346"></a>unpack::16b 将源高低半字分别写入相邻两列的低半字，各列高半清零。 | B2；方法类别见本行报告方法/试验名 · dimensions=[16b] | `get f:tcgen05_st/M014` |
| <a id="v-7d6953083d50"></a>写 unpack 后用读 pack 回收，在两种形状和三个种子上位级相同。 | B2；方法类别见本行报告方法/试验名 · dimensions=[32x32, 16x128] | `get f:tcgen05_st/M015` |
| <a id="v-98c1d0cac908"></a>16x32bx2 避免两半覆盖需要 off≥num，unpack 时需 off≥2num。 | B1b random sweep；随机输入/种子、参数扫量 · dimensions=[16x32] | `get f:tcgen05_st/M016` |
| <a id="v-8d4728f561eb"></a>故意用等寄存器数的其他形状读回出现 96–254 个错误，配对形状全部正确。 | B1c；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M017` |
| <a id="v-6f50be7dd359"></a>每 lane 的寄存器数按形状为 num、2num 或 4num，上限 128。 | B5/A；方法类别见本行报告方法/试验名 · dimensions=[32x32, 16x64, 16x32, 16x128, 16x256] | `get f:tcgen05_st/M018` |
| <a id="v-1f5a751fc60e"></a>STTM 异步返回，完工由 wait::st 追踪。 | C1；方法类别见本行报告方法/试验名 · 完成往返 | `get f:tcgen05_st/M019` |
| <a id="v-1df84b3e7f9f"></a>同线程写后直接读，3 个种子有无 wait 均看到新值，范围限本次观测。 | C3；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M021` |
| <a id="v-853c1627bfb8"></a>同线程读后覆盖，无 wait::ld 仍读得旧值、末读新值；协议仍以规定的 wait 为准。 | C5；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M022` |
| <a id="v-b0fc30c67999"></a>将 A 用 32x32b 写 TMEM，3 个种子的 MMA 结果均 8192/8192 且最大误差零。 | D1；方法类别见本行报告方法/试验名 · dimensions=[32x32] | `get f:tcgen05_st/M023` |
| <a id="v-2dcd4b75e980"></a>K-major BF16 A 的列 c 以一对半字容纳 A[m,2c] 与 A[m,2c+1]。 | D1；方法类别见本行报告方法/试验名 · dimensions=[32x32] | `get f:tcgen05_st/M024` |
| <a id="v-af69a7037142"></a>128 列的单次分配内，A 占 [0,8)，D 位于列 64，两者正确共存。 | D3；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M026` |
| <a id="v-fe6beb9869cd"></a>MMA 后读回、做 scale+bias、写回、wait::st、再累加 MMA，3 个种子全对。 | E1；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M027` |
| <a id="v-7000d80aff90"></a>同区域按顺序多次 st，再 wait::st 后观察到最后一次写入。 | E3/C5 WAR；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M028` |
| <a id="v-f8f660cfe668"></a>分配 32 列但写列 200、500 可静默完成。 | G2；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M034` |
| <a id="v-347812f31a4a"></a>没有 alloc 且以 taddr=0 写入时未报告错误。 | G2；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M036` |
| <a id="v-2fa0c273d028"></a>用 16x64b 写后改按 32x32b 读，仅 1/64 正确；同形状读回为 64/64。 | G3 random；随机输入/种子 · dimensions=[16x64, 32x32] | `get f:tcgen05_st/M037` |
| <a id="v-5fc019039120"></a>写后无 wait 即交 MMA 读取属竞态，小样本通过未建立顺序保证。 | G4/E caveat；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M038` |
| <a id="v-be34bac48dd2"></a>释放 TMEM 后再写的用例超时。 | G5；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M039` |
| <a id="v-96d7bf07cbce"></a>只有 16/32 lane 执行 .sync.aligned 写入的用例挂起。 | G6；方法类别见本行报告方法/试验名 · [32 lanes] | `get f:tcgen05_st/M040` |

## tcgen05 st 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-9640d3ea977a"></a>ptxas 12.9/13.0/13.2 的 STTM 与等待编码一致；13.2 的 O0/O3 对照亦一致。 | A9；方法类别见本行报告方法/试验名 · toolkit=[ptxas 12.9] | `get f:tcgen05_st/M011` |
| <a id="v-a401dca62f99"></a>没有先行写的 warp 等待约 11 cyc；另一 warp 连发 400 条写时相同。 | C2；方法类别见本行报告方法/试验名 · workload=[warp that, warp idle] | `get f:tcgen05_st/M020` |
| <a id="v-75f65ac03fcc"></a>32x32b.x1/x8/x32 写加 wait 的依赖完成分别约 12/15/27 cyc。 | F1；方法类别见本行报告方法/试验名 · dimensions=[32x32] · 显式依赖链、完成往返 | `get f:tcgen05_st/M029` |

## tcgen05 st 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-27a02b3bfe12"></a>128×16 BF16 A 共 4096 B，四 warp 并行各写 x8；按该持续间隔约 1024 B/cyc。 | D2；方法类别见本行报告方法/试验名 · [4 warps]；workload=[warps each]，dimensions=[128×16, 4096 B, 32x32, 1024 B] · 完成往返 | `get f:tcgen05_st/M025` |
| <a id="v-1de8c6e5eb58"></a>256 条写末尾一次 wait，x1/x8/x32 的持续间隔约 2/4/16 cyc/st。 | F2；方法类别见本行报告方法/试验名 · 尾端等待 | `get f:tcgen05_st/M030` |
| <a id="v-fac2eef9eee1"></a>写的时延及发射开销随总寄存器数和数据量而变。 | F5；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M031` |
| <a id="v-e40937a990f9"></a>256 次 x8 写基线 4.04 cyc/st，同时读 400 次时为 4.18，整数自旋对照 4.04。 | F3；方法类别见本行报告方法/试验名 · dimensions=[32x32] · 尾端等待 | `get f:tcgen05_st/M032` |
| <a id="v-4f5288d40602"></a>与 64 或 256 个 MMA 并行时均约 4.05 cyc/st，基线 4.04。 | F4；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M033` |

## tcgen05 st 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-d87345b27a84"></a>写列 1000、5000 越出物理 TMEM，会在执行时报非法访问。 | G2；方法类别见本行报告方法/试验名 | `get f:tcgen05_st/M035` |
