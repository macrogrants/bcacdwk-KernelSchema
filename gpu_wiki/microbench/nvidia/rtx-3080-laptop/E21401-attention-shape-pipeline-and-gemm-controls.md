# E21401 RTX 3080 Laptop 的 attention 与 GEMM 对照

RTX 3080 Laptop 的 D=64、N=8192、B=1，共用 Q/K/V 的一级→二级流水，在 H=8 时为 2.551699→2.532172 ms，在 H=48 时为 17.338157→17.652464 ms。加深一级带来的变化取决于同形状的复用和线程分工。

**为什么增一级流水对 H=8 与 H=48 的同一实现得到不同方向？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

在 D=64、H=8 下，普通 `split-Q` 从一级流水加深到二级由 3.462291 变为 3.658915 ms，而 Q/K/V 共用 shared memory 时由 2.551699 降为 2.532172 ms；但在 H=48 下，共用 Q/K/V 的二级流水反而从 17.338157 升至 17.652464 ms。加深流水的收益取决于线程分工与片上复用。注意原件 D=512 段的标题写 `H=48`，而命令和打印配置均为 `H=8`。

作者采用 FP16 输入，热身 1 次后连续执行 10 次，以 GPU 同步包住主机 wall time 再除以迭代数。表中 TFLOP/s 按 shape 与 wall time 计算：默认分子包含 `QKᵀ`、缩放、safe softmax 与 `PV`（脚本另有只计两次矩阵乘的选项）。打印输出仅展示开头两个与最末一个元素，数值校验仍需另指定参考实现与误差范围。

<a id="b-1-h-8-n-8192-d-64"></a>

## B=1, H=8, N=8192, D=64

| 实现与 stage | 平均 ms | TFLOP/s |
| --- | --- | --- |
| torch(unfused) | 20.999861 | 6.67 |
| mma(split-kv+stage1) | 5.120730 | 27.36 |
| mma(split-kv+stage2) | 5.004287 | 28.00 |
| mma(split-q+stage1) | 3.462291 | 40.47 |
| mma(split-q+stage2) | 3.658915 | 38.30 |
| mma(split-q+share-qkv+stage1) | 2.551699 | 54.91 |
| mma(split-q+share-qkv+stage2) | 2.532172 | 55.34 |
| mma(split-q+share-kv+stage1) | 2.776575 | 50.46 |
| mma(split-q+share-kv+stage2) | 2.596927 | 53.96 |
| (flash) | 3.776550 | 37.10 |

<a id="b-1-h-48-n-8192-d-64"></a>

## B=1, H=48, N=8192, D=64

| 实现与 stage | 平均 ms | TFLOP/s |
| --- | --- | --- |
| torch(unfused) | 1708.712411 | 0.49 |
| mma(split-kv+stage1) | 32.308507 | 26.02 |
| mma(split-kv+stage2) | 31.260324 | 26.89 |
| mma(split-q+stage1) | 23.505139 | 35.77 |
| mma(split-q+stage2) | 24.225831 | 34.70 |
| mma(split-q+share-qkv+stage1) | 17.338157 | 48.49 |
| mma(split-q+share-qkv+stage2) | 17.652464 | 47.63 |
| mma(split-q+share-kv+stage1) | 18.073559 | 46.52 |
| mma(split-q+share-kv+stage2) | 17.378855 | 48.38 |
| (flash) | 22.468138 | 37.42 |

<a id="b-1-h-8-n-8192-d-512"></a>

## B=1, H=8, N=8192, D=512

| 实现与 stage | 平均 ms | TFLOP/s |
| --- | --- | --- |
| mma(split-q+tiling-qk+stage1) | 48.775554 | 22.60 |
| mma(split-q+tiling-qk+stage2) | 47.503424 | 23.20 |
| (sdpa) | 66.486573 | 16.58 |

<a id="leet-attention-shapes"></a>

## 按 B、H、N、D 读取 attention 速率

下表保留作者按 GPU 栏给出的整数量级，只有形状与实现都相符时才可与同一作者的详细计时对照。

| 形状 (B,H,N,D) | 实现 | TFLOP/s |
| --- | --- | --- |
| (1,8,8192,64) | FlashAttention-2 | 37 |
| (1,8,8192,64) | share-qkv+stage2 | 55 |
| (1,48,8192,64) | FlashAttention-2 | 37 |
| (1,48,8192,64) | share-qkv+stage2 | 48 |
| (1,48,8192,512) | SDPA(EFFICIENT ATTENTION) | 16 |
| (1,48,8192,512) | ffpa-attn-mma | 39 |

<a id="leet-hgemm"></a>

## 同卡 HGEMM 的选择随 shape 怎样变化？

Windows WSL2、RTX 3080 Laptop 的示例使用 `mma4x4_warp4x4`、64×64 warp tile、16 次 WMMA `m16n16k16` 与 thread-block swizzle。作者称多数 shape 接近或超过默认 Tensor Core cuBLAS（设置 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`），图外未附逐点时长。

<a id="leet-hgemm-summary"></a>

## 同一板型上的 HGEMM 与 cuBLAS 比值

项目概览将 L20、RTX 4090 与 RTX 3080 Laptop 一并概括为相对默认 Tensor Core cuBLAS 约 98%–100%；各卡同一修订的详细测试各有不同区间与 shape 依赖，L20 的 WMMA/MMA/CuTe 读数和 RTX 4090 的尺寸条件须分别回查对应设备条目。

## 相关实验与规格

[RTX 3080 Laptop 的板型与已测负载](../../../hardware/nvidia/E10011-rtx-3080-laptop-hardware-specifications.md) · [attention 后端选择和 split-KV 合并](../../../programming/cuda-cpp/E50008-attention-backends-and-split-kv.md#laptop-stages)
