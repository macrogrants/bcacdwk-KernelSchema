# PORTABLE · 返回与资源条件（2）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-92932b813c8ee4"></a> `detail/dependent_false.hpp`。依赖模板实参的布尔值支持让不受支持的 specialization 在实例化时触发断言。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/dependent_false.hpp#L41)

<a id="site-9dbe702a9bfdfe"></a> `getEnvMmhaMultiblockDebug`。`getEnvMmhaMultiblockDebug` 将 `forceMmhaMaxSeqLenTile` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/envUtils.cpp#L152)

<a id="site-d054fe1515fcbc"></a> `getEnvUseTileSizeKv64ForTrtllmGen`。`getEnvUseTileSizeKv64ForTrtllmGen` 将 `useTileSizeKv64` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/envUtils.cpp#L191)

<a id="site-fe413af0182e26"></a> `getEnvAllReduceWorkspaceSize`。`getEnvAllReduceWorkspaceSize` 将 `workspaceSize` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/envUtils.cpp#L274)

<a id="site-cbe54fd1176902"></a> `benchmarks/scripts/search.py`。bench 搜索调用本身不记目标卡；文件将驱动、宿主编译器、GPU 时钟和 ECC 列为待补环境。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/benchmarks/scripts/search.py#L3)

<a id="site-694deb0a94aba4"></a> `empty_multimem.device_to_num`。`empty_multimem.device_to_num` 将 `device.index if device.index is not None else 0` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/allreduce.py#L189)

<a id="site-2841df8be94e7a"></a> `empty_multimem.device_to_num`。`empty_multimem.device_to_num` 将 `-1` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/allreduce.py#L191)

<a id="site-f3ffcfa14639bf"></a> `empty_multimem`。`empty_multimem` 将 `(hdl.get_buffer(hdl.rank, size, dtype=dtype), hdl)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/allreduce.py#L200)

<a id="site-349dc8e8a8fea1"></a> `epilogue/thread/detail.hpp`。空的 NoOp 标记类型本身不描述可执行 epilogue。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/detail.hpp#L47)

<a id="site-22ed671c893ee3"></a> `CTAPolicy.Default`。0。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/constants.py#L49)

<a id="site-8900aeecd59a3e"></a> `CTAPolicy.Efficiency`。1。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/constants.py#L51)

<a id="site-d68d980f58cf89"></a> `CTAPolicy.Zero`。2。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/constants.py#L53)

<a id="site-a6564b7ed2d367"></a> `CommShrinkFlag.Default`。0。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/constants.py#L63)

<a id="site-ed8a271fca76f0"></a> `CommShrinkFlag.Abort`。1。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/constants.py#L65)

<a id="site-9391e8c9d25c23"></a> `CommSuspendFlag.Mem`。1。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/constants.py#L75)

<a id="site-6fd410bf9bd072"></a> `WindowFlag.Default`。0。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/constants.py#L85)

<a id="site-53b6ea0d18a760"></a> `WindowFlag.CollSymmetric`。1。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/constants.py#L87)

<a id="site-a164c182b880a1"></a> `WindowFlag.StrictOrdering`。2。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/constants.py#L89)

<a id="site-b82a224fd06f46"></a> `_typed_workspace_limitation`。`_typed_workspace_limitation` 将 `str(exc)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_policy.py#L19)

<a id="site-7db4adb74121b2"></a> `_typed_workspace_limitation`。`_typed_workspace_limitation` 将 `None` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_policy.py#L90)

<a id="site-43a6aebc56199b"></a> `isFinegrained`。`isFinegrained` 将 `op == WeightOnlyQuantOp::FINEGRAINED_SCALE_AND_ZEROS &#124;&#124; op == WeightOnlyQuantOp::FINEGRAINED_SCALE_ONLY` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/weight_only_quant_op.h#L34)

<a id="site-b44f766ee6c5c5"></a> `hasZero`。`hasZero` 将 `op == WeightOnlyQuantOp::FINEGRAINED_SCALE_AND_ZEROS` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/weight_only_quant_op.h#L39)

<a id="site-c19ec097ab4621"></a> `SourceTree.prepare_source`。`SourceTree.prepare_source` 将 `SourceContent(tuple((WorkspaceFile(name, text=data.decode()) for name, data in artifact.materialized_files.items())))` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/source_tree.py#L341)

<a id="site-2485c5acda88f4"></a> `SourceTree.collect`。`SourceTree.collect` 将 `collect(workspace, policy, validate=validate)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/source_tree.py#L353)

<a id="site-2f6465863a9a9f"></a> `SourceTree.from_git`。`SourceTree.from_git` 将 `validate_files(git_files(workspace, revision), policy)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/source_tree.py#L354)

<a id="site-aa2c7b0d9effd3"></a> `SourceTree.obsolete`。`SourceTree.obsolete` 将 `set(collect(workspace, policy, validate=False))` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/source_tree.py#L361)

<a id="site-5364e32f6f2de9"></a> `SourceTree.declared_paths`。`SourceTree.declared_paths` 将 `set(collect(workspace, policy))` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/source_tree.py#L369)

<a id="site-65e5a25dc4ede1"></a> `SourceTree.evidence_paths`。`SourceTree.evidence_paths` 将 `self.declared_paths(workspace, policy)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/source_tree.py#L370)

<a id="site-1a50c739301fb8"></a> `ncclResult_t pluginDevices`。`ncclResult_t pluginDevices` 将 `ncclSuccess` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/plugin.c#L16)

<a id="site-dd6e4e7d21fba7"></a> `ncclResult_t pluginGetDeviceMr`。`ncclResult_t pluginGetDeviceMr` 将 `ncclInternalError` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/plugin.c#L72)

<a id="site-e7384a3a947078"></a> `ncclResult_t pluginMakeVDevice`。`ncclResult_t pluginMakeVDevice` 将 `ncclInternalError` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/plugin.c#L73)

<a id="site-55525a4af18640"></a> `ncclResult_t pluginMakeVDevice_v11`。`ncclResult_t pluginMakeVDevice_v11` 将 `ncclInternalError` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/plugin.c#L142)

<a id="site-d8d8ab3fae2b2b"></a> `ncclResult_t pluginMakeVDevice_v10`。`ncclResult_t pluginMakeVDevice_v10` 将 `ncclInternalError` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/plugin.c#L207)

<a id="site-0e66a97e1b4ccb"></a> `ncclResult_t pluginMakeVDevice_v9`。`ncclResult_t pluginMakeVDevice_v9` 将 `ncclInternalError` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/plugin.c#L253)

<a id="site-dc2b98e537d5b4"></a> `plugins/tuner/basic/README.md`。NCCL 基础 tuner 为接口占位样例；不给实测最佳策略。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/tuner/basic/README.md#L3)

<a id="site-be3bfaea9f8ba6"></a> `computeSwizzledLayoutSFSize`。`computeSwizzledLayoutSFSize` 将 `static_cast<int64_t>(paddedRow) * paddedColumn` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.h#L40)

<a id="site-36004bd06cf044"></a> `computeLinearLayoutSFSize`。`computeLinearLayoutSFSize` 将 `static_cast<int64_t>(totalRow) * totalColumn` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.h#L44)

<a id="site-84848fdd7264bf"></a> `backend/evt/passes/util.py`。该 EVT 实现用 cc_map 选择编译实现；下文按固定字典项核算。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/util.py#L38)

<a id="site-d4879f50d1ecc9"></a> `ATTRIBUTIONS-CPP.md`。第三方归属/许可清单；仅用于核权属。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/ATTRIBUTIONS-CPP.md#L2)

<a id="site-7875f604f82dcc"></a> `get_vllm_comm_module.init_custom_ar`。`get_vllm_comm_module.init_custom_ar` 将 `module.init_custom_ar(ipc_ptrs, rank_data, rank, full_nvlink)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/vllm_ar.py#L39)

<a id="site-7f5b0f163ea855"></a> `init_custom_ar`。`init_custom_ar` 将 `get_vllm_comm_module().init_custom_ar(ipc_tensors, rank_data, rank, full_nvlink)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/vllm_ar.py#L116)

<a id="site-2cc898a4832e6d"></a> `_CCCL_HOST_DEVICE make_transform_output_iterator`。`_CCCL_HOST_DEVICE make_transform_output_iterator` 将 `transform_output_iterator<UnaryFunction, OutputIterator>(out, fun)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/transform_output_iterator.h#L171)

<a id="site-5c36e933b13760"></a> `CUTLASS_HOST_DEVICE static cutlass::int4b_t const max`。`CUTLASS_HOST_DEVICE static cutlass::int4b_t const max` 将 `7` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/integer_subbyte.h#L228)

<a id="site-968c10d38cc0ae"></a> `gemm_universal_allreduce.hpp`。all-reduce 的 GemmARUniversal 是前向声明；实际归约与注册条件回实现。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/gemm_universal_allreduce.hpp#L52)

<a id="site-a0cd842aad8ad9"></a> `Coord<Rank, Index> operator*`。`Coord<Rank, Index> operator*` 将 `coord` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L379)

<a id="site-ed6f6c8484a3ba"></a> `Coord<Rank, Index> operator*`。`Coord<Rank, Index> operator*` 将 `coord` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L390)

<a id="site-3304cbc69d6a80"></a> `Coord<Rank, Index> operator/`。`Coord<Rank, Index> operator/` 将 `coord` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L401)

<a id="site-8420e7dd423898"></a> `Coord<Rank, Index> operator/`。`Coord<Rank, Index> operator/` 将 `coord` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L412)

<a id="site-7bc129a6adc22f"></a> `__device__`。`__device__` 将 `val` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/ConvertibleToIntegral.h#L90)

<a id="site-ed303f8aa1779a"></a> `_CCCL_HOST_DEVICE make_transform_input_output_iterator`。`_CCCL_HOST_DEVICE make_transform_input_output_iterator` 将 `transform_input_output_iterator<InputFunction, OutputFunction, Iterator>(io, input_function, output_function)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/transform_input_output_iterator.h#L206)

<a id="site-ecdb81262083c8"></a> `extended_api/math/ipow.rst`。libcu++ 的 constexpr 整数幂示例给定 0^0=1、整数 23 的 −1 次幂为 0；这改不了实际输入类型合同。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/ipow.rst#L52)

<a id="site-c93583ee92325d"></a> `numeric/overflow_result.rst`。overflow_result 同时携带算术结果与 overflow 标记；二者不能都当作结果值。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/numeric/overflow_result.rst#L12)

<a id="site-cd048cb3a8fae3"></a> `__cccl/os.h`。用预定义系统宏选择 CCCL 的主机目标，不能作为被测 GPU 识别。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/os.h#L11)

<a id="site-45ca194fd16baa"></a> `_key_for`。`_key_for` 将 `_KEY_FUNCTIONS[DeviceArrayLike](value)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_caching.py#L51)

<a id="site-4bd180b525d0d2"></a> `docs/api/ffpa_attn.md`。FFPA 的 API 文档按 fixed/varlen 调用与 backend 类型引用，CUDA/CuTe DSL 各回其定义。 [真实调用或声明](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/api/ffpa_attn.md#L21)

<a id="site-96a2bdf59ebdd5"></a> `& getAllDevices`。`& getAllDevices` 将 `all_devices` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/utils/libfabric/libfabric_topology.h#L215)

<a id="site-d86e5e501e6785"></a> `getMrAttrIface`。`getMrAttrIface` 将 `(device_id < num_nvidia_accel) ? FI_HMEM_CUDA : FI_HMEM_NEURON` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/utils/libfabric/libfabric_topology.h#L234)

<a id="site-f16344f73c6d26"></a> `gflops_per_sec`。`gflops_per_sec` 将 `double(flops) / runtime / 1.0e6` 作为返回值。计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/profiler/include/cutlass/profiler/performance_result.h#L115)

<a id="site-82be011d2bd1d0"></a> `inspector/version.h`。profiler 插件版本常量；实际采集版本按运行记录。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/version.h#L8)

<a id="site-64c0f8187341ac"></a> `detail/dependent_false.hpp`。依赖模板实参的布尔值支持让不受支持的 specialization 在实例化时触发断言。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/dependent_false.hpp#L41)

<a id="site-aebf8831ccc9d7"></a> `plugins/tuner/example/scripts/README.md`。示例从性能 CSV 产生 tuner 配置；样例输入和实机观测需区分。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/tuner/example/scripts/README.md#L7)

<a id="site-ebb96d0e405695"></a> `callback`。ncclResult_t (*init)(size_t nRanks, size_t nNodes, ncclDebugLogger_t logFunction, void **context)。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v2.h#L24)

<a id="site-6536b1cc8a1945"></a> `plugin/tuner/tuner_v`。NCCL tuner 的 getCollInfo/destroy 回调合同按 v2/v3/v4 文件分别记录；这是通信库插件 API。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v2.h#L40)

<a id="site-fd81acb5dbc7be"></a> `callback`。ncclResult_t (*getCollInfo)(void* context, ncclFunc_t collType, size_t nBytes, int collNetSupport, int nvlsSupport, int numPipeOps, int* algorithm, int* protocol, int* nChannels)。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v2.h#L45)

<a id="site-c664adced4300a"></a> `callback`。ncclResult_t (*destroy)(void* context)。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v2.h#L51)

<a id="site-4a0fdf0ed74001"></a> `nominal_4b_items_to_items`。`nominal_4b_items_to_items` 将 `std::clamp(nominal_4b_items_per_thread * 4 / key_size, 1, nominal_4b_items_per_thread)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/util/tuning.cpp#L17)

<a id="site-ccec0e9f73cc8b"></a> `docs/cli.rst`。FlashInfer CLI 的模块/缓存/工件管理入口，工具管理与算子运行分开。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/cli.rst#L6)

<a id="site-07dfaedeac1b69"></a> `Coord<Rank, Index> operator*`。`Coord<Rank, Index> operator*` 将 `coord` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L389)

<a id="site-ba70f7e36d3ea6"></a> `Coord<Rank, Index> operator*`。`Coord<Rank, Index> operator*` 将 `coord` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L400)

<a id="site-fc84940d7f8473"></a> `Coord<Rank, Index> operator/`。`Coord<Rank, Index> operator/` 将 `coord` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L411)

<a id="site-8bc3ba73ea608f"></a> `Coord<Rank, Index> operator/`。`Coord<Rank, Index> operator/` 将 `coord` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L422)

<a id="site-3ce06eccc0050d"></a> `extern_c.h`。条件宏给 C++ 入口使用 C 链接，属于宿主 ABI 支持。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/include/cccl/c/extern_c.h#L13)

<a id="site-6fbcad0169d0f9"></a> `epilogue/thread/detail.hpp`。空的 NoOp 标记类型本身不描述可执行 epilogue。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/thread/detail.hpp#L47)

<a id="site-d76af67e3829fa"></a> `epilogue/thread/detail.hpp`。空的 NoOp 标记类型本身不描述可执行 epilogue。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/detail.hpp#L47)

<a id="site-9ae647c18ca40c"></a> `serve`。`serve` 将 `原行表达式；符号 record, type, level, retrieval, value, items, locator, links, payload, evidence, summary, worth, rank, score, tier, gain, else` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/check_kernel_wiki.py#L202)

<a id="site-cd9063b07c51b5"></a> `Scope.agent_workspace`。`Scope.agent_workspace` 将 `candidate if candidate.is_dir() else self.workspace` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/observability/_internal/common.py#L91)

<a id="site-b287b27207e00b"></a> `resolve_workspace`。`resolve_workspace` 将 `workspace` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/observability/_internal/common.py#L102)

<a id="site-2c2a9ca540ad48"></a> `docs/cub/developer/thread_level.rst`。CUB 文档把单线程函数与 warp/block/device 集体算法分层，应依每次调用的线程参与范围判断同步。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/thread_level.rst#L7)

<a id="site-2a4d5a4da9735d"></a> `vectorAdd.cu`。此固定单元只保存版权及 vector-add 说明；本文件里没有实际 kernel body。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/0_Introduction/vectorAdd/vectorAdd.cu#L39)

<a id="site-efb12626b29654"></a> `callback`。ncclResult_t (*init)(size_t nRanks, size_t nNodes, ncclDebugLogger_t logFunction, void **context)。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v3.h#L24)

<a id="site-57e2539157da9d"></a> `plugin/tuner/tuner_v`。NCCL tuner 的 getCollInfo/destroy 回调合同按 v2/v3/v4 文件分别记录；这是通信库插件 API。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v3.h#L42)

<a id="site-e3cd2f1b832073"></a> `callback`。ncclResult_t (*getCollInfo)(void* context, ncclFunc_t collType, size_t nBytes, int numPipeOps, float** collCostTable, int numAlgo, int numProto, int* nChannels)。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v3.h#L47)

<a id="site-b3da9f54694b75"></a> `callback`。ncclResult_t (*destroy)(void* context)。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v3.h#L53)

<a id="site-42dfe90fe19a07"></a> `_production_review_candidate_paths`。`_production_review_candidate_paths` 将 `[workspace / name for name in sorted(collect(workspace, policy))]` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/session_io.py#L151)

<a id="site-c4b1d0800b3a08"></a> `build_and_bisect_tools.rst`。CCCL 的构建和二分工具用于定位变更，未报告 kernel 指令性能。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/build_and_bisect_tools.rst#L1)

<a id="site-fc8d65cce452ca"></a> `sandbox_full_workflow.md`。运行入口提示可复用完全匹配的历史结果；当前 case 的真实性仍回原报告。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/prompts/research-episodes/sandbox_full_workflow.md#L7)

<a id="site-4b390ea0758395"></a> `_workspace_slug`。`_workspace_slug` 将 `slug` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/hardware.py#L71)

<a id="site-19007a80fd7b73"></a> `get_rank`。`get_rank` 将 `dimensions` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/cyclic_shape.cuh#L109)

<a id="site-f9c4e84e05b549"></a> `apply`。`apply` 将 `cyclic_shape<dimensions>(begins, ends, strides)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/cyclic_shape.cuh#L225)

<a id="site-ee98d33947338b"></a> `resolve.get`。`resolve.get` 将 `read_regular_bytes(workspace / name, limit=MAX_FILE + 1)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/registry.py#L48)

<a id="site-8eab581d3242fb"></a> `type_hint.py`。Python 类型注解列出通用/分组 GEMM 以及可传张量表示；类型注解不能替代运行时 dtype/stride 检查。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/type_hint.py#L33)

<a id="site-e3064fa7de8304"></a> `type_hint.py`。Python 类型注解列出通用/分组 GEMM 以及可传张量表示；类型注解不能替代运行时 dtype/stride 检查。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/type_hint.py#L33)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
