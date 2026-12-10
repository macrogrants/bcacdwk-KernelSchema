# B300 · 占用率参数扫描与原实例

这批报告均采自同一公开研究，collector 2025.4.0.0、importer 2025.4.1.0。C1/C2/C3 指三个独立 campaign，G 指 GEMM 或校准部分；相同编号在不同 campaign 中仍是不同 action。链接可打开对应报告 SHA、函数及输入。

<a id="launch-occupancy-per-barrier-count-field"></a>

## `launch__occupancy_per_barrier_count`

有关 barrier count 的占用率参数扫描。raw 标量没有 occupancy 百分比单位；应从原 report 对象的逐实例输入/输出读整条阶梯，不能把表中的无单位编码当成可驻留 warp 或 CTA 数。

本批 34 个 action 均返回这个结构列。请在原报告的 Occupancy 视图或 Report API 检查与参数点相联的实例。

<a id="launch-occupancy-per-block-size-field"></a>

## `launch__occupancy_per_block_size`

有关 block size 的占用率参数扫描。raw 标量没有 occupancy 百分比单位；应从原 report 对象的逐实例输入/输出读整条阶梯，不能把表中的无单位编码当成可驻留 warp 或 CTA 数。

本批 34 个 action 均返回这个结构列。请在原报告的 Occupancy 视图或 Report API 检查与参数点相联的实例。

<a id="launch-occupancy-per-cluster-size-field"></a>

## `launch__occupancy_per_cluster_size`

有关 cluster size 的占用率参数扫描。raw 标量没有 occupancy 百分比单位；应从原 report 对象的逐实例输入/输出读整条阶梯，不能把表中的无单位编码当成可驻留 warp 或 CTA 数。

本批 34 个 action 均返回这个结构列。请在原报告的 Occupancy 视图或 Report API 检查与参数点相联的实例。

<a id="launch-occupancy-per-register-count-field"></a>

## `launch__occupancy_per_register_count`

有关 register count 的占用率参数扫描。raw 标量没有 occupancy 百分比单位；应从原 report 对象的逐实例输入/输出读整条阶梯，不能把表中的无单位编码当成可驻留 warp 或 CTA 数。

本批 34 个 action 均返回这个结构列。请在原报告的 Occupancy 视图或 Report API 检查与参数点相联的实例。

<a id="launch-occupancy-per-shared-mem-size-field"></a>

## `launch__occupancy_per_shared_mem_size`

有关 shared mem size 的占用率参数扫描。raw 标量没有 occupancy 百分比单位；应从原 report 对象的逐实例输入/输出读整条阶梯，不能把表中的无单位编码当成可驻留 warp 或 CTA 数。

本批 34 个 action 均返回这个结构列。请在原报告的 Occupancy 视图或 Report API 检查与参数点相联的实例。

[返回B300 专题](b300-bf16-gemm.md#metrics) · [GPU Wiki 目录](../../../../README.md)
