# nccl · 按真实参数检查库调用（2）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-edac576479e51"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::resetSignal`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1076)

<a id="api-290268aac8a77"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::signal`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L619)

<a id="api-4ef9f5d9eb097"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::wait`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L828)

<a id="api-0819cb4e45514"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::waitCounter`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L715)

<a id="api-120bf3f30a6c6"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::waitSignal`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L946)

<a id="api-fb5c52cc21a53"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::waitSignal`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L962)

<a id="api-6bb2f348c6623"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::waitSignalFollowShadow`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1023)

<a id="api-c92de72049a6b"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::waitSignalMeetShadow`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1004)

<a id="api-d64f59fbe87e3"></a> **`ncclGin_BackendMask`**（`ncclGinInboxA2ASession`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `ginBackendMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch.h#L67)

<a id="api-da8a3b1f4c972"></a> **`ncclGin_BackendMask`**（`ncclGinInboxA2ASession_internal`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `ginBackendMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__types.h#L100)

<a id="api-cf6ebc3750e96"></a> **`ncclGin_BackendMask`**（`ncclGinOutboxSession`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `ginBackendMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch.h#L39)

<a id="api-d54beb5e295e2"></a> **`ncclGin_BackendMask`**（`ncclGinOutboxSession_internal`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `ginBackendMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__types.h#L77)

<a id="api-325e170a47e71"></a> **`ncclProfiler`**（`::ncclProfilerCallback`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `*eHandle`, `ncclProfilerNetPluginUpdate`, `&args`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L747)

<a id="api-98fc25ea45af9"></a> **`ncclProfiler`**（`::ncclProfilerCallback`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `*eHandle`, `ncclProfilerNetPluginUpdate`, `&args`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L751)

<a id="api-ac046968f1e91"></a> **`ncclProfiler`**（`::ncclProfilerCallback`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `*eHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L743)

<a id="api-7ecaa224d1511"></a> **`ncclProfiler`**（`::ncclProfilerCallback`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `*eHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L752)

<a id="api-bb2dec26808d3"></a> **`ncclProfiler`**（`::ncclProfilerCallback`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->profilerContext`, `eHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L740)

<a id="api-529f97d1393fe"></a> **`ncclProfiler`**（`::ncclProfilerPluginFinalize`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `comm->profilerContext`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L238)

<a id="api-ac3fd08dc905c"></a> **`ncclProfiler`**（`::ncclProfilerPluginInit`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `&comm->profilerContext`, `comm->commHash`, `&ncclProfilerEventMask`, `comm->config.commName`, `comm->nNodes`, `comm->nRanks`, `comm->rank`, `ncclDebugLog`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L223)

<a id="api-7591245bbd864"></a> **`ncclProfiler`**（`::ncclProfilerRecordGroupApiEventState`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `groupApiEventHandle`, `eState`, `NULL`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L288)

<a id="api-a810fc936b3c4"></a> **`ncclProfiler`**（`::ncclProfilerRecordProxyCtrlEventState`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `eHandle`, `eState`, `&args`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L690)

<a id="api-d8562222eaa07"></a> **`ncclProfiler`**（`::ncclProfilerRecordProxyOpEventState`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->opEventHandle`, `eState`, `&a`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L664)

<a id="api-5e3ab0d1b7ebb"></a> **`ncclProfiler`**（`::ncclProfilerRecordProxyStepEventState`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->pHandles[step_%NCCL_STEPS].stepEventHandle`, `eState`, `&a`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L678)

<a id="api-ba3902229a6be"></a> **`ncclProfiler`**（`::ncclProfilerStartCeBatchEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `comm->profilerContext`, `ceBatchHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L867)

<a id="api-90f87b861e968"></a> **`ncclProfiler`**（`::ncclProfilerStartCeCollEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `comm->profilerContext`, `&args->ceCollProfHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L790)

<a id="api-ae5b2f5cdb20e"></a> **`ncclProfiler`**（`::ncclProfilerStartCeSyncEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `comm->profilerContext`, `ceSyncHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L824)

<a id="api-1cff1f1fd6e56"></a> **`ncclProfiler`**（`::ncclProfilerStartCollApiEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `info->comm->profilerContext`, `&ncclProfilerApiState.collApiEventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L332)

<a id="api-1a08f5b20a940"></a> **`ncclProfiler`**（`::ncclProfilerStartGroupApiEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `info->comm->profilerContext`, `&ncclProfilerApiState.groupApiEventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L259)

<a id="api-955a8f0729446"></a> **`ncclProfiler`**（`::ncclProfilerStartGroupEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `plan->comm->profilerContext`, `&plan->groupEventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L418)

<a id="api-bcf0ab90a9d69"></a> **`ncclProfiler`**（`::ncclProfilerStartKernelChEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->profilerContext`, `&sub->kernelEventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L640)

<a id="api-244206d24acca"></a> **`ncclProfiler`**（`::ncclProfilerStartKernelLaunchEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `plan->comm->profilerContext`, `&plan->kernelLaunchEventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L378)

<a id="api-69e574973e416"></a> **`ncclProfiler`**（`::ncclProfilerStartP2pApiEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `info->comm->profilerContext`, `&ncclProfilerApiState.p2pApiEventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L304)

<a id="api-c6cac32295f72"></a> **`ncclProfiler`**（`::ncclProfilerStartProxyCtrlEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `profilerContext`, `eHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L612)

<a id="api-9760371e015c5"></a> **`ncclProfiler`**（`::ncclProfilerStartProxyOpEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->profilerContext`, `&sub->opEventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L534)

<a id="api-224a04cea7b05"></a> **`ncclProfiler`**（`::ncclProfilerStartRecvProxyStepEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->profilerContext`, `&sub->pHandles[step_%NCCL_STEPS].stepEventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L582)

<a id="api-9a647568df169"></a> **`ncclProfiler`**（`::ncclProfilerStartSendProxyStepEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->profilerContext`, `&sub->pHandles[step_%NCCL_STEPS].stepEventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L563)

<a id="api-8f5e5fbda0725"></a> **`ncclProfiler`**（`::ncclProfilerStartTaskEvents`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `plan->comm->profilerContext`, `&ct->eventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L457)

<a id="api-8e8b70fd95a6b"></a> **`ncclProfiler`**（`::ncclProfilerStartTaskEvents`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `plan->comm->profilerContext`, `&pt->eventHandle`, `&eDescr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L487)

<a id="api-c061ccc643cb2"></a> **`ncclProfiler`**（`::ncclProfilerStopCeBatchEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `ceBatchHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L879)

<a id="api-02978b9f6bd21"></a> **`ncclProfiler`**（`::ncclProfilerStopCeCollEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `args->ceCollProfHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L802)

<a id="api-9cbabf05b515a"></a> **`ncclProfiler`**（`::ncclProfilerStopCeSyncEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `ceSyncHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L836)

<a id="api-4b398f276d6fc"></a> **`ncclProfiler`**（`::ncclProfilerStopCollApiEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `ncclProfilerApiState.collApiEventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L342)

<a id="api-d2238a6c97cec"></a> **`ncclProfiler`**（`::ncclProfilerStopGroupApiEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `groupApiEventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L270)

<a id="api-43ffed164b20d"></a> **`ncclProfiler`**（`::ncclProfilerStopGroupEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `plan->groupEventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L428)

<a id="api-62c37154f82af"></a> **`ncclProfiler`**（`::ncclProfilerStopKernelChEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->kernelEventHandle`, `ncclProfilerKernelChStop`, `&a`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L652)

<a id="api-c00d7c5929e09"></a> **`ncclProfiler`**（`::ncclProfilerStopKernelChEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->kernelEventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L653)

<a id="api-2b09f0aabb57f"></a> **`ncclProfiler`**（`::ncclProfilerStopKernelLaunchEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `plan->kernelLaunchEventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L386)

<a id="api-271454da2bbce"></a> **`ncclProfiler`**（`::ncclProfilerStopP2pApiEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `ncclProfilerApiState.p2pApiEventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L314)

<a id="api-ee72ef99ccae5"></a> **`ncclProfiler`**（`::ncclProfilerStopProxyCtrlEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `eHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L625)

<a id="api-7501fa08cfb18"></a> **`ncclProfiler`**（`::ncclProfilerStopProxyOpEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->opEventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L545)

<a id="api-0d066cfd8133e"></a> **`ncclProfiler`**（`::ncclProfilerStopProxyStepEvent`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `sub->pHandles[step_%NCCL_STEPS].stepEventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L596)

<a id="api-894cdf644eb57"></a> **`ncclProfiler`**（`::ncclProfilerStopTaskEvents`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `ct->eventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L501)

<a id="api-f753153079f7f"></a> **`ncclProfiler`**（`::ncclProfilerStopTaskEvents`）。传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时。实参 `pt->eventHandle`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L506)

<a id="api-9fa75834dc51d"></a> **`ncclTypeSize`**（`::inspectorPluginCollInfoInit`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `inspectorStringToDatatype(eDescr->coll.datatype)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/inspector_plugin.cc#L265)

<a id="api-ad2361319ed7f"></a> **`ncclTypeSize`**（`::inspectorPluginP2pInfoInit`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `inspectorStringToDatatype(eDescr->p2p.datatype)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/inspector_plugin.cc#L298)

<a id="api-6f8687bd963b2"></a> **`ncclTypeSize`**（`::inspectorShouldTrackColl`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `inspectorStringToDatatype(eDescr->coll.datatype)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/inspector_plugin.cc#L429)

<a id="api-da67f4cb8610a"></a> **`ncclTypeSize`**（`::inspectorShouldTrackP2p`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `inspectorStringToDatatype(eDescr->p2p.datatype)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/inspector_plugin.cc#L447)

<a id="api-4f6c0bf824449"></a> **`ncclTypeSize`**（`::ncclAllGather`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L90)

<a id="api-c14199fa20da7"></a> **`ncclTypeSize`**（`::ncclAllReduce`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L116)

<a id="api-bc23bbbbff791"></a> **`ncclTypeSize`**（`::ncclAlltoAll`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L103)

<a id="api-cb50fdbe8f722"></a> **`ncclTypeSize`**（`::ncclBroadcast`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L129)

<a id="api-b678b945a22a9"></a> **`ncclTypeSize`**（`::ncclGather`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L149)

<a id="api-ef57a617eba86"></a> **`ncclTypeSize`**（`::ncclMakeSymmetricTaskList`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `headTask->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/scheduler/symmetric_sched.cc#L122)

<a id="api-fa03aee242cda"></a> **`ncclTypeSize`**（`::ncclPutSignal`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L227)

<a id="api-129c9889d2c47"></a> **`ncclTypeSize`**（`::ncclRecv`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L214)

<a id="api-b09015c26bdd2"></a> **`ncclTypeSize`**（`::ncclReduce`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L162)

<a id="api-7db5882d3ead4"></a> **`ncclTypeSize`**（`::ncclReduceScatter`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L175)

<a id="api-4c6897102241b"></a> **`ncclTypeSize`**（`::ncclRegisterCollBuffers`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `info->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L137)

<a id="api-02c67bcec35fb"></a> **`ncclTypeSize`**（`::ncclRegisterCollBuffers`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `info->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L193)

<a id="api-9afd77b0545ec"></a> **`ncclTypeSize`**（`::ncclRegisterCollNvlsBuffers`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `info->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L57)

<a id="api-5af5e2de468a3"></a> **`ncclTypeSize`**（`::ncclRmaProxyPutDescFromTask`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `task->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L35)

<a id="api-3cd16ff06a4c2"></a> **`ncclTypeSize`**（`::ncclRmaProxyPutLaunch`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `task->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L224)

<a id="api-6b2f860361eac"></a> **`ncclTypeSize`**（`::ncclScatter`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L188)

<a id="api-05be3e8b66622"></a> **`ncclTypeSize`**（`::ncclSend`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L201)

<a id="api-214ca77c001d4"></a> **`ncclTypeSize`**（`::ncclSymmetricTaskScheduler`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `headTask->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/scheduler/symmetric_sched.cc#L229)

<a id="api-91c3050e18842"></a> **`ncclTypeSize`**（`::ncclSymmetricTaskScheduler`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `headTask->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/scheduler/symmetric_sched.cc#L339)

<a id="api-716b1ee8d9468"></a> **`ncclTypeSize`**（`::ncclSymmetricTaskScheduler`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `headTask->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/scheduler/symmetric_sched.cc#L346)

<a id="api-e2744b72edb51"></a> **`ncclTypeSize`**（`::registrationCheck`）。把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷。实参 `info->datatype`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/argcheck.cc#L68)

[返回nccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
