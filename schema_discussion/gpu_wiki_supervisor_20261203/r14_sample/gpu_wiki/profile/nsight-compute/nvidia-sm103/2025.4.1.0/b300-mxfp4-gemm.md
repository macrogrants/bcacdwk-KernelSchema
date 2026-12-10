# Nsight Compute 2025.4.1.0 · 从 L20D MXFP4 的 case 找到一次 launch

<a id="launch"></a>

## 在原有权读取的包内对上 case、capture 和单位

原样本以 CSV 与 JSON 保存。KernelSchema 提交为 `448ab852500e244b07dff024418c27e6d097f320`，算子目录为 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/`。先按编程页核同一候选，再从 `performance/ncu/result.json` 读 `environment.name`、`build_target`、`ncu`，分别是 NVIDIA L20D、10.3a、2025.4.1.0。CSV 的 `device__attribute_display_name` 和 `CC` 核设备原名与 10.3。原包没有这次运行的二进制 Session、cubin 或行表。[同一树的正确性记录](../../../../programming/cuda-cpp/b300-mxfp4-gemm.md#dispatch) · [卡型及可辨认的范围](../../../../hardware/nvidia/B300_hardware_datasheet.md#identity)

在 `performance/ncu/0.csv` 第 4 行找表头、第 5 行找单位，第 6 行的 NVTX push/pop 范围为 `aka_capture_0`，kernel 为 `mxf4_gemm_kernel`。同一行携带 `Process ID`、`ID`、`Context`、`Stream`、`Grid Size` 和 `Block Size`。读单位为 `ns` 的 `gpu__time_duration.sum`，除以 1000，与 `result.json` 的 `shapes["0"].kernels[0][0].duration_us` 对照。原 protocol 在采集窗外重放输入、预热并驱逐 L2。每个计时结果只跟自己的 case、范围和 kernel 配对。

在获准读取此提交的 KernelSchema 仓根执行下面的 Python 3 核查。它打印各 case 每个窗口匹配的 launch 数。具体维度、输入、用时及部署标识留在原包。原授权环境内，循环的 `us` 是本窗逐 kernel 的 µs，`sum(us)` 是本窗累计 µs。

```python
import csv
import io
import json
import re
import subprocess
from decimal import Decimal

revision = "448ab852500e244b07dff024418c27e6d097f320"
prefix = "kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/"

def original(name):
    return subprocess.check_output(["git", "show", f"{revision}:{prefix}{name}"], text=True)

results = json.loads(original("result.json"), parse_float=Decimal)
key = "gpu__time_duration.sum"
for case in ("0", "2"):
    rows = csv.reader(io.StringIO(original(f"{case}.csv")))
    header = next(row for row in rows if "Kernel Name" in row and "ID" in row)
    assert next(rows)[header.index(key)] == "ns"
    records = [dict(zip(header, row)) for row in rows]
    nvtx = next(col for col in header if "Push/Pop_Range" in col)
    shape = results["shapes"][case]
    counts = []
    for i, kernels in enumerate(shape["kernels"]):
        window = [r for r in records if re.search(rf"\baka_capture_{i}\b", r[nvtx])]
        assert [r["Kernel Name"] for r in window] == [k["name"] for k in kernels]
        us = [Decimal(r[key].replace(",", "")) / 1000 for r in window]
        assert all(abs(t - k["duration_us"]) < Decimal("1e-9") for t, k in zip(us, kernels))
        assert abs(sum(us) - shape["samples_us"][i]) < Decimal("1e-9")
        counts.append(len(window))
    print(case, counts)
```

JSON 的 kernel 时长与多 kernel 求和可能带浮点表示尾数，核查采用 1e−9 µs 的绝对舍入容差。case 0 的五个窗口各一条 launch，五次都能逐个对上。case 2 的五个窗口各两条，首窗需相加 CSV 第 6 和第 7 行。该样本描述各 kernel 设备时长的累加。要计算有重叠执行或 host 间隙时的端到端 elapsed，需要同一调用的时间线。

<a id="missing-metrics"></a>

## 如果我要判断 DRAM 是不是瓶颈

这张表有时长、`launch__registers_per_thread`（`register/thread`）和 `launch__shared_mem_per_block_allocated`（`byte/block`）。回查表头，缺 `dram__bytes_read.sum`、`dram__bytes_write.sum` 和 `sm__throughput.avg.pct_of_peak_sustained_elapsed`。原记录能确认计时、launch 资源与输入合同；它没有给此 case 的 DRAM 带宽或计算利用率。

要回答 DRAM 流量问题，先在具备同一目标、原执行环境和计数权限的机器查询支持的指标。对原候选、输入、输出校验与缓存协议，固定一次匹配的 launch，补采 `dram__bytes_read.sum,dram__bytes_write.sum,gpu__time_duration.sum`。对 case 0 限定 NVTX push/pop `aka_capture_0/` 以及 `mxf4_gemm_kernel`，预期恰一条 launch；记录 NCU 版本、pass 数和单位。用同窗的 `(读 byte + 写 byte)/ns` 求十进制 GB/s，并和具体形状的预期流量及重复计时一起解释。可以先在另一份公开 BF16 报告里完整练习这一诊断。[公开的四次 BF16 launch](../2025.4.0.0/b300-bf16-gemm.md#gemm-hot) · [NCU 2025.4 的指标命名、后缀和单位](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-naming-conventions)

[按工具回目录](../../../../README.md#by-tool)
