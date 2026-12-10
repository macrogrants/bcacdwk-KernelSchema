# cula · 按真实参数检查库调用

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-570acb18aa57b"></a> **`getCurrentDeviceProperties`**（`::ChunkKDAFwdIntra`）。读取当前 CUDA device 的实际属性，不能仅据构建 target 替代。无显式数据实参。 [实际使用处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm100.cu#L89)

<a id="api-e3e5a4156f271"></a> **`getCurrentDeviceProperties`**（`::ChunkKDAFwdRecompWU`）。读取当前 CUDA device 的实际属性，不能仅据构建 target 替代。无显式数据实参。 [实际使用处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm100.cu#L185)

<a id="api-6063add7a248a"></a> **`make_tensor`**（`::select_tensor`）。把具体存储引擎/指针及逻辑布局组合为 tensor view。实参 `std::forward<Tensor>(t).data()`, `make_composed_layout( std::forward<Tensor>(t).layout().layout_a(), std::forward<Tensor>(t).layout().offset(), select<Is...>(std::forward<Tensor>(t).layout().layout_b()) )`。 [实际使用处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/common/cute_ext.hpp#L58)

<a id="api-c49754670b3b3"></a> **`tcgen05_after_thread_sync`**（`::fwd_epilogue_t2r_kk`）。在跨线程同步后建立后继 tcgen 操作的相应次序。无显式数据实参。 [实际使用处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/fwd_helpers.hpp#L590)

<a id="api-4f5d8cd4306e4"></a> **`tcgen05_after_thread_sync`**（`::fwd_epilogue_t2r_qk`）。在跨线程同步后建立后继 tcgen 操作的相应次序。无显式数据实参。 [实际使用处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/fwd_helpers.hpp#L536)

<a id="api-dda31abf763a8"></a> **`tcgen05_before_thread_sync`**（`::fwd_epilogue_t2r_kk`）。在跨线程同步前建立该形式要求的 tcgen 操作次序。无显式数据实参。 [实际使用处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/fwd_helpers.hpp#L593)

<a id="api-daefd212b748f"></a> **`tcgen05_before_thread_sync`**（`::fwd_epilogue_t2r_qk`）。在跨线程同步前建立该形式要求的 tcgen 操作次序。无显式数据实参。 [实际使用处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/fwd_helpers.hpp#L539)

[返回cula 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
