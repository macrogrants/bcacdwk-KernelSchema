# Python 调用 · 可实例化的 dtype 与 tile（4）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-14840fdb49dcf4"></a> `get_build_cuda_cflags`。该版生成器/测试为 `extra_cuda_cflags` 提供的候选输入是 `[]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/flash_attn_mma.py#L154)

<a id="python-c3f3b390603802"></a> `is_tile_desc_valid`。该版生成器/测试为 `(element_a, element_b, element_accum)` 提供的候选输入是 `(tile_description.math_instruction.element_a, tile_description.math_instruction.element_b, tile_description.math_instruction.element_accumulator)`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L285)

<a id="python-39527bc5c8cea4"></a> `is_tile_desc_valid`。该版生成器/测试为 `(element_a, element_b, element_accum)` 提供的候选输入是 `(tile_description.math_instruction.element_a, tile_description.math_instruction.element_b, tile_description.math_instruction.element_accumulator)`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L285)

<a id="python-3683c6fb49c492"></a> `is_tile_desc_valid`。该版生成器/测试为 `(element_a, element_b, element_accum)` 提供的候选输入是 `(tile_description.math_instruction.element_a, tile_description.math_instruction.element_b, tile_description.math_instruction.element_accumulator)`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L285)

<a id="python-51a2eb038ba0f9"></a> `parse_dtype`。该版生成器/测试为 `dtype_map` 提供的候选输入是 `{'fp32': torch.float32, 'float32': torch.float32, 'fp16': torch.float16, 'float16': torch.float16, 'half': torch.float16, 'bf16': torch.bfloat16, 'bfloat16': torch.bfloat16}`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_topk.py#L598)

[返回Python 调用 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)
