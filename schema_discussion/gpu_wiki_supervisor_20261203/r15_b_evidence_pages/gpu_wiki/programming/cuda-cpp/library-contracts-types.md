# 按固定项目版本理解接口

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-2bd848688d16ec"></a> NCCL 成对 send/recv 的 peer 和 buffer 必须在各 rank 匹配。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/02_point_to_point/01_ring_pattern/README.md#L8)

<a id="source-bd99829d777b4f"></a> 按各 rank 同序提交集体通信并在设备 stream 确认完成。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/03_collectives/01_allreduce/README.md#L8)

<a id="source-461ab0d6b56eef"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/04_user_buffer_registration/01_allreduce/README.md#L8)

<a id="source-3ad3c450aae92b"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/04_user_buffer_registration/README.md#L8)

<a id="source-f38889edf47481"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/05_symmetric_memory/01_allreduce/README.md#L8)

<a id="source-e86f844d48265d"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/05_symmetric_memory/README.md#L8)

<a id="source-af988e68e6dbd5"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [is_floating_point.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/type_traits/is_floating_point.rst#L4)

<a id="source-fc5edbd45d320a"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 当时文档的版本标记为 `CUDA Toolkit 13.0@47`。 [vector_tuple_protocol.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/vector_tuple_protocol.rst#L4)

<a id="source-860e574f466e95"></a> 支持表的 SM100、SM120 等章节各有自己的 dtype、layout、MMA 与 schedule 条件；保留该版本的明确行。 当时文档的版本标记为 `CUTLASS 3.0@334`。 [blackwell_functionality.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L1)

<a id="source-dedf05e26af5cc"></a> 区分 C++ 数值类型、packed sub-byte reference、array 与位宽；指针加一的对象粒度由具体表示决定。 [fundamental_types.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/fundamental_types.md#L5)

<a id="source-5ed9bc09b528be"></a> 2.x device GEMM 由至少 A/B/C 的元素布局、threadblock/warp/instruction tile、epilogue 与设备架构参数选择。 [gemm_api.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api.md#L5)

<a id="source-025658f43cde20"></a> 候选配置先按可编译性、显存/共享内存和问题形状筛选，再独立校验与实测；保存 shape 与环境以复用调优结果。 [autotuning_gemm.rst，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/autotuning_gemm.rst#L1)

<a id="source-425eee5b844669"></a> 该段是将已编译的 CuTe DSL kernel 经 TVM FFI ABI 导出和调用；独立的 TVM 计算语言不并入五栈。 [compile_with_tvm_ffi.rst，5](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/pythonDSL/cute_dsl_general/compile_with_tvm_ffi.rst#L5)

<a id="source-e6ab82a3cf7e74"></a> 该段是将已编译的 CuTe DSL kernel 经 TVM FFI ABI 导出和调用；独立的 TVM 计算语言不并入五栈。 [compile_with_tvm_ffi.rst，5](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/compile_with_tvm_ffi.rst#L5)

<a id="source-f0d5e9068a8874"></a> Python 元编程追踪构造 device IR；依赖动态值的控制流与编译期展开分别核，不能把 host 条件当设备分支。 [dsl_code_generation.rst，7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/dsl_code_generation.rst#L7)

<a id="source-79fa7625032674"></a> Python 元编程追踪构造 device IR；依赖动态值的控制流与编译期展开分别核，不能把 host 条件当设备分支。 [dsl_code_generation.rst，7](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/media/docs/pythonDSL/cute_dsl_general/dsl_code_generation.rst#L7)

<a id="source-0c1fd0fcc7182a"></a> 结构参数的成员需能 lowering 为支持的 DSL 类型；受约束整数可携带 divisibility，普通 Python 对象有不同的 tracing 规则。 [types.rst，5](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/cute_dsl_general/types.rst#L5)

<a id="source-ac64c21356e842"></a> 文中 SM100 的 tcgen05 与 SM90a 的 128-thread WGMMA 使用不同的 D 存储、协作组和完成协议；沿该篇的架构与 atom 查。 [tcgen05_programming.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/mma_docs/tcgen05_programming.rst#L4)

<a id="source-b01e8042cf5947"></a> 文中 SM100 的 tcgen05 与 SM90a 的 128-thread WGMMA 使用不同的 D 存储、协作组和完成协议；沿该篇的架构与 atom 查。 [wgmma_programming.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/mma_docs/wgmma_programming.rst#L4)

<a id="source-ed07ccbd8b04d5"></a> 配置 CUDA 与 CUTLASS include、build target 后执行指定示例或 profiler，按是否实际运行与通过 reference 核成功。 当时文档的版本标记为 `Python 3.6@13 &#124; CUTLASS 3.0@332`。 [quickstart.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L5)

<a id="source-f8f9df8b7fdbf1"></a> 原 cuLA/CuTe 文档按阶段拆状态更新与输出。追查 carry 经寄存器还是 GMEM、分隔 TMA 与 MMA 的屏障和最后回写的 dtype。 [GEMM.md，1](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/GEMM.md#L1)

<a id="source-9cfa3e91d53617"></a> 候选配置先按可编译性、显存/共享内存和问题形状筛选，再独立校验与实测；保存 shape 与环境以复用调优结果。 [guidance.md，39](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/ref/guidance.md#L39)

[返回按固定项目版本理解接口专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
