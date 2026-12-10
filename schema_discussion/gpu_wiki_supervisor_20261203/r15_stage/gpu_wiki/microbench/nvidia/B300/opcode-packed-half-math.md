# 半精度打包运算：按拼法选择计量窗口

半精度打包操作需区分每条指令和每个元素。看完整 SASS 和打包的 lane，再决定哪些独立链能填满管线。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#fma-rn-relu-f16x2) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 半精度打包运算：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-0b6e5d457d73"></a>`fma.rn.relu.f16x2` · `HFMA2.RELU` | 实测 speedup 1.14 x | clock64 · 独立试验 f:packed_half_math/M034 · microbench · 纯计算探针里融合 ReLU 和 SAT 分别加速 1.14、2.10 倍 | `get i:fma.rn.relu.f16x2/merged` · instruction_measured.csv:31 |
| <a id="v-272620818709"></a>`min.f16x2` · `HMNMX2` | 实测 latency 2 cyc | clock64 · 独立试验 f:packed_half_math/M022 · clock64 dependency-chain · packed 乘加、乘、加约 4 cyc/op，HMNMX2 约 2 | `get i:min.f16x2/merged` · instruction_measured.csv:30 |
| <a id="v-b25105a5a909"></a>`mul.f16x2` · `HMUL2` | 实测 latency 4 cyc | clock64 · 独立试验 f:packed_half_math/M022 · clock64 dependency-chain · packed 乘加、乘、加约 4 cyc/op，HMNMX2 约 2 | `get i:mul.f16x2/merged` · instruction_measured.csv:28 |
| <a id="v-8e250535b3c6"></a>`sub.f16x2` · `HADD2` | 实测 latency 4 cyc | clock64 · 独立试验 f:packed_half_math/M003 · cuobjdump-SASS · 减法走 HADD2 并对源取负，BF16 使用 BF16_V2 · f:packed_half_math/M022 · clock64 dependency-chain · packed 乘加、乘、加约 4 cyc/op，HMNMX2 约 2 | `get i:sub.f16x2/merged` · instruction_measured.csv:32 |

## 半精度打包运算 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-63e31070eb74"></a>成对乘法用 HMUL2，BF16 加 BF16_V2 类型 | SASS 静态检查；cuobjdump-SASS | `get f:packed_half_math/M001` |
| <a id="v-216656ef2d09"></a>成对乘加用 HFMA2，简单加法也可被折成乘一再加 | SASS 静态检查；cuobjdump-SASS | `get f:packed_half_math/M002` |
| <a id="v-e0ccce56765a"></a>减法走 HADD2 并对源取负，BF16 使用 BF16_V2 | SASS 静态检查；cuobjdump-SASS | `get f:packed_half_math/M003` |
| <a id="v-22265b13153d"></a>半精度极值用 HMNMX2，谓词选 min/max，NaN 传播有专用修饰 | SASS 静态检查；cuobjdump-SASS | `get f:packed_half_math/M004` |
| <a id="v-48eed8dd7cba"></a>neg/abs 由 HADD2 的源操作数修饰实现 | SASS 静态检查；cuobjdump-SASS | `get f:packed_half_math/M005` |
| <a id="v-02e83cf1d680"></a>set 给浮点 1/0 或按半字给全一/零的掩码，取决于输出类型 | SASS 静态检查；cuobjdump-SASS | `get f:packed_half_math/M006` |
| <a id="v-f7334986781a"></a>HSETP2 一次产生低半和高半的两个谓词 | SASS 静态检查；cuobjdump-SASS | `get f:packed_half_math/M007` |
| <a id="v-2d43833c6dde"></a>两个 FP32 压成半精度对分别用 F2FP 的 F16/BF16 PACK_AB | SASS 静态检查；cuobjdump-SASS | `get f:packed_half_math/M008` |
| <a id="v-70ae6fc8db44"></a>两种半精度的 ReLU 修饰在所试算术中仅适用于 FMA | 编译可接受性；ptxas-legality | `get f:packed_half_math/M009` |
| <a id="v-1f69692fe3de"></a>所试 add/mul/sub/fma 的 SAT、FTZ 适用于 F16x2，BF16x2 被拒 | 编译可接受性；ptxas-legality | `get f:packed_half_math/M010` |
| <a id="v-0748cb35cd06"></a>SAT、ReLU 可编码在同一条半精度 SASS 中 | SASS 静态检查；cuobjdump-SASS | `get f:packed_half_math/M015` |
| <a id="v-83b4b0d8d224"></a>标量半精度 FMA 也使用双宽 HFMA2，只占一 lane | SASS 静态检查；cuobjdump-SASS + microbench · [one lane] | `get f:packed_half_math/M018` |
| <a id="v-e1f2504d800a"></a>双输入窄化第一源置高半、第二源置低半，1/2 输入得到低 2 高 1 | SASS 静态检查；probe + SASS | `get f:packed_half_math/M023` |
| <a id="v-d8faa5e8eef7"></a>BF16 尾声可用 BF16 PACK_AB、HFMA2.BF16_V2.RELU 和存储，结果位级吻合 | SASS 静态检查、随机输入/种子；random + SASS | `get f:packed_half_math/M028` |
| <a id="v-5a9bec50af29"></a>融合 ReLU 每元素从两条降一条，饱和从三条降一条 | SASS 静态检查；construction/SASS | `get f:packed_half_math/M033` |
| <a id="v-85ff3b7bcfd8"></a>立即数 1.0 在 F16/BF16 的编码各为 0x3c00/0x3f80 | SASS 静态检查；SASS/encoding | `get f:packed_half_math/M035` |
| <a id="v-8fa9ddc21e9f"></a>sm_103a 上 ptxas 13.0/13.2 代码一致；sm_90a 上 12.8/13.2 操作码集合一致 | SASS 静态检查；cuobjdump-SASS cross-version | `get f:packed_half_math/M036` |

## 半精度打包运算 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-bdceb917a304"></a>SAT 钳至 [0,1]，正无穷给 1，NaN 给 0 | 方法类别见本行报告方法/试验名；probe | `get f:packed_half_math/M011` |
| <a id="v-e4f5f00c919c"></a>ReLU 将负值清零，正无穷与 NaN 均保留 | 方法类别见本行报告方法/试验名；probe (opposite NaN handling vs .sat) | `get f:packed_half_math/M012` |
| <a id="v-3ca7619a4de5"></a>FTZ 会清零次正规输入和结果，包括乘法的 2^-18 样例 | 方法类别见本行报告方法/试验名；probe | `get f:packed_half_math/M013` |
| <a id="v-765810a13002"></a>默认 min/max 遇一个 NaN 取另一数，NaN 修饰改为传播 | 方法类别见本行报告方法/试验名；probe | `get f:packed_half_math/M014` |
| <a id="v-14fd7b0cfcf4"></a>十万随机对的受支持 FMA、乘、加、减等形态逐 lane 对齐参考；BF16 SAT 的适用性以 M010 为准 | 随机输入/种子、逐元素/位对照；random bit-exact vs double-intermediate + __double2half/bfloat16 RNE · [N=100000] | `get f:packed_half_math/M016` |
| <a id="v-ceaf53b892cc"></a>FMA 单次舍入与分开的乘加在约 49% 样本上有差别 | 随机输入/种子；random | `get f:packed_half_math/M017` |
| <a id="v-19f6cde6b449"></a>每对元素的 affine+ReLU 尾声只需转换、HFMA2.RELU、存储，40 万元素一致 | 随机输入/种子、逐元素/位对照；random bit-exact · [N=4] | `get f:packed_half_math/M024` |
| <a id="v-edd9580c7868"></a>逐列打包和逐 token 广播两种 scale 均通过位级验证 | 随机输入/种子；random | `get f:packed_half_math/M025` |
| <a id="v-8a6c89e6a43b"></a>成对 residual 加法及接在 affine+ReLU 后的组合均逐位正确 | 随机输入/种子；random | `get f:packed_half_math/M026` |
| <a id="v-7865c23774e8"></a>SwiGLU 在 FP32 近似 EX2 算 SiLU，最后以成对乘法合并，超越函数最大相对误差 9.4e-4 | 随机输入/种子；random vs double | `get f:packed_half_math/M027` |
| <a id="v-a529e42e83d0"></a>TMEM 的连续列落入连续寄存器；相邻累加列打包、融合 ReLU、写出，三种种子均正确 | 方法类别见本行报告方法/试验名；real-hardware tcgen05 (d1) | `get f:packed_half_math/M029` |
| <a id="v-fc0060fb07d9"></a>成对 FP16 再窄化到 E4M3/E5M2 的结果与 CUDA FP8 类型逐位相符，40 万元素 | 随机输入/种子、逐元素/位对照；random bit-exact (d2) · [N=4] | `get f:packed_half_math/M030` |
| <a id="v-d632bc39b804"></a>近似 tanh GELU 相对精确 erf 版本的最大绝对误差 1.4e-3 | 随机输入/种子；random vs double (d3) | `get f:packed_half_math/M031` |
| <a id="v-314e4c7d64de"></a>真实尾声 NCU DRAM 66%、计算 39%，瓶颈落在访存 | NCU 计数器；ncu-SOL | `get f:packed_half_math/M032` |
| <a id="v-a766293e905d"></a>纯计算探针里融合 ReLU 和 SAT 分别加速 1.14、2.10 倍 | 方法类别见本行报告方法/试验名；microbench | `get f:packed_half_math/M034` |
| <a id="v-c762d3bd2096"></a>十万随机对含 84816 个真钳位 lane；交换高低参考在四种运算均触发大量错误 | 随机输入/种子、负对照；random + neg-control · [N=1] | `get f:packed_half_math/M037` |
| <a id="v-32f0bee6e833"></a>逐列 scale 正常时零错，向后错一列则 131072 项全错 | 随机输入/种子、负对照；random + neg-control | `get f:packed_half_math/M038` |
| <a id="v-384071f93e8e"></a>把打包高低颠倒会静默出错，5000 对随机输入全错 | 随机输入/种子、负对照；random neg-control | `get f:packed_half_math/M039` |
| <a id="v-156f81ccc11c"></a>F16 超过 65504 可溢出无穷；SAT 将无穷/NaN 变 1/0，ReLU 保留 | 方法类别见本行报告方法/试验名；probe | `get f:packed_half_math/M040` |
| <a id="v-f5c0e78597b7"></a>同一寄存器位型随指令类型解释，BF16 的 3.5 用 F16 解释得 2.1875 | 方法类别见本行报告方法/试验名；probe | `get f:packed_half_math/M041` |

## 半精度打包运算 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-c8ad675a687d"></a>依赖限制自动打包时，显式双宽/标量为 36931/18833 GElem/s | clock64 计时；clock64/throughput dependency-chain microbench · 显式依赖链 | `get f:packed_half_math/M019` |

## 半精度打包运算 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-c9d930aa0b06"></a>独立标量存在足够 ILP 时 ptxas 会自动打包，元素吞吐可与显式向量持平 | SASS 静态检查；microbench + SASS | `get f:packed_half_math/M020` |
| <a id="v-4180fb8e8a72"></a>F16x2 与 BF16x2 元素吞吐比 1.00，整卡约 37 TElem/s，乘加约 75 TFLOP/s | NCU 计数器；ncu/microbench (ILP=8 & 16 agree) · [ILP=8] | `get f:packed_half_math/M021` |
| <a id="v-7a894d85ba75"></a>packed 乘加、乘、加约 4 cyc/op，HMNMX2 约 2 | clock64 计时；clock64 dependency-chain | `get f:packed_half_math/M022` |
