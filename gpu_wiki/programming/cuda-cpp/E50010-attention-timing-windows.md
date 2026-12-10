# E50010　attention 的计时边界和资源预算

B300、148 SM、CUDA 13.2、1 CTA/SM 的 FP8 attention 热端到端对照中，KV tile 128→256、每次循环 MMA 4→8，时长 **84.8→92.4 µs**，约慢 9%，相对 L2 为 8.7e−6。扩大 tile 会同时改变循环、TMEM/shared 用量与供数重叠。该作者观测不足以把差异单独归到 MMA 次数。

适用条件为 CUDA C++，B300 148 SM CUDA 13.2 单 CTA/SM 的报告与其他卡分别列。

<a id="contract"></a>

## 输入和验证

比较 wrapper、kernel-only、CUDA graph replay、冷热端到端时，在相同 stream 标起止事件；预先决定状态重置、转置、输入分配和多 launch 合并是否在窗内。把拒绝输入、没有 PERF 行和成功但用时更慢分开。

<a id="detail-2"></a>

## Wrapper 与 kernel-only

| 作者 GPU / 版本 | B → kernel / wrapper（µs） |
| --- | --- |
| NVIDIA GB200, CUDA 12.9 | 1 → 12.9000/17.9000；4 → 12.9000/17.9000；16 → 21.0000/21.8000；64 → 84.3000/84.5000；256 → 313.4000/312.1000 |
| NVIDIA GB200, CUDA 13.0 | 1 → 14.9000/19.4000；4 → 14.7000/19.3000；16 → 20.9000/23.3000；64 → 84.3000/84.6000；256 → 312.3000/313.3000 |
| NVIDIA GB300, CUDA 12.9 | 1 → 11.0000/15.5000；4 → 11.2000/15.6000；16 → 21.8000/21.9000；64 → 96.7000/97.1000；256 → 355.0000/351.5000 |

<a id="wrapper-nvidia-gb300-12-9"></a>
<a id="kda-decode-fla-layouts"></a>

## H20-3e 和 GB200 的 KDA decode，改变状态布局会改变相对 FLA 的快慢吗？

在 H20-3e、H=8、N=32 时，cuLA 的 v-last 比 FLA 慢，换成 k-last 后比同一个 FLA 快。三种调用均为单 token（T=1），Q/K 有 H 个头、V 有 HV=128 个头，K=V=128。Q/K/V 为 BF16，状态为 FP32；v-last 的状态轴是 (N,HV,K,V)，k-last 为 (N,HV,V,K)，最后一维连续。下表的分子始终取同行的 FLA v-last，分母分别取 cuLA v-last 或 k-last；比值大于 1 表示该 cuLA 调用耗时较短。

| 作者设备与软件 | H | batch N | cuLA v-last（ms） | cuLA k-last（ms） | FLA v-last（ms） | FLA / cuLA v-last、k-last |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| NVIDIA H20-3e，CUDA 12.8，PyTorch 2.9.0+cu128 | 8 | 32 | 0.2864 | 0.2259 | 0.2575 | 0.90×、1.14× |
| 同上 | 64 | 1 | 0.0327 | 0.0315 | 0.0491 | 1.50×、1.56× |
| NVIDIA GB200，CUDA 13.0，PyTorch 2.9.1+cu130 | 64 | 4 | 0.0568 | 0.0526 | 0.0620 | 1.09×、1.18× |

第一行按打印时长计算为 0.2575/0.2864=0.8991、0.2575/0.2259=1.1399；H20-3e 的 H=64、N=1 时，两种 cuLA 都快于 FLA。GB200 的 H=64、N=4 也如此，但基线属于另一台设备和软件组合。完整附表保留两卡各 24 行（H=8、32、64，N=1、4、8、16、32、64、128、256）的三列原始毫秒，以及作者两列两位小数的速度比。原时间显示到四位小数，按显示值重算与作者比值可能有末位差异。

两份报告均为 Python 3.12.3，`ncu_mode=False`。每种实现先热身 30 次，再用 CUDA event 为 200 次**包装函数调用**各自计时，样本按时长排序后取第 51–150 项的均值。每次状态重置的设备拷贝排在 start event 前，同一 CUDA 流保证依赖；包装函数在 start/end 之间发起的 GPU 工作进入窗口。源码还独立核对输出与更新后的 state。这里的 ms 是每次调用在流上的时间窗；单个 kernel 的时间须取得该次 launch 的记录。计量表按 cuLA 修订 `6cacc37f` 的两份报告选列重编，原实验未重跑。[两设备的 48 行原值与比率](E50010-kda-decode-layout-times.tsv) · [cuLA 的 Apache-2.0 许可](cuLA-LICENSE.txt)

<a id="b200-fp4-tuning"></a>

## B200 样例中开启 autotune，三个 FP4 后端是否都变快

FlashInfer 0.6.2 在 NVIDIA_B200 上的两条命令只切换 autotune。两者 M/N/K=512/1024/7168，NVFP4、128×4 SF layout、BF16 输出，A、B 的 uint8 末维均为 3584。CSV 中位数从 ms 换成 µs 后，cuDNN 为 9.152→9.1355，CUTLASS 为 10.176→9.936，TRT-LLM 为 11.840→14.048。这个形状的最后一项增加约 18.65%。样例 stdout 的三位小数会让前两条 cuDNN 时间都显示 0.009 ms，须用同行 CSV 计算。原 std 描述各自样本波动，细小的中位数差还需要独立重复；TB/s 是 benchmark 算量，DRAM 硬件计数另取同次报告。

<a id="b200-rejected"></a>

## 运行命令后没有 PERF，是零时长还是参数被拒绝

B200 样例有三次输入合同错误。一个 MoE 路径给了 FP32 routing_logits，而后端要求 BF16；两次 RoPE 的 cos_sin_cache 需要 FP32，其中一次使用 interleave，输入 Q/K 用 BF16，另一组用 FP16。修复应针对报错的那一项；只有新运行确实给出 PERF 才能比较时长。

<a id="wrong-transpose"></a>

## 实现打印了时长，如何先排除数值错误

LeetCUDA 转置示例的 16 个 out_original 时间行都打印 validate False：它们保留的是原矩阵，不能当成验证通过的转置。非方阵可用 A[i,j]=i×N+j 检查 B[j,i]，同时核输出尺寸与所有哨兵。在另一份 GELU 例，S=2048、K=4096 的首个 FP16 输出，标量/x2 与 torch 是 −0.08197021，而 x8 及 pack 是 −0.08251953。作者只展示部分元素；若只据时间选实现会漏掉这个差异。

<a id="h200-fused-kda"></a>

## H200 的 KDA fused forward 对短序列和长序列收益相同吗

cuLA 作者 H200、BF16、H=64、D=128 这份表给出相同输入下 FLA 参考和 fused 候选的毫秒数。固定 B=1 时，T=512 为 0.556/0.224，T=16384 为 3.576/3.492。变长时序列总长相同，分布仍会改变候选时长；每个工况保留最短和最长请求。比较仅适用于此作者的实现和时窗。

<a id="detail-8"></a>

| 实际输入 | 工作量 → 参考 / fused (ms) |
| --- | --- |
| 固定 B=1 | T=512 → 0.556/0.224；T=1024 → 0.581/0.248；T=4096 → 0.936/0.896；T=8192 → 1.810/1.754；T=16384 → 3.576/3.492 |
| 固定 B=2 | T=512 → 0.567/0.226；T=1024 → 0.585/0.315；T=4096 → 1.815/1.170；T=8192 → 3.576/2.283；T=16384 → 7.115/4.408 |
| 变长 10 请求，总 T=4096，平均 409 | uniform [409..415] → 1.019/0.707；random [24..1201] → 1.013/0.669；skewed [227..2053] → 1.010/0.681 |
| 变长 20 请求，总 T=4096，平均 204 | uniform [204..220] → 1.098/0.932；random [5..787] → 1.074/0.748；skewed [107..2063] → 1.048/0.732 |
| 变长 10 请求，总 T=8192，平均 819 | uniform [819..821] → 1.851/1.174；random [48..2401] → 1.890/1.217；skewed [455..4097] → 1.905/1.225 |
| 变长 20 请求，总 T=8192，平均 409 | uniform [409..421] → 1.960/1.406；random [9..1574] → 1.953/1.290；skewed [215..4107] → 1.957/1.300 |
| 变长 10 请求，总 T=16384，平均 1638 | uniform [1638..1642] → 3.642/2.162；random [95..4802] → 3.609/2.279；skewed [910..8194] → 3.625/2.354 |
| 变长 20 请求，总 T=16384，平均 819 | uniform [819..823] → 3.644/2.320；random [19..3147] → 3.681/2.293；skewed [431..8195] → 3.634/2.371 |

<a id="b200-graph-fallback"></a>

## 请求了 graph 或给了历史后端名，这份 B200 样例实际走了哪条路

NVFP4 量化在 BF16、M=1024、K=4096、global_scale=1 下，128×4、8×4、128×4+PDL 的中位分别为 7.9835、8.000、8.031 µs。启用 shuffle 得 3708.8235 µs：CSV 的 no_cuda_graph 仍为 False，但 stdout 明示这条路径禁用 graph。该差值同时含路径和计时方式变化，不能当成 shuffle 的单指令开销。M=2048、K=8192 的 128×4 另得 13.8085 µs。

<a id="detail-10"></a>

同一套件的 paged decode 是 B=16、平均有效 KV 长度 501，五个后端 fa2/fa2_tc/cuDNN/trtllm-gen/trtllm-native 的中位数分别为 50.480/21.8245/15.152/13.504/13.488 µs。旧别名在运行中提示将改名。MLA 的 Q 则拆为 512 个 NoPE 与 64 个 RoPE 分量，page size=32。fa3 因 CC 10.0 被跳过，只得到 native 与 fa2 的 24.3205/39.1525 µs。两种 wrapper 的参数和可用后端要分别核。

<a id="by-original-device"></a>

## 同一份示例里怎样找到设备和同窗输入

FlashInfer 的 B200 样例按运行例程、backend、形状和计时模式查。LeetCUDA 输出中同名 attention 可能来自不同设备，分别读各设备的命令和作者窗口。[带设备披露、形状和校验状态的计时](E50028-matrix-and-index-timings.md)

<a id="operator-timers"></a>

## 怎样比较未披露原卡的算子时间

在作者没有披露显卡时，表中毫秒数只比较同一算子、形状和计时方法。先排除验证失败；不同设备和框架计时各自选基线。[逐格计时和校验状态](E50026-elementwise-vector-timings.md)

<a id="cula-comparison-denominators"></a>

## 改变环境或 tensor layout 时如何核准 cuLA 对照的分母

只在给定环境内计算同一任务的 FLA/cuLA 比。T=1 的 Lightning Attention decode 采用 BF16、H=64、D=128。GB200 的两份数据同时改变了 CUDA、PyTorch 构建和 FLA 版本，单凭差值无法归因于 CUDA。

<a id="detail-14"></a>

## GPU: NVIDIA GB200，CUDA: 12.9，PyTorch: 2.9.1+cu129，FLA v0.4.2

| B | FLA ms | cuLA ms | 作者比值 |
| --- | --- | --- | --- |
| 1 | 0.0645 | 0.0129 | 5.01x |
| 4 | 0.0661 | 0.0129 | 5.11x |
| 16 | 0.0664 | 0.0210 | 3.16x |
| 64 | 0.0997 | 0.0843 | 1.18x |
| 256 | 0.3489 | 0.3134 | 1.11x |

<a id="detail-15"></a>

## GPU: NVIDIA GB200，CUDA: 13.0，PyTorch: 2.9.1+cu130，FLA v0.5.0

| B | FLA ms | cuLA ms | 作者比值 |
| --- | --- | --- | --- |
| 1 | 0.0728 | 0.0149 | 4.88x |
| 4 | 0.0722 | 0.0147 | 4.92x |
| 16 | 0.0763 | 0.0209 | 3.66x |
| 64 | 0.0997 | 0.0843 | 1.18x |
| 256 | 0.3494 | 0.3123 | 1.12x |

<a id="detail-16"></a>

## GPU: NVIDIA GB300，CUDA: 12.9，PyTorch: 2.9.1+cu129，FLA v0.4.2

| B | FLA ms | cuLA ms | 作者比值 |
| --- | --- | --- | --- |
| 1 | 0.0533 | 0.0110 | 4.83x |
| 4 | 0.0530 | 0.0112 | 4.73x |
| 16 | 0.0581 | 0.0218 | 2.67x |
| 64 | 0.1039 | 0.0967 | 1.07x |
| 256 | 0.3709 | 0.3550 | 1.05x |

<a id="detail-17"></a>

## cuLA 的 --ncu 是否自己启动采集器，又是否每次都包含状态重置

KDA decode 计时对象先做正确性对照（包括最终 state）；--ncu 把 30/200 默认 warmup/rep 改成 1/1。计时 helper 每次先在同一流做 setup 拷贝，才 record start、调用和 record end，默认 IQR 平均；单样本不能估散布。另一 intracard_cp 用一对事件围起整段 n_iters 后除以次数；--ncu 和 sanitizer 均使默认变为 1/1。工具标志本身不能证明已经取得 .ncu-rep。

<a id="detail-18"></a>

## 作者称某步只达到 72% 带宽，能否由同页重量和耗时重算

原模型约 4.3 GB 权重读量、168 GB/s 参照、约 25.7 ms 的 GEMM 窗。由此算下界 25.60 ms、有效量约 167.32 GB/s，相对所列 168 为 99.59%。72% 缺独立峰值或不同字节分母；不回填。64 MB、256 MB、1 GB 单独缓冲测窗也各有原配置，不能代替模型权重的实测 DRAM 计数。

<a id="cula-timing-vs-launch"></a>

## cuLA 的 --ncu 如何改变计时与正确性判断

chunk_delta_h、fwd_o、intracard_cp、KDA 和其前后向用 --ncu 缩短热身、计时到 1/1。各脚本独立处理 mode；KDA 及部分端到端脚本在 --ncu/--sanitizer 时跳过常规汇总。decode 的 timed() 在每次 start event 之前重置输入或 state，intracard_cp 以单对事件围住 n_iters。应检查实际 invocation 和输出，单点不提供分布。

<a id="detail-20"></a>

## decode 的权重带宽和 kernel 总时长有哪些不同分母

作者的 GEMM 总和是 6,264 次、1,643 ms，排名列出的四项只是一部分。独立缓冲大小为 64 MB、256 MB、1 GB 时分别给 178.9、168.9、168.1 GB/s。decode 读约 4.3 GB 有效权重的模型用 168 GB/s 得下界约 25.60 ms，25.7 ms 对应约 167.32 GB/s、为 168 的 99.59%；文中另写的 72% 缺少能复算的不同峰值或字节分子。不要以显式读量取代采集的 DRAM 事务。

<a id="detail-21"></a>

| Rank | Kernel | Calls | Time (ms) | % GEMM | Characteristic |
| --- | --- | --- | --- | --- | --- |
| 1 | bf16 64x64 sliced | 3240 | 869 | 52.9% | Decode batch=1 GEMV |
| 2 | bf16 128x128 | 288 | 204 | 12.4% | Prefill/ViT large GEMM |
| 3 | gemv2T | 30 | 112 | 6.8% | LM head projection |
| 4 | cutlass 256x128 | 128 | 98 | 5.9% | Custom dual_asym_gemm |

<a id="detail-22"></a>

## 量化在这份 Orin 案例中做到哪一步

当前 BF16 走 cuBLAS s16816。作者对 INT8 cublasLt、INT4 权重配 FP16 计算列出的约 2×、3–4×属流量模型或计划，INT4 还需要对应 Marlin 实现；原文另列 FP8 的理论约 2×但该卡缺相应 FP8 Tensor Core。作者的 torch.compile 改动只快 1.7%，将其归因于自定义 CUDA op 的 graph break；torch._int_mm 在这个 M=1 GEMV 路径未被支持，bitsandbytes 缺对应预编译核而崩溃。这些失败不等于其他包或以后版本的普遍上限。

<a id="detail-23"></a>

## 67.5 ms 的差值能证明 Python 独占了多少时间

每步 97.2 ms wall 减 GPU kernels 的 29.7 ms 是 67.5 ms，约为 69.44%；乘 64 为 4,320 ms。作者记每轮 52,280 次 launch、20.7 µs 调度时延，列 generate 调度、动态 KV、GIL/回收等可能因素；需要同一进程流与 kernel 的时间线才能给每项分摊。

<a id="detail-24"></a>

## wall-x 的运行时迁移缺哪些部件

该代 wall-x 包含标准 Qwen2.5 视觉编码器和带 GQA 的文本 decoder，另外还有 TokenTypeRouter、自定义 CUDA 算子、Flow Matching 的 Euler 更新和动态 KV 截断。这限定到当时的方案，不能宣布一般运行时永远不可实现。

<a id="detail-25"></a>

## 高 CPU 负载时 GPU 响应的变化属于什么证据

同一旧案例 FA2 的系统负载均值 <5 时为 6360±25 ms，约 18 时为 16289±1410 ms，均值约 2.56 倍。作者提出统一内存带宽竞争和 launch doorbell 等解释；没有进程级时间线/硬件计数将它们逐项归因。本例可把 CPU 负载、编译路径和 mask 后端列为复测条件，并分别测吞吐/延迟；自述的总体最优路线和未实施的估计不充当跑分。

<a id="sm120-source-fa-dispatch"></a>

## vLLM 的 SM120 调用为何需要另查实际分派

该 BF16 causal GQA 样例的 vLLM 调用完成并产生对应形状，可作数值参考。约 99 µs 是作者把约 100 MB 除以 1010 GB/s 的内存估算，未计 attention 计算；1645.72 µs 与该数的比值约 16.6，不能证明选中了通用 fallback。需要固定二进制、实际 kernel 名与 ISA/调度路径才能确定。SM120 这条实现按 warp MMA 和本卡可用 shared 做 tile 选择，不能直接搬 SM90 WGMMA 或 SM100 TMEM 的实现。

<a id="sm120-source-fa-delivery"></a>

## SM120 的两个注意力阶段合起来实际快多少

RTX PRO 5000 的原例使用 causal GQA，Q=(6144,16,256)，K/V=(6144,2,256)，下游乘 BF16 sigmoid gate，再按 16 元素打包 e2m1 与 e4m3 scale。按旧表的两段相加，SDPA+V0 为 1824.88 µs，vLLM+V2 为 1734.85 µs，前者除以后者为 **1.052×**；注意力单段为 1736.83/1645.72≈1.055×。旧表把总体写成 1.07×。结案修订 acf6e79 明确保留 V0 独立量化，混合路径 0412f33 列作历史试验。

<a id="sm120-source-fa-traffic"></a>

## 改用 cp.async 和 TMA 后，独立量化的瓶颈移到哪里

V0 每个线程处理一个 scale block，向量读 attn/gate，求 amax 后写打包 FP4 与 swizzled scale。计数窗报读 100.66 MB、写 14.16 MB，工具列 1010 GB/s，除以另测 D2D 1099 GB/s 为 91.9%。三个计数窗 V0/V1/V2 时长为 103.58/105.02/103.94 µs；V0 的 event 窗另为 88.05 µs。V1 单 stage commit/wait；V2 2 stages、1 producer + 8 consumer，等待约从 42 减至 10 周期，achieved occupancy 从 83.59% 降至 18.58%。以活跃 warp 除以每指令周期只能作归因估算。输入/输出实际字节合计与不同来源列的速率、时间不能强行互算；另查该 action 的计时与分母。

<a id="sm120-source-fa-l1"></a>

## 怎样查 TMA 流是否真在 LSU 全局读路径命中

V2 的历史记录有 6144 次 TMA、990 次 global load 和 196608 次 shared load，LSU global load 为 990 sectors、lookup hit 为 880（88.89%），对应少量标量等路径。headline L1/TEX 49.92% 的分母与这两个窄计数不同。不能只由这组数断言所有地址/所有架构上的 shared 命中如何计入总体指标。查原指标的单位、pipe、space、op 与 sector，再归因给传输。

<a id="native-method-utils"></a>

## 同一份 cuLA 工具中的相对误差与 event 毫秒怎样复算

计时用同一 rep 的 begin/end event 计毫秒；setup_fn 在 begin 之前。空表返回 0，mean 对所有样本求均值，iqr_mean 在样本数大于 2 时先排序取 [n//4:3*n//4]。ncu 或 sanitizer 模式的通用助手将 warmup/rep 设为 1/1。误差先把 ref/out 转 FP32，按 diff 算 max、mean 和 RMS；relative RMS 除以 RMS(ref)+1e−8。relative max 通常除以 max(abs(ref))，带 rhs 的变体除以 max(abs(out))，分母≤0 时 _relative_max 返回 0。这是各 wrapper 选择的返回值，比较时保留元组顺序。

<a id="native-method-bench-intracard-cp"></a>

## 预测 intracard CP 与原基准实际执行分别观察什么

预测先用 seq_lens 的 exclusive cumsum、num_sms、H 和 BT 检查开关，未通过返回 (False,0)。通过后由最大序长、序列数计算子段长度并返回 split_info 与 total_subseqs。执行路径在同一输入开/关 CP，output_final_state=False；计时一对 CUDA event 包围 n_iters 次执行，再除以 n_iters。预测的子段数不证明实际时长。

<a id="native-method-bench-ssu-sweep-mtp"></a>

## MTP 的 NCU 单次返回值能否当成零毫秒

这里用保留 stride 的 state 副本、预分配 out 和公共 kwargs，分别适配 Triton/FlashInfer。ncu 分支只调用一次后同步并返回 0.0 占位；常规分支在 dry_run=100 ms 后测重复操作，返回样本 median（ms），RuntimeError 用 infinity 标记。中间状态槽位、cache_steps、Philox 与 disable_state_update 必须随这条路径传递。

<a id="native-method-bench-ssu-sweep-sol"></a>

## SSU 的 SOL 分母如何随中间状态缓冲和 z 改变

bytes 用 tensor 大小计读写。输出按 x 形状，带 intermediate buffer 时写被索引的中间状态，否则按读入状态大小计回写；这是算法流量模型。FLOPs 以 B×T×H×D 为外层，逐个 dstate 计状态更新 3 和归约 2，另计预处理 7、D*x 累加 2、存在 z 时另加 5。峰值按设备表的 SIMT FP32 和带宽分别折算。模型字节和等价 FLOPs 均不代表报告测得的 DRAM 字节或 tensor-core 指令。

<a id="native-method-bench-checkpointing-ssu"></a>

## checkpointing SSU 的 graph、eager 和 CUPTI 三种微秒窗口如何区分

graph 路径先 eager 触发 autotune，再把 warmup 和逐次 external event 对捕获到同一图，replay 一次；reset 与可选 L2 flush 在各自 begin 前。eager 每次同步后取 elapsed_time×1000。CUPTI 两个 callback 分别请求 8 MiB buffer、读取活动记录与 correlation ID；同一 run closure 的每次 launch 仍要按活动种类/关联窗口归并。median 用 statistics.median，P95/P99 为排序后索引 int(.95n)/int(.99n)。格式化、tee、文件输出沿已有样本，不增加采集。

<a id="detail-35"></a>

## FFPA 的 1.8–3× 在什么比较范围内

旧 LeetCUDA README 以 head_dim>256 的 prefill 与 PyTorch SDPA 的 EA 后端相较，列 1.8–3×，L20 一例约 1.9×。优化路线是头维切片/warp MMA；作者引用不能外推至任意 SDPA 后端、decode 或同一机器的所有输入。

<a id="detail-36"></a>

## cuLA 的性能汇总、warp 配置和 varlen 输入各依哪组工况

作者表列 Blackwell KDA modular 固定长/变长平均 1.33×/1.35×（后者 18 个长度分布配置）、Lightning prefill 在 B=2 最高 2.08×、varlen 在 126 配置平均 1.47×；Hopper KDA fused 平均 1.58×另算。三份管线笔记各用 256 线程/8 warp，寄存器分工仍沿本算子。cu_seqlens 要 int32。warp_idx=threadIdx.x/32、lane_idx=threadIdx.x%32 属线性 x 维示例。FlashMLA 的另一个 head128 入口对 k_dim=512 指向专门实例，另一方案模拟两次 head64，不能将它计入 cuLA 的速度。

<a id="historic-quantitative-headings"></a>

## 不同试验的速度、百分比和资源如何回到同一次比较

社区 A100 FP32 softmax，shape=(49152,128)。标题的小数经舍入；算 speedup 取表内同 shape、同入口的未舍入时间，独立测量身份未给。

<a id="wrapper-window"></a>

## Lightning Attention 的两种计时

H=64、D=128、BF16、T=1 的 decode 比较中，数对前项为 kernel-only、后项为完整 wrapper，单位均为 µs。GB300 的 B=1 约从 11 到 15 µs；B=256 时独立计时的读数可反向，不可用逐格差定义固定 host 开销。

<a id="flashmla-kernel-timer"></a>

## 同一批 kernel，为什么单次、每轮与端到端得到三个时间？

FlashMLA 的 Kineto 测试工具把每个已命名 CUDA activity 的起止时间由 µs 转成秒。默认测 30 轮，每轮之前可清零一个 8,000,000,000 B 的 int32 缓冲；在一次 warmup 与一次 active 阶段之间设置 marker，只取 marker 后的事件。每次测量同一函数可能发出多次同名 kernel。另一个 CUDA event 路径只用 256,000,000 B 的 int32 缓冲，随机写在 start event 前，返回秒。

取两轮的自写时间线。main 在 [0,2]、[4,7]、[10,12]、[14,17] µs，tail 在 [8,9]、[18,19] µs。调用上述工具的聚合函数，默认 main 的每轮时间为 (2+3+2+3)/2=5 µs，改取每次 launch 为 10/4=2.5 µs。端到端从每轮第一个 main 的开始到最后一个 tail 的结束，均值为 (9+9)/2=9 µs，包含空隙。默认名称子串须唯一匹配，每个匹配名字的运行次数须能整除轮数。允许缺名时返回 0；检测到外部 profiling 工具时，该查询接口直接返回 **1 秒的占位值**。这两个返回值不表示耗时观测。

## 相关条目

[启动几何、共享内存与可驻留块数](E50012-occupancy-and-launch-geometry.md) · [一次 GEMM 的 DRAM 字节与带宽](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md) · [FP8 GEMM 与专家路由计时](../../microbench/nvidia/b200/E21003-flashinfer-fp8-gemm-and-moe-windows.md) · [L20 attention 的分工与流水](../../microbench/nvidia/l20/E21301-attention-split-q-tiling-and-stages.md) · [RTX 3080 Laptop 的 attention 与 GEMM 对照](../../microbench/nvidia/rtx-3080-laptop/E21401-attention-shape-pipeline-and-gemm-controls.md) · [RTX 4090 的 attention 与 GEMM 形状结果](../../microbench/nvidia/rtx-4090/E21402-attention-and-gemm-shape-throughput.md) · [L20 GEMM 的精度、swizzle 与同形状基线](../../microbench/nvidia/l20/E21302-gemm-precision-swizzle-and-matched-baseline.md)
