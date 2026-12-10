# hpc-ops · 按真实参数检查库调用

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-d889e32fcc581"></a> **`CUDACHECK`**（`::MulticastObjectManager::MulticastObjectManager`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaGetDeviceCount(&num_device_actual)`。 [实际使用处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/communicator/multicast_object_manager.cc#L103)

<a id="api-68d257745e096"></a> **`cuMemMap`**（`::ReserveAddrMapHandleAndSetAccess`）。把物理分配映射进预留虚拟地址范围，访问权限另由相应接口设置。实参 `ptr`, `aligned_bytes`, `0`, `handle`, `0`。 [实际使用处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/communicator/multicast_object_manager.cc#L48)

<a id="api-98c42db0f653f"></a> **`cuMemMap`**（`::ReserveAddrMapHandleAndSetAccessMulticast`）。把物理分配映射进预留虚拟地址范围，访问权限另由相应接口设置。实参 `ptr`, `aligned_bytes`, `0`, `handle`, `0`。 [实际使用处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/communicator/multicast_object_manager.cc#L76)

[返回hpc-ops 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
