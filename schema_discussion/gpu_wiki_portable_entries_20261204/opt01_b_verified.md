# 可直接转写的核查结果与支持例

这份材料给迁移作者，保留固定版本、源字段和原页坐标方便复核。对读者的交付应是下列技术内容和对应的本仓条目。已实测的项目是在本机新做的 CPU 比对、反汇编与既有报告离线导入，均不产生新的 GPU 性能数据。

## B300 的早期表索引、探针和测量关系

审计标出的五行 csv_facts 来自固定版平台事实表索引。经正式读取，原第 11 行是表头，第 13 至 16 行才是四类资料。读者要找的是单指令的标量/SASS/正确性、按 kind 的 tcgen05.mma 或 mma.sync 吞吐/延迟/MAC 每周期、向量或 TMEM/TMA/原子的带宽、屏障和其他异步生命周期的延迟/语义。在正文用四行“问题→本地测量与适用条件”替换旧五行。另有 184 个历史物理行，R18 已定位 178 个完整、1 个尾注不全、5 个缺开头。带宽表 42/43 的迁移顺序未定，这些未知不能靠另一个格的数填上。

三个 methods 页共 13 个指示读者找 cross_ref 的转介。固定 cross_ref 是机制、系统扫量、组件和历史基线的**家族索引**。它能说明哪些题由哪些试验答，不能为旧文每行生成与某个 cell 的同次运行关系。13 处的技术问法、对应机制页与实际测量格已逐条列出，所有给出的目标和显式锚均查存在。DSMEM 和 cluster 多播分两类，格式转换/解包和格式带宽也分两类。[逐条转写表](opt01_b_relations.tsv)

| 熟悉的词 | 正文直接交付的区别 |
|---|---|
| 宽 TMEM load | 32x32b 的干净依赖链含 wait::ld。x1、2、4、8、16、32、64、128 对应 38、38、39、41、45、53、69、101 cyc。另一个系统测试中 x32 约 80.8、x64 约 146、x128 为 545.81 cyc，记录指出寄存器压力与旁路工作。解释依赖往返时指向前一条实际依赖序列。16x256b.x32 另测 293 cyc，形状不能抹掉。 |
| SMEM→TMEM | 一项 128x256b、grid 296、同时在途 128 个 cp 的系统格为 17,830 GB/s。另一组原指令摘要 18.5 TB/s，148 SM 上按每 SM 1/2/4 warp 扫得约 14.6/18.0/18.6 TB/s。单 warp、单在途的完成时延要用自己的 cycles。 |
| 原子回程 | 单线程、1,048,576 个地址、旧值决定下一地址，系统格 532.7 cyc。具名的 M033 报告两次测量 298–720 cyc，并注明 DVFS。旧 cross_ref 和 reconcile 汇总给 298–791，后者表格写 791。两个上界出自不同记录，不能把 791 归给 M033。共享 atom 与全局 red 各有约 48 cyc 的观察，前者与连续 red 发起的计时语义也不同。 |
| bulk linear | 2 GB 无复用、每 CTA 256 线程、4 级流水、16/32 KiB tile 读到 6600.43/6985.47 GB/s，来源是干净连续流水。旧 3966 的值不能直接作为这一配置的上限。含 tensor map 的 TMA 和 4 行 gather 保具体 box、字节、方向、路径和并发。 |
| MUFU.RCP_NOFTZ | R18 的 35 个算术页有 392 个逐工况检查，326 个原返回含循环直方图。无 FTZ 的 42.0 cyc/op 测整段复合链，静态回边 228 条中有 32 条 MUFU.RCP、64 条 FMUL、64 条 FSEL、两种各 32 条的 FSETP。普通倒数与 FFMA 交替再扣对照的约 20.04 cyc/op 属于不同差分窗。保留下标、掩码、参与 warp、ILP 和有效操作数，不以核心名给每条 SASS 单独填 42。 |

未有独立指令文档的 NVLink P2P、copy engine、TLB、解压、L0 指令缓存，直接连对应有数据的组件/工况。常量缓存的 ld.global.nc 也只能作具名对照。仅保同步时给哪些人更新哪些旧目录的段落，可以去掉。

## 数字如何在仓内复算

- **B300 的占用预算。** 该模型每 SM 64 个 warp 槽、32 个 CTA、65,536 个 32 位寄存器、233,472 B shared。每 warp 的寄存器分配粒度 256 个，每 CTA 预留 1,024 B shared，shared 粒度 128 B。每块 256 线程、每线程 128 个寄存器、65,536 B shared，8 个 warp，每 warp 4,096 个寄存器，每块 32,768 个寄存器和 66,560 B shared。按 warp 槽、块数、寄存器、shared 的限制分别为 8、32、2、3 块。因此 2 CTA/SM、16 warp/SM、理论 25%。写明具体卡与资源模型。要验证自己的 kernel，查询 ptxas 和设备 occupancy API，实测 achieved occupancy 另有来源。
- **SS、TS 与 ridge。** 基数为每卡 BF16 2,290.0 TFLOP/s，例采用 148 SM 和 1.902 GHz tensor 时钟。原接口以已存整卡峰**反算** 4,067.6 MAC/(周期·SM)，把打印值再乘 2×148×1.902/1000 得约 2,290。不要将这一循环倒算说成另一份独立探针。HBM 6.92 TB/s 时，SS 得 330.9 FLOP/B，TS 按 2,048.3 得 296.0 FLOP/B。FP4 的 block-scaled .kind::mxf4.block_scale.block32、K64 得 9,164，A 从 TMEM 并需 cp 供数时按 64.4/72 折为 8,196.7 TFLOP/s。.kind::f8f6f4 的 E2M1 dense、K32 是另一项 4,582 TFLOP/s。厂商稀疏/稠密额定值、历史全核事件和模型各留其数。
- **SASS 空 unit。** 在原种类字段中，FP16→FP32=2291、两种 FP4=4582/9164、FP64 via DMMA=1.1 的单条 unit 均为空，INT8→INT32 的标量也为空。父字段族明为 throughput_tflops_per_precision。FP4 的两条数值又被明确列为 derive 的 TFLOPS 交叉候选，允许以上述来源说明其量纲。FP16 的 2291 是组件字段值，另一个整卡模型默认是 2290.0。应写出这一差别并指定分母。带 unit 的同族条目不自动证明其余标量的工况。INT8 缺值不能显示成 0 或移植另一架构数值。
- **流水级数。** 完成 334.6 cyc、吞吐间隔 64.4 cyc/op 给 5.19565 个在途操作，本例按向上取整加一个填充槽得 7 stages，假设将 233,472 B 均分为每级整字节 33,353 B。实际 tile、并发 CTA、额外 shared 开销可能降低可用数。这是设计模型。
- **逐列最大值。** 真能从仓内取行的先做出来，再移去 cells 命令。直接解析原公开 Markdown 的原子表 27 行，带宽有 26/27 个数，最大 5,890.88 GB/s 对应 16 KiB bulk.add。单次时延只有 1/27，532.7 cyc，来自上面的单线程依赖链。格式表六行，带宽最高为 BF16 的 6,704.85 GB/s，而元素率最高是 MXFP4 的 11,732.32 Gelem/s。DSMEM 四格中只有两格有时延，peer 的 201.01 cyc 为二者最大。cp.async 的 13/13 个带宽最大 6181.85 GB/s。给出百分比、分子、分母、行坐标与相同配置的其他条件。原聚合把 m_converged=true 计入有效项，公开新表前把布尔状态、嵌套指标和物理标量分型，空列不得按零补。985 格的算术全族最大值与 35 个专题覆盖的 392 个逐格检查是两种分母。

## H100 地址形状与可自足的 CUDA 探针

H100 原表所用的九种 warp pattern、十种 128 线程 CTA 的置换与一个别名已在本地 Python 中用地址公式重写。每条访问 16 B，案例假定各 region 和首址对齐。B 把奇偶 lane 分到两条远流，C 用前/后 16 lane 分流，所以有相同的 sector/line 覆盖。按活跃 lane 到访问区间枚举，A/B/C/D 的 32-B sector、64-B half-line、128-B line 各为 16/8/4，E 与 J_16lines 为 16/16/16，F 为 32/32/32，K_same_half 为 16/8/8，K_split_half 为 16/16/8。每 CTA 固定覆盖连续 2,048 B，置换只改 thread→slot。以原 CPU 地址函数逐个比过 10×128 个映射，另外核对 pair_contiguous 与 sector_striped 的 128 个位置。该编排产生几何计数，不能给出实际 DRAM bytes。原报告是 streaming、8192 iterations、3 warmups、5 repeats，H100 的硬件计数权限不足，表要保 requested bytes/elapsed 及与其他 load/store 工况的差别。[本地地址枚举](opt01_b_warp_addresses.py)

单依赖链的自写 CUDA 用一个线程、随机打散的单环 uint32 索引、ld.global.cg 缓存策略。前项给出下一次地址。一次完整遍历预热，7 次各自通过 clock64 窗计时，输出核末索引、工作集 B、步数和 min/median/max 周期。循环含地址运算和控制，cache、TLB、DVFS 都可能影响它。平均 cycles/step 只属于本机程序和这些输入。用 4-B 索引构成的 .cg 链不能回填旧 8-B 指针链的 L1/L2/DRAM 读数。若要估斜率，要固定工作集与路径另扫多组步数。[自写 CUDA 探针](opt01_b_pointer_chase.cu)

~~~bash
nvcc -O3 -std=c++17 -lineinfo -arch=sm_103 opt01_b_pointer_chase.cu -o chase
./chase --self-check
cuobjdump --dump-sass chase
./chase 65536 262144
~~~

本机 nvcc、ptxas 和 nvdisasm 是 13.1.115，Nsight Compute 2025.4.1.0，GPU 设备数为 0。前三步已实做。SM103 机器码有起点 CS2R、多组 LDG.E.STRONG.GPU→下一地址的 IMAD.WIDE，末值参与界限谓词并在有效分支后读第二个 CS2R。最后一条在本机以 77 退出并报告无设备。现有 CREDUX 独立 PTX 也重编了 sm_103a，在 nvdisasm 的函数偏移 0x40 得 CREDUX.MAX.F32。保留这种小型、完整的可编入口。例 89 的完整公开项目和不同修订 CTA/cluster 则以已交付的静态结果为主，公开下载只为想复编的人服务。[现有静态探针](../../gpu_wiki/microbench/nvidia/B300/warp-collectives.md#static-probe)

## FMHA 和 BF16 MoE 的实际调用合同

旧算子固定树 448ab852 的四组 reference、input、metadata 已在内存中核查。以下结果来自自造的小输入经 PyTorch 2.10.0 CPU 运行正常 Model.forward，没有使用冻结样本或候选的性能时长。

| 实际调用 | 可直接回答的规则 | 人工输入和原参考输出 |
|---|---|---|
| fmha_bf16，fmha_fp16 | 参考以自然指数计算有效 logits 的 logsumexp。给定 sinks 时，逐头将 sink logit 合入归一化分母，主输出同时缩小。给了 LSE 缓冲便将总自然对数除以 ln 2 写入，return_lse 控制是否把 (out,lse) 作为返回。shape 展开按实际页表和 cu_seqlens。 | 一个 query、一个 head、两把可见零分数的 key，V=(2,6)，scale=1，无 sink，两者 out=4、LSE=1 且返回这两个调用者缓冲。加一个 logit=0 的 sink 后两者 LSE=1.5849624872207642，BF16 out=2.671875，FP16 out=2.666015625。二者各自的默认验收配置均 atol=0.01、rtol=0.05、max_mismatch_fraction=0。 |
| fmha_fp8_per_token_head | 这条入口的 Q 和 out 是 BF16，K/V payload 是 E4M3，K/V scale 按 token 与 KV head 取，Q 的归一因子是 1。每组至多 32 key，QK 后乘 softmax/K scale，用未舍入权重更新分母。加权 V 项先把未归一 exp 权重×V scale 舍为 BF16，再与存储 V payload 做 PV。入口固定因果、无滑窗和 sink，对外只原位写 out、返回 None。实际 normalizer 始终设 lse=None。 | 同样的零分数和 V，FP8 payload 配 unit scale 得 out=4、返回 None。这条 ABI 没有对外 LSE 可问底数。共用 helper 中保留的 log2 转换在此入口不可达。mutated_inputs.out 的配置为 atol=0.01、rtol=0.05、max_mismatch_fraction=0.001、max_rel_l2=0.01。 |
| bf16_fused_moe | 输入/权重展开为 FP32，FC1 点积→BF16→FP32。按输入选 gated 激活，先乘本路 score，再 BF16→FP32。FC2 点积→BF16→FP32，各 expert 对同一 token FP32 累加，最终转到 y.dtype、原位写 y、返回 None。无路由的 expert 无贡献，负路由 ID 不匹配任何 expert。精确 gating 还受 SITU 或 alpha/beta/clamp 控制。 | 取 SwiGLU、alpha=1、beta=0、无 clamp。x=(1,1/128)，gate 权重=(1,0.5)，up 权重=(1,0)，第二投影非零系数 1.5。一条 score=0.3 的有效路原模型输出首元素 0.330078125，若乘分数后移至 FC2 之后则 0.328125，若跳过 FC1 舍入则 0.33203125。两个相同 expert 分数 0.3/0.7 加回同 token，原模型得 1.09375。 |

MoE 对照显式构造人工 CPU 表示并以正常 forward 调用。原输入工厂即使指定 CPU 也会查询 CUDA 设备属性，故没有将它当作可随仓分发的 CPU 步骤。新的纯标准库算例重做有限标量的 FP32、BF16 最近偶数舍入，保留这三个非退化结果和双路和。它可作为正确性示意，不是对历史候选的整算子认证。两项数值错误在这些元数据容差下也可能通过，示位点比只说“验收通过”更能表达合同。[MoE 的本地算例](opt01_b_moe_rounding.py)

## NCU 分类、报告窗口及机器码

固定版 e09aea9a 的标量分类器有 24 个真实 metric 输入、18 组标签/强度。所有可用输入先按数值转换；缺键、None、无法解析的值中只有 atom sectors、red sectors、local loads、local stores 在原程序默认取 0，其余缺失本身会影响规则。D 直接读取 smsp__sass_average_data_bytes_per_sector_mem_global_op_st.ratio，阈值为严格小于 16。C 需要实际 load sectors、requests，requests>0 并且 sectors/requests>5。B 在 waves>1 时用 (ceil(waves)−waves)/ceil(waves)>0.15。F 在 FMA active>50 且 tensor elapsed 缺失或 <1 时给 high。不要从这些启发式输出反推硬件因果。

当 gpu__compute_memory_throughput.avg.pct_of_peak_sustained_elapsed 同时大于 30 和 sm__throughput.avg.pct_of_peak_sustained_elapsed 的 1.5 倍时，只有本次已命中 C、D、E、H 之一才抑制后备 _mem。G、K 和 M 等其他标签可以共存。设 SM=20%、memory=40%，无其他输入时给 _mem。store bytes/sector=15 只得 D，等于 16 后备恢复。long scoreboard=2.5、DRAM read=40% 同时得到 M 与 _mem。long scoreboard=4、DRAM read=40% 得 E-medium、M-medium，E 抑制后备。short scoreboard=3 只得 H。逐项用固定程序实际跑过。

自写程序接受一份单 action 的 JSON（键为完整 NCU metric 名、值为 raw 数值或数值字符串）。它直接给读者可看可运行的全部别名与阈值。以原程序比过 672 个单键/边界输入及 12,000 个固定种子的合成输入，18 个 rule/strength 都出现，逐条顺序与强度相同。还用 NCU 报告 API 离线逐个重新装入已有的 34 份真实 B300 报告。它们的分类器输入并集恰有五项，即 SM 数、grid 大小、寄存器数、waves/SM、理论 warp occupancy。两个实现逐 action 相同，6 份 A-high、3 份 K-medium、25 份空结果。没有进行新的设备采集。原程序的报告说明文字和项目服务均未搬入。[本地分类例](opt01_b_ncu_classifier.py)

报告读法正文放一组真实可复算的字段。同一次 launch 的 DRAM 读 17,226,318,080 B、写 5,102,848 B、耗时 5,534,048 ns，合计除以 ns 得十进制 3,113.710 GB/s。换其他 kernel 的时间、拼另一个 action 的 PC 就破坏含义。SASS 的 cubin 反汇编以函数和相对 PC 配对。报告中要用同一 action 的绝对 PC 查 SASS、PTX、源行和 metric 自带的 correlation ID。某个数字恰好也是可反汇编地址，不能建立指标归因。R18 核过的 2CTA commit 在一个报告有 SASS/PTX/源行，另一个实际 BF16 报告的 161 个选中地址能读 SASS，缺对应 PTX/源行。保留这两种结果及查自己报告的方法。

## 可保的结论和可去的过程

- **原时长不可发布的五窗。** L20D 研究有 20 个算子×10 case×5 窗，合计 1,000 窗、1,900 launch。原表可重算 505 个单 launch 窗、495 个多 launch 窗。按相同范围筛选，先将该窗各 kernel 的 ns 求和，再按 1000 换算为 µs，最后取五窗中位。可另用明确标“自造”的 1000+2500 ns=3.5 µs 教操作。原工况没有足够 DRAM 字节或 Session/cubin 时，只给能核的计数和算法。删除私有 git show、CSV 地址及“获得授权后运行”的说明。
- **42 项上报。** 一项 B300、148 SM、CUDA 13.2、1 CTA/SM 的 FP8 attention 比较，KV 宽从 128 改为 256、每次循环的 MMA 数 4→8，作者报热端到端 84.8→92.4 µs，约慢 9%，正确性对照相对 L2 8.7e−6。原复现依赖个人机器的输入与临时冻结版本。可保上报与参数，说明复验还需等价的 variant、相同 TMEM/SMEM 预算和热时窗，并强调观察未经该探针独立核实。移除机器路径和“照原命令重放”。关联未经控制的变量不能写成已证根因。
- **500 个周期与缺件。** 七个套件的 500 个参考记录可交 case、实际 kernel ordinal、SQ/SK 等输入语义、grid/block/cluster、周期与时钟。每 case 的原 Session 没取得，不能教读者下载 500 个不存在于发布物的报告。FlashKDA 的六个 NCU JSON 未在已查固定树中，仍可写 256 线程/CTA、8192 B 静态 shared、0 动态 shared、128 对 40 regs/thread、occupancy API 得 2 对 6 CTA/SM。这些不能产生逐 PC 时长。H100 PCIe 的私有原报告保原采集版本 2025.1.1.0 和缺四个关键计数，CLI 导入命令只用于读者自己的文件。
- **程序/旧卡的摘表。** Python DSL 内 remote_abba_script、session_root、startup_token，以及内部 build/sandbox/gate 命令可移除。若一个调度条件实质决定合法张量或访存布局，就写准入谓词与失败输入。NIXL/通信投影的“见原定义”要沿真正 call、signal/wait 和缓冲寿命取得结论。MI450 gfx1250 内核显式 32 与某固定 FlyDSL 通用返回 64 是特定实现差别，MI300X gfx942 单独写。S=2、K=8704 时 4352 可被 128 整除，旧文称因此跳过与算术冲突。实际跳过的其他条件未确认。此类审稿本身的来回过程可以去，工程判断要保。

两份原审计列的是疑似依赖、可复用已知条件与无法核真的原重放。以上范围可实际回源或从仓内已刊数据复算，新增程序都能在普通系统 SDK 或 Python 下使用。工具版本、环境、原件缺失和未取得的真机性能已经分别注明。[原审计 A](../gpu_wiki_supervisor_20261203/self_containment_audit_20261204/a_audit.md) · [原审计 B](../gpu_wiki_supervisor_20261203/self_containment_audit_20261204/b_programming_profile.md) · [R18 双读者交付](../gpu_wiki_supervisor_20261203/r18_验收总索引.md) · [R18 源件复算摘录](../gpu_wiki_supervisor_20261203/r18_b_最终复算.tsv)

## 本轮源核坐标（编辑讨论）

| 已核对象 | 供编辑核查的固定位置 | 可分发的内容 |
|---|---|---|
| 三个 FMHA、一个 MoE 入口 | 448ab852500e244b07dff024418c27e6d097f320。各题 problem 下的 input.py、reference.py、metadata.json。BF16/FP16 的 reference 第 38、42、64、67、82–89 行，per-token/head 的 25–45、58–63、75–85 行和 input 第 128–144 行，MoE 的 reference 第 4–13、50–76、80–85 行。 | 上面自写的合同、数学顺序和人工 CPU 例。个人输入、原测量、原实现与部署不随例带出。 |
| 平台和探针关系 | 4b36474c3b9525e96d13427d5a241792c306bb60。在正式读取入口查平台表索引第 11/13–16 行、memory 的 cross_ref/reconcile_report、M033、M044 和列明的参数化推导。同一物理测量的关系要有来源确认。 | 按可公开的原测信息写方法、覆盖量、单位、各自来源边界与仓内互链。原回显不复制。 |
| H100 地址和置换 | QuACK 0735c7d47572bff49b334d5edf35731dffbd2465 的 global_memory_coalescing.py 第 875–943、1240–1279 行，以及相应笔记。10 种 CTA 置换同原函数逐 thread 比过。该固定树根有 Apache-2.0。 | 以上基于数学映射的 Python 几何例。若改为直接采用上游实现，保留其适用许可和版权。 |
| 18 种分类结果 | e09aea9a1c888171d188559398e9d9ebe5b9eadf 的 ncu_classification.py 第 5–24、27–35、37–289 行，根 LICENSE 为 Apache-2.0，NOTICE 中有 Atrex Kernel Agent / Copyright 2026 Alibaba Group。本地例重写阈值与 24 个 NCU 技术指标，仅输出标签和强度。 | 正文给阈值含义、缺键语义和归因限制。若复用上游代码，随附适用的 Apache-2.0 许可、版权及相关 NOTICE。自写 JSON 入口另外把无限和 NaN 视为缺项，文中的算例、本次与原实现逐项核对的有限输入及真实报告均不依赖此扩展。 |
