# E60007　块级 GEMM 的尺度粒度与转置

软件 blockwise GEMM 用 (floor(m/Gm),floor(k/Gk)) 选 A scale、(floor(n/Gn),floor(k/Gk)) 选 B scale。Gm/Gn/Gk=(64,1,128) 时 A(63,127) 与 A(0,0) 共用尺度，m=64 换组；B 的 n 每加 1 就换组。物理 scale 的 M/N-major 或 K-major 决定实际内存步长。

适用条件为 CuTe C++，blockwise GEMM 分组与例 89 blockscaled 分开。

<a id="contract"></a>

## 输入和验证

转置改算 Dᵀ=αBᵀAᵀ+βCᵀ 时同时交换 A/B 和 Gm/Gn。用相邻行组和 K 组都不同的尺度构造对照。例 81 的软件缩放接口和 native blockscaled MMA 的打包硬件 scale 需分别解码。

<a id="broadcast"></a>

## 如何由逻辑位置取 SFA 和 SFB

对 A 的 (m,k)，scale 由该 M 块和 K 块选择；对 B 的 (n,k) 改用 N 块与 K 块。CuTe 嵌套 shape 的块内 stride 为 0，同一分组中的多个逻辑坐标会访问同一个 scale。例如 scale 粒度 (64,1,128)，A 的 (63,127) 和 (0,0) 仍共享 SFA；A 的 (64,127) 进入下一行组，B 的 n 每加 1 即进入另一 N 组。传 Torch 存储时要匹配实际 stride/major；Sm100BlockwiseScaleConfig 默认 M/N-major，可独立把 SFA 改作 K-major 而让 SFB 维持 N-major。

<a id="profiler"></a>

## 从 profiler 名字找回实际配置

原示例 8192³ 将 scale_vec_size_m/n/k 设为 1/128/128，并显式关闭验证。单有时长不能据以判正确。另一个名字中的 64x128f32xe4m3 和 1x128f32xe4m3 分别描述 A、B 的 FP32 scale 及其二维粒度、E4M3 payload。其 epilogue 以 FP32 计算，C/D 为 FP16；MMA tile 64×128×128、cluster 1×1×1、1SM，A/B/C/D 皆列主序，major mode 对齐 16 个元素。无需 beta*C 时可选择 C=void。

<a id="transpose"></a>

## M 很小时怎样避免空算

若所选矩阵指令最小 M 为 64，而该路径有更窄的 N，考虑改算转置问题 Dᵀ=α BᵀAᵀ+β Cᵀ。除了交换 M/N 和矩阵角色，也必须交换两个 scale 的 M/N 粒度。原 A 行主、B 列主、D 行主的例子，转置后左矩阵仍为行主、右矩阵列主、输出变成列主。原 scale M=1、N=128 要随之改成 M=128、N=1。取不对称 scale 的合成输入验证，否则误交换很难在均匀数据中暴露。

<a id="detail-5"></a>

## SM90 Hopper 软件 FP8 blockwise 怎样取两端的 scale 粒度

CUTLASS `e8ecfad7` 的 cooperative/ptr-array 与 pingpong/ptr-array 指定分支同时要求 A 不走 RMEM。A、B 布局各由一个矩阵 layout 与一个 scale layout 组成：两端 scale layout 解指针后 `depth=2`、K 组长必须相等，M/N 组长分别整除 tile 的 M/N，并满足 FP8 与 TMA 对齐要求。

<a id="detail-6"></a>

在 `e8ecfad7` 锁版头中，以 E4M3、row-A/column-B、各 16 元素对齐、`tile=128³`、`cluster=(1,2,1)` 且 A/B 的 K 组长皆为 128 时，编译得 `M=128, N=1, K=128`；仅将 B 的 K 组长改为 64，即在 K 相等断言处被 `nvcc` 拒绝。

<a id="detail-7"></a>

## df18f5e4 的 M 粒度为零是什么意思

CUTLASS `df18f5e4` 的 Hopper 软件 block scaling 从 schedule 的 `ScaleGranularityM/N` 与 `ScalePromotionInterval` 取值，其中 M 或 N 为 `0` 表示取整个 `tile.M` 或 `tile.N`。到 `e8ecfad7` 版后，旧 schedule 名改为非模板类型别名，scale 布局改作模板实参传入。

<a id="detail-8"></a>

在 `df18f5e4` 中，`KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum<0,1>` 配 `tile=128³` 实际编译得到 `M=128, N=1`；若按字面把 `M=0` 代入模型，会得到错误的除数。

<a id="detail-9"></a>

## 两端 scale 已对齐，还能直接指定 3 个 stage 吗

不能直接用 `StageCount<3>`。`e8ecfad7` 的该 SM90 blockwise builder 调用 `compute_stage_count_with_blockwise_scale`，其可见签名只接 `StageCountAutoCarveout<b>`：每 stage 的 A/B payload 与本 tile 两端 scale 均计入预算，再叠加 128 B 向上对齐与 pipeline 存储。

<a id="detail-10"></a>

保持其余参数不变，`StageCountAutoCarveout<0>` 可正常实例化（这里的 `0` 是 carveout 字节数，而非 stage 数），改用 `StageCount<3>` 则在 stage helper 的实参匹配处编译失败。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60007-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## K 粒度取自 SFA 还是 SFB

CUTLASS e8ecfad7 的 SM100 blockwise builder 在 `sm100_make_simt_gmem_tiled_copy_SFA` 中用 size<0,0>(LayoutSFA{}) 读 M 粒度、size<1,0>(LayoutSFA{}) 读 K 粒度。构造 B 的对应 copy 时从 LayoutSFB 的 mode 0、1 取 N、K 粒度。按 CtaShape 的 K 除以对应粒度得到该侧每 tile 的 scale 块数。

## 相关条目

[FP8、FP4 与分组 GEMM 的缩放轴](../cuda-cpp/E50007-quantized-gemm-scale-contracts.md) · [例 89 的 SFA、SFB 地址与容量](E60001-blockscaled-scale-layout.md)
