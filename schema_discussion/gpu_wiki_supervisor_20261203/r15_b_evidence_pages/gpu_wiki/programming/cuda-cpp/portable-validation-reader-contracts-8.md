# PORTABLE · 调用与编译的必要条件（8）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-d25d1f7ec2b911"></a> `block_quant_group_size is None`。当 `block_quant_group_size` 对象是 `None` 成立时，拒绝或抛错。 [allreduce.py 第 784 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L784)

<a id="read-ce614f4bf8a265"></a> `block_scale.dtype != torch.float8_e4m3fn`。当 `block_scale.dtype` 不等于 `torch.float8_e4m3fn` 成立时，拒绝或抛错。 [__init__.py 第 764 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L764)

<a id="read-91813c75ef4c2b"></a> `block_tables.device != query.device`。当 `block_tables.device` 不等于 `query.device` 成立时，拒绝或抛错。 [_core.py 第 581 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L581)

<a id="read-0067345416d8de"></a> `block_tables.dtype != torch.int32`。当 `block_tables.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [_core.py 第 577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L577)

<a id="read-5fa981cfb8f8a2"></a> `bmm1_scale.dtype != torch.float32`。当 `bmm1_scale.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [_core.py 第 1242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1242)

<a id="read-054388b65a2f0e"></a> `bmm1_scale.dtype != torch.float32`。当 `bmm1_scale.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [_core.py 第 2744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2744)

<a id="read-28ad369f7c7ef3"></a> `bmm2_scale != 1.0`。当 `bmm2_scale` 不等于 `1.0` 成立时，拒绝或抛错。 [_core.py 第 1039 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1039)

<a id="read-4b9056a1254cdf"></a> `bmm2_scale.dtype != torch.float32`。当 `bmm2_scale.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [_core.py 第 1250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1250)

<a id="read-f6e2a8b2e8d0d7"></a> `bmm2_scale.dtype != torch.float32`。当 `bmm2_scale.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [_core.py 第 2747 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2747)

<a id="read-01cca62bb75305"></a> `bool0::size() == 0`。该模板的必要谓词：`bool0::size()` 必须等于 `0`。 [integer_seq.pass.cpp 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/intseq/intseq.intseq/integer_seq.pass.cpp#L46)

<a id="read-1f904bbb873eef"></a> `buf.device != qkv.device`。当 `buf.device` 不等于 `qkv.device` 成立时，拒绝或抛错。 [__init__.py 第 1689 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1689)

<a id="read-49a017f98beca3"></a> `buf.dtype != datatype`。当 `buf.dtype` 不等于 `datatype` 成立时，拒绝或抛错。 [communicator.py 第 2436 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/communicator.py#L2436)

<a id="read-1749aa8d18f91b"></a> `buf.dtype != out_dtype`。当 `buf.dtype` 不等于 `out_dtype` 成立时，拒绝或抛错。 [__init__.py 第 1685 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1685)

<a id="read-5e184adbd140c2"></a> `buffer.device_id != self.device.device_id`。当 `buffer.device_id` 不等于 `self.device.device_id` 成立时，拒绝或抛错。 [communicator.py 第 880 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/communicator.py#L880)

<a id="read-017ae412c0382a"></a> `byte_alignment >= alignof(_ElementType)`。该模板的必要谓词：`byte_alignment` 最小为 `alignof(_ElementType)`。 [aligned_accessor.h 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__mdspan/aligned_accessor.h#L53)

<a id="read-cffca62b9877b1"></a> `c.max_size() == 0`。该模板的必要谓词：`c.max_size()` 必须等于 `0`。 [size.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/sequences/array/array.size/size.pass.cpp#L50)

<a id="read-5f3a31a2a9c8f5"></a> `c.max_size() == 3`。该模板的必要谓词：`c.max_size()` 必须等于 `3`。 [size.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/sequences/array/array.size/size.pass.cpp#L42)

<a id="read-50123a8abee5d2"></a> `c.size() == 0`。该模板的必要谓词：`c.size()` 必须等于 `0`。 [size.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/sequences/array/array.size/size.pass.cpp#L49)

<a id="read-a6c0cca03555ec"></a> `c.size() == 3`。该模板的必要谓词：`c.size()` 必须等于 `3`。 [size.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/sequences/array/array.size/size.pass.cpp#L41)

<a id="read-07a01adb1fa081"></a> `can_use_clusters_topk(input.device, deterministic, dsa_graph_safe) and row_starts is None`。当 （`can_use_clusters_topk(input.device, deterministic, dsa_graph_safe)`） 且 （`row_starts` 对象是 `None`） 成立时，转到局部返回分支。 [topk.py 第 881 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/topk.py#L881)

<a id="read-f5f2459e4e9847"></a> `capabilities is None or not capabilities.prepared_inputs`。当 （`capabilities` 对象是 `None`） 或 （以下条件不成立（`capabilities.prepared_inputs`）） 成立时，拒绝或抛错。 [private_inputs.py 第 41 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/private_inputs.py#L41)

<a id="read-d321a335e60858"></a> `capabilities is None or not capabilities.prepared_inputs`。当 （`capabilities` 对象是 `None`） 或 （以下条件不成立（`capabilities.prepared_inputs`）） 成立时，拒绝或抛错。 [private_inputs.py 第 111 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/private_inputs.py#L111)

<a id="read-d5c6b6470f946c"></a> `case.mask_name in {<literal>, <literal>}`。当 `case.mask_name` 属于 `{'document', 'ima'}` 成立时，拒绝或抛错。 [clc_bench.py 第 443 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L443)

<a id="read-af23aef3de68b7"></a> `cc < 80 and td.stages != 2`。当 （`cc` 小于 `80`） 且 （`td.stages` 不等于 `2`） 成立时，转到局部返回分支。 [check.py 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L126)

<a id="read-bf6773c4b6ceb6"></a> `cc < 80 and td.stages != 2`。当 （`cc` 小于 `80`） 且 （`td.stages` 不等于 `2`） 成立时，转到局部返回分支。 [check.py 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L126)

<a id="read-d118c697d30d02"></a> `cc < 80 and td.stages != 2`。当 （`cc` 小于 `80`） 且 （`td.stages` 不等于 `2`） 成立时，转到局部返回分支。 [check.py 第 124 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L124)

<a id="read-b9f11aad4b5c49"></a> `cc < 90 and (not (kernel_auto and epilogue_auto and tile_scheduler_default))`。当 （`cc` 小于 `90`） 且 （以下条件不成立（（`kernel_auto`） 且 （`epilogue_auto`） 且 （`tile_scheduler_default`））） 成立时，转到局部返回分支。 [check.py 第 214 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L214)

<a id="read-6fb87a7e5ce60b"></a> `cf.imag() == cd.imag()`。该模板的必要谓词：`cf.imag()` 必须等于 `cd.imag()`。 [double_float_explicit.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/complex.number/complex.special/double_float_explicit.pass.cpp#L43)

<a id="read-018ddef9a52428"></a> `cf.imag() == cd.imag()`。该模板的必要谓词：`cf.imag()` 必须等于 `cd.imag()`。 [double_float_implicit.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/complex.number/complex.special/double_float_implicit.pass.cpp#L35)

<a id="read-332e7d370c6f9f"></a> `cf.imag() == cd.imag()`。该模板的必要谓词：`cf.imag()` 必须等于 `cd.imag()`。 [float_double_explicit.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/complex.number/complex.special/float_double_explicit.pass.cpp#L43)

<a id="read-fa2268c28c54ae"></a> `cf.real() == cd.real()`。该模板的必要谓词：`cf.real()` 必须等于 `cd.real()`。 [double_float_explicit.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/complex.number/complex.special/double_float_explicit.pass.cpp#L42)

<a id="read-80ecd2e78d154c"></a> `cf.real() == cd.real()`。该模板的必要谓词：`cf.real()` 必须等于 `cd.real()`。 [double_float_implicit.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/complex.number/complex.special/double_float_implicit.pass.cpp#L34)

<a id="read-57e6185acc01f4"></a> `cf.real() == cd.real()`。该模板的必要谓词：`cf.real()` 必须等于 `cd.real()`。 [float_double_explicit.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/complex.number/complex.special/float_double_explicit.pass.cpp#L42)

<a id="read-6c33ec8a39726d"></a> `cga_m % 2 == 0 and tile_n % 64 != 0`。当 （`cga_m % 2` 等于 `0`） 且 （`tile_n % 64` 不等于 `0`） 成立时，返回 False。 [generate_kernels.py 第 434 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L434)

<a id="read-cf114020ade277"></a> `cga_m == 1 and cga_n == 2 and (tile_n >= 128)`。当 （`cga_m` 等于 `1`） 且 （`cga_n` 等于 `2`） 且 （`tile_n` 至少为 `128`） 成立时，返回 True。 [generate_kernels.py 第 450 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L450)

<a id="read-c24edc54887190"></a> `cga_m == 2 and cga_n == 1 and (tile_m >= 128)`。当 （`cga_m` 等于 `2`） 且 （`cga_n` 等于 `1`） 且 （`tile_m` 至少为 `128`） 成立时，返回 True。 [generate_kernels.py 第 447 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L447)

<a id="read-143d7f85a2e921"></a> `cga_m == 2 and cga_n == 2 and (tile_m >= 128) and (tile_n >= 128)`。当 （`cga_m` 等于 `2`） 且 （`cga_n` 等于 `2`） 且 （`tile_m` 至少为 `128`） 且 （`tile_n` 至少为 `128`） 成立时，返回 True。 [generate_kernels.py 第 453 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L453)

<a id="read-e75e911e4bdabe"></a> `ckv_cache.dtype != quantize_dtype or kpe_cache.dtype != quantize_dtype`。当 （`ckv_cache.dtype` 不等于 `quantize_dtype`） 或 （`kpe_cache.dtype` 不等于 `quantize_dtype`） 成立时，拒绝或抛错。 [rope.py 第 1669 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/rope.py#L1669)

<a id="read-9202861c2ec768"></a> `ckv_cache.dtype != self._kv_data_type`。当 `ckv_cache.dtype` 不等于 `self._kv_data_type` 成立时，拒绝或抛错。 [_core.py 第 1863 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1863)

<a id="read-2256f901f707e5"></a> `ckv_cache.ndim != 3 or kpe_cache.ndim != 3`。当 （`ckv_cache.ndim` 不等于 `3`） 或 （`kpe_cache.ndim` 不等于 `3`） 成立时，拒绝或抛错。 [rope.py 第 1674 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/rope.py#L1674)

<a id="read-dcb907932fe14b"></a> `ckv_kpe_cache.ndim != 3`。当 `ckv_kpe_cache.ndim` 不等于 `3` 成立时，拒绝或抛错。 [_core.py 第 52 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L52)

<a id="read-551113662d7cfe"></a> `ckv_scale is None or kpe_scale is None`。当 （`ckv_scale` 对象是 `None`） 或 （`kpe_scale` 对象是 `None`） 成立时，拒绝或抛错。 [_core.py 第 1877 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1877)

<a id="read-e1c7c3dcd6176c"></a> `ckv_scale is not None or kpe_scale is not None`。当 （`ckv_scale` 对象不同于 `None`） 或 （`kpe_scale` 对象不同于 `None`） 成立时，拒绝或抛错。 [_core.py 第 1798 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1798)

<a id="read-842a4c778de9d2"></a> `ckv_scale is not None or kpe_scale is not None`。当 （`ckv_scale` 对象不同于 `None`） 或 （`kpe_scale` 对象不同于 `None`） 成立时，拒绝或抛错。 [_core.py 第 1892 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1892)

<a id="read-624b3d820e10eb"></a> `cluster_shape != [1, 1, 1]`。当 `cluster_shape` 不等于 `[1, 1, 1]` 成立时，转到局部返回分支。 [check.py 第 163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L163)

<a id="read-90bbe3f1008d1b"></a> `cluster_shape != [1, 1, 1]`。当 `cluster_shape` 不等于 `[1, 1, 1]` 成立时，转到局部返回分支。 [check.py 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L163)

<a id="read-fa1c2bbd931ac8"></a> `cluster_shape != [1, 1, 1]`。当 `cluster_shape` 不等于 `[1, 1, 1]` 成立时，转到局部返回分支。 [check.py 第 161 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L161)

<a id="read-01a725413054c9"></a> `cluster_shape[2] != 1`。当 `cluster_shape[2]` 不等于 `1` 成立时，转到局部返回分支。 [check.py 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L174)

<a id="read-750fd0ec846231"></a> `cluster_shape[2] != 1`。当 `cluster_shape[2]` 不等于 `1` 成立时，转到局部返回分支。 [check.py 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L174)

<a id="read-86b85d6eaaadc7"></a> `cluster_shape[2] != 1`。当 `cluster_shape[2]` 不等于 `1` 成立时，转到局部返回分支。 [check.py 第 172 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L172)

<a id="read-bb0dd3b97b6a79"></a> `command.source_archives`。当 `command.source_archives` 成立时，拒绝或抛错。 [source_archives.py 第 84 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/source_archives.py#L84)

<a id="read-428a74586a8922"></a> `command.source_archives and (not self.source_archives)`。当 （`command.source_archives`） 且 （以下条件不成立（`self.source_archives`）） 成立时，拒绝或抛错。 [execution.py 第 152 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/contracts/execution.py#L152)

<a id="read-7eb26f6a083a3a"></a> `command.source_archives and key is None`。当 （`command.source_archives`） 且 （`key` 对象是 `None`） 成立时，拒绝或抛错。 [source_archives.py 第 95 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/source_archives.py#L95)

<a id="read-1f227d26f7c07e"></a> `compare_mask_grad`。当 `compare_mask_grad` 成立时，转到局部返回分支。 [_runner_bwd.py 第 163 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L163)

<a id="read-1297d205cb5754"></a> `compressed_kv_cache.dtype != query.dtype`。当 `compressed_kv_cache.dtype` 不等于 `query.dtype` 成立时，拒绝或抛错。 [_core.py 第 955 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L955)

<a id="read-37081972135a6e"></a> `compressed_kv_cache.dtype != query.dtype`。当 `compressed_kv_cache.dtype` 不等于 `query.dtype` 成立时，拒绝或抛错。 [_core.py 第 1103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1103)

<a id="read-affa25a748b65d"></a> `context.workspace != capability.workspace`。当 `context.workspace` 不等于 `capability.workspace` 成立时，拒绝或抛错。 [supervisor_runtime.py 第 371 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/supervisor_runtime.py#L371)

<a id="read-6cc466cd1e0997"></a> `conv_kind == <literal> and split_k_slices > 1 and (ps.stride_h > 1 or ps.stride_w > 1)`。当 （`conv_kind` 等于 `'dgrad'`） 且 （`split_k_slices` 大于 `1`） 且 （（`ps.stride_h` 大于 `1`） 或 （`ps.stride_w` 大于 `1`）） 成立时，返回 False。 [conv2d_test_utils.py 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L213)

<a id="read-9dee734d848f2a"></a> `conv_kind == <literal> and split_k_slices > 1 and (ps.stride_h > 1 or ps.stride_w > 1)`。当 （`conv_kind` 等于 `'dgrad'`） 且 （`split_k_slices` 大于 `1`） 且 （（`ps.stride_h` 大于 `1`） 或 （`ps.stride_w` 大于 `1`）） 成立时，返回 False。 [conv2d_test_utils.py 第 213 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L213)

<a id="read-bc8056eaee29d1"></a> `conv_kind == <literal> and split_k_slices > 1 and (ps.stride_h > 1 or ps.stride_w > 1)`。当 （`conv_kind` 等于 `'dgrad'`） 且 （`split_k_slices` 大于 `1`） 且 （（`ps.stride_h` 大于 `1`） 或 （`ps.stride_w` 大于 `1`）） 成立时，返回 False。 [conv2d_test_utils.py 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_test_utils.py#L213)

<a id="read-fc31b572784305"></a> `cos_sin_cache.dtype != torch.float32`。当 `cos_sin_cache.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [rope.py 第 1208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/rope.py#L1208)

<a id="read-4ab86baa81a7e1"></a> `cos_sin_cache.dtype != torch.float32`。当 `cos_sin_cache.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [rope.py 第 1270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/rope.py#L1270)

<a id="read-a0c54fe3fcf024"></a> `cos_sin_cache.dtype != torch.float32`。当 `cos_sin_cache.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [rope.py 第 1432 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/rope.py#L1432)

<a id="read-203a5688adf85c"></a> `cos_sin_cache.dtype != torch.float32`。当 `cos_sin_cache.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [rope.py 第 1610 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/rope.py#L1610)

<a id="read-964ab8b30e6e54"></a> `cu_seqlens.ndim != 1`。当 `cu_seqlens.ndim` 不等于 `1` 成立时，拒绝或抛错。 [varlen_helper.py 第 19 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L19)

<a id="read-01040bc28a28e0"></a> `cuda::std::memory_order_acq_rel == cuda::std::memory_order::acq_rel`。该模板的必要谓词：`cuda::std::memory_order_acq_rel` 必须等于 `cuda::std::memory_order::acq_rel`。 [memory_order_new.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.order/memory_order_new.pass.cpp#L23)

<a id="read-dda8d9255e2316"></a> `cuda::std::memory_order_acquire == cuda::std::memory_order::acquire`。该模板的必要谓词：`cuda::std::memory_order_acquire` 必须等于 `cuda::std::memory_order::acquire`。 [memory_order_new.pass.cpp 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.order/memory_order_new.pass.cpp#L21)

<a id="read-55b3d0e1122a02"></a> `cuda::std::memory_order_consume == cuda::std::memory_order::consume`。该模板的必要谓词：`cuda::std::memory_order_consume` 必须等于 `cuda::std::memory_order::consume`。 [memory_order_new.pass.cpp 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.order/memory_order_new.pass.cpp#L20)

<a id="read-969ec080d80ea2"></a> `cuda::std::memory_order_relaxed == cuda::std::memory_order::relaxed`。该模板的必要谓词：`cuda::std::memory_order_relaxed` 必须等于 `cuda::std::memory_order::relaxed`。 [memory_order_new.pass.cpp 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.order/memory_order_new.pass.cpp#L19)

<a id="read-42b4468d86df1a"></a> `cuda::std::memory_order_release == cuda::std::memory_order::release`。该模板的必要谓词：`cuda::std::memory_order_release` 必须等于 `cuda::std::memory_order::release`。 [memory_order_new.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.order/memory_order_new.pass.cpp#L22)

<a id="read-7dd41f526858e9"></a> `cuda::std::memory_order_seq_cst == cuda::std::memory_order::seq_cst`。该模板的必要谓词：`cuda::std::memory_order_seq_cst` 必须等于 `cuda::std::memory_order::seq_cst`。 [memory_order_new.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.order/memory_order_new.pass.cpp#L24)

<a id="read-af643e74653ba6"></a> `cudart == 0 and arch == 0`。当 （`cudart` 等于 `0`） 且 （`arch` 等于 `0`） 成立时，转到局部返回分支。 [generate.py 第 162 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/generate.py#L162)

<a id="read-1c05bad649dbf2"></a> `cum_seq_lens_q.device != query.device`。当 `cum_seq_lens_q.device` 不等于 `query.device` 成立时，拒绝或抛错。 [_core.py 第 838 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L838)

<a id="read-f27e3429d302d5"></a> `cum_seq_lens_q.dtype != torch.int32`。当 `cum_seq_lens_q.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [_core.py 第 825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L825)

<a id="read-7badc1110da0b3"></a> `cum_seq_lens_q.ndim != 1`。当 `cum_seq_lens_q.ndim` 不等于 `1` 成立时，拒绝或抛错。 [_core.py 第 829 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L829)

<a id="read-ff14eb57b416c4"></a> `cum_seq_lens_q.ndim != 1`。当 `cum_seq_lens_q.ndim` 不等于 `1` 成立时，拒绝或抛错。 [_core.py 第 2881 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2881)

<a id="read-4a659d83f0046e"></a> `current_revision(staged) != revision`。当 `current_revision(staged)` 不等于 `revision` 成立时，拒绝或抛错。 [retention.py 第 62 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/candidate_workspace/retention.py#L62)

<a id="read-6dcf4c37a7d844"></a> `custom_mask is not None or packed_custom_mask is not None`。当 （`custom_mask` 对象不同于 `None`） 或 （`packed_custom_mask` 对象不同于 `None`） 成立时，拒绝或抛错。 [prefill.py 第 3129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3129)

<a id="read-796c8c7751570d"></a> `cutlass::detail::dependent_bool_value<false, Args...> == false`。该模板的必要谓词：`cutlass::detail::dependent_bool_value<false, Args...>` 必须等于 `false`。 [dependent_false.cpp 第 43 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/substrate/dependent_false.cpp#L43)

<a id="read-03637fe8614ad9"></a> `cutlass::detail::dependent_bool_value<false, Args...> == false`。该模板的必要谓词：`cutlass::detail::dependent_bool_value<false, Args...>` 必须等于 `false`。 [dependent_false.cpp 第 43 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/substrate/dependent_false.cpp#L43)

<a id="read-29a19f43daab6c"></a> `cutlass::detail::dependent_bool_value<true, Args...> == true`。该模板的必要谓词：`cutlass::detail::dependent_bool_value<true, Args...>` 必须等于 `true`。 [dependent_false.cpp 第 42 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/substrate/dependent_false.cpp#L42)

<a id="read-5f1dcfb35bb620"></a> `cutlass::detail::dependent_bool_value<true, Args...> == true`。该模板的必要谓词：`cutlass::detail::dependent_bool_value<true, Args...>` 必须等于 `true`。 [dependent_false.cpp 第 42 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/substrate/dependent_false.cpp#L42)

<a id="read-9931b0a2f213fc"></a> `cutlass::detail::dependent_false<Args...> == false`。该模板的必要谓词：进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [dependent_false.cpp 第 49 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/substrate/dependent_false.cpp#L49)

<a id="read-ffd77eedcbb769"></a> `cutlass::detail::dependent_false<Args...> == false`。该模板的必要谓词：进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [dependent_false.cpp 第 49 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/substrate/dependent_false.cpp#L49)

<a id="read-858d87314c5e36"></a> `cutlass::sizeof_bits<ElementD>::value == 4`。该模板的必要谓词：`cutlass::sizeof_bits<ElementD>::value` 必须等于 `4`。 [epilogue_with_scaling_factor.h 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L92)

<a id="read-96b080adec0481"></a> `cutlass::sizeof_bits<ElementD>::value == 4`。该模板的必要谓词：`cutlass::sizeof_bits<ElementD>::value` 必须等于 `4`。 [epilogue_with_scaling_factor.h 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L92)

<a id="read-210c8716d920dc"></a> `cutlass::sizeof_bits<ElementSFD>::value == 8`。该模板的必要谓词：`cutlass::sizeof_bits<ElementSFD>::value` 必须等于 `8`。 [epilogue_with_scaling_factor.h 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L93)

<a id="read-f4e7d656ff01e4"></a> `cutlass::sizeof_bits<ElementSFD>::value == 8`。该模板的必要谓词：`cutlass::sizeof_bits<ElementSFD>::value` 必须等于 `8`。 [epilogue_with_scaling_factor.h 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L93)

<a id="read-f162d6d80617e3"></a> `d.dtype != torch.bfloat16`。当 `d.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [deep_gemm.py 第 1409 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1409)

<a id="read-0e4b0140f56d37"></a> `d.dtype != torch.bfloat16`。当 `d.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [deep_gemm.py 第 1522 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1522)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
