# E60015　隐式 GEMM 卷积的迭代器与验证

对于前向卷积，用输出 (n,p,q,kout) 回看输入 (n,p·stride_h−pad_h+r·dilation_h,q·stride_w−pad_w+s·dilation_w,cin)，越界项填 0，沿 r/s/cin 归约。dgrad 对输入位置求贡献，wgrad 对滤波器位置累加批/空间；换迭代器时访问角色与 stride 条件相应变化。

适用条件为 CuTe C++，按卷积种类、张量 layout、stride/dilation、split-K 与目标。

<a id="contract"></a>

## 输入和验证

先用非方形 H/W、非对称 padding 和至少一个边点，检查 iterator 的物理布局，再与朴素循环的完整张量对照。split-K 若需要独立归并，还应核临时累加类型与输出写回次数。

<a id="detail-2"></a>

## 隐式 GEMM 怎样避免物化 im2col

2D 正向把输出像素展为 NPQ 行，归约 RSC，列为输出通道 K；3D 对应 NZPQ、TRSC、K。加载一块时才将 GEMM 坐标变回激活/滤波坐标并做越界谓词。显式矩阵为 NPQ×RSC，尺寸与步长、padding、输出空间共同决定，不能一律按原激活的 R×S 倍估算。

<a id="detail-3"></a>

## 换成 wgrad 以后哪些 tensor 的 shape/stride 要一起换

设 X 输入激活、W 滤波器、Y 正向输出形状。fprop A/B/C=X/W/Y，dgrad=Y/W/X，wgrad=Y/X/W；Y 槽在梯度路径持有 dY 数据。ConvProblemShape 同时携带各 extent/stride、lower/upper padding、遍历 stride、dilation、空间维数和 convolution/cross-correlation 模式，不能只换一个别名。

<a id="detail-4"></a>

## NHWC 的 128-bit 访问究竟要求什么

NHWC 的 C 连续；宽读还需实际地址和 stride 对齐并有足够有效元素。教程的 128-bit alignment、C/K 为 32 的倍数是特定 TensorOp 建议，不能代替目标实例 can_implement。2.x 例选 TensorNHWC，3.x 用将通道置于连续轴的 stride tuple。

<a id="detail-5"></a>

## 有 dilation 和非对称 padding 时输入 h、w 怎么算

交叉相关正向 h=p·stride_h+r·dilation_h−pad_lower_h，w=q·stride_w+s·dilation_w−pad_lower_w；任一越界补零。upper padding 影响输出尺寸，起点用 lower padding。CuTe 通过基础 DHW stride 分别乘输出遍历/滤波膨胀步长得到两个仿射部分。RSC/TRSC 的迭代顺序取实际迭代器，卷积翻转模式还改滤波坐标。

<a id="detail-6"></a>

## optimized iterator 为什么用三个指针增量

analytic 每次由输出与滤波坐标求地址；optimized 在 host 参数中算出推进 s、s 绕回推进 r、r/s 绕回推进 channel tile 的字节增量，device 用相应分支和 fast divmod。若改 dilation、stride、filter shape 或卷积方向，需要重算增量。

<a id="detail-7"></a>

## depthwise 和普通 grouped convolution 归约哪些通道

G 个组只配对本组 C/G 输入与 K/G 输出。SingleGroup 的 CTA 处理一组的一部分，MultipleGroup 的 tile 可跨多个组但私有归约不能串组。depthwise 每输入通道独立，空间滤波仍归约；有 channel multiplier 时同一输入通道可产生多个输出。原 CTA 内覆盖通道数取决于 tile。

<a id="detail-8"></a>

## wgrad 的 parallel Split-K 分的是什么

求单个 dW[k,r,s,c] 要汇总批与所有输出空间位置，2D 为 NPQ。parallel split 把这个归约域切片，CTA 写部分 dW，再由 reduction 合并；serial/none 有不同协议。NPQ 在这里是隐式 GEMM 的归约轴，不能沿用 fprop 的 GEMM-M 名字。

<a id="detail-9"></a>

## 从文件名怎么找到真正的 Conv 实现

ConvUniversal 封装 collective，2.x 的默认 fprop/dgrad/wgrad、depthwise/group 构造与 3.x rank-generic ConvProblemShape 不同。Hopper collective 的 GMMA SS 与 Blackwell 的 UMMA/TMEM 路径各有操作方向和 stride 推导。09 是 Turing int4 正向，59 是 Ampere gather/scatter 示例；目录和头文件导航本身只作为来源。

<a id="decide-fixtures"></a>
<a id="detail-11"></a>

## 指令形状和一个 warp 覆盖多少输出是两个问题

相同的 warp tile 可由不同指令 shape 重复拼出。选定 WMMA 或 TensorOp 后，先按其指令 M/N/K 查同行，再取该行列出的 warp 形状；相同输出 tile 并不保证每 lane 寄存器分片一致。

<a id="detail-12"></a>

| 运算类 | 可共享这组 warp tile 的指令形状 | warp shapes |
| --- | --- | --- |
| WmmaTensorOp | 8-by-8-by-128 | 32x32x128, 32x64x128, 64x32x128, 64x64x128 |
| WmmaTensorOp | 16-by-16-by-16, 32-by-8-by-16, 8-by-32-by-16 | 32x32x16, 32x64x16, 64x32x16 |
| WmmaTensorOp | 8-by-8-by-32 | 32x32x32, 32x64x32, 64x32x32, 64x64x32 |
| SpTensorOp | 16-by-8-by-128 | 64x64x128, 64x32x128, 32x64x128, 32x32x128 |
| SpTensorOp | 16-by-8-by-16 | 64x64x16, 64x32x16, 32x64x16, 32x32x16 |
| SpTensorOp | 16-by-8-by-32 | 64x64x32, 64x32x32, 32x64x32, 32x32x32 |
| SpTensorOp | 16-by-8-by-64 | 64x64x64, 64x32x64, 32x64x64, 32x32x64 |
| TensorOp | 8-by-8-by-128 | 32x32x128, 32x64x128, 64x32x128, 64x64x128 |
| TensorOp | 16-by-8-by-16, 8-by-8-by-16 | 32x32x16, 32x64x16, 64x32x16, 64x64x16 |
| TensorOp | 16-by-8-by-256 | 32x32x256, 32x64x256, 64x32x256, 64x64x256 |
| TensorOp | 16-by-8-by-32, 8-by-8-by-32 | 32x32x32, 32x64x32, 64x32x32, 64x64x32 |
| TensorOp | 8-by-8-by-4 | 32x32x4, 32x64x4, 64x32x4, 64x64x4 |
| TensorOp | 16-by-8-by-64 | 32x32x64, 32x64x64, 64x32x64, 64x64x64 |
| TensorOp | 16-by-8-by-8 | 32x32x8, 32x64x8, 64x32x8, 64x64x8 |

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `TensorShapeA` | 真 / 假的类型 | `ConvOp == conv::Operator::kWgrad` | `decltype(repeat_like(StrideA{},int32_t(0))) / decltype(make_shape(_Submode{},int(0)))` |
| `TensorShapeA` | 真 / 假的类型 | `ConvOp == conv::Operator::kWgrad` | `decltype(repeat_like(StrideA{},int32_t(0))) / decltype(make_shape(_Submode{},int32_t(0)))` |
| `TensorShapeB` | 真 / 假的类型 | `ConvOp == conv::Operator::kWgrad` | `decltype(make_shape(int(0),_Submode{})) / decltype(repeat_like(StrideB{},int32_t(0)))` |
| `TensorShapeB` | 真 / 假的类型 | `ConvOp == conv::Operator::kWgrad` | `decltype(make_shape(int32_t(0),_Submode{})) / decltype(repeat_like(StrideB{},int32_t(0)))` |

<a id="type-selections"></a>

## SM50 的复数 dgrad 单测怎样选元素类型

CUTLASS e8ecfad7 的 SM50 Device Conv2d Dgrad Analytic 与 Optimized 两个 cf32 NHWC SIMT 用例，把 A、B、C、累加器及 epilogue 计算型均显式选作 cutlass::complex<float>。它们在同一类型工况下切换 iterator 算法，故比较输出时需同时核复数实部和虚部。

## 相关条目

[GEMM 各层的实际 testbed 输入](E60016-gemm-test-shapes-and-fixtures.md) · [tile、thread 切片与 copy atom](E60003-thread-partition-and-copy-atoms.md)
