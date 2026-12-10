# E70010　DSL 的 RMSNorm、softmax、交叉熵和 top-k

做交叉熵 weighted mean 时，分母是有效 target 的类别权重之和。两行 logits=(0,ln3)，target=(0,1)，权重 (1,3)，另添一行 ignore_index。有效损失为 ln4 与 3ln(4/3)，sum≈2.24934，mean 除 4 得≈0.56234；无权时分母为有效行数 2，得≈0.83699。

适用条件为 CuTe DSL，具体归约 API 和版本，区分训练/推理与原机计时。

<a id="contract"></a>

## 输入和验证

合并局部 softmax 要将各组按全行最大值重标定，然后再加分子分母。RMSNorm 则在规定轴计算 mean(x²)+eps。Top-k 的 tie-break、排序使用的 dtype、概率在哪组类别上归一，都能在形状和总和完全一样时改变下游索引。

<a id="operator-cases-normalization"></a>

## Welford、LayerNorm 和 RMSNorm 的状态可以互换吗

两个 Welford 样本组计数 n_a,n_b、均值 m_a,m_b，合并 m=m_a+(m_b−m_a)n_b/(n_a+n_b)，平方差和再加 (m_b−m_a)² n_a n_b/(n_a+n_b)。LayerNorm 需要均值和方差，RMSNorm 用二阶矩、eps 和可选 weight，无均值相减。小行可在 warp 内完成，较大行用 block 共享或多阶段；输入精度和 FP32 中间量分别验证。

<a id="fi-trace-softmax-v32000"></a>

## softmax_v32000

固定入口 `flashinfer.sampling.softmax`（FlashInfer 0cb2bc9b）。逐行计算 softmax(logits[i] / temperature[i])，省略温度用 1。返回同形 FP32 概率。相同 logits=[0,2] 两行分别取温度 1、2，第二列概率约为 0.880797、0.731059。

```python
def softmax(logits, temperature=None, enable_pdl=None):
    ...
```

声明返回 `Tensor`。

快照轴为 batch_size 可变，vocab_size=32000。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | logits | [batch_size, vocab_size] · float32 |
| 输入 | temperature | shape:null · float32 · 快照可省 · Per-tensor or per-row temperature. · 共享 float 或逐行 (batch_size,) 张量，张量转 float32 |
| 输出 | output | [batch_size, vocab_size] · float32 |

<a id="fi-trace-fused-add-rmsnorm-h5120"></a>

## fused_add_rmsnorm_h5120

固定入口 `flashinfer.norm.fused_add_rmsnorm`（FlashInfer 0cb2bc9b）。原位累加 residual，再把归一化结果写回 input，Python 返回 None。

```python
def fused_add_rmsnorm(input, residual, weight, eps=1e-06, enable_pdl=None):
    ...
```

声明返回 `None`。

快照轴为 batch_size 可变，hidden_size=5120。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | hidden_states | [batch_size, hidden_size] · bfloat16 |
| 输入 | residual | [batch_size, hidden_size] · bfloat16 |
| 输入 | weight | [hidden_size] · bfloat16 |
| 输出 | output | [batch_size, hidden_size] · bfloat16 |
| 输出 | residual | [batch_size, hidden_size] · bfloat16 · Updated residual (in-place: residual += hidden_states). |

<a id="fi-trace-fused-add-rmsnorm-quant-h7168"></a>

## fused_add_rmsnorm_quant_h7168

固定入口 `flashinfer.norm.fused_add_rmsnorm_quant`（FlashInfer 0cb2bc9b）。先计算 input + residual 并写回 residual。调用者将 out 预分配为与 input 同形的 FP8 张量，初始化样本使用 torch.float8_e4m3fn。CUDA 分支按 out.dtype 派发到编入的 E4M3/E5M2，CuTe DSL 路径的存储为 E4M3。按行做 RMSNorm、乘 weight、除以 scale[0] 后写入 out，函数返回 None。该份 JSON 的 out.dtype 标签是 bfloat16，不能据此分配量化目的缓冲。

```python
def fused_add_rmsnorm_quant(out, input, residual, weight, scale, eps=1e-06, enable_pdl=None):
    ...
```

声明返回 `None`。

快照轴为 batch_size 可变，hidden_size=7168。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | hidden_states | [batch_size, hidden_size] · bfloat16 |
| 输入 | residual | [batch_size, hidden_size] · bfloat16 |
| 输入 | weight | [hidden_size] · bfloat16 |
| 输入 | scale | shape:null · float32 · Per-tensor quantization scale, shape (1,). · 全张量共用一个值，0-D 或 (1,) 正规化为同设备、连续的 (1,) float32。Python float 兼容但已弃用 |
| 输出 | out | [batch_size, hidden_size] · bfloat16 · Quantized output (dtype matches pre-allocated out tensor). · 快照标签。调用时写入预分配的 FP8 out |
| 输出 | residual | [batch_size, hidden_size] · bfloat16 · Updated residual (in-place: residual += input). |

<a id="fi-trace-rmsnorm-h4096"></a>

## rmsnorm_h4096

固定入口 `flashinfer.norm.rmsnorm`（FlashInfer 0cb2bc9b）。

```python
def rmsnorm(input, weight, eps=1e-06, out=None, enable_pdl=None):
    ...
```

该工况记录均方根归一化（RMSNorm），`eps` 固定为 `1e-6`。

声明返回 `Tensor`。

快照轴为 batch_size 可变，hidden_size=4096。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | hidden_states | [batch_size, hidden_size] · bfloat16 |
| 输入 | weight | [hidden_size] · bfloat16 |
| 输出 | output | [batch_size, hidden_size] · bfloat16 |

<a id="fi-trace-rmsnorm-h7168"></a>

## rmsnorm_h7168

固定入口 `flashinfer.norm.rmsnorm`（FlashInfer 0cb2bc9b）。

```python
def rmsnorm(input, weight, eps=1e-06, out=None, enable_pdl=None):
    ...
```

该工况记录均方根归一化（RMSNorm），`eps` 固定为 `1e-6`。

声明返回 `Tensor`。

快照轴为 batch_size 可变，hidden_size=7168。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | hidden_states | [batch_size, hidden_size] · bfloat16 |
| 输入 | weight | [hidden_size] · bfloat16 |
| 输出 | output | [batch_size, hidden_size] · bfloat16 |

<a id="fi-trace-rmsnorm-quant-h7168"></a>

## rmsnorm_quant_h7168

固定入口 `flashinfer.norm.rmsnorm_quant`（FlashInfer 0cb2bc9b）。调用者将 out 预分配为与 input 同形的 FP8 张量，初始化样本使用 torch.float8_e4m3fn。CUDA 分支按 out.dtype 派发到编入的 E4M3/E5M2，CuTe DSL 路径的存储为 E4M3。按行做 RMSNorm、乘 weight、除以 scale[0] 后写入 out，函数返回 None。该份 JSON 的 out.dtype 标签是 bfloat16，不能据此分配量化目的缓冲。

```python
def rmsnorm_quant(out, input, weight, scale, eps=1e-06, enable_pdl=None):
    ...
```

声明返回 `None`。

快照轴为 batch_size 可变，hidden_size=7168。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | hidden_states | [batch_size, hidden_size] · bfloat16 |
| 输入 | weight | [hidden_size] · bfloat16 |
| 输入 | scale | shape:null · float32 · Per-tensor quantization scale, shape (1,). · 全张量共用一个值，0-D 或 (1,) 正规化为同设备、连续的 (1,) float32。Python float 兼容但已弃用 |
| 输出 | out | [batch_size, hidden_size] · bfloat16 · Quantized output (dtype matches pre-allocated out tensor). · 快照标签。调用时写入预分配的 FP8 out |

<a id="detail-9"></a>

## FlashInfer LayerNorm 的 PDL 开关实际控制哪三个点

layernorm_cute 默认 enable_pdl=False，把布尔进编译缓存和 kernel 参数；JIT launch 以 use_pdl=enable_pdl。启用时本 CTA 在依赖数据操作前 wait，写回输出后 launch_dependents；关闭时两个条件都跳过。FlashInfer 的 device_support_pdl 只对 CUDA 且 cc.major≥9 返回真。

<a id="detail-10"></a>

同一 LayerNorm 输入比较 enable_pdl=False/True，只有为真才通过源条件到达两指令。SM90、SM100 都可能满足支持函数的返回条件，真实 launch 仍看实际入口配置。

<a id="detail-11"></a>

## 同一行宽为什么 softmax 前后向要用不同数量的线程和 cluster

QuACK 0735c7d4 的 SM120/FP32，N=8192 两向各 128 threads/row、cluster 1；N=8193 前向 128/1，反向 256/2；N=16385 前向 256/2，反向 256/4。SM80 两向都固定 cluster 1。其余门槛全未命中时，SM12x 的 cluster 上限为 8，已走此分支的其他架构为 16。区分 row threads、每 CTA 线程数及 cluster 中 CTA 数。宿主复现替换架构枚举后只调用相应选择函数，未启动设备 kernel。

<a id="detail-12"></a>

## return_dx、autograd 需要反传和直接实例化类何时选择双遍

cross_entropy_fwd 在 return_dx 时准备 dx；固定 compile 用 online_softmax=not has_dx。正常 return_dx=True 因此走两段 FP32 归约；默认 return_dx=False 走单段 Int64。公开 autograd.forward 请求 lse、默认不取 dx，并保存 x/target/lse/weight，由单独 backward 使用。直接类的 online 分支支持按 mdX 条件返回 exp_x，不能代替这两个公共调用路径。编译签名还接 x、target、target_logit、loss、lse、dx、weight 视图，第八个 Int32(0) 是 ignore_index 的编译占位。假 stream 使用 TVM FFI 环境流并传 --enable-tvm-ffi；实际 ignore_index 来自调用。

<a id="detail-13"></a>

## 按行值相同，weighted mean 如何出现另一种答案

公共 cross_entropy 默认 reduction=mean。以三行 target=(0,1,-100)、有效两行 logits=(0,ln3)、权重 (1,3) 为例，none 得 (ln4,3ln(4/3),0)，sum 约 2.24934，mean 除有效类别权重之和 4，约 0.56234。无权时除有效行数 2，约 0.83699。此版全为默认 ignore_index 时 mean 是 0/0。区分损失归约、返回 lse、是否物化 dx。宿主利用 PyTorch reference 代入设备叶的逐行损失，执行真实 wrapper 的末段；未执行 GPU 叶。[按 return_dx 核对前、反向分派](#detail-12)

<a id="detail-14"></a>

## 两个 warp 的局部 softmax 分母可以直接相加吗

两组 logits=ln(2,2)、ln(4,1)，各自 max=ln2、ln4，局部分母为 2、1.25。统一到 ln4 后是 2×(2/4)+1.25=2.25，得 (2,2,4,1)/9。源码将局部 max 和 sum 作为一对打包；无论 block 或 cluster 合并都要把 sum 换至同一最大值。请求 exp_x 时还要将局部指数转到相同基准。源码用两项 Float32 拼成一个 Int64 写入 reduction buffer，跨 warp/cluster 在同步后读取。

<a id="detail-15"></a>

## 只满足 0<k≤N 能否在这个 CuTe DSL TopK 入口工作

输入非空且是支持 dtype 的二维张量时，宿主 wrapper 后还有构造检查：N、k 各是 2 的幂，k≤128、N≤4096。N=128,k=3 与 N=96,k=8 的 wrapper 数值条件成立，构造被拒；4096,128 的构造通过。二维 M=0、N>0 时 wrapper 核 rank/dtype/k 后提前返回，不能从空输入推定任意非空形状已支持。输出值沿输入 dtype，indices 为 int32。

<a id="detail-16"></a>

## fused top-k softmax 的概率在哪个域归一，未选列有无梯度

以互不相等的 logits=ln(8,1,4,2)，k=2，选列 0、2 后再在所选值内归一，概率参考是 (2/3,1/3)。若上游为 (2,-1)，先算点积 1，再算选中梯度 (2/3,-2/3)，散回四列得 (2/3,0,-2/3,0)。关闭 softmax 则直接散回上游值。此为数学基准；具体 FP32 位打包和转换会造成误差。

<a id="detail-17"></a>

## 为什么 FP32 输入中非常接近的两列，TopK 的排序可以改变

固定实现 N=64 将每个 FP32 的低 6 位用于编码列号，输出再清掉这 6 位。令前两列位模式 0x3f800000、0x3f800001，其余列为零，求 k=1。两者清位后相同，正值分支的反码索引使列 0 先于列 1，所得值 1；把第二项换成 0x3f800040 则列 1 胜出。该构造只检验正有限 FP32 的排序键，在严格次序的应用里需要原值与原索引额外校验。

<a id="quack-reduce-rms"></a>

## RMSNorm 含 residual、反向 dW 及 FP32 中间值需要哪些检查

RMSNorm 以 sum(x²)/N 与 eps 求 rsqrt，LayerNorm 还要均值/方差。残差融合需同时对照更新后的 residual 与归一化输出。反向 dW 先按核内的块/SM 累加再做需要的 final reduction，dX 与 weight grad 的 dtype/分母分别核。原库提供 fwd/bwd 及参考路径，静态 warp 数与真实行宽选择另查。

<a id="quack-reduce-softmax"></a>

## Softmax 前/后向究竟保留哪些值

默认 online 路径按[上文打包规则](#detail-14)合并 `(max, sum)`；非 online 则先后执行两遍 FP32 max/sum。后向按 `y × (dy − sum(dy × y))` 计算，仅需保存 `y`（空 `M` 可提前返回）。该固定实现中，128 threads/row 档的上界在前向为 `16,384`、后向为 `8,192`，最终须按实际架构、行宽与 cluster 选定。

<a id="quack-reduce-ce"></a>

## CE 显式 dx、autograd 与 ignore_index 对控制和输出有何影响

`return_dx` 与 autograd 的单/双遍切换见[上文分派](#detail-12)，带权 mean 分母见[上文算例](#detail-13)（忽略行的 loss/dx 须与目标语义一致，不能除以 `batch_size`）。分块 linear+CE 可缩短整张 logits 的存活期，其代价须与 `dW` 累加、recompute 及 inplace 控制一并评估。

<a id="quack-reduce-topk"></a>

## TopK 的列索引、值精度和梯度如何在同一个索引域内对齐

前向的 2 的幂约束、低位打包与 softmax 域梯度算例见[上文三节](#detail-15)。小 `N` 选用排序网络或 bitonic 过程，通过比较交换与 warp shuffle 保持列索引绑定；将索引塞入 FP32 低 `log2(N)` 位会损失该有限位精度，且正数 tie 规则不可直接推广到负数分支。

<a id="quack-reduce-benchmark"></a>

## H100 的 3.01 TB/s 属于哪个 softmax 窗

作者以 H100 HBM3 峰值 `3.35 TB/s` 为基准：FP32、16K 行、`N=131K`、`cluster=4`、256 threads 的 NCU 样本得 `3.01 TB/s`（约 `89.7%`）。`N=32K/65K/131K/262K` 的对比须固定 dtype 与对应实现；Liger 65K 的约 `3→2 TB/s` 下降与 `LDL` 属作者对 spill 的解释，不能单凭 local 指令定性。online 与两遍算法的统计合并、体量、DSMEM 参与及实测字节须分开核算。

<a id="native-method-cross-entropy"></a>

## 交叉熵的前后向各自消费哪些编译参数

从公开 autograd 沿 forward/out、compile 到 kernel 核对 `logits`/`target` 的 shape、dtype、`ignore_index` 与 `reduction`：前向 `x` 为二维 FP16/BF16/FP32，`target` 为一维 Int32/Int64，请求 `dx` 时其 dtype 与 `x` 一致；后向消费保存的 `lse`、`target` 与上游 `dloss`。[输入与输出约束表](E70010-predicates.tsv) · [前向编译分支](#detail-12) · [相同 logits 的两种 mean](#detail-13) · [单独测过的 softmax 线程与 cluster 选择](#detail-11)

<a id="native-method-topk"></a>

## TopK 的前后向在什么层检验 k 与 N

前向入口要求二维浮点张量且 `0 < k ≤ N`，非空构造再施加 `N`/`k` 为 2 的幂与 `k ≤ 128, N ≤ 4096`（[详见上文](#detail-15)），输出 `indices` 为 Int32。后向构造检查 `k ≤ N` 与 `k ≤ 32768`，按 `N` 设线程数并验证向量宽度整除，通过保存的 `indices` 将梯度散回 `dx`（开启 softmax 时另需保存 `values`）。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E70010-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="rmsnorm-timing-windows"></a>

## 同一 RMSNorm 形状的两种速度比怎样读？

QuACK 的 BF16 基准固定 hidden=4096，比较 Torch 原生 RMSNorm、经 `torch.compile` 的自定义模块和 QuACK 的 CuTe DSL 模块。速度比是相应对照时间除以 QuACK 时间。B=1、序列长 8192 的前向相对 Torch 原生约 6.0×，相对编译模块约 0.6×。B=16、序列长 8192 的反向分别约 25.6×、2.7×。四幅单分母图按数轴近似读到一位小数，两幅合并图复用同组结果。图未列 GPU、原始毫秒或软件版本。[19 个前向与 22 个反向形状的双分母](E70010-rmsnorm-speedup.tsv)

前向实际调用的计时器使用 25 ms 热身、100 ms 重复并取 mean。脚本外层的 20 和 50 是迭代参数，打印的总时间由 mean×50 估算。反向先运行一份 forward，另测 forward+backward，再取后者均值减前者均值。输入 clone 在这两个窗之外，每个 pass 的单次耗时和误差没有随图发布。基准预先跳过 B×序列长×4096 大于 2³¹ 的形状。

数值合同也不同。QuACK 默认 ε=10⁻⁶，计算 x/√(mean(x²)+ε) 再乘权重。自定义编译模块把 ε 加在平方根外，前向脚本用 10⁻⁵，反向用 10⁻⁶；Torch 原生模块在构造时没有显式传 ε。取权重为 1、所有元素都为 0.001 的行，只按实数公式计算，QuACK 约得 0.7071，前向比较模块约得 0.9901。图中的速度比没有验证这些输出等价。

## 相关条目

[归约、归一化和 softmax 比较](../cuda-cpp/E50027-normalization-and-reduction-timings.md) · [向量数值变换和缩放](E70006-packed-math-and-scaling.md) · [H100 带宽口径、spill 与主机拷贝 · logical-and-dram-bytes](../../microbench/nvidia/h100/E21103-bandwidth-accounting-spills-and-host-transfer.md#logical-and-dram-bytes)
