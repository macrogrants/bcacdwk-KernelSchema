# tcgen05 wait：按拼法选择计量窗口

等待哪一类 TMEM 操作由 wait 的变体决定；应把前序工作和观测者一起列入时延条件。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#tcgen05-wait) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 wait：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-a86d11474c5f"></a>`tcgen05.wait` | 判词 coverage ld-only | 原变体未单列测法 · 独立试验 f:tcgen05_wait/M025 · F1/FU1 · 64 次 MMA 仅用 wait::ld 得到部分累加 2901.69，commit 后为 2906.01，说明要用正确完成通道 · f:tcgen05_wait/M027 · F4 · 混合 load/store/MMA/cp 之后一个 wait::ld 只覆盖 load | `get i:tcgen05.wait/merged` · sync_async.csv:48 |
| <a id="v-74cce349ddb9"></a>`tcgen05.wait::ld` | 实测 latency 2 cyc（完成往返）；判词 partial-lane no-hang | 原变体未单列测法 · 独立试验 f:tcgen05_wait/M018 · D5/G1/D3 · 已完成时第二次 wait::ld 接近计钟底数，最小约 2 cyc · f:tcgen05_wait/M019 · G6 · 无待写入时第二次 wait::st 仍约 14 cyc，ld 的额外开销接近零 · 原变体未单列测法 · 独立试验 f:tcgen05_wait/M012 · C2 · 半 warp 跳过 wait 的未定义输入这次仍通过，不能作可移植收敛保证 | `get i:tcgen05.wait::ld/merged` · sync_async.csv:46、sync_async.csv:49 |
| <a id="v-9090b438166e"></a>`tcgen05.wait::st` | 实测 latency 14 cyc | 原变体未单列测法 · 独立试验 f:tcgen05_wait/M019 · G6 · 无待写入时第二次 wait::st 仍约 14 cyc，ld 的额外开销接近零 | `get i:tcgen05.wait::st/merged` · sync_async.csv:47 |

## tcgen05 wait：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-ff2357c150f2"></a>`tcgen05.wait::ld.sync.aligned;`<br>load-side instance, compare tmem-load-plain where a returned register is consumed · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-wait) | rc=255 · Instruction 'tcgen05.wait' not supported on .target 'sm_103' · `039790618c4adb24` | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 · `838db8c829efa0c2` | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 · `5904e32e98078881` |

## tcgen05 wait 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-ad5823e0f8cb"></a>仅有 wait::ld 和 wait::st 两种，不能组合或等待 cp/mma | 编译可接受性；A1 ptxas | `get f:tcgen05_wait/M001` |
| <a id="v-9617fd806626"></a>ld 等待表现为带寄存器依赖的 NOP，st 等待为 FENCE.VIEW.ASYNC.T | SASS 静态检查；A4 cuobjdump | `get f:tcgen05_wait/M004` |
| <a id="v-7cf88b592560"></a>32 lane 应共同执行 aligned 形式，各自等待自身先前发出的操作 | 方法类别见本行报告方法/试验名；B1 · [32 lanes] · 完成往返 | `get f:tcgen05_wait/M007` |
| <a id="v-dd18f4b529e5"></a>ld 与 st 的完成通道分开，依赖控制与视图 fence 不能互换 | 方法类别见本行报告方法/试验名；B4 | `get f:tcgen05_wait/M009` |
| <a id="v-6506f29e16e4"></a>若仅有同线程寄存器 RAW，去掉十六个显式等待的 GEMM 五种种子各 8192/8192 | 方法类别见本行报告方法/试验名；E3 | `get f:tcgen05_wait/M015` |
| <a id="v-1d51d9071b3f"></a>CTA 同步不负责 TCGEN 的异步完成；同线程寄存器依赖仍由 scoreboard 处理 | 方法类别见本行报告方法/试验名；E6/H1 | `get f:tcgen05_wait/M017` |
| <a id="v-fe067f1bc972"></a>空等待、重复等待或错通道在此探针没报错，完成保证仍按通道判断 | 方法类别见本行报告方法/试验名；J1/J2/J5/J6/J3 | `get f:tcgen05_wait/M022` |
| <a id="v-241f78665512"></a>不能用本线程 wait 等待另一 CTA 的读写 | 方法类别见本行报告方法/试验名；J7 | `get f:tcgen05_wait/M024` |
| <a id="v-8f3f892a9cd2"></a>cp 的短延迟可使错用 wait::ld 也偶然读对，正式依赖应由 commit 覆盖 | 方法类别见本行报告方法/试验名；F2/ | `get f:tcgen05_wait/M026` |
| <a id="v-048aaa8c63df"></a>到达加等待的 mbarrier 往返 53 cyc，ld/st 的轻量 wait 分别约 2/14 cyc | 方法类别见本行报告方法/试验名；H2 · 完成往返 | `get f:tcgen05_wait/M029` |
| <a id="v-ea4a547cfa36"></a>ld.red 的 wait 同样依赖寄存器；1024 个载入和每 lane 对 32 列的最大值都正确 | 方法类别见本行报告方法/试验名；FU4 | `get f:tcgen05_wait/M031` |
| <a id="v-37db268989a7"></a>译码显示 wait 的 NOP 读取 LDTM 分配的 scoreboard 槽0，与填充 NOP 的零等待掩码不同 | SASS 静态检查；FU3 nvdisasm -hex | `get f:tcgen05_wait/M032` |

## tcgen05 wait 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-2085a470dfec"></a>.sync 与 .aligned 都是必需，修饰顺序可交换 | 方法类别见本行报告方法/试验名；A2 | `get f:tcgen05_wait/M002` |
| <a id="v-f29fa148e8a6"></a>两次 ld wait 与三次 st wait 的计数均逐条还原 | 方法类别见本行报告方法/试验名；A5 | `get f:tcgen05_wait/M005` |
| <a id="v-b49dbe1e87f6"></a>一次 wait::ld 覆盖线程之前四个独立载入，1024/1024 | 方法类别见本行报告方法/试验名；B2/B6 | `get f:tcgen05_wait/M008` |
| <a id="v-b9ded4ae2431"></a>同 warp 先 ld 再覆盖同处的实验，即使省显式 wait 仍得到旧值，五种种子各 256/256 | 方法类别见本行报告方法/试验名；B-WAR | `get f:tcgen05_wait/M010` |
| <a id="v-d2a5b78653eb"></a>完整 warp 的 wait::ld 样例随机 256/256 | 方法类别见本行报告方法/试验名；C1 · [32-lane] | `get f:tcgen05_wait/M011` |
| <a id="v-4a099ad9edbf"></a>半 warp 跳过 wait 的未定义输入这次仍通过，不能作可移植收敛保证 | 方法类别见本行报告方法/试验名；C2 | `get f:tcgen05_wait/M012` |
| <a id="v-5391c716dbcd"></a>部分 lane 提前退出后再执行集体 TMEM 操作，可静默返回错误数据 | 方法类别见本行报告方法/试验名；C3 · [32 lanes] | `get f:tcgen05_wait/M013` |
| <a id="v-cfc74d0fcc17"></a>wait 的 aligned 是编程合同，生成的 NOP/fence 自身没有硬件线程会合语义 | 方法类别见本行报告方法/试验名；C4 | `get f:tcgen05_wait/M014` |
| <a id="v-3e2cf97ac63b"></a>同 warp 的 ld 后 MMA 覆盖实验捕获第一次结果，加删 wait::ld 均未见覆盖竞态 | 方法类别见本行报告方法/试验名；E5 | `get f:tcgen05_wait/M016` |
| <a id="v-407909c1eb6a"></a>已捕获到寄存器再释放 TMEM 的随机对照 256/256 | 方法类别见本行报告方法/试验名；J8 | `get f:tcgen05_wait/M023` |
| <a id="v-8ea9b429d2db"></a>64 次 MMA 仅用 wait::ld 得到部分累加 2901.69，commit 后为 2906.01，说明要用正确完成通道 | 方法类别见本行报告方法/试验名；F1/FU1 · [NMMA=64] · 完成往返 | `get f:tcgen05_wait/M025` |
| <a id="v-eb7294904363"></a>混合 load/store/MMA/cp 之后一个 wait::ld 只覆盖 load | 方法类别见本行报告方法/试验名；F4 | `get f:tcgen05_wait/M027` |
| <a id="v-c9731b4dc7b4"></a>四个 warp 各等自身 load，8192/8192，对其他 warp 无完成保证 | 方法类别见本行报告方法/试验名；F5/I3 · [4-warp] | `get f:tcgen05_wait/M028` |
| <a id="v-21e4d6c1dac0"></a>ld wait 不提供全局或共享顺序，st wait 含异步 TMEM 写视图 fence | 方法类别见本行报告方法/试验名；H5 | `get f:tcgen05_wait/M030` |
| <a id="v-ae377e4b67d5"></a>NCU 显示 long/short scoreboard 0.44/0.71，barrier/membar 为零，调度器可切换 warp | NCU 计数器；FU6/G5 ncu | `get f:tcgen05_wait/M033` |
| <a id="v-475d8e429239"></a>重型异步链若漏正确完成能读到部分结果，轻载入竞态窗口小的通过观察不能作一般保证 | 方法类别见本行报告方法/试验名；FU2 · 完成往返 | `get f:tcgen05_wait/M034` |

## tcgen05 wait 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-bc79b63f356b"></a>无寄存器操作数及可选 group/cluster，完成对象限定发起线程 | 编译可接受性；A3 ptxas | `get f:tcgen05_wait/M003` |
| <a id="v-3a0a8b6b16f6"></a>省略 wait::st 时后续全局写可移到 STTM 之前，加上后保持顺序 | SASS 静态检查；A-bonus SASS | `get f:tcgen05_wait/M006` |

## tcgen05 wait 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-aec68f9bc5bd"></a>已完成时第二次 wait::ld 接近计钟底数，最小约 2 cyc | 方法类别见本行报告方法/试验名；D5/G1/D3 · 背靠背 | `get f:tcgen05_wait/M018` |
| <a id="v-de1ef082a936"></a>无待写入时第二次 wait::st 仍约 14 cyc，ld 的额外开销接近零 | 方法类别见本行报告方法/试验名；G6 | `get f:tcgen05_wait/M019` |
| <a id="v-0260a3805911"></a>x1/x128 的 ld+wait 发起窗口都约 3 cyc，缺实际消费点时不能推出读出完成时延 | 方法类别见本行报告方法/试验名；G2 | `get f:tcgen05_wait/M020` |
| <a id="v-c99ed77aae20"></a>ld wait 占一个发射槽；st wait 还付视图 fence 成本，合批对后者更重要 | 方法类别见本行报告方法/试验名；G4/G3/I2 | `get f:tcgen05_wait/M021` |

## tcgen05.wait 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-563c18eb2f26"></a>`tcgen05.wait` | 空 wait::ld 标本到 EXIT 只有 LDC/NOP/EXIT；真实 ld+wait+consume 的 13 个形状簇有测时但只适用整段。PC0 wait 可能含 entry fragment，不能作为单 wait 的 cycles。 | `原字段复核；wait_attribution.b300.v1` · `get i:tcgen05.wait/merged` |
