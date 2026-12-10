# 接口的参数、形状和实际转调

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-828c014e161cae"></a> `chunked_linear_cross_entropy(x,weight,target,chunk_size,ignore_index,reduction,tuned)`：该函数显式返回 loss。 [linear_cross_entropy.py，193](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear_cross_entropy.py#L193)

<a id="source-407da47fbb3cc4"></a> 入口 `chunked_linear_cross_entropy_fwd(x,weight,target,chunk_size,ignore_index,tuned)` 转调 gemm, gemm_add_inplace。静态转调只能确定调用链，不证明一次指定输入实际运行。 [linear_cross_entropy.py，42](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear_cross_entropy.py#L42)

[返回接口的参数、形状和实际转调专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)
