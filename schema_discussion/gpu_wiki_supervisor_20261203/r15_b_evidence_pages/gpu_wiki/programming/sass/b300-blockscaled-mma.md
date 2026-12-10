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

<a id="report-limits"></a>

## 没有 lineinfo 时最多知道什么

九份 BF16 原件各有一个 launch，完整 mangled symbol 文本分成五种，频数 3、3、1、1、1。对所选 161 个地址，SASS 可读，PTX/源行未取到。其他 25 份所选地址有 PTX，其中 15 份可回作者原 .cu，10 份指发行依赖头。跨报告的同名或同偏移只能帮助检索。

九份 BF16 各以自己的报告和函数核静态位置，五种符号文本。[IAction 能解出一条指令就有动态样本吗](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#hotspots)

<a id="opcode-model"></a>

## 操作类、回退周期与实测如何区分

CUDA Binary Utilities 13.1.1 表 8 的章节指定 CC10.0/12.0。要写 10.3 的确切后缀，应读同目标反汇编。ATH 的 opclass、operand-form、代码回退周期和布尔配置给软件解释，例如某类指令回退值为 4；实际依赖时延要回有单位、变体与测法的原探针。

[采集版 .cu 第20行](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/memory_paths/ldgsts.cu#L20)

[返回 GPU Wiki 目录](../../README.md#by-problem)

**FADD2。** 打包 FP32 加 [Binary Utilities 13.1.1，表 8 行 4](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**FFMA2。** 打包 FP32 融合乘加 [Binary Utilities 13.1.1，表 8 行 9](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**FMUL2。** 打包 FP32 乘 [Binary Utilities 13.1.1，表 8 行 15](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**HMMA。** 半精度矩阵乘加 [Binary Utilities 13.1.1，表 8 行 26](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**IMMA。** 整数矩阵乘加 [Binary Utilities 13.1.1，表 8 行 50](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**MOVM。** 矩阵寄存器移动 [Binary Utilities 13.1.1，表 8 行 84](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**LDSM。** shared memory 矩阵读 [Binary Utilities 13.1.1，表 8 行 104](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**STSM。** shared memory 矩阵写 [Binary Utilities 13.1.1，表 8 行 105](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**STAS。** 显式同步的异步 distributed shared store [Binary Utilities 13.1.1，表 8 行 110](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**MEMBAR。** 存储屏障 [Binary Utilities 13.1.1，表 8 行 123](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**CREDUX。** 向 uniform register 归约 vector register [Binary Utilities 13.1.1，表 8 行 126](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UGETNEXTWORKID。** 获取下一工作 ID [Binary Utilities 13.1.1，表 8 行 178](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UBLKCP。** bulk data copy [Binary Utilities 13.1.1，表 8 行 187](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UTMALDG。** global→shared tensor load [Binary Utilities 13.1.1，表 8 行 192](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UTMASTG。** shared→global tensor store [Binary Utilities 13.1.1，表 8 行 195](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**LDTM。** TMEM 矩阵读至寄存器 [Binary Utilities 13.1.1，表 8 行 198](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**STTM。** 寄存器写 TMEM 矩阵 [Binary Utilities 13.1.1，表 8 行 200](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UTCATOMSWS。** TMEM 原子管理 [Binary Utilities 13.1.1，表 8 行 201](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UTCBAR。** UMMA 完成用 barrier [Binary Utilities 13.1.1，表 8 行 202](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UTCCP。** TMEM 拷贝 [Binary Utilities 13.1.1，表 8 行 203](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UTCHMMA。** uniform matrix multiply and accumulate [Binary Utilities 13.1.1，表 8 行 204](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UTCOMMA。** uniform matrix multiply and accumulate [Binary Utilities 13.1.1，表 8 行 206](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UTCQMMA。** uniform matrix multiply and accumulate [Binary Utilities 13.1.1，表 8 行 207](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

**UTCSHIFT。** TMEM 内移位 [Binary Utilities 13.1.1，表 8 行 208](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html#blackwell-instruction-set)

<a id="ath-schema"></a>

### 原探针如何定义斜率

<a id="ath-bafa48ed6268fb"></a> GPU5 独占，发射槽由小 R 斜率、管线占用由大 R 饱和斜率估计。 （unknown，`get s:mma_shape_ext._schema`）。

<a id="ath-quantity"></a>

### 数值与软件能力模型

按原字段选择口径。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-304d669842b9f3"></a> `block_scale.sf_read_contends_with_accumulator_read` | `False` | 原字段／模型 | `get q:arch/block_scale.sf_read_contends_with_accumulator_read` |
| <a id="ath-fd6651bf2aef5b"></a> `block_scale.sf_tmem_footprint_cols` | `4` col | 原字段／模型 | `get q:arch/block_scale.sf_tmem_footprint_cols` |
| <a id="ath-82211a03a76a7d"></a> `block_scale.throughput_at_M128N128K64` | `64.0` cyc_per_mma | 原字段／模型 | `get q:arch/block_scale.throughput_at_M128N128K64` |
| <a id="ath-c5bfc41a1aa9a1"></a> `capabilities.block_scaled_mma` | `启用` | 原字段／模型 | `get q:arch/capabilities.block_scaled_mma` |
| <a id="ath-6ffb06f456448a"></a> `capabilities.cluster_cga` | `启用` | 原字段／模型 | `get q:arch/capabilities.cluster_cga` |
| <a id="ath-4d51ae57d2616c"></a> `capabilities.cluster_launch_control` | `启用` | 原字段／模型 | `get q:arch/capabilities.cluster_launch_control` |
| <a id="ath-f8f37b1b2312b4"></a> `capabilities.cta_group_2` | `启用` | 原字段／模型 | `get q:arch/capabilities.cta_group_2` |
| <a id="ath-5716952a7cf2dc"></a> `capabilities.decompression_engine` | `启用` | 原字段／模型 | `get q:arch/capabilities.decompression_engine` |
| <a id="ath-4d07f915bc3c3f"></a> `capabilities.dsmem` | `启用` | 原字段／模型 | `get q:arch/capabilities.dsmem` |
| <a id="ath-da9b3e9b9b8927"></a> `capabilities.mma_sync_legacy` | `启用` | 原字段／模型 | `get q:arch/capabilities.mma_sync_legacy` |
| <a id="ath-ba8940dd174d08"></a> `capabilities.setmaxnreg` | `启用` | 原字段／模型 | `get q:arch/capabilities.setmaxnreg` |
| <a id="ath-819ccb7f5cdb26"></a> `capabilities.sparse_mma_2of4` | `启用` | 原字段／模型 | `get q:arch/capabilities.sparse_mma_2of4` |
| <a id="ath-ac3c7f8b016f87"></a> `capabilities.tcgen05_mma` | `启用` | 原字段／模型 | `get q:arch/capabilities.tcgen05_mma` |
| <a id="ath-e2a07acd3a3056"></a> `capabilities.tma_engine` | `启用` | 原字段／模型 | `get q:arch/capabilities.tma_engine` |
| <a id="ath-36acab525c29fe"></a> `capabilities.wgmma_legacy` | `关闭` | 原字段／模型 | `get q:arch/capabilities.wgmma_legacy` |
| <a id="ath-a3c063c43b9a83"></a> `derivations.peak_tflops_per_precision` | 原条目未给定数值 | 原字段／模型 | `get q:arch/derivations.peak_tflops_per_precision` |
| <a id="ath-d9a55cbcf2d49d"></a> `idesc.operand_skeleton` | `[d-tmem], A, b-desc, idesc, <mask/scale>, enable-input-d` | 原字段／模型 | `get q:arch/idesc.operand_skeleton` |
| <a id="ath-8db4a2a8b11705"></a> `arch_res.PRECISION.bf16.tflops` | `2290.0` TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.bf16%2Etflops` |
| <a id="ath-ff79ef53716f9e"></a> `arch_res.PRECISION.bf16.value_bits` | `16` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.bf16%2Evalue_bits` |
| <a id="ath-dea36691b70cbe"></a> `arch_res.PRECISION.fp16.tflops` | `2290.0` TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.fp16%2Etflops` |
| <a id="ath-17862ab1203101"></a> `arch_res.PRECISION.fp16.value_bits` | `16` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.fp16%2Evalue_bits` |
| <a id="ath-7439adabca254c"></a> `arch_res.PRECISION.fp32.tflops` | 原条目未给定数值 TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.fp32%2Etflops` |
| <a id="ath-2177fe08036ef8"></a> `arch_res.PRECISION.fp32.value_bits` | `32` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.fp32%2Evalue_bits` |
| <a id="ath-97a00d6987ea64"></a> `arch_res.PRECISION.fp6.tflops` | `4581.0` TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.fp6%2Etflops` |
| <a id="ath-d4965524f103dc"></a> `arch_res.PRECISION.fp6.value_bits` | `6` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.fp6%2Evalue_bits` |
| <a id="ath-bcba01ad6758c4"></a> `arch_res.PRECISION.fp8.tflops` | `4581.0` TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.fp8%2Etflops` |
| <a id="ath-23906966c9a391"></a> `arch_res.PRECISION.fp8.value_bits` | `8` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.fp8%2Evalue_bits` |
| <a id="ath-ea53b7da8a5794"></a> `arch_res.PRECISION.fp8_e4m3.tflops` | `4581.0` TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.fp8_e4m3%2Etflops` |
| <a id="ath-b2752c30f1d9ed"></a> `arch_res.PRECISION.fp8_e4m3.value_bits` | `8` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.fp8_e4m3%2Evalue_bits` |
| <a id="ath-a9471b08c699b7"></a> `arch_res.PRECISION.fp8_e5m2.tflops` | `4581.0` TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.fp8_e5m2%2Etflops` |
| <a id="ath-207a6274b9ce65"></a> `arch_res.PRECISION.fp8_e5m2.value_bits` | `8` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.fp8_e5m2%2Evalue_bits` |
| <a id="ath-e8e8647b492e64"></a> `arch_res.PRECISION.int8.scale` | `bits=32，kind=f32，per=tensor` | 原字段／模型 | `get q:code/arch_res.PRECISION.int8%2Escale` |
| <a id="ath-5fc950e837f303"></a> `arch_res.PRECISION.int8.value_bits` | `8` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.int8%2Evalue_bits` |
| <a id="ath-fe23b8cfd67b40"></a> `arch_res.PRECISION.mxfp4.scale` | `bits=8，kind=e8m0，per=32` | 原字段／模型 | `get q:code/arch_res.PRECISION.mxfp4%2Escale` |
| <a id="ath-800d184a3a94e2"></a> `arch_res.PRECISION.mxfp4.tflops` | `9164.0` TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.mxfp4%2Etflops` |
| <a id="ath-555b9294ff36c2"></a> `arch_res.PRECISION.mxfp4.value_bits` | `4` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.mxfp4%2Evalue_bits` |
| <a id="ath-66b5b2b03ee3bf"></a> `arch_res.PRECISION.nvfp4.scale` | `bits=8，kind=fp8_e4m3，per=16、bits=32，kind=f32，per=tensor` | 原字段／模型 | `get q:code/arch_res.PRECISION.nvfp4%2Escale` |
| <a id="ath-ef3e5a26769ebe"></a> `arch_res.PRECISION.nvfp4.tflops` | `9164.0` TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.nvfp4%2Etflops` |
| <a id="ath-69f5a4284c82b2"></a> `arch_res.PRECISION.nvfp4.value_bits` | `4` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.nvfp4%2Evalue_bits` |
| <a id="ath-fa40a152d9668d"></a> `arch_res.PRECISION.tf32.tflops` | `1146.0` TFLOPS | 原字段／模型 | `get q:code/arch_res.PRECISION.tf32%2Etflops` |
| <a id="ath-11ea8043de5d42"></a> `arch_res.PRECISION.tf32.value_bits` | `32` bit | 原字段／模型 | `get q:code/arch_res.PRECISION.tf32%2Evalue_bits` |
| <a id="ath-a7c3e375ad41f5"></a> `facts.bytes_per_elem.bf16` | `2.0` B/elem | 原字段／模型 | `get q:code/facts.bytes_per_elem.bf16` |
| <a id="ath-b4fdb01491204e"></a> `facts.bytes_per_elem.fp16` | `2.0` B/elem | 原字段／模型 | `get q:code/facts.bytes_per_elem.fp16` |
| <a id="ath-54e01dee40ad5c"></a> `facts.bytes_per_elem.nvfp4` | `0.5` B/elem | 原字段／模型 | `get q:code/facts.bytes_per_elem.nvfp4` |
| <a id="ath-49c35c9f8ac52c"></a> `facts.bytes_per_elem.tf32` | `4.0` B/elem | 原字段／模型 | `get q:code/facts.bytes_per_elem.tf32` |
| <a id="ath-3181351a11fb29"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.control` | `4.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Econtrol` |
| <a id="ath-dd6a52339c003c"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.fp` | `8.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Efp` |
| <a id="ath-2c149d2082750a"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.int` | `6.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Eint` |
| <a id="ath-3792f0afcd63e3"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.mem_global` | `400.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Emem_global` |
| <a id="ath-5150eac2e61412"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.mem_shared` | `30.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Emem_shared` |
| <a id="ath-27b47ef95429a1"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.mem_tmem` | `80.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Emem_tmem` |
| <a id="ath-e97a6cc65c7aba"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.misc` | `6.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Emisc` |
| <a id="ath-8d4e1c68db5c17"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.mufu` | `40.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Emufu` |
| <a id="ath-31fe1f378f6025"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.sync` | `50.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Esync` |
| <a id="ath-154c6d4854a0b1"></a> `knowledge.SASS_OPCLASS_LATENCY.rates.latency.sass_opclass_cyc.items.tensor` | `512.0` | 原字段／模型 | `get q:code/knowledge.SASS_OPCLASS_LATENCY.rates%2Elatency%2Esass_opclass_cyc%2Eitems%2Etensor` |
| <a id="ath-d71afcf2ca6c0b"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead.fp8_e4m3.block_shape` | `128x128` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead%2Efp8_e4m3%2Eblock_shape` |
| <a id="ath-99a939221ce65f"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead.fp8_e4m3.sf_per_block_bytes` | `1` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead%2Efp8_e4m3%2Esf_per_block_bytes` |
| <a id="ath-895c122e515f0a"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead.fp8_e4m3.typical_overhead_pct` | `0.78` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead%2Efp8_e4m3%2Etypical_overhead_pct` |
| <a id="ath-aa99aa52347c88"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead.note` | `Pedersen 2026` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead%2Enote` |
| <a id="ath-324f20dfe1a0ba"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead.nvfp4.block_shape` | `128x64` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead%2Envfp4%2Eblock_shape` |
| <a id="ath-4d2d951757f571"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead.nvfp4.sf_per_block_bytes` | `512` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead%2Envfp4%2Esf_per_block_bytes` |
| <a id="ath-69870a87c5803a"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead.nvfp4.typical_sf_blocks_per_tile` | `12` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.block_scaled_format_overhead%2Envfp4%2Etypical_sf_blocks_per_tile` |
| <a id="ath-1876bd56021bd9"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.throughput_tflops_per_precision.bf16_to_fp32` | `2291` TFLOPS | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Ebf16_to_fp32` |
| <a id="ath-010150c528b79b"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.throughput_tflops_per_precision.fp16_to_fp32` | `2291` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Efp16_to_fp32` |
| <a id="ath-cb04363cd23a98"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.throughput_tflops_per_precision.fp4_e2m1_dense` | `4582` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Efp4_e2m1_dense` |
| <a id="ath-9858d41ea17ad9"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.throughput_tflops_per_precision.fp4_nvfp4_mxf4_blockscale` | `9164` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Efp4_nvfp4_mxf4_blockscale` |
| <a id="ath-f2fc5c99e3c981"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.throughput_tflops_per_precision.fp64_via_dmma` | `1.1` | ["m8n8k4"] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Efp64_via_dmma` |
| <a id="ath-85533462f1db1c"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.throughput_tflops_per_precision.fp6_e2m3` | `3945` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Efp6_e2m3` |
| <a id="ath-1ea4f918bc6715"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.throughput_tflops_per_precision.fp8_e4m3_to_fp32` | `4581` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Efp8_e4m3_to_fp32` |
| <a id="ath-86a8d424550cd8"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.throughput_tflops_per_precision.int8_to_int32` | 原条目未给定数值 | ["sm_103a","ptxas","B300"] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Eint8_to_int32` |
| <a id="ath-501aa095c69260"></a> `gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.throughput_tflops_per_precision.tf32_to_fp32` | `1146` | 原字段／模型 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Etf32_to_fp32` |

<a id="ath-page"></a>

### 技术笔记及其权限

<a id="ath-36251bf9712edf"></a> **给不同算术阶段选哪些拟合量。** 每个阶段先选测量对象、单位与时钟。此 B300 成本页的实验记录把核心/访存负载约 2.028 GHz、张量负载约 1.902 GHz 分开。已有端到端 TFLOP/s 使用 wall time，不能再乘一次降频比例。访问步长从 1 改 32 的那组 global load，有效速率约从 2334 变 206 GB/s；原子争用曲线的 C=1 与全部线程同址约为 912 与 1.48 G 次/s。两条曲线的分母和瓶颈不同。在真实报告先把同一窗的有效字节、物理字节、请求数分开，再决定拟合哪条曲线。 原权限键 `get p:data/arch/cost_functions.md`。[相应实现或实测条件](../cuda-cpp/kernel-optimization.md#memory)

<a id="ath-74433ec49f765a"></a> **资源、编译和通信的计量对象。** 本条作者笔记列 CC10.x 每 SM 上限 64 warp、64K 个 32 位寄存器、32 CTA，以及每线程最多 255 个寄存器。实际可驻留数量还要按分配粒度和函数请求计算。默认 48 KiB 与 opt-in 共享容量分开；非可移植 cluster 规模由函数属性及板上运行环境另行允许。启用通信的 memory synchronization domain 时，标记域会改变 fence 的排空范围，跨域同步需选择足够的 scope。通用、family 和精确架构 target 按指令逐式匹配，部分 tcgen05 形式在 103f 的在版 ptxas 有静态对象，因此旧答复所称“所有形式一律需要 a”不能推广。 原权限键 `get p:data/idioms/reference_notes.md`。[相应实现或实测条件](../cuda-cpp/target-selection.md#target-evidence)

<a id="ath-01b257a120c38e"></a> **模型里有延迟字段能证明它实际参与计算吗。** 该作者文件自标设计稿。它提出从问题到字段的输入协议并讨论旧吞吐模型、fill/drain 与缺失依赖；其中的示范参数是拟议方法。读取模型时先追到实际消费字段的计算分支。仅因为有 latency 常量、findings 数量或检索命中，不能把模型值当成指令实测延迟。若要判串行依赖，应与原链式微测的计时窗及指令形态相连。 原权限键 `get p:docs/ingest_schema.md`。[相应实现或实测条件](b300-blockscaled-mma.md#opcode-model)

<a id="ath-instr-operand-form"></a>

### instr operand form

此 SASS 名的操作数或目的寄存器形式用于解释依赖。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-6de52a5b706ed0"></a> `ARRIVE` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/ARRIVE` |
| <a id="ath-681144fba9878d"></a> `ATOMS.CAS` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/ATOMS%2ECAS` |
| <a id="ath-fe943108c6de40"></a> `BAR` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/BAR` |
| <a id="ath-9f808dd9f9c3ce"></a> `BMMA` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/BMMA` |
| <a id="ath-f3cb917e24650f"></a> `BRA` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/BRA` |
| <a id="ath-ad8b1e6a9be6da"></a> `BREAK` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/BREAK` |
| <a id="ath-1e36b9918e62d5"></a> `BRX` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/BRX` |
| <a id="ath-d1ef207a23e67b"></a> `BSSY` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/BSSY` |
| <a id="ath-d850f30cf70620"></a> `BSYNC` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/BSYNC` |
| <a id="ath-382a3667e3d65d"></a> `CALL` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/CALL` |
| <a id="ath-05ae1575cdc987"></a> `CCTL` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/CCTL` |
| <a id="ath-19ea140a5eaccc"></a> `DEPBAR` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/DEPBAR` |
| <a id="ath-0fc6d1ba3cf455"></a> `ERRBAR` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/ERRBAR` |
| <a id="ath-04bdea6efcd8ca"></a> `EXIT` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/EXIT` |
| <a id="ath-5793475094ceab"></a> `HMMA` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/HMMA` |
| <a id="ath-0bc276a24d7391"></a> `IMMA` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/IMMA` |
| <a id="ath-eaeb2bc1104613"></a> `JMP` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/JMP` |
| <a id="ath-7d6ee27949eeeb"></a> `JMX` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/JMX` |
| <a id="ath-554dfeadba459f"></a> `KILL` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/KILL` |
| <a id="ath-fa939879bba2e4"></a> `LDGSTS` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/LDGSTS` |
| <a id="ath-88dfa651dc36a6"></a> `MEMBAR` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/MEMBAR` |
| <a id="ath-e7584af2d33b75"></a> `NOP` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/NOP` |
| <a id="ath-a95b7e4a446c8b"></a> `OMMA` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/OMMA` |
| <a id="ath-d68c04e56ee63d"></a> `PT` | `always_zero_reg` | 软件分类 | `get m:instr_operand_form/PT` |
| <a id="ath-c552ddef22c19a"></a> `RED` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/RED` |
| <a id="ath-d09913c9f79c05"></a> `RET` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/RET` |
| <a id="ath-0773701fe11c1b"></a> `RZ` | `always_zero_reg` | 软件分类 | `get m:instr_operand_form/RZ` |
| <a id="ath-13ce7457e99808"></a> `STG` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/STG` |
| <a id="ath-60b30a38b66e98"></a> `STL` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/STL` |
| <a id="ath-98a19162797310"></a> `STS` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/STS` |
| <a id="ath-1dc47ea57a6de5"></a> `STSM` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/STSM` |
| <a id="ath-0cf668256f7856"></a> `STTM` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/STTM` |
| <a id="ath-e0dbe3d116c5d6"></a> `TCGEN` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/TCGEN` |
| <a id="ath-f0e4f4ec8bb413"></a> `TMA` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/TMA` |
| <a id="ath-d14c9d1ad6e062"></a> `TMAPF` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/TMAPF` |
| <a id="ath-c346535cfc5d1f"></a> `UBLKCP` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/UBLKCP` |
| <a id="ath-8cf12236a5f7af"></a> `UPT` | `always_zero_reg` | 软件分类 | `get m:instr_operand_form/UPT` |
| <a id="ath-6e9ad68615e3f7"></a> `URZ` | `always_zero_reg` | 软件分类 | `get m:instr_operand_form/URZ` |
| <a id="ath-cf161470dedf05"></a> `UTCOMMA` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/UTCOMMA` |
| <a id="ath-7edada27a3a625"></a> `UTMALDG` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/UTMALDG` |
| <a id="ath-b2503230de6c6d"></a> `WARPSYNC` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/WARPSYNC` |
| <a id="ath-aa678d57131c2c"></a> `YIELD` | `no_reg_dst` | 软件分类 | `get m:instr_operand_form/YIELD` |

<a id="ath-instr-opclass"></a>

### instr opclass

此 SASS 名的默认操作类属于软件分类。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-a0c28a49c8d210"></a> `ARRIVE` | `sync` | 软件分类 | `get m:instr_opclass/ARRIVE` |
| <a id="ath-899eecfe7ceec6"></a> `ATOMG` | `mem_global` | 软件分类 | `get m:instr_opclass/ATOMG` |
| <a id="ath-10f23ec3fd3392"></a> `ATOMS` | `mem_shared` | 软件分类 | `get m:instr_opclass/ATOMS` |
| <a id="ath-8d76533d45ae19"></a> `BAR` | `sync` | 软件分类 | `get m:instr_opclass/BAR` |
| <a id="ath-78178f3fef47c6"></a> `BFE` | `int` | 软件分类 | `get m:instr_opclass/BFE` |
| <a id="ath-a3656df33aef48"></a> `BFI` | `int` | 软件分类 | `get m:instr_opclass/BFI` |
| <a id="ath-418db946a4074c"></a> `BMMA` | `tensor` | 软件分类 | `get m:instr_opclass/BMMA` |
| <a id="ath-1d377e30d09957"></a> `BRA` | `control` | 软件分类 | `get m:instr_opclass/BRA` |
| <a id="ath-bb7b8e30464d12"></a> `BREAK` | `control` | 软件分类 | `get m:instr_opclass/BREAK` |
| <a id="ath-a22d72c84160dd"></a> `BRX` | `control` | 软件分类 | `get m:instr_opclass/BRX` |
| <a id="ath-3e8aa5c0f06ee4"></a> `BSSY` | `control` | 软件分类 | `get m:instr_opclass/BSSY` |
| <a id="ath-b21eac9cdeb685"></a> `BSYNC` | `control` | 软件分类 | `get m:instr_opclass/BSYNC` |
| <a id="ath-06d19543f2c599"></a> `CALL` | `control` | 软件分类 | `get m:instr_opclass/CALL` |
| <a id="ath-1c9baf1de5b450"></a> `CCTL` | `control` | 软件分类 | `get m:instr_opclass/CCTL` |
| <a id="ath-1b977d1109bbf9"></a> `CS2R` | `misc` | 软件分类 | `get m:instr_opclass/CS2R` |
| <a id="ath-b68857e4638cac"></a> `DADD` | `fp` | 软件分类 | `get m:instr_opclass/DADD` |
| <a id="ath-154bea93e0a9ec"></a> `DEPBAR` | `sync` | 软件分类 | `get m:instr_opclass/DEPBAR` |
| <a id="ath-6fbb0615a1550c"></a> `DFMA` | `fp` | 软件分类 | `get m:instr_opclass/DFMA` |
| <a id="ath-8ae359892dfbc8"></a> `DMUL` | `fp` | 软件分类 | `get m:instr_opclass/DMUL` |
| <a id="ath-3bd1f2fa1e544a"></a> `ELECT` | `sync` | 软件分类 | `get m:instr_opclass/ELECT` |
| <a id="ath-f22cdc215ed172"></a> `ERRBAR` | `sync` | 软件分类 | `get m:instr_opclass/ERRBAR` |
| <a id="ath-cf15c64d707c32"></a> `EXIT` | `control` | 软件分类 | `get m:instr_opclass/EXIT` |
| <a id="ath-1904b819993037"></a> `F2F` | `fp` | 软件分类 | `get m:instr_opclass/F2F` |
| <a id="ath-6574d26c0afae8"></a> `F2FP` | `fp` | 软件分类 | `get m:instr_opclass/F2FP` |
| <a id="ath-751579d4ca19d3"></a> `F2I` | `fp` | 软件分类 | `get m:instr_opclass/F2I` |
| <a id="ath-76cd5075917d44"></a> `FADD` | `fp` | 软件分类 | `get m:instr_opclass/FADD` |
| <a id="ath-e643489328f17d"></a> `FFMA` | `fp` | 软件分类 | `get m:instr_opclass/FFMA` |
| <a id="ath-069c4f83e26b3c"></a> `FLO` | `int` | 软件分类 | `get m:instr_opclass/FLO` |
| <a id="ath-b54dd722074031"></a> `FMNMX` | `fp` | 软件分类 | `get m:instr_opclass/FMNMX` |
| <a id="ath-1acf2d9d769f0a"></a> `FMUL` | `fp` | 软件分类 | `get m:instr_opclass/FMUL` |
| <a id="ath-23467326627ef9"></a> `FSETP` | `fp` | 软件分类 | `get m:instr_opclass/FSETP` |
| <a id="ath-a033e6e4707618"></a> `HADD2` | `fp` | 软件分类 | `get m:instr_opclass/HADD2` |
| <a id="ath-fd305b1a5b084e"></a> `HFMA2` | `fp` | 软件分类 | `get m:instr_opclass/HFMA2` |
| <a id="ath-d1fd081504e007"></a> `HMMA` | `tensor` | 软件分类 | `get m:instr_opclass/HMMA` |
| <a id="ath-51cbb49234aa82"></a> `HMUL2` | `fp` | 软件分类 | `get m:instr_opclass/HMUL2` |
| <a id="ath-b8d77f72152dd5"></a> `I2F` | `fp` | 软件分类 | `get m:instr_opclass/I2F` |
| <a id="ath-35f3834b13d513"></a> `IADD` | `int` | 软件分类 | `get m:instr_opclass/IADD` |
| <a id="ath-95ade20c1aeb8e"></a> `IADD3` | `int` | 软件分类 | `get m:instr_opclass/IADD3` |
| <a id="ath-e2f99d80dfd555"></a> `IMAD` | `int` | 软件分类 | `get m:instr_opclass/IMAD` |
| <a id="ath-82b1c29e0ffdd7"></a> `IMMA` | `tensor` | 软件分类 | `get m:instr_opclass/IMMA` |
| <a id="ath-41398c2cee7713"></a> `IMNMX` | `int` | 软件分类 | `get m:instr_opclass/IMNMX` |
| <a id="ath-c55de420f53645"></a> `IMUL` | `int` | 软件分类 | `get m:instr_opclass/IMUL` |
| <a id="ath-898a8132435d92"></a> `ISETP` | `int` | 软件分类 | `get m:instr_opclass/ISETP` |
| <a id="ath-7526a1ef3b373f"></a> `JMP` | `control` | 软件分类 | `get m:instr_opclass/JMP` |
| <a id="ath-011e61843f5a63"></a> `JMX` | `control` | 软件分类 | `get m:instr_opclass/JMX` |
| <a id="ath-f37100c14f6959"></a> `KILL` | `control` | 软件分类 | `get m:instr_opclass/KILL` |
| <a id="ath-f8997045454983"></a> `LDC` | `misc` | 软件分类 | `get m:instr_opclass/LDC` |
| <a id="ath-e5f5ffbc9f89c4"></a> `LDCU` | `misc` | 软件分类 | `get m:instr_opclass/LDCU` |
| <a id="ath-e4d0be08fc51dc"></a> `LDG` | `mem_global` | 软件分类 | `get m:instr_opclass/LDG` |
| <a id="ath-6be26c2e498d44"></a> `LDGDEPBAR` | `mem_global` | 软件分类 | `get m:instr_opclass/LDGDEPBAR` |
| <a id="ath-00cc9292a9ba71"></a> `LDGSTS` | `mem_global` | 软件分类 | `get m:instr_opclass/LDGSTS` |
| <a id="ath-85740a17eb6ca5"></a> `LDL` | `misc` | 软件分类 | `get m:instr_opclass/LDL` |
| <a id="ath-23de466d1e7a6f"></a> `LDS` | `mem_shared` | 软件分类 | `get m:instr_opclass/LDS` |
| <a id="ath-ab4f5f88cd9c6c"></a> `LDSM` | `mem_shared` | 软件分类 | `get m:instr_opclass/LDSM` |
| <a id="ath-fe4486d1214722"></a> `LDTM` | `mem_tmem` | 软件分类 | `get m:instr_opclass/LDTM` |
| <a id="ath-db49c56ebf6247"></a> `LEA` | `int` | 软件分类 | `get m:instr_opclass/LEA` |
| <a id="ath-844cdff075b29f"></a> `LOP` | `int` | 软件分类 | `get m:instr_opclass/LOP` |
| <a id="ath-1fa908ea8aa52a"></a> `LOP3` | `int` | 软件分类 | `get m:instr_opclass/LOP3` |
| <a id="ath-fb359f9f25360f"></a> `MEMBAR` | `sync` | 软件分类 | `get m:instr_opclass/MEMBAR` |
| <a id="ath-91e021f222c34e"></a> `MOV` | `misc` | 软件分类 | `get m:instr_opclass/MOV` |
| <a id="ath-e8112a81a7d39d"></a> `MUFU` | `mufu` | 软件分类 | `get m:instr_opclass/MUFU` |
| <a id="ath-c4bd198389a7cf"></a> `NOP` | `control` | 软件分类 | `get m:instr_opclass/NOP` |
| <a id="ath-6da34df563cfd6"></a> `OMMA` | `tensor` | 软件分类 | `get m:instr_opclass/OMMA` |
| <a id="ath-fb84291265a091"></a> `P2R` | `misc` | 软件分类 | `get m:instr_opclass/P2R` |
| <a id="ath-0969ba13728eaf"></a> `PLOP3` | `misc` | 软件分类 | `get m:instr_opclass/PLOP3` |
| <a id="ath-e70c522c8d9da2"></a> `POPC` | `int` | 软件分类 | `get m:instr_opclass/POPC` |
| <a id="ath-cf72ba1811fd37"></a> `PRMT` | `int` | 软件分类 | `get m:instr_opclass/PRMT` |
| <a id="ath-80ff566bc95eb4"></a> `R2P` | `misc` | 软件分类 | `get m:instr_opclass/R2P` |
| <a id="ath-60882ed2fb1f1f"></a> `R2UR` | `misc` | 软件分类 | `get m:instr_opclass/R2UR` |
| <a id="ath-8c8e7d88c1eb18"></a> `RED` | `mem_global` | 软件分类 | `get m:instr_opclass/RED` |
| <a id="ath-7368b0de619348"></a> `REDUX` | `misc` | 软件分类 | `get m:instr_opclass/REDUX` |
| <a id="ath-f20b858a42f1ed"></a> `RET` | `control` | 软件分类 | `get m:instr_opclass/RET` |
| <a id="ath-c2d5112e64a3db"></a> `S2R` | `misc` | 软件分类 | `get m:instr_opclass/S2R` |
| <a id="ath-e1f65a4b428978"></a> `S2UR` | `misc` | 软件分类 | `get m:instr_opclass/S2UR` |
| <a id="ath-4f2235200ae9fb"></a> `SEL` | `int` | 软件分类 | `get m:instr_opclass/SEL` |
| <a id="ath-15bd106c9958ff"></a> `SHF` | `int` | 软件分类 | `get m:instr_opclass/SHF` |
| <a id="ath-2378d0ee10f1dd"></a> `SHL` | `int` | 软件分类 | `get m:instr_opclass/SHL` |
| <a id="ath-774ad247ba5090"></a> `SHR` | `int` | 软件分类 | `get m:instr_opclass/SHR` |
| <a id="ath-6bea8bbfaf57b7"></a> `STG` | `mem_global` | 软件分类 | `get m:instr_opclass/STG` |
| <a id="ath-b700b86a8b3a37"></a> `STL` | `misc` | 软件分类 | `get m:instr_opclass/STL` |
| <a id="ath-f8f3be367df267"></a> `STS` | `mem_shared` | 软件分类 | `get m:instr_opclass/STS` |
| <a id="ath-df0e133f4799e0"></a> `STSM` | `mem_shared` | 软件分类 | `get m:instr_opclass/STSM` |
| <a id="ath-9272d7c597063e"></a> `STTM` | `mem_tmem` | 软件分类 | `get m:instr_opclass/STTM` |
| <a id="ath-a1cbe29540c666"></a> `TCGEN` | `tensor` | 软件分类 | `get m:instr_opclass/TCGEN` |
| <a id="ath-ca9bffaa08a4ce"></a> `TMA` | `mem_global` | 软件分类 | `get m:instr_opclass/TMA` |
| <a id="ath-9d29d05a566735"></a> `TMAPF` | `mem_global` | 软件分类 | `get m:instr_opclass/TMAPF` |
| <a id="ath-316c083b8fb45f"></a> `UBLKCP` | `mem_global` | 软件分类 | `get m:instr_opclass/UBLKCP` |
| <a id="ath-323fb1ed338cf9"></a> `UMOV` | `misc` | 软件分类 | `get m:instr_opclass/UMOV` |
| <a id="ath-18b79e8bee3f01"></a> `UTCGEN` | `tensor` | 软件分类 | `get m:instr_opclass/UTCGEN` |
| <a id="ath-fa31f313d0bdd3"></a> `UTCOMMA` | `tensor` | 软件分类 | `get m:instr_opclass/UTCOMMA` |
| <a id="ath-b93f454ee928f1"></a> `UTMALDG` | `mem_global` | 软件分类 | `get m:instr_opclass/UTMALDG` |
| <a id="ath-a27f3604d08391"></a> `VOTE` | `misc` | 软件分类 | `get m:instr_opclass/VOTE` |
| <a id="ath-31a3ec422815ab"></a> `WARPSYNC` | `sync` | 软件分类 | `get m:instr_opclass/WARPSYNC` |
| <a id="ath-260fb9be2f1615"></a> `YIELD` | `control` | 软件分类 | `get m:instr_opclass/YIELD` |

<a id="ath-instr-kind-impl"></a>

### instr kind impl

按语义 kind 保留实现候选、输入类型、角色和引用，选择时须另核具体成本。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-6fcba1be302773"></a> `broadcast` | `DSMEM multicast (cluster)` 用于 `memory`；`TMA multicast` 用于 `memory`；`向量化复制 ld` 用于 `memory` | 软件分类 | `get m:instr_kind_impl/broadcast` |
| <a id="ath-11d99f89db209c"></a> `concat` | `ldmatrix/stmatrix/movmatrix (寄存器转置)` 用于 `layout`；`smem swizzle 布局` 用于 `layout`；`TMA swizzle` 用于 `layout`；`tcgen05.shift (TMEM 行移)` 用于 `layout`；`(view, 常为免费)` 用于 `layout` | 软件分类 | `get m:instr_kind_impl/concat` |
| <a id="ath-14c0e9303cf72d"></a> `gather` | `cp.async.bulk.tensor.tile::gather4` 用于 `memory`；`ld.global.v4 (索引向量化)` 用于 `memory`；`cp.async.ca/.cg (LDGSTS)` 用于 `memory` | 软件分类 | `get m:instr_kind_impl/gather` |
| <a id="ath-62e6451a50f69a"></a> `matmul` | `tcgen05.mma (kind by dtype; cta_group 1/2; block_scale)` 用于 `compute`，scale `nvfp4、mxfp4、fp8、fp8_e4m3、fp8_e5m2、fp6`；`mma.sync + ldmatrix (warp级)` 用于 `compute`；`跨代 MMA 选择` 用于 `compute` | 软件分类 | `get m:instr_kind_impl/matmul` |
| <a id="ath-34a432185a9981"></a> `reduce` | `redux.sync / shfl.sync 树 (sum)` 用于 `compute`；`red/atom.sum (跨CTA)` 用于 `compute`；`bar.red / 命名 barrier 块级规约` 用于 `compute` | 软件分类 | `get m:instr_kind_impl/reduce` |
| <a id="ath-21eeef13f9b521"></a> `reshape` | `ldmatrix/stmatrix/movmatrix (寄存器转置)` 用于 `layout`；`smem swizzle 布局` 用于 `layout`；`TMA swizzle` 用于 `layout`；`tcgen05.shift (TMEM 行移)` 用于 `layout`；`(view, 常为免费)` 用于 `layout` | 软件分类 | `get m:instr_kind_impl/reshape` |
| <a id="ath-1e60296050c2cd"></a> `scan` | `shfl 前缀扫描 / 顺序递推` 用于 `compute` | 软件分类 | `get m:instr_kind_impl/scan` |
| <a id="ath-cd65351d0a0f09"></a> `scatter` | `cp.reduce.async.bulk` 用于 `memory`；`red.global.add (scatter-add)` 用于 `compute` | 软件分类 | `get m:instr_kind_impl/scatter` |
| <a id="ath-83426b049cb76f"></a> `select` | `lop3/prmt 掩码` 用于 `compute`；`selp/slct 谓词选择` 用于 `compute` | 软件分类 | `get m:instr_kind_impl/select` |
| <a id="ath-7f1d257ac92ec8"></a> `slice` | `ldmatrix/stmatrix/movmatrix (寄存器转置)` 用于 `layout`；`smem swizzle 布局` 用于 `layout`；`TMA swizzle` 用于 `layout`；`tcgen05.shift (TMEM 行移)` 用于 `layout`；`(view, 常为免费)` 用于 `layout` | 软件分类 | `get m:instr_kind_impl/slice` |
| <a id="ath-414a49141225c8"></a> `topk` | `shfl/vote/match.sync 选择` 用于 `compute` | 软件分类 | `get m:instr_kind_impl/topk` |
| <a id="ath-9cd8a13737c57f"></a> `transpose` | `ldmatrix/stmatrix/movmatrix (寄存器转置)` 用于 `layout`；`smem swizzle 布局` 用于 `layout`；`TMA swizzle` 用于 `layout`；`tcgen05.shift (TMEM 行移)` 用于 `layout`；`(view, 常为免费)` 用于 `layout` | 软件分类 | `get m:instr_kind_impl/transpose` |

<a id="ath-instr-kind-family"></a>

### instr kind family

将算子语义归到具名指令主题。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-bda90077d08807"></a> `broadcast` | `cluster_dsmem` | 软件分类 | `get m:instr_kind_family/broadcast` |
| <a id="ath-9f7a761ab8c145"></a> `gather` | `tma_gather_scatter` | 软件分类 | `get m:instr_kind_family/gather` |
| <a id="ath-6e1cdb67d19d1e"></a> `matmul` | `tcgen05_mma` | 软件分类 | `get m:instr_kind_family/matmul` |
| <a id="ath-45efb3eb9173d1"></a> `reduce` | `warp_reduction` | 软件分类 | `get m:instr_kind_family/reduce` |
| <a id="ath-d1e91045ba8610"></a> `scan` | `warp_reduction` | 软件分类 | `get m:instr_kind_family/scan` |
| <a id="ath-a866ceb1a0731c"></a> `scatter` | `atomics` | 软件分类 | `get m:instr_kind_family/scatter` |
| <a id="ath-df1e2477cf75d8"></a> `select` | `dequant_bitops` | 软件分类 | `get m:instr_kind_family/select` |
| <a id="ath-21706e55888923"></a> `topk` | `warp_reduction` | 软件分类 | `get m:instr_kind_family/topk` |

<a id="ath-instr-kernel-level"></a>

### instr kernel level

将整个 kernel 的机制关联到相应指令族。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-bc92fb4717b8ab"></a> `TMEM 生命周期` | `tcgen05_alloc、tcgen05_dealloc、tcgen05_relinquish、tmem-lifecycle、tcgen05_ld、tcgen05_st` | 软件分类 | `get m:instr_kernel_level/TMEM%20生命周期` |
| <a id="ath-d8dbaf7800c80f"></a> `async 搬运/流水` | `cp_async_bulk_tensor、cp_async_legacy、tcgen05_cp、mbarrier` | 软件分类 | `get m:instr_kernel_level/async%20搬运%2F流水` |
| <a id="ath-ec6e8a8384df08"></a> `占用率/寄存器` | `setmaxnreg、special_registers` | 软件分类 | `get m:instr_kernel_level/占用率%2F寄存器` |
| <a id="ath-51a14e6563ab9b"></a> `同步(子集/栅栏)` | `named_barrier、mbarrier、fence、elect_sync、tcgen05_commit、tcgen05_wait、tcgen05_fence` | 软件分类 | `get m:instr_kernel_level/同步(子集%2F栅栏)` |
| <a id="ath-9faf06706deb67"></a> `缓存/驻留` | `cache_control` | 软件分类 | `get m:instr_kernel_level/缓存%2F驻留` |
| <a id="ath-e198c834753f94"></a> `调度/负载均衡` | `persistent_sched、special_registers` | 软件分类 | `get m:instr_kernel_level/调度%2F负载均衡` |
| <a id="ath-261c1ae6b5d4c0"></a> `跨SM协作` | `cluster_dsmem` | 软件分类 | `get m:instr_kernel_level/跨SM协作` |

<a id="ath-instr-family-chain"></a>

### instr family chain

列语义相关的指令链、串行步数和停顿类型，属参考映射。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-a7b547a93b5d6b"></a> `activation_math` | 关联指令 `ex2.approx.f32、fma.rn.f32`；串行步数 `1`；停顿归类 `wait` | 软件分类 | `get m:instr_family_chain/activation_math` |
| <a id="ath-2be058340dd7d9"></a> `atomics` | 关联指令 `atom.global.add.f32`；串行步数 `1`；停顿归类 `long_scoreboard` | 软件分类 | `get m:instr_family_chain/atomics` |
| <a id="ath-885a212fde9380"></a> `cluster_dsmem` | 串行步数 `1`；停顿归类 `barrier` | 软件分类 | `get m:instr_family_chain/cluster_dsmem` |
| <a id="ath-82fdbf3e61c29d"></a> `cp_async_bulk_tensor` | 串行步数 `1`；停顿归类 `long_scoreboard` | 软件分类 | `get m:instr_family_chain/cp_async_bulk_tensor` |
| <a id="ath-1ba16e0c0fcaff"></a> `cvt_quant` | 关联指令 `cvt.rn.bf16x2.f32`；串行步数 `1`；停顿归类 `short_scoreboard` | 软件分类 | `get m:instr_family_chain/cvt_quant` |
| <a id="ath-7303ceabfac844"></a> `dequant_bitops` | 关联指令 `prmt.b32、lop3.b32、mul.f16x2`；串行步数 `1`；停顿归类 `short_scoreboard` | 软件分类 | `get m:instr_family_chain/dequant_bitops` |
| <a id="ath-71844f01ef2724"></a> `mma_sync_ldmatrix` | 关联指令 `mma.sync.m16n8k16`；串行步数 `1`；停顿归类 `wait` | 软件分类 | `get m:instr_family_chain/mma_sync_ldmatrix` |
| <a id="ath-a6534e3e2dbc23"></a> `packed_half_math` | 关联指令 `fma.rn.f16x2`；串行步数 `1`；停顿归类 `short_scoreboard` | 软件分类 | `get m:instr_family_chain/packed_half_math` |
| <a id="ath-02275d7405560d"></a> `tcgen05_cp` | 关联指令 `tcgen05.cp`；串行步数 `1`；停顿归类 `long_scoreboard` | 软件分类 | `get m:instr_family_chain/tcgen05_cp` |
| <a id="ath-119f57551ceba2"></a> `tcgen05_mma` | 关联指令 `tcgen05.mma.block_scale`；串行步数 `1`；停顿归类 `wait` | 软件分类 | `get m:instr_family_chain/tcgen05_mma` |
| <a id="ath-c07736a3d3e2a0"></a> `tma_gather_scatter` | 串行步数 `1`；停顿归类 `long_scoreboard` | 软件分类 | `get m:instr_family_chain/tma_gather_scatter` |
| <a id="ath-63b6deba0fc666"></a> `vectorized_ldst` | 串行步数 `1`；停顿归类 `long_scoreboard` | 软件分类 | `get m:instr_family_chain/vectorized_ldst` |
| <a id="ath-480a70ea8fd214"></a> `warp_reduction` | 关联指令 `shfl.sync.bfly.b32`；串行步数 `5`；停顿归类 `barrier` | 软件分类 | `get m:instr_family_chain/warp_reduction` |

<a id="ath-instr-dtype-preserving"></a>

### instr dtype preserving

按变换标记其是否保持每元素数据格式。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-a79a4e51a27987"></a> `broadcast` | `dtype_preserving_reindex` | 软件分类 | `get m:instr_dtype_preserving/broadcast` |
| <a id="ath-41c18389578a06"></a> `concat` | `dtype_preserving_reindex` | 软件分类 | `get m:instr_dtype_preserving/concat` |
| <a id="ath-dba4683dc7e322"></a> `gather` | `dtype_preserving_reindex` | 软件分类 | `get m:instr_dtype_preserving/gather` |
| <a id="ath-1f9873566355d9"></a> `reshape` | `dtype_preserving_reindex` | 软件分类 | `get m:instr_dtype_preserving/reshape` |
| <a id="ath-ee94177873afb0"></a> `scatter` | `dtype_preserving_reindex` | 软件分类 | `get m:instr_dtype_preserving/scatter` |
| <a id="ath-3c31eb2ff54a4a"></a> `select` | `dtype_preserving_reindex` | 软件分类 | `get m:instr_dtype_preserving/select` |
| <a id="ath-03d4cd5f538436"></a> `slice` | `dtype_preserving_reindex` | 软件分类 | `get m:instr_dtype_preserving/slice` |
| <a id="ath-fc981697cfd741"></a> `transpose` | `dtype_preserving_reindex` | 软件分类 | `get m:instr_dtype_preserving/transpose` |
