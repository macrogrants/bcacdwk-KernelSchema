# PORTABLE · 调用与编译的必要条件（21）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-feb2850fd31276"></a> `self.tile_description.math_instruction.element_a == self.tile_description.math_instruction.element_accumulator`。当 `self.tile_description.math_instruction.element_a` 等于 `self.tile_description.math_instruction.element_accumulator` 成立时，返回预设值。 [generator.py 第 1003 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1003)

<a id="read-c8cffabaaccac6"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [rank_k_operation.py 第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/rank_k_operation.py#L105)

<a id="read-8197ffb82cb33a"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [generator.py 第 981 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L981)

<a id="read-36fec0d710d231"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [rank_2k_operation.py 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/rank_2k_operation.py#L107)

<a id="read-61c2df9452aa27"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [generator.py 第 981 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L981)

<a id="read-6f285c82cf248d"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [symm_operation.py 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/symm_operation.py#L107)

<a id="read-63a4b5c5ceba3c"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [generator.py 第 981 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L981)

<a id="read-02fa37aa6ce80c"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [trmm_operation.py 第 105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/trmm_operation.py#L105)

<a id="read-09212fcabf9ab3"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [generator.py 第 981 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L981)

<a id="read-75fe8ae3b482fd"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [gemm_operation.py 第 1600 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1600)

<a id="read-40c859e33cba7a"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [gemm_operation.py 第 1600 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1600)

<a id="read-8d50c43e3c24e3"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [symm_operation.py 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/symm_operation.py#L107)

<a id="read-462e477a4e1ec7"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [trmm_operation.py 第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/trmm_operation.py#L105)

<a id="read-33006bfe1668aa"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [rank_k_operation.py 第 105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/rank_k_operation.py#L105)

<a id="read-ef4855289c6ae7"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [rank_2k_operation.py 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/rank_2k_operation.py#L107)

<a id="read-10203bba6bb205"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [generator.py 第 981 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L981)

<a id="read-53e3a0a040fa27"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [generator.py 第 981 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L981)

<a id="read-c6559cba2ee60a"></a> `self.tile_description.math_instruction.math_operation == MathOperation.multiply_add_complex_gaussian`。当 `self.tile_description.math_instruction.math_operation` 等于 `MathOperation.multiply_add_complex_gaussian` 成立时，转到局部返回分支。 [gemm_operation.py 第 1593 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1593)

<a id="read-de166a551f2880"></a> `seq_lens.device != device`。当 `seq_lens.device` 不等于 `device` 成立时，拒绝或抛错。 [_core.py 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L501)

<a id="read-b58bba52126cc4"></a> `seq_lens.dtype != torch.int32`。当 `seq_lens.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [_core.py 第 499 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L499)

<a id="read-2b37bb490e0693"></a> `seq_lens.ndim == 1 and seq_lens.numel() == batch_size`。当 （`seq_lens.ndim` 等于 `1`） 且 （`seq_lens.numel()` 等于 `batch_size`） 成立时，返回 None。 [_core.py 第 511 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L511)

<a id="read-1af4f4fa996548"></a> `seq_lens.ndim == 1 and seq_lens.numel() == flat_tokens`。当 （`seq_lens.ndim` 等于 `1`） 且 （`seq_lens.numel()` 等于 `flat_tokens`） 成立时，转到局部返回分支。 [_core.py 第 509 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L509)

<a id="read-4de94c72650489"></a> `seq_lens.ndim == 2 and tuple(seq_lens.shape) == (batch_size, q_len_per_request)`。当 （`seq_lens.ndim` 等于 `2`） 且 （`tuple(seq_lens.shape)` 等于 `(batch_size, q_len_per_request)`） 成立时，转到局部返回分支。 [_core.py 第 504 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L504)

<a id="read-7ba36020215799"></a> `session_archive is None`。当 `session_archive` 对象是 `None` 成立时，拒绝或抛错。 [campaign.py 第 1276 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/campaign.py#L1276)

<a id="read-0bbdcbfdc52895"></a> `set(values).intersection(by_shape)`。当 `set(values).intersection(by_shape)` 成立时，拒绝或抛错。 [native_abba.py 第 339 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L339)

<a id="read-28e037fb5e4426"></a> `sf.dtype == torch.float and gran == (1, 128) and (get_device_arch() == <literal>)`。当 （`sf.dtype` 等于 `torch.float`） 且 （`gran` 等于 `(1, 128)`） 且 （`get_device_arch()` 等于 `'90a'`） 成立时，拒绝或抛错。 [deep_gemm.py 第 218 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L218)

<a id="read-527992edc528e7"></a> `sf.dtype == torch.float and gran == (128, 128) and (get_device_arch() == <literal>)`。当 （`sf.dtype` 等于 `torch.float`） 且 （`gran` 等于 `(128, 128)`） 且 （`get_device_arch()` 等于 `'90a'`） 成立时，拒绝或抛错。 [deep_gemm.py 第 239 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L239)

<a id="read-b74880ce5a6624"></a> `sf_out.device != device`。当 `sf_out.device` 不等于 `device` 成立时，拒绝或抛错。 [__init__.py 第 1040 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1040)

<a id="read-d1e3808b910f8e"></a> `sf_out.dtype != torch.uint8`。当 `sf_out.dtype` 不等于 `torch.uint8` 成立时，拒绝或抛错。 [__init__.py 第 1038 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1038)

<a id="read-79f3ec138e55f7"></a> `sf_swizzle_layout == SfLayout.layout_8x4`。当 `sf_swizzle_layout` 等于 `SfLayout.layout_8x4` 成立时，拒绝或抛错。 [fp8_quantization.py 第 68 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L68)

<a id="read-049179b7fb71a5"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 8221 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8221)

<a id="read-4152cd78d7ae8e"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 9871 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9871)

<a id="read-23d42a99067c9f"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 10016 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10016)

<a id="read-34c80a68986e29"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 9359 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9359)

<a id="read-c87fc1ed41f6be"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11248)

<a id="read-7bb2581f06fb88"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11404 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11404)

<a id="read-57b0cae4bead66"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11568 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11568)

<a id="read-5eb9db31feab22"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11687 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11687)

<a id="read-e9cf10afe74279"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 9311 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9311)

<a id="read-9e5de26c367204"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 10969 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10969)

<a id="read-4972c1f9904d53"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11114 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11114)

<a id="read-7ac884b02999ec"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11274 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11274)

<a id="read-79803691b2972b"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11393 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11393)

<a id="read-85029f9b0110e6"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 9336 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9336)

<a id="read-a938fc1f7acc95"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11223 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11223)

<a id="read-22d670bc71740d"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11371 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11371)

<a id="read-4fd842567e9c50"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11535 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11535)

<a id="read-124081ef9f81cc"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11654 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11654)

<a id="read-cda52d7d309249"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 7773 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7773)

<a id="read-2183e6ce77c3ef"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 9311 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9311)

<a id="read-8767b319d2e4fe"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 10969 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10969)

<a id="read-f2b4ac8c290cf5"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11114 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11114)

<a id="read-9f27d86454262d"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11274 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11274)

<a id="read-713c7b9e1f8dff"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11393 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11393)

<a id="read-2cf8adce1c0176"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 9336 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9336)

<a id="read-32321ac1e71c3d"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11225 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11225)

<a id="read-0b842d8ef0f07a"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11381 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11381)

<a id="read-ce3f45ffc4069d"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11545 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11545)

<a id="read-c6efdaa3f24c67"></a> `sfdtype[<literal>] == DataType.void`。当 `sfdtype['type']` 等于 `DataType.void` 成立时，转到局部返回分支。 [generator.py 第 11664 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11664)

<a id="read-31ba23949a7c29"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 7682 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7682)

<a id="read-00057ff2d517aa"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 7913 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7913)

<a id="read-db8538b706ed6f"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8009 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8009)

<a id="read-6087cef7601a1a"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8241)

<a id="read-2620a6e18ef867"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8543 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8543)

<a id="read-8e105c83fd0d7d"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8724 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8724)

<a id="read-a6a4e4e731885a"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 9081 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9081)

<a id="read-c5af37fda69533"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 7961 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7961)

<a id="read-5ebc09c180cfea"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8193 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8193)

<a id="read-c9956f6a88065e"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8495 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8495)

<a id="read-2eb699fa78232a"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8676 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8676)

<a id="read-5b64f3648ecac9"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 9033 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9033)

<a id="read-92d34968604fdd"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 7986 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7986)

<a id="read-25c833c7c80e67"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8218 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8218)

<a id="read-7e90a69be97be9"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8520 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8520)

<a id="read-f9c4d420f839ef"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8701 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8701)

<a id="read-840aeb197a1cd8"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 9058 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9058)

<a id="read-d0f2c1a9492676"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8026 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8026)

<a id="read-b47240446241af"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 7961 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7961)

<a id="read-7b803d9504768e"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8193 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8193)

<a id="read-a9e86c79632297"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8495 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8495)

<a id="read-42f606da4a1c2b"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8676 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8676)

<a id="read-e110b533062f1a"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 9033 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9033)

<a id="read-f7e40d2f7a09a9"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 7986 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7986)

<a id="read-0625f053a0dec9"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8218 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8218)

<a id="read-958b18ca0826d9"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8520 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8520)

<a id="read-00d8855ff197fb"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 8701 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8701)

<a id="read-14e6f2a28985ba"></a> `sfdtype[<literal>] == DataType.void or grouped`。当 （`sfdtype['type']` 等于 `DataType.void`） 或 （`grouped`） 成立时，转到局部返回分支。 [generator.py 第 9058 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9058)

<a id="read-8c856c5c69310f"></a> `shape is not None and tensor is not None`。当 （`shape` 对象不同于 `None`） 且 （`tensor` 对象不同于 `None`） 成立时，拒绝或抛错。 [tensor.py 第 57 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/tensor.py#L57)

<a id="read-e0c36e41475eec"></a> `shape not in shapes`。当 `shape` 不属于 `shapes` 成立时，拒绝或抛错。 [diagnostic_preparation.py 第 28 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/diagnostic_preparation.py#L28)

<a id="read-1c7130b606e5b6"></a> `shard_input.shape[0] > buffer_M`。当 `shard_input.shape[0]` 大于 `buffer_M` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 977 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L977)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
