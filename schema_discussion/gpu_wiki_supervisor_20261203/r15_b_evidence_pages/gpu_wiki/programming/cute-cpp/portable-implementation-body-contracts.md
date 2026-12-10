# PORTABLE · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-80bbd39820f92a"></a> `& operator<<`。返回 `& operator<<` 中的 `os << float(v)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/tfloat.hpp#L49)

<a id="body-d3cd0fa50f49b0"></a> `& operator<<`。返回 `& operator<<` 中的 `os << float(v)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/bfloat.hpp#L49)

[返回PORTABLE 专题](../cuda-cpp/launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
