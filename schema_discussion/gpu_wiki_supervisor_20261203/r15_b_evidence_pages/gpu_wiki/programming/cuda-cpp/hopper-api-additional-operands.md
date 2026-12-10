# HOPPER · 算法实参和分发对象

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-f47dd71497f6228"></a> `CUTLASS_DEVICE cute::tuple<int, int> get_m_block_min_max`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `seqlen_k, kBlockN`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L23)

<a id="operand-de3da2fc660bc44"></a> `CUTLASS_DEVICE cute::tuple<int, int> get_m_block_min_max`。向上对齐到给定粒度后再分配或切块。实参 `attention_chunk_divmod, n_idx`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L31)

<a id="operand-ab612dee99f9ecc"></a> `CUTLASS_DEVICE cute::tuple<int, int> get_m_block_min_max`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `n_idx_right, kBlockN`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L33)

<a id="operand-9280c39c96e3811"></a> `CUTLASS_DEVICE cute::tuple<int, int> get_m_block_min_max`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `n_block_max - n_block_min, num_splits_actual`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L52)

<a id="operand-546dc32fb1b82e8"></a> `CUTLASS_DEVICE cute::tuple<int, int> get_m_block_min_max`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `idx_k_new_max, kBlockN`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L76)

<a id="operand-a61dbada7c00988"></a> `CUTLASS_DEVICE cute::tuple<int, int> get_m_block_min_max`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `seqlen_q, kBlockM`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L90)

<a id="operand-cfffbede4d3c504"></a> `CUTLASS_DEVICE cute::tuple<int, int> get_m_block_min_max`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `sink_token_length, kBlockN`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L92)

<a id="operand-ff2fd2abda041ad"></a> `CUTLASS_DEVICE cute::tuple<int, int> get_m_block_min_max`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `(n_block + 1) * kBlockN + seqlen_q - seqlen_k + window_size_left, kBlockM`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L93)

<a id="operand-51d4d9df346d387"></a> `before_softmax`。把给定指针/引擎和布局组成 view。实参 `make_inttuple_iter(select<1,0>(index_base)), make_layout(index_shape, index_stride)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_fusion.hpp#L226)

<a id="operand-7000211bd6e0032"></a> `before_softmax`。把给定指针/引擎和布局组成 view。实参 `make_inttuple_iter(select<1,0>(index_base)), make_layout(index_shape, index_stride)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_fusion.hpp#L226)

<a id="operand-4bb9ec3883ad485"></a> `get_n_block_min_before_local_mask`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `n_idx_left, kBlockN`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L134)

<a id="operand-88b74a19a522344"></a> `get_n_block_min_causal_local_mask`。向上对齐到给定粒度后再分配或切块。实参 `attention_chunk_divmod, n_idx`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L115)

<a id="operand-0a16a2df15bbfee"></a> `shape_string`。把给定操作应用到范围内每个输入。实参 `shape, [&](auto s) { ss << 'x' << int(cute::size(s)); }`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/utils.hpp#L76)

<a id="operand-8b0b8b08a57a16c"></a> `shape_string`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `s`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/utils.hpp#L76)

<a id="operand-56db1026d477737"></a> `to_underlying_arguments`。向上对齐到给定粒度后再分配或切块。实参 `ceil_div(size<2>(problem_size), size<0>(tile_shape)), size<0>(cluster_shape)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_tile_scheduler.hpp#L121)

<a id="operand-6cd82367de325a5"></a> `to_underlying_arguments`。向上对齐到给定粒度后再分配或切块。实参 `ceil_div(size<2>(problem_size), size<0>(tile_shape)), size<0>(cluster_shape)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_tile_scheduler.hpp#L121)

[返回HOPPER 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-294a2096a)
