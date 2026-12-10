# nccl · 按真实参数检查库调用（1）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-7544da0161001"></a> **`CUDACHECK`**（`::commDeregister`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaGetDevice(&saveDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L177)

<a id="api-2a206ea4ff0c0"></a> **`CUDACHECK`**（`::commDeregister`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaSetDevice(comm->cudaDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L178)

<a id="api-b8ace22d1171e"></a> **`CUDACHECK`**（`::commDeregister`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaSetDevice(saveDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L191)

<a id="api-fda5708b07037"></a> **`CUDACHECK`**（`::getBusId`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaDeviceGetPCIBusId(busIdStr, sizeof(busIdStr), cudaDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/utils.cc#L69)

<a id="api-e110bfb6e086b"></a> **`CUDACHECK`**（`::initialize`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaGetDeviceCount(&num_gpus)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/common/src/utils.cc#L169)

<a id="api-aac55e3248cef"></a> **`CUDACHECK`**（`::ncclCollPreconnectFunc`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaSetDevice(comm->cudaDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L214)

<a id="api-cdfb72fcc2432"></a> **`CUDACHECK`**（`::ncclGinIbGdrGpuSupport`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaGetDevice(&cudaDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L39)

<a id="api-b72fecab28a39"></a> **`CUDACHECK`**（`::ncclMnnvlCheck`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaGetDevice(&cudaDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mnnvl.cc#L22)

<a id="api-c7b2b5bdc89de"></a> **`CUDACHECK`**（`::ncclOsShmClose`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaHostUnregister(handle->shmPtr)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/linux.cc#L741)

<a id="api-3a8554043400c"></a> **`CUDACHECK`**（`::ncclP2PPreconnectFunc`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaSetDevice(comm->cudaDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L145)

<a id="api-8a25875f58a8d"></a> **`CUDACHECK`**（`::ncclPrepareTasksAndCollPreconnect`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaSetDevice(comm->cudaDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L562)

<a id="api-567d98afb5b91"></a> **`CUDACHECK`**（`::ncclPrepareTasksAndCollPreconnectFunc`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaSetDevice(comm->cudaDev)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L202)

<a id="api-3c218ad662c07"></a> **`CUDACHECK`**（`::ncclProxyStop`）。该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义。实参 `cudaIpcCloseMemHandle(sharedProxyState->sharedDevMems[i])`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L2005)

<a id="api-66c05c544d6dd"></a> **`NCCLCHECKGOTO`**（`::ncclIbAccept`）。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `wrap_ibv_reg_mr(&rCommDev->cmplsRecordsMr, rCommDev->base.pd, &rComm->cmplsRecords, sizeof(rComm->cmplsRecords), IBV_ACCESS_LOCAL_WRITE&#124;IBV_ACCESS_REMOTE_WRITE&#124;IBV_ACCESS_REMOTE_READ)`, `ret`, `fail`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1347)

<a id="api-0a4c577320b95"></a> **`NCCLCHECKGOTO`**（`::ncclIbAccept`）。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `wrap_ibv_reg_mr(&rCommDev->ctsFifoMr, rCommDev->base.pd, &rComm->remCtsFifo.elems, sizeof(rComm->remCtsFifo.elems), IBV_ACCESS_REMOTE_WRITE&#124;IBV_ACCESS_LOCAL_WRITE&#124;IBV_ACCESS_REMOTE_READ)`, `ret`, `fail`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1343)

<a id="api-2ccb5f5b8a9ff"></a> **`ncclGinCall`**（`::ncclGinFlush`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Flush`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L707)

<a id="api-ec933f253f77b"></a> **`ncclGinCall`**（`::ncclGinFlush`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Flush`；实参 `ctx`, `coop`, `ord`, `net->comm.abortFlag`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L707)

<a id="api-887ae19ade8e0"></a> **`ncclGinCall`**（`::ncclGinGet`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Get`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L930)

<a id="api-abcc08af5fd18"></a> **`ncclGinCall`**（`::ncclGinGet`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Get`；实参 `ctx`, `coop`, `teamRankToGinRank(net->comm, team, peer)`, `loadConst(&remoteWnd->ginWins[net->connectionId])`, `4096*size_t(loadConst(&remoteWnd->ginOffset4K)) + remoteOffset`, `loadConst(&localWnd->ginWins[net->connectionId])`, `4096*size_t(loadConst(&localWnd->ginOffset4K)) + localOffset`, `bytes`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L930)

<a id="api-07f09bd8fbd6a"></a> **`ncclGinCall`**（`::ncclGinPutValue_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L539)

<a id="api-dca50ba968e1b"></a> **`ncclGinCall`**（`::ncclGinPutValue_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L547)

<a id="api-c5d00e4809082"></a> **`ncclGinCall`**（`::ncclGinPutValue_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L555)

<a id="api-c3b090dc84c1d"></a> **`ncclGinCall`**（`::ncclGinPutValue_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L563)

<a id="api-c8a6f06472224"></a> **`ncclGinCall`**（`::ncclGinPutValue_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`；实参 `ctx`, `ncclCoopThread()`, `teamRankToGinRank(net->comm, team, peer)`, `loadConst(&dstWin->ginWins[net->connectionId])`, `4096*size_t(loadConst(&dstWin->ginOffset4K)) + dstOffset`, `(uint16_t)value`, `signal`, `signalOp`, `signalOpArg`, `isDescriptor`, `descriptor`, `requiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L547)

<a id="api-16b9cbda8accb"></a> **`ncclGinCall`**（`::ncclGinPutValue_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`；实参 `ctx`, `ncclCoopThread()`, `teamRankToGinRank(net->comm, team, peer)`, `loadConst(&dstWin->ginWins[net->connectionId])`, `4096*size_t(loadConst(&dstWin->ginOffset4K)) + dstOffset`, `(uint32_t)value`, `signal`, `signalOp`, `signalOpArg`, `isDescriptor`, `descriptor`, `requiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L555)

<a id="api-52123c1df4ce6"></a> **`ncclGinCall`**（`::ncclGinPutValue_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`；实参 `ctx`, `ncclCoopThread()`, `teamRankToGinRank(net->comm, team, peer)`, `loadConst(&dstWin->ginWins[net->connectionId])`, `4096*size_t(loadConst(&dstWin->ginOffset4K)) + dstOffset`, `(uint8_t)value`, `signal`, `signalOp`, `signalOpArg`, `isDescriptor`, `descriptor`, `requiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L539)

<a id="api-fa009f6b236cf"></a> **`ncclGinCall`**（`::ncclGinPutValue_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`；实参 `ctx`, `ncclCoopThread()`, `teamRankToGinRank(net->comm, team, peer)`, `loadConst(&dstWin->ginWins[net->connectionId])`, `4096*size_t(loadConst(&dstWin->ginOffset4K)) + dstOffset`, `value`, `signal`, `signalOp`, `signalOpArg`, `isDescriptor`, `descriptor`, `requiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L563)

<a id="api-f7859b4e322dd"></a> **`ncclGinCall`**（`::ncclGinPut_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L300)

<a id="api-2adf5691d41fa"></a> **`ncclGinCall`**（`::ncclGinPut_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`；实参 `ctx`, `ncclCoopThread()`, `teamRankToGinRank(net->comm, team, peer)`, `true`, `loadConst(&dstWin->ginWins[net->connectionId])`, `4096*size_t(loadConst(&dstWin->ginOffset4K)) + dstOffset`, `loadConst(&srcWin->ginWins[net->connectionId])`, `4096*size_t(loadConst(&srcWin->ginOffset4K)) + srcOffset`, `bytes`, `signal`, `signalOp`, `signalOpArg`, `isCounter`, `counterId`, `isDescriptor`, `descriptor`, `requiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L300)

<a id="api-34c254bbd7344"></a> **`ncclGinCall`**（`::ncclGinReadCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetCounterPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L769)

<a id="api-51eacb11b6bb7"></a> **`ncclGinCall`**（`::ncclGinReadCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetCounterPtr`；实参 `ctx`, `counter`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L769)

<a id="api-d3f0268558611"></a> **`ncclGinCall`**（`::ncclGinReadSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L818)

<a id="api-eba9111b9e70f"></a> **`ncclGinCall`**（`::ncclGinReadSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`；实参 `ctx`, `signal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L818)

<a id="api-754f6e4f01b33"></a> **`ncclGinCall`**（`::ncclGinResetCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetCounter`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1061)

<a id="api-6d38794b7f2f4"></a> **`ncclGinCall`**（`::ncclGinResetCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetCounter`；实参 `ctx`, `counter`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1061)

<a id="api-f1def9d4f28ec"></a> **`ncclGinCall`**（`::ncclGinResetSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetSignal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1093)

<a id="api-b8ddafbca0d56"></a> **`ncclGinCall`**（`::ncclGinResetSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetSignal`；实参 `ctx`, `signalDesc`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1093)

<a id="api-68d1e898febbb"></a> **`ncclGinCall`**（`::ncclGinSignal_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L662)

<a id="api-b4b111e0e0728"></a> **`ncclGinCall`**（`::ncclGinSignal_v2`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`；实参 `ctx`, `ncclCoopThread()`, `teamRankToGinRank(net->comm, team, peer)`, `false`, `nullptr`, `0`, `nullptr`, `0`, `0`, `signal`, `signalOp`, `signalOpArg`, `false`, `0`, `isDescriptor`, `descriptor`, `requiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L662)

<a id="api-1295fd331bc63"></a> **`ncclGinCall`**（`::ncclGinWaitCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetCounterPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L744)

<a id="api-13e68d27b3f36"></a> **`ncclGinCall`**（`::ncclGinWaitCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetCounterPtr`；实参 `ctx`, `counter`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L744)

<a id="api-aeffad1ad56f8"></a> **`ncclGinCall`**（`::ncclGinWaitSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L991)

<a id="api-3e0f38765825c"></a> **`ncclGinCall`**（`::ncclGinWaitSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`；实参 `ctx`, `signal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L991)

<a id="api-5a1b3cd249de7"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::flush`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Flush`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L696)

<a id="api-f2542b20ba899"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::flush`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Flush`；实参 `this->_makeCtx()`, `coop`, `ord`, `this->comm.abortFlag`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L696)

<a id="api-29d7ebe7fe73f"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::flushAsync`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_FlushAsync`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L845)

<a id="api-ee88fa03112c3"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::flushAsync`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_FlushAsync`；实参 `this->_makeCtx()`, `teamRankToGinRank(this->comm, team, peer)`, `outRequest`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L845)

<a id="api-02f8aeba2b901"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::get`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Get`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L865)

<a id="api-6630e31faf308"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::get`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Get`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L876)

<a id="api-17391aec5d71f"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::get`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Get`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L898)

<a id="api-a902c237640ca"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::get`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Get`；实参 `ctx`, `coop`, `teamRankToGinRank(this->comm, team, peer)`, `loadConst(&remoteWnd->ginMultiSegmentWins[remoteSeg].ginWins[this->connectionId])`, `remoteSegOffset`, `loadConst(&localWnd->ginMultiSegmentWins[localSeg].ginWins[this->connectionId])`, `localSegOffset`, `getSize`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L898)

<a id="api-3bb044d1c6f47"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::get`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Get`；实参 `ctx`, `coop`, `teamRankToGinRank(this->comm, team, peer)`, `loadConst(&remoteWnd->ginWins[this->connectionId])`, `4096*size_t(loadConst(&remoteWnd->ginOffset4K)) + remoteOffset`, `loadConst(&localWnd->ginWins[this->connectionId])`, `4096*size_t(loadConst(&localWnd->ginOffset4K)) + localOffset`, `bytes`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L865)

<a id="api-6bf1b2b7a007b"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::get`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Get`；实参 `ctx`, `coop`, `teamRankToGinRank(this->comm, team, peer)`, `loadConst(&remoteWnd->ginWins[this->connectionId])`, `4096*size_t(loadConst(&remoteWnd->ginOffset4K)) + remoteOffset`, `loadConst(&localWnd->ginWins[this->connectionId])`, `4096*size_t(loadConst(&localWnd->ginOffset4K)) + localOffset`, `bytes`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L876)

<a id="api-538cc80c0af51"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::put`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L361)

<a id="api-bf72dda796295"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::put`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L380)

<a id="api-8c1001fb0af3d"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::put`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L420)

<a id="api-0f71a271fcff1"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::put`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`；实参 `ctx`, `ncclCoopThread()`, `teamRankToGinRank(this->comm, team, peer)`, `true`, `loadConst(&dstWin->ginMultiSegmentWins[dstSeg].ginWins[this->connectionId])`, `dstSegOffset`, `loadConst(&srcWin->ginMultiSegmentWins[srcSeg].ginWins[this->connectionId])`, `srcSegOffset`, `putSize`, `isLastPut ? ncclGin_getSignalDescriptor(*this, remoteAction) : ncclGin_getSignalDescriptor(*this, ncclGin_None{})`, `ncclGin_getSignalOp(remoteAction)`, `ncclGin_getSignalOpArg(remoteAction)`, `isLastPut ? ncclGin_isCounter(localAction) : false`, `ncclGin_getCounterId(*this, localAction)`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `localRequiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L420)

<a id="api-754b908077f59"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::put`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`；实参 `ctx`, `ncclCoopThread()`, `teamRankToGinRank(this->comm, team, peer)`, `true`, `loadConst(&dstWin->ginWins[this->connectionId])`, `4096*size_t(loadConst(&dstWin->ginOffset4K)) + dstOffset`, `loadConst(&srcWin->ginWins[this->connectionId])`, `4096*size_t(loadConst(&srcWin->ginOffset4K)) + srcOffset`, `bytes`, `ncclGin_getSignalDescriptor(*this, remoteAction)`, `ncclGin_getSignalOp(remoteAction)`, `ncclGin_getSignalOpArg(remoteAction)`, `ncclGin_isCounter(localAction)`, `ncclGin_getCounterId(*this, localAction)`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `cuda::thread_scope_system`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L380)

<a id="api-59fec7c813a81"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::put`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`；实参 `ctx`, `ncclCoopThread()`, `teamRankToGinRank(this->comm, team, peer)`, `true`, `loadConst(&dstWin->ginWins[this->connectionId])`, `4096*size_t(loadConst(&dstWin->ginOffset4K)) + dstOffset`, `loadConst(&srcWin->ginWins[this->connectionId])`, `4096*size_t(loadConst(&srcWin->ginOffset4K)) + srcOffset`, `bytes`, `ncclGin_getSignalDescriptor(*this, remoteAction)`, `ncclGin_getSignalOp(remoteAction)`, `ncclGin_getSignalOpArg(remoteAction)`, `ncclGin_isCounter(localAction)`, `ncclGin_getCounterId(*this, localAction)`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `requiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L361)

<a id="api-13497378950f2"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::putValue`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L499)

<a id="api-4b9644d4d9526"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::putValue`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_PutValue`；实参 `this->_makeCtx()`, `ncclCoopThread()`, `teamRankToGinRank(this->comm, team, peer)`, `loadConst(&dstWin->ginWins[this->connectionId])`, `4096*size_t(loadConst(&dstWin->ginOffset4K)) + dstOffset`, `value`, `ncclGin_getSignalDescriptor(*this, remoteAction)`, `ncclGin_getSignalOp(remoteAction)`, `ncclGin_getSignalOpArg(remoteAction)`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `requiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L499)

<a id="api-e0c4c38a44922"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::readCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetCounterPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L757)

<a id="api-345a2874a6218"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::readCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetCounterPtr`；实参 `this->_makeCtx()`, `counter`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L757)

<a id="api-80fb5bd9fd487"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::readSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L799)

<a id="api-471dcd96fedb0"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::readSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`；实参 `this->_makeCtx()`, `signal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L799)

<a id="api-81cabc9fc00aa"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::resetCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetCounter`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1053)

<a id="api-924d210a4e826"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::resetCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetCounter`；实参 `this->_makeCtx()`, `counter`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1053)

<a id="api-9390cbffaab2c"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::resetSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetSignal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1071)

<a id="api-554b4958fb018"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::resetSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetSignal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1082)

<a id="api-5dda8e25860e3"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::resetSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetSignal`；实参 `this->_makeCtx()`, `signalDesc`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1071)

<a id="api-0f4bc17525bff"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::resetSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_ResetSignal`；实参 `this->_makeCtx()`, `signal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1082)

<a id="api-e24a20d60bbab"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::signal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L628)

<a id="api-c5c509e435299"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::signal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Put`；实参 `this->_makeCtx()`, `ncclCoopThread()`, `teamRankToGinRank(this->comm, team, peer)`, `false`, `nullptr`, `0`, `nullptr`, `0`, `0`, `ncclGin_getSignalDescriptor(*this, action)`, `ncclGin_getSignalOp(action)`, `ncclGin_getSignalOpArg(action)`, `false`, `0`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `requiredRelease`, `givenRelease`, `optFlags`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L628)

<a id="api-51eb160d234fe"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::wait`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Wait`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L832)

<a id="api-461100b2a25e6"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::wait`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_Wait`；实参 `this->_makeCtx()`, `request`, `ncclGin_isDescriptor(descriptor)`, `ncclGin_getDescriptor(descriptor)`, `ord`, `this->comm.abortFlag`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L832)

<a id="api-33a3fa0c5884e"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::waitCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetCounterPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L722)

<a id="api-a41ff183e6f36"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::waitCounter`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetCounterPtr`；实参 `this->_makeCtx()`, `counter`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L722)

<a id="api-53f602b2c7b65"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::waitSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L951)

<a id="api-5fc684c9a0d0e"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::waitSignal`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`；实参 `this->_makeCtx()`, `signal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L951)

<a id="api-713705633815e"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::waitSignalFollowShadow`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1030)

<a id="api-118e3463e10e8"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::waitSignalFollowShadow`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`；实参 `this->_makeCtx()`, `signal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1030)

<a id="api-75d36c5748b8b"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::waitSignalMeetShadow`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1009)

<a id="api-3f455a2a2b749"></a> **`ncclGinCall`**（`::ncclGin_BackendMask<beMask>::waitSignalMeetShadow`）。按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议。模板选择 `ncclGinApi_GetSignalPtr`；实参 `this->_makeCtx()`, `signal`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1009)

<a id="api-b4eed70388ff4"></a> **`ncclGin_BackendMask`**。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `(1u<<(int)backend)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/gin.h#L46)

<a id="api-e5ee73a3e191d"></a> **`ncclGin_BackendMask`**。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `(1u<<(int)backend)`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/gin_win_stub.h#L34)

<a id="api-00d6863d19595"></a> **`ncclGin_BackendMask`**。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `NCCL_GIN_BACKEND_MASK_ALL`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/gin.h#L48)

<a id="api-02c0fafdbb826"></a> **`ncclGin_BackendMask`**。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `NCCL_GIN_BACKEND_MASK_ALL`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/gin_win_stub.h#L36)

<a id="api-a9380751fc6ad"></a> **`ncclGin_BackendMask`**。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L102)

<a id="api-0306670b23190"></a> **`ncclGin_BackendMask`**。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `ginBackendMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__funcs.h#L18)

<a id="api-d01c3febf22d7"></a> **`ncclGin_BackendMask`**。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `ginBackendMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__funcs.h#L121)

<a id="api-12e8e7523b84c"></a> **`ncclGin_BackendMask`**（`::ncclGinCtx_M<beMask> ncclGin_BackendMask<beMask>::_makeCtx`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L129)

<a id="api-69128fe945ca2"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::flush`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L694)

<a id="api-9c381d09165bd"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::flushAsync`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L840)

<a id="api-4518b3cc3b562"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::get`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L853)

<a id="api-7ffc7a18cfc9b"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::getSignalShadowPtr`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L777)

<a id="api-44aa9c469b41f"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::increaseSignalShadow`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L791)

<a id="api-ecf6b7befb84f"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::put`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L345)

<a id="api-0b6313f262afb"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::put`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L459)

<a id="api-b57fb5491ec91"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::putValue`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L484)

<a id="api-f9665c575788b"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::putValue`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L599)

<a id="api-27c84354ccdd2"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::readCounter`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L756)

<a id="api-a1f248c0ab5fe"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::readSignal`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L798)

<a id="api-0eb3412c6336a"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::readSignal`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L805)

<a id="api-a282a89847691"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::resetCounter`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1052)

<a id="api-29a4e7f8187d3"></a> **`ncclGin_BackendMask`**（`::ncclGin_BackendMask<beMask>::resetSignal`）。把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响。模板选择 `beMask`。 [实际使用处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1067)

[返回nccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
