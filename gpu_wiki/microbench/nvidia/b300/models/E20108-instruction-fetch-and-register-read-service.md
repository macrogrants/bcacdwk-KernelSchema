# E20108 指令取指与寄存器读模型

指令取指模型的连续 L1 指令流字段为 18.384151785714284 cycles/line。每行服务时间、寄存器读端口与算术操作结果可用的时延各自计量。

**取指或操作数读服务的守卫、吞吐与占位如何判断？**

<a id="field-status"></a>

## 字段等级与未测项

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| instruction.fetch：capacity_l1_bytes | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| instruction.fetch：launch_prefetch_bytes, sharing | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。条件：samples 作者的运行产物，SASS 检查 |
| instruction.fetch：stream_cold_cycles_per_line, stream_l1_cycles_per_line, stream_l2_cycles_per_line | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。条件：samples 作者的运行产物，SASS 检查 |
| instruction.fetch：capacity_l0_bytes, l0_ways | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| instruction.fetch：fetch_parallelism | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| instruction.fetch：launch_prefetch_bytes, sharing | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.fetch：launch_first_line_cycles，kernel.lifecycle：exit_branch_resolve_cycles, exit_drain_tail_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| register_file.operand_read：enabled, queue_entries, read_latency_cycles, reads_per_cycle | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.fetch：gcc_cycles_per_line, launch_stream_cycles_per_line | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |

**发布模型的守卫、字段与适用范围**

| 模型字段 | 字段性质 |
| --- | --- |
| instruction.fetch：prefetch_depth_lines | 模型结构约定 |
| instruction.fetch：enabled | 模型结构约定 |
| instruction.fetch：line_bytes | 模型结构约定 |

<a id="instruction-fetch"></a>

## 指令取指服务模型（instruction.fetch）

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| instruction.fetch.root | enabled = 1 | 结构约定 |
| instruction.fetch.root | line_bytes = 128 | 结构约定 |
| instruction.fetch.root | prefetch_depth_lines = 4 | 结构约定 |
| instruction.fetch.root | capacity_l0_bytes = 32768 | 发布模型值，来源按字段登记 |
| instruction.fetch.root | capacity_l1_bytes = 114688 | 发布模型值，来源按字段登记 |
| instruction.fetch.root | stream_l1_cycles_per_line = 18.384151785714284 | 发布模型值，来源按字段登记 |
| instruction.fetch.root | stream_l2_cycles_per_line = 49.248088968211206 | 发布模型值，来源按字段登记 |
| instruction.fetch.root | stream_cold_cycles_per_line = 142.57037421094384 | 发布模型值，来源按字段登记 |
| instruction.fetch.root | launch_prefetch_bytes = 65536 | 发布模型值，来源按字段登记 |
| instruction.fetch.root | sharing = 0 | configuration/classification |
| instruction.fetch.root | fetch_parallelism = 8 | 发布模型值，来源按字段登记 |
| instruction.fetch.root | l0_ways = 4 | 发布模型值，来源按字段登记 |
| instruction.fetch.root | launch_first_line_cycles = 546.3 cycles | 发布模型值，来源按字段登记 |
| instruction.fetch.root | launch_stream_cycles_per_line = 3.75 | 发布模型值，来源按字段登记 |
| instruction.fetch.root | gcc_cycles_per_line = 1.0 | 发布模型值，来源按字段登记 |

<a id="register-file-operand-read"></a>

## 寄存器文件操作数读模型（register_file.operand_read）

守卫和坐标：smsp。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| register_file.operand_read.root | collector = 5 | configuration/classification |
| register_file.operand_read.root | enabled = 1 | configuration/classification |
| register_file.operand_read.root | queue_entries = 6 | 发布模型值，来源按字段登记 |
| register_file.operand_read.root | read_latency_cycles = 5 cycles | 发布模型值，来源按字段登记 |
| register_file.operand_read.root | reads_per_cycle = 1 | 发布模型值，来源按字段登记 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
