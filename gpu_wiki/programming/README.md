# 按语言、接口和指令层查编程资料

[GPU Wiki](../README.md) › [programming](README.md)

按当前实现所处的语言或指令层进入对应目录：

| 目录 | 覆盖范围与常用直达 |
| --- | --- |
| [CUDA C++ · E50001–E50032](cuda-cpp/README.md) | 张量 ABI、数值舍入、launch 几何、stream/同步、库准入与计时窗口。常用直达：[E50002 FMHA 的 out 与 LSE](cuda-cpp/E50002-fmha-normalization-and-outputs.md#contract) · [E50010 H20-3e 的 KDA 布局与 FLA 基线](cuda-cpp/E50010-attention-timing-windows.md#kda-decode-fla-layouts) · [E50012 green context 的 SM 与 cluster](cuda-cpp/E50012-occupancy-and-launch-geometry.md#green-partition) · [E50028 NMS 返回的索引空间](cuda-cpp/E50028-matrix-and-index-timings.md#nms-output-indices)。 |
| [CuTe C++ · E60001–E60021](cute-cpp/README.md) | shape/stride、copy atom、scale 布局、MMA 片段与 collective 流水。常用直达：[E60001 VS16 的 SFA/SFB 坐标](cute-cpp/E60001-blockscaled-scale-layout.md#scale-layout) · [E60008 SM103 例 89 的 AB / SF 流水](cute-cpp/E60008-pipeline-storage-and-wait.md#stages)。 |
| [CuTe DSL · E70001–E70013](cute-dsl/README.md) | Python/JIT 输入与目标、TMA/UMMA 流水、独立参考与算子对照。常用直达：[E70001 blockscaled 参考与目标验证](cute-dsl/E70001-blockscaled-gemm-reference.md) · [E70007 完整 slice 与带步长反例](cute-dsl/E70007-jit-targets-and-ffi-inputs.md#slice-canonicalization) · [E70010 双分母 RMSNorm 计时](cute-dsl/E70010-normalization-and-reduction-operators.md#rmsnorm-timing-windows)。 |
| [PTX · E80001–E80008](ptx/README.md) | 虚拟指令操作数、目标准入矩阵、异步搬运与 mbarrier 协议、TMEM 生命周期。常用直达：[E80001 K96 的 block16/block32](ptx/E80001-blockscaled-mma-operands.md) · [E80002 SM103 汇编目标矩阵](ptx/E80002-target-and-assembler-matrix.md) · [E80003 FP4x2 的两个源](ptx/E80003-async-bulk-copy-and-address-spaces.md#conversion) · [E80007 TMEM x8 与 pack](ptx/E80007-tensor-memory-allocation-and-completion.md#x8-fragment) · [E80007 M64 行标记读回与 lane 对齐](ptx/E80007-tensor-memory-allocation-and-completion.md#layout-f)。 |
| [SASS · E90001–E90004](sass/README.md) | 同 cubin 函数相对 PC 配对、NCU 绝对 PC 到源行映射、指令类别与控制码。常用直达：[E90001 例 89 的两个首偏移](sass/E90001-cubin-function-offsets.md#same-cubin) · [E90001 同函数的 LDGMC / STG](sass/E90001-cubin-function-offsets.md#multimem-functions)。 |

跨层追踪时，先从所用语言目录核接口、数值合同与流水，再下探 PTX 核指令拼写、目标门禁与同步协议，最后用 SASS 核实际 cubin 偏移。核对实际采集窗口的字节、stall 与源行，进入 [Nsight Compute 平台与采集版本](../profile/nsight-compute/README.md)；本地离线复算或重编，进入 [本地样例](../examples/README.md)。
