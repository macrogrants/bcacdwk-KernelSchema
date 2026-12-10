# PORTABLE · 读具名调用的输入（1）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-f6d037e0dd6deb"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `layout, Layout(_list_to_tuple(permuted_splitted_shape))`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `splitted_layout, Layout(new_shape)`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `merged_layout, Layout(new_shape)`。 [layout_algorithm.py 第 210 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L210)

<a id="read-13283fa3491be8"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `layout, Layout(_list_to_tuple(permuted_splitted_shape))`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `splitted_layout, Layout(new_shape)`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `merged_layout, Layout(new_shape)`。 [layout_algorithm.py 第 210 行等 3 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L210)

<a id="read-5a3e60fbb77e27"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `layout, Layout(_list_to_tuple(permuted_splitted_shape))`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `splitted_layout, Layout(new_shape)`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `merged_layout, Layout(new_shape)`。 [layout_algorithm.py 第 210 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L210)

<a id="read-dd0dc673d1731c"></a> `cute.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `shape, stage`。 [tmem.py 第 241 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L241)

<a id="read-c76435c53c61db"></a> `cute.arch.block_dim`。读取执行坐标或选择执行者；warp leader 与整个参与 warp 的集体操作需分别核对。。本调用没有显式数据实参。 [sgemm.py 第 10 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/sgemm.py#L10)

<a id="read-16328af81fe2bd"></a> `cute.arch.block_dim`。读取执行坐标或选择执行者；warp leader 与整个参与 warp 的集体操作需分别核对。。本调用没有显式数据实参。 [core.py 第 55 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L55)

<a id="read-d1a44437221d75"></a> `cute.arch.block_idx`。读取当前 CTA 在 grid 的坐标。本调用没有显式数据实参。 [softmax.py 第 99 行等 4 处](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L99)

<a id="read-91bda20d70b20e"></a> `cute.arch.block_idx`。读取当前 CTA 在 grid 的坐标。本调用没有显式数据实参。 [cross_entropy.py 第 129 行等 3 处](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L129)

<a id="read-d8382b74e7e429"></a> `cute.arch.block_idx`。读取当前 CTA 在 grid 的坐标。本调用没有显式数据实参。 [rmsnorm.py 第 161 行等 5 处](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L161)

<a id="read-a6acbebaa97ad6"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 [block_sparse_utils.py 第 690 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L690)

<a id="read-aa0614c3d09fe1"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 [block_sparse_utils.py 第 790 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L790)

<a id="read-f68263daa8dadc"></a> `cute.arch.thread_idx`。读取线程在 CTA 的坐标。本调用没有显式数据实参。 [utils.py 第 421 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L421)

<a id="read-ce9316acb7c5e8"></a> `cute.arch.thread_idx`。读取线程在 CTA 的坐标。本调用没有显式数据实参。 [utils.py 第 502 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L502)

<a id="read-3b99949e6a2d07"></a> `cute.arch.thread_idx`。读取线程在 CTA 的坐标。本调用没有显式数据实参。 [__init__.py 第 395 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L395)

<a id="read-fbc02b188feadb"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd.py 第 402 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L402)

<a id="read-35c6b207ac7c6d"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [ssd_kernel.py 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L771)

<a id="read-fc6f874a7d78b8"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd.py 第 409 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L409)

<a id="read-7d8484c752b4a1"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [inv.py 第 448 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L448)

<a id="read-4f0e40bd462945"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [block_sparse_utils.py 第 690 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L690)

<a id="read-0f61a055186f03"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [collective_inverse_hmma.py 第 259 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L259)

<a id="read-b7f432a58d1a74"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [mla_decode.py 第 355 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L355)

<a id="read-3d72cacb8ea58f"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [mla_decode_fp16.py 第 927 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L927)

<a id="read-db955fc4644479"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [examples.py 第 26 行等 2 处](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/examples.py#L26)

<a id="read-3ebe2c1eadd2a8"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [mla_decode_fp8.py 第 359 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L359)

<a id="read-47bcb380f30df5"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [pre_scan.py 第 507 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L507)

<a id="read-6b074c58ff5bdb"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [prefill.py 第 383 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L383)

<a id="read-44e3cfe2e74e5f"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [block_sparse_utils.py 第 790 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L790)

<a id="read-a4db9f15f8fd6c"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [reduce.py 第 58 行等 3 处](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L58)

<a id="read-9c8526534a5f50"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [rmsnorm.py 第 711 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L711)

<a id="read-47232ea5464a0d"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [mla_decode_fp8.py 第 1038 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1038)

<a id="read-5d5ab54eb3c8b6"></a> `cute.filter_zeros`。去除零 stride 维所造成的重复覆盖。实际传入 `smem_layout`。 [utils.py 第 566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L566)

<a id="read-51d300990fb318"></a> `cute.filter_zeros`。去除零 stride 维所造成的重复覆盖。实际传入 `smem_layout`。 [utils.py 第 652 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L652)

<a id="read-d7781a13393836"></a> `cute.full_like`。按参照 tensor 的形状和表示构造给定填充值的对象。实际传入 `abs_diff, 2`。 [score_mod_definitions.py 第 63 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L63)

<a id="read-5f7a9370affbdd"></a> `cute.full_like`。按参照 tensor 的形状和表示构造给定填充值的对象。实际传入 `abs_diff, 2`。 [score_mod_definitions.py 第 63 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L63)

<a id="read-ed71e9361fa8e3"></a> `cute.full_like`。按参照 tensor 的形状和表示构造给定填充值的对象。实际传入 `b_idx, 1`。 [score_mod_definitions.py 第 334 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L334)

<a id="read-81387690462180"></a> `cute.full_like`。按参照 tensor 的形状和表示构造给定填充值的对象。实际传入 `b_idx, 1`。 [score_mod_definitions.py 第 334 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L334)

<a id="read-c703581118ef15"></a> `cute.make_copy_atom`。将拷贝操作与元素表示合为 atom。实际传入 `tcgen05.Ld16x256bOp(Repetition(8), Pack.NONE), Float32`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.CopyUniversalOp(), Float32`。 [test_ptx_umma_masked.py 第 212 行等 2 处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L212)

<a id="read-9eb2d4a8aea11e"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `2`。 [gemm_dact.py 第 160 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L160)

<a id="read-edf2524e91348b"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `2`。 [gemm_dact.py 第 163 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L163)

<a id="read-9757d4d78788eb"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `2`。 [gemm_norm_act.py 第 137 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L137)

<a id="read-88d2af124b6f5a"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `frg_tile`。 [softmax.py 第 361 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L361)

<a id="read-c023816df53fe7"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `frg_tile`。 [softmax.py 第 420 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L420)

<a id="read-9f73929b260eb4"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `frg_tile`。 [softmax.py 第 251 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L251)

<a id="read-535b123db84cae"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `frg_tile`。 [softmax.py 第 310 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L310)

<a id="read-071352ab711ab5"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `shape, stride=stride`。 [layout_utils.py 第 31 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L31)

<a id="read-543765b15a623f"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `shape, stride=stride`。 [layout_utils.py 第 37 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L37)

<a id="read-9a1974ec3624b7"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `shape, stride=stride`。 [layout_utils.py 第 292 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L292)

<a id="read-36b0ab4b17005d"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `shape, stride=stride`。 [layout_utils.py 第 309 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L309)

<a id="read-ca7d1826753fdf"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `shape, stride=stride`。 [layout_utils.py 第 326 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L326)

<a id="read-ffa6b3f68f83e8"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `shape, stride=stride`。 [layout_utils.py 第 343 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L343)

<a id="read-81b0b3c7bb7996"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `shape[2], stride=sf_strides[0]`。 [layout_utils.py 第 384 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L384)

<a id="read-902eca57894d82"></a> `cute.make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `tensor.shape, stride=new_stride`。 [epi_utils.py 第 24 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_utils.py#L24)

<a id="read-6967e2e9ee612a"></a> `cute.make_ordered_layout`。从形状与显式的维度顺序推导紧凑步长。实际传入 `shape, order=order`。 [layout_utils.py 第 14 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L14)

<a id="read-543a3d3e3274dc"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `X`。 [mask.py 第 87 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L87)

<a id="read-da9002437d7ff5"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `X`。 [mask.py 第 52 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L52)

<a id="read-ed88e22955571d"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `X`。 [mask.py 第 78 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L78)

<a id="read-cfc1ce2ac82a3c"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `acc_layout.shape[0]`。 [layout_utils.py 第 214 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L214)

<a id="read-8add461d523aab"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `mQ.shape[0]`。 [seqlen_info.py 第 157 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/seqlen_info.py#L157)

<a id="read-8b7c89ba68f6d0"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `mQ.shape[0]`。 [seqlen_info.py 第 162 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/seqlen_info.py#L162)

<a id="read-bd4be10a8df70a"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `mQ.shape[0]`。 [seqlen_info.py 第 172 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L172)

<a id="read-f3f9721da165e1"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `mQ.shape[0]`。 [seqlen_info.py 第 177 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L177)

<a id="read-1b2c1049cee1fe"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `mQ.shape[0]`。 [seqlen_info.py 第 161 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/seqlen_info.py#L161)

<a id="read-466c899805d85a"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `mQ.shape[0]`。 [seqlen_info.py 第 166 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/seqlen_info.py#L166)

<a id="read-40419b1a04abd9"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `sVec`。 [layout_utils.py 第 283 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L283)

<a id="read-dd3d99a703fe07"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `sVec`。 [layout_utils.py 第 300 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L300)

<a id="read-37b37a74d29b5b"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `sVec`。 [layout_utils.py 第 317 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L317)

<a id="read-6862dea26b297f"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `sVec`。 [layout_utils.py 第 334 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L334)

<a id="read-7d06b31d57b5ca"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `smem_layout`。 [tma.py 第 246 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L246)

<a id="read-61a961a23e198d"></a> `cute.recast_ptr`。按目标元素及空间重新解释指针。实际传入 `acc.iterator, dtype=dtype`。 [tmem.py 第 242 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L242)

<a id="read-f9a585641df026"></a> `cute.recast_ptr`。按目标元素及空间重新解释指针。实际传入 `tmem_ptr, dtype=fake.element_type`。 [tensor_spec.py 第 1082 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1082)

<a id="read-7e51a4ba355ea0"></a> `cute.recast_tensor`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。实际传入 `src, Complex64`。 [complex.py 第 254 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/complex.py#L254)

<a id="read-f6ca4db23f1f75"></a> `cute.recast_tensor`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。实际传入 `t, Int32`。 [layout_utils.py 第 44 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L44)

<a id="read-00c7ac772c88f5"></a> `cute.recast_tensor`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。实际传入 `tRS_rC, implicit_dtype`。 [gemm_dact.py 第 137 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L137)

<a id="read-cb25ed89f6c854"></a> `cute.recast_tensor`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。实际传入 `tRS_rdXY_f16x2, Float32`。 [gemm_dact.py 第 190 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L190)

<a id="read-faf5d049c24a9d"></a> `cute.select`。按 mode 序号选择子结构，顺序影响输出坐标。实际传入 `a.layout, mode`。 [layout_utils.py 第 18 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L18)

<a id="read-1c801194588057"></a> `cute.select`。按 mode 序号选择子结构，顺序影响输出坐标。实际传入 `self.smem_layout(), mode=modes`。 [tensor_spec.py 第 306 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L306)

<a id="read-04d388510d3721"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_mn.shape[0]`。 [mask.py 第 295 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L295)

<a id="read-97da278a32b6ec"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_mn.shape[0]`。 [mask.py 第 238 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L238)

<a id="read-36098a49863b86"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_mn.shape[0]`。 [mask.py 第 252 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L252)

<a id="read-8090280031130f"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row.shape`。 [softmax.py 第 336 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L336)

<a id="read-77a371d3bf2ba0"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row.shape`。 [softmax.py 第 356 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L356)

<a id="read-fbefb72581117f"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row.shape`。 [softmax.py 第 398 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L398)

<a id="read-eb2d2f4f9fd814"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row.shape`。 [softmax.py 第 228 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L228)

<a id="read-c5c422fd1a2a91"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row.shape`。 [softmax.py 第 246 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L246)

<a id="read-815e38de6c9b15"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row.shape`。 [softmax.py 第 288 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L288)

<a id="read-05f3faf9b43fd5"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row`。 [softmax.py 第 360 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L360)

<a id="read-97cb53db74f443"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row`。 [softmax.py 第 419 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L419)

<a id="read-4f9a625cbc038b"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row`。 [softmax.py 第 250 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L250)

<a id="read-ba95666db20a0f"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `acc_S_row`。 [softmax.py 第 309 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L309)

<a id="read-de975075d76134"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `row_scale`。 [softmax.py 第 238 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L238)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
