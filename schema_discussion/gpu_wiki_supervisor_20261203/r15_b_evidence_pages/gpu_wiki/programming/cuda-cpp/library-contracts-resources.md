# 按固定项目版本理解接口

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-79b1a4131339c8"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 当时文档的版本标记为 `CUDA 12.4@83 &#124; CUDA 12.2@225`。 [macro.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/macro.rst#L4)

<a id="source-2e1eb16dee3db2"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/README.md#L8)

<a id="source-6fb4bdeb09303b"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [proclaim_return_type.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/functional/proclaim_return_type.rst#L4)

<a id="source-6f690d9b4383ae"></a> 指针的数值、所属内存空间、是否可由某处理器访问和可重新绑定的类型分别核；只在该函数声明的范围使用。 [is_pointer_accessible.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/is_pointer_accessible.rst#L4)

<a id="source-75a08f2bebb719"></a> 给指针或内存区附上访存属性；它是特定访问策略，读写同步和地址有效性仍由调用端保证。 [access_property.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory_access_properties/access_property.rst#L4)

<a id="source-fc6b8c06541637"></a> 给指针或内存区附上访存属性；它是特定访问策略，读写同步和地址有效性仍由调用端保证。 [annotated_ptr.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory_access_properties/annotated_ptr.rst#L4)

<a id="source-955dcc37d22d63"></a> 给指针或内存区附上访存属性；它是特定访问策略，读写同步和地址有效性仍由调用端保证。 [associate_access_property.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory_access_properties/associate_access_property.rst#L4)

<a id="source-efb8afb26fb44c"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 当时文档的版本标记为 `CUDA 12.9@19`。 [legacy_resources.rst，5](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/legacy_resources.rst#L5)

[返回按固定项目版本理解接口专题](launch-and-data-movement.md#resources) · [GPU Wiki 目录](../../README.md)
