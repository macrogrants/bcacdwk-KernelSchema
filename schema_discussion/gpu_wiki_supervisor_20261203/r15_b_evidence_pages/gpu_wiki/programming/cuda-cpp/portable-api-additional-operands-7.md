# PORTABLE · 算法实参和分发对象（7）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-b7a2ac97d551f26"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbRetryCnt, "IB_RETRY_CNT", 7`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L16)

<a id="operand-18600e3ccf96aa1"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbPkey, "IB_PKEY", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L17)

<a id="operand-1f259edcdd9ad8b"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbUseInline, "IB_USE_INLINE", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L18)

<a id="operand-5e4d97b0621ab28"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbSl, "IB_SL", -1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L19)

<a id="operand-e38f76a550f5224"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbTc, "IB_TC", -1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L20)

<a id="operand-5333ac876e71ef6"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbFifoTc, "IB_FIFO_TC", -1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L21)

<a id="operand-20624f945b5b487"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbEceEnable, "IB_ECE_ENABLE", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L22)

<a id="operand-eb73ebf842dce9b"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbQpsPerConn, "IB_QPS_PER_CONNECTION", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L56)

<a id="operand-17076ea8c2d3876"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbWarnRailLocal, "IB_WARN_RAIL_LOCAL", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L903)

<a id="operand-de868b987cc8a81"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbGdrFlushDisable, "GDR_FLUSH_DISABLE", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1158)

<a id="operand-91ca43deccc8ce0"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `GinType, "GIN_TYPE", -1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L48)

<a id="operand-abd4ebf667e89a8"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbPciRelaxedOrdering, "IB_PCI_RELAXED_ORDERING", 2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L11)

<a id="operand-c5382b90c304bff"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbAdaptiveRouting, "IB_ADAPTIVE_ROUTING", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L12)

<a id="operand-3332464b174a4ee"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbDataDirect, "IB_DATA_DIRECT", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L13)

<a id="operand-4f5894b81963dc5"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbOooRq, "IB_OOO_RQ", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L16)

<a id="operand-ae3020c0563ace9"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbDisable, "IB_DISABLE", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L27)

<a id="operand-5336d49059ef556"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbMergeVfs, "IB_MERGE_VFS", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L28)

<a id="operand-1739681b0a860bb"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbMergeNics, "IB_MERGE_NICS", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L29)

<a id="operand-79f61ca7c276aa7"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbDevicePciOrder, "IB_DEVICE_PCI_ORDER", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L30)

<a id="operand-326c248d2ef7dbf"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbArThreshold, "IB_AR_THRESHOLD", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L13)

<a id="operand-2143b16186e65f8"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbReceiverSideMatchingScheme, "IB_RECEIVER_SIDE_MATCHING_SCHEME", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L17)

<a id="operand-cf175c9a2e4011f"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbResiliencyPortRecovery, "IB_RESILIENCY_PORT_RECOVERY", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L10)

<a id="operand-c778b0b11e3435b"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbResiliencyPortRecoveryStartDelay, "IB_RESILIENCY_PORT_RECOVERY_START_DELAY", 200`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L11)

<a id="operand-8ac6bef0bf4dbb5"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbResiliencyPortRecoveryAliveMsgBatchInterval, "IB_RESILIENCY_PORT_RECOVERY_ALIVE_MSG_BATCH_INTERVAL", 500`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L12)

<a id="operand-0b5d9c0baac32f1"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbResiliencyPortRecoveryAliveMsgBatchSize, "IB_RESILIENCY_PORT_RECOVERY_ALIVE_MSG_BATCH_SIZE", 5`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L13)

<a id="operand-71c9b90b57fbbac"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbResiliencyPortRecoveryAliveMsgSequenceSize, "IB_RESILIENCY_PORT_RECOVERY_ALIVE_MSG_SEQUENCE_SIZE", 5`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L14)

<a id="operand-fd3612982d9354b"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbResiliencyPortRecoveryAliveMsgTimeout, "IB_RESILIENCY_PORT_RECOVERY_ALIVE_MSG_TIMEOUT", 4000`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L15)

<a id="operand-72424c8b8094f97"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbResiliencyPortRecoveryAckTimeout, "IB_RESILIENCY_PORT_RECOVERY_ACK_TIMEOUT", 5000`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L16)

<a id="operand-424dd59c0f25618"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbResiliencyPortRecoveryAttemptsMax, "IB_RESILIENCY_PORT_RECOVERY_ATTEMPTS_MAX", 5`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L17)

<a id="operand-05367465b21c5f4"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L38)

<a id="operand-34a0e62b187d7bf"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `bool`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L41)

<a id="operand-408801dc51e42fa"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `size_t`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/utils/libfabric/libfabric_rail_manager.cpp#L41)

<a id="operand-3e89b10c2742b2f"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/utils/libfabric/libfabric_rail_manager.cpp#L90)

<a id="operand-19ce188d840f4fe"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `Element`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L236)

<a id="operand-2d8c86fe01c8ad1"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `Element`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L237)

<a id="operand-9fa3f3c0bb83e3e"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `Element`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L236)

<a id="operand-338d0c7f39f4e41"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `Element`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L237)

<a id="operand-953a45cf1e86c66"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/basic.cu#L30)

<a id="operand-af11ae65c55dfa0"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/basic.cu#L30)

<a id="operand-82bcda9dda6316d"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/basic.cu#L33)

<a id="operand-bc882c81a902cbb"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/custom.cu#L49)

<a id="operand-3a750cdfd6a4ec3"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/custom.cu#L49)

<a id="operand-1de3c2a5ccb5889"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/custom.cu#L52)

<a id="operand-db6ac729293933c"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/in_place.cu#L30)

<a id="operand-791d44d5ef02d83"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/in_place.cu#L30)

<a id="operand-1b84b849924e283"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/in_place.cu#L33)

<a id="operand-bc9967833ca7347"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/if.cu#L39)

<a id="operand-307bb46adbae6eb"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/if.cu#L39)

<a id="operand-90b91b50a062947"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/if.cu#L42)

<a id="operand-ee360077bdb6356"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `integral_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/equal/basic.cu#L33)

<a id="operand-af88df120e1e167"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `benchmark, NVBENCH_TYPE_AXES(integral_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/equal/basic.cu#L33)

<a id="operand-b204efbf42f5204"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/equal/basic.cu#L36)

<a id="operand-a92c31c0129fdbb"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/fill/basic.cu#L27)

<a id="operand-5fd48eb2e75c2e9"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/fill/basic.cu#L27)

<a id="operand-a10a13d5e532a98"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/fill/basic.cu#L30)

<a id="operand-cbbff974e7875fd"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/find_if/basic.cu#L33)

<a id="operand-a97b0f7d73f9928"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `find_if, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/find_if/basic.cu#L33)

<a id="operand-2bb584079d2149b"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/find_if/basic.cu#L35)

<a id="operand-f6fbf331098d99c"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/for_each/basic.cu#L38)

<a id="operand-7ff16777ad724ce"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/for_each/basic.cu#L38)

<a id="operand-0190d38795bac61"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/for_each/basic.cu#L41)

<a id="operand-427328db74d9551"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/generate/basic.cu#L36)

<a id="operand-5f7178f93fdb7da"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/generate/basic.cu#L36)

<a id="operand-b5b6c82f3f217e2"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/generate/basic.cu#L39)

<a id="operand-9bf2fa54ff9d3a8"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `all_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/inner_product/basic.cu#L30)

<a id="operand-848b19b2e9adce9"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(all_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/inner_product/basic.cu#L30)

<a id="operand-bf70c5cb9b481cc"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/inner_product/basic.cu#L33)

<a id="operand-7ba562533f88209"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/merge/basic.cu#L41)

<a id="operand-e72b71afd2d6b2e"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/merge/basic.cu#L41)

<a id="operand-6d4f24a27243314"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/merge/basic.cu#L44)

<a id="operand-d215d5fcc341061"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/partition/basic.cu#L41)

<a id="operand-6fc3fc0f333e75f"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/partition/basic.cu#L41)

<a id="operand-b7c71b3bfd71f01"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/partition/basic.cu#L44)

<a id="operand-6e4b67700a53742"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/basic.cu#L27)

<a id="operand-a67d6f8bfdbed7f"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/basic.cu#L27)

<a id="operand-6d50e6f9192576b"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/basic.cu#L30)

<a id="operand-71f0fc285fe9f38"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L56)

<a id="operand-e5bf163ae54c02a"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L56)

<a id="operand-49d42be1d98d147"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L59)

<a id="operand-7cd080ef338589a"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/by_key.cu#L44)

<a id="operand-0584769af2547fe"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `scan, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/by_key.cu#L44)

<a id="operand-99b4dcbf8c71724"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/by_key.cu#L47)

<a id="operand-a39bf29d9be1070"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `all_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/max.cu#L29)

<a id="operand-2cbf72eb182f850"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(all_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/max.cu#L29)

<a id="operand-a1ba24f1b79eef5"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/max.cu#L32)

<a id="operand-9105ba602206e1a"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `all_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/sum.cu#L29)

<a id="operand-a6190f2ddfefeea"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(all_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/sum.cu#L29)

<a id="operand-46e8b2d01e269fd"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/sum.cu#L32)

<a id="operand-1a4c15dc486bc5d"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/by_key.cu#L44)

<a id="operand-8c50656d2a7231c"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `scan, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/by_key.cu#L44)

<a id="operand-b4606dbb49f41d8"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/by_key.cu#L47)

<a id="operand-4d4b5f8037e70a1"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `all_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/max.cu#L29)

<a id="operand-94f238dfa9e985a"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(all_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/max.cu#L29)

<a id="operand-91e6bcb506fcdc3"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/max.cu#L32)

<a id="operand-cc6d39bcd7315e6"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `all_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/sum.cu#L29)

<a id="operand-0cbdc5270505d1d"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(all_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/sum.cu#L29)

<a id="operand-06f672fe6d9ce73"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/sum.cu#L32)

<a id="operand-033a7150e3256d5"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/difference.cu#L27)

<a id="operand-0acd2d76f5e8773"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/difference.cu#L27)

<a id="operand-6aff5a3825343dd"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/difference.cu#L30)

<a id="operand-e8ce98d839f15b4"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/difference_by_key.cu#L39)

<a id="operand-ab5d19ba7a14e8d"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/difference_by_key.cu#L39)

<a id="operand-f2b375124a5afb4"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/difference_by_key.cu#L42)

<a id="operand-e00361296df24f8"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/intersection.cu#L27)

<a id="operand-9c254bc68ebee48"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/intersection.cu#L27)

<a id="operand-437df4ce7ab9999"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/intersection.cu#L30)

<a id="operand-698b12bb3e3f00e"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/intersection_by_key.cu#L39)

<a id="operand-a3a8cc168562918"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/intersection_by_key.cu#L39)

<a id="operand-a7a25355ae05bed"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/intersection_by_key.cu#L42)

<a id="operand-7d0ce56483083bc"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/symmetric_difference.cu#L27)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
