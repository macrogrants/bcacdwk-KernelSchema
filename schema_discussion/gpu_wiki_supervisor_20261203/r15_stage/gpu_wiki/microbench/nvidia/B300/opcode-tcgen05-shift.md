# tcgen05 shift：按拼法选择计量窗口

查看 shift 是独立指令还是融合进 MMA 修饰符，再检查 A 来源和相对 PC。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#tcgen05-mma-ashift) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 shift：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-7ff42486f510"></a>`tcgen05.mma.ashift` | 判词 semantics read-then-shift | 原变体未单列测法 · 独立试验 f:tcgen05_shift/M034 · H.1 random M128N128K16 · MMA 的 .ashift 在读取 A 后执行同样的组内下移，最高行保留旧值。 | `get i:tcgen05.mma.ashift/merged` · sync_async.csv:55 |
| <a id="v-ed48e6d57c90"></a>`tcgen05.shift.down` | 实测 latency 145 cyc（背靠背、完成往返）；判词 semantics 1-row-down | 原变体未单列测法 · 独立试验 f:tcgen05_shift/M037 · J.1 clock64 · 单发约 46 cyc；含 commit+mbarrier 的完成约 145–172 cyc，其中通知往返约 126 cyc。 · 原变体未单列测法 · 独立试验 f:tcgen05_shift/M007 · B.1 random, 4 seeds · 数据沿行移动，执行后行 m 获得原行 m+1。 · f:tcgen05_shift/M009 · B.5 · 在 taddr.column 起的 8 列（32 B）窗口内生效。 · f:tcgen05_shift/M010 · B semantics · 128 个 datapath 分成 4 组，每 32 行独立移位。 | `get i:tcgen05.shift.down/merged` · sync_async.csv:53、sync_async.csv:54 |

## tcgen05 shift：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-e102040ede1a"></a>`mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p;`<br>M128N128, F16 inputs K16, F32 D, idesc 0x08200010 · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) | rc=255 · Instruction 'tcgen05.mma' not supported on .target 'sm_103'；Feature '.cta_group::1' not supported on .target 'sm_103'；Feature '.kind::f16' not supported on .target 'sm_103'；Feature '.ashift' not supported on .target 'sm_103' · `eb0a4fbc76154b18` | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x00b0）；UMOV @0x0050（选段中 2 次，末 PC 0x0070）；UISETP.NE.U32.AND @0x0060；ELECT @0x0080；UTCHMMA.ASHIFT @0x0090；BRA.U.ANY @0x00c0 · `09d01e46b83919e3` | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x00b0）；UMOV @0x0050（选段中 2 次，末 PC 0x0070）；UISETP.NE.U32.AND @0x0060；ELECT @0x0080；UTCHMMA.ASHIFT @0x0090；BRA.U.ANY @0x00c0 · `ae9d6bcb2d0d118f` |

## tcgen05 shift 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-c3aa625b4874"></a>合法形式为 .cta_group::1/2.down，组和方向都是必需项。 | A.1 compile matrix；编译可接受性 | `get f:tcgen05_shift/M001` |
| <a id="v-4414bfe57a02"></a>数据沿行移动，执行后行 m 获得原行 m+1。 | B.1 random, 4 seeds；随机输入/种子 | `get f:tcgen05_shift/M007` |
| <a id="v-205896a0de0f"></a>每条移位一次、一行，无法在一条指令里指定更大距离。 | B.2；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M008` |
| <a id="v-015eb115772c"></a>在 taddr.column 起的 8 列（32 B）窗口内生效。 | B.5；方法类别见本行报告方法/试验名 · [K=16]；dimensions=[32B] | `get f:tcgen05_shift/M009` |
| <a id="v-a03c4980bc2e"></a>128 个 datapath 分成 4 组，每 32 行独立移位。 | B semantics；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M010` |
| <a id="v-c8ec9fb7868d"></a>每组最低行的旧值移出后丢弃，无环绕。 | B.3；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M011` |
| <a id="v-eae1e7b8667a"></a>每组最高行在空出的位置保留旧值。 | B.4；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M012` |
| <a id="v-010b4a4af65d"></a>窗口外 120 列对照未变，证据支持局部移动。 | B.6；方法类别见本行报告方法/试验名 · dimensions=[32B] | `get f:tcgen05_shift/M013` |
| <a id="v-8ff82c29cb89"></a>源和目的共用同一窗口，原地执行。 | C.1；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M014` |
| <a id="v-552ae0db5fc2"></a>宽度固定为 8 列，在整个 128 行上生效；lane 地址未改变范围。 | C.2；方法类别见本行报告方法/试验名 · dimensions=[32B] | `get f:tcgen05_shift/M015` |
| <a id="v-a642d19d7092"></a>列基址须 4 对齐、lane 基址须 32 对齐，违规在运行时报错。 | C.3；方法类别见本行报告方法/试验名 · dimensions=[16B] | `get f:tcgen05_shift/M016` |
| <a id="v-c107bb24de55"></a>窗口越分配界可影响相邻物理列，越 512 列物理边界会报错。 | C.4；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M017` |
| <a id="v-6fa6bfbe98f1"></a>单线程连续 N=1–32 次时，各行从原行 min(组内行+N,31) 取值。 | D.3 random；随机输入/种子 · [single-thread, N=1..32] · 背靠背 | `get f:tcgen05_shift/M018` |
| <a id="v-84782a46f4bc"></a>组内有效位移上限 31，再多发各行仍取最高行值。 | D.4；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M020` |
| <a id="v-d6762c6ad9cd"></a>每次每组丢弃一行且无补零。 | E.1/E.2/E.5 random, 3 seeds；随机输入/种子 | `get f:tcgen05_shift/M021` |
| <a id="v-b91ce5f008bf"></a>受测 ISA 没有逆向移位，丢弃的数据无法由重复 down 恢复。 | E.4；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M022` |
| <a id="v-e6952559baf5"></a>shift 是异步操作，属于 commit 追踪的操作。 | I.1；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M023` |
| <a id="v-df5be8c99982"></a>同 cta_group 的 cp→mma→shift→mma 仅在结尾提交，也得到 16384/16384 正确。 | G/H random；随机输入/种子 | `get f:tcgen05_shift/M024` |
| <a id="v-7e445479b78f"></a>以 wait::st 替代 shift 的完成跟踪，在夹着异步 MMA 的用例中挂起。 | G/H.5' + K.2；方法类别见本行报告方法/试验名 · 完成往返 | `get f:tcgen05_shift/M026` |
| <a id="v-c680bd1fc18c"></a>commit 向 mbarrier 报告对应 shift 完成。 | I.2/I.4；方法类别见本行报告方法/试验名 · 完成往返 | `get f:tcgen05_shift/M027` |
| <a id="v-6c8ef82a4a7d"></a>原子性测试未观察到半幅移位的中间态。 | I.3；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M028` |
| <a id="v-e1acc4e56998"></a>group1 只更改本 CTA 的 TMEM。 | F.1；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M029` |
| <a id="v-ba4e83bbbb78"></a>group2 在两个 CTA 各自的 TMEM 内移位，未跨 CTA 传数据。 | F.3；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M031` |
| <a id="v-eb17d8c1049c"></a>group2 需要成对 CTA 的 cluster 启动；不满足时测试虽未崩溃但数据不可用。 | F.4/L.3；方法类别见本行报告方法/试验名 · [2-CTA] | `get f:tcgen05_shift/M032` |
| <a id="v-2bb5d72faed6"></a>卷积式 MMA→滑动 A→累加 MMA 的数值链通过。 | H.0/H.4/H.5；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M033` |
| <a id="v-3344e21adbf7"></a>同一更新既用 .ashift 又显式 shift 会移动两次。 | H.2；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M035` |
| <a id="v-aacf3fbd87eb"></a>填好 B collector 后移位独立窗口，读取缓存 B 的 MMA 仍有 8192/8192 正确。 | H.3, 3 seeds (NOFILL neg control D1=0/8192)；随机输入/种子、负对照 | `get f:tcgen05_shift/M036` |
| <a id="v-ddfd5c93588c"></a>分配满 512 列仍原地移位正确，未另外分配 scratch。 | K.3；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M040` |
| <a id="v-0291565262d9"></a>未分配或释放后再 shift 的所测情形静默返回。 | L.1/L.4；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M042` |

## tcgen05 shift 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-75b23f51f2c5"></a>测试汇编器拒绝 up/left/right/down2 和 group0/group4。 | A.2 ptxas；编译可接受性 | `get f:tcgen05_shift/M002` |
| <a id="v-915a74ad7b54"></a>移位量固定，立即数、额外寄存器及扩展量修饰均被拒绝。 | A.3 ptxas；编译可接受性 | `get f:tcgen05_shift/M003` |

## tcgen05 shift 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-b006e6d6cc9e"></a>shift 不接受 .sync.aligned。 | A.3 ptxas；编译可接受性 | `get f:tcgen05_shift/M004` |
| <a id="v-93bc372b421c"></a>两组分别生成 UTCSHIFT.DOWN 和 UTCSHIFT.2CTA.DOWN，以 uniform register 传地址。 | A.4 cuobjdump；SASS 静态检查 | `get f:tcgen05_shift/M005` |

## tcgen05 shift 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-10b6b358acb3"></a>每个发射线程执行一次 shift；需要只移一行时由单线程发出。 | A.4 SASS；SASS 静态检查 · [single-thread] | `get f:tcgen05_shift/M006` |
| <a id="v-9937f9c5531f"></a>k 个发射 lane 会产生 k 行的实际位移。 | D.3；方法类别见本行报告方法/试验名 · [single-thread] | `get f:tcgen05_shift/M019` |
| <a id="v-21fd1ca7b507"></a>group2 由 leader 单线程发射，两个 CTA 各 124/124 个应移动行正确。 | F.2 random；随机输入/种子 · [single-thread] | `get f:tcgen05_shift/M030` |
| <a id="v-9ed467862a04"></a>持续发射约 67 cyc/shift，移动多行所需时间随发射次数增长。 | J.2/J.4；方法类别见本行报告方法/试验名 · 背靠背 | `get f:tcgen05_shift/M038` |
| <a id="v-6899f381bf8a"></a>同次比较 128x256b cp 和 shift 单发完成 171/145 cyc，持续间隔均约 67–68 cyc。 | J.3；方法类别见本行报告方法/试验名 · dimensions=[128x256] · 背靠背、完成往返 | `get f:tcgen05_shift/M039` |

## tcgen05 shift 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-b1f9645d3d16"></a>随后用 ld 读移位结果时，用相应 group 的 commit 与 mbarrier 等待。 | G.2/I.2；方法类别见本行报告方法/试验名 | `get f:tcgen05_shift/M025` |
| <a id="v-5f5c6d675f23"></a>单发约 46 cyc；含 commit+mbarrier 的完成约 145–172 cyc，其中通知往返约 126 cyc。 | J.1 clock64；clock64 计时 · 完成往返 | `get f:tcgen05_shift/M037` |
| <a id="v-9095bf51ce75"></a>并发移位下另一 warp 的 ld 发射窗口 1433 对 1434 cyc；等待未提交 shift 的测试可能挂起。 | K.2；方法类别见本行报告方法/试验名 · workload=[block ld/st, block on] · 完成往返 | `get f:tcgen05_shift/M041` |

## tcgen05.mma.ashift 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-80df4ab76c41"></a>`tcgen05.mma.ashift` | M034/M035 给相对正确性、M105 报拒；CycleScope ws/max_shift 轴与融合 .ashift 不相等。A shift 原 shape/二进制缺失。 | `原字段复核；原字段复核；原字段复核` · `get i:tcgen05.mma.ashift/merged` |
