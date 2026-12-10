# 激活函数与 MUFU：按拼法选择计量窗口

把近似指数、倒数或 tanh 放入依赖链时，先核具体 MUFU 编码；估算多个独立元素的速率要另选有并发的试验。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#activation-math) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 激活函数与 MUFU：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-48278b448fa8"></a>`ex2.approx.f32` · `MUFU.EX2` | 实测 latency 14 cyc；实测 throughput 32 thread-op/cyc/SM | clock64 · 独立试验 f:activation_math/M019 · clock64-microbench · EX2 依赖时延 14.0 cyc/op · ncu · 独立试验 f:activation_math/M027 · ncu-pipe-metric sm__inst_executed_pipe_xu · EX2 在 XU 每 SM 每周期 1 warp-inst，即 32 个线程操作 | `get i:ex2.approx.f32/merged` · instruction_measured.csv:2、instruction_measured.csv:3 |
| <a id="v-e59e0490b653"></a>`fma.rn.bf16x2` · `HFMA2` | 实测 throughput 128 bf16-elem/cyc/SM | ncu · 独立试验 f:activation_math/M026 · ncu-pipe-metric · HFMA2 BF16 每 SM 每周期 2 warp-inst，折 128 元素，达峰 99.9% | `get i:fma.rn.bf16x2/merged` · instruction_measured.csv:10 |
| <a id="v-a0fc2e042d06"></a>`fma.rn.f16x2` · `HFMA2` | 实测 throughput (fp16-elem~1cyc~1SM) 128 fp16-elem/cyc/SM；实测 throughput (TElem~1s) 37 TElem/s | ncu · 独立试验 f:activation_math/M025 · ncu-pipe-metric · HFMA2 半精度每 SM 每周期 2 warp-inst，折 128 个元素，达峰 99.9% | `get i:fma.rn.f16x2/merged` |
| <a id="v-7bc858f444f3"></a>`fma.rn.f32` · `FFMA` | 实测 latency 4.06 cyc | clock64 · 独立试验 f:activation_math/M018 · clock64-microbench (fully-unrolled dependency chain) · FFMA 依赖时延 4.06 cyc/op，参考约 4.22 · f:activation_math/M024 · ncu-pipe-metric sm__inst_executed_pipe_fma · FFMA 每 SM 每周期 3.98–4.0 warp-inst，折 128 个 FP32 元素，达峰 99.4% | `get i:fma.rn.f32/merged` · instruction_measured.csv:8 |
| <a id="v-8860a53ce210"></a>`lg2.approx.f32` · `MUFU.LG2` | 实测 latency 18 cyc | clock64 · 独立试验 f:activation_math/M020 · clock64-microbench · LG2 依赖时延 18.0 cyc/op | `get i:lg2.approx.f32/merged` · instruction_measured.csv:5 |
| <a id="v-60d58f1f2c1a"></a>`rcp.approx.f32` · `MUFU.RCP` | 实测 latency 20.04 cyc | clock64 · 独立试验 f:activation_math/M023 · clock64-microbench · RCP 会自逆折叠，交替加 FFMA 再扣去 FFMA 得约 20.04 cyc/op | `get i:rcp.approx.f32/merged` · instruction_measured.csv:4 |
| <a id="v-e8cbf399900f"></a>`rsqrt.approx.f32` · `MUFU.RSQ` | 实测 latency 18 cyc | clock64 · 独立试验 f:activation_math/M022 · clock64-microbench · RSQ 依赖时延 18.0 cyc/op | `get i:rsqrt.approx.f32/merged` · instruction_measured.csv:7 |
| <a id="v-e30e771cdf36"></a>`tanh.approx.f32` · `MUFU.TANH` | 实测 latency 18 cyc | clock64 · 独立试验 f:activation_math/M021 · clock64-microbench · TANH 依赖时延 18.0 cyc/op | `get i:tanh.approx.f32/merged` · instruction_measured.csv:6 |

## 激活函数与 MUFU：按拼法选择计量窗口 · 另一个原行给出的窗口与结果

| 变体 | 具名字段和原值 | 实际窗及限制 | 对应原记录 |
| --- | --- | --- | --- |
| <a id="v-7538c8542750"></a>`fma.rn.f16x2` | throughput 128 fp16-elem/cyc/SM | ncu；各独立旁证的测法和结果 f:activation_math/M025；ncu-pipe-metric；HFMA2 半精度每 SM 每周期 2 warp-inst，折 128 个元素，达峰 99.9% | `sources/instructions/instruction_measured.csv:9` · `get i:fma.rn.f16x2/merged` |

## 激活函数与 MUFU 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-0b1784fa7318"></a>EX2 的 FP32 近似指令只需 MUFU.EX2 | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M001` |
| <a id="v-94963bacd63e"></a>倒数的近似 FP32 形态用 MUFU.RCP | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M002` |
| <a id="v-84d59d1cf9f8"></a>以 2 为底的近似对数用 MUFU.LG2 | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M003` |
| <a id="v-3e403e782a54"></a>近似 tanh 映射 MUFU.TANH | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M004` |
| <a id="v-2148da7dc45f"></a>近似平方根倒数映射 MUFU.RSQ | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M005` |
| <a id="v-39e9ed99fe9d"></a>FP32 最近舍入乘加映射 FFMA | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M006` |
| <a id="v-b60bf88926d0"></a>f16x2、bf16x2 的成对乘加都发 HFMA2 | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M007` |
| <a id="v-f78655f695da"></a>EX2、RCP、LG2、RSQ 的近似指令可加 FTZ，sin/cos 也通过 | 编译可接受性、参数扫量；ptxas-legality-sweep | `get f:activation_math/M008` |
| <a id="v-77904075ef68"></a>FTZ 路径为单 MUFU，保留非规格化数的 EX2 路径含范围测试、缩放与平方 | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M010` |
| <a id="v-fe6c9ed9d46e"></a>相同 PTX 在 ptxas 12.9.41、13.0.48、13.2.51 下得到相同的 704 条指令，版本头分别调整 | SASS 静态检查；cuobjdump-SASS cross-version | `get f:activation_math/M011` |
| <a id="v-06789f846e80"></a>此构建含 FFMA 36、HFMA2 6、EX2 5、LG2 2、RCP 10、RSQ 5、TANH 1 | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M012` |
| <a id="v-6e6f1ed8d964"></a>IEEE FP32 除法的生成码含 17 FFMA、2 RCP 和 1 RSQ | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M013` |
| <a id="v-ed069f4dbd01"></a>近似 FP32 除法为 1 RCP 加 3 FMUL | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M014` |
| <a id="v-81bbdca08262"></a>最近舍入平方根用 2 RSQ、5 FFMA、5 FMUL | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M015` |
| <a id="v-98e0a613eae2"></a>__expf 的 EX2 配 3 FMUL，expf 的 EX2 配 4 FFMA | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M016` |
| <a id="v-f353c9dd8067"></a>默认精度 sigmoid 除法产生 5 RCP、9 FFMA；显式近似倒数只需 1 RCP | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M017` |
| <a id="v-2a12dd77f867"></a>近似 SiLU 先以负 x 乘 log2(e)，再 EX2、加一、取倒数并乘 x；SASS 含两条 MUFU | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M032` |
| <a id="v-b159384dadd8"></a>BF16 输入转 FP32 运算后写 BF16 额外涉及 F2FP 与 SHF，内存每元素 2B | SASS 静态检查；cuobjdump-SASS | `get f:activation_math/M037` |
| <a id="v-0cc8bb5c565d"></a>寄存器 BF16x2 FMA 自身无地址对齐要求；uint4 载入需 16B，单 bfloat162 需 4B | SASS 静态检查；cuobjdump-SASS/analysis | `get f:activation_math/M050` |

## 激活函数与 MUFU 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-5cd501cd2fbb"></a>tanh.approx.f32 加 FTZ 会被本次 ptxas 拒绝 | 编译可接受性、参数扫量；ptxas-legality-sweep | `get f:activation_math/M009` |
| <a id="v-b2dcc902c5ba"></a>同输入负对照缺乘 x、指数符号错及 gate/up 对换均失败，正确两路相对误差约 5e-7 | 随机输入/种子、负对照；random-vs-double neg-control | `get f:activation_math/M049` |

## 激活函数与 MUFU 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-46f57b828a05"></a>FFMA 依赖时延 4.06 cyc/op，参考约 4.22 | clock64 计时；clock64-microbench (fully-unrolled dependency chain) | `get f:activation_math/M018` |
| <a id="v-8e5a7b1e4d1a"></a>EX2 依赖时延 14.0 cyc/op | clock64 计时；clock64-microbench | `get f:activation_math/M019` |
| <a id="v-c7e00cce2d49"></a>LG2 依赖时延 18.0 cyc/op | clock64 计时；clock64-microbench | `get f:activation_math/M020` |
| <a id="v-c77ad1fef3c1"></a>TANH 依赖时延 18.0 cyc/op | clock64 计时；clock64-microbench | `get f:activation_math/M021` |
| <a id="v-972b669872a4"></a>RSQ 依赖时延 18.0 cyc/op | clock64 计时；clock64-microbench | `get f:activation_math/M022` |

## 激活函数与 MUFU 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-a4072f05079e"></a>RCP 会自逆折叠，交替加 FFMA 再扣去 FFMA 得约 20.04 cyc/op | clock64 计时；clock64-microbench | `get f:activation_math/M023` |
| <a id="v-1142ec22b0e7"></a>LG2、TANH、RSQ、RCP 在 XU 各为 0.5 warp-inst/cyc/SM，即 16 个线程操作 | NCU 计数器；ncu-pipe-metric · [16 thread] | `get f:activation_math/M028` |
| <a id="v-c9200bb4c564"></a>同 XU 上 EX2 发射率是其余四个近似运算的两倍 | NCU 计数器；ncu-pipe-metric | `get f:activation_math/M029` |
| <a id="v-aa2e06ca3971"></a>1 EX2 配 4 FFMA 时 XU 和 FMA 同时工作，各约 0.48、1.90 warp-inst/cyc/SM | NCU 计数器；ncu-pipe-metric co-issue test | `get f:activation_math/M030` |
| <a id="v-6baecf5fcd3a"></a>成对半精度乘加每条处理两元素，发射率仅为 FFMA 一半，两者元素速率均 128/SM/cyc | NCU 计数器；ncu-pipe-metric (ILP=8 and ILP=16 agree, 99.9% saturation) · [ILP=8, ILP=16] | `get f:activation_math/M031` |
| <a id="v-318e1710e638"></a>6700 万 BF16、uint4、每线程八元素的 SwiGLU 用时 57–62 µs，有效带宽 6526 GB/s，算强 1.17 op/B | clock64 计时、运行前后计时、host/CPU 参考；clock64/host-timing | `get f:activation_math/M041` |

## 激活函数与 MUFU 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-e070c6736d75"></a>FFMA 每 SM 每周期 3.98–4.0 warp-inst，折 128 个 FP32 元素，达峰 99.4% | NCU 计数器；ncu-pipe-metric sm__inst_executed_pipe_fma | `get f:activation_math/M024` |
| <a id="v-0f4e714023d0"></a>HFMA2 半精度每 SM 每周期 2 warp-inst，折 128 个元素，达峰 99.9% | NCU 计数器；ncu-pipe-metric | `get f:activation_math/M025` |
| <a id="v-bde1d7471572"></a>HFMA2 BF16 每 SM 每周期 2 warp-inst，折 128 元素，达峰 99.9% | NCU 计数器；ncu-pipe-metric | `get f:activation_math/M026` |
| <a id="v-e4a04aebca75"></a>EX2 在 XU 每 SM 每周期 1 warp-inst，即 32 个线程操作 | NCU 计数器；ncu-pipe-metric sm__inst_executed_pipe_xu · [32 thread] | `get f:activation_math/M027` |
| <a id="v-87ee33f2ed2b"></a>419 万随机值相对 double 的最大相对/绝对误差约 1.0e-6/1.4e-6，至多 16 ULP，RMS 2.8e-7 | 随机输入/种子；random-vs-double | `get f:activation_math/M033` |
| <a id="v-22a62e2c3e03"></a>expf 配 IEEE 除法的 SiLU 误差至多 3 ULP | 随机输入/种子；random-vs-double | `get f:activation_math/M034` |
| <a id="v-0b89dc225c6d"></a>同式 double 对照，近似 tanh 的 GELU 绝对误差约 5.5e-6，近零须看绝对误差 | 随机输入/种子；random-vs-double | `get f:activation_math/M035` |
| <a id="v-3a251a75b357"></a>[-40,40] 百万样本，sigmoid 在绝对输入大于 15 和其余区间的最大绝对误差分别 5.96e-8、1.12e-7 | 随机输入/种子；random-vs-double | `get f:activation_math/M036` |
| <a id="v-ccb1c9528373"></a>EX2 在 FTZ 下对低于 -126 的次正规结果清零，关闭时 -127 得 5.877e-39 | 随机输入/种子、host/CPU 参考；random-vs-host boundary probe | `get f:activation_math/M038` |
| <a id="v-bab71f04180b"></a>FTZ 将次正规倒数输入视零；5e-39 保留时得 2e38，1e-40 在两路均溢出 | host/CPU 参考；host boundary probe | `get f:activation_math/M039` |
| <a id="v-aa841ded3a45"></a>EX2 在 127 得 1.70e38，自 128 溢出，FTZ 下 -150 得零 | host/CPU 参考；host boundary probe | `get f:activation_math/M040` |
| <a id="v-1ec00b5c2abc"></a>SwiGLU 的 NCU DRAM/SM 利用率各为 85.1%/38.3%，指向内存瓶颈 | NCU 计数器；ncu-SOL | `get f:activation_math/M042` |
| <a id="v-7fd12d160ebb"></a>同流量 SwiGLU/拷贝分别 61.44/61.82 µs，相差约 -0.6%，此工作集内计算被掩盖 | NCU 计数器、运行前后计时；ncu/timing comparison · 完成往返 | `get f:activation_math/M043` |
| <a id="v-0e112c77422a"></a>去访存后 SiLU 两个 XU 操作每 SM 每周期约 10.4 元素，按整卡估 3.05 Telem/s | NCU 计数器；ncu-pipe-metric (g_silu_ceiling) · [SM = 10.4] | `get f:activation_math/M044` |
| <a id="v-289de4e2618d"></a>此独立 SwiGLU 的 1.18 Telem/s 与 SFU 上限之间约有 2.6 倍余量 | 分析/估计；derived from M041/M044 | `get f:activation_math/M045` |
| <a id="v-d0b36907043d"></a>BF16 写回后最大相对误差 0.020–0.0203，近似计算本身约 1e-6 | 随机输入/种子；random-vs-double | `get f:activation_math/M046` |
| <a id="v-154ec1c334f3"></a>把门控激活融合入第一个 GEMM 尾声，该中间层每行 GMEM 流量由 6I 减至 2I | 方法类别见本行报告方法/试验名；analysis (data-flow accounting) | `get f:activation_math/M047` |
| <a id="v-ba85ec0378da"></a>作者估算融合可省约 0.2 ms（约 4%）及约 60 µs 中间转换 | 方法类别见本行报告方法/试验名；analysis (data-flow accounting) · 估算/外推 | `get f:activation_math/M048` |
