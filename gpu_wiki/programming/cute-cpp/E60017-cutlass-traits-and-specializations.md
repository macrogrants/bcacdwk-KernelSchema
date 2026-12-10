# E60017　按 trait 定位实际关联类型与特化

由已选 kernel 的实际别名沿 Kernel::CollectiveMainloop/Epilogue、DispatchPolicy、UnderlyingProblemShape、operand traits 向下展开。默认模板经 partial specialization 后可能改为另一个 descriptor 或 layout。判定以完整 target、operand 类型与条件相同的特化为准。

适用条件为 CuTe C++，按公开固定的 CUTLASS/调用者版本，声明和具体实例分开。

<a id="contract"></a>

## 输入和验证

可用编译期 is_same/static_assert 检查预期类型，用 sizeof/alignof 检查确切实例的存储。再以真实 Arguments 调用 can_implement 检查数据指针和 runtime stride；类型等价不能保证实际 buffer 合法。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `CudaAtomicType` | 真 / 假的类型 | `sizeof_bits<StorageUnit>::value == 16` | `uint32_t / uint64_t` |
| `sf_dtype_t` | 真 / 假的类型 | `kIsFP4` | `uint32_t / float @ mqa_logits` |

<a id="selected-traits"></a>

## 主序 trait 如何改变 scale 与 pipeline

在具名 Hopper epilogue 里，是否为 major<0,NonVoidStrideScale>() 决定 SmemLayoutScale 的 Step 顺序。实际 operand stride 决定连续轴，再决定 shared 的坐标模式。另一 mainloop 的 MainloopPipelineV 仅在 !Transpose_V 且 Use_TMA_KV 时选 PipelineTmaAsync，否则取 PipelineAsync<kStages>。给 Transpose_V 单独翻值，可在相同元素类型下验证分派。

<a id="type-selections"></a>

## 如何按记录头解码 CUTLASS 同步日志

启用 CUTLASS_ENABLE_SYNCLOG 后，header 选择事件类型，length 按 uint32_t 字而非字节计。warpgroup_wait 比 arrive 多一个记录字。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60017-type-selections.tsv)

## 相关条目

[由输入选择 mainloop、kernel 和流水](E60012-collective-mainloop-selection.md) · [A/B/C 的布局、主序和每线程访问宽度](E60020-mma-operand-layout-and-access-width.md)
