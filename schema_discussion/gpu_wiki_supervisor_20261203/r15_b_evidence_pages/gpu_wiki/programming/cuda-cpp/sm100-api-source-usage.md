# SM100 · 库调用的实际操作数

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-2985b1c9ef7172"></a> `ChunkKDAFwdIntra`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本处实参 `()`。 [真实调用或声明](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm100.cu#L95)

<a id="site-2dd373f7f55384"></a> `ChunkKDAFwdRecompWU`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本处实参 `()`。 [真实调用或声明](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm100.cu#L190)

[返回SM100 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-97edc64ec)
