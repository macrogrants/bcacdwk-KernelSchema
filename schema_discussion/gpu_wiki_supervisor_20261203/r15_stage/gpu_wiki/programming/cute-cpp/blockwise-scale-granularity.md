# Blockwise GEMM · scale 的 M/N/K 粒度与转置

例 81 使用软件对 accumulator 精度的缩放。它与 native blockscaled MMA 的硬件 scale 编码是两份独立合同，比较两者时必须先对上实际展开的值。

<a id="broadcast"></a>

## 如何由逻辑位置取 SFA 和 SFB

对 A 的 (m,k)，scale 由该 M 块和 K 块选择；对 B 的 (n,k) 改用 N 块与 K 块。CuTe 嵌套 shape 的块内 stride 为 0，同一分组中的多个逻辑坐标会访问同一个 scale。例如 scale 粒度 (64,1,128)，A 的 (63,127) 和 (0,0) 仍共享 SFA；A 的 (64,127) 进入下一行组，B 的 n 每加 1 即进入另一 N 组。传 Torch 存储时要匹配实际 stride/major；Sm100BlockwiseScaleConfig 默认 M/N-major，可独立把 SFA 改作 K-major 而让 SFB 维持 N-major。 [定版文档第 9–49 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/README.md#L9-L49)

<a id="profiler"></a>

## 从 profiler 名字找回实际配置

原示例 8192³ 将 scale_vec_size_m/n/k 设为 1/128/128，并显式关闭验证。单有时长不能据以判正确。另一个名字中的 64x128f32xe4m3 和 1x128f32xe4m3 分别描述 A、B 的 FP32 scale 及其二维粒度、E4M3 payload。其 epilogue 以 FP32 计算，C/D 为 FP16；MMA tile 64×128×128、cluster 1×1×1、1SM，A/B/C/D 皆列主序，major mode 对齐 16 个元素。无需 beta*C 时可选择 C=void。 [定版文档第 58–89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/README.md#L58-L89)

<a id="transpose"></a>

## M 很小时怎样避免空算

若所选矩阵指令最小 M 为 64，而该路径有更窄的 N，考虑改算转置问题 Dᵀ=α BᵀAᵀ+β Cᵀ。除了交换 M/N 和矩阵角色，也必须交换两个 scale 的 M/N 粒度。原 A 行主、B 列主、D 行主的例子，转置后左矩阵仍为行主、右矩阵列主、输出变成列主。原 scale M=1、N=128 要随之改成 M=128、N=1。取不对称 scale 的合成输入验证，否则误交换很难在均匀数据中暴露。 [定版文档第 91–104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/README.md#L91-L104)

[返回Blockwise GEMM 专题](b300-blockscaled-gemm-layout.md#scale-layout) · [GPU Wiki 目录](../../README.md)
