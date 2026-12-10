# CuTe · 从逻辑 tile 到线程分片，何时才会发生搬运

按布局、tile 坐标、线程/值映射和具体执行操作四步检查。改变一个局部 view 名字不会改变这些合同。

<a id="layout-view"></a>

### 何时只是换看法，何时才真的搬数据

make_shape 保存层级维数；make_stride 指定对应坐标前进一步的元素偏移；make_layout 组合两者。make_tensor 将现有存储引擎和布局组成 view，构造 view 不会把 global 数据搬进 shared。size 计逻辑点，cosize 对应可达存储跨度；以两行、三列、列步长 4 为例，元素数 6 而所需空间是 10。若 recast 到更宽元素，还要检查物理对齐及能否完整分组，不能仅按逻辑数量整除就发出向量读。分配 register fragment 与创建对已有 buffer 的 view 是两个动作。[可运行的 6 与 10 的 host 断言](selecting-a-collective.md#layout)

<a id="divide"></a>

### local_tile 与按线程 partition 的输入坐标有何区别

把 M×N 的 tensor 分成 TM×TN 的 tile，tile 坐标 (bm,bn) 和 tile 内坐标 (u,v) 合成原逻辑坐标 (bm·TM+u,bn·TN+v)。logical_divide 对各 mode 形成 tile 内/外分解；zipped_divide 将这些内、外 mode 分别打包，便于分开传给 thread mapping 和 CTA scheduler。flat_divide / tiled_divide 的区别在 mode 如何展开和分组，不能只比较元素总数。local_tile 按 tile 坐标及投影取当前 tile，可保留通配维以遍历 K。不满的末块仍可能占同一 tile 形状，使用源/目的前要按原逻辑边界做谓词。

例如 M=5、TM=4，第二个 M tile 的 u=0 对原第 4 行，u=1 对第 5 行、已越界。把 tile 数上取整只解决调度覆盖，不能让该地址合法。[真实向量化尾块的分支与反例](../cuda-cpp/vector-copy-tail.md)

<a id="roles"></a>

### 同一个 tensor 怎样按 copy 或 MMA 分给各 lane

TiledCopy 的线程切片对 src 用 partition_S、对 dst 用 partition_D，两侧应有与同一 atom 相容的 value mode。TiledMMA 则用 partition_A/B/C 匹配该矩阵操作的乘数和累加器；A 通常组织为 M×K，B 为 N×K，C 为 M×N。local_partition 依据 tile 的线程映射和当前线程坐标选 view。它们只建立分工，不实际执行算术或搬运。叫 A 的局部变量也可能采用 B 的 TV 排列，必须以被调用的 partition 为准。[MMA 逻辑操作数的明确形状](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L203-L250) · [A_tiled_copy 名称与 B 分片不一致的实际例子](../cute-dsl/copy-and-completion.md#kda-retiling)

<a id="predicate"></a>

### 边缘谓词应该比较线性线程号还是逻辑坐标

make_identity_tensor 让每个元素携带本来的逻辑坐标，partition_D 后的坐标应与实际输出使用同一线程/值布局。用这些坐标和原问题界限比较，再交给 copy_if/相应 pred；当数据 view 带 padding、swizzle 或重新排列时，单用 lane id 或最后一个 thread 的线性位置不足以证明地址有效。具体 atom 的谓词 profile 还须去掉它一次消费的 V 分量。[同一 Hadamard 真实目的分区的末列屏蔽](../cute-dsl/copy-and-completion.md#predicated-tail)

[返回CuTe 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
