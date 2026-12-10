# warp reduction：按拼法选择计量窗口

按 op、dtype 和目标选择 REDUX 或 CREDUX。独立归约吞吐、每条等价输入字节及链上等待不能互换。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](warp-collectives.md#credux-max-f32) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## warp reduction：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-0450a3296fb0"></a>`match.sync.any.b32` · `MATCH.ANY` | 实测 latency 94 cyc | clock64 · 独立试验 f:warp_reduction/M030 · clock64 dependency-chain (single warp &lt;&lt;&lt;1,32&gt;&gt;&gt;, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 · f:warp_reduction/M033 · clock64 · MATCH 的所测依赖时延 94 周期，未随输入分布变化 | `get i:match.sync.any.b32/merged` · instruction_measured.csv:38 |
| <a id="v-df3b59d92d59"></a>`redux.sync.add.f32` · `none` | 判词 legality rejected | ptxas · 独立试验 f:warp_reduction/M006 · ptxas-legality · 所测 ptxas 拒绝 FP32 的 redux.add；softmax 分母需其他归约 | `get i:redux.sync.add.f32/merged` · instruction_measured.csv:35 |
| <a id="v-8167b00fbe3a"></a>`redux.sync.add.u32` · `REDUX.SUM` | 实测 latency 71 cyc | clock64 · 独立试验 f:warp_reduction/M030 · clock64 dependency-chain (single warp &lt;&lt;&lt;1,32&gt;&gt;&gt;, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 · f:warp_reduction/M031 · clock64 · 全 warp 整数和用 1 条/71 周期，对照树 10 条/161 周期 | `get i:redux.sync.add.u32/merged` · instruction_measured.csv:33 |
| <a id="v-aa23961fe703"></a>`redux.sync.max.f32` · `CREDUX.MAX.F32` | 实测 latency 31 cyc | clock64；单 warp 1×32，依赖链，重复取最小；f:warp_reduction/M030 · 独立试验 f:warp_reduction/M030 · clock64 dependency-chain (single warp &lt;&lt;&lt;1,32&gt;&gt;&gt;, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 · f:warp_reduction/M032 · clock64 · 极值 CREDUX 的 29–31 周期比整数和的 71 周期短 | `get i:redux.sync.max.f32/merged` · instruction_measured.csv:34 |
| <a id="v-3b24e442621a"></a>`shfl.sync.bfly.b32` · `SHFL.BFLY` | 实测 latency 53 cyc | clock64 · 独立试验 f:warp_reduction/M030 · clock64 dependency-chain (single warp &lt;&lt;&lt;1,32&gt;&gt;&gt;, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 | `get i:shfl.sync.bfly.b32/merged` · instruction_measured.csv:36 |
| <a id="v-393515f40e3d"></a>`vote.sync.ballot.b32` · `VOTE.ANY` | 实测 latency 30 cyc | clock64 · 独立试验 f:warp_reduction/M030 · clock64 dependency-chain (single warp &lt;&lt;&lt;1,32&gt;&gt;&gt;, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 | `get i:vote.sync.ballot.b32/merged` · instruction_measured.csv:37 |

## warp reduction 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-d52e91e9a69e"></a>u32/s32 整数和用 REDUX.SUM，结果在统一寄存器 | SASS 静态检查；cuobjdump-SASS | `get f:warp_reduction/M001` |
| <a id="v-a5078564988a"></a>位与、或、异或分别用 REDUX、REDUX.OR、REDUX.XOR | SASS 静态检查；cuobjdump-SASS | `get f:warp_reduction/M002` |
| <a id="v-116b5b210e57"></a>u32/s32 极值用 CREDUX.MIN/MAX，并保留有符号后缀 | SASS 静态检查；cuobjdump-SASS | `get f:warp_reduction/M003` |
| <a id="v-0284757a2914"></a>FP32 极值在此 Blackwell 目标用 CREDUX.MIN/MAX.F32 | SASS 静态检查；cuobjdump-SASS | `get f:warp_reduction/M004` |
| <a id="v-61ca1c3d136e"></a>绝对值最大并传播 NaN 用 CREDUX.MAXABS.F32.NAN | SASS 静态检查；cuobjdump-SASS | `get f:warp_reduction/M005` |
| <a id="v-917813f0dc62"></a>四种 shuffle 映射相应 SHFL；统一输入可能让编译器消去操作 | SASS 静态检查；cuobjdump-SASS | `get f:warp_reduction/M007` |
| <a id="v-ff95c63c6312"></a>ballot 写 mask 寄存器，any/all/uni 的目标码分别选 ANY/ALL/EQ | SASS 静态检查；cuobjdump-SASS | `get f:warp_reduction/M008` |
| <a id="v-8a02157138c4"></a>32/64 位的 match.any/all 对应 MATCH.ANY/ALL，64 位带 U64 | SASS 静态检查；cuobjdump-SASS | `get f:warp_reduction/M009` |
| <a id="v-c17b4da530d1"></a>整数归约从所试 sm_80 支持，sm_75 拒；浮点极值在 sm_100+ 通过，sm_90a 拒 | 编译可接受性；ptxas multi-target | `get f:warp_reduction/M010` |
| <a id="v-bcbceebb686e"></a>warp 整数和用 1 条 REDUX，蝶形对照为 5 SHFL 加 5 IADD | SASS 静态检查；SASS count | `get f:warp_reduction/M013` |
| <a id="v-aeb5e457730e"></a>match 单条完成一组相等比较，替代逐 lane 广播比较循环 | SASS 静态检查；SASS/analysis | `get f:warp_reduction/M023` |
| <a id="v-3a4b442124a7"></a>ptxas 对操作与类型、shuffle 的模式和掩码、match 宽度及 ballot 目标寄存器作合法性检查 | 编译可接受性；ptxas-legality | `get f:warp_reduction/M037` |
| <a id="v-78913b5e7519"></a>13.2 下 sm_100a 和 sm_103a 的已测 warp 集合操作码一致 | 编译可接受性；ptxas multi-target | `get f:warp_reduction/M039` |

## warp reduction 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-2dd9b5126e06"></a>所测 ptxas 拒绝 FP32 的 redux.add；softmax 分母需其他归约 | 编译可接受性；ptxas-legality | `get f:warp_reduction/M006` |

## warp reduction 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-5d4dc89a1dd4"></a>64 个 warp 随机输入中所试整数、浮点极值及逻辑归约均对齐 CPU | 随机输入/种子、host/CPU 参考；random vs CPU · [64 warps] | `get f:warp_reduction/M011` |
| <a id="v-b54e13d684a2"></a>统一寄存器的归约结果自然供 32 lane 读取，广播检查零错 | 随机输入/种子；random · [32 lanes] | `get f:warp_reduction/M012` |
| <a id="v-017eb0124e28"></a>任一 NaN 在 .NaN 的最大绝对值归约中向所有 lane 传播 | 随机输入/种子；random | `get f:warp_reduction/M014` |
| <a id="v-12cd99e99059"></a>shuffle 参数高位编码宽度，up 与 down/bfly/idx 用不同钳位下界 | 方法类别见本行报告方法/试验名；probe | `get f:warp_reduction/M015` |
| <a id="v-7a01cb3e6105"></a>五级 butterfly 可让所有 lane 得到总归约，idx 可广播指定 lane | 随机输入/种子；random | `get f:warp_reduction/M016` |
| <a id="v-866b25768259"></a>up/down 分别支持前缀/后缀传播，width=8 时各八 lane 互相独立 | 随机输入/种子；random | `get f:warp_reduction/M017` |
| <a id="v-2b2b4a9bf014"></a>返回谓词可判断源 lane 是否越界，越界时保留本 lane 值 | 随机输入/种子；random | `get f:warp_reduction/M018` |
| <a id="v-069e32d02ac2"></a>ballot 的第 i 位反映 lane i，any/all 检查存在/全真 | 随机输入/种子；random | `get f:warp_reduction/M019` |
| <a id="v-db05bad5f621"></a>vote.uni 在所有活动谓词同值时为真，真假混合则为假 | 随机输入/种子；random | `get f:warp_reduction/M020` |
| <a id="v-f5739f07e561"></a>match.any 给出与当前 lane 同值的 lane 掩码，可按 expert 分组 | 随机输入/种子；random | `get f:warp_reduction/M021` |
| <a id="v-6f22314439ed"></a>match.all 在活动值全部相同时给真与满掩码，否则给假与零 | 随机输入/种子；random | `get f:warp_reduction/M022` |
| <a id="v-39fe08285c34"></a>warp argmax 先求 CREDUX 最大值再 ballot 相等 lane，最低置位破平局 | 随机输入/种子、host/CPU 参考；random vs CPU | `get f:warp_reduction/M024` |
| <a id="v-aabdd9dfb88d"></a>先屏蔽首选 lane 再做最大归约可求第二名 | 随机输入/种子、host/CPU 参考；random vs CPU | `get f:warp_reduction/M025` |
| <a id="v-5dca32638d10"></a>softmax 的最大值用 redux，浮点总和用蝶形 shuffle，本例最大误差约 5e-8 | 随机输入/种子、host/CPU 参考；random vs CPU | `get f:warp_reduction/M026` |
| <a id="v-93d3a21ca046"></a>200 token 随机 router 样例的 top2 softmax 对齐 CPU | 随机输入/种子、host/CPU 参考；random vs CPU | `get f:warp_reduction/M027` |
| <a id="v-9dadd4df383c"></a>同 expert 的 peers 做低位掩码 popc 求组内序，leader 每组只做一次分配原子 | 随机输入/种子、host/CPU 参考；random vs CPU | `get f:warp_reduction/M028` |
| <a id="v-b3e9c2d23c45"></a>直方图、前缀扫描、分组 scatter 在 4096 个随机 expert 上构成连续分组与双射 | 随机输入/种子、host/CPU 参考；random vs CPU · [N=4096] | `get f:warp_reduction/M029` |
| <a id="v-9e4df571dc36"></a>全 warp 整数和用 1 条/71 周期，对照树 10 条/161 周期 | clock64 计时；clock64 | `get f:warp_reduction/M031` |
| <a id="v-41e14b2a8e67"></a>极值 CREDUX 的 29–31 周期比整数和的 71 周期短 | clock64 计时；clock64 | `get f:warp_reduction/M032` |
| <a id="v-4f46c16a7615"></a>饱和 grid 每 launch 的 REDUX/树分别 0.010/0.023 ms，NCU 的指令和用时比另报 3.6/2.06 | NCU 计数器、运行前后计时；ncu + timing | `get f:warp_reduction/M034` |
| <a id="v-7a62725571e9"></a>全 warp 执行却只声明低 16 lane 属未定义情形，这次仍得到全 warp 的结果 | 负对照；回原子 /measured_via · [32 lanes] | `get f:warp_reduction/M035` |
| <a id="v-dd76d68d76c1"></a>分歧分支用真实活动掩码，相应子组分别归约通过 | 随机输入/种子；random | `get f:warp_reduction/M036` |
| <a id="v-b7a0a0efb1d3"></a>非均一随机数据能揭露 shuffle、match、min 的错参照，统一值会掩盖错误 | 负对照；neg-control | `get f:warp_reduction/M038` |

## warp reduction 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-9844e6065feb"></a>依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 | clock64 计时；clock64 dependency-chain (single warp &lt;&lt;&lt;1,32&gt;&gt;&gt;, min-of-many) · [single warp] · 显式依赖链 | `get f:warp_reduction/M030` |
| <a id="v-13e430c58826"></a>MATCH 的所测依赖时延 94 周期，未随输入分布变化 | clock64 计时；clock64 | `get f:warp_reduction/M033` |
