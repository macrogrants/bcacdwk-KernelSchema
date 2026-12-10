# cute.make_tiled_copy_tv · 调用时的参数与作用域（2）

按 tv 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1a38ca72f4f2ed"></a> `run_la_decode_kernel_big_batch_pretranspose`：copy atom为 `copy_atom`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [la_decode.py 第 444 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L444)

<a id="args-0cc6771a73eeab"></a> `run_la_decode_kernel_small_batch_pretranspose`：copy atom为 `copy_atom`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [la_decode.py 第 528 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L528)

<a id="args-6e4b3df795f1ed"></a> `sgemm_host`：copy atom为 `async_copy_atom_a`，目标分片/映射为 `thr_layout_a`，值或线程布局为 `val_layout_a`。 [mma_atom.py 第 151 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L151)

<a id="args-fb12801d5545e7"></a> `sgemm_host`：copy atom为 `async_copy_atom_b`，目标分片/映射为 `thr_layout_b`，值或线程布局为 `val_layout_b`。 [mma_atom.py 第 152 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L152)

<a id="args-a3e982aa0bdc5a"></a> `store_h_smem_to_gmem`：copy atom为 `atom_store`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [recurrent_kda.py 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L99)

<a id="args-2e95d93e334ea2"></a> `tiled_copy_1d`：copy atom为 `copy_atom`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [copy_utils.py 第 245 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L245)

<a id="args-14ccd6b376e57e"></a> `tiled_copy_2d`：copy atom为 `copy_atom`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [copy_utils.py 第 264 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L264)

[返回cute.make_tiled_copy_tv 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
