# 本地样例与输入

[GPU Wiki](../README.md) › [examples](README.md)

需要离线复算 Wiki 数值、验证地址/布局或核对 PTX/SASS 时从这里进入。先按所需环境选目录，进入后按页内命令运行。

| 目录 | 核对内容 | 运行环境 |
| --- | --- | --- |
| [访存 · E20002 / E21101 / E21103](memory/README.md) | 枚举 H100 的 sector、half-line 与 shared bank；4 B 索引环的依赖加载与周期 | 地址枚举只需 Python 3.9+；索引链可在 CPU 自检与离线反汇编，设备计时需 GPU |
| [发射与依赖 · E20001 / E20050](instructions/README.md) | SHFL 依赖链与多 warp 发射；B300 CREDUX/SMEM 五个配对工况 | 离线核 SASS 需 CUDA Toolkit 与 C++17，实测周期需对应 GPU |
| [算子输出 · E50001 / E50002 / E50004 / E70001](operators/README.md) | 用人工 A/B、sink、旧 C 或路由检查 GEMM、FMHA 与 MoE 输出 | Python 3.9+ 标准库（无需 GPU） |
| [CuTe 布局 · E60001](layout/README.md) | 枚举 SM103 例 89 的 scale 地址 · [Python 切片坐标与 setter 正反例](layout/README.md#slice) · [TMEM 普通与 pack 的列步长](layout/README.md#tmem-x8) | Python 3.9+ 标准库（无需 GPU） |
| [性能报告 · E40001 / E40002 / E40004 / E40005 / E40007 / E40017–E40019 / E90002](profiling/README.md) | 用本地 CSV/JSON/TSV 核五窗、带宽、分类阈值及校准/SDK 附表 | 本地复算只需 Python 3.9+ 标准库；读自己的 `.ncu-rep` 另需 NCU Report Interface（无需 GPU） |
| [PTX 与 SASS · E80001 / E80002 / E90001](disassembly/README.md) | 按同一 cubin 配对函数与相对 PC · [multimem 正反目标](disassembly/README.md#multimem) · [FP4 操作数](disassembly/README.md#fp4) · [TMEM x8 目标与七字反例](disassembly/README.md#tmem-x8-build) | 读随附 PTX/SASS 只需 Python 3.9+ 标准库；重建 cubin 另需支持 `sm_103a` 的 `ptxas` 和 `cuobjdump`（无需 GPU） |

CUDA 编译目标按实际设备选择。
