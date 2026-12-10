# PORTABLE · 调用与编译的必要条件（12）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-d6feaf2bef64d5"></a> `head_dim <= 32`。当 `head_dim` 不超过 `32` 成立时，返回 128。 [flash_attn_interface.py 第 38 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L38)

<a id="read-3918a83f3475a4"></a> `head_dim <= 32`。当 `head_dim` 不超过 `32` 成立时，返回 128。 [flash_attn_interface.py 第 38 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L38)

<a id="read-ab621f1e6f2e2e"></a> `head_dim <= 64`。当 `head_dim` 不超过 `64` 成立时，转到局部返回分支。 [flash_attn_interface.py 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L40)

<a id="read-f6a4f262c7f6ea"></a> `head_dim <= 64`。当 `head_dim` 不超过 `64` 成立时，转到局部返回分支。 [flash_attn_interface.py 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L40)

<a id="read-c83c799836c570"></a> `head_dim <= 96`。当 `head_dim` 不超过 `96` 成立时，返回 64。 [flash_attn_interface.py 第 42 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L42)

<a id="read-03648614b9ccd4"></a> `head_dim <= 96`。当 `head_dim` 不超过 `96` 成立时，返回 64。 [flash_attn_interface.py 第 42 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L42)

<a id="read-a7b9a6e4fd9571"></a> `head_dim not in (0, expected_head_dim)`。当 `head_dim` 不属于 `(0, expected_head_dim)` 成立时，拒绝或抛错。 [rope.py 第 1084 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/rope.py#L1084)

<a id="read-00bdbdbcf98753"></a> `head_dim not in (512, 576)`。当 `head_dim` 不属于 `(512, 576)` 成立时，拒绝或抛错。 [_core.py 第 378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L378)

<a id="read-05ddd1f1ad6093"></a> `head_dim not in (64, 128, 256)`。当 `head_dim` 不属于 `(64, 128, 256)` 成立时，拒绝或抛错。 [__init__.py 第 1472 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1472)

<a id="read-77f93f86179bda"></a> `head_dim_ckv != 512 or head_dim_kpe != 64`。当 （`head_dim_ckv` 不等于 `512`） 或 （`head_dim_kpe` 不等于 `64`） 成立时，拒绝或抛错。 [_core.py 第 1631 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1631)

<a id="read-07a796f15851b4"></a> `head_dim_qk == 192 or head_dim_qk == 64`。当 （`head_dim_qk` 等于 `192`） 或 （`head_dim_qk` 等于 `64`） 成立时，转到局部返回分支。 [aot.py 第 196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L196)

<a id="read-5b2389e8a783d3"></a> `head_dim_qk > 256 or head_dim_vo > 256`。当 （`head_dim_qk` 大于 `256`） 或 （`head_dim_vo` 大于 `256`） 成立时，拒绝或抛错。 [_core.py 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/_core.py#L161)

<a id="read-a752f6c7ea5e4b"></a> `head_dim_qk > 256 or head_dim_vo > 256`。当 （`head_dim_qk` 大于 `256`） 或 （`head_dim_vo` 大于 `256`） 成立时，转到局部返回分支。 [modules.py 第 1196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L1196)

<a id="read-61e4554440a0e1"></a> `head_dim_vo is not None and head_dim_vo != head_dim_qk`。当 （`head_dim_vo` 对象不同于 `None`） 且 （`head_dim_vo` 不等于 `head_dim_qk`） 成立时，拒绝或抛错。 [prefill.py 第 3133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3133)

<a id="read-982aee0019aaad"></a> `head_group_ratio != 128`。当 `head_group_ratio` 不等于 `128` 成立时，拒绝或抛错。 [xqa.py 第 525 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/xqa.py#L525)

<a id="read-cb5da97d1b72d1"></a> `headers.size() == headers_names.size()`。该模板的必要谓词：`headers.size()` 必须等于 `headers_names.size()`。 [nvrtcc_device_compiler.cpp 第 327 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvrtcc/src/nvrtcc_device_compiler.cpp#L327)

<a id="read-53e0301fc03739"></a> `hidden_dim % block_quant_group_size != 0`。当 `hidden_dim % block_quant_group_size` 不等于 `0` 成立时，拒绝或抛错。 [allreduce.py 第 794 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L794)

<a id="read-ab2d2f24691b33"></a> `hidden_states.dtype == torch.bfloat16`。当 `hidden_states.dtype` 等于 `torch.bfloat16` 成立时，转到局部返回分支。 [moe.py 第 1092 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1092)

<a id="read-91ea8ef85aaee3"></a> `i1 == 1`。该模板的必要谓词：`i1` 必须等于 `1`。 [make_tuple.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.creation/make_tuple.pass.cpp#L45)

<a id="read-02f303eb30abaa"></a> `id not in matrix_yaml[<literal>].keys()`。当 `id` 不属于 `matrix_yaml['device_compilers'].keys()` 成立时，拒绝或抛错。 [build-workflow.py 第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L240)

<a id="read-ce1710da8fe636"></a> `indices.device != device`。当 `indices.device` 不等于 `device` 成立时，拒绝或抛错。 [_core.py 第 207 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L207)

<a id="read-c2e5353a946ce8"></a> `indices.dtype != torch.int32`。当 `indices.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [_core.py 第 205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L205)

<a id="read-22b128154d6e09"></a> `initial_state is not None and initial_state.shape[0] != len(cu_seqlens) - 1`。当 （`initial_state` 对象不同于 `None`） 且 （`initial_state.shape[0]` 不等于 `len(cu_seqlens) - 1`） 成立时，拒绝或抛错。 [chunk.py 第 363 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk.py#L363)

<a id="read-e7658a5c3975ee"></a> `inp.shape[0] > buffer_M`。当 `inp.shape[0]` 大于 `buffer_M` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 896 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L896)

<a id="read-3b2c0a969f21db"></a> `input.device.type != 'cuda'`。当 `input.device.type` 不等于 `'cuda'` 成立时，拒绝或抛错。 [__init__.py 第 671 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L671)

<a id="read-420e1ef9d262b6"></a> `input.dtype != torch.bfloat16`。当 `input.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [__init__.py 第 673 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L673)

<a id="read-b6832b8adee2e4"></a> `input.dtype != torch.bfloat16`。当 `input.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [__init__.py 第 821 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L821)

<a id="read-2e1db15001bc58"></a> `input.dtype != torch.bfloat16`。当 `input.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [routergemm.py 第 346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L346)

<a id="read-e59966c021ff6f"></a> `input.dtype == torch.float32`。当 `input.dtype` 等于 `torch.float32` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 687 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L687)

<a id="read-bd2aa76d58c913"></a> `input.ndim != 2`。当 `input.ndim` 不等于 `2` 成立时，拒绝或抛错。 [__init__.py 第 677 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L677)

<a id="read-99ee404cfa1fa9"></a> `input.ndim != 3`。当 `input.ndim` 不等于 `3` 成立时，拒绝或抛错。 [__init__.py 第 825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L825)

<a id="read-b5ab024ad942f6"></a> `input.shape[-1] * input.dtype.itemsize % 16 != 0`。当 `input.shape[-1] * input.dtype.itemsize % 16` 不等于 `0` 成立时，拒绝或抛错。 [activation.py 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/activation.py#L103)

<a id="read-b4342515620f6e"></a> `input.shape[-1] * input.dtype.itemsize % 16 != 0`。当 `input.shape[-1] * input.dtype.itemsize % 16` 不等于 `0` 成立时，拒绝或抛错。 [activation.py 第 148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/activation.py#L148)

<a id="read-1406876accfaef"></a> `input.shape[-1] * input.dtype.itemsize % 16 != 0`。当 `input.shape[-1] * input.dtype.itemsize % 16` 不等于 `0` 成立时，拒绝或抛错。 [activation.py 第 189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/activation.py#L189)

<a id="read-05ece960f8fd29"></a> `input.shape[0] > 2 ** 31 - 1`。当 `input.shape[0]` 大于 `2 ** 31 - 1` 成立时，拒绝或抛错。 [__init__.py 第 835 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L835)

<a id="read-c2e137836e0e90"></a> `input.shape[1] != weight.shape[1]`。当 `input.shape[1]` 不等于 `weight.shape[1]` 成立时，拒绝或抛错。 [routergemm.py 第 327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L327)

<a id="read-213883194c4cb0"></a> `input.shape[1] > 2 ** 31 - 1`。当 `input.shape[1]` 大于 `2 ** 31 - 1` 成立时，拒绝或抛错。 [__init__.py 第 837 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L837)

<a id="read-2c25fad288af29"></a> `input_dtype not in [torch.bfloat16, torch.float16]`。当 `input_dtype` 不属于 `[torch.bfloat16, torch.float16]` 成立时，拒绝或抛错。 [quantization.py 第 250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L250)

<a id="read-49861b03c7fc86"></a> `input_dtype not in [torch.bfloat16, torch.float16]`。当 `input_dtype` 不属于 `[torch.bfloat16, torch.float16]` 成立时，拒绝或抛错。 [quantization.py 第 444 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L444)

<a id="read-bacdf2dfd5344e"></a> `input_dtype not in [torch.bfloat16, torch.float16]`。当 `input_dtype` 不属于 `[torch.bfloat16, torch.float16]` 成立时，拒绝或抛错。 [quantization.py 第 648 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L648)

<a id="read-9a9dd088fdbd02"></a> `input_dtype not in [torch.bfloat16, torch.float16]`。当 `input_dtype` 不属于 `[torch.bfloat16, torch.float16]` 成立时，拒绝或抛错。 [quantization.py 第 872 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L872)

<a id="read-e187d8e22d57f5"></a> `intersected_archs == set()`。当 `intersected_archs` 等于 `set()` 成立时，拒绝或抛错。 [manifest.py 第 787 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/manifest.py#L787)

<a id="read-5ed8623a01abe2"></a> `intersected_archs == set()`。当 `intersected_archs` 等于 `set()` 成立时，拒绝或抛错。 [manifest.py 第 787 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/manifest.py#L787)

<a id="read-55c032c4b869fe"></a> `intersected_archs == set()`。当 `intersected_archs` 等于 `set()` 成立时，拒绝或抛错。 [manifest.py 第 787 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/manifest.py#L787)

<a id="read-32b2d4e1a1cf26"></a> `intseq3::size() == 3`。该模板的必要谓词：`intseq3::size()` 必须等于 `3`。 [integer_seq.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/intseq/intseq.intseq/integer_seq.pass.cpp#L37)

<a id="read-d18822feee9360"></a> `is_device_array(value)`。当 `is_device_array(value)` 成立时，转到局部返回分支。 [_caching.py 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_caching.py#L50)

<a id="read-656d647ec663e3"></a> `is_device_array(value)`。当 `is_device_array(value)` 成立时，转到局部返回分支。 [_caching.py 第 151 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_caching.py#L151)

<a id="read-b631ea9a4101dd"></a> `is_mtp and args.state_dtype != 'bfloat16'`。当 （`is_mtp`） 且 （`args.state_dtype` 不等于 `'bfloat16'`） 成立时，拒绝或抛错。 [gdn.py 第 272 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gdn.py#L272)

<a id="read-36878c4a4f2dd8"></a> `is_same<const float&, __copy_cv_t<const int&, const float&>>::value`。该模板的必要谓词：`const float&`、`__copy_cv_t<const int&, const float&>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L69)

<a id="read-e83d45ee414602"></a> `is_same<const float&, __copy_cv_t<const volatile int&, const float&>>::value`。该模板的必要谓词：`const float&`、`__copy_cv_t<const volatile int&, const float&>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L71)

<a id="read-a060c694493224"></a> `is_same<const float&, __copy_cv_t<int&, const float&>>::value`。该模板的必要谓词：`const float&`、`__copy_cv_t<int&, const float&>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L68)

<a id="read-8f818fbeaaaa85"></a> `is_same<const float&, __copy_cv_t<volatile int&, const float&>>::value`。该模板的必要谓词：`const float&`、`__copy_cv_t<volatile int&, const float&>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L70)

<a id="read-1e1307ee2caf8e"></a> `is_same<const float&, __copy_cvref_t<const int&, const float&>>::value`。该模板的必要谓词：`const float&`、`__copy_cvref_t<const int&, const float&>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L69)

<a id="read-051e4bfc2ab785"></a> `is_same<const float&, __copy_cvref_t<const int&, const float>>::value`。该模板的必要谓词：`const float&`、`__copy_cvref_t<const int&, const float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L48)

<a id="read-2d5ebcd8d56656"></a> `is_same<const float&, __copy_cvref_t<const int&, float>>::value`。该模板的必要谓词：`const float&`、`__copy_cvref_t<const int&, float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L43)

<a id="read-8bc0d5de8c24aa"></a> `is_same<const float&, __copy_cvref_t<const volatile int&, const float&>>::value`。该模板的必要谓词：`const float&`、`__copy_cvref_t<const volatile int&, const float&>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L71)

<a id="read-962a7dddfd3739"></a> `is_same<const float&, __copy_cvref_t<int&, const float&>>::value`。该模板的必要谓词：`const float&`、`__copy_cvref_t<int&, const float&>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L68)

<a id="read-acdc55709a1aa3"></a> `is_same<const float&, __copy_cvref_t<int&, const float>>::value`。该模板的必要谓词：`const float&`、`__copy_cvref_t<int&, const float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L47)

<a id="read-bbeb1a43efdcfd"></a> `is_same<const float&, __copy_cvref_t<volatile int&, const float&>>::value`。该模板的必要谓词：`const float&`、`__copy_cvref_t<volatile int&, const float&>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L70)

<a id="read-3791eaf5489f2c"></a> `is_same<const float, __copy_cv_t<const int&, const float>>::value`。该模板的必要谓词：`const float`、`__copy_cv_t<const int&, const float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L48)

<a id="read-b7ec21ba39b04b"></a> `is_same<const float, __copy_cv_t<const int, const float>>::value`。该模板的必要谓词：`const float`、`__copy_cv_t<const int, const float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L27)

<a id="read-c547d34b90fa4c"></a> `is_same<const float, __copy_cv_t<const int, float>>::value`。该模板的必要谓词：`const float`、`__copy_cv_t<const int, float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L22)

<a id="read-d3ce27d144cba5"></a> `is_same<const float, __copy_cv_t<const volatile int&, const float>>::value`。该模板的必要谓词：`const float`、`__copy_cv_t<const volatile int&, const float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L50)

<a id="read-5253e7203aa88f"></a> `is_same<const float, __copy_cv_t<int&, const float>>::value`。该模板的必要谓词：`const float`、`__copy_cv_t<int&, const float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L47)

<a id="read-8ede21785d7d77"></a> `is_same<const float, __copy_cv_t<int, const float>>::value`。该模板的必要谓词：`const float`、`__copy_cv_t<int, const float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L26)

<a id="read-e4f6c18bcd6d3b"></a> `is_same<const float, __copy_cv_t<volatile int&, const float>>::value`。该模板的必要谓词：`const float`、`__copy_cv_t<volatile int&, const float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L49)

<a id="read-99de9142a4d311"></a> `is_same<const float, __copy_cvref_t<const int, const float>>::value`。该模板的必要谓词：`const float`、`__copy_cvref_t<const int, const float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L27)

<a id="read-b6b5b3216ef5a8"></a> `is_same<const float, __copy_cvref_t<const int, float>>::value`。该模板的必要谓词：`const float`、`__copy_cvref_t<const int, float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L22)

<a id="read-08b9222cd74cb9"></a> `is_same<const float, __copy_cvref_t<int, const float>>::value`。该模板的必要谓词：`const float`、`__copy_cvref_t<int, const float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L26)

<a id="read-317bb3c47821ee"></a> `is_same<const volatile float&, __copy_cv_t<const int&, const volatile float&>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cv_t<const int&, const volatile float&>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L79)

<a id="read-d25ae989509401"></a> `is_same<const volatile float&, __copy_cv_t<const volatile int&, const volatile float&>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cv_t<const volatile int&, const volatile float&>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L81)

<a id="read-070ea12f2f5f93"></a> `is_same<const volatile float&, __copy_cv_t<int&, const volatile float&>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cv_t<int&, const volatile float&>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L78)

<a id="read-2907acb049e1e1"></a> `is_same<const volatile float&, __copy_cv_t<volatile int&, const volatile float&>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cv_t<volatile int&, const volatile float&>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L80)

<a id="read-41dad6a0ca22c5"></a> `is_same<const volatile float&, __copy_cvref_t<const int&, const volatile float&>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<const int&, const volatile float&>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L79)

<a id="read-9f2810cd63931f"></a> `is_same<const volatile float&, __copy_cvref_t<const int&, const volatile float>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<const int&, const volatile float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L58)

<a id="read-ebce9e0ba207a9"></a> `is_same<const volatile float&, __copy_cvref_t<const int&, volatile float>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<const int&, volatile float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L53)

<a id="read-951d2f743436e1"></a> `is_same<const volatile float&, __copy_cvref_t<const volatile int&, const float>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<const volatile int&, const float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L50)

<a id="read-da0e97b8356612"></a> `is_same<const volatile float&, __copy_cvref_t<const volatile int&, const volatile float&>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<const volatile int&, const volatile float&>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L81)

<a id="read-6bf45f86bfad53"></a> `is_same<const volatile float&, __copy_cvref_t<const volatile int&, const volatile float>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<const volatile int&, const volatile float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L60)

<a id="read-5677ee35ee6c3e"></a> `is_same<const volatile float&, __copy_cvref_t<const volatile int&, float>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<const volatile int&, float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L45)

<a id="read-e13692fd4d41d3"></a> `is_same<const volatile float&, __copy_cvref_t<const volatile int&, volatile float>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<const volatile int&, volatile float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L55)

<a id="read-4a94f815773d77"></a> `is_same<const volatile float&, __copy_cvref_t<int&, const volatile float&>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<int&, const volatile float&>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L78)

<a id="read-7ed30d1d8867ee"></a> `is_same<const volatile float&, __copy_cvref_t<int&, const volatile float>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<int&, const volatile float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L57)

<a id="read-17b164aeeaaf8f"></a> `is_same<const volatile float&, __copy_cvref_t<volatile int&, const float>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<volatile int&, const float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L49)

<a id="read-edcaba36e91183"></a> `is_same<const volatile float&, __copy_cvref_t<volatile int&, const volatile float&>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<volatile int&, const volatile float&>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L80)

<a id="read-4f4ba2345307f4"></a> `is_same<const volatile float&, __copy_cvref_t<volatile int&, const volatile float>>::value`。该模板的必要谓词：`const volatile float&`、`__copy_cvref_t<volatile int&, const volatile float>` 必须满足“类型相同”。 [copy_cv_ref.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv_ref.pass.cpp#L59)

<a id="read-82938f1e5a9c8d"></a> `is_same<const volatile float, __copy_cv_t<const int&, const volatile float>>::value`。该模板的必要谓词：`const volatile float`、`__copy_cv_t<const int&, const volatile float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L58)

<a id="read-d527ce7750a4c3"></a> `is_same<const volatile float, __copy_cv_t<const int, const volatile float>>::value`。该模板的必要谓词：`const volatile float`、`__copy_cv_t<const int, const volatile float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L37)

<a id="read-4625134fd5460b"></a> `is_same<const volatile float, __copy_cv_t<const int, volatile float>>::value`。该模板的必要谓词：`const volatile float`、`__copy_cv_t<const int, volatile float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L32)

<a id="read-8135937e5d7aec"></a> `is_same<const volatile float, __copy_cv_t<const volatile int&, const volatile float>>::value`。该模板的必要谓词：`const volatile float`、`__copy_cv_t<const volatile int&, const volatile float>` 必须满足“类型相同”。 [copy_cv.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/copy_cv.pass.cpp#L60)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
