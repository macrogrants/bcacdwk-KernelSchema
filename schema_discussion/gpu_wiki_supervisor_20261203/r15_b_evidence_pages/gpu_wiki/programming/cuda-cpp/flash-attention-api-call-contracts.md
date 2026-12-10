# flash-attention · 按真实参数检查库调用

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-3777747875fa8"></a> **`CUTE_INVALID_CONTROL_PATH`**（`SM90_BULK_REDUCE_ADD::copy`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `"Trying to use BULK_REDUCE_ADD without CUTE_ARCH_TMA_SM90_ENABLED."`。 [实际使用处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/copy_sm90_bulk_reduce.hpp#L27)

<a id="api-757d5a3231eb3"></a> **`CUTE_INVALID_CONTROL_PATH`**（`SM90_BULK_REDUCE_ADD::copy`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `"Trying to use BULK_REDUCE_ADD without CUTE_ARCH_TMA_SM90_ENABLED."`。 [实际使用处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/copy_sm90_bulk_reduce.hpp#L42)

<a id="api-c7e767083f0c2"></a> **`cast_smem_ptr_to_uint`**（`SM90_BULK_REDUCE_ADD::copy`）。将 shared 指针转换为底层指令接受的共享地址表示。实参 `smem_ptr`。 [实际使用处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/copy_sm90_bulk_reduce.hpp#L21)

<a id="api-709c345efd266"></a> **`cast_smem_ptr_to_uint`**（`SM90_BULK_REDUCE_ADD::copy`）。将 shared 指针转换为底层指令接受的共享地址表示。实参 `smem_ptr`。 [实际使用处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/copy_sm90_bulk_reduce.hpp#L36)

<a id="api-cf28d45989009"></a> **`round_down`**（`::get_n_block_min_before_local_mask`）。向下对齐到给定粒度。实参 `attention_chunk_divmod`, `n_idx`。 [实际使用处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L132)

<a id="api-55162b9e18b47"></a> **`round_down`**（`BlockMN::cute`）。向下对齐到给定粒度。实参 `attention_chunk_divmod`, `n_idx`。 [实际使用处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/block.h#L42)

[返回flash-attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
