# E60021　CUTLASS epilogue builder 与融合回调

选 epilogue builder 前确认 C 是否读取、D 的格式和对齐、aux 与 bias 的广播轴，以及融合回调的顺序。一个分叉树可先计算 z=α·acc+β·C+b，既写 Aux=z，又写 D=activation(z)；若只写 ReLU 之后的值，将丢失训练所需负值。

适用条件为 CuTe C++，按 CUTLASS 修订、输出类型与 target，绑定具体 kernel 与 fusion trait。

<a id="contract"></a>

## 输入和验证

direct store、TMA store 与 visitor 是不同 schedule/输出协议。给负、零、正三种累加值，同查主输出和 Aux；TMA 的异步写还需在重用共享槽前完成相应 store-group 的等待。

<a id="sm90-epilogue-schedule"></a>

## Hopper 的 EpilogueScheduleAuto 与显式 TMA 各检查什么？

CUTLASS e8ecfad7 的 SM90 Auto builder 要求融合类型精确等于 `fusion::LinearCombination<ElementD, ElementCompute, ElementC, ElementCompute>`，然后转到 `NoSmemWarpSpecialized`。C、D 同为 row-major 且均已 16 B 对齐时也走这条路径。其他融合类型触发 Auto 的静态断言。

显式指定 `TmaWarpSpecialized`、`TmaWarpSpecializedCooperative` 或该版本的三个指针数组 TMA schedule（`PtrArrayTmaWarpSpecialized` 本身及其 Cooperative、Pingpong 变体）会进入 TMA builder。收到 `C/D Should meet TMA alignment requirement` 时，分别代入 C、D，两个条件须同时通过。

| 对象 | 该对象通过静态对齐检查的条件 |
| --- | --- |
| C | C 为 `void`，或 `(bits(C) × AlignmentC) % required_bits(C) == 0` |
| D | D 为 `void`，或 `(bits(D) × AlignmentD) % required_bits(D) == 0` |

`AlignmentC/D` 以各自元素数计。对齐 helper 通常取 128 bit，6-bit 类型取 768 bit（96 B）。6-bit 是该 helper 的规则，单凭此分支无法判定 SM90 对某种输出的支持。FP16 C8/D8 两边各 16 B，C4/D8 或 C8/D4 的一边只有 8 B。C 为 void 时跳过其对齐并禁用 C 的源加载，D 为 void 时禁用主 D 存储；相应的另一边仍照常检查。普通 SM90 TMA collective 的 `can_implement` 还要按 C/D 的形状和 stride 类型核对齐，并调用融合回调的检查。若 C 为 void 且参数含 beta 或 beta 指针，对应值须为 0 或空指针。上述为类型与实现条件，没有运行时吞吐测量。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60021-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="aux-store"></a>

## 由输出树确定副作用写入

Sm90SplitTreeVisitor 先产生公共 frg_input，所有辅助树和主输出树各读一次。输入 [-2,3]、辅助存激活前、主树 ReLU 时，Aux 应为 [-2,3] 而 D 为 [0,3]；让 Aux 的 store 订阅主树结果会丢失负数。

<a id="type-selections"></a>

## 例 75 的 epilogue tile 位于哪个模板位置

CUTLASS e8ecfad7 例 75 的 grouped block-scaled GEMM 给 epilogue CollectiveBuilder 的开头五项依次为 ArchTag、OperatorClass、MMA1SMConfig 或 MMA2SMConfig 的 MmaTileShape、ClusterShape、`Shape<_128,_64>`。第五项指定 epilogue tile。末端 schedule 随 1SM/2SM 选 PtrArrayTmaWarpSpecialized1Sm/2Sm，C 与 D 的 layout 均以指针形式传入。

## 相关条目

[epilogue 输出类型、存储宽度与数值语义](E60011-epilogue-vector-width-and-types.md) · [由输入选择 mainloop、kernel 和流水](E60012-collective-mainloop-selection.md)
