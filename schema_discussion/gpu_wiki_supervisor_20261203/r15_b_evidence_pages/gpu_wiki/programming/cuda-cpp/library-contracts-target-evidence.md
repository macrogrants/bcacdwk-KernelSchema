# 按固定项目版本理解接口

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-848bd4da29aac2"></a> NIXL 按 backend 注册内存与连接、提交传输并查询完成；与 Tensor Core 单卡 GEMM 的 launch 边界分开。 [BackendGuide.md，18](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/docs/BackendGuide.md#L18)

<a id="source-2f861cc35be883"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [tuning.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/tuning.rst#L4)

<a id="source-988b4e48e87f5a"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 当时文档的版本标记为 `CUDA 13.1@20`。 [device.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/device.rst#L4)

<a id="source-eaa9ef449983f7"></a> scheduler 为 threadblock 解析属于哪个 group 和该组局部 tile；visitor 的预计算/设备计算方案改变调度工作量。 [grouped_scheduler.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/grouped_scheduler.md#L5)

<a id="source-36ab2342c7427c"></a> NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。 [README.md，1](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/libfabric/README.md#L1)

[返回按固定项目版本理解接口专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)
