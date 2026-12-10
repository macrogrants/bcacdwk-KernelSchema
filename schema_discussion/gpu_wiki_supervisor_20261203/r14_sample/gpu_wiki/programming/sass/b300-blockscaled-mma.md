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
