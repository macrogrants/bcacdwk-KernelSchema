# SASS 反汇编与性能判读

[编程目录](../README.md) › [sass](README.md)

按手头材料进入：有 cubin/PTX 按函数名和相对 PC 对齐走 E90001；有 NCU 报告按 action 绝对 PC 追源行走 E90002；区分指令类别与吞吐模型口径看 E90003；查 scoreboard 依赖与控制码看 E90004。

<a id="disassembly"></a>

## 指令位置、计数与依赖

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E90001 同一个 cubin 的哪个函数、哪个相对 PC 有 UTCOMMA.BLOCK16？](E90001-cubin-function-offsets.md) | 例 89，CUDA 13.1.115、sm_103a。单/双 CTA 两符号的首偏移 0xc080/0xf380，教学探针为 0xb0；另见 [LDGMC 与 STG 在两个 multimem 入口的偏移](E90001-cubin-function-offsets.md#multimem-functions)。 |
| [E90002 如何从 NCU action 的绝对 PC 定位源行？](E90002-absolute-pcs-and-line-information.md) | B300 SM103，采集 2025.4.0.0。0x100055df970 可映 LDGSTS、PTX 与源行，逐 PC 计数另查。 |
| [E90003 如何区分 B300 的 SASS 指令类别、模型数值和吞吐单位？](E90003-instruction-classes-and-throughput-units.md) | 按芯片、operand 与字段族查 FP4 的 4582/9164、FP64 的 1.1、tcgen05 INT8 空字段与物理分母；另见 [legacy IMMA 的独立实测](../../microbench/nvidia/b300/tensor/E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp)。 |
| [E90003 表 · SASS 分类与模型字段](E90003-instruction-model.tsv) | 100 行。按 scope、operand_or_field 找 model_value_and_units，保留缺值与字段给出的单位。 |
| [E90004 SASS wait mask 等哪个 scoreboard 槽，怎样对回生产指令？](E90004-instruction-dependencies-and-control-codes.md) | 限定同一函数与控制流，核 stall/yield、reuse 与依赖；动态周期须配对应运行窗。 |
