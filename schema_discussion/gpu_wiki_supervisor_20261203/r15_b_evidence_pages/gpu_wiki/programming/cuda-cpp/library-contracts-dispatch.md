# 按固定项目版本理解接口

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-6bf2773af50abb"></a> CUB 各级算法的协作域由接口决定；warp、block 与全设备算法的参与线程、临时空间和调用位置不同。 [block_scope.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/block_scope.rst#L4)

<a id="source-da9a326f3485c0"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [test_overview.rst，24](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/test_overview.rst#L24)

<a id="source-6764783e8290db"></a> 按各 rank 同序提交集体通信并在设备 stream 确认完成。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/03_collectives/README.md#L8)

[返回按固定项目版本理解接口专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
