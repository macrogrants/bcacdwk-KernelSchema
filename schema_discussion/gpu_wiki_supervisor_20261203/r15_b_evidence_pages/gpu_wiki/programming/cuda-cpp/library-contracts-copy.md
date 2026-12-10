# 按固定项目版本理解接口

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-68178d4103f096"></a> 作者记录 compute-sanitizer 对 raw-address TMA 跨 warp 交接报告 shared race；核真实 full/empty barrier 链与控制组后才判断此报告。 [RACECHECK_TMA_HAZARD.md，1](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/RACECHECK_TMA_HAZARD.md#L1)

<a id="source-b8c279511dd268"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/README.md#L1)

<a id="source-0f4e4eabf88cb4"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，1](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/python/README.md#L1)

<a id="source-a28935cde9cddf"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 当时文档的版本标记为 `CUDA Toolkit 11.6@30`。 [README.md，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/0_Introduction/vectorAdd/README.md#L1)

<a id="source-1c7b6e8285bad0"></a> 该 helper 从已安装 CUTLASS DSL 取 epilogue tile shape；应保留包版本、具体输出 layout 与 tile 参数。 [compute_epilogue_tile_shape_analysis.md，1](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/docs/compute_epilogue_tile_shape_analysis.md#L1)

<a id="source-2158c478a885db"></a> view 或 DLPack 跨接口转换需保存 extents、stride、element type 与内存归属；restrict 和 shared 是各自的 accessor 合同。 [dlpack_to_mdspan.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/mdspan/dlpack_to_mdspan.rst#L4)

<a id="source-3c9ab6d1ab3a4e"></a> view 或 DLPack 跨接口转换需保存 extents、stride、element type 与内存归属；restrict 和 shared 是各自的 accessor 合同。 [host_device_accessor.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/mdspan/host_device_accessor.rst#L4)

<a id="source-10890b561e884a"></a> view 或 DLPack 跨接口转换需保存 extents、stride、element type 与内存归属；restrict 和 shared 是各自的 accessor 合同。 [mdspan_to_dlpack.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/mdspan/mdspan_to_dlpack.rst#L4)

<a id="source-d660b23ee8a3ce"></a> view 或 DLPack 跨接口转换需保存 extents、stride、element type 与内存归属；restrict 和 shared 是各自的 accessor 合同。 [restrict_accessor.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/mdspan/restrict_accessor.rst#L4)

<a id="source-276f5eaed7253b"></a> 给指针或内存区附上访存属性；它是特定访问策略，读写同步和地址有效性仍由调用端保证。 [apply_access_property.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory_access_properties/apply_access_property.rst#L4)

<a id="source-c519e7f30b48b3"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 当时文档的版本标记为 `CUDA 13.1@20`。 [algorithm.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/algorithm.rst#L4)

<a id="source-2315d1953fb0b0"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [cstring.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/c_library/cstring.rst#L4)

<a id="source-ab27e2c0dd5b78"></a> cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。 [memory.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/standard_api/utility_library/memory.rst#L4)

<a id="source-5bc98f325ecc56"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [limitations.rst，4](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/docs/limitations.rst#L4)

<a id="source-7cc05d68e6f669"></a> core headers、tools/util、examples 和测试各自负责库接口、参考设施与演示，不能从测试目录名推断已执行。 [code_organization.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/code_organization.md#L5)

<a id="source-05a53e9c6ddf64"></a> 3.x GEMM 把 collective mainloop 和 epilogue 交给 kernel 层，再由 device adapter 组织 Arguments/workspace。 当时文档的版本标记为 `CUTLASS 3.0@3`。 [gemm_api_3x.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api_3x.md#L5)

<a id="source-75896086c0848d"></a> implicit GEMM 的 activation/filter iterator 将 convolution 坐标映到 GEMM 的 M/N/K；实际 stride、padding、dilation 在 problem shape 中提供。 当时文档的版本标记为 `CUDA 10.2@688`。 [implicit_gemm_convolution.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/implicit_gemm_convolution.md#L5)

<a id="source-9ea52b63542c43"></a> layout object 将逻辑坐标映成 linear offset，stride 与元素存储方式共同决定访问。 当时文档的版本标记为 `CUTLASS 3.0@6`。 [layout.md，10](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/layout.md#L10)

<a id="source-4346e143ca019b"></a> 按参数的静态/动态信息生成 JIT 签名；显式 compile、缓存选项或 AOT 导出各有 ABI，运行时传参要与导出函数匹配。 [dsl_ahead_of_time_compilation.rst，5](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/dsl_ahead_of_time_compilation.rst#L5)

<a id="source-e10189376b3518"></a> Python 元编程追踪构造 device IR；依赖动态值的控制流与编译期展开分别核，不能把 host 条件当设备分支。 [dsl_control_flow.rst，8](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/dsl_control_flow.rst#L8)

<a id="source-01d6e12ba2bc43"></a> Python 元编程追踪构造 device IR；依赖动态值的控制流与编译期展开分别核，不能把 host 条件当设备分支。 [dsl_control_flow.rst，8](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/cute_dsl_general/dsl_control_flow.rst#L8)

<a id="source-a1f5e480e962ce"></a> DLPack 转换后的 tensor 带 layout 与对齐证明；动态形状/stride 约束决定同一编译体能否覆盖下一次调用。 [dsl_dynamic_layout.rst，7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/dsl_dynamic_layout.rst#L7)

<a id="source-32b5ad43b3dc25"></a> 按参数的静态/动态信息生成 JIT 签名；显式 compile、缓存选项或 AOT 导出各有 ABI，运行时传参要与导出函数匹配。 [dsl_jit_arg_generation.rst，6](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/cute_dsl_general/dsl_jit_arg_generation.rst#L6)

<a id="source-726af470a68d79"></a> 按参数的静态/动态信息生成 JIT 签名；显式 compile、缓存选项或 AOT 导出各有 ABI，运行时传参要与导出函数匹配。 [dsl_jit_arg_generation.rst，6](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/dsl_jit_arg_generation.rst#L6)

<a id="source-0f46951155ec54"></a> 结构参数的成员需能 lowering 为支持的 DSL 类型；受约束整数可携带 divisibility，普通 Python 对象有不同的 tracing 规则。 [dsl_struct_types.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/dsl_struct_types.rst#L4)

<a id="source-e105b344dbd93f"></a> DLPack 转换后的 tensor 带 layout 与对齐证明；动态形状/stride 约束决定同一编译体能否覆盖下一次调用。 [framework_integration.rst，5](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/media/docs/pythonDSL/cute_dsl_general/framework_integration.rst#L5)

<a id="source-c1a082fd3908e5"></a> DLPack 转换后的 tensor 带 layout 与对齐证明；动态形状/stride 约束决定同一编译体能否覆盖下一次调用。 [framework_integration.rst，5](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/framework_integration.rst#L5)

<a id="source-47baefad4271ba"></a> DLPack 转换后的 tensor 带 layout 与对齐证明；动态形状/stride 约束决定同一编译体能否覆盖下一次调用。 [framework_integration.rst，5](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/pythonDSL/cute_dsl_general/framework_integration.rst#L5)

<a id="source-aaa0c20e5260e3"></a> DLPack 转换后的 tensor 带 layout 与对齐证明；动态形状/stride 约束决定同一编译体能否覆盖下一次调用。 [framework_integration.rst，5](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/cute_dsl_general/framework_integration.rst#L5)

<a id="source-5a1626e19eae9d"></a> 命名约定、兼容政策、课程或导航；已链接实现或版本说明才提供具体调用合同。 [naming_conventions.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/naming_conventions.rst#L4)

<a id="source-50f8182eee1ac5"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 当时文档的版本标记为 `CUTLASS 4.0@11`。 [faqs.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/faqs.rst#L4)

<a id="source-1dc7856e42bb95"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [limitations.rst，4](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/pythonDSL/limitations.rst#L4)

<a id="source-41ac31c9c0dcc9"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [limitations.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/limitations.rst#L4)

<a id="source-f2dddef8083621"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [limitations.rst，4](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/pythonDSL/limitations.rst#L4)

<a id="source-fdff2000b0df91"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 [limitations.rst，4](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/media/docs/pythonDSL/limitations.rst#L4)

<a id="source-19e0dcc0f38e6a"></a> threadblock tile、warp-level operation、MMA instruction 与 epilogue 表示不同层次，陈述 MNK 时应注明所属层。 当时文档的版本标记为 `CUTLASS 3.0@8`。 [terminology.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/terminology.md#L5)

<a id="source-b23b20a538536c"></a> iterator 的访问宽度、坐标步进与 predication 决定如何读 tile，边界逐取数位置检查。 当时文档的版本标记为 `CUTLASS 3.0@7`。 [tile_iterator_concept.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/tile_iterator_concept.md#L5)

<a id="source-1a8d65732e00dc"></a> 参考计算、host/device tensor 与测试辅助功能由 tools/util 提供；可用作正确性 oracle 而非库 kernel 计时。 当时文档的版本标记为 `CUTLASS 3.0@6`。 [utilities.md，12](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/utilities.md#L12)

[返回按固定项目版本理解接口专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)
