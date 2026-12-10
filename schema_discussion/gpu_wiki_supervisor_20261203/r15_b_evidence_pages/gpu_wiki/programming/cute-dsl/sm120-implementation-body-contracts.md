# SM120 · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-9cbfb7feb551bf"></a> `GemmSm120.__init__`。该输入/中间配置 `self.ab_stage` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L117)

<a id="body-7edeeba55112d3"></a> `GemmSm120.__init__`。该输入/中间配置 `self.epi_stage` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L118)

[返回SM120 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)
