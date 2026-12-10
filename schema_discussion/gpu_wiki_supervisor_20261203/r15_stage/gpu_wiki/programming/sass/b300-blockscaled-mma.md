# SASS · 找到属于这个函数或这次 launch 的指令

<a id="same-cubin"></a>

## 从例 89 的 PTX 找同一函数的相对偏移

完成例 89 的 `103a` 构建后，先用 `sha256sum 103a.ptx 103a.cubin` 核对。该构建的 PTX 摘要为 `23f58b9dddfd83f2f3e847489bfa9eadb4cc73a0efa6524911f3ca59a33c6808`，cubin 为 `013a901c9d00e8717112707155e0b1ede2b3a9788f71b4d16c1c64e5ce71f9f9`。PTX 里的 `.entry` 与 cuobjdump 里的 `Function :` 是完整的 mangled symbol。同名配对后，单 CTA 函数中能找到八个 `UTCOMMA.BLOCK16`，首处相对函数入口 `0xc080`。双 CTA 函数中能找到八个 `UTCOMMA.2CTA.BLOCK16`，首处 `0xf380`。[从定版输入到 PTX/cubin 的命令](../ptx/b300-blockscaled-mma.md#build-target)

在同一输出目录运行这个小检查。它逐函数统计 PTX 和 SASS 的静态位置，并打印完整符号的 SHA-256 前 12 位，避免屏幕上两个很长的模板名被截断后看起来一样。

```python
import hashlib
import re
from pathlib import Path

def sites(path, header, opcode):
    groups = {}
    for line in Path(path).read_text().splitlines():
        if match := re.search(header, line):
            function = match[1]
        if match := re.search(opcode, line):
            groups.setdefault(function, []).append(match[1])
    return groups

p = sites("103a.ptx", r"\.entry\s+(\S+?)\(",
          r"tcgen05\.mma\.cta_group::([12])\.kind::mxf4nvf4\.block_scale\.block16")
s = sites("103a.sass", r"^\s*Function : (\S+)",
          r"/\*([a-fA-F0-9]+)\*/\s+(?:@!?\w+\s+)?UTCOMMA(?:\.2CTA)?\.BLOCK16\b")
assert p.keys() == s.keys() and len(p) == 2
for name, positions in p.items():
    print(hashlib.sha256(name.encode()).hexdigest()[:12], positions[0],
          len(positions), len(s[name]), hex(int(s[name][0], 16)))
```

两行的符号摘要分别为 `d8ee41e53128`（组 1）和 `bbdc42f373f6`（组 2）。这个检查把同一目标、PTX、输入模块、函数和 SASS opcode 关联起来。两个“八处”只能作为函数内的静态计数。逐行优化映射要看该构建行表，动态发射次数及用时要看相应的采集窗口。[微测的 MMA issue 窗](../../microbench/nvidia/B300/instructions.md#mma-issue)

## 源操作、编译目标与静态编码如何对应


| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
| <a id="impl-0f3119a32579"></a>PTX 的 redux.sync.* 同时涵盖会降成 REDUX 与 CREDUX 的形式；看操作类型和实际目标。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L137](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L137) |
| <a id="impl-f2cd8e053a51"></a>SM90 的整数 AND/OR/XOR/SUM/MIN/MAX 对应 REDUX 类。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L140](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L140) |
| <a id="impl-30ced10dcae0"></a>作者将 SM100+ 的 min/max 集合式归约与 CREDUX 对应；浮点形态另受架构目标约束。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L141](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L141) |
| <a id="impl-6986aa9b4789"></a>同一个 --cred 在 H100/SM90 降为 REDUX.MAX.S32。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L156](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L156) |
| <a id="impl-f089abef498a"></a>SM100+ 的整数 max/min 可降成 CREDUX；浮点对应指令依赖 family/specific 目标。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L157](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L157) |
| <a id="impl-1faecf59d2b0"></a>B300 的通用 -arch=native 可选成 sm_103，该目标被 ptxas 拒浮点 CREDUX。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L160](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L160) |
| <a id="impl-99b4e5c82553"></a>该构建的准确失败条件是 .target sm_103 上的 redux.f32。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L163](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L163) |
| <a id="impl-ed0d23c8942e"></a>本记录识别 CREDUX.MAX.F32，保存 MAX 操作与 F32 类型。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L178](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L178) |
| <a id="impl-822000ae6a92"></a>本例的绝对值最大归约拼作 CREDUX.MAXABS.F32。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L179](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L179) |
| <a id="impl-33c5ea6fae60"></a>本例的最小值归约拼作 CREDUX.MIN.F32。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L180](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L180) |
| <a id="impl-5b55aa52e264"></a>本例的绝对值最小归约拼作 CREDUX.MINABS.F32。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L181](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L181) |
| <a id="impl-abf4abd0a1d3"></a>CUDA 的浮点 CREDUX 样例所标目标为 B300/SM103a。 | 作者对该实现的说明 | [gpu_pipe_microbench_notes.md L194](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L194) |

<a id="report-source"></a>

## 已有报告时，用绝对 PC 回作者源码

Antonio Moral 发布的 `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep` 内只有一个 action，函数为 `ldgsts_benchmark_kernel`。采集版 CUDA 源的 `memory_paths/ldgsts.cu:20` 发出 16 B 的 `cp.async.cg.shared.global`。在这个 action 的绝对 PC `0x100055df970`，NCU 同时返回该源行、这条 PTX 和 SASS `LDGSTS.E.BYPASS.128`。使用报告随附的映射时，只需把三个接口传给同一个 action 和 PC。下面在 Nsight Compute 2025.4.1 的 Linux 安装上可离线执行。[采集提交的作者源行](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/memory_paths/ldgsts.cu#L16-L22) · [取得原报告](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#one-launch) · [NCU Python 报告接口](https://archive.docs.nvidia.com/nsight-compute/2025.4/PythonReportInterface/index.html#ncu_report.IAction.ptx_by_pc)

```bash
copy_rep="$study/campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep"
PYTHONPATH=/opt/nvidia/nsight-compute/2025.4.1/extras/python python3 - "$copy_rep" <<'PY'
import sys
import ncu_report

report = ncu_report.load_report(sys.argv[1])
action = report.range_by_idx(0).action_by_idx(0)
assert action.name() == "ldgsts_benchmark_kernel"
pc = 0x100055df970
source = action.source_info(pc)
print(source.file_name(), source.line(), action.ptx_by_pc(pc), action.sass_by_pc(pc))
for metric in ("dram__bytes_read.sum", "dram__bytes_write.sum", "gpu__time_duration.sum"):
    print(metric, action[metric].has_correlation_ids())
PY
```

这里有 12 个静态 LDGSTS 位置；三个整核指标的 `has_correlation_ids()` 均为 `False`。该报告能识别实际模块里的拷贝路径，不能把某一份 DRAM 字节或等待时间分给上述 PC。若真要找等待热点，需要同一模块可定位的 PC 采样以及对应样本的计数语义。[这些字节属于哪一次 launch](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window)

[按编程问题回目录](../../README.md#by-problem)

**静态地址只在自己那份报告中成立。** 把同一 SASS、PTX 拼写、调试源位置且同证据强度的组放在一行。最后一列给一份可重导的报告和该份首个选中 PC；其余报告的独立地址仍按各自 SHA 查询。

| SASS | 同报告 PTX | 源级位置 | 同类报告的静态分布 | 一个复查入口 |
|---|---|---|---|---|
| <a id="link-29d5782f3c69"></a>`LDGSTS.E.BYPASS.128` | `cp.async.cg.shared.global` | `memory_paths/ldgsts.cu` 第 20 行 | 12 处 × 9 份 | [00_ldgsts_s2_bif16](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#campaign-1-ncu-00-ldgsts-s2-bif16) @ `0x100055df970` |
| <a id="link-1eebdeb334ea"></a>`UTCHMMA` | `tcgen05.mma.cta_group::1.kind::f16` | `umma_throughput/umma_1sm.cu` 第 67 行 | 1 处 × 3 份 | [00_umma_1sm_n256_d256](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#campaign-1-ncu-00-umma-1sm-n256-d256) @ `0x100055ddc00` |
| <a id="link-cf11f10dd231"></a>`UTCHMMA` | `tcgen05.mma.cta_group::1.kind::f16` | `umma_throughput/umma_1sm.cu` 第 70 行 | 255 处 × 3 份 | [00_umma_1sm_n256_d256](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#campaign-1-ncu-00-umma-1sm-n256-d256) @ `0x100055ddc60` |
| <a id="link-f8a6b39371d3"></a>`UTCBAR` | `tcgen05.commit.cta_group::1.mbarrier::arrive::one.b64` | `umma_throughput/umma_1sm.cu` 第 71 行 | 1 处 × 3 份 | [00_umma_1sm_n256_d256](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#campaign-1-ncu-00-umma-1sm-n256-d256) @ `0x100055e3c70` |
| <a id="link-32535cbb6b6f"></a>`UTMALDG.2D` | `cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes` | `cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行 | 1 处 × 10 份 | [01_tma_s2_bif16](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#campaign-1-ncu-01-tma-s2-bif16) @ `0x100055dfe00` |
| <a id="link-84fec0077788"></a>`UTCHMMA.2CTA` | `tcgen05.mma.cta_group::2.kind::f16` | `umma_throughput/umma_2sm.cu` 第 79 行 | 1 处 × 3 份 | [01_umma_2sm_n256_d256](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#campaign-1-ncu-01-umma-2sm-n256-d256) @ `0x100055dd7f0` |
| <a id="link-4be1e5d74f11"></a>`UTCHMMA.2CTA` | `tcgen05.mma.cta_group::2.kind::f16` | `umma_throughput/umma_2sm.cu` 第 82 行 | 255 处 × 3 份 | [01_umma_2sm_n256_d256](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#campaign-1-ncu-01-umma-2sm-n256-d256) @ `0x100055dd850` |
| <a id="link-9eef7181e9a3"></a>`UTCBAR.2CTA.MULTICAST` | `tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64` | `umma_throughput/umma_2sm.cu` 第 83 行 | 1 处 × 3 份 | [01_umma_2sm_n256_d256](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#campaign-1-ncu-01-umma-2sm-n256-d256) @ `0x100055e3830` |
| <a id="link-b14b504c786f"></a>`UTMALDG.3D.2CTA` | `未返回` | 此报告未恢复源行 | 2 处 × 8 份, 4 处 × 1 份 | [00_4096x4096x4096_persistent_2cta](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) @ `0x10012b43e40` |
| <a id="link-bfd84f518587"></a>`UTCHMMA.2CTA` | `未返回` | 此报告未恢复源行 | 8 处 × 2 份, 12 处 × 6 份, 16 处 × 1 份 | [00_4096x4096x4096_persistent_2cta](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) @ `0x10012b44b20` |
| <a id="link-a3b2e79a8515"></a>`UTCBAR.2CTA.MULTICAST` | `未返回` | 此报告未恢复源行 | 3 处 × 3 份, 4 处 × 6 份 | [00_4096x4096x4096_persistent_2cta](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) @ `0x10012b44ba0` |
| <a id="link-b2360299cff3"></a>`UTMALDG.3D.MULTICAST.2CTA` | `未返回` | 此报告未恢复源行 | 2 处 × 2 份 | [02_4096x4096x4096_heuristic_first_supported](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) @ `0x10012b47450` |

<a id="report-limits"></a>

## 没有 lineinfo 时最多知道什么

九份 BF16 原件各有一个 launch，完整 mangled symbol 文本分成五种，频数 3、3、1、1、1。对所选 161 个地址，SASS 可读，PTX/源行未取到。其他 25 份所选地址有 PTX，其中 15 份可回作者原 .cu，10 份指发行依赖头。跨报告的同名或同偏移只能帮助检索。

九份 BF16 各以自己的报告和函数核静态位置，五种符号文本。[IAction 能解出一条指令就有动态样本吗](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#hotspots)

<a id="opcode-model"></a>

## 操作类、回退周期与实测如何区分

CUDA Binary Utilities 13.1.1 表 8 的章节指定 CC10.0/12.0。要写 10.3 的确切后缀，应读同目标反汇编。ATH 的 opclass、operand-form、代码回退周期和布尔配置给软件解释，例如某类指令回退值为 4；实际依赖时延要回有单位、变体与测法的原探针。

[采集版 .cu 第20行](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/memory_paths/ldgsts.cu#L20)

[返回 GPU Wiki 目录](../../README.md#by-problem)

| 版本化原条目 | 操作、适用条件和证明范围 |
|---|---|
|

### 哪些变换只重排现有元素


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 模型将哪些链归到同一种停顿


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 从整核机制追到哪些指令族


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 某个算子动作应优先查什么指令


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 同一动作可能由哪些实际机制实现


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### SASS 名在模型中如何归类

按这些类别筛选同类 PC。若要比较实测延迟，另核同一指令变体与依赖链。


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 模型怎样标记寄存器目的

这是软件模型的标记。实际读写寄存器须回同一函数的操作数和数据依赖。

原授权软件模型按下列关系组织问题；分类或候选并不自动构成某次运行使用它的证据。

| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### block-scale 工况的占用与发射

只在原 shape/供数条件判断 SF 的 TMEM 列占用及 cyc/MMA；它们不能按字节、每线程寄存器或整卡吞吐解释。

| 对象 | 按本模型原字段解释 |
|---|---|
|

### 能力布尔值能回答到什么层次

这是固定模型的布尔标记。若要决定某条代码可用，还要核具体 PTX 修饰、目标 guard 和真实编译。

| 对象 | 按本模型原字段解释 |
|---|---|
|

### 描述符与公式模型的输入

描述符骨架与派生入口用来选择原模型，不作为有单位的观测。

| 对象 | 按本模型原字段解释 |
|---|---|
|

### 同一份代码的格式、scale 与吞吐口径

这是代码表的静态参数。同一 precision 的 payload 位宽、scale 格式、scale 覆盖范围和 peak 模型分别读；没有记录的数值保持缺项。

| 对象 | 按本模型原字段解释 |
|---|---|
|

### 只计算裸 payload 的字节

元素数乘此值给紧凑 payload，scale、alignment/padding、缓存与物理传输是额外开销。

| 对象 | 按本模型原字段解释 |
|---|---|
|

### 无更具体模型时采用的指令类延迟

软件默认值按自己的 opclass 取 cycle，不能代替同一目标上的实测依赖链；内存类尤应区分访问层级、命中及并发。

| 对象 | 按本模型原字段解释 |
|---|---|
|

### scale 和 payload 分别占什么空间

按原作者的 block shape 与 scale 元数据读。每 tile 几个 scale block 和每 block 的字节分开，不能把原 GB200 工况填到 B300。

| 对象 | 按本模型原字段解释 |
|---|---|
|

### tcgen05 的吞吐候选必须匹配乘数和供数路径

本组是单独的原字段族。若原 unit 为空，只按派生过程核单位；FP4 dense 的 4582 与带 scale 的 9164 是不同候选。实际可达到的值还取决于 SS/TS 供给及真实时钟。

| 对象 | 按本模型原字段解释 |
|---|---|
| <a id="ath-1876bd56021bd9"></a><a id="quantity-candidate-bf16-to-fp32"></a>`bf16_to_fp32` | `2291` TFLOPS |
| <a id="ath-010150c528b79b"></a><a id="quantity-candidate-fp16-to-fp32"></a>`fp16_to_fp32` | `2291` |
| <a id="ath-cb04363cd23a98"></a><a id="quantity-candidate-fp4-e2m1-dense"></a>`fp4_e2m1_dense` | `4582` |
| <a id="ath-9858d41ea17ad9"></a><a id="quantity-candidate-fp4-nvfp4-mxf4-blockscale"></a>`fp4_nvfp4_mxf4_blockscale` | `9164` |
| <a id="ath-f2fc5c99e3c981"></a><a id="quantity-candidate-fp64-via-dmma"></a>`fp64_via_dmma` | `1.1` |
| <a id="ath-85533462f1db1c"></a><a id="quantity-candidate-fp6-e2m3"></a>`fp6_e2m3` | `3945` |
| <a id="ath-1ea4f918bc6715"></a><a id="quantity-candidate-fp8-e4m3-to-fp32"></a>`fp8_e4m3_to_fp32` | `4581` |
| <a id="ath-86a8d424550cd8"></a><a id="quantity-candidate-int8-to-int32"></a>`int8_to_int32` | `原条目没有标量结果` |
| <a id="ath-501aa095c69260"></a><a id="quantity-candidate-tf32-to-fp32"></a>`tf32_to_fp32` | `1146` |

<a id="ath-d71afcf2ca6c0b"></a><a id="ath-99a939221ce65f"></a><a id="ath-895c122e515f0a"></a><a id="quantity-overhead-fp8-e4m3"></a>`fp8_e4m3` | block_shape `128x128`；sf_per_block_bytes `1`；typical_overhead_pct `0.78` |
| <a id="ath-aa99aa52347c88"></a><a id="quantity-overhead-note"></a>`note` | 出处 `Pedersen 2026` |
| <a id="ath-324f20dfe1a0ba"></a><a id="ath-4d2d951757f571"></a><a id="ath-69870a87c5803a"></a><a id="quantity-overhead-nvfp4"></a>`nvfp4` | block_shape `128x64`；sf_per_block_bytes `512`；typical_sf_blocks_per_tile `12` |

<a id="ath-3181351a11fb29"></a><a id="quantity-fallback-control"></a>`control` | `4.0` |
| <a id="ath-dd6a52339c003c"></a><a id="quantity-fallback-fp"></a>`fp` | `8.0` |
| <a id="ath-2c149d2082750a"></a><a id="quantity-fallback-int"></a>`int` | `6.0` |
| <a id="ath-3792f0afcd63e3"></a><a id="quantity-fallback-mem-global"></a>`mem_global` | `400.0` |
| <a id="ath-5150eac2e61412"></a><a id="quantity-fallback-mem-shared"></a>`mem_shared` | `30.0` |
| <a id="ath-27b47ef95429a1"></a><a id="quantity-fallback-mem-tmem"></a>`mem_tmem` | `80.0` |
| <a id="ath-e97a6cc65c7aba"></a><a id="quantity-fallback-misc"></a>`misc` | `6.0` |
| <a id="ath-8d4e1c68db5c17"></a><a id="quantity-fallback-mufu"></a>`mufu` | `40.0` |
| <a id="ath-31fe1f378f6025"></a><a id="quantity-fallback-sync"></a>`sync` | `50.0` |
| <a id="ath-154c6d4854a0b1"></a><a id="quantity-fallback-tensor"></a>`tensor` | `512.0` |

<a id="ath-a7c3e375ad41f5"></a><a id="quantity-bytes-bf16"></a>`bf16` | `2.0` B/elem |
| <a id="ath-b4fdb01491204e"></a><a id="quantity-bytes-fp16"></a>`fp16` | `2.0` B/elem |
| <a id="ath-54e01dee40ad5c"></a><a id="quantity-bytes-nvfp4"></a>`nvfp4` | `0.5` B/elem |
| <a id="ath-49c35c9f8ac52c"></a><a id="quantity-bytes-tf32"></a>`tf32` | `4.0` B/elem |

<a id="ath-8db4a2a8b11705"></a><a id="ath-ff79ef53716f9e"></a><a id="quantity-precision-bf16"></a>`bf16` | tflops `2290.0` TFLOPS；value_bits `16` bit |
| <a id="ath-dea36691b70cbe"></a><a id="ath-17862ab1203101"></a><a id="quantity-precision-fp16"></a>`fp16` | tflops `2290.0` TFLOPS；value_bits `16` bit |
| <a id="ath-7439adabca254c"></a><a id="ath-2177fe08036ef8"></a><a id="quantity-precision-fp32"></a>`fp32` | tflops `原条目没有标量结果` TFLOPS；value_bits `32` bit |
| <a id="ath-97a00d6987ea64"></a><a id="ath-d4965524f103dc"></a><a id="quantity-precision-fp6"></a>`fp6` | tflops `4581.0` TFLOPS；value_bits `6` bit |
| <a id="ath-bcba01ad6758c4"></a><a id="ath-23906966c9a391"></a><a id="quantity-precision-fp8"></a>`fp8` | tflops `4581.0` TFLOPS；value_bits `8` bit |
| <a id="ath-ea53b7da8a5794"></a><a id="ath-b2752c30f1d9ed"></a><a id="quantity-precision-fp8-e4m3"></a>`fp8_e4m3` | tflops `4581.0` TFLOPS；value_bits `8` bit |
| <a id="ath-a9471b08c699b7"></a><a id="ath-207a6274b9ce65"></a><a id="quantity-precision-fp8-e5m2"></a>`fp8_e5m2` | tflops `4581.0` TFLOPS；value_bits `8` bit |
| <a id="ath-e8e8647b492e64"></a><a id="ath-5fc950e837f303"></a><a id="quantity-precision-int8"></a>`int8` | scale `32-bit f32 / tensor`；value_bits `8` bit |
| <a id="ath-fe23b8cfd67b40"></a><a id="ath-800d184a3a94e2"></a><a id="ath-555b9294ff36c2"></a><a id="quantity-precision-mxfp4"></a>`mxfp4` | scale `8-bit e8m0 / 32 个元素`；tflops `9164.0` TFLOPS；value_bits `4` bit |
| <a id="ath-66b5b2b03ee3bf"></a><a id="ath-ef3e5a26769ebe"></a><a id="ath-69f5a4284c82b2"></a><a id="quantity-precision-nvfp4"></a>`nvfp4` | scale `8-bit fp8_e4m3 / 16 个元素；32-bit f32 / tensor`；tflops `9164.0` TFLOPS；value_bits `4` bit |
| <a id="ath-fa40a152d9668d"></a><a id="ath-11ea8043de5d42"></a><a id="quantity-precision-tf32"></a>`tf32` | tflops `1146.0` TFLOPS；value_bits `32` bit |

<a id="ath-d9a55cbcf2d49d"></a><a id="quantity-inputs-operand-skeleton"></a>`operand_skeleton` | `[d-tmem], A, b-desc, idesc, <mask/scale>, enable-input-d` |
| <a id="ath-a3c063c43b9a83"></a><a id="quantity-inputs-peak-tflops-per-precision"></a>`peak_tflops_per_precision` | `原条目没有标量结果` |

<a id="ath-c5bfc41a1aa9a1"></a><a id="quantity-capability-block-scaled-mma"></a>`block_scaled_mma` | `True` |
| <a id="ath-6ffb06f456448a"></a><a id="quantity-capability-cluster-cga"></a>`cluster_cga` | `True` |
| <a id="ath-4d51ae57d2616c"></a><a id="quantity-capability-cluster-launch-control"></a>`cluster_launch_control` | `True` |
| <a id="ath-f8f37b1b2312b4"></a><a id="quantity-capability-cta-group-2"></a>`cta_group_2` | `True` |
| <a id="ath-5716952a7cf2dc"></a><a id="quantity-capability-decompression-engine"></a>`decompression_engine` | `True` |
| <a id="ath-4d07f915bc3c3f"></a><a id="quantity-capability-dsmem"></a>`dsmem` | `True` |
| <a id="ath-da9b3e9b9b8927"></a><a id="quantity-capability-mma-sync-legacy"></a>`mma_sync_legacy` | `True` |
| <a id="ath-ba8940dd174d08"></a><a id="quantity-capability-setmaxnreg"></a>`setmaxnreg` | `True` |
| <a id="ath-819ccb7f5cdb26"></a><a id="quantity-capability-sparse-mma-2of4"></a>`sparse_mma_2of4` | `True` |
| <a id="ath-ac3c7f8b016f87"></a><a id="quantity-capability-tcgen05-mma"></a>`tcgen05_mma` | `True` |
| <a id="ath-e2a07acd3a3056"></a><a id="quantity-capability-tma-engine"></a>`tma_engine` | `True` |
| <a id="ath-36acab525c29fe"></a><a id="quantity-capability-wgmma-legacy"></a>`wgmma_legacy` | `False` |

<a id="ath-304d669842b9f3"></a><a id="quantity-block-sf-read-contends-with-accumulator-read"></a>`sf_read_contends_with_accumulator_read` | `False` |
| <a id="ath-fd6651bf2aef5b"></a><a id="quantity-block-sf-tmem-footprint-cols"></a>`sf_tmem_footprint_cols` | `4` col |
| <a id="ath-82211a03a76a7d"></a><a id="quantity-block-throughput-at-m128n128k64"></a>`throughput_at_M128N128K64` | `64.0` cyc_per_mma |

<a id="ath-01b257a120c38e"></a><a id="author-01b257a12"></a> **模型里有延迟字段能证明它实际参与计算吗。** 该作者文件自标设计稿。它提出从问题到字段的输入协议并讨论旧吞吐模型、fill/drain 与缺失依赖；其中的示范参数是拟议方法。读取模型时先追到实际消费字段的计算分支。仅因为有 latency 常量、findings 数量或检索命中，不能把模型值当成指令实测延迟。若要判串行依赖，应与原链式微测的计时窗及指令形态相连。 原权限键 `get p:docs/ingest_schema.md`。[相应实现或实测条件](b300-blockscaled-mma.md#opcode-model)

<a id="ath-74433ec49f765a"></a><a id="author-74433ec49"></a> **资源、编译和通信的计量对象。** 本条作者笔记列 CC10.x 每 SM 上限 64 warp、64K 个 32 位寄存器、32 CTA，以及每线程最多 255 个寄存器。实际可驻留数量还要按分配粒度和函数请求计算。默认 48 KiB 与 opt-in 共享容量分开；非可移植 cluster 规模由函数属性及板上运行环境另行允许。启用通信的 memory synchronization domain 时，标记域会改变 fence 的排空范围，跨域同步需选择足够的 scope。通用、family 和精确架构 target 按指令逐式匹配，部分 tcgen05 形式在 103f 的在版 ptxas 有静态对象，因此旧答复所称“所有形式一律需要 a”不能推广。 原权限键 `get p:data/idioms/reference_notes.md`。[相应实现或实测条件](../cuda-cpp/target-selection.md#target-evidence)

<a id="ath-36251bf9712edf"></a><a id="author-36251bf97"></a> **给不同算术阶段选哪些拟合量。** 每个阶段先选测量对象、单位与时钟。此 B300 成本页的实验记录把核心/访存负载约 2.028 GHz、张量负载约 1.902 GHz 分开。已有端到端 TFLOP/s 使用 wall time，不能再乘一次降频比例。访问步长从 1 改 32 的那组 global load，有效速率约从 2334 变 206 GB/s；原子争用曲线的 C=1 与全部线程同址约为 912 与 1.48 G 次/s。两条曲线的分母和瓶颈不同。在真实报告先把同一窗的有效字节、物理字节、请求数分开，再决定拟合哪条曲线。 原权限键 `get p:data/arch/cost_functions.md`。[相应实现或实测条件](../cuda-cpp/kernel-optimization.md#memory)

<a id="ath-bafa48ed6268fb"></a><a id="author-bafa48ed6"></a> GPU5 独占，发射槽由小 R 斜率、管线占用由大 R 饱和斜率估计。 此 schema 规定拟合方法，延迟与饱和吞吐是不同量。

<a id="ath-6de52a5b706ed0"></a><a id="ath-681144fba9878d"></a><a id="ath-fe943108c6de40"></a><a id="ath-9f808dd9f9c3ce"></a><a id="ath-f3cb917e24650f"></a><a id="ath-ad8b1e6a9be6da"></a><a id="ath-1e36b9918e62d5"></a><a id="ath-d1ef207a23e67b"></a><a id="ath-d850f30cf70620"></a><a id="ath-382a3667e3d65d"></a><a id="ath-05ae1575cdc987"></a><a id="ath-19ea140a5eaccc"></a><a id="ath-0fc6d1ba3cf455"></a><a id="ath-04bdea6efcd8ca"></a><a id="ath-5793475094ceab"></a><a id="ath-0bc276a24d7391"></a><a id="ath-eaeb2bc1104613"></a><a id="ath-7d6ee27949eeeb"></a><a id="ath-554dfeadba459f"></a><a id="ath-fa939879bba2e4"></a><a id="ath-88dfa651dc36a6"></a><a id="ath-e7584af2d33b75"></a><a id="ath-a95b7e4a446c8b"></a><a id="ath-c552ddef22c19a"></a><a id="ath-d09913c9f79c05"></a><a id="ath-13ce7457e99808"></a><a id="ath-60b30a38b66e98"></a><a id="ath-98a19162797310"></a><a id="ath-1dc47ea57a6de5"></a><a id="ath-0cf668256f7856"></a><a id="ath-e0dbe3d116c5d6"></a><a id="ath-f0e4f4ec8bb413"></a><a id="ath-d14c9d1ad6e062"></a><a id="ath-c346535cfc5d1f"></a><a id="ath-cf161470dedf05"></a><a id="ath-7edada27a3a625"></a><a id="ath-b2503230de6c6d"></a><a id="ath-aa678d57131c2c"></a><a id="model-instr-operand-form-0596dcff"></a>`ARRIVE`、`ATOMS.CAS`、`BAR`、`BMMA`、`BRA`、`BREAK`、`BRX`、`BSSY`、`BSYNC`、`CALL`、`CCTL`、`DEPBAR`、`ERRBAR`、`EXIT`、`HMMA`、`IMMA`、`JMP`、`JMX`、`KILL`、`LDGSTS`、`MEMBAR`、`NOP`、`OMMA`、`RED`、`RET`、`STG`、`STL`、`STS`、`STSM`、`STTM`、`TCGEN`、`TMA`、`TMAPF`、`UBLKCP`、`UTCOMMA`、`UTMALDG`、`WARPSYNC`、`YIELD` | `no_reg_dst` |
| <a id="ath-d68c04e56ee63d"></a><a id="ath-0773701fe11c1b"></a><a id="ath-8cf12236a5f7af"></a><a id="ath-6e9ad68615e3f7"></a><a id="model-instr-operand-form-53492734"></a>`PT`、`RZ`、`UPT`、`URZ` | `always_zero_reg` |

<a id="ath-78178f3fef47c6"></a><a id="ath-a3656df33aef48"></a><a id="ath-069c4f83e26b3c"></a><a id="ath-35f3834b13d513"></a><a id="ath-95ade20c1aeb8e"></a><a id="ath-e2f99d80dfd555"></a><a id="ath-41398c2cee7713"></a><a id="ath-c55de420f53645"></a><a id="ath-898a8132435d92"></a><a id="ath-db49c56ebf6247"></a><a id="ath-844cdff075b29f"></a><a id="ath-1fa908ea8aa52a"></a><a id="ath-e70c522c8d9da2"></a><a id="ath-cf72ba1811fd37"></a><a id="ath-4f2235200ae9fb"></a><a id="ath-15bd106c9958ff"></a><a id="ath-2378d0ee10f1dd"></a><a id="ath-774ad247ba5090"></a><a id="model-instr-opclass-0c9d6cb5"></a>`BFE`、`BFI`、`FLO`、`IADD`、`IADD3`、`IMAD`、`IMNMX`、`IMUL`、`ISETP`、`LEA`、`LOP`、`LOP3`、`POPC`、`PRMT`、`SEL`、`SHF`、`SHL`、`SHR` | `int` |
| <a id="ath-1b977d1109bbf9"></a><a id="ath-f8997045454983"></a><a id="ath-e5f5ffbc9f89c4"></a><a id="ath-85740a17eb6ca5"></a><a id="ath-91e021f222c34e"></a><a id="ath-fb84291265a091"></a><a id="ath-0969ba13728eaf"></a><a id="ath-80ff566bc95eb4"></a><a id="ath-60882ed2fb1f1f"></a><a id="ath-7368b0de619348"></a><a id="ath-c2d5112e64a3db"></a><a id="ath-e1f65a4b428978"></a><a id="ath-b700b86a8b3a37"></a><a id="ath-323fb1ed338cf9"></a><a id="ath-a27f3604d08391"></a><a id="model-instr-opclass-19184465"></a>`CS2R`、`LDC`、`LDCU`、`LDL`、`MOV`、`P2R`、`PLOP3`、`R2P`、`R2UR`、`REDUX`、`S2R`、`S2UR`、`STL`、`UMOV`、`VOTE` | `misc` |
| <a id="ath-b68857e4638cac"></a><a id="ath-6fbb0615a1550c"></a><a id="ath-8ae359892dfbc8"></a><a id="ath-1904b819993037"></a><a id="ath-6574d26c0afae8"></a><a id="ath-751579d4ca19d3"></a><a id="ath-76cd5075917d44"></a><a id="ath-e643489328f17d"></a><a id="ath-b54dd722074031"></a><a id="ath-1acf2d9d769f0a"></a><a id="ath-23467326627ef9"></a><a id="ath-a033e6e4707618"></a><a id="ath-fd305b1a5b084e"></a><a id="ath-51cbb49234aa82"></a><a id="ath-b8d77f72152dd5"></a><a id="model-instr-opclass-8720f8a5"></a>`DADD`、`DFMA`、`DMUL`、`F2F`、`F2FP`、`F2I`、`FADD`、`FFMA`、`FMNMX`、`FMUL`、`FSETP`、`HADD2`、`HFMA2`、`HMUL2`、`I2F` | `fp` |
| <a id="ath-1d377e30d09957"></a><a id="ath-bb7b8e30464d12"></a><a id="ath-a22d72c84160dd"></a><a id="ath-3e8aa5c0f06ee4"></a><a id="ath-b21eac9cdeb685"></a><a id="ath-06d19543f2c599"></a><a id="ath-1c9baf1de5b450"></a><a id="ath-cf15c64d707c32"></a><a id="ath-7526a1ef3b373f"></a><a id="ath-011e61843f5a63"></a><a id="ath-f37100c14f6959"></a><a id="ath-c4bd198389a7cf"></a><a id="ath-f20b858a42f1ed"></a><a id="ath-260fb9be2f1615"></a><a id="model-instr-opclass-2a460e1c"></a>`BRA`、`BREAK`、`BRX`、`BSSY`、`BSYNC`、`CALL`、`CCTL`、`EXIT`、`JMP`、`JMX`、`KILL`、`NOP`、`RET`、`YIELD` | `control` |
| <a id="ath-899eecfe7ceec6"></a><a id="ath-e4d0be08fc51dc"></a><a id="ath-6be26c2e498d44"></a><a id="ath-00cc9292a9ba71"></a><a id="ath-8c8e7d88c1eb18"></a><a id="ath-6bea8bbfaf57b7"></a><a id="ath-ca9bffaa08a4ce"></a><a id="ath-9d29d05a566735"></a><a id="ath-316c083b8fb45f"></a><a id="ath-b93f454ee928f1"></a><a id="model-instr-opclass-c7b740fd"></a>`ATOMG`、`LDG`、`LDGDEPBAR`、`LDGSTS`、`RED`、`STG`、`TMA`、`TMAPF`、`UBLKCP`、`UTMALDG` | `mem_global` |
| <a id="ath-a0c28a49c8d210"></a><a id="ath-8d76533d45ae19"></a><a id="ath-154bea93e0a9ec"></a><a id="ath-3bd1f2fa1e544a"></a><a id="ath-f22cdc215ed172"></a><a id="ath-fb359f9f25360f"></a><a id="ath-31a3ec422815ab"></a><a id="model-instr-opclass-4bd08b16"></a>`ARRIVE`、`BAR`、`DEPBAR`、`ELECT`、`ERRBAR`、`MEMBAR`、`WARPSYNC` | `sync` |
| <a id="ath-418db946a4074c"></a><a id="ath-d1fd081504e007"></a><a id="ath-82b1c29e0ffdd7"></a><a id="ath-6da34df563cfd6"></a><a id="ath-a1cbe29540c666"></a><a id="ath-18b79e8bee3f01"></a><a id="ath-fa31f313d0bdd3"></a><a id="model-instr-opclass-12f8521f"></a>`BMMA`、`HMMA`、`IMMA`、`OMMA`、`TCGEN`、`UTCGEN`、`UTCOMMA` | `tensor` |
| <a id="ath-10f23ec3fd3392"></a><a id="ath-23de466d1e7a6f"></a><a id="ath-ab4f5f88cd9c6c"></a><a id="ath-f8f3be367df267"></a><a id="ath-df0e133f4799e0"></a><a id="model-instr-opclass-b0fa1a58"></a>`ATOMS`、`LDS`、`LDSM`、`STS`、`STSM` | `mem_shared` |
| <a id="ath-fe4486d1214722"></a><a id="ath-9272d7c597063e"></a><a id="model-instr-opclass-6bb5b3da"></a>`LDTM`、`STTM` | `mem_tmem` |
| <a id="ath-e8112a81a7d39d"></a><a id="model-instr-opclass-f6c876a8"></a>`MUFU` | `mufu` |

<a id="ath-11d99f89db209c"></a><a id="ath-21eeef13f9b521"></a><a id="ath-7f1d257ac92ec8"></a><a id="ath-9cd8a13737c57f"></a><a id="model-instr-kind-impl-01f00ed3"></a>`concat`、`reshape`、`slice`、`transpose` | ldmatrix/stmatrix/movmatrix (寄存器转置)（layout）；smem swizzle 布局（layout）；TMA swizzle（layout）；tcgen05.shift (TMEM 行移)（layout）；(view, 常为免费)（layout） |
| <a id="ath-6fcba1be302773"></a><a id="model-instr-kind-impl-75e4843b"></a>`broadcast` | DSMEM multicast (cluster)（memory）；TMA multicast（memory）；向量化复制 ld（memory） |
| <a id="ath-14c0e9303cf72d"></a><a id="model-instr-kind-impl-85768cc7"></a>`gather` | cp.async.bulk.tensor.tile::gather4（memory）；ld.global.v4 (索引向量化)（memory）；cp.async.ca/.cg (LDGSTS)（memory） |
| <a id="ath-62e6451a50f69a"></a><a id="model-instr-kind-impl-b02d3415"></a>`matmul` | tcgen05.mma (kind by dtype; cta_group 1/2; block_scale)（compute）；mma.sync + ldmatrix (warp级)（compute）；跨代 MMA 选择（compute） |
| <a id="ath-34a432185a9981"></a><a id="model-instr-kind-impl-d5ed06b3"></a>`reduce` | redux.sync / shfl.sync 树 (sum)（compute）；red/atom.sum (跨CTA)（compute）；bar.red / 命名 barrier 块级规约（compute） |
| <a id="ath-1e60296050c2cd"></a><a id="model-instr-kind-impl-ed7a50c0"></a>`scan` | shfl 前缀扫描 / 顺序递推（compute） |
| <a id="ath-cd65351d0a0f09"></a><a id="model-instr-kind-impl-6cf6f2c9"></a>`scatter` | cp.reduce.async.bulk（memory）；red.global.add (scatter-add)（compute） |
| <a id="ath-83426b049cb76f"></a><a id="model-instr-kind-impl-9c9d2d7c"></a>`select` | lop3/prmt 掩码（compute）；selp/slct 谓词选择（compute） |
| <a id="ath-414a49141225c8"></a><a id="model-instr-kind-impl-57fcf6b8"></a>`topk` | shfl/vote/match.sync 选择（compute） |

<a id="ath-45efb3eb9173d1"></a><a id="ath-d1e91045ba8610"></a><a id="ath-21706e55888923"></a><a id="model-instr-kind-family-6e118baa"></a>`reduce`、`scan`、`topk` | `warp_reduction` |
| <a id="ath-bda90077d08807"></a><a id="model-instr-kind-family-a97be0a5"></a>`broadcast` | `cluster_dsmem` |
| <a id="ath-9f7a761ab8c145"></a><a id="model-instr-kind-family-bab14629"></a>`gather` | `tma_gather_scatter` |
| <a id="ath-6e1cdb67d19d1e"></a><a id="model-instr-kind-family-9e6ad5c0"></a>`matmul` | `tcgen05_mma` |
| <a id="ath-a866ceb1a0731c"></a><a id="model-instr-kind-family-bb8bb096"></a>`scatter` | `atomics` |
| <a id="ath-df1e2477cf75d8"></a><a id="model-instr-kind-family-1aff24bb"></a>`select` | `dequant_bitops` |

<a id="ath-bc92fb4717b8ab"></a><a id="model-instr-kernel-level-06964980"></a>`TMEM 生命周期` | `tcgen05_alloc`、`tcgen05_dealloc`、`tcgen05_relinquish`、`tmem-lifecycle`、`tcgen05_ld`、`tcgen05_st` |
| <a id="ath-d8dbaf7800c80f"></a><a id="model-instr-kernel-level-6637f8cd"></a>`async 搬运/流水` | `cp_async_bulk_tensor`、`cp_async_legacy`、`tcgen05_cp`、`mbarrier` |
| <a id="ath-ec6e8a8384df08"></a><a id="model-instr-kernel-level-5c34be88"></a>`占用率/寄存器` | `setmaxnreg`、`special_registers` |
| <a id="ath-51a14e6563ab9b"></a><a id="model-instr-kernel-level-1d867375"></a>`同步(子集/栅栏)` | `named_barrier`、`mbarrier`、`fence`、`elect_sync`、`tcgen05_commit`、`tcgen05_wait`、`tcgen05_fence` |
| <a id="ath-9faf06706deb67"></a><a id="model-instr-kernel-level-7413e824"></a>`缓存/驻留` | `cache_control` |
| <a id="ath-e198c834753f94"></a><a id="model-instr-kernel-level-0ec0fb00"></a>`调度/负载均衡` | `persistent_sched`、`special_registers` |
| <a id="ath-261c1ae6b5d4c0"></a><a id="model-instr-kernel-level-fb594aab"></a>`跨SM协作` | `cluster_dsmem` |

<a id="ath-82fdbf3e61c29d"></a><a id="ath-c07736a3d3e2a0"></a><a id="ath-63b6deba0fc666"></a><a id="model-instr-family-chain-ef8424ee"></a>`cp_async_bulk_tensor`、`tma_gather_scatter`、`vectorized_ldst` | 串行步数 `1`；停顿归类 `long_scoreboard` |
| <a id="ath-a7b547a93b5d6b"></a><a id="model-instr-family-chain-0e8694e2"></a>`activation_math` | 关联指令 `ex2.approx.f32、fma.rn.f32`；串行步数 `1`；停顿归类 `wait` |
| <a id="ath-2be058340dd7d9"></a><a id="model-instr-family-chain-12a4ba71"></a>`atomics` | 关联指令 `atom.global.add.f32`；串行步数 `1`；停顿归类 `long_scoreboard` |
| <a id="ath-885a212fde9380"></a><a id="model-instr-family-chain-c4b3b783"></a>`cluster_dsmem` | 串行步数 `1`；停顿归类 `barrier` |
| <a id="ath-1ba16e0c0fcaff"></a><a id="model-instr-family-chain-f46765a5"></a>`cvt_quant` | 关联指令 `cvt.rn.bf16x2.f32`；串行步数 `1`；停顿归类 `short_scoreboard` |
| <a id="ath-7303ceabfac844"></a><a id="model-instr-family-chain-00a6246e"></a>`dequant_bitops` | 关联指令 `prmt.b32、lop3.b32、mul.f16x2`；串行步数 `1`；停顿归类 `short_scoreboard` |
| <a id="ath-71844f01ef2724"></a><a id="model-instr-family-chain-d30a3087"></a>`mma_sync_ldmatrix` | 关联指令 `mma.sync.m16n8k16`；串行步数 `1`；停顿归类 `wait` |
| <a id="ath-a6534e3e2dbc23"></a><a id="model-instr-family-chain-648a673c"></a>`packed_half_math` | 关联指令 `fma.rn.f16x2`；串行步数 `1`；停顿归类 `short_scoreboard` |
| <a id="ath-02275d7405560d"></a><a id="model-instr-family-chain-a4dcf263"></a>`tcgen05_cp` | 关联指令 `tcgen05.cp`；串行步数 `1`；停顿归类 `long_scoreboard` |
| <a id="ath-119f57551ceba2"></a><a id="model-instr-family-chain-179ce4e7"></a>`tcgen05_mma` | 关联指令 `tcgen05.mma.block_scale`；串行步数 `1`；停顿归类 `wait` |
| <a id="ath-480a70ea8fd214"></a><a id="model-instr-family-chain-b1985fec"></a>`warp_reduction` | 关联指令 `shfl.sync.bfly.b32`；串行步数 `5`；停顿归类 `barrier` |

<a id="ath-a79a4e51a27987"></a><a id="ath-41c18389578a06"></a><a id="ath-dba4683dc7e322"></a><a id="ath-1f9873566355d9"></a><a id="ath-ee94177873afb0"></a><a id="ath-3c31eb2ff54a4a"></a><a id="ath-03d4cd5f538436"></a><a id="ath-fc981697cfd741"></a><a id="model-instr-dtype-preserving-a09f9ab8"></a>`broadcast`、`concat`、`gather`、`reshape`、`scatter`、`select`、`slice`、`transpose` | 重排坐标时模型保留每个元素的数据格式。通过 layout 变化或搬运实现时，另核实际地址映射和事务宽度。 |

<a id="manual-fadd2"></a> [FADD2](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 打包 FP32 加 |
| <a id="manual-ffma2"></a> [FFMA2](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 打包 FP32 融合乘加 |
| <a id="manual-fmul2"></a> [FMUL2](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 打包 FP32 乘 |
| <a id="manual-hmma"></a> [HMMA](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 半精度矩阵乘加 |
| <a id="manual-imma"></a> [IMMA](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 整数矩阵乘加 |
| <a id="manual-movm"></a> [MOVM](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 矩阵寄存器移动 |
| <a id="manual-ldsm"></a> [LDSM](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | shared memory 矩阵读 |
| <a id="manual-stsm"></a> [STSM](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | shared memory 矩阵写 |
| <a id="manual-stas"></a> [STAS](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 显式同步的异步 distributed shared store |
| <a id="manual-membar"></a> [MEMBAR](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 存储屏障 |
| <a id="manual-credux"></a> [CREDUX](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 向 uniform register 归约 vector register |
| <a id="manual-ugetnextworkid"></a> [UGETNEXTWORKID](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 获取下一工作 ID |
| <a id="manual-ublkcp"></a> [UBLKCP](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | bulk data copy |
| <a id="manual-utmaldg"></a> [UTMALDG](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | global→shared tensor load |
| <a id="manual-utmastg"></a> [UTMASTG](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | shared→global tensor store |
| <a id="manual-ldtm"></a> [LDTM](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | TMEM 矩阵读至寄存器 |
| <a id="manual-sttm"></a> [STTM](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | 寄存器写 TMEM 矩阵 |
| <a id="manual-utcatomsws"></a> [UTCATOMSWS](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | TMEM 原子管理 |
| <a id="manual-utcbar"></a> [UTCBAR](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | UMMA 完成用 barrier |
| <a id="manual-utccp"></a> [UTCCP](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | TMEM 拷贝 |
| <a id="manual-utchmma"></a> [UTCHMMA](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | uniform matrix multiply and accumulate |
| <a id="manual-utcomma"></a> [UTCOMMA](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | uniform matrix multiply and accumulate |
| <a id="manual-utcqmma"></a> [UTCQMMA](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | uniform matrix multiply and accumulate |
| <a id="manual-utcshift"></a> [UTCSHIFT](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set) | TMEM 内移位 |
