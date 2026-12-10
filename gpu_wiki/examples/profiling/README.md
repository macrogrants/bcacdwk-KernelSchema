# 同一 action 的字节、五窗中位和逐 PC 采样

[样例目录](../README.md) › [profiling](README.md)

| 源文件或输入 | 关联条目、用途与先决条件 |
| --- | --- |
| [ncu_action.py](ncu_action.py) | E40001 / E40002 / E40005 / E40007 / E90002 · 同一 action 的带宽、五窗与 PC。默认 Python 3.9+ 标准库。历史工况按算子/case 查询；自备 CSV 是 capture/launch/ns。读取自己的二进制报告再加 NCU Report Interface。 |
| [windows.csv](windows.csv) | E40002 · 五窗算术的人工输入。每行一次 launch，容许同一 capture 有多个 launch。本例合计后中位 3.5 µs。 |
| [ncu_classifier.py](ncu_classifier.py) | E40004 · 从单次启动的指标得诊断标签。Python 3.9+ 标准库，给完整 metric 键及单位，默认可直接运行。 |
| [store_metrics.json](store_metrics.json) | E40004 · 存储字节阈值的人工输入。同一个 action 的 SM=20%、memory=40%、store=15 B/sector，预期 D-medium。 |
| [profile_denominators.py](profile_denominators.py) | E40017–E40019 · Python 3.9+ 标准库，直接使用 Wiki 附表求 bank 份额、MMA 事件均时、同核 stride 与转置耗时比。 |

<a id="run"></a>

在本目录运行以下命令，本地复算只需 Python 3.9+ 标准库；仅在读取自己的 `.ncu-rep` 二进制报告时需额外配置 Nsight Compute Python Report Interface（读已有报告无需 GPU）。两组 B300 单 action 与一张 L20D 的 200 工况五窗表来自真实采集；`windows.csv`、分类阈值输入与默认命令中的两个示意 PC 用于检验算法。

## 同次启动的 GB/s 和同一 case 的五窗中位

```sh
python3 ncu_action.py
python3 ncu_action.py --windows windows.csv
python3 ncu_action.py --case nvfp4_fused_moe 7
python3 ncu_action.py --case mxfp4_gemm 0
```

对 B300 的一次 LDGSTS，(17,226,318,080 B + 5,102,848 B) / 5,534,048 ns = 3113.710 GB/s。另一 4096³ BF16 persistent-2CTA GEMM 得 (43,549,696 B + 67,417,088 B) / 84,864 ns = 1307.584 GB/s。这里 1 B/ns = 1 十进制 GB/s。

用 `--case` 在[工况表](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv)中选择一行。MoE case 7 各窗 7 次发射，五窗中位数 133.152 µs。GEMM case 0 各发一次，中位数 9.920 µs。

人工例的 CSV 表头为 `capture,launch,ns`。每行是一套固定 case、输入、设备下的一次 launch，用 capture 内可唯一识别的 range/action 作为 launch 字段。同窗先相加，除 1000 转成 µs，再在五个总时长间取中位。A 至 E 依次得到 3.5、4、1、3、5 µs，中位 3.5 µs。重复 (capture,launch)、少于或多于五窗、缺时长、NaN 及负数都产生输入错误。这个加和统计 kernel duration；若并发 launch 实际重叠，用设备时间轴首尾相减得到的墙钟耗时可能不同。

[主机计算和报告读取程序](ncu_action.py) · [五窗输入](windows.csv) · [E40001 GEMM action](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md) · [E40005 LDGSTS action](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40005-async-copy-traffic-by-launch.md) · [E40002 L20D 的五窗结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md)

## 用自己的报告读取静态映射或原始采样

- **人工样例与分母口径：** 默认命令也演示人工 action 中两个**绝对** PC：样本计数 `(2,5,3)` 的关联 ID 依次为 `(0x1400000a0, 0x140000090, 0x1400000a0)`，同址合并后各得 5，占本动作 **long scoreboard 这一个 reason 的 10 次命中**各 50%。分母仅含该指标的原始样本，不能推出两处 PC 各占总运行时间的一半；真实报告按样本数最多展示五个 PC，分母仍含其余 PC。
- **允许的输入指标：** 程序只接收 `smsp__pcsamp_warps_issue_stalled_long_scoreboard` 的原始整型 warp 计数及其自带 IDs；aggregate bytes、launch ID、归一化比率均不能代入。

读取自己的二进制报告要使用 Nsight Compute 的 Python Report Interface。下面用 2025.4.1 安装目录的 SDK 样例；按本机安装位置设置 NCU_HOME。可从 NCU 的报告视图选 range、action 以及此 action 的绝对 PC。读已有报告无需 GPU；用真机另采时还需驱动、计数权限和实际 workload。

```sh
NCU_HOME='/opt/nvidia/nsight-compute/2025.4.1'
REPORT="$NCU_HOME/extras/samples/instructionMix/sobelFloat.ncu-rep"
PYTHONPATH="$NCU_HOME/extras/python" python3 ncu_action.py "$REPORT" --range-index 0 --action-index 0
```

在这个 SDK 样例中，Sobel 的原始计数共 372，5 个 PC 有命中。其中 0x7ff17525d470 得 274/372=73.7%。在同一命令末尾加 `--pc 0x7ff17525d470` 可查该位置可取的 SASS、PTX 和源行。换自己的报告时设置 `REPORT` 为其路径，并换相应的索引和地址。B300 的 LDGSTS 公开记录中，0x100055df970 对应 LDGSTS.E.BYPASS.128、16 B cp.async 和 ldgsts.cu 第 20 行，报告中缺相应 stall 采样。cuobjdump 的 0xb0 以教学函数入口为零，不能用于查询这份报告。重汇编同名 kernel 后必须回到其自身的 action 定位。

[E40007 相关 ID 与绝对 PC](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40007-pc-correlation-and-source-lines.md) · [E90002 源行映射](../../programming/sass/E90002-absolute-pcs-and-line-information.md)

## 单次启动的哪些值触发分类

```sh
python3 ncu_classifier.py
python3 ncu_classifier.py store_metrics.json
```

给一个 JSON 对象，键为同一 launch 的完整 NCU metric 名，值为 raw 数值或数值字符串。百分数写 20 表示 20%，store ratio 的单位是 B/sector。atomic sectors、reduction sectors、local loads、local stores 四项计数缺失时按零处理；其他键缺失保持未知。输入程序也将无法解析、布尔值与非有限值当缺项。

仓内输入含 SM=20%、综合 memory=40%、store=15 B/sector，得到 `[["D", "medium"]]`。把 15 改为 16，就得到 `[["_mem", "medium"]]`。在 SM 和 memory 相同条件下，load sectors/requests>5、低 store B/sector、long scoreboard>3、short scoreboard>2 的 C/D/E/H 中任何一项命中都抑制后备标签。long scoreboard=2.5 且 DRAM read=40% 给 M-medium 和 _mem-medium。标签只指向值得核验的读写、依赖或占用情况，硬件原因还要同输入对照。

[指标与分类程序](ncu_classifier.py) · [单 action 的人工指标](store_metrics.json) · [E40004 全部阈值、缺项与诊断](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40004-metric-thresholds-and-missing-values.md)

## 用已发布数据复算 bank 与工作量

在本目录运行 `python3 profile_denominators.py`，将从四份 TSV 得到 0.07610%、1,551,892,480,000 FLOP（event 约 2.912 ms，NCU 2.922176 ms）、B300 shared stride 32/1 耗时比 29.49× 和 A4500 transpose 1.424×。环境只需 Python 标准库，原始 NCU 安装与 GPU 都可省。[B300 的校准与 launch 表](../../profile/nsight-compute/nvidia-sm103/2026.1/README.md) · [RTX A4500 表](../../profile/nsight-compute/nvidia-sm86/2023.3.0.0/README.md)
