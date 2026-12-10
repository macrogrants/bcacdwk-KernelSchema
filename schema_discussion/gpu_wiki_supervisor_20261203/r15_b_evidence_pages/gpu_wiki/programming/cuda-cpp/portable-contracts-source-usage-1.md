# PORTABLE · 返回与资源条件（1）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-b87e666826d1b3"></a> `_get_device_compute_capability.drv_api`。`_get_device_compute_capability.drv_api` 将 `result[0] if len(result) == 1 else result` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/device_info.py#L39)

<a id="site-b2c920b6b0766b"></a> `_get_device_compute_capability`。`_get_device_compute_capability` 将 `None` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/utils/device_info.py#L56)

<a id="site-bf65820da410aa"></a> `select_visible_devices`。`select_visible_devices` 将 `free_gpu_indices[0]` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tools/ci/run_fa4_ci.py#L49)

<a id="site-0e6248e280f5cf"></a> `examples/cudax/README.md`。这个工程在基础例上启用 cudax 实验库，详细构建回 example_project。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/cudax/README.md#L4)

<a id="site-2f024cb81939ce"></a> `head_kernel_is_initial_baseline`。`head_kernel_is_initial_baseline` 将 `bool(baseline_blob.stdout.strip() and baseline_blob.stdout.strip() == git_kernel_blob(workspace))` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/candidate_workspace/state.py#L83)

<a id="site-b9b78eadb1b7e8"></a> `general/resources.rst`。会议/视频资源导航，需要到原讲稿逐段证实。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/media/docs/pythonDSL/cute_dsl_general/resources.rst#L1)

<a id="site-b36bdc9da9550a"></a> `codegen/add_ptx_instruction.py`。CCCL 的 PTX wrapper/测试/手册由代码生成流程联动；主证据回已解析的固定生成文档和头。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/codegen/add_ptx_instruction.py#L73)

<a id="site-792b378e08797a"></a> `device_kernel_visibility/main.cu`。可见性实验宿主入口依次调用 a 与 b，设备定义在其他单元。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/main.cu#L1)

<a id="site-64754ff22fd250"></a> `host_stub_visibility/main.cu`。用于可见性/链接示例的宿主入口，调用/链接结果需对应其他编译单元。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/main.cu#L4)

<a id="site-775962c89cc668"></a> `_workspace_slug`。`_workspace_slug` 将 `slug` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/hardware.py#L69)

<a id="site-11928d17f41547"></a> `operator`。`operator` 将 `a.gflops_per_sec() > b.gflops_per_sec()` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/performance_report.cpp#L185)

<a id="site-7f9af2502523d3"></a> `ExecutionComposition.workspace_resources`。`ExecutionComposition.workspace_resources` 将 `values` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/assembly.py#L54)

<a id="site-e48aa1eef54178"></a> `& strided`。`& strided` 将 `this->at(kStrided)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pitch_linear_coord.h#L110)

<a id="site-5b8da04efdd1a3"></a> `& strided`。`& strided` 将 `this->at(kStrided)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pitch_linear_coord.h#L114)

<a id="site-e5ffceec848d5d"></a> `callback`。ncclResult_t (*init)(size_t nRanks, size_t nNodes, ncclDebugLogger_t logFunction, void **context)。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v4.h#L24)

<a id="site-69a68496838440"></a> `plugin/tuner/tuner_v`。NCCL tuner 的 getCollInfo/destroy 回调合同按 v2/v3/v4 文件分别记录；这是通信库插件 API。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v4.h#L43)

<a id="site-16808765224f36"></a> `callback`。ncclResult_t (*getCollInfo)(void* context, ncclFunc_t collType, size_t nBytes, int numPipeOps, float** collCostTable, int numAlgo, int numProto, int regBuff, int* nChannels)。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v4.h#L48)

<a id="site-b60f5caebe78ef"></a> `callback`。ncclResult_t (*destroy)(void* context)。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/tuner/tuner_v4.h#L54)

<a id="site-86b7eea2077b1f"></a> `pipeline/destructor.rst`。pipeline 析构函数的对象生命周期语义见本页。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/destructor.rst#L3)

<a id="site-1b44a4f141d287"></a> `_get_device_compute_capability.drv_api`。`_get_device_compute_capability.drv_api` 将 `result[0] if len(result) == 1 else result` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/device_info.py#L39)

<a id="site-c995b4100e4082"></a> `_get_device_compute_capability`。`_get_device_compute_capability` 将 `None` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/utils/device_info.py#L56)

<a id="site-9033d1a3d67dcb"></a> `template_cost_testing.h`。重复展开测试宏用于模板编译成本测试，未提供 GPU 指令耗时。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/template_cost_testing.h#L15)

<a id="site-8031738ef09938"></a> `examples/README.md`。工程示例给出 CMake 构建及 CTest 运行入口。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/README.md#L11)

<a id="site-ae862d056d9069"></a> `TrafficPattern.senders_ranks`。`TrafficPattern.senders_ranks` 将 `list(set(senders_ranks))` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/traffic_pattern.py#L63)

<a id="site-275914c22c9103"></a> `TrafficPattern.receivers_ranks`。`TrafficPattern.receivers_ranks` 将 `list(set(receivers_ranks))` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/traffic_pattern.py#L75)

<a id="site-311d2524dfb2d1"></a> `TrafficPattern.ranks`。`TrafficPattern.ranks` 将 `list(set(self.senders_ranks() + self.receivers_ranks()))` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/traffic_pattern.py#L79)

<a id="site-df9c26fd344ebd"></a> `__device__ std::tuple<ExplicitCopy> const_explicit_copy`。`__device__ std::tuple<ExplicitCopy> const_explicit_copy` 将 `{e}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.cnstr/const_Types.fail.cpp#L27)

<a id="site-e91532a2a1c6d0"></a> `__device__ std::tuple<ExplicitCopy> non_const_explicit_copy`。`__device__ std::tuple<ExplicitCopy> non_const_explicit_copy` 将 `{e}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.cnstr/const_Types.fail.cpp#L34)

<a id="site-512f3c47b5605b"></a> `__device__ std::tuple<ExplicitCopy> const_explicit_copy_no_brace`。`__device__ std::tuple<ExplicitCopy> const_explicit_copy_no_brace` 将 `e` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.cnstr/const_Types.fail.cpp#L41)

<a id="site-a4c3dce09f7f61"></a> `docs_src/source/contribute.md`。贡献流程与 bug/feature 报告入口，不是 GPU 编程知识。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/docs_src/source/contribute.md#L1)

<a id="site-dedcd1fe81b324"></a> `lock_path`。`lock_path` 将 `workspace / STATE_DIR / LOCK_NAME` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/core/lock.py#L242)

<a id="site-64f1b539fc26d6"></a> `__device__ cuda::std::span<T, extent> createImplicitSpan`。`__device__ cuda::std::span<T, extent> createImplicitSpan` 将 `{ptr, len}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/views.span/span.cons/iterator_len.verify.cpp#L23)

<a id="site-d89a4847851103"></a> `isEfaDevice`。`isEfaDevice` 将 `std::find(std::begin(kPciDeviceEfa), std::end(kPciDeviceEfa), device_id) != std::end(kPciDeviceEfa)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/utils/common/hw_info.cpp#L48)

<a id="site-01db4a71cc9cf6"></a> `ManagedCampaign.workspace`。`ManagedCampaign.workspace` 将 `self.request.workspace` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/campaign.py#L180)

<a id="site-f71034939bc7ca"></a> `ManagedCampaign.agent_access`。`ManagedCampaign.agent_access` 将 `原行表达式；符号 FilesystemAccess, FilesystemMount, workspace, True, hidden_paths, read_only_paths, tuple, name, inputs, exists` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/campaign.py#L243)

<a id="site-46a931b2c03c1c"></a> `resources/tools/extract_nvidia_asm.py`。资源目录入口转到 execution/profiling/nvidia 的同名实现，不是独立反汇编器。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/extract_nvidia_asm.py#L3)

<a id="site-24c21336be4d8d"></a> `format_diff._rank`。`format_diff._rank` 将 `0.0` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/row_key.py#L148)

<a id="site-02c91475fdfdde"></a> `codegen/cccl_paths.py`。源码、测试、文档根的生成工具路径映射，不定义指令语义。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/codegen/cccl_paths.py#L17)

<a id="site-01e81c843e4d7e"></a> `is_floating_point.rst`。cuda::is_floating_point 包装对应的 is_floating_point_v<T>，具体实现类型范围回头文件。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/type_traits/is_floating_point.rst#L14)

<a id="site-b8c3262ed35af5"></a> `RematerializeThreadIdxX`。`RematerializeThreadIdxX` 将 `threadIdx.x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/index_remat.h#L50)

<a id="site-07067f6ad710fa"></a> `RematerializeThreadIdxY`。`RematerializeThreadIdxY` 将 `threadIdx.y` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/index_remat.h#L56)

<a id="site-f63162bc530d44"></a> `RematerializeThreadIdxZ`。`RematerializeThreadIdxZ` 将 `threadIdx.z` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/index_remat.h#L62)

<a id="site-fba6d35cfb8e04"></a> `& strided`。`& strided` 将 `this->at(kStrided)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pitch_linear_coord.h#L110)

<a id="site-b6a9f34f59378a"></a> `& strided`。`& strided` 将 `this->at(kStrided)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pitch_linear_coord.h#L114)

<a id="site-425584a21181b1"></a> `& strided`。`& strided` 将 `this->at(kStrided)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pitch_linear_coord.h#L110)

<a id="site-98403adf3b9a1c"></a> `& strided`。`& strided` 将 `this->at(kStrided)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pitch_linear_coord.h#L114)

<a id="site-2529b831cd0614"></a> `jit/fp8_quantization.py`。FP8 quantization JIT 明列 BF16/FP8/FP4 构建宏和 source/include 输入；硬件行为另凭编译及实测。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/fp8_quantization.py#L38)

<a id="site-766f2ae4c72d72"></a> `plugins/mixed/README.md`。NCCL mixed 示例在单库中组合 Net 与 Tuner 插件接口。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/mixed/README.md#L3)

<a id="site-16fc161819f722"></a> `radix_sort_keys`。`radix_sort_keys` 将 `_radix_sort(dtype, threads_per_block, items_per_thread, descending=False)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/block/_block_radix_sort.py#L173)

<a id="site-37a115080dba60"></a> `radix_sort_keys_descending`。`radix_sort_keys_descending` 将 `_radix_sort(dtype, threads_per_block, items_per_thread, descending=True)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/block/_block_radix_sort.py#L214)

<a id="site-56e3ea7409e10e"></a> `check_predefined_macros.h`。用预处理条件/错误诊断检验 NVRTC 预定义宏与预期是否相符。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvrtcc/test/common/check_predefined_macros.h#L55)

<a id="site-0eac3fddf2dc76"></a> `_has_symint`。`_has_symint` 将 `any((isinstance(s, torch.SymInt) for s in strides))` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/torch_library_op.py#L62)

<a id="site-31788ead332f0e"></a> `type_hint.py`。Python 类型注解列出通用/分组 GEMM 以及可传张量表示；类型注解不能替代运行时 dtype/stride 检查。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/type_hint.py#L33)

<a id="site-c895ea2598c32a"></a> `from_string<SaveWorkspace>`。`from_string<SaveWorkspace>` 将 `possible.enumerant` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/enumerated_types.cpp#L215)

<a id="site-49a12b955e4f1d"></a> `from_string<SaveWorkspace>`。`from_string<SaveWorkspace>` 将 `SaveWorkspace::kInvalid` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/enumerated_types.cpp#L219)

<a id="site-2d1bce92435158"></a> `source_name`。`source_name` 将 `not (first in WORKSPACE_ONLY or ignored(name))` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/tree.py#L65)

<a id="site-04aad0f8424197"></a> `snapshot`。`snapshot` 将 `pack(collect(workspace, policy), policy)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/tree.py#L224)

<a id="site-6953e77232bcc5"></a> `nccl/_version.py`。本文件只标记 nccl4py 包版本，实际 NCCL 库/驱动版本另取证。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/_version.py#L8)

<a id="site-168a4bd5b6ab1c"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L53)

<a id="site-3dbfff98145385"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L65)

<a id="site-2ac90490ae3766"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L77)

<a id="site-8928429fa8f3f3"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L89)

<a id="site-bfa8b356b64b50"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L101)

<a id="site-24e98e35225e5e"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L113)

<a id="site-f48593cd2fe834"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L125)

<a id="site-92c85024429b67"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L139)

<a id="site-e8445fbe2d0a64"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L151)

<a id="site-e634e3b61d1717"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L163)

<a id="site-84fbaf0f7fb259"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L179)

<a id="site-fcc24def94475a"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L196)

<a id="site-c093e3ecb38d3d"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L216)

<a id="site-a9d9d825b42bbb"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L233)

<a id="site-133f82cb20cf1d"></a> `jit/attention/variants.py`。fa2/fa3 选择不同 attention sink 源声明；同名入口不能认作同一实现。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/variants.py#L168)

<a id="site-cfa48152ef41b2"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L53)

<a id="site-d0dadf942e7e7d"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L65)

<a id="site-6ba5b49bc6f272"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L77)

<a id="site-e54b44520b7924"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L89)

<a id="site-7aba302b3b9b37"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L101)

<a id="site-b017e4b4b6dd60"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L113)

<a id="site-c2e3a01d9329f9"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L125)

<a id="site-0f8745db24964d"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L139)

<a id="site-818346185ef633"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L151)

<a id="site-3ba3b50fcaa211"></a> `to_device`。`to_device` 将 `x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L163)

<a id="site-bad2a16c2cbc05"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L179)

<a id="site-935b2b10676b82"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L196)

<a id="site-1cd2e18764d8bb"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L216)

<a id="site-b552afdc1b7496"></a> `to_device`。`to_device` 将 `reinterpret_cast<device_type const &>(x)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L233)

<a id="site-303d645295a2bc"></a> `utils/layout.py`。DeepGEMM 的 M/K 兼容别名都指 MK alignment；导入 TMA helper 的 try/except 与这些导出分开。 [真实调用或声明](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/utils/layout.py#L20)

<a id="site-5c6982c6aaa1dd"></a> `floating_point_nvrtc.h`。NVRTC 路径的浮点分类按指数/尾数区分 NaN、无穷、次正规、零和普通值。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/floating_point_nvrtc.h#L53)

<a id="site-8977679caabd0b"></a> `from_string<SaveWorkspace>`。`from_string<SaveWorkspace>` 将 `possible.enumerant` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/enumerated_types.cpp#L215)

<a id="site-9ab40ce0bdb354"></a> `from_string<SaveWorkspace>`。`from_string<SaveWorkspace>` 将 `SaveWorkspace::kInvalid` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/enumerated_types.cpp#L219)

<a id="site-f57af0cdb9e78f"></a> `PerformanceData.get_config_key`。`PerformanceData.get_config_key` 将 `(self.collective, self.nodes, self.ranks, self.pipeOps, self.regBuff)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/tuner/example/scripts/optimize_config.py#L65)

<a id="site-ae80eec8b4a855"></a> `nasty_macros.h`。测试通过预定义恶意同名宏检验标准头的宏名卫生，属于编译测试支持。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/nasty_macros.h#L8)

<a id="site-b11eeff225aa49"></a> `extended_api/math/isqrt.rst`。整数平方根向下取整。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/isqrt.rst#L18)

<a id="site-9b6e219c944b98"></a> `__device__ cuda::std::span<T, extent> createImplicitSpan`。`__device__ cuda::std::span<T, extent> createImplicitSpan` 将 `{c}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/views.span/span.cons/range.verify.cpp#L90)

<a id="site-8f1e353fdc1fbf"></a> `enable_smem_spilling.rst`。该 libcu++ 包装以 PTX ISA 9.0 说明 enable_smem_spilling pragma；是否发生溢出仍须编译/运行数据。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/pragmas/enable_smem_spilling.rst#L12)

<a id="site-a5959b30e3a801"></a> `others/pytorch/distributed/README.md`。分布式通信示例列出 all-to-all 等测试运行入口，设备拓扑与带宽须回实际测量。 [真实调用或声明](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/README.md#L54)

<a id="site-753e71fb9776a2"></a> `media/docs/pythonDSL/functionality.rst`。CuTe DSL 文档按 Ampere/Hopper/Blackwell 分列 MMA dtype，具体受限项另链 limitations。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/functionality.rst#L8)

<a id="site-e1fa7be2436932"></a> `docs_src/source/contribute.md`。贡献流程与 bug/feature 报告入口，不是 GPU 编程知识。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/docs_src/source/contribute.md#L1)

<a id="site-24d9eb273a4644"></a> `tests/test_sanitizer.py`。真实工具是 compute-sanitizer，脚本在子进程设置 launch-blocking/禁 tensor 缓存等，使诊断条件与常规计时不同。 [真实调用或声明](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_sanitizer.py#L64)

<a id="site-891bb87a87852e"></a> `_fake_packbits`。`_fake_packbits` 将 `torch.empty((x.size(0) + 7) // 8, dtype=torch.uint8, device=x.device)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/packbits.py#L43)

<a id="site-c5c069ab263c70"></a> `detail/dependent_false.hpp`。依赖模板实参的布尔值支持让不受支持的 specialization 在实例化时触发断言。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/dependent_false.hpp#L41)

<a id="site-edd166de1800a6"></a> `epilogue/thread/detail.hpp`。空的 NoOp 标记类型本身不描述可执行 epilogue。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/detail.hpp#L47)

<a id="site-cc6c547a8bb084"></a> `general/resources.rst`。会议/视频资源导航，需要到原讲稿逐段证实。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/resources.rst#L1)

<a id="site-565995198ca8f9"></a> `gflops_per_sec`。`gflops_per_sec` 将 `double(flops) / runtime / 1.0e6` 作为返回值。计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/performance_result.h#L121)

<a id="site-c9327889e2fbe8"></a> `requirements.txt`。项目安装约束文档，以给定条件和排除版本为准；不能推设备物理特性。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/requirements.txt#L1)

<a id="site-7eaa4138722a82"></a> `RematerializeThreadIdxX`。`RematerializeThreadIdxX` 将 `threadIdx.x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/index_remat.h#L50)

<a id="site-3f3be550108904"></a> `RematerializeThreadIdxY`。`RematerializeThreadIdxY` 将 `threadIdx.y` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/index_remat.h#L56)

<a id="site-f81d6981f4fd34"></a> `RematerializeThreadIdxZ`。`RematerializeThreadIdxZ` 将 `threadIdx.z` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/index_remat.h#L62)

<a id="site-936ffe0fa3804a"></a> `quack/trace.py`。此 QuACK 版本移除原 trace API，导入立即报错；同仓示例使用 NVIDIA IKET。 [真实调用或声明](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/trace.py#L3)

<a id="site-36111cfcf328d3"></a> `operator`。`operator` 将 `a.gflops_per_sec() > b.gflops_per_sec()` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/performance_report.cpp#L185)

<a id="site-2ec16e01e6d1ad"></a> `RematerializeThreadIdxX`。`RematerializeThreadIdxX` 将 `threadIdx.x` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/index_remat.h#L50)

<a id="site-2a2dec14d3fab8"></a> `RematerializeThreadIdxY`。`RematerializeThreadIdxY` 将 `threadIdx.y` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/index_remat.h#L56)

<a id="site-17f410bd3b672e"></a> `RematerializeThreadIdxZ`。`RematerializeThreadIdxZ` 将 `threadIdx.z` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/index_remat.h#L62)

<a id="site-eb1e293e1779c2"></a> `gemm_universal_decl.h`。这里只前向声明 GemmUniversal；旧 API 与 3.x 的模板位置含义查注释，实例化回具体 kernel。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/gemm_universal_decl.h#L57)

<a id="site-5f7b474a884246"></a> `gemm_universal_decl.h`。这里只前向声明 GemmUniversal；旧 API 与 3.x 的模板位置含义查注释，实例化回具体 kernel。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_universal_decl.h#L57)

<a id="site-706b78bc977177"></a> `gemm_universal_decl.h`。这里只前向声明 GemmUniversal；旧 API 与 3.x 的模板位置含义查注释，实例化回具体 kernel。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_universal_decl.h#L57)

<a id="site-d6b18a473af2cb"></a> `gflops_per_sec`。`gflops_per_sec` 将 `double(flops) / runtime / 1.0e6` 作为返回值。计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/performance_result.h#L121)

<a id="site-ad8e56d6d00c48"></a> `snapshot_command_inputs`。`snapshot_command_inputs` 将 `snapshot(workspace, selections, filesystem_access=filesystem_access, max_file_bytes=max_file_bytes)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/__init__.py#L13)

<a id="site-fa011bf1d44de4"></a> `detail/dependent_false.hpp`。依赖模板实参的布尔值支持让不受支持的 specialization 在实例化时触发断言。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/dependent_false.hpp#L41)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
