# E21501 MI300X 的 dispatch、ATT 与计数器采集

MI300X/gfx942、ROCm 7.0.1、rocprofv3 1.0.0 的 GDR kernel 中，一条 buffer_load_dwordx4 有 hit=2352、stall=507076。ATT 的该指令样本、PMC 计数和 dispatch 墙钟属于不同口径。

**怎样区分系统 trace、ATT、PMC、导出与配置缓冲区？**

<a id="att-hit-stall"></a>

## 同一条 MI300X 指令的 HIT 与 STALL 是什么来源？

原报告在章首标注环境为 ROCm 7.0.1、MI300X/gfx942、rocprofv3 1.0.0。在 `chunk_gated_delta_rule_fwd_kernel_h_blockdim64` 的摘录中，源码行 280 的 `buffer_load_dwordx4` 记为 `hit=2352`、`stall=507076`，行 290 的 `dwordx2` 为 `2352/440816`，行 275 的 `dwordx4` 为 `2352/373356`。这两列来自原 trace 导出，不能仅凭源码行标签换算成纳秒，也不能单独判定缺少哪条预取。原始二进制 trace 与对应 decoder 是否可用需另行核对。

<a id="profiler-buffer"></a>

## rocprof 说明的 1 GB 和 64 KB 能否当作 GPU 容量？

这两个数值出自 rocprofv3 的 Perfetto Integration 段落，紧跟 `--sys-trace -f pftrace`、`--perfetto-buffer-size 2097152` 和 `--perfetto-buffer-fill-policy ring_buffer` 示例。原说明称 Perfetto trace buffer 默认 1 GB、该采集器的共享缓冲默认 64 KB，system backend 另需 `traced` daemon。实际默认值须按本机 rocprofv3 版本核对；它们是宿主侧采集缓冲，不属于 GPU 的 HBM 总量或工作组可用 LDS。

<a id="tool-versions"></a>

## 工具说明中的版本和已观测 trace 如何分开？

MI300X/gfx942 的指令级说明标注 ROCm 7.0.1、rocprofv3 1.0.0；CDNA4/gfx950 的另一份指南更新于 2026-03-28，该更新日期不能作为另一份 trace 的版本依据。AMD 通用入口通过 `/opt/rocm/bin/rocprofv3` 执行应用 tracing 或计数器采集，ATT 指令解码另需版本匹配的 decoder。原多平台工具说明中的 Hopper 条目只列出 CUDA 12.x、SM90 及 H20/H100/H200 作为目标环境，未附对应实测报告的工具版本。

<a id="static-export"></a>

## 导出 AMDGCN、MLIR 与运行时性能数据

原示例用 `AMDGCN_ENABLE_DUMP=1` 导出 ISA 文本、用 `MLIR_ENABLE_DUMP=1` 导出 IR；内存调试则通过 `HSA_TOOLS_LIB` 指向 `librocm-debug-agent.so.2`、设置 `HSA_ENABLE_DEBUG=1`，并以 `-ggdb -O0` 构建。调试构建的指令和耗时不同于优化产物，这些开关也不会自行生成 rocprofv3 计数器或 ATT 报告。实际版本、动态库路径与运行输出须与本机环境核对。

<a id="dispatch-selection"></a>

## 选择同一次 dispatch 与采集工具

在 ROCm 主机上，把 `APP` 设为待采集的可执行文件路径，把 `DECODER_DIR` 设为包含兼容 ATT 解码库的目录。解码器选项放在独立的 `--` 之前，应用程序及其参数放在之后。

```sh
rocprofv3 --att --att-library-path "$DECODER_DIR" -- "$APP"
```

下表给出其他 `rocprofv3` 参数组合。`JOB` 表示采集任务配置文件，`COUNTERS` 表示自定义事件定义文件，`PID` 表示已有进程的数字 ID。

| 问题 | 参数或示例 | 输出的范围 |
| --- | --- | --- |
| 采集指令轨迹 | 用上例选解码器；若用 job 限定 dispatch，可在 `--` 前添加 `-i "$JOB"` | ATT 记录须与解码库版本及本次 HSACO 匹配。若目标是 Python 脚本，将程序部分换成 `-- python3 "$SCRIPT"`，SCRIPT 为脚本路径。 |
| 计数器是否可用 | `--list-avail`；用 `--extra-counters "$COUNTERS"` 加载自定义事件 | 可列出可用事件；计数需要选择事件并执行相应 kernel。 |
| 取指定窗口的计数 | `--kernel-iteration-range 5-10 --pmc SQ_LDS_BANK_CONFLICT -- ./app` | 按指定迭代窗口统计。其他曾用事件包括 SQ_INSTS_VMEM_RD、SQ_INSTS_VMEM_WR、SPI_RA_VGPR_SGPR_FULL_CSN 和 TCP_TCC_MISS。用 `-d` 选择输出目录。 |
| 对齐系统与 kernel 时间窗 | `--runtime-trace --output-format csv -- ./app`；附加已有进程用 `--attach "$PID" --sys-trace` 或 `-p "$PID" --kernel-trace` | CSV 内分别读取运行时调用、系统时间线或指定 dispatch。 |
| 定位 PC 采样 | `--pc-sampling-beta-enabled --pc-sampling-unit time --pc-sampling-method host_trap --pc-sampling-interval 1000 -- ./app` | 样本的单位、方法和间隔决定 PC 命中数的含义。 |

<a id="att-and-pmc"></a>

## ATT 与 PMC 应在同一 YAML 里合并成一次测量吗？

该 MI300X 资料对应 ROCm 7.0.1、rocprofv3 1.0.0。分开采集更稳妥：

- **不要把两个 YAML job 当作同一次执行：** 两个 YAML job 可能各自重跑整个脚本，不能视作对同一次内核发射同时采集。原例中的相对 `output_directory` 也依赖当前工作目录。
- **先单独采 ATT，再单独采 PMC：** ATT 需要可加载的 decoder 动态库和匹配的 AQL Profile，需检查 `LD_LIBRARY_PATH` 与 `--att-library-path`，并将内核源码、对应 HSACO 与 shader data 配对。PMC 则另行采集 `SQ_LDS_BANK_CONFLICT`、VMEM 读写与 SPI 资源计数，同时记清运行轮次、采样范围与字段单位。
- **排障边界：** 遇到 `INVALID_SHADER_DATA` 或在 Bazel 等隔离环境运行失败时，先核对 AQL/decoder 版本、传入 worker 的动态库与可见 GPU，并保留原始退出错误；命令示例本身不是采集产物。

<a id="trace-identity"></a>

## 系统 trace、PMC、ATT 与 NCU 的采集范围

`rocprofv3` 的 `--hip-trace` / `--sys-trace` 记录 API 或系统时间线，`--pmc` 请求 `SQ_LDS_BANK_CONFLICT` 等硬件事件，ATT 的原始二进制还需版本匹配的 decoder。原说明提到 `--stats` 的默认输出与旧版 `rocprof` 的 kernel 统计不同，使用前需检查导出内容是逐 dispatch 明细还是汇总值。参考表列出 CSV、JSON、pftrace、OTF2、rocpd 及 Perfetto UI 等格式；NVIDIA 侧的 kernel 报告则是 `.ncu-rep` 或导出的 CSV，系统级时间线另用 Nsight Systems 查看。跨工具的同名字段和时间单位不可直接合并。

## 相关实验与规格

[MI300X 的硬件规格与适用条件](../../../hardware/amd/E10018-mi300x-hardware-specifications.md)
