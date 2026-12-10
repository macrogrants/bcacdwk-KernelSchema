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

[一次部署的原设备字段](../../../../hardware/nvidia/B300_hardware_datasheet.md#identity)。448ab852 原 case CSV/JSON 的 CC 和原名；具体 OEM SKU 未解，公开板型不能代填。

<a id="missing-metrics"></a>

## 如果我要判断 DRAM 是不是瓶颈

这张表有时长、`launch__registers_per_thread`（`register/thread`）和 `launch__shared_mem_per_block_allocated`（`byte/block`）。回查表头，缺 `dram__bytes_read.sum`、`dram__bytes_write.sum` 和 `sm__throughput.avg.pct_of_peak_sustained_elapsed`。原记录能确认计时、launch 资源与输入合同；它没有给此 case 的 DRAM 带宽或计算利用率。

要回答 DRAM 流量问题，先在具备同一目标、原执行环境和计数权限的机器查询支持的指标。对原候选、输入、输出校验与缓存协议，固定一次匹配的 launch，补采 `dram__bytes_read.sum,dram__bytes_write.sum,gpu__time_duration.sum`。对 case 0 限定 NVTX push/pop `aka_capture_0/` 以及 `mxf4_gemm_kernel`，预期恰一条 launch；记录 NCU 版本、pass 数和单位。用同窗的 `(读 byte + 写 byte)/ns` 求十进制 GB/s，并和具体形状的预期流量及重复计时一起解释。可以先在另一份公开 BF16 报告里完整练习这一诊断。[公开的四次 BF16 launch](../2025.4.0.0/b300-bf16-gemm.md#gemm-hot) · [NCU 2025.4 的指标命名、后缀和单位](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-naming-conventions)

[按工具回目录](../../../../README.md#by-tool)

<a id="other-operators"></a>

## 其余算子怎样判断有没有测窗

同批 44 题中 20 题证书、候选树与 NCU 同树，共 200 张 case CSV、1000 窗、1900 launch。505 个窗各一个 kernel，495 个窗有 2–7 个，窗口总数用各 kernel 时长求和；端到端耗时还要时间线。其余 22 题 sampled、2 题 performance waiver，另批四题各查自己的 validation 和 production adapter。

同一算子可按该题原 case CSV 回查同树计时。[bf16_grouped_gemm_masked](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#bf16-grouped-gemm-masked)

同一算子可按该题原 case CSV 回查同树计时。[bf16_nvfp4_gemm](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#bf16-nvfp4-gemm)

同一算子可按该题原 case CSV 回查同树计时。[dual_cache_latent_bf16](../../../../programming/cuda-cpp/attention-cache-contracts.md#dual-cache-latent-bf16)

同一算子可按该题原 case CSV 回查同树计时。[fmha_bf16](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-bf16)

同一算子可按该题原 case CSV 回查同树计时。[fmha_bf16_fp8](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-bf16-fp8)

同一算子可按该题原 case CSV 回查同树计时。[fmha_fp8](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-fp8)

同一算子可按该题原 case CSV 回查同树计时。[fmha_fp8_per_token_head](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-fp8-per-token-head)

同一算子可按该题原 case CSV 回查同树计时。[fmha_mxfp8_qkv](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-mxfp8-qkv)

同一算子可按该题原 case CSV 回查同树计时。[fp8_mxfp4_grouped_gemm_masked](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#fp8-mxfp4-grouped-gemm-masked)

同一算子可按该题原 case CSV 回查同树计时。[fp8_scaled_fused_moe](../../../../programming/cuda-cpp/moe-routing-and-combine.md#fp8-scaled-fused-moe)

同一算子可按该题原 case CSV 回查同树计时。[fp8_scaled_grouped_gemm](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#fp8-scaled-grouped-gemm)

同一算子可按该题原 case CSV 回查同树计时。[gdn_conv_mtp_bf16_state_bf16](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-conv-mtp-bf16-state-bf16)

同一算子可按该题原 case CSV 回查同树计时。[gdn_decode_core_bf16_state_fp32](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-decode-core-bf16-state-fp32)

同一算子可按该题原 case CSV 回查同树计时。[gdn_postconv_mtp_bf16_state_bf16](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-postconv-mtp-bf16-state-bf16)

同一算子可按该题原 case CSV 回查同树计时。[gdn_prefill_bf16_state_bf16](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-prefill-bf16-state-bf16)

同一算子可按该题原 case CSV 回查同树计时。[mla_expanded_bf16](../../../../programming/cuda-cpp/attention-cache-contracts.md#mla-expanded-bf16)

同一算子可按该题原 case CSV 回查同树计时。[mla_expanded_fp8](../../../../programming/cuda-cpp/attention-cache-contracts.md#mla-expanded-fp8)

同一算子可按该题原 case CSV 回查同树计时。[mxfp8_gemm](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#mxfp8-gemm)

同一算子可按该题原 case CSV 回查同树计时。[nvfp4_fused_moe](../../../../programming/cuda-cpp/moe-routing-and-combine.md#nvfp4-fused-moe)

[逐算子核对 case 的 CSV 窗与 launch 数](l20d-capture-accounting.md)。

<a id="kernel-name-decoding"></a>

## 同名与名字中暗示的 tile 如何复核

ATH 的 nvJet 命名笔记是作者解码 precision/tile/CGA/布局的方法。逐字段与实际 launch 的 grid、block、cluster 和数据合同核对。GB200 的峰值章限原卡；本例的 kernel 名为 mxf4_gemm_kernel。

[2025.4 归档的 launch 过滤与采集语义](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#profile)

[返回 GPU Wiki 目录](../../../../README.md#by-tool)

原权限内可用 ATH 的 `get p:data/knowledge/nvjet-kernel-naming.md` 对照名字。作者示例 `nvjet_sm90_hsh_256x160_64x4_2x1` 的前缀给 SM90、FP16 输入/FP32 累加、M/N tile 256×160、K tile 64、四次迭代以及 2×1 CTA 组。编码表中的 hhh、bsh、qsh、rsh、ish、dsd 分别对应 FP16→FP16、BF16→FP32、FP8→FP32、NVFP4→FP32、INT8→INT32、FP64→FP64。这里的“→”表示输入到累加器类型。公开 B300 BF16 的 nvJet 名使用 `tss`、`tst` 等其他字段；上述旧表未给它们的解释，本次 BF16 类型已由实际调用证实。

若按这种整组发射模型估算边界浪费，先沿 M 取 ceil(M/tile_M)，再把 tile 数向上对齐到 CGA_M 的倍数，N 同理。举例设 M=513、N=160、K 已对齐，tile=(256,160)、CGA=(2,1)，M 向上占四个 tile，覆盖 1024 行，N 正好覆盖一列 tile；名义 tile 工作相对有效问题高约 99.6%。原注记在 GB200 的指定实验报 N≥4096 且对齐时平均 2–3%，N<512 可超过 50%。它还分别标注 FP16 模型约 2,500 TFLOPS、NVFP4 对 BF16 的实测 6.10 倍。将这些数用于 B300 之前需要本型号的函数与输入重测。
