# E10011 RTX 3080 Laptop 的板型与已测负载

RTX 3080 Laptop 的 HGEMM 记录在 WSL2 上运行，以 64×64 warp tile、16 条 WMMA m16n16k16 与默认 Tensor Core cuBLAS 比较。实机的驱动、功率、时钟、显存容量和启用 SM 数未公布。

**这台移动卡的 HGEMM 对照确认了哪些板型与环境条件？**

<a id="identity"></a>

## 型号、设备与板型

LeetCUDA 的 HGEMM 记录给出的设备全名是 NVIDIA GeForce RTX 3080 Laptop，环境为 Windows WSL2。 它用 64×64 warp tile、16 条 WMMA m16n16k16 和 thread-block swizzle 与默认 Tensor Core cuBLAS 比较。 该记录未列驱动版本、板卡功率、实际时钟、显存容量或启用 SM 数。

<a id="workloads"></a>

## 已测负载

同项目在单独的 attention 输出中把设备写为 NVIDIA RTX 3080 Laptop。 D=64、B=1、H=8、N=8192、热身 1 次及测量 10 次时，共用 Q/K/V 的二级流水为 2.532172 ms、55.34 TFLOP/s。 这是作者按整次调用给出的算法速率。 HGEMM 的 WSL2 标注只关联它自己的运行。

## 相关实验与规格

[RTX 3080 Laptop 的 attention 与 GEMM 对照](../../microbench/nvidia/rtx-3080-laptop/E21401-attention-shape-pipeline-and-gemm-controls.md)
