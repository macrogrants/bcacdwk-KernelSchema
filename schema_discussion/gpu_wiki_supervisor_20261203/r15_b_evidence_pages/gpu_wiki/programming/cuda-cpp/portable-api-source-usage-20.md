# PORTABLE · 库调用的实际操作数（20）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-5980ebdfb24893"></a> `ncclIbPortRecoveryHandleCompletionSender`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(completion.imm_data == NCCL_IB_RESILIENCY_PORT_RECOVERY_ACK_MSG_ID)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L618)

<a id="site-83a3982bc82550"></a> `ncclIbPortRecoveryHandleCompletionSender`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(completion.opcode == IBV_WC_SEND)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L625)

<a id="site-c7f16f9a9ebd15"></a> `ncclIbPortRecoveryPollCq`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryHandleCompletionSender(recoveryContext, completion, success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L659)

<a id="site-69be08557febe4"></a> `ncclIbPortRecoveryPollCq`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryHandleCompletionReceiver(recoveryContext, completion, success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L661)

<a id="site-be3c30239c8eb8"></a> `ncclIbPortRecoveryProgressAliveMessagesSender`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryPostAliveMessages(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L753)

<a id="site-f7dba23177a25f"></a> `ncclIbPortRecoveryProgressAliveMessagesSender`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryPollCq(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L763)

<a id="site-4d64d38fdca988"></a> `ncclIbPortRecoveryProgressAliveMessagesReceiver`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryPollCq(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L783)

<a id="site-dbb4ecfdc61632"></a> `ncclIbPortRecoveryProgressAliveMessagesReceiver`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryDrainCqAndPostReceiveWRs(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L794)

<a id="site-accf45637fb509"></a> `ncclIbPortRecoveryProgressAliveMessagesReceiver`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryQpsRestore(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L801)

<a id="site-12fc45af168ef2"></a> `ncclIbPortRecoveryProgressAliveMessagesReceiver`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryPostAck(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L807)

<a id="site-cf5d39c5e84689"></a> `ncclIbPortRecoveryProgressAliveMessagesReceiver`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryPollCq(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L831)

<a id="site-b2a34591592264"></a> `ncclIbPortRecoveryProgressAliveMessages`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryProgressAliveMessagesSender(recoveryContext, &progressResult))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L874)

<a id="site-d45ec79c63c344"></a> `ncclIbPortRecoveryProgressAliveMessages`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryProgressAliveMessagesReceiver(recoveryContext, &progressResult))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L876)

<a id="site-e2ef88925758be"></a> `ncclIbPortRecoveryProgressAckSender`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryPollCq(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L900)

<a id="site-1da18b7aa1c0df"></a> `ncclIbPortRecoveryProgressAckSender`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryQpsRestore(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L929)

<a id="site-be2bf41319a3a9"></a> `ncclIbPortRecoveryProgressAckSender`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryPostAck(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L935)

<a id="site-fd7771f45e8f37"></a> `ncclIbPortRecoveryProgressAckSender`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryPollCq(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L945)

<a id="site-f6dccce22825cb"></a> `ncclIbPortRecoveryProgressAckReceiver`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryPollCq(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L962)

<a id="site-ba0fd7065f8594"></a> `ncclIbPortRecoveryProgressAckReceiver`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryDrainCqAndPostReceiveWRs(recoveryContext, &success))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L983)

<a id="site-af2ae8c0ed9e96"></a> `ncclIbPortRecoveryProgressAck`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryProgressAckSender(recoveryContext, &progressResult))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1001)

<a id="site-4f38ae4876a598"></a> `ncclIbPortRecoveryProgressAck`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryProgressAckReceiver(recoveryContext, &progressResult))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1003)

<a id="site-52b2ba97c2c638"></a> `ncclIbPortRecoveryContextProgress`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(recoveryContext)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1026)

<a id="site-6f7783cedbedab"></a> `ncclIbPortRecoveryContextProgress`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(outDone)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1027)

<a id="site-e67bcd2400c198"></a> `ncclIbPortRecoveryContextProgress`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryProgressAliveMessages(recoveryContext))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1043)

<a id="site-25380b3494af9f"></a> `ncclIbPortRecoveryContextProgress`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryProgressAck(recoveryContext))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1047)

<a id="site-6ea3e9b927d148"></a> `ncclIbPortRecoveryAsyncThreadMain`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryContextProgress(recoveryContext, &isDone))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1154)

<a id="site-df6b03331771c1"></a> `ncclIbPortRecoveryAsyncThreadMain`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryContextDestroy(recoveryContext))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1157)

<a id="site-75de7f4325a103"></a> `ncclIbPortRecoveryAsyncThreadMain`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(recoveryCloseRequests.empty())`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1167)

<a id="site-076708f156b6e2"></a> `ncclIbPortRecoveryAsyncThreadMain`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(recoveryInbox.empty())`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1170)

<a id="site-ea7f4d2341bb4d"></a> `ncclIbPortRecoveryAsyncThreadMain`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(recoveryQueue.empty())`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1171)

<a id="site-887d2891a672b0"></a> `ncclIbPortRecoveryHandleFailure`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(resCtx != NULL)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1268)

<a id="site-969a9ce1e4aab7"></a> `ncclIbPortRecoveryHandleFailure`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(resCtx->recoveryEnabled)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1269)

<a id="site-02a352395a2b1f"></a> `ncclIbPortRecoveryHandleFailure`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(devState == ncclIbResiliencyDevStateRecoveryInProgress)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L1272)

<a id="site-618a05321041f1"></a> `RunCutlassMLAPagedAttention`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cutlass_mla.cu#L38)

<a id="site-61746f1a504bc9"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_by_key.cu#L37)

<a id="site-c7be5396e979a5"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_by_key.cu#L38)

<a id="site-e441a382d636ce"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_by_key.cu#L39)

<a id="site-ec96185a8e31ab"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_by_key.cu#L42)

<a id="site-aca0cc9c1a8622"></a> `TestOmpReduceIntervalsSimple`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/reduce_intervals.cu#L42)

<a id="site-3cff2e5c49d400"></a> `TestOmpReduceIntervalsSimple`。用测试框架比较两个值相等。本处实参 `(output[0], 10)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/reduce_intervals.cu#L56)

<a id="site-ee64c2cf0cfbb5"></a> `TestOmpReduceIntervalsSimple`。用测试框架比较两个值相等。本处实参 `(output[0], 6)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/reduce_intervals.cu#L64)

<a id="site-8ecc125418c7ef"></a> `TestOmpReduceIntervalsSimple`。用测试框架比较两个值相等。本处实参 `(output[1], 4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/reduce_intervals.cu#L65)

<a id="site-170b5f534e81ba"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/reduce_intervals.cu#L78)

<a id="site-5929d542fac296"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/reduce_intervals.cu#L79)

<a id="site-dc902dd396c5f9"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/reduce_intervals.cu#L83)

<a id="site-189c2431d875ff"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/reduce_intervals.cu#L84)

<a id="site-00ae58c8360e95"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/reduce_intervals.cu#L90)

<a id="site-43a2c6989e7e88"></a> `main`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(data.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_columns.cu#L26)

<a id="site-4efba4a56d8c43"></a> `main`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_columns.cu#L56)

<a id="site-578f17bb6bfa1e"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_reduce.cu#L36)

<a id="site-19c6144cd30070"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_reduce.cu#L37)

<a id="site-0cebcd5c392209"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<P>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_reduce.cu#L38)

<a id="site-bedd7a5de12b9e"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_reduce.cu#L43)

<a id="site-cf771217425d30"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_reduce.cu#L44)

<a id="site-73d8d612489954"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<P>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_reduce.cu#L45)

<a id="site-3cc7b61839b491"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_reduce.cu#L55)

<a id="site-cb0e4129dc36e9"></a> `launch`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本处实参 `()`。 [真实调用或声明](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/kernel_runtime.hpp#L141)

<a id="site-f7ec0a12d14f0a"></a> `gen_uniform_offsets`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/generators_uniform_offsets.cu#L34)

<a id="site-5981ff2da59348"></a> `gen_uniform_offsets`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。本处实参 `(&segment_offsets[total_elements])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/generators_uniform_offsets.cu#L34)

<a id="site-1e984ad1961094"></a> `gen_uniform_offsets`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/generators_uniform_offsets.cu#L38)

<a id="site-3a15b4bace8983"></a> `gen_uniform_offsets`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。本处实参 `(&*iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/generators_uniform_offsets.cu#L38)

<a id="site-2065191aeead32"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} == different_properties{with_equal_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/equality.fail.cpp#L44)

<a id="site-fe31f8a2453870"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} != different_properties{with_different_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/equality.fail.cpp#L45)

<a id="site-77b4977c5159db"></a> `reduce_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L64)

<a id="site-2a6059ed9f897b"></a> `reduce_by_key`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(values_first, head_flags.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L108)

<a id="site-db09316861e368"></a> `reduce_by_key`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(values_last, head_flags.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L109)

<a id="site-25b92df626a59f"></a> `reduce_by_key`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(scanned_values.begin(), scanned_tail_flags.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L110)

<a id="site-66cd7698771d75"></a> `reduce_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L133)

<a id="site-e57eee25b1b8e4"></a> `reduce_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L154)

<a id="site-27ca1f6ecec6fa"></a> `OutputIterator inclusive_scan_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L54)

<a id="site-0536c445842c6b"></a> `OutputIterator inclusive_scan_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L69)

<a id="site-9739aee28bfe57"></a> `OutputIterator inclusive_scan_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L86)

<a id="site-42a4474a86ddf9"></a> `OutputIterator inclusive_scan_by_key`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first2, flags.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L113)

<a id="site-37299ec120678b"></a> `OutputIterator inclusive_scan_by_key`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first2, flags.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L114)

<a id="site-bca21df03d40ad"></a> `OutputIterator inclusive_scan_by_key`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(result, flags.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L115)

<a id="site-556b6699fed515"></a> `OutputIterator exclusive_scan_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L124)

<a id="site-d7328407f7da50"></a> `OutputIterator exclusive_scan_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L136)

<a id="site-8da91873edf378"></a> `OutputIterator exclusive_scan_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L153)

<a id="site-dcd834fc9b0f2f"></a> `OutputIterator exclusive_scan_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L172)

<a id="site-19dabc52c2b8f3"></a> `OutputIterator exclusive_scan_by_key`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(temp.begin(), flags.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L208)

<a id="site-04c783a05fce2d"></a> `OutputIterator exclusive_scan_by_key`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(temp.begin(), flags.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L209)

<a id="site-6467e80adfafd1"></a> `OutputIterator exclusive_scan_by_key`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(result, flags.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L210)

<a id="site-dd3e181498132d"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/in_place.cu#L15)

<a id="site-d751baec51de43"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/in_place.cu#L30)

<a id="site-4485ea45418755"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value >= lower_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/integer_subbyte.h#L100)

<a id="site-e3dfe6ee8911b2"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value <= upper_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/integer_subbyte.h#L101)

<a id="site-47bd81bfbe8939"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/integer_subbyte.h#L105)

<a id="site-73206c5aa8e1ee"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value < static_cast<int>(upper_bound))`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/integer_subbyte.h#L106)

<a id="site-7d347ae2c73f35"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value >= lower_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/integer_subbyte.h#L119)

<a id="site-31c3bfd934d407"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value <= upper_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/integer_subbyte.h#L120)

<a id="site-5af4880687d4cc"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value < upper_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/integer_subbyte.h#L124)

<a id="site-f26aa9cc70ca56"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/align_up.runfail.cpp#L29)

<a id="site-545db196d34658"></a> `test_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref_first.allocate_sync(0, 0) == first.allocate_sync(0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/inheritance.pass.cpp#L124)

<a id="site-dcb12d16a51646"></a> `test_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref_second.allocate_sync(0, 0) == second.allocate_sync(0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/inheritance.pass.cpp#L125)

<a id="site-447028989c3b1f"></a> `test_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref_second.allocate_sync(0, 0) == first.allocate_sync(0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/inheritance.pass.cpp#L129)

<a id="site-e6fdfa6bd9a1dd"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L19)

<a id="site-2d3d70ce056e63"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L20)

<a id="site-31a4befc981d64"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L21)

<a id="site-631cdf895a09f1"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L26)

<a id="site-7f69065ecc9f24"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(key_types, value_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L56)

<a id="site-db3703f1649f22"></a> `main`。按初值和二元运算归约实际输入范围。本处实参 `(ptr, ptr, 0, cuda::std::plus<>{}, 0, env)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_reduce_env_fail.cu#L19)

<a id="site-48f511d142f95d"></a> `main`。创建 CUDA 流供后续提交。本处实参 `(&stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/cuda_stream_place.cu#L37)

<a id="site-b2d0a8accd942a"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(fabs(Y[i] - (Y0(i) + 2 * 10.0 * alpha * X0(i))) < 0.0001)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/cuda_stream_place.cu#L84)

<a id="site-36b39c028cfe50"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(fabs(X[i] - X0(i)) < 0.0001)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/cuda_stream_place.cu#L85)

<a id="site-41ff6853aebe69"></a> `main`。回收已创建的流句柄。本处实参 `(stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/cuda_stream_place.cu#L88)

<a id="site-3c19268d10437d"></a> `return_temporary_buffer`。用测试框架比较两个值相等。本处实参 `(p.get(), reinterpret_cast<RP>(4217))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L75)

<a id="site-62971c883ffa6d"></a> `return_temporary_buffer`。用测试框架比较两个值相等。本处实参 `(true, false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L98)

<a id="site-bcc1caa4206647"></a> `return_temporary_buffer`。用测试框架比较两个值相等。本处实参 `(p.get(), reinterpret_cast<RP>(1742))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L105)

<a id="site-ce93126a2f9d84"></a> `return_temporary_buffer`。用测试框架比较两个值相等。本处实参 `(n, 413)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L106)

<a id="site-ea7cd49ddbf598"></a> `TestSelectSystemDifferentTypes`。用测试框架比较两个值相等。本处实参 `(true, is_device_system_tag)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L131)

<a id="site-6bd5a0170ad080"></a> `TestSelectSystemDifferentTypes`。用测试框架比较两个值相等。本处实参 `(true, is_device_system_tag)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L135)

<a id="site-9badfe9f86a960"></a> `TestSelectSystemSameTypes`。用测试框架比较两个值相等。本处实参 `(true, is_host_system_tag)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L149)

<a id="site-037544da735b3e"></a> `TestSelectSystemSameTypes`。用测试框架比较两个值相等。本处实参 `(true, is_device_system_tag)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L153)

<a id="site-fb62a9ca89660a"></a> `TestSelectSystemSameTypes`。用测试框架比较两个值相等。本处实参 `(true, is_my_system)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L157)

<a id="site-facf549863d268"></a> `TestGetTemporaryBuffer`。用测试框架比较两个值相等。本处实参 `(ptr_and_sz.second, n)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L169)

<a id="site-ba281edadd3a8d"></a> `TestGetTemporaryBuffer`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L172)

<a id="site-390c905a585907"></a> `TestGetTemporaryBuffer`。用测试框架比较两个值相等。本处实参 `(true, thrust::all_of(ptr_and_sz.first, ptr_and_sz.first + n, thrust::placeholders::_1 == ref_val))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L176)

<a id="site-fa47aa92bb9b59"></a> `TestMalloc`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L191)

<a id="site-ed48d7117e02ba"></a> `TestMalloc`。用测试框架比较两个值相等。本处实参 `(true, thrust::all_of(ptr, ptr + n, thrust::placeholders::_1 == ref_val))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L195)

<a id="site-d8982aa929d3ad"></a> `TestMallocDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L215)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
