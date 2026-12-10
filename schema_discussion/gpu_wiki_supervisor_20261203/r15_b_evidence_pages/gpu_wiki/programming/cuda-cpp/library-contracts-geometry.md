# 按固定项目版本理解接口

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-4aa91d04e31d3a"></a> 在相同 target 上缩小触发 shape，按 CLC work id 或 pair/barrier 的各发起组记录进度；编译及 static trace 与实际 hang 分开。 [DEBUG_2CTA.md，1](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/DEBUG_2CTA.md#L1)

<a id="source-c41e5c0acf6aed"></a> CUB 各级算法的协作域由接口决定；warp、block 与全设备算法的参与线程、临时空间和调用位置不同。 [thread_level.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/thread_level.rst#L4)

<a id="source-41f1952b789aa3"></a> CUB 各级算法的协作域由接口决定；warp、block 与全设备算法的参与线程、临时空间和调用位置不同。 [warp_level.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/warp_level.rst#L4)

<a id="source-8d3965af932565"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [binary_semaphore.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/binary_semaphore.rst#L4)

<a id="source-bbfceae03ab792"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [counting_semaphore.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/counting_semaphore.rst#L4)

<a id="source-584380d9bf4689"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [latch.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/latch.rst#L4)

<a id="source-9cf4e054ff64b9"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [thread_groups.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/thread_groups.rst#L4)

<a id="source-831c8affbe3333"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 [cudart_interactions.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/cudart_interactions.rst#L4)

<a id="source-98e75b13c77df6"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 当时文档的版本标记为 `CUDA 13.2@18`。 [hierarchy.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/hierarchy.rst#L4)

<a id="source-9d039b8d9f34e5"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 当时文档的版本标记为 `CUDA 13.2@20`。 [launch.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/launch.rst#L4)

<a id="source-86a70bd05396e6"></a> 新旧 GEMM 适配器与布局/调用接口有代际边界；迁移时选现版本 device/kernel API。 当时文档的版本标记为 `CUTLASS 3.0@1`。 [cutlass_3x_backwards_compatibility.md，3](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L3)

<a id="source-3c7b635534e598"></a> 命名约定、兼容政策、课程或导航；已链接实现或版本说明才提供具体调用合同。 [deprecation.rst，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/deprecation.rst#L4)

[返回按固定项目版本理解接口专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)
