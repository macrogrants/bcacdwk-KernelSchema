# E50020　CCCL 类型、资源与设备编译

判断 CCCL 接口可否调用，要分开 host 可见的声明、设备编译目标、模板是否满足约束和运行时资源。host 侧 type trait 为 true 只说明该实例的类型关系。host/device 可调用、所需 scope、地址可访问以及 allocator 的生命周期仍由具体特化决定。

适用条件为 CUDA C++，固定 CCCL 修订和编译目标，negative test 与可运行调用分列。

<a id="contract"></a>

## 输入和验证

cuda::std 的窄化、CV/ref、iterator traits 与执行位置相互独立。用相同参数在指定 device pass 实例化实际调用，记录第一个失败的 requires/static_assert；负例在预期层拒绝可以验证门槛，不能给出运行时吞吐。

<a id="fixed-dependent_false"></a>

## 何时才能触发依赖类型的断言

旧名被截到 dependent_。完整的 inline constexpr bool dependent_false 是 dependent_bool_value<false, Args...>。在以模板参数为条件的 static_assert 中，拒绝点是所选实例的实例化。

<a id="fixed-peer-pool"></a>

## 设备对等访问与池访问分哪两步

以 cudaDeviceCanAccessPeer(&can_access_peer,d,peer_d) 探测这个方向。若非零，调用 cudaDeviceEnablePeerAccess(peer_d,0)，测试接受 cudaSuccess 与 cudaErrorPeerAccessAlreadyEnabled；对远端内存池另以设备位置和读写权限设置访问描述。

<a id="fixed-pdl-sync"></a>

## CCCL 在何处等待前驱数据

该版本用 CCCL_DISABLE_PDL 控制展开；允许时，NV_PROVIDES_SM_90 分支将等待宏展开为 cudaGridDependencySynchronize()。依赖前驱写入的全局读应在等待后。禁用时宏为空。

<a id="fixed-pointer-attrs"></a>

## 为什么同一测试的两个 devicePointer 断言不一样

宿主测试先对 addressof(object) 查询属性并要求 cudaSuccess，只有非空 devicePointer 才比较它与 host_address。随后对 get_device_address(object) 的结果再查询，要求成功并无条件比较 devicePointer 与 device_address。测试受 !TEST_COMPILER(NVRTC) 控制。

<a id="fixed-packed-stride"></a>

## 生成器为 A/B/C/D 使用哪三个 extent

Python 里的 C++ 模板生成 make_cute_packed_stride(StrideX{}, shape)。A 用 (M,K,L)，B 用 (N,K,L)，C 和 D 都用 (M,N,L)；L 是批轴。生成字符串后还需选模板、编译和调用。

<a id="fixed-narrow-reorder"></a>

## 混合输入生成器怎样定义窄矩阵布局

被生成的 C++ 对 LayoutAtomQuant 与由 Shape<int,int,int> 和 StrideNarrow 构成的 layout 取 tile_to_shape 的 decltype，将结果用作 LayoutNarrowReordered。这里构造类型，执行重排需另查消费者。

## 相关条目

[Thrust 迭代器与 policy 重载](E50019-thrust-iterator-and-policy-overloads.md) · [原子顺序、作用域和返回值](E50014-atomic-order-and-memory-scope.md)
