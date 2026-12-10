# PORTABLE · 调用与编译的必要条件（15）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-9a27c54ea6ed96"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L126)

<a id="read-02492ecec7afe3"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L135)

<a id="read-b7a2957343c512"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [gemm_testbed.py 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L212)

<a id="read-495eaa9777ad26"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [gemm_testbed.py 第 212 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L212)

<a id="read-24508a83b08646"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 123 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L123)

<a id="read-1fac7d903de4b9"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 132 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L132)

<a id="read-966f10b4be4a55"></a> `layout == LayoutType.TensorNDHWC or layout == LayoutType.TensorKCSRT`。当 （`layout` 等于 `LayoutType.TensorNDHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSRT`） 成立时，转到局部返回分支。 [generator.py 第 1066 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1066)

<a id="read-2c035ba48fa7a2"></a> `layout == LayoutType.TensorNDHWC or layout == LayoutType.TensorKCSRT`。当 （`layout` 等于 `LayoutType.TensorNDHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSRT`） 成立时，转到局部返回分支。 [generator.py 第 1066 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1066)

<a id="read-d85b9af4dff5ae"></a> `layout == LayoutType.TensorNDHWC or layout == LayoutType.TensorKCSRT`。当 （`layout` 等于 `LayoutType.TensorNDHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSRT`） 成立时，转到局部返回分支。 [generator.py 第 1066 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1066)

<a id="read-f2020aefc51023"></a> `layout == LayoutType.TensorNDHWC or layout == LayoutType.TensorKCSRT`。当 （`layout` 等于 `LayoutType.TensorNDHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSRT`） 成立时，转到局部返回分支。 [generator.py 第 1066 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1066)

<a id="read-e38b3f99eb8642"></a> `layout == LayoutType.TensorNDHWC or layout == LayoutType.TensorKCSRT`。当 （`layout` 等于 `LayoutType.TensorNDHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSRT`） 成立时，转到局部返回分支。 [generator.py 第 1073 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1073)

<a id="read-acaebcebdc2454"></a> `layout == LayoutType.TensorNDHWC or layout == LayoutType.TensorKCSRT`。当 （`layout` 等于 `LayoutType.TensorNDHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSRT`） 成立时，转到局部返回分支。 [generator.py 第 1066 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1066)

<a id="read-cffd8aaa5785da"></a> `layout == LayoutType.TensorNDHWC or layout == LayoutType.TensorKCSRT`。当 （`layout` 等于 `LayoutType.TensorNDHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSRT`） 成立时，转到局部返回分支。 [generator.py 第 1066 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1066)

<a id="read-8348efea4af12d"></a> `layout == LayoutType.TensorNHWC or layout == LayoutType.TensorKCSR`。当 （`layout` 等于 `LayoutType.TensorNHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSR`） 成立时，转到局部返回分支。 [generator.py 第 1064 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1064)

<a id="read-e88c44aa0a5142"></a> `layout == LayoutType.TensorNHWC or layout == LayoutType.TensorKCSR`。当 （`layout` 等于 `LayoutType.TensorNHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSR`） 成立时，转到局部返回分支。 [generator.py 第 1064 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1064)

<a id="read-dc4600343dee99"></a> `layout == LayoutType.TensorNHWC or layout == LayoutType.TensorKCSR`。当 （`layout` 等于 `LayoutType.TensorNHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSR`） 成立时，转到局部返回分支。 [generator.py 第 1064 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1064)

<a id="read-56ea8040344051"></a> `layout == LayoutType.TensorNHWC or layout == LayoutType.TensorKCSR`。当 （`layout` 等于 `LayoutType.TensorNHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSR`） 成立时，转到局部返回分支。 [generator.py 第 1064 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1064)

<a id="read-7cf3232d46df32"></a> `layout == LayoutType.TensorNHWC or layout == LayoutType.TensorKCSR`。当 （`layout` 等于 `LayoutType.TensorNHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSR`） 成立时，转到局部返回分支。 [generator.py 第 1071 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1071)

<a id="read-52e47f23625506"></a> `layout == LayoutType.TensorNHWC or layout == LayoutType.TensorKCSR`。当 （`layout` 等于 `LayoutType.TensorNHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSR`） 成立时，转到局部返回分支。 [generator.py 第 1064 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1064)

<a id="read-b9b5582b883fe9"></a> `layout == LayoutType.TensorNHWC or layout == LayoutType.TensorKCSR`。当 （`layout` 等于 `LayoutType.TensorNHWC`） 或 （`layout` 等于 `LayoutType.TensorKCSR`） 成立时，转到局部返回分支。 [generator.py 第 1064 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1064)

<a id="read-74352772437615"></a> `layout_code == QuantizationSFLayout.SWIZZLED_8x4`。当 `layout_code` 等于 `QuantizationSFLayout.SWIZZLED_8x4` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 647 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L647)

<a id="read-bf02d80351d979"></a> `layout_tag is not None and tensor is not None`。当 （`layout_tag` 对象不同于 `None`） 且 （`tensor` 对象不同于 `None`） 成立时，拒绝或抛错。 [tensor.py 第 59 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/tensor.py#L59)

<a id="read-3608f60338e869"></a> `ld % alignment == 0`。当 `ld % alignment` 等于 `0` 成立时，转到局部返回分支。 [library_defaults.py 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/library_defaults.py#L189)

<a id="read-5f9afa3b68f46c"></a> `ld % alignment == 0`。当 `ld % alignment` 等于 `0` 成立时，转到局部返回分支。 [library_defaults.py 第 207 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L207)

<a id="read-29994ee857e223"></a> `ld % alignment == 0`。当 `ld % alignment` 等于 `0` 成立时，转到局部返回分支。 [library_defaults.py 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/library_defaults.py#L189)

<a id="read-84a1c5761f71d3"></a> `len(cluster_shape) != 3`。当 `len(cluster_shape)` 不等于 `3` 成立时，转到局部返回分支。 [check.py 第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L170)

<a id="read-ed2713d5c1725c"></a> `len(cluster_shape) != 3`。当 `len(cluster_shape)` 不等于 `3` 成立时，转到局部返回分支。 [check.py 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L170)

<a id="read-289be39ceedf0e"></a> `len(cluster_shape) != 3`。当 `len(cluster_shape)` 不等于 `3` 成立时，转到局部返回分支。 [check.py 第 168 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L168)

<a id="read-ae6098f4400a71"></a> `len(devices) != 1`。当 `len(devices)` 不等于 `1` 成立时，拒绝或抛错。 [bench.py 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/benchmarks/scripts/cccl/bench/bench.py#L57)

<a id="read-f309062f552e16"></a> `len(inp.shape) != 2`。当 `len(inp.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 890 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L890)

<a id="read-766ba135c8a24d"></a> `len(input.shape) != 2`。当 `len(input.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 423 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L423)

<a id="read-14e8f117a0e60f"></a> `len(input.shape) != 2`。当 `len(input.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 510 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L510)

<a id="read-43924bd4ed4e6e"></a> `len(input.shape) != 2`。当 `len(input.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 630 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L630)

<a id="read-b8ed2c90650250"></a> `len(input_shape) == 0 and len(output_shape) == 0`。当 （`len(input_shape)` 等于 `0`） 且 （`len(output_shape)` 等于 `0`） 成立时，转到局部返回分支。 [layout_nodes.py 第 220 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_nodes.py#L220)

<a id="read-ec4543ee8d2a45"></a> `len(normed_output.shape) != 2`。当 `len(normed_output.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 991 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L991)

<a id="read-486c6f527ace64"></a> `len(output.shape) != 2`。当 `len(output.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L430)

<a id="read-73bacfaca29efe"></a> `len(output.shape) != 2`。当 `len(output.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 524 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L524)

<a id="read-008e39ed14180f"></a> `len(prenorm_output.shape) != 2`。当 `len(prenorm_output.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 996 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L996)

<a id="read-f6f32986d65f0f"></a> `len(residual.shape) != 2`。当 `len(residual.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 982 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L982)

<a id="read-1c4d22d89c1a11"></a> `len(residual_in.shape) != 2`。当 `len(residual_in.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L514)

<a id="read-4fc40b764bb16a"></a> `len(residual_in.shape) != 2`。当 `len(residual_in.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 634 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L634)

<a id="read-619f482c9b8c35"></a> `len(residual_out.shape) != 2`。当 `len(residual_out.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 530 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L530)

<a id="read-18bbf95def1a46"></a> `len(shard_input.shape) != 2`。当 `len(shard_input.shape)` 不等于 `2` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 971 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L971)

<a id="read-c637d00f49fcb8"></a> `len(supported_cuda_archs) == 0`。当 `len(supported_cuda_archs)` 等于 `0` 成立时，拒绝或抛错。 [compilation_context.py 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/compilation_context.py#L94)

<a id="read-565e9a72c96f11"></a> `len(tensor.shape) < 2`。当 `len(tensor.shape)` 小于 `2` 成立时，拒绝或抛错。 [gemm.py 第 516 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/gemm.py#L516)

<a id="read-7a72920a3af3f4"></a> `len(tensor.shape) < 2`。当 `len(tensor.shape)` 小于 `2` 成立时，拒绝或抛错。 [gemm.py 第 508 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/gemm.py#L508)

<a id="read-ff96b32629dcbb"></a> `len(tensor.shape) < 2`。当 `len(tensor.shape)` 小于 `2` 成立时，拒绝或抛错。 [gemm.py 第 516 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/gemm.py#L516)

<a id="read-f262fdeb347513"></a> `len(tensor.shape) == 2`。当 `len(tensor.shape)` 等于 `2` 成立时，转到局部返回分支。 [gemm_batched.py 第 67 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_batched.py#L67)

<a id="read-0e9fe170c7cb49"></a> `len(tensor.shape) == 2`。当 `len(tensor.shape)` 等于 `2` 成立时，转到局部返回分支。 [gemm_batched.py 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_batched.py#L67)

<a id="read-1d16db63417789"></a> `len(tensor.shape) == 2`。当 `len(tensor.shape)` 等于 `2` 成立时，转到局部返回分支。 [gemm_batched.py 第 67 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_batched.py#L67)

<a id="read-1c6a01d8ebb629"></a> `len(text) >= MIN_MECHANISM_CHARS and (not NON_MECHANISM.search(text))`。当 （`len(text)` 至少为 `MIN_MECHANISM_CHARS`） 且 （以下条件不成立（`NON_MECHANISM.search(text)`）） 成立时，转到局部返回分支。 [build_kernel_records.py 第 650 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/build_kernel_records.py#L650)

<a id="read-dcf362edf43302"></a> `len(tile_descriptions) == 0`。当 `len(tile_descriptions)` 等于 `0` 成立时，转到局部返回分支。 [generator.py 第 203 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L203)

<a id="read-b9bee86397a896"></a> `len(tile_descriptions) == 0`。当 `len(tile_descriptions)` 等于 `0` 成立时，转到局部返回分支。 [generator.py 第 203 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L203)

<a id="read-cacb234ff2c720"></a> `len(tile_descriptions) == 0`。当 `len(tile_descriptions)` 等于 `0` 成立时，转到局部返回分支。 [generator.py 第 203 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L203)

<a id="read-8ebb99adaae9a8"></a> `len(tile_descriptions) == 0`。当 `len(tile_descriptions)` 等于 `0` 成立时，转到局部返回分支。 [generator.py 第 203 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L203)

<a id="read-ff17411183ade9"></a> `len(tile_descriptions) == 0`。当 `len(tile_descriptions)` 等于 `0` 成立时，转到局部返回分支。 [generator.py 第 203 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L203)

<a id="read-79fd859dafcbdf"></a> `len(tile_descriptions) == 0`。当 `len(tile_descriptions)` 等于 `0` 成立时，转到局部返回分支。 [generator.py 第 203 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L203)

<a id="read-04b23712173720"></a> `len({item.role for item in archives}) != len(archives) or len({item.path for item in archives}) != len(archives)`。当 （`len({item.role for item in archives})` 不等于 `len(archives)`） 或 （`len({item.path for item in archives})` 不等于 `len(archives)`） 成立时，拒绝或抛错。 [execution.py 第 112 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/contracts/execution.py#L112)

<a id="read-62db7c7298316e"></a> `len({item.role for item in archives}) != len(archives) or len({item.path for item in archives}) != len(archives)`。当 （`len({item.role for item in archives})` 不等于 `len(archives)`） 或 （`len({item.path for item in archives})` 不等于 `len(archives)`） 成立时，拒绝或抛错。 [source_archives.py 第 117 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/source_archives.py#L117)

<a id="read-4b09a8d64aa6bf"></a> `lens.device != device`。当 `lens.device` 不等于 `device` 成立时，拒绝或抛错。 [_core.py 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L214)

<a id="read-28ef53accd8ea6"></a> `lens.dtype != torch.int32`。当 `lens.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [_core.py 第 212 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L212)

<a id="read-92efeb17772698"></a> `logits_soft_cap_scale is not None and logits_soft_cap_scale > 0`。当 （`logits_soft_cap_scale` 对象不同于 `None`） 且 （`logits_soft_cap_scale` 大于 `0`） 成立时，拒绝或抛错。 [prefill.py 第 4682 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4682)

<a id="read-fee2c769d692ea"></a> `long_horizon_status is None and (not authoritative) and (not passed) and INFRA_RE.search(text_of(v))`。当 （`long_horizon_status` 对象是 `None`） 且 （以下条件不成立（`authoritative`）） 且 （以下条件不成立（`passed`）） 且 （`INFRA_RE.search(text_of(v))`） 成立时，返回预设值。 [ladder.py 第 83 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/opt-trace-mining/scripts/ladder.py#L83)

<a id="read-16a838f1d0ef3d"></a> `lse is not None and lse.shape != (num_sequences, max_token_per_sequence, h_qo)`。当 （`lse` 对象不同于 `None`） 且 （`lse.shape` 不等于 `(num_sequences, max_token_per_sequence, h_qo)`） 成立时，拒绝或抛错。 [prefill.py 第 704 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L704)

<a id="read-a895c156e51de3"></a> `m.count() == m2.count()`。该模板的必要谓词：`m.count()` 必须等于 `m2.count()`。 [op_plus.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.duration/time.duration.arithmetic/op_plus.pass.cpp#L34)

<a id="read-cdc875c92f7d41"></a> `m0.c_encoding() == 0`。该模板的必要谓词：`m0.c_encoding()` 必须等于 `0`。 [ctor.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/ctor.pass.cpp#L37)

<a id="read-e80e95e6d27668"></a> `m1.c_encoding() == 1`。该模板的必要谓词：`m1.c_encoding()` 必须等于 `1`。 [ctor.pass.cpp 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/ctor.pass.cpp#L40)

<a id="read-f5316821ed1850"></a> `m2.count() == -m.count()`。该模板的必要谓词：`m2.count()` 必须等于 `-m.count()`。 [op_minus.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.duration/time.duration.arithmetic/op_minus.pass.cpp#L33)

<a id="read-aa329cd42f56ac"></a> `m_indices.dtype != torch.int32`。当 `m_indices.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [deep_gemm.py 第 1411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1411)

<a id="read-38db4ff76b585a"></a> `m_indptr.dtype != torch.int32`。当 `m_indptr.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [core.py 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L58)

<a id="read-7389b268f1a504"></a> `m_indptr.dtype != torch.int32`。当 `m_indptr.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [core.py 第 178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L178)

<a id="read-4cf0a2911dac8a"></a> `m_indptr.dtype != torch.int32`。当 `m_indptr.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [core.py 第 325 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L325)

<a id="read-458d09a2b3e208"></a> `m_indptr.dtype != torch.int32`。当 `m_indptr.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [core.py 第 464 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L464)

<a id="read-f6b0e4fe5a751c"></a> `m_indptr.shape[0] != num_experts + 1`。当 `m_indptr.shape[0]` 不等于 `num_experts + 1` 成立时，拒绝或抛错。 [core.py 第 61 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L61)

<a id="read-fc759662c056c0"></a> `m_indptr.shape[0] != num_experts + 1`。当 `m_indptr.shape[0]` 不等于 `num_experts + 1` 成立时，拒绝或抛错。 [core.py 第 181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L181)

<a id="read-2371eb035ebd6b"></a> `m_indptr.shape[0] != num_experts + 1`。当 `m_indptr.shape[0]` 不等于 `num_experts + 1` 成立时，拒绝或抛错。 [core.py 第 328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L328)

<a id="read-f6299ed8399cbf"></a> `m_indptr.shape[0] != num_experts + 1`。当 `m_indptr.shape[0]` 不等于 `num_experts + 1` 成立时，拒绝或抛错。 [core.py 第 467 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L467)

<a id="read-c5d29221492d83"></a> `machine in (<literal>, <literal>)`。当 `machine` 属于 `('aarch64', 'arm64')` 成立时，返回预设值。 [artifacts.py 第 222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/artifacts.py#L222)

<a id="read-599f5c1f44fdac"></a> `manifest[<literal>] != expected_archived and manifest[<literal>] != legacy_archived`。当 （`manifest['archived_references']` 不等于 `expected_archived`） 且 （`manifest['archived_references']` 不等于 `legacy_archived`） 成立时，拒绝或抛错。 [journal.py 第 2195 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/host/journal.py#L2195)

<a id="read-40fb4621ec5e6b"></a> `mask.device != a.device`。当 `mask.device` 不等于 `a.device` 成立时，拒绝或抛错。 [fp8_quantization.py 第 429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L429)

<a id="read-f43ec412a53b23"></a> `mask.dim() != 1 or mask.size(0) != a.size(0)`。当 （`mask.dim()` 不等于 `1`） 或 （`mask.size(0)` 不等于 `a.size(0)`） 成立时，拒绝或抛错。 [fp8_quantization.py 第 423 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L423)

<a id="read-57be149aff98e4"></a> `mask.dtype != torch.int32`。当 `mask.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [fp8_quantization.py 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L425)

<a id="read-a51b47c5437f49"></a> `masked_m.dtype != torch.int32`。当 `masked_m.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [deep_gemm.py 第 1524 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1524)

<a id="read-63ed0e71abde20"></a> `mat_a.dtype != torch.bfloat16`。当 `mat_a.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [routergemm.py 第 68 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L68)

<a id="read-e22db21ff39ce3"></a> `mat_a.shape[0] < min_tokens or mat_a.shape[0] > max_tokens`。当 （`mat_a.shape[0]` 小于 `min_tokens`） 或 （`mat_a.shape[0]` 大于 `max_tokens`） 成立时，拒绝或抛错。 [routergemm.py 第 54 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L54)

<a id="read-e47155e1f91a13"></a> `mat_a.shape[1] != expected_hidden_dim`。当 `mat_a.shape[1]` 不等于 `expected_hidden_dim` 成立时，拒绝或抛错。 [routergemm.py 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L58)

<a id="read-a24c9bb4d2e234"></a> `mat_a.shape[1] != mat_b.shape[0]`。当 `mat_a.shape[1]` 不等于 `mat_b.shape[0]` 成立时，拒绝或抛错。 [routergemm.py 第 44 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L44)

<a id="read-78267229e2496b"></a> `mat_a.stride(1) != 1`。当 `mat_a.stride(1)` 不等于 `1` 成立时，拒绝或抛错。 [routergemm.py 第 37 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L37)

<a id="read-bdd544f21144b7"></a> `mat_b.dtype != torch.bfloat16`。当 `mat_b.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [routergemm.py 第 70 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L70)

<a id="read-28b29889048d01"></a> `mat_b.shape[1] != expected_num_experts`。当 `mat_b.shape[1]` 不等于 `expected_num_experts` 成立时，拒绝或抛错。 [routergemm.py 第 62 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L62)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
