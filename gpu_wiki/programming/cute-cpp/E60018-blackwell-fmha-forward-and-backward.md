# E60018　Blackwell FMHA 的 context、decode 与反向路径

CUTLASS 例 77 的 context 用 M256/N128 和 TMA，将 M 解释为 query 序列；generation 用 M128、最多 32 个 query 分组，N=64/128/256，cp.async 适配不规则 KV。4.1.0 对 fmha_gen 单列 head_dim=128，前向总览给出的 32/64/128 不能全套到 generation。

适用条件为 CuTe C++，Blackwell CUTLASS 示例的入口、主序、支持矩阵和条件。

<a id="contract"></a>

## 输入和验证

常规 backward 用 128 长 query/KV tile，先从 O、dO 求行归约，再主反向，最后 FP32 dQ 转目标精度。端到端应计三段。权重吸收的 MLA latent=512、RoPE=64，TMA 可用无分页或 128-token 页，cp.async 接 ≤128 的二次幂；64 可走后者，96 不满足。

<a id="forward"></a>

## Context 与 generation 的 tile

Context 把 M 当作 query 序列维，取 M=256、N=128，靠 TMA 载入。generation 将 M 改作 query 分组维，tile M=128，实际组数最多 32，N（KV 长度块）可取 64/128/256，改用 cp.async 以适配不规则读取。总体前向介绍列 head_dim 32、64、128 及 FP8/FP16/BF16；4.1.0 勘误单独限定 fmha_gen 的 head_dim=128。给 head_dim=64 的 context 与同宽 generation 应先查不同入口。每 CTA 分得两个 tile，在矩阵乘与 softmax 阶段交替工作。

<a id="varlen"></a>

## 可变长度与融合时验哪一块内存

这版要求首个输出 batch 前留一块有效但未消费的 padding；输入 tensor 不需同样 padding，但须排除 NaN/Inf，并按 problem_shape 设置 total_length。只测试全满序列会错过这个输出边界。若分数变换只依赖逻辑坐标和第一次 GEMM 的 accumulator，可从 apply_mask 进入。变换若需要额外读取 global 数据，则要修改 mainloop collective 并安排加载与完成。

<a id="backward"></a>

## 反向为什么不能只计一个 kernel

常规反向列 head_dim 64/128、FP8/FP16/BF16，query/KV 序列分块皆为 128，以 TMA 读入并支持 causal mask。分开辨认预先从 O/dO 得到行归约的 FmhaKernelBwdSumOdO、主 Sm100FmhaBwdKernelTmaWarpSpecialized、最后将 FP32 dQ 转成目标精度的 FmhaKernelBwdConvert。要计完整反向，对同一请求求三段相应时间。MLA 反向的例子另外显式给 d=192、d_vo=128。

<a id="mla"></a>

## 64-token 页和 128-token 页可用同一 MLA 数据路径吗

权重吸收的推理例使用 latent 维 512、RoPE 维 64 和双 SM 矩阵运算。无分页或页大小 128 时可考虑 TMA；cp.async 路径允许不超过 128 的 2 的幂页大小。因此 64 可走后一条，96 不满足该页大小合同。支持 FP16/BF16/FP8 输入输出，分页时可变长度。旧描述同时提到免 softmax 的 B2B 基准，4.1.0 变更说明已关闭该模式；4.4.0 的变更列 SM103 支持。这些是例程的版本说明，当前请求仍须实际验输出。

<a id="detail-6"></a>

## QK 和 PV 的 K 维及 P 的地址空间各是什么

QK 的 (M,N,K)=(SeqQ,SeqK,HeadDim)，PV 改为 (SeqQ,HeadDimV,SeqK)。示例按 select<0,2,1> 改 tile 视图。所述 shared union 让 K/V 在不重叠的存活区间复用，而 Q 单独分配。Hopper RS 的 P 在寄存器、V 在 SMEM；SM100 TS 从 TMEM 读 P、从 SMEM 读 V。旧图的 S0/S1/O0/O1 各 128 列属于一个布局，S 与降精度 P 只有在完成 softmax 后才可复用。

<a id="detail-7"></a>

## SM100 ping-pong 中是谁生产下一片 S

MMA warp 交替生产 S0/S1，两组 softmax 并行，correction、load、epilogue 各自等待相应 pipeline。该旧实现按 Q/KV、S0/S1、correction 与 epilogue 分六条依赖，FP8 的 KV 用 4 级，FP16/BF16 用 3 级。Hopper 示例以 Q 两级/KV 五级 TMA 和 consumer 的 warpgroup fence/commit/wait 协调。角色寄存器预算、级数均随实例。

<a id="detail-8"></a>

## 分块 online softmax 更新新最大值后为何还要修正 O

取 m′=max(m,max(S))，把先前的分母和未归一化输出均乘 exp(m−m′)，再加入新分块的 exp(S−m′) 与 V 贡献；末尾 O/row_sum。在使用未缩放分数时，指数要包括 softmax scale，exp2 参数再乘 log2(e)，LSE=log(row_sum)+scale·row_max。源码对 −∞ 的最大值作保护以免相减成 NaN；对全屏蔽行仍须按具体输出约定处理。SM100 correction warp 可从 TMEM 中的旧/新 max 接手 O 的缩放。

<a id="detail-9"></a>

## causal mask 与 GQA 的零 stride 分别作用在哪个轴

对只含合法 K 的完整 tile 可跳过逐元素 mask，边缘 tile 仍应屏蔽。Q 位于开头时常以 0 为相对起点，位于缓存末端须加 seqK−seqQ 偏移；不能混用。MHA 的 KV 每头独立，MQA 的 KV 头 stride=0，GQA 在同组内 stride=0 而组间的 KV stride 非零，顺序必须和 head mapping 一致。

<a id="detail-10"></a>

## Example 77 的 MLA 变长序列如何寻址

上述 MLA 推理例取 `H tile=128`（双 SM CTA pair；分页 TMA 与 `cp.async` 路径分界见[上一 MLA 节](#mla)，反向 `d=192, d_vo=128` 属另一实现）。在 `VariableLength` 中，`max_length` 仅作调度上界，样本 `i` 的真实长度为 `cu[i+1] − cu[i]`、写出起点偏移 `cu[i]`；批内各样本长度不等时，用 `max_length` 替代该差值会跨样本错读错写。

<a id="detail-11"></a>

## FP8 的 Q/K/V 缩放应加在哪一步

所选实例可取 FP32 或 FP16 QK accumulator。以 scale_q·scale_k/√D 乘 logits，scale_v 在 V 路径，inv_scale_o 用于目标输出量化。SM100 有 F8F6F4 的 SS/TS 形式，混合输入 decode 必须按其 Q/K/V 的实际类型和 scale 解码；仅指定输出 dtype 不能确定这些槽。

<a id="detail-12"></a>

## 分片 KV 的 GQA 如何跨 CTA 归并数值

Example 93 按同一 KV head 的多个 split 分给 cluster 的 CTA，该示例七个 warp 分 DMA_Q、DMA_KV、MMA 和四个 epilogue。各 CTA 计算局部最大值、指数和、加权 V。跨 CTA 先取全局最大值，再重标各局部和与分子并归并，最后才除。sink、sliding window 和精度各自决定有效 token 与输入。

<a id="detail-13"></a>

## 反向五个 GEMM 和独立的前后处理各求什么

预处理求 D_i=Σ_j O_ij·dO_ij。主核重算 QK 分数，计算由 dO、V 得到的 dP，以 dS=P·(dP−D) 再求 dQ、dK、dV，共五个矩阵乘；源码可按转置存储各中间结果。收尾将部分 dQ 的 FP32 表示转换为目标输出。TMEM 的 dK/dV 等区间需按存活期和 warp role 看；77 的 forward/MLA/backward 与 88 的 Hopper WGMMA 文件清单只作各自版本索引。旧图中 warp 0–3 负责 reduce、4–11 compute、12 MMA、13 load、14–15 空闲以供寄存器分配。具体模板变化后不可照抄。

<a id="detail-14"></a>

## MLA 缓存的“每 token 大小”和单层向量长度怎样换算

缓存 latent KV 与 RoPE 分量，按模型权重投影或吸收权重后做 QK、online softmax、PV。按每层的维数、dtype、scale 和层数算全模型字节，不能直接比较全模型 70 KB/token 与某层 512 个元素。量化对元数据和精度也有影响。另一独立 sparse token 格式为 512 B FP8 latent、16 B（四个 FP32 scales）、128 B BF16 RoPE，共 656 B；64 token 为 41,984 B。这是该模型/实现的一页，不是前述全模型每 token 的 70 KB。

<a id="detail-15"></a>

## 两个 128-token Q tile 的 ping-pong 怎样保护 softmax 的状态

一组 tile 执行 QK/PV 时另一组更新 m、l、O，workspace/TMEM 分片和 phase 必须分别属于相应 query。只有按同一尺度保持数学等价时才可跳过 rescale。2CTA backward 的梯度归并和 forward 为不同路径。旧 FA4 的 B200 记录 1605 TFLOP/s、约 71% MMA 利用率，另有编译 20–30× 的说法；FlashMLA prefill 则给 forward 1460 / backward 1000 TFLOP/s。三种测量窗口不能互代，未随段提供报告。旧伪码 abs(lse_new−lse_old)>2 才 rescale；若略去一个非零的尺度修正，该式不是无条件恒等。2CTA 反向图分别示意 dK 与 dV，dV 要用 softmax 概率 P 而非未经 softmax 的 score；另核 dQ 汇总与数值误差。

<a id="detail-16"></a>

## 软件 exp2 如何将负载移出 SFU，又怎样检查误差

取近整数 n，把 x 拆成 n+r，在受限 r 区间用 FMA 多项式近似 2^r，再用指数位/ldexp 还原 2^n；自然指数先换成 log2(e) 尺度。验证输入范围、负数舍入、subnormal、溢出、NaN 和 softmax 输出容差。FMA 单元、SFU 与 MMA 可用吞吐及依赖延迟不同，B200 的选择不能直接套 B300。4 个依赖 FMA 的约 16 cycles 与 EX2 约 20 cycles 是旧估计。

<a id="detail-17"></a>

## Hopper DSM crossover 何时能遮住反量化

该示例 cluster=2，CTA 各做半份 FP8→BF16，再用映射后的 peer shared 地址和异步写把另一半交给对端。两边须在 mbarrier 完成后才用完整 tile 做 WGMMA。作者给 50 cycles/token 转换对 34 cycles/token MMA；理想两路将 50 分为约 25，实际还有 DSM、同步与尾部。这个模型不证明吞吐实增两倍。

<a id="detail-18"></a>

## Hopper seesaw 如何让两组输出用同一个 softmax 分母

两组交替 QK、softmax 与 PV，分别维护 O 左右块，共享同一行的最大值与归一化统计。SS 路径的 P 经 shared，RS 路径可从寄存器消费 P。producer 个数要在具体版本的 CTA 内核中数。[Hopper dense 的发起线程与输出分块](#flashmla-dense-consumers)

<a id="flashmla-dense-consumers"></a>

## FlashMLA Hopper dense 的两组各由谁发起 TMA


FlashMLA `9241ae3e` 的 SM90 BF16 dense decode 启动 256 线程，`wg=threadIdx.x/128`、`local=threadIdx.x%128`。在交替消费阶段，TMA 递归函数只有 local=0 发出 copy。WG0 的 threadIdx.x=0 接 K 维 tile [0,4)，WG1 的 threadIdx.x=128 接 [4,9)，各自处理下一分块对应的区域。每 tile 读 64×64 个 BF16=8,192 B，合计 9×8,192=73,728 B。**预热阶段**首个 K 块以 CTA 的 threadIdx.x 传给同一函数，因而由线程 0 一次发 [0,9)；若还有第二块，亦由线程 0 先发 [4,9)、再发 [0,4)。尾部是否还有下一块决定后续预取是否执行。

WG0 持有输出列 [0,256)，WG1 持有 [256,512)，各 64×256=16,384 个 FP32 累加值。共有 32,768 个输出值，两组共用每行的 softmax 归一化状态，等待相应 K barrier 再消费。历史 seesaw 教学表列过两个 consumer 和一个额外 producer、不同的寄存器预算；若直接套入这里会得到 384 个线程，与此 dense kernel 的 256 个线程不符。项目在 H800 SXM5、CUDA 12.8 报 dense 的计算受限窗最高 660 TFLOP/s，带宽受限窗最高 3,000 GB/s；所引两个极值没有逐次形状或实机 trace。稀疏 decode 的 656 B/token 属于另一 KV 编码。[H800 稠密 9 次搬运与稀疏 top-k](../../hardware/nvidia/E10009-h800-sxm5-hardware-specifications.md#mla-task-length) · [H800 的两个极限窗口](../../hardware/nvidia/E10009-h800-sxm5-hardware-specifications.md#flashmla-dense-roof)

<a id="detail-19"></a>

## 拆 KV 后为什么不能平均各个 partial_O

先按请求实际长度为 split 生成元数据，短请求可只用一片，长请求可与其他请求交错。若局部 O 已归一化，以 exp(lse_i−lse_global) 加权合并；若存未归一化分子，须同时合并对应分母。原示意 chunk=256–1024 token，粒度影响并行度、元数据和 combine。PDL 让后继提前开始，combine 依赖 partial_O/LSE 的读必须在等待后。

<a id="detail-20"></a>

## FA4 中 Tensor Core 算力增幅为何没有等比例降低 softmax 时间

QK/PV 使用 Tensor Core，指数、行归约及 rescale 经过其他流水。B200 该示例以 BF16 1613 TFLOP/s、约 71% 峰值，与 cuDNN 约 1.3×、Triton 约 2.7× 的转述限该基准；另有原文写 1605，不能将不同来源取平均。TMEM 是显式管理的存储，可减少 shared 往返；它不自动替代寄存器 load/store。交替 tile、降低跨 SMEM 运输、在误差允许时分配部分 exp 给 FMA，需要分别测 MMA、SFU、带宽与误差。采用多项式近似时需同时核每元素误差、softmax 后的输出，以及 forward 与 backward 不同的瓶颈。原文对 B200/Rubin/消费卡的推论不作为 forward-compatibility 证明。

<a id="detail-21"></a>

## CuTe DSL 编译快能否取代 target 与运行正确性检查

20–30× 是旧资料的 C++ 编译对照。宿主 Python 接口建立 shape/dtype/layout、causal 和其他参数，选择对应的 forward/backward kernel，再 JIT 和 launch。应分别记录冷编译、cache hit、暖调用、数值及 GPU 时间。SM100 的 TMEM/2CTA 实现与 SM90/SM120 支持表须按实际入口检查；CC 大小、CuTe DSL 与 cuTile 的产品名都不能给出设备支持结论。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60018-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## 例 77 的 warp 分工如何计数

按 forward generation schedule 或 backward kernel 查各角色的 warp 数与总数。等待方的到达计数须按该 pipeline 的生产/消费角色换算成线程数。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60018-type-selections.tsv)

## 相关条目

[DSL attention 的前后向与 split-KV](../cute-dsl/E70008-paged-attention-forward-and-backward.md) · [paged KV、latent cache 和有效 token](../cuda-cpp/E50003-paged-kv-and-latent-cache.md)
