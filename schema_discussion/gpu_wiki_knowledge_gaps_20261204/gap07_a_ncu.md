# Nsight Compute 2026.1 在 B300 上的 shared 与 Tensor 分母

## 两个真正的发行构建

| 官方公开日期 | Ubuntu 22.04 NVIDIA 仓包（amd64） | 解出的 ncu --version | 本次查询 |
| --- | --- | --- | --- |
| 2026-03-09 | nsight-compute-2026.1.0，Debian 2026.1.0.9-1 | **2026.1.0.0 build 37166530** public-release | --chips gb110，指定 11 个 base 后得到 484 个完整指标 |
| 2026-04-13 | nsight-compute-2026.1.1，Debian 2026.1.1.2-1 | **2026.1.1.0 build 37634170** public-release | 相同参数，484 条，顺序、字段描述和结果 SHA 与上行相同 |

MIG 用户指南 Table 1 的 **B300 → GB110、CC 10.3** 构成查询芯片的依据。两包都由 NVIDIA Ubuntu 仓条目取得，完整包的长度与 SHA 均对上包索引。gpgv 以 NVIDIA 仓公钥指纹 EB693B3035CD5710E231E123A4B469963BF863CC 验过 InRelease 的签名，InRelease 内 Packages.gz 的 SHA256 又与实际索引相等。在 2026.1.1 本地执行 --list-chips 看到 gb110；2026.1 Release Notes §1.3.2 的 GB11x 为支持架构。发行说明归档路径是 2026.1，目录内同时收录基础版和 Update 1；试取另一个 2026.1.1/ReleaseNotes URL 为 HTTP 404。发行站列出了两个发布日期。归档页面标题中的 13.2 指文档的 CUDA 发行上下文。[版本与日期](https://developer.nvidia.com/tools-overview/nsight-compute/get-started) · [发行说明](https://archive.docs.nvidia.com/nsight-compute/2026.1/ReleaseNotes/index.html#gpu-support) · [芯片标识](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-gpus.html) · [包、命令、SHA 与许可证](gap07_a_sources.tsv)

## 冲突占比的分子与分母

两个版本的 GB110 可查询六个 shared 字段，分别为同一族的“汇总、读、写”三对。查询给每项的类型为 Counter，shared 项的 CSV 单位列为空；它们计事件个数，.sum 对该单元的全部实例求和。分子计 shared bank conflicts，分母计 L1TEX data stage 为这些操作处理的 wavefront。手册说一张 shared 请求可被拆成若干在不同周期处理的 wavefront；同一 bank 的不同 offset 可能产生冲突。wavefront 数与指令条数、lane 个数、有效字节各有其定义。[六个完整名称和本机实取范围](gap07_a_metrics.tsv) · [Shared Memory 表](https://archive.docs.nvidia.com/nsight-compute/2026.1/ProfilingGuide/index.html#shared-memory) · [指标 roll-up](https://archive.docs.nvidia.com/nsight-compute/2026.1/ProfilingGuide/index.html#metrics-entities)

- 汇总分子的基名为 `l1tex__data_bank_conflicts_pipe_lsu_mem_shared`，汇总分母为 `l1tex__data_pipe_lsu_wavefronts_mem_shared`，都用 `.sum`。按 GB110 字段说明，二者覆盖共享读写、LDSM/STSM，也包括 ATOM(S)、LDGSTS、UMEMSETS 与 Misc 等，后几种操作不在普通 `op_ld`、`op_st` 两行的枚举里。未查数据就把“读+写”当作全量会漏项。
- NVIDIA 的 `SharedMemoryConflicts.py` 在两包中逐字节相同。它按读、写分别使用 `…mem_shared_op_ld.sum` 或 `…mem_shared_op_st.sum` 作分子、分母，算 `100 × conflicts_dir / wavefronts_dir`，wavefronts 为 0 时规则内按 0.0 处理。所用 requests 为 SASS shared ld 或 st 指令计数，读侧另加 `smsp__inst_executed_op_ldsm.sum`。对应 requests 为 0 时跳过该方向。警示门槛为占比 ≥10.0%；消息里的平均“几路”另算 wavefronts_dir / requests_dir。该规则把相关字段请求为 optional，回退为 0；无提示无法证明原 action 有值或有零冲突。带 L1TEX 父权重时 rule 给出的估计收益还要乘其 utilization / 100。字段、阈值与权重属于不同量。
- 旧 matmul_kernel4 摘要恰好留了汇总对，489064 / 642651442 × 100 = **0.0761009729438995%**。这个百分比的分母是全部同口径 shared wavefronts。无法从两数分开得到 load%、store% 或 LDSM 的请求数。旧 layernorm 的 7.2% 只有显示值。若有一份**构造**示例，读冲突 10、全部读 wavefront 40，写冲突 2、全部写 wavefront 60，且明确只有这两个方向，则方向比分别 25%、3.333…%，合计 (10+2)/(40+60) = 12%；简单平均得到 14.166…%，其分母不对。规则只在有相应实际请求时才进入占比比较。

规则源定位为两版 `sections/SharedMemoryConflicts.py:28–35, 56–66, 76–105`。内联例子和历史原数均可在单仓重算。[原规则与哈希登记](gap07_a_sources.tsv) · [算式](gap07_a_recompute.py)

## Tensor active、elapsed 与 TC

`sm__pipe_tensor_cycles_active.avg` 数 tensor pipe 活动周期，.avg 表示跨 SM 实例平均。`sm__cycles_active.avg` 数有至少一个 warp 在途的 SM 周期，`sm__cycles_elapsed.avg` 数 SM 经过的周期。`pct_of_peak_sustained_active` 用单元活跃期间能达到的持续峰值作分母，`pct_of_peak_sustained_elapsed` 用单元全部经过周期对应的持续峰值作分母。都作用在同一个 tensor-pipe 计数的平均 roll-up。适合用 **该指标本身**的 `.avg.peak_sustained_active` 或 `.avg.peak_sustained_elapsed` 与 `.avg` 在同 action 对照，避免对各实例独立百分数再简单平均。[GB110 查询实得字段](gap07_a_metrics.tsv) · [官方指标后缀](https://archive.docs.nvidia.com/nsight-compute/2026.1/ProfilingGuide/index.html#metrics-entities)

若一个自设例子同一计数平均 240，active 峰值基数 400、elapsed 峰值基数 600（都用等价周期数），结果分别为 60% 与 40%。同一 SM 指标可以有两个百分比。旧 GPU2 默认 / deep + SASS 给经典 FP16 warp MMA 的 tensor active 93.78% / 93.74%，两次运行配置不同；它们不是同次运行的一对 active / elapsed。该旧系列缺两个原始峰值分母，无法反算 elapsed、绝对活跃周期或同窗 FLOP/s。[计算示例](gap07_a_recompute.py) · [历史口径](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1/E40019-workload-preconditions-and-profiler-windows.md)

两版 `ComputeWorkloadAnalysis.section` 在 elapsed 和 active 图中分别设 **Tensor (All)** 为 `sm__pipe_tensor_cycles_active`、**TC** 为 `sm__pipe_tc_cycles_active`。TC 的图表过滤条件明确包括 CC_103；替 Tensor (All) 选 `_v2` 的条件是 CC_89。两个系列的 GB110 metric query 都列出这两条 pipe、IMMA 子管线及其 active/elapsed 后缀。HighPipeUtilization 的 Python 候选项对 TC 有独立过滤：两版规则均写 100…100 与 110…110，未包含 103；而 .section 两图显式有 CC_103。这具体说明 GUI 图表、芯片词典和自动瓶颈点评各有准入条件。Update 1 release notes 确有 High Pipe Utilization 与 Roofline 规则修正，两版该 Python 文件哈希不同；核对差异没有改动所述 100/110 的 TC 筛选。不能按一次规则未点评就宣布 B300 无该管线。也不能把 Tensor (All) 的百分数直接当作 TCGEN05 MMA 指令利用率。[版本修正说明](https://archive.docs.nvidia.com/nsight-compute/2026.1/ReleaseNotes/index.html#updates-in-2026-1-1) · [文件、行号、哈希](gap07_a_sources.tsv)

## 如何留下一次可配对的 action

离线字典可用 `ncu --query-metrics-mode suffix --chips gb110 --metrics sm__pipe_tensor_cycles_active,l1tex__data_bank_conflicts_pipe_lsu_mem_shared --csv` 选择基名。查询只枚举名称；旧报告字段缺失、工具 FAQ 中的 n/a、实测为零和分母为零要分别记录。FAQ 建议检查缺失后缀、错别字、目标架构。没有原报告时也无法知道某字段究竟未请求还是收集失败。[CLI Metric Selection](https://archive.docs.nvidia.com/nsight-compute/2026.1/NsightComputeCli/index.html) · [FAQ](https://archive.docs.nvidia.com/nsight-compute/2026.1/ProfilingGuide/index.html#faq)

下面是给有 B300 的读者的一次采集模板。本轮执行了两个版本的字典查询，没有运行此模板。将程序名、输入和匹配 kernel 的跳过数换成实际值；使用同一份完整报告的 session 与 raw 页对应。

```bash
conf=l1tex__data_bank_conflicts_pipe_lsu_mem_shared
wave=l1tex__data_pipe_lsu_wavefronts_mem_shared
tensor=sm__pipe_tensor_cycles_active
metrics="$conf.sum,$wave.sum,${conf}_op_ld.sum,${wave}_op_ld.sum,${conf}_op_st.sum,${wave}_op_st.sum"
metrics="$metrics,$tensor.avg,$tensor.avg.peak_sustained_active,$tensor.avg.peak_sustained_elapsed"
metrics="$metrics,$tensor.avg.pct_of_peak_sustained_active,$tensor.avg.pct_of_peak_sustained_elapsed"
ncu --version
ncu --devices 0 --kernel-name matmul_kernel4 --launch-skip 0 --launch-count 1 \
    --replay-mode kernel --cache-control all --clock-control boost \
    --metrics "$metrics" --export b300-one ./application
ncu --import b300-one.ncu-rep --page session
ncu --import b300-one.ncu-rep --page raw --csv --print-units base
```

为每个 range/action 配对保存输入与 kernel、设备/UUID、grid/block、时钟、replay/cache 控制、实际 pass 数及原计数。该版默认 `--clock-control boost`，若驱动/设备不支持则尽可能退到 base；默认 `--cache-control all`，kernel replay 根据所选指标可能多 pass。不同 pass 的数据在短、不稳定 kernel 上可能出现不合常理的比率，单次 action 也不给重复样本分散度。以上默认值与公开 CLI 的构建号不能补为历史 ATH 使用者的实参。其 2026.1 记录的补丁、设备 UUID、逐 action 原表、replay/clock/cache、样本和分散度继续留空；其它 2026.1.1.0 的 500 条记录不决定它们。[CLI 参数](https://archive.docs.nvidia.com/nsight-compute/2026.1/NsightComputeCli/index.html) · [多 pass 与数值精度](https://archive.docs.nvidia.com/nsight-compute/2026.1/ProfilingGuide/index.html#range-and-precision)
