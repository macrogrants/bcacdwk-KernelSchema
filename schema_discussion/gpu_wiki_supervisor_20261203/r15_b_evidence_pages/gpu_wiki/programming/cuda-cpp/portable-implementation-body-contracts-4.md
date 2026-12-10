# PORTABLE · 配置、输入和返回的关系（4）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-51f99d7c544335"></a> `quantize_tensor`。该输入/中间配置 `x_tiled_quant` 从 `torch.exp2(torch.log2(x_tiled_abs) - log2_x_scale[..., None]).clamp(0, quant_amax) * x_tiled.sign()` 得到。若变更 shape 或 stride，须按本次逻辑坐标重新核验。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L221)

<a id="body-b05204499badf5"></a> `recency`。返回 `recency` 中的 `0.5 + 0.5 * math.pow(0.5, age_days / HALF_LIFE_DAYS)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/score.py#L134)

<a id="body-949b06c3266183"></a> `relatively_equal<int4b_t>`。返回 `relatively_equal<int4b_t>` 中的 `(a == b)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/relatively_equal.h#L112)

<a id="body-0947cbb58c75e8"></a> `relatively_equal<int4b_t>`。返回 `relatively_equal<int4b_t>` 中的 `(a == b)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/relatively_equal.h#L112)

<a id="body-2749e4f8dc0ea8"></a> `relatively_equal<int4b_t>`。返回 `relatively_equal<int4b_t>` 中的 `(a == b)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/relatively_equal.h#L112)

<a id="body-1d02c9a9fe616d"></a> `relatively_equal<int4b_t>`。返回 `relatively_equal<int4b_t>` 中的 `(a == b)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/relatively_equal.h#L111)

<a id="body-83b7ae1681d3da"></a> `relatively_equal<uint4b_t>`。返回 `relatively_equal<uint4b_t>` 中的 `(a == b)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/relatively_equal.h#L118)

<a id="body-045d6e1b5c9b3e"></a> `relatively_equal<uint4b_t>`。返回 `relatively_equal<uint4b_t>` 中的 `(a == b)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/relatively_equal.h#L118)

<a id="body-252ecaef86d25c"></a> `relatively_equal<uint4b_t>`。返回 `relatively_equal<uint4b_t>` 中的 `(a == b)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/relatively_equal.h#L118)

<a id="body-2b5b8559f47152"></a> `relatively_equal<uint4b_t>`。返回 `relatively_equal<uint4b_t>` 中的 `(a == b)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/relatively_equal.h#L117)

<a id="body-8a084484872514"></a> `relatively_equal_float`。返回 `relatively_equal_float` 中的 `diff < epsilon * (abs_A + abs_B)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/relatively_equal.h#L78)

<a id="body-ab01b777e8d73b"></a> `relatively_equal_float`。返回 `relatively_equal_float` 中的 `diff < epsilon * (abs_A + abs_B)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/relatively_equal.h#L78)

<a id="body-f2d10b0c57ed5e"></a> `relatively_equal_float`。返回 `relatively_equal_float` 中的 `diff < epsilon * (abs_A + abs_B)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/relatively_equal.h#L78)

<a id="body-18232a08b57d01"></a> `relatively_equal_float`。返回 `relatively_equal_float` 中的 `diff < epsilon * (abs_A + abs_B)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/relatively_equal.h#L77)

<a id="body-08117a198f7c8d"></a> `relatively_equal_float`。返回 `relatively_equal_float` 中的 `diff < epsilon * nonzero_floor`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/relatively_equal.h#L75)

<a id="body-02931d45c81a8c"></a> `relatively_equal_float`。返回 `relatively_equal_float` 中的 `diff < epsilon * nonzero_floor`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/relatively_equal.h#L75)

<a id="body-c437236cf63782"></a> `relatively_equal_float`。返回 `relatively_equal_float` 中的 `diff < epsilon * nonzero_floor`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/relatively_equal.h#L75)

<a id="body-ca2cc743e94075"></a> `relatively_equal_float`。返回 `relatively_equal_float` 中的 `diff < epsilon * nonzero_floor`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/relatively_equal.h#L74)

<a id="body-1b3dd8a963d6b6"></a> `remove_negative_zero`。返回 `remove_negative_zero` 中的 `(x.raw() == 0x8000 ? half_t::bitcast(0) : x)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L136)

<a id="body-2b44a2171e216e"></a> `remove_negative_zero`。返回 `remove_negative_zero` 中的 `(x.raw() == 0x8000 ? half_t::bitcast(0) : x)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L136)

<a id="body-fd93922b0413f9"></a> `remove_negative_zero`。返回 `remove_negative_zero` 中的 `complex<float>( real(x) == -0.f ? 0.f : real(x), imag(x) == -0.f ? 0.f : imag(x) )`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L209)

<a id="body-f657a3b5cbf298"></a> `remove_negative_zero`。返回 `remove_negative_zero` 中的 `complex<float>( real(x) == -0.f ? 0.f : real(x), imag(x) == -0.f ? 0.f : imag(x) )`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L209)

<a id="body-5f47799f90979b"></a> `remove_negative_zero`。返回 `remove_negative_zero` 中的 `complex<half_t>( real(x) == -0_hf ? 0_hf : real(x), imag(x) == -0_hf ? 0_hf : imag(x) )`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L190)

<a id="body-01662251b36076"></a> `remove_negative_zero`。返回 `remove_negative_zero` 中的 `complex<half_t>( real(x) == -0_hf ? 0_hf : real(x), imag(x) == -0_hf ? 0_hf : imag(x) )`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L190)

<a id="body-499983a634ce61"></a> `resolve`。该输入/中间配置 `devices` 从 `[]` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/ssh/devices.py#L23)

<a id="body-fad0b8d726faec"></a> `ringSlot`。返回 `ringSlot` 中的 `(char*)ring->entries + idx * ring->entrySize`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/inspector_ring.h#L47)

<a id="body-8701e83b2e306b"></a> `run_dense_gemm`。该输入/中间配置 `DEVICE` 从 `torch.cuda.current_device()` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/01_dense_gemm.py#L109)

<a id="body-b66d402e4972cc"></a> `run_recurrent_kda`。该输入/中间配置 `_dummy_cache[device]` 从 `{'f32_1': torch.zeros(1, device=device, dtype=torch.float32), 'i32_1': torch.zeros(1, device=device, dtype=torch.int32)}` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2227)

<a id="body-4ef1c91f77845b"></a> `start`。接口 `start` 在省略对应参数时使用 `stream`=`nullptr`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/gpu_timer.h#L62)

<a id="body-9742aa99ad036c"></a> `start`。接口 `start` 在省略对应参数时使用 `stream`=`nullptr`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/gpu_timer.h#L62)

<a id="body-415fb923baf488"></a> `state_dict_from_pretrained`。该输入/中间配置 `mapped_device` 从 `'cpu' if dtype not in [torch.float32, None] else device` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/utils/pretrained.py#L17)

<a id="body-f4abf7646497ac"></a> `state_dict_from_pretrained`。该输入/中间配置 `mapped_device` 从 `'cpu' if dtype not in [torch.float32, None] else device` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/pretrained.py#L17)

<a id="body-c6710e08f45f9c"></a> `stop`。接口 `stop` 在省略对应参数时使用 `stream`=`nullptr`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/gpu_timer.h#L65)

<a id="body-2d5ff1f8200c12"></a> `stop`。接口 `stop` 在省略对应参数时使用 `stream`=`nullptr`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/gpu_timer.h#L65)

<a id="body-789ec1859eeb57"></a> `stop_and_wait`。接口 `stop_and_wait` 在省略对应参数时使用 `stream`=`nullptr`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/gpu_timer.h#L68)

<a id="body-cfec33c957aee4"></a> `stop_and_wait`。接口 `stop_and_wait` 在省略对应参数时使用 `stream`=`nullptr`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/gpu_timer.h#L68)

<a id="body-d01eddf7266d06"></a> `test_dropout_layer_norm_prenorm_training`。该输入/中间配置 `x0_scaled_pt` 从 `x0_pt * rearrange(rowscale, '... -> ... 1')` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L285)

<a id="body-a390e5a420c982"></a> `test_dropout_layer_norm_prenorm_training`。该输入/中间配置 `x0_scaled_ref` 从 `x0_ref * rearrange(rowscale, '... -> ... 1')` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L286)

<a id="body-49b3048910c315"></a> `test_dropout_layer_norm_training`。该输入/中间配置 `x0_scaled_pt` 从 `x0_pt * rearrange(rowscale, '... -> ... 1')` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L98)

<a id="body-c7959fc102fb69"></a> `test_dropout_layer_norm_training`。该输入/中间配置 `x0_scaled_ref` 从 `x0_ref * rearrange(rowscale, '... -> ... 1')` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L99)

<a id="body-82f3a960067ecc"></a> `test_lookup_caches_device_name_by_device_index`。该输入/中间配置 `device_name_calls` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_persistent_autotune_config.py#L439)

<a id="body-f0beab731ef8cf"></a> `to_us`。返回 `to_us` 中的 `float(value) * _UNIT_US[u]`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/metrics.py#L27)

<a id="body-484fa517836da6"></a> `validate_and_get_stream`。该输入/中间配置 `stream_property` 从 `stream.__cuda_stream__()` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_utils/protocols.py#L147)

<a id="body-1250761b3b422d"></a> `validate_private_shapes`。返回 `validate_private_shapes` 中的 `cast(dict[str, dict[str, Any]], payload)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/operator_layout.py#L87)

<a id="body-78cda1c57e52e0"></a> `validate_private_shapes`。返回 `validate_private_shapes` 中的 `cast(dict[str, dict[str, Any]], payload)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/problem/layout.py#L86)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
