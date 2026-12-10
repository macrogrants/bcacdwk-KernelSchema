# PORTABLE pipeline · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## pipeline_tma_async_warp_specialized · `::384, 1) __global__ static void`

<a id="gate-8186a35ba58082af"></a> 当 `条件分支 (warp_group_idx == 0)，前项的 else 分支，条件分支 (warp_group_idx == 1)` 生效时，`K_PIPE_MMAS` 必须小于 `Stages`。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L179)

## pipeline_tma_async_warp_specialized_persistent · `CollectiveSimulation::math_wg_simulation`

<a id="gate-c5ede884fa503ddd"></a> `K_PIPE_MMAS` 必须小于 `Stages`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L126)

[返回PORTABLE pipeline 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
