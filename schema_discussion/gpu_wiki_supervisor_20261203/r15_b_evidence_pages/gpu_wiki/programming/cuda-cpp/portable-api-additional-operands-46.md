# PORTABLE · 算法实参和分发对象（46）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-cb7bb31ca770951"></a> `ncclProxySaveOp`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&nstepsRecv, log2Up(nranks)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L660)

<a id="operand-c7b0fa92b5b06d0"></a> `ncclProxySaveOp`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&nstepsSend, log2Up(nranks)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L693)

<a id="operand-d792a6c3cda6b55"></a> `ncclProxySaveOp`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&nstepsRecv, log2Up(nranks)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L694)

<a id="operand-b69ff964c29fc28"></a> `ncclProxyService(void* _args)`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&pollfds, maxProxyConnections + 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1668)

<a id="operand-e169fe6eeaec148"></a> `ncclProxyService(void* _args)`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&peers, maxProxyConnections`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1669)

<a id="operand-6f1500b0a51e908"></a> `ncclRegister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `CommCheck(comm, "ncclCommRegister", "comm")`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L29)

<a id="operand-1768d798d7d95f4"></a> `ncclRegister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `CudaPtrCheck(data, comm, "buff", "ncclCommRegister")`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L36)

<a id="operand-8514bcea5fc84f6"></a> `ncclRegister`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `cache->slots+slot, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L73)

<a id="operand-3069814e83c70f6"></a> `ncclRegisterCollBuffers`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&sendNetConns, comm->nChannels`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L295)

<a id="operand-98e15bd2057c8d7"></a> `ncclRegisterCollBuffers`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&sendNetHandles, comm->nChannels`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L296)

<a id="operand-758c4f4c6fbc9aa"></a> `ncclRegisterCollBuffers`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&recvNetConns, comm->nChannels`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L297)

<a id="operand-7b75ab45c38a7bf"></a> `ncclRegisterCollBuffers`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&recvNetHandles, comm->nChannels`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L298)

<a id="operand-c3f1be1c8889df5"></a> `ncclRegisterCollBuffers`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&srecvNetHandles, comm->nChannels`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L299)

<a id="operand-fb52cf8984e28d9"></a> `ncclRmaProxyPutLaunch`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&batchParams, opsPerTask * nRmaTasksProxy`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L178)

<a id="operand-2859026ae33147f"></a> `ncclRmaProxyPutLaunch`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&desc, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L200)

<a id="operand-ba11b6bf5a9eb64"></a> `ncclRmaProxyWaitLaunch`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&batchParams, task->npeers`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L284)

<a id="operand-b08c58b28fc8c7f"></a> `ncclRmaProxyWaitLaunch`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&batchParams, 3`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L300)

<a id="operand-26f470b6d8f8e8a"></a> `ncclRmaProxyWaitLaunch`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&desc, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L301)

<a id="operand-a0fdc9677b1b3bc"></a> `ncclSymPtr<T> operator+`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L140)

<a id="operand-e39ff38e0440040"></a> `ncclSymPtr<T> operator-`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L144)

<a id="operand-92964542f52b588"></a> `ncclSymPtr<T>::localPtr() const`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L95)

<a id="operand-57a31e582d3df58"></a> `ncclSymPtr<T>::lsaMultimemPtr(ncclDevComm const& comm) const`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L134)

<a id="operand-1e3e5b3438c2a2b"></a> `ncclSymPtr<T>::lsaPtr(int peer) const`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L106)

<a id="operand-c8ab46db4410ec6"></a> `ncclSymPtr<T>::multimemPtr(ncclMultimemHandle mmHandle) const`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L127)

<a id="operand-9be5ade41b3d7ff"></a> `ncclSymPtr<T>::operator ncclSymPtr<U>`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L23)

<a id="operand-da9f6812b8dfb92"></a> `ncclSymPtr<T>::operator ncclSymPtr<U>`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `U`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L23)

<a id="operand-1cb9c837f2d535e"></a> `ncclSymPtr<T>::peerPtr(int peer) const`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L113)

<a id="operand-e21c4b8d686581f"></a> `ncclSymPtr<T>::peerPtr(ncclTeam team, int peer) const`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L120)

<a id="operand-5b53e29030a0f76"></a> `ncclSymPtr<char> ncclGetResourceBuffer`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/core__funcs.h#L238)

<a id="operand-3a97b163dba223d"></a> `ncclSymPtr<char> ncclGetResourceBuffer`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/core__funcs.h#L239)

<a id="operand-5d0b7cc40c1efe4"></a> `ncclSymPtr<char> ncclGetResourceBuffer`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `comm.resourceWindow, size_t(h)*128`。 模板 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/core__funcs.h#L239)

<a id="operand-b7ac8d0966d2ba6"></a> `ncclSymPtr<char> ncclGinInboxA2ASession<Coop, ginBackendMask>::getBuf`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__funcs.h#L193)

<a id="operand-9fefd0e9c793e04"></a> `ncclSymPtr<char> ncclGinOutboxSession<Coop, ginBackendMask>::getBuf`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__funcs.h#L78)

<a id="operand-bedeaba5f595507"></a> `ncclSymPtr<char> ncclGinOutboxSession<Coop, ginBackendMask>::getBuf`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__funcs.h#L81)

<a id="operand-34cbac15c60a8e2"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(node, "count", &count)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L764)

<a id="operand-5c3869019cec04a"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(node, "bw", &bw)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L766)

<a id="operand-7717cd942e16e9e"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(node, "busid", &busId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L778)

<a id="operand-98bfefeb79d4373"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlCpu, "numaid", &numaId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L602)

<a id="operand-d899af121694ba7"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(xmlCpu, "affinity", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L608)

<a id="operand-4a35da742b90551"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(xmlCpu, "arch", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L613)

<a id="operand-c7579a8ba206c8b"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(xmlCpu, "vendor", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L616)

<a id="operand-2b5324e7a88122d"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlCpu, "familyid", &familyId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L620)

<a id="operand-9d7baba52c4eb4b"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlCpu, "modelid", &modelId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L621)

<a id="operand-089d271721dd649"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlCpu, "familyid", &familyId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L629)

<a id="operand-2a73e536aeb952c"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlCpu, "modelid", &modelId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L630)

<a id="operand-fa2b57ebf2846b7"></a> `ncclTopoAddGin`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlNet, "dev", &dev)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L430)

<a id="operand-6947a88049ca484"></a> `ncclTopoAddGpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlGpu, "rank", &gpu->gpu.rank)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L468)

<a id="operand-ead65167dd0fb76"></a> `ncclTopoAddGpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlGpu, "sm", &gpu->gpu.cudaCompCap)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L469)

<a id="operand-97f62041b3a7cb2"></a> `ncclTopoAddGpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlGpu, "dev", &gpu->gpu.dev)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L470)

<a id="operand-4d4325d251e7c60"></a> `ncclTopoAddGpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlGpu, "gdr", &gpu->gpu.gdrSupport)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L471)

<a id="operand-f7353dec25fa677"></a> `ncclTopoAddNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlNet, "dev", &dev)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L388)

<a id="operand-8014d003a936d86"></a> `ncclTopoAddNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(xmlNet, "guid", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L396)

<a id="operand-b09cdae28efa188"></a> `ncclTopoAddNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(parent, "busid", &busId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L417)

<a id="operand-3fb7e095dd125bb"></a> `ncclTopoAddNic`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrIndex(xmlNet, "dev", &index)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L453)

<a id="operand-2bd513aebac3d43"></a> `ncclTopoAddNic`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrIntDefault(xmlNet, "net", &net, 1)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L459)

<a id="operand-dfc89a383010b08"></a> `ncclTopoAddNic`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrIntDefault(xmlNet, "gin", &gin, 0)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L460)

<a id="operand-0d37cb6756197f3"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(node, "count", &count)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L676)

<a id="operand-822fd3e1204eceb"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(node, "tclass", &targetClass)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L678)

<a id="operand-136c4e13c48ff08"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(node, "target", &target)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L685)

<a id="operand-e75d97725e2e9e1"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(node, "busid", &busId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L711)

<a id="operand-618053d9f69feec"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(xmlPci, "class", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L502)

<a id="operand-27cdca94d9c3563"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(xmlPci, "busid", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L506)

<a id="operand-6dbd34d78bd165c"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrIndex(xmlGpu, "rank", &index)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L517)

<a id="operand-9244f519ed3e207"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlGpu, "sm", &gpudeviceNode->dev.cudaCompCap)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L529)

<a id="operand-2c5cca74fe97d5d"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlGpu, "dev", &gpudeviceNode->dev.dev)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L530)

<a id="operand-0e848d3aed2b1b5"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlGpu, "gdr", &gpudeviceNode->dev.gdrSupport)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L531)

<a id="operand-d486693379624ad"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetSub(xmlPci, "nic", &xmlNic)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L545)

<a id="operand-11beb6c0f845d58"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(xmlPci, "link_width", &width)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L572)

<a id="operand-8b156711d56cc25"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(xmlPci, "link_speed", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L573)

<a id="operand-9814d7759459dcf"></a> `ncclTopoAddPciLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(node, "target", &target)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L732)

<a id="operand-f6df1035fd40699"></a> `ncclTopoAddPciLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(node, "busid", &busId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L742)

<a id="operand-b460bf4bc60f6a8"></a> `ncclTopoAutoMerge`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&paths, nPhysDevs*nPhysDevs`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1198)

<a id="operand-e76467cd4c19d21"></a> `ncclTopoCheckGdr`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `ncclGetLevel(&ncclTopoUserGdrLevel, NULL, "NCCL_NET_GDR_LEVEL")`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L482)

<a id="operand-c61707d6bfb2e71"></a> `ncclTopoCheckPix`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(common, "busid", &tempBusId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L869)

<a id="operand-4b6d04eb6c72e5f"></a> `ncclTopoFindLinkWidthRec`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrInt(node, "link_width", &myLinkWidth)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1280)

<a id="operand-140f9ce8d74b266"></a> `ncclTopoFindLinkWidthRec`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(node, "busid", &busidAttr)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1283)

<a id="operand-262bdf89fba4b90"></a> `ncclTopoFindLinkWidthRec`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(node, "link_width", &linkAttr)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1284)

<a id="operand-1eaf23312422aab"></a> `ncclTopoFlattenBcmSwitches`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&subSwIds, pciSwitch->nlinks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L212)

<a id="operand-6f45d8a610faae4"></a> `ncclTopoForceMerge`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ncStr, strlen(str)+1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1138)

<a id="operand-5436180abc4f831"></a> `ncclTopoGetIntDevice`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(xmlPci, "vendor", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L479)

<a id="operand-b0f6bd93c39493c"></a> `ncclTopoGetIntDevice`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(xmlPci, "device", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L481)

<a id="operand-ec95fecb699cdc6"></a> `ncclTopoGetIntDevice`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(xmlPci, "subsystem_vendor", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L483)

<a id="operand-c80df979fc0fc55"></a> `ncclTopoGetIntDevice`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(xmlPci, "subsystem_device", &str)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L485)

<a id="operand-53bf9ed53739557"></a> `ncclTopoGetNvbGpus`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `ranks, ngpus`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L963)

<a id="operand-c017dc5d6057461"></a> `ncclTopoGetPath`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&parents, nNodes`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L942)

<a id="operand-9175e009f0cabd6"></a> `ncclTopoGetPath`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(temp, "busid", &tempBusId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L987)

<a id="operand-dd4ca9e83117985"></a> `ncclTopoGetPath`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(parents[i].top(), "busid", &busId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L992)

<a id="operand-1ef0df7e660da3a"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `ncclTopoGetXmlFromFile("/var/run/nvidia-topologyd/virtualTopology.xml", xml, 0), ret, fail`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1536)

<a id="operand-e1f08ea7ee3a514"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `xmlFindTag(xml, "cpu", &node), ret, fail`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1542)

<a id="operand-54ef2f0dcced02c"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `xmlSetAttrLong(node, "host_hash", getHostHash()), ret, fail`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1544)

<a id="operand-939cc34dae26d13"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `xmlFindNextTag(xml, "cpu", node, &node), ret, fail`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1545)

<a id="operand-397fd3b5b7acfae"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `xmlAddNode(xml, NULL, "system", &top), ret, fail`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1550)

<a id="operand-0f9d0d71cef43fe"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `xmlSetAttrInt(top, "version", NCCL_TOPO_XML_VERSION), ret, fail`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1551)

<a id="operand-ee344bc250ca311"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `xmlSetAttrInt(node, "keep", 1), ret, fail`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1561)

<a id="operand-ad16b782974a25c"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `xmlSetAttrInt(node, "rank", comm->rank), ret, fail`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1562)

<a id="operand-14aa6d841869be2"></a> `ncclTopoGetSystem`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `xmlInitAttrInt(node, "gdr", comm->peerInfo[comm->rank].gdrSupport), ret, fail`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1563)

<a id="operand-8043639f1b5dc66"></a> `ncclTopoGetSystem`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&localRanks, comm->nRanks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1629)

<a id="operand-06b0188ecac0152"></a> `ncclTopoGetSystem`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&mem, nLocalRanks * xmlMemSize(NCCL_TOPO_XML_MAX_NODES)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1638)

<a id="operand-74b509772174d19"></a> `ncclTopoGetSystemFromXml`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `topoSystem, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L787)

<a id="operand-979032e2543ba57"></a> `ncclTopoGetSystemFromXml`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlFindTag(xml, "system", &topNode)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L790)

<a id="operand-64962f483c337ed"></a> `ncclTopoGetVNicParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlFindTagKv(xml, "net", &physNetNode, "name", props[i].name)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1368)

<a id="operand-965fa927c6d432c"></a> `ncclTopoGetVNicParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(*parent, "class", &c)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1384)

<a id="operand-b379a92204dced6"></a> `ncclTopoMakePciParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttrStr(pci, "busid", &originalBusId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1078)

<a id="operand-459948a8776a776"></a> `ncclTopoMakePciParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlSetAttr(newBusId, "busid", busId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1084)

<a id="operand-dd911d113679b7c"></a> `ncclTopoMakePciParent`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(physNetNode, "name", &name)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1092)

<a id="operand-409065a6417ed8a"></a> `ncclTopoMakeUniqueBusId`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlFindTagKv(xml, "pci", &temp, "busid", busId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1052)

<a id="operand-56163b44d2cdf49"></a> `ncclTopoMakeUniqueBusId`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlAddNode(xml, parent, "pci", pciNode)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1054)

<a id="operand-460092f2f8ddfd7"></a> `ncclTopoMakeUniqueBusId`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlSetAttr(*pciNode, "busid", busId)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1055)

<a id="operand-17aa39c855d70f3"></a> `ncclTopoMakeVNics`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&physNetNodes, physicalDevs`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1406)

<a id="operand-751b282c312a8da"></a> `ncclTopoMakeVNics`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&placedDevs, physicalDevs`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1407)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
