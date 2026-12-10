# SM80 · 读具名调用的输入

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-e728e10046546a"></a> `cute.arch.block_dim`。读取执行坐标或选择执行者；warp leader 与整个参与 warp 的集体操作需分别核对。。本调用没有显式数据实参。 [_dkdv_generic_sm80.py 第 310 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L310)

<a id="read-22da573a03a4f5"></a> `cute.arch.block_dim`。读取执行坐标或选择执行者；warp leader 与整个参与 warp 的集体操作需分别核对。。本调用没有显式数据实参。 [_dq_generic_sm80.py 第 287 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L287)

[返回SM80 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
