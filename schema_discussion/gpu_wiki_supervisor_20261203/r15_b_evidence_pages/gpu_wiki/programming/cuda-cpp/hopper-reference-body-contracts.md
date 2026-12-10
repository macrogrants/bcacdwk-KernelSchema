# HOPPER · 数值参考和测试输入

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-6d788c3fa25569"></a> `create_model`。构造测试 tensor，数据分布或初值取 `randn`。 规模或参照对象 `batch_size, sequence_length, embedding_dim`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_torch_compile_and_export.py#L41)

[返回HOPPER 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
