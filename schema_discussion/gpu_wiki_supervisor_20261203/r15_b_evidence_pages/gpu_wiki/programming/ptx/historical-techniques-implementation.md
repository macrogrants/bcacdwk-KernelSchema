# 实现选择 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h529"></a>

### tcgen05-mma-tmem · nvidia/blackwell/any/any

TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tcgen05-mma-tmem.md，31-55 行`。

<a id="h639"></a>

### cute-dsl · nvidia/blackwell/any/any

TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cute-dsl.md，19-31 行`。

<a id="h649"></a>

### register-to-tmem · nvidia/blackwell/any/any

TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md，58-83 行`。

<a id="h711"></a>

### double-buffering · nvidia/blackwell/any/any

TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/double-buffering.md，142-193 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/double-buffering.md，7-108 行`。

<a id="h824"></a>

### vectorized-fp8-conversion · nvidia/hopper/any/any

FP8/16 转换的 lane packing 与舍入模式决定结果；以实际 emit 的 cvt 选项和输入顺序核，跨版本自动向量化需实物。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/vectorized-fp8-conversion.md，3-24 行`。

[返回实现选择 专题](historical-techniques.md#implementation) · [GPU Wiki 目录](../../README.md)
