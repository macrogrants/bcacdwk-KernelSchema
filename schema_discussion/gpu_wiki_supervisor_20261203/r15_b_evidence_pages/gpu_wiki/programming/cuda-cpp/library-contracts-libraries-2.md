# 按固定项目版本理解接口（2）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-4831a9038b2a30"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，1](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/python/README.md#L1)

<a id="source-e14fd07bb0c788"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 当时文档的版本标记为 `Python 3.6@32`。 [README.md，1](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/python/remote_storage_example/README.md#L1)

<a id="source-6bd7d1509b9fbd"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [README.md，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/thrust_flexible_device_system/README.md#L1)

<a id="source-f660e797bc165b"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [README.md，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/nvidia/nvrtc/README.md#L1)

<a id="source-9c306c6ad34a30"></a> persistent worker 先处理当前 block id，再向 CLC 请求取消未发射 cluster；只有响应成功才消费取得的工作。 [blackwell_cluster_launch_control.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_cluster_launch_control.md#L1)

<a id="source-30cd6d19291346"></a> Windows 使用 Visual Studio/CMake 的编译步骤是宿主平台配置；不单独证明 device target。 当时文档的版本标记为 `CUTLASS 3.0@1 &#124; CUTLASS 3.2@5`。 [building_in_windows_with_visual_studio.md，3](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/build/building_in_windows_with_visual_studio.md#L3)

<a id="source-6d177f74a5f265"></a> clang 作为 host compiler 的构建配置与 nvcc device target 分开。 当时文档的版本标记为 `CUTLASS 3.2@5`。 [building_with_clang_as_host_compiler.md，3](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/build/building_with_clang_as_host_compiler.md#L3)

<a id="source-c292868e5b48c7"></a> 主、次 kernel 通过设备依赖信号和消费者等待配合；可提前调度并不允许提前读尚未发布的数据。 [dependent_kernel_launch.md，3](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/dependent_kernel_launch.md#L3)

<a id="source-5be3365cb6de12"></a> threadblock/warp/instruction 分层切 tile；K 循环的 staging 可与计算重叠，尾波、寄存器与 shared 影响有效吞吐。 当时文档的版本标记为 `CUTLASS 3.0@228`。 [efficient_gemm.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/efficient_gemm.md#L5)

<a id="source-14a7fbfb943199"></a> IDE 配置仅影响工程/导航；实际编译由工具链及架构选项决定。 [ide_setup.md，3](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/ide_setup.md#L3)

<a id="source-10a71c39de4221"></a> 宿主、设备与两端可调用的函数从修饰符区分。模板与架构门禁需在实际翻译单元验证。 当时文档的版本标记为 `CUTLASS 3.0@9`。 [programming_guidelines.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/programming_guidelines.md#L5)

<a id="source-f97cfcf2247271"></a> 在相同 target 上缩小触发 shape，按 CLC work id 或 pair/barrier 的各发起组记录进度；编译及 static trace 与实际 hang 分开。 [debugging.rst，4](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/cute_dsl_general/debugging.rst#L4)

<a id="source-de27972cb139c0"></a> 在相同 target 上缩小触发 shape，按 CLC work id 或 pair/barrier 的各发起组记录进度；编译及 static trace 与实际 hang 分开。 [debugging.rst，4](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/media/docs/pythonDSL/cute_dsl_general/debugging.rst#L4)

<a id="source-ed99a65aef670d"></a> 在相同 target 上缩小触发 shape，按 CLC work id 或 pair/barrier 的各发起组记录进度；编译及 static trace 与实际 hang 分开。 [debugging.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/debugging.rst#L4)

<a id="source-be15e6a3c96297"></a> 在相同 target 上缩小触发 shape，按 CLC work id 或 pair/barrier 的各发起组记录进度；编译及 static trace 与实际 hang 分开。 [debugging.rst，4](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/pythonDSL/cute_dsl_general/debugging.rst#L4)

<a id="source-3877d3b5a7f84f"></a> Python 元编程追踪构造 device IR；依赖动态值的控制流与编译期展开分别核，不能把 host 条件当设备分支。 [dsl_code_generation.rst，7](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/cute_dsl_general/dsl_code_generation.rst#L7)

<a id="source-ab66faa1879966"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [dsl_introduction.rst，8](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/media/docs/pythonDSL/cute_dsl_general/dsl_introduction.rst#L8)

<a id="source-7d64e501ee5520"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [dsl_introduction.rst，8](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/dsl_introduction.rst#L8)

<a id="source-db2ae0a10a39da"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [dsl_introduction.rst，8](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/cute_dsl_general/dsl_introduction.rst#L8)

<a id="source-3465a9e8ff6742"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [dsl_introduction.rst，8](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/media/docs/pythonDSL/cute_dsl_general/dsl_introduction.rst#L8)

<a id="source-41e7992d3c8240"></a> 按参数的静态/动态信息生成 JIT 签名；显式 compile、缓存选项或 AOT 导出各有 ABI，运行时传参要与导出函数匹配。 [dsl_jit_caching.rst，7](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/cute_dsl_general/dsl_jit_caching.rst#L7)

<a id="source-249affa5d412fd"></a> 按参数的静态/动态信息生成 JIT 签名；显式 compile、缓存选项或 AOT 导出各有 ABI，运行时传参要与导出函数匹配。 [dsl_jit_caching.rst，7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/dsl_jit_caching.rst#L7)

<a id="source-d2c3d825e4d1c0"></a> 按参数的静态/动态信息生成 JIT 签名；显式 compile、缓存选项或 AOT 导出各有 ABI，运行时传参要与导出函数匹配。 [dsl_jit_compilation_options.rst，7](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/pythonDSL/cute_dsl_general/dsl_jit_compilation_options.rst#L7)

<a id="source-75636d36ed9a78"></a> 按参数的静态/动态信息生成 JIT 签名；显式 compile、缓存选项或 AOT 导出各有 ABI，运行时传参要与导出函数匹配。 [dsl_jit_compilation_options.rst，7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/dsl_jit_compilation_options.rst#L7)

<a id="source-a3e450617523e4"></a> 按参数的静态/动态信息生成 JIT 签名；显式 compile、缓存选项或 AOT 导出各有 ABI，运行时传参要与导出函数匹配。 [dsl_jit_compilation_options.rst，7](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/cute_dsl_general/dsl_jit_compilation_options.rst#L7)

<a id="source-0830d8c28e4228"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [functionality.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/functionality.rst#L4)

<a id="source-ce32f26bf35107"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 当时文档的版本标记为 `Python 3.12@6 &#124; CUDA Toolkit 12.9@7`。 [functionality.rst，4](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/functionality.rst#L4)

<a id="source-c04dda200fe42a"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [overview.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/overview.rst#L4)

<a id="source-cbbe31205b15ca"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 当时文档的版本标记为 `Python 3.12@6 &#124; CUDA Toolkit 12.9@19`。 [quick_start.rst，4](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/quick_start.rst#L4)

<a id="source-e6c310409683a6"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 当时文档的版本标记为 `Python 3.10@9 &#124; CUDA Toolkit 12.9@14 &#124; CUDA Toolkit 13.1@14`。 [quick_start.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/quick_start.rst#L4)

<a id="source-2b272d9a656d6c"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 当时文档的版本标记为 `Python 3.12@6 &#124; CUDA Toolkit 12.9@27`。 [quick_start.rst，4](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/pythonDSL/quick_start.rst#L4)

<a id="source-030ee8bb34a2b0"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 当时文档的版本标记为 `Python 3.10@6 &#124; CUDA Toolkit 12.9@26 &#124; CUDA Toolkit 13.1@29`。 [quick_start.rst，4](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/media/docs/pythonDSL/quick_start.rst#L4)

<a id="source-2751e872c9f88e"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 当时文档的版本标记为 `Python 3.10@6 &#124; CUDA Toolkit 12.9@26 &#124; CUDA Toolkit 13.1@29`。 [quick_start.rst，4](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/media/docs/pythonDSL/quick_start.rst#L4)

<a id="source-88b55426a7c437"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 当时文档的版本标记为 `cuda12.0@97`。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/env/README.md#L1)

<a id="source-f04d04cd64bcb2"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/mixed/README.md#L1)

<a id="source-5eba2ed93a7ff6"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/README.md#L1)

<a id="source-0a82548951580a"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/tuner/README.md#L1)

<a id="source-2ca533a7bf6a0d"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/tuner/basic/README.md#L1)

<a id="source-875d44761ba8db"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/tuner/example/README.md#L1)

<a id="source-115fcec9057d5f"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/tuner/example/test/README.md#L1)

<a id="source-9578ada82b4c05"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，1](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/bindings/python/nixl-meta/README.md#L1)

<a id="source-43530ed4ce3efe"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，18](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/cuda_gds/README.md#L18)

<a id="source-5e1543f26875e9"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，18](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/README.md#L18)

<a id="source-ab3228e8e4a515"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，18](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/obj/s3_accel/dell/README.md#L18)

<a id="source-3900a271c73e17"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，1](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/uccl/README.md#L1)

<a id="source-5f1495ed5ed675"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，1](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/utils/file/README.md#L1)

<a id="source-206bc179195337"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，1](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gpunetio/README.md#L1)

[返回按固定项目版本理解接口（2）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
