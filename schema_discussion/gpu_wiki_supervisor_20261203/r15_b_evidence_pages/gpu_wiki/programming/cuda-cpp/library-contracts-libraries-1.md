# 按固定项目版本理解接口（1）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-d433d868d09c85"></a> 原 SM90 配置搜索按 tile/布局与 MMA 资源列出可行组，再实测筛选。 [SM90_BLOCK_SIZE_TUNING.md，1](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/SM90_BLOCK_SIZE_TUNING.md#L1)

<a id="source-a4317f51887315"></a> Hopper FA 后向的 preprocessing 与 main kernel 要共享实际 tile_m；旧默认 128 与部分 causal 配置 64 的差异会改变 varlen 块边界。 [VARLEN_PREPROCESS_TILE_BUG.md，1](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/VARLEN_PREPROCESS_TILE_BUG.md#L1)

<a id="source-5677f423912022"></a> 命名约定、兼容政策、课程或导航；已链接实现或版本说明才提供具体调用合同。 [PUBLICATIONS.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/PUBLICATIONS.md#L1)

<a id="source-dbc286caaeda27"></a> 命名约定、兼容政策、课程或导航；已链接实现或版本说明才提供具体调用合同。 [PUBLICATIONS.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/PUBLICATIONS.md#L1)

<a id="source-d0b966a6bb11ae"></a> 命名约定、兼容政策、课程或导航；已链接实现或版本说明才提供具体调用合同。 [PUBLICATIONS.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/PUBLICATIONS.md#L1)

<a id="source-bb9c6625e15994"></a> 原版本将 dense decode、sparse decode、dense/sparse prefill 按 SM 与 MQA/MHA、KV dtype 分发；同一族名不共享全部 shape 支持。 当时文档的版本标记为 `CUDA 12.8@35 &#124; CUDA 12.9@51`。 [README.md，1](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/README.md#L1)

<a id="source-5f4993fa9746c7"></a> 原版 SM90/SM100 分别要求 FP32 和 packed UE8M0 scale，左侧布局需相应转置与 TMA 对齐。 当时文档的版本标记为 `Python 3.8@30 &#124; CUDA 12.3@33 &#124; CUDA 12.9@35 &#124; CUTLASS 4.0@37`。 [README.md，1](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/README.md#L1)

<a id="source-d6ff8af4b82d99"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/README.md#L1)

<a id="source-80b665e1f4c881"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [DESCRIPTION.rst，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/DESCRIPTION.rst#L1)

<a id="source-ad6f59467a6589"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/README.md#L1)

<a id="source-3269f1114fa95f"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [runtime_policy_readme.md，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/util/runtime_policy_readme.md#L1)

<a id="source-38d0bdb6e0398d"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [ci-overview.md，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/ci-overview.md#L1)

<a id="source-97d58854c42b2d"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 当时文档的版本标记为 `cuda12.9@106`。 [README.md，1](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/contrib/aws-efa/README.md#L1)

<a id="source-04a946c9d563e8"></a> 原版本将 dense decode、sparse decode、dense/sparse prefill 按 SM 与 MQA/MHA、KV dtype 分发；同一族名不共享全部 shape 支持。 [README.md，1](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head128/README.md#L1)

<a id="source-79286b765239f8"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [README.md，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/ptx-json/README.md#L1)

<a id="source-3bfe775d559795"></a> FlashMLA 对 Hopper 的解码分块比较在原 KV 布局与 token/head 规模下成立，sparse FP8 的取数/反量化需与 dense 版本分开。 [20250422-new-kernel-deep-dive.md，1](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/docs/20250422-new-kernel-deep-dive.md#L1)

<a id="source-790235a291b951"></a> FlashMLA 对 Hopper 的解码分块比较在原 KV 布局与 token/head 规模下成立，sparse FP8 的取数/反量化需与 dense 版本分开。 [20250929-hopper-fp8-sparse-deep-dive.md，1](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/docs/20250929-hopper-fp8-sparse-deep-dive.md#L1)

<a id="source-a09c8c290d24ae"></a> 候选配置先按可编译性、显存/共享内存和问题形状筛选，再独立校验与实测；保存 shape 与环境以复用调优结果。 [autotuning.rst，4](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/autotuning.rst#L4)

<a id="source-7322e527e60dce"></a> 原 cuLA/CuTe 文档按阶段拆状态更新与输出。追查 carry 经寄存器还是 GMEM、分隔 TMA 与 MMA 的屏障和最后回写的 dtype。 [chunk_delta_h_pipeline.md，1](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/docs/chunk_delta_h_pipeline.md#L1)

<a id="source-a88d2146c40d0b"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [nvtx.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/nvtx.rst#L4)

<a id="source-690b6b06f29d43"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [lower_level_api.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cudax/stf/lower_level_api.rst#L4)

<a id="source-842aed26327ebb"></a> NIXL 按 backend 注册内存与连接、提交传输并查询完成；与 Tensor Core 单卡 GEMM 的 launch 边界分开。 [nixl_doxygen.md，17](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/docs/doxygen/nixl_doxygen.md#L17)

<a id="source-6af7f958e28fa9"></a> Python 元编程追踪构造 device IR；依赖动态值的控制流与编译期展开分别核，不能把 host 条件当设备分支。 [dsl_control_flow.rst，8](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/docs/dsl_control_flow.rst#L8)

<a id="source-68764f23d7253e"></a> 原 NCCL Communicator 示例中进程、线程、device 和 rank 逐一绑定。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/01_communicators/01_multiple_devices_single_process/README.md#L8)

<a id="source-6e0b887b11091e"></a> 原 NCCL Communicator 示例中进程、线程、device 和 rank 逐一绑定。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/01_communicators/02_one_device_per_pthread/README.md#L8)

<a id="source-7f1ec8fb6762bf"></a> 原 NCCL Communicator 示例中进程、线程、device 和 rank 逐一绑定。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/01_communicators/03_one_device_per_process_mpi/README.md#L8)

<a id="source-7408d3014d3d91"></a> 原 NCCL Communicator 示例中进程、线程、device 和 rank 逐一绑定。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/01_communicators/README.md#L8)

<a id="source-44c262af8a65f6"></a> NCCL 成对 send/recv 的 peer 和 buffer 必须在各 rank 匹配。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/02_point_to_point/README.md#L8)

<a id="source-7ccb1cd6ccbafe"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/README.md#L8)

<a id="source-392b3ebd163cc5"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/common/README.md#L1)

<a id="source-a4678ac1848f5b"></a> 原 cuLA/CuTe 文档按阶段拆状态更新与输出。追查 carry 经寄存器还是 GMEM、分隔 TMA 与 MMA 的屏障和最后回写的 dtype。 [fwd_o_pipeline.md，1](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/docs/fwd_o_pipeline.md#L1)

<a id="source-02362105a30aef"></a> libcu++ 在 device 的异常路径映到 terminate；不要依靠 host 式栈展开处理 kernel 内错误。 [exceptions.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/exceptions.rst#L4)

<a id="source-404224b33184d2"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [operator_properties.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/functional/operator_properties.rst#L4)

<a id="source-67acc82a379799"></a> 指针的数值、所属内存空间、是否可由某处理器访问和可重新绑定的类型分别核；只在该函数声明的范围使用。 [discard_memory.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/discard_memory.rst#L4)

<a id="source-f46fbba375e45d"></a> 指针的数值、所属内存空间、是否可由某处理器访问和可重新绑定的类型分别核；只在该函数声明的范围使用。 [get_device_address.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/get_device_address.rst#L4)

<a id="source-cb01d67e9ad9f2"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 [properties.rst，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory_resource/properties.rst#L1)

<a id="source-d821429edbba9e"></a> 返回算术值和可表示/溢出状态的 API 需要调用方显式处理状态；带符号与无符号参数须与目标结果类型配对。 [narrow.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/numeric/narrow.rst#L4)

<a id="source-22edf4721b1bba"></a> 返回算术值和可表示/溢出状态的 API 需要调用方显式处理状态；带符号与无符号参数须与目标结果类型配对。 [overflow_result.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/numeric/overflow_result.rst#L4)

<a id="source-61d20c154ffb03"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [pcg64.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/random/pcg64.rst#L4)

<a id="source-5c99e32cb985bf"></a> tensor map、cluster shared 地址和异步 store 是不同操作；按 descriptor 的 dtype、rank、地址空间与 completion 选择。 当时文档的版本标记为 `CUDA Toolkit 12.8@52`。 [make_tma_descriptor.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/tma/make_tma_descriptor.rst#L4)

<a id="source-ea8c4e8c8e52de"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 当时文档的版本标记为 `CUDA Toolkit 13.0@30`。 [vector_types.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/type_traits/vector_types.rst#L4)

<a id="source-3b74b0927c3336"></a> tensor map、cluster shared 地址和异步 store 是不同操作；按 descriptor 的 dtype、rank、地址空间与 completion 选择。 [device_tensormap_initialization.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/examples/device_tensormap_initialization.rst#L4)

<a id="source-21448cfea12acc"></a> warp collective 的结果依赖参与 lane mask；对参与者以外的源 lane 不可推断合法值。 [shfl_sync.rst，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/manual/shfl_sync.rst#L1)

<a id="source-81b744882ccf63"></a> tensor map、cluster shared 地址和异步 store 是不同操作；按 descriptor 的 dtype、rank、地址空间与 completion 选择。 [mapa.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/mapa.rst#L4)

<a id="source-06f1445c884757"></a> libcu++ 对启用 shared memory spilling 的编译 pragma 有定版封装；是否 spill、资源用量和速度需查最终 ptxas 与设备运行。 [enable_smem_spilling.rst，5](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/pragmas/enable_smem_spilling.rst#L5)

<a id="source-354dccd2a8cba9"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 当时文档的版本标记为 `CUDA 13.2@20`。 [buffer.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/buffer.rst#L4)

<a id="source-05ee70a99fd377"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 当时文档的版本标记为 `CUDA 13.1@20`。 [event.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/event.rst#L4)

<a id="source-c96fd68ab38707"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [building_and_testing.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/setup/building_and_testing.rst#L4)

<a id="source-c2393ad593b1fd"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [getting.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/setup/getting.rst#L4)

<a id="source-e808548a511e04"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 当时文档的版本标记为 `CUDA 10.2@23`。 [requirements.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/setup/requirements.rst#L4)

<a id="source-2b951f98d36893"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 当时文档的版本标记为 `CUDA 13.2@15`。 [algorithms_library.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/algorithms_library.rst#L4)

<a id="source-444790d0c0d845"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 当时文档的版本标记为 `CUDA 12.2@15`。 [concepts_library.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/concepts_library.rst#L4)

<a id="source-34c9b60e8a736d"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [array.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/container_library/array.rst#L4)

<a id="source-b46b8fddf8f5dc"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [inplace_vector.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/container_library/inplace_vector.rst#L4)

<a id="source-0e4a155c1136bc"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [mdspan.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/container_library/mdspan.rst#L4)

<a id="source-fa1b611605dd96"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [span.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/container_library/span.rst#L4)

<a id="source-07b056ae0f4800"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [execution_library.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/execution_library.rst#L4)

<a id="source-462952a8c60f87"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [bit.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/numerics_library/bit.rst#L4)

<a id="source-646e5c7126d3f1"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [complex.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/numerics_library/complex.rst#L4)

<a id="source-d416e3bd0a4fbe"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [linalg.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/numerics_library/linalg.rst#L4)

<a id="source-4cb4e9d86d8bc5"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [numbers.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/numerics_library/numbers.rst#L4)

<a id="source-15a3191d25833d"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [numeric.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/numerics_library/numeric.rst#L4)

<a id="source-8a5adf9fb096a1"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [random.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/numerics_library/random.rst#L4)

<a id="source-9b5c1ed1bdf116"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 当时文档的版本标记为 `CUDA 12.4@18 &#124; CUDA 12.5@21`。 [ranges_library.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/ranges_library.rst#L4)

<a id="source-4a8acaa7db6181"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 当时文档的版本标记为 `CUDA 10.2@17 &#124; CUDA 11.0@20`。 [synchronization_library.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/synchronization_library.rst#L4)

<a id="source-b7a654160a9ee9"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 当时文档的版本标记为 `CUDA 12.3@17`。 [time_library.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/time_library.rst#L4)

<a id="source-1ab6f5ed2bd3fd"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [bitset.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/bitset.rst#L4)

<a id="source-83b3793397904f"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [expected.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/expected.rst#L4)

<a id="source-667f0d04a68cc7"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [functional.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/functional.rst#L4)

<a id="source-1d3d5f15dd22a1"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [optional.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/optional.rst#L4)

<a id="source-f9ebae357850d9"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [tuple.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/tuple.rst#L4)

<a id="source-54182ad91272de"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [type_traits.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/type_traits.rst#L4)

<a id="source-049426b055808e"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [utility.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/utility.rst#L4)

<a id="source-175a28804bd8bc"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [variant.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/variant.rst#L4)

<a id="source-2b644632f69a22"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [version.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/version.rst#L4)

<a id="source-a91d7aaab6875d"></a> 原 cuLA/CuTe 文档按阶段拆状态更新与输出。追查 carry 经寄存器还是 GMEM、分隔 TMA 与 MMA 的屏障和最后回写的 dtype。 [lightning_attn_pipeline.md，1](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/docs/lightning_attn_pipeline.md#L1)

<a id="source-bdca2a9d5f2754"></a> NIXL 按 backend 注册内存与连接、提交传输并查询完成；与 Tensor Core 单卡 GEMM 的 launch 边界分开。 [nixl.md，17](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/docs/nixl.md#L17)

<a id="source-123b543f7ecd64"></a> 命名约定、兼容政策、课程或导航；已链接实现或版本说明才提供具体调用合同。 [resources.rst，2](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/python/resources.rst#L2)

<a id="source-9b593c7e6db4ac"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 当时文档的版本标记为 `Python 3.9@13`。 [setup.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/python/setup.rst#L4)

<a id="source-ca1da7de1e2f2f"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [predefined.rst，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/thrust/api_docs/function_objects/predefined.rst#L1)

<a id="source-4d2b5e8b2460c4"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [cmake_options.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/thrust/developer/cmake_options.rst#L4)

<a id="source-429f3c9cb17f1c"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [systems.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/thrust/developer/systems.rst#L4)

<a id="source-a409d4122f7b4c"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [README.md，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/README.md#L1)

<a id="source-cec7a173c47987"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [README.md，2](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/cudax/README.md#L2)

<a id="source-d0ad92999da4de"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，1](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/README.md#L1)

[返回按固定项目版本理解接口（1）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
