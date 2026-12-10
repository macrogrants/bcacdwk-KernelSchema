"""Bind the independent review's technical answers to fixed source ranges and R16 coordinates."""
import csv
import hashlib
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from r16_scope_max2_migration import D, NOW, OLD, compact, git, put, rows, sha

LOCK = {z['repo']:z['rev'] for z in rows('r15_b_release_locked_repos.tsv')}
H1ROOT=Path.home()/'gpu_wiki_collect_20261203/h1/aka'/NOW
W = D.parent.parent/'gpu_wiki'
Q='reference-projects/quack'
C='reference-projects/cuLA'
F='reference-projects/flashinfer'
L='reference-projects/LeetCUDA'
O='@old'
oldbase='gpu-wiki/docs/'
paths={
    'cuda':(O,oldbase+'generic/ref-docs/cuda-performance-fundamentals.md'),
    'gemm':(O,oldbase+'generic/ref-docs/gemm-optimization-guide.md'),
    'red':(O,oldbase+'nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md'),
    'orin':(O,oldbase+'nvidia/blackwell/b200/ref-docs/orin-profiling-decode-gemm-b200.md'),
    'mfu':(O,oldbase+'nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md'),
    'guide':(O,oldbase+'nvidia/common/ref-docs/ncu-profiling-guide.md'),
    'top':(Q,'quack/topk.py'),'testtop':(Q,'tests/test_topk.py'),'soft':(Q,'quack/softmax.py'),
    'ce':(Q,'quack/cross_entropy.py'),'qr':(Q,'quack/reduce.py'),
    'dk':(C,'benchmarks/bench_kda_decode.py'),'bt':(C,'benchmarks/utils.py'),'cp':(C,'benchmarks/bench_intracard_cp.py'),
    'mtp':(F,'benchmarks/bench_ssu_sweep_mtp.py'),'sol':(F,'benchmarks/bench_ssu_sweep_sol.py'),'ssu':(F,'benchmarks/bench_checkpointing_ssu.py'),
    'source':('.','src/aka/execution/profiling/nvidia/ncu_helpers/source_metrics.py'),
    'nu':('.','src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py'),
    'coalesce':(Q,'microbenchmarks/global_memory_coalescing.py'),
     'pipe':(O,oldbase+'nvidia/common/ref-docs/software-pipeline-depth-optimization.md'),
    'convold':(O,oldbase+'nvidia/common/ref-docs/cutedsl/cutlass-conv-implicit-gemm.md'),
    'convnew':('reference-projects/cutlass','include/cutlass/conv/convnd_problem_shape.hpp'),
    'cu':(O,oldbase+'nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-pipeline-tma-async-api-notes.md'),
     'nccljson':('reference-projects/flashinfer/3rdparty/nccl','plugins/profiler/inspector/grafana/nccl-inspector-job-performance-template.json'),
    'hc':(L,'kernels/swizzle/hgemm_mma_swizzle.cu'),'hs':(L,'kernels/swizzle/README.md'),
    'hbase':(L,'kernels/hgemm/mma/basic/hgemm_mma.cu'),
    'gdn':(O,oldbase+'nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md'),
    'roc':(O,oldbase+'amd/cdna3/kernel-opt/gluon/rocprof-trace-decoder.md'),
    'rel':(O,'gpu-wiki/docs/RELATIONS.md'),
}
home={
 'cuda':'programming/cuda-cpp/kernel-optimization.md',
 'vec':'programming/cuda-cpp/vector-copy-tail.md',
  'ccp':'programming/cute-cpp/selecting-a-collective.md',
 'tile':'programming/cuda-cpp/grouped-tile-scheduling.md',
 'dsl':'programming/cute-dsl/layout-and-pipelines.md',
 'op':'programming/cute-dsl/operator-entry-points.md',
 'sm120':'programming/cute-dsl/sm120-state-and-copy-controls.md',
 'tim':'programming/cuda-cpp/attention-measurement-windows.md',
 'history':'programming/cuda-cpp/historical-techniques.md',
 'prof':'profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md',
 'prof1':'profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md',
 'oth':'profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md',
 'res':'profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-resource-and-rollup-checks.md',
 'b200':'hardware/nvidia/B200_hardware_datasheet.md',
 'root':'README.md',
}
# Distinct reader questions and exact validation context. Ranges are witnesses, not blanket status changes.
facts = [
('C-sector','vec','新增条件与更正','按旧示例能否断言第 2 段访问均为跨步？','取 blockDim.x=256，每个 warp 的 t=0…31 各取一个对齐起点的 FP32。旧式 idx=blockIdx.x*t+256 在 block 0 广播单个字、block 1 连续、block 2 步长 2，分别落入 1、4、8 个 32 B sector。先代入 block 和 lane，再判断访存模式；这些计数不含缓存命中或整核时长。','cuda@19-30','C-sector','32 B sector 的口径同时核版本化 NCU Profiling Guide 的 Device Memory Accesses。'),
('C-AoS','vec','新增可复算分支','读取 Point3D.x 为何仍能合并部分请求？','32 个 lane 只读各点的 x，float x/y/z 连排、结构跨度 12 B、数组起点按 32 B 对齐。128 B 有效数据落在 12 个 sector；分列的 x 数组触及 4 个。读取 y/z、换对齐或改变访问宽度须重新算；一个 warp 发出的内存请求和触及的 sector 含义各异。','cuda@61-78','C-AoS','固定旧章只作为例的出处；计算声明几何假设。'),
('C-bank','vec','新增例外','把 float tile[32][32] 改成 [32][33]，列读和行首向量对齐分别怎样？','按 32 个 4 B bank 的一次 warp 标量读计算，读不同的 tile[lane][c]，行距 32 字时 32 个地址在同一 bank；行距 33 时每个 bank 一个字。行距 2 时每 bank 两个不同字，同一地址则可广播。行距 33 是 132 B，即使行 0 有 16 B 对齐，行 1/2/3 的行首余数也是 4/8/12；移植 float4 行向量前应逐行验地址。','cuda@84-101','C-bank','标量 bank 映射及对齐推导；向量指令每次的 transaction 划分须另核，不报实测倍数。'),
('C-tiling','cuda','新增计数口径','两次 __syncthreads 与 T 倍减少读量各依赖什么？','H=W=K=64、CTA 方形输出 tile=16，朴素每输出逐 K 从全局读 A 和 B，一共 524288 个元素；每 CTA 每 K tile 各读一个 16×16 的 A、B，共 32768 个，另有 4096 个输出写。两个同步分别防止消费未装齐的数据、下一块覆盖仍在消费的数据。此处算源码显式读取；缓存、边界及双缓冲会影响实际 DRAM 和同步协议。','cuda@103-119','C-tiling','已对照正式 reuse 总述；提供可重算分子和写回，不把示意循环计成 GPU 实跑。'),
('C-tile-waves','tile','新增分母区别','九个 tile 的 75% 是矩阵几何浪费还是最后一波空闲？','假定 4 个等价槽、每槽一次处理一个等时 CTA，9 个完整 tile 需 3 波，槽利用率 9/12=75%。另设一槽，M=65、N=64，tile=64×64，单槽始终忙；若按整 tile 支出，输出几何覆盖率为 65/128。提高驻留 CTA、多阶段长短不一、尾部掩码均需更换模型。','gemm@379-385','C-tile-waves','旧章把尾波称作 Tile Quantization；在读者主文分别定义工作槽与几何分母。'),
('Q-softmax-schedule','dsl','补当前 SM12x 阈值解释','同一行宽为什么 softmax 前后向要用不同数量的线程和 cluster？','QuACK 0735c7d4 的 SM120/FP32，N=8192 两向各 128 threads/row、cluster 1；N=8193 前向 128/1，反向 256/2；N=16385 前向 256/2，反向 256/4。SM80 两向都固定 cluster 1。其余门槛全未命中时，SM12x 的 cluster 上限为 8，已走此分支的其他架构为 16。区分 row threads、每 CTA 线程数及 cluster 中 CTA 数；正式页两个已有原注可以接到这组临界输入。','soft@37-64 soft@221-251','Q-softmax-schedule','焊定源码宿主选择函数并替换 get_arch_enum，80 组输入。此为选择逻辑，无 GPU 性能结论。'),
('Q-CE-dispatch','dsl','细化 bias-and-loss 的正常入口','return_dx、autograd 需要反传和直接实例化类何时选择双遍？','cross_entropy_fwd 在 return_dx 时准备 dx；固定 compile 用 online_softmax=not has_dx。正常 return_dx=True 因此走两段 FP32 归约；默认 return_dx=False 走单段 Int64。公开 autograd.forward 请求 lse、默认不取 dx，并保存 x/target/lse/weight，由单独 backward 使用。直接类的 online 分支支持按 mdX 条件返回 exp_x，不能代替这两个公共调用路径。','red@235-252 ce@28-38 ce@217-225 ce@269-307 ce@367-390 ce@674-712','','固定公开入口、编译选择和设备分支。'),
('Q-CE-mean','op','新增聚合口径','按行值相同，weighted mean 如何出现另一种答案？','公共 cross_entropy 默认 reduction=mean。以三行 target=(0,1,-100)、有效两行 logits=(0,ln3)、权重 (1,3) 为例，none 得 (ln4,3ln(4/3),0)，sum 约 2.24934，mean 除有效类别权重之和 4，约 0.56234。无权时除有效行数 2，约 0.83699。此版全为默认 ignore_index 时 mean 是 0/0。区分损失归约、返回 lse、是否物化 dx。','ce@155-191 ce@227-260 ce@715-764','Q-CE-mean','真实公开 wrapper 的末段运行于 CPU，叶层逐行损失由 PyTorch reference 提供；未运行 GPU。仅举默认负 ignore_index。'),
('Q-softmax-merge','op','新增归约反例','两个 warp 的局部 softmax 分母可以直接相加吗？','两组 logits=ln(2,2)、ln(4,1)，各自 max=ln2、ln4，局部分母为 2、1.25。统一到 ln4 后是 2×(2/4)+1.25=2.25，得 (2,2,4,1)/9。源码将局部 max 和 sum 作为一对打包；无论 block 或 cluster 合并都要把 sum 换至同一最大值。请求 exp_x 时还要将局部指数转到相同基准。','red@191-212 qr@189-241 qr@249-285','Q-softmax-merge','固定发行分支 + 数学参考，反例限有限输入。'),
('Q-topk-contract','op','新增调用门禁及空输入例外','只满足 0<k≤N 能否在这个 CuTe DSL TopK 入口工作？','输入非空且是支持 dtype 的二维张量时，宿主 wrapper 后还有构造检查：N、k 各是 2 的幂，k≤128、N≤4096。N=128,k=3 与 N=96,k=8 的 wrapper 数值条件成立，构造被拒；4096,128 的构造通过。二维 M=0、N>0 时 wrapper 核 rank/dtype/k 后提前返回，不能从空输入推定任意非空形状已支持。输出值沿输入 dtype，indices 为 int32。','top@27-54 top@215-254 top@257-272','Q-topk-contract','构造通过的样例未编译/运行设备 kernel。'),
('Q-topk-output','op','新增输出范围与反向','fused top-k softmax 的概率在哪个域归一，未选列有无梯度？','以互不相等的 logits=ln(8,1,4,2)，k=2，选列 0、2 后再在所选值内归一，概率参考是 (2/3,1/3)。若上游为 (2,-1)，先算点积 1，再算选中梯度 (2/3,-2/3)，散回四列得 (2/3,0,-2/3,0)。关闭 softmax 则直接散回上游值。此为数学基准；具体 FP32 位打包和转换会造成误差。','red@318-333 top@167-190 top@397-438 testtop@39-79','Q-topk-output','公开测试断言和 CPU autograd reference。'),
('Q-topk-lowbits','op','新增有界的数值反例','为什么 FP32 输入中非常接近的两列，TopK 的排序可以改变？','固定实现 N=64 将每个 FP32 的低 6 位用于编码列号，输出再清掉这 6 位。令前两列位模式 0x3f800000、0x3f800001，其余列为零，求 k=1。两者清位后相同，正值分支的反码索引使列 0 先于列 1，所得值 1；把第二项换成 0x3f800040 则列 1 胜出。该构造只检验正有限 FP32 的排序键，在严格次序的应用里需要原值与原索引额外校验。','top@105-136 top@155-169 testtop@39-60','Q-topk-lowbits','用原位运算逐位还原，无 GPU 执行。'),
('P-replay','prof1','新增版本化工具方法','同一名字的多个 kernel 跨 application replay 顺序改变，如何选择匹配？','本机 2025.4.1.0 CLI 在每个进程/设备作用域提供 name、grid、all 三种键；grid 为名称和 grid/block 尺寸，也是默认，all 还含 context/stream ID。strict 要求所筛 kernel 全部按完全同序匹配；默认 balanced 要求全部匹配但允许变序；relaxed 只保留可匹配者。比较所得报告要记录策略和是否丢了 kernel。','guide@173-181','P-replay','本地版本化帮助；该方法只描述工具，独立于 L20D 私有报告。'),
('P-communicator','prof1','更正真正被 CLI 拒绝的旧命令','2025.4.1.0 上怎样声明相互等待的 4 个 NCU 进程？','原章两组 MPI 示意含后续版本或错误拼法。实测本机参数解析只列 none/tcp；4 个 TCP peer 的参数是 --communicator tcp --communicator-tcp-num-peers 4，可按问题启用 --lockstep-kernel-launch。原写 --communicator-num-peers 4、shmem、--communicator-shmem-num-peers 均被本版拒绝。标明每个进程的匹配范围和输出文件；传参通过仅证解析。','guide@320-330','P-communicator','真实参数解析，无 MPI 或 GPU 采集。'),
('P-axes','res','已有模型规则；新增同一报告的反例坐标','API 给出 correlation IDs 就能解释为指令 PC 吗？','正式 06 号非方阵报告的同一 action，launch__block_dim_x 值 192、1 个相关实例，ID=0；launch__occupancy_per_register_count 有 257 个实例，起始 ID 为 0、1、2。dram__bytes_read.sum 有整核读量，但 instances=0、没有相关 ID。只有具名 per-PC 指标与对应地址/源行才进 SASS 轴；行和文件只汇总可加指标。原 helper 会分别报告 not-a-source-counter 与 non-additive-rollup。','nu@490-508 nu@671-718 source@135-194','','r16_scope_max2_report_api.tsv 实查 3 个既有原报告；R16 resource-and-rollup-checks 已写身份差异，一个原报告不重复计为新测。'),
('P-sectors','prof','补工具定义及与 CUDA 例互访','一个 warp 的 request、sector、wavefront 能否相互替代？','NCU 2025.4 术语里 request 是一次对硬件单元的访问请求，可含多个 sector；32 B 对齐的 sector 是较小的数据单位。一次请求至少形成一个 wavefront；同一 wavefront 的工作并行，通过多个 wavefront 的工作分多个周期处理。每个 warp 连续读 32 个相邻 FP32 可推算 4 个对齐 sector，从此几何数本身无法得出 wavefront 数或 DRAM 字节。','guide@223-229 cuda@14-30','C-sector','已核发行手册 ProfilingGuide/index.html#quantities，术语 1439–1462 行，正式脚注采用真实厂商 URL。'),
('P-cula','tim','补同名 --ncu 的调用与测窗差异','cuLA 的 --ncu 是否自己启动采集器，又是否每次都包含状态重置？','KDA decode 计时对象先做正确性对照（包括最终 state）；--ncu 把 30/200 默认 warmup/rep 改成 1/1。计时 helper 每次先在同一流做 setup 拷贝，才 record start、调用和 record end，默认 IQR 平均；单样本不能估散布。另一 intracard_cp 用一对事件围起整段 n_iters 后除以次数；--ncu 和 sanitizer 均使默认变为 1/1。工具标志本身不能证明已经取得 .ncu-rep。','dk@19-39 dk@285-324 dk@354-361 bt@63-103 cp@117-132 cp@295-312','','固定库方法；R16 正式计时表有原卡实测，代码示意不能新增 B300 原报告。'),
('P-ssu','prof','新增引擎的采集窗差别','两个 SSU sweep 在 --ncu 下返回 0.0 是零耗时吗？','FlashInfer 的 MTP 和 SOL sweep 在 NCU 分支各调用一次 kernel、同步，并返回 0.0 作为控制值；最后的计时汇总在 --ncu 下跳过。另一 checkpointing_ssu 的 --profile 在进入参数遍历前调用 cudaProfilerStart，结束后 Stop，一个包围范围内可含多组配置。使用者仍需在报告中定位 action 和所需输入；将占位值送进回归表会误判。','mtp@92-112 mtp@413-424 sol@244-258 sol@562-576 ssu@1262-1273 ssu@1307-1318 ssu@1394-1402','','库作者固定源码，不赋予报告生产版本。'),
('P-inspector','oth','纠正 NCCL Inspector 面板名并落实数据维度','同一个 Grafana 面板名写 NVLink Only，实际选择哪类 NCCL 数据？','固定 dashboard 的 panel 244 名为 Exec Time (us) NVLink Only，实际查询 nccl_p2p_exec_time_microseconds：Send、n_nodes 不等于字符串 1，按 message_size/nranks/n_nodes 分组求均值；标题与分组不符。相邻 Send 的单节点时间 panel 242 取 n_nodes 等于 1。单节点条件本身没有核对 NVLink 链路。20 个实际 PromQL 单独留账；它们是作业导出器规则，Grafana schemaVersion=42 并非 NCU 或报告的生产版。','nccljson@630-655 nccljson@834-875','','既有 H100 页 other-tools 作导向；不把 NCCL 模板写成 H100 PCIe 实测。'),
('C-swizzle','vec','补有真实 CUDA 实现的布局判断','MMA 加载采用 swizzle 时，A 的生产和消费如何保持一致？','LeetCUDA 的 FP16 16 列 A tile 把每行分成起点 j=0、8 的两组，每组 8 个 half。映射取 ((j/8 XOR i/4) mod 2)×8，行 0–3 保留 (0,8)，4–7 交换到 (8,0)，8–11 保留，12–15 再互换。生产端 128-bit 写入和 ldmatrix 的行指针都用这一映射，B 的对应原子路径另核。它只映射组起点；不能拿返回值作为所有标量 j 的列号。','hc@291-305 hc@337-369 hc@456-486','C-swizzle','用 nvcc 编译固定源码原有 host/device 函数并在宿主逐行检查 32 个坐标；无设备运行。'),
('P-LDSM','vec','区分 CC8.9 计数与下一节具名卡的时长','README 中的 0 bank conflict 和 58.61 TFLOP/s 属于同一个设备窗吗？','原 NCU 文本为 1024³、设备字段仅 Device 0、CC 8.9。同一 grid 128×64、block 32 的 naive/swizzle，ldsm.sum 从 2097152 到 0；同一 grid 8×8、block 256 的 warp-tiled 两核从 2359296 到 0，模板末参也由 0,0 变 0,8。它们提供 LDSM 冲突计数而没有生产版本与两个对应时长。后续明确写 RTX 3080 Laptop 的 4096³、W=1、R=10 时间 0.00392888→0.00234496 s，约 1.68 倍；不能把两个窗口拼为同卡归因。','hs@23-69 hs@73-84 hbase@349-366','C-swizzle','固定作者原始输出；GPL 原件保留许可证，短事实自写，日志文本不再发布。'),
('H-Orin-e2e','tim','取回原设备及原工作量','标有 B200 的旧文件里，27% 指哪个设备和计时边界？','实际叙述为 Jetson AGX Orin/SM8.7 上的 wall-x 3B BF16，单张 640×480 图、最多 64 新 token、3 次预热及 10 个计时样本、GPU 锁定 1300.5 MHz。作者表给端到端均值 8681→6360 ms，降幅约 26.74%，另列吞吐 7.4→10.1 tok/s。不要并入 B200/B300；记录为作者旧表，原生产 profiler 版和逐次样本未见。','orin@70-87','H-Orin','原稿作者汇总/算术，成文保持依原权利自写和链接，不复印全表。'),
('H-Orin-window','tim','新增隔离窗及范围','Orin 上 isolated prefill 和端到端 FA2 改动会给相反信号吗？','同文隔离 batch=1、16 heads、D=128、S=420 的 prefill 给 TRT-LLM 0.075、cuDNN 0.127、FA2 0.306 ms。作者另试不传 attn_mask、传 is_causal=True，叙述得到 0.076 ms。端到端 27% 的基线含框架调度和实际后端，两组数字各保留其基线和版本。FlashInfer 一行仅标 TBD，保留未测。','orin@184-204','H-Orin','同一旧章中不同实验身份；比值 0.306/0.075≈4.08。'),
('H-Orin-time','tim','更正分母和归因强度','“67% 框架开销”是由哪两个测窗相减的？','逐步的原表是 97.2 ms wall 与 29.7 ms kernel，差 67.5 ms，除 wall=69.44%，按 64 步为 4320 ms。段落还给 32.7% 利用率，若采用该量会得另一个补数；原件未提供能将所有余量独归 Python、GIL 或 launch 的逐事件时间线。旧作者另记 FA2 的空闲/高 CPU load 平均值 6360/16289 ms，变慢约 2.56 倍，因果成分仍为作者解释。','orin@157-172 orin@244-253','H-Orin-time','不要把摘要的 67% 代替逐步的 69.44%，采集版本和原报告未给。'),
('H-Orin-traffic','tim','新增数值冲突','作者称某步只达到 72% 带宽，能否由同页重量和耗时重算？','原模型约 4.3 GB 权重读量、168 GB/s 参照、约 25.7 ms 的 GEMM 窗。由此算下界 25.60 ms、有效量约 167.32 GB/s，相对所列 168 为 99.59%。72% 缺独立峰值或不同字节分母；不回填。64 MB、256 MB、1 GB 单独缓冲测窗也各有原配置，不能代替模型权重的实测 DRAM 计数。','orin@117-141','H-Orin-traffic','作者估算和缺失分母；不宣称唯一瓶颈或新 GPU 实测。'),
('H-B200-clock','b200','纠正冲突公式并保留两种原值','B200 旧章的 clock-corrected MFU 应按哪个方向归一？','原文定义 nominal MFU=F/(t×peak_nom)。假设相同指令构成且峰值随频率线性变，改用实际时钟对应的峰值应乘 f_ref/f_actual。2048³ 的 46.63%×1965/1939≈47.26%，4096³ 的 58.50%×1965/1586≈72.48%；旧公式反写 f_actual/f_ref，给出不同值。TCA 仍以自己的 active/elapsed 计数定义，不由这一折算直接得到。','mfu@54-64 mfu@68-88','H-B200-clock','旧章转述的 B200 数表及独立算术；原采集版本、报告和峰值口径缺件，不占版本化 B300 Profile 主行。'),
('H-B200-active','b200','新增可复算局部观察','为什么不能把 B200 这两次 FA2/cuDNN 的“四倍”当每条 HMMA 的普适实际吞吐？','作者同表给两组 34,359,738,368 FLOPs，分别除指令数 8,388,608 和 65,536，得 4,096 和 524,288 FLOP/instruction；除以各自 TC active cycles 67,108,864 和 16,777,216，得 512 和 2048 FLOP/active-cycle。工作量和两种分母均保留。这个 4 倍属于所报两次观察；同章以原始 MFU 7.63% 除 TCA 51% 约为 0.150，不能直接复出标为 0.254 的另一列。','mfu@133-154 mfu@183-199','H-B200-active','未经报告独立检验的历史作者聚合；不能凭它证明物理计算 lane 的开启比例。'),
('C-conv-roles','ccp','补被围栏截掉的操作方向及形状','从 fprop 移植 dgrad 或 wgrad，A/B/C 还能按原顺序传吗？','用 2D cross-correlation、groups=1、单位 stride/dilation、零 padding；activation NHWC=(2,5,7,3)、filter KRSC=(11,3,2,3)，输出 NPQK=(2,3,6,11)。fprop 的 A/B/C 是 activation/filter/output，dgrad 是 output/filter/activation，wgrad 是 output/activation/filter。wgrad.get_shape_A() 还把 N×P×Q 线性化为 36，得到 (11,36)。同样的三个指针在调用方向改变时承担不同角色。','convold@324-348 convnew@161-181 convnew@345-380 convnew@395-450','','nvcc 13.1、固定原头的 3 个真实宿主构造及 getter；r16_scope_max2_conv.tsv。旧 L348 的围栏和技术叙述同一行，R13 原区间没有此整行。'),
('C-pipeline-depth','dsl','区分示意曲线与测量','旧图的 2、3、4、5、6、7 是测得的最优 stage 值吗？','图用 Performance 和 num_stages 作坐标，作者在 L377 概括 stage 太少时 MMA 可能等待、太多时共享内存压力会限制 occupancy。图上没有采集器、工作量、数值纵轴或可校验样本，不能由线条最高处确定一个通用最优层数。按同一 tile 的每 stage 存储和固定卡的 residency 作界，再以同一 workload 验。','pipe@359-378','','9 个当前待判来源是轴、笔画和标签；实体技术问题由 L377 承接，两种角色分开。'),
('H-merged-fence-measure','cuda','量化线索与权源边界','初学 CUDA 示例的 15→110 GB/s 是否能作为 B300 上 coalescing 的预期收益？','这行藏在 GEMM 旧章 L96 关闭围栏的尾部，前面 1D block 的代码表明线程如何铺到列。旧章自述综合约 70 篇社区文章，给 15→110 GB/s 和 300→约 2000 GFLOP/s，却没有本行对应卡、独立原报告、测量窗口或来源授权。两个比值约 7.33 和 6.67，止于旧二手线索；确定的 lane 地址计算另见 C-sector。','gemm@1-5 gemm@85-96','','R13 全物理区间并未包括 L96；H253 的整合 implementation 只取关闭围栏符，不能复原此尾文。不给 B300 增加测量行。'),
('H-pipeline','sm120','区分历史观察、计划及自相矛盾的叙述','同页哪些 SM120 TMA 方案真正运行、哪些仅设计？','RTX PRO 5000、旧文自称 CuTe DSL 4.4.2 的 D-1 记录三次测试挂起；正文后来说明单线程 guard 与多 warp 记账是作者诊断。D-2 每 warp 独有缓冲/管线仍标 untested。该章 L139–141 又称二者都可行，与前文及追加修正冲突。不要把方案编号、能构造 Python 对象或题头视为性能或正确性证书；正式页已有状态交接，补这里的原作者试验身份与版本。','cu@51-62 cu@91-112 cu@114-143','','原作者记录；实验模型推测与已观测挂起分开。'),
('H-ROC-eligibility','root','仅工具来源与缺件','Gluon 目录里出现 rocprofv3 --att，能否据此建立一份 ROCm 生产报告？','原文描述 .att 二进制解码、加载库位置及 API，并明确 headers 为 MIT、共享库适用另一个最终用户许可。该文件没有报告附件/生产版本，原链接含 develop、latest。作为 AMD 工具方法候选和权源定位，型别、实际可执行性须回既有固定版本；若未获版本，登记所欠字段。不得将此例归到 B300 NCU，也不得用编程平台排除替代对工具轴的判断。','roc@5-47','','工具与授权界线；不把未固定上游示例当实测，不向无资料项目开空页。'),
('H-identity','root','仅来源路由','旧关系文件能否作为同名产品采用同一结果的证据？','固定旧索引把 B200 作为 SM100 的产品层，B300/SM103 的导航排除 B200-only，SM120 独立。该说明可用于查档和发现 Orin 误放；一次实测的设备仍由正文环境、报告或实验材料决定。','rel@27-38','','旧导航上下文，不占一条新硬件实测。'),
]

def main():
    bypath=defaultdict(list)
    oldrows=defaultdict(list)
    for r in rows('r16_b_old_dispositions.tsv.gz'):
        oldrows[r['path']].append(r)
    for alias,(repo,path) in paths.items():
        bypath[repo,path].append(alias)
    evidence=[];positions=[]; materials=[];cache={}
    interested=defaultdict(list)
    for key,target,decision,question,answer,refs,probe,limit in facts:
        page=home[target]
        assert (W/page).is_file()
        materials.append((key,decision,question,answer,page,probe,limit))
        for ref in refs.split():
            alias,n=ref.split('@');lo,hi=map(int,n.split('-'));repo,p=paths[alias]
            if alias not in cache:
                if repo==O:
                    rev=OLD; oid=git('rev-parse',rev+':'+p).decode().strip();src=git('cat-file','blob',oid);u='https://github.com/alibaba/atrex-kernel-agent'
                else:
                    rev=LOCK[repo];pre=['git','-C',str(H1ROOT/repo)];oid=subprocess.check_output(pre+['rev-parse',rev+':'+p]).decode().strip();src=subprocess.check_output(pre+['cat-file','blob',oid]);u=subprocess.check_output(pre+['remote','get-url','origin']).decode().strip().removesuffix('.git')
                cache[alias]=(rev,oid,src.decode().splitlines(),u)
            rev,oid,ls,u=cache[alias];assert 1<=lo<=hi<=len(ls),(ref,p,len(ls))
            digest=sha('\n'.join(ls[lo-1:hi]))
            evidence.append((key,'旧章' if repo==O else '锁定库',repo,rev,p,oid,lo,hi,digest,f'{u}/blob/{rev}/{p}#L{lo}-L{hi}'))
            if repo==O:
                for r in oldrows[p]:
                    a,b=int(r['start']),int(r['end'])
                    if lo<=b and a<=hi:
                        positions.append((key,'old',r['r13_line'],r['status'],p,oid,a,b,'读取区间相交；若包含额外命题逐项检查'))
            else:
                interested[repo,p,oid].append((lo,hi,key))
    for r,z in zip(rows('r16_b_h1.tsv.gz'),rows('r15_b_members.tsv.gz'),strict=True):
        assert r['member']==z['member']
        if not r['line'].isdigit():continue
        choices=interested.get((r['repo'],r['path'],r['blob']),())
        for lo,hi,key in choices:
            n=int(r['line']);e=int(z['end']) if z['end'].isdigit() else n
            if lo<=e and n<=hi:positions.append((key,'H1',r['member'],r['status'],r['path'],r['blob'],n,e,'原物理区间相交；仍核原操作、方向、成员措辞和完整前置'))
    put('fact_candidates.tsv','fact decision question candidate_reader_text existing_page probe_family limit',materials)
    put('fact_evidence.tsv','fact evidence_type parent commit path blob start end span_sha256 stable_url',evidence)
    put('fact_positions.tsv.gz','fact axis physical_member r16_state path source_blob start end join_limit',set_sorted(positions))
    print('questions',len(materials),'fixed ranges',len(evidence),'positions',len(set_sorted(positions)),'unique',Counter(axis for axis,i in {(z[1],z[2]) for z in positions}))
    print('candidate previous state',Counter((axis,state) for axis,i,state in {(z[1],z[2],z[3]) for z in positions}))

def set_sorted(values):
    return sorted(set(values),key=lambda r:(r[0],r[1],int(r[2])))

if __name__=='__main__':
    main()
