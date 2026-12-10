# PORTABLE · 算法实参和分发对象（6）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-746e144da3ad471"></a> 返回最小元素的迭代器。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_range.cu#L32)

<a id="operand-5b68cf6dad73504"></a> 返回最大元素的迭代器。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_range.cu#L33)

<a id="operand-565f029c534f04b"></a> 按元素比较给定的两个范围。实参 `vec_1.begin(), vec_1.end(), vec_2.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_seed.cu#L32)

<a id="operand-7306582bbbb015d"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `data.begin(), data.end(), component.begin(), complex_to_real_t()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L100)

<a id="operand-8c022e47a116819"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `data.begin(), data.end(), component.begin(), complex_to_imag_t()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L103)

<a id="operand-1f879b7a02991ea"></a> 计算与给定值相等的元素数。实参 `data.begin(), data.end(), false`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L111)

<a id="operand-cd4d6ea1702c289"></a> 计算与给定值相等的元素数。实参 `data.begin(), data.end(), true`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L112)

<a id="operand-9f623c134ef83fe"></a> 定位首个不小于目标值的元素。实参 `d_data, d_values, d_out, len(d_data), len(d_values)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/binary_search/lower_bound_basic.py#L17)

<a id="operand-a12d69a06b3375b"></a> 定位首个大于目标值的元素。实参 `d_data, d_values, d_out, len(d_data), len(d_values)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/binary_search/upper_bound_basic.py#L17)

<a id="operand-4a1ab80c6a66e34"></a> 做包含当前位置元素的前缀扫描。实参 `reverse_it, d_output, OpKind.PLUS, h_init, len(d_input)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/reverse_input_iterator.py#L31)

<a id="operand-86cf12ba63e98a6"></a> 做包含当前位置元素的前缀扫描。实参 `d_input, reverse_out_it, OpKind.PLUS, h_init, len(d_input)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/reverse_output_iterator.py#L31)

<a id="operand-2862cc439d76797"></a> 比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `result, expected`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/zip_iterator_elementwise.py#L43)

<a id="operand-8f470b5ae73dd68"></a> 做包含当前位置元素的前缀扫描。实参 `d_inp, d_cumsum, add_op, h_init, u.size`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/ema_example.py#L68)

<a id="operand-60272a25cfbe754"></a> 输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_input, d_output, max_op, h_init, d_input.size`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/exclusive_scan_max.py#L28)

<a id="operand-694cbc3e98fb8a4"></a> 做包含当前位置元素的前缀扫描。实参 `d_input, d_output, add_op, h_init, d_input.size`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/inclusive_scan_custom.py#L28)

<a id="operand-afecc4dc6297147"></a> 做包含当前位置元素的前缀扫描。实参 `logpdf, logcdf, logaddexp, h_init, logpdf.size`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/logcdf_example.py#L54)

<a id="operand-564b8b8fd09d6e2"></a> 做包含当前位置元素的前缀扫描。实参 `logcdf, logcdf2, maximum, h_init, logpdf.size`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/logcdf_example.py#L57)

<a id="operand-9e285ab38d36ded"></a> 做包含当前位置元素的前缀扫描。实参 `zip_it, d_output, schwartz_sum, h_init, data.size`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/segmented_sum.py#L57)

<a id="operand-45cc3502cec9bcd"></a> 用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `d_in_keys, d_tmp_keys`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/segmented_sort_buffer.py#L29)

<a id="operand-1edfefb15a497c8"></a> 用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `d_in_vals, d_tmp_vals`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/segmented_sort_buffer.py#L30)

<a id="operand-9ff09c284b5415c"></a> 比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `result['x'], h_in1['x'] + h_in2['x'], rtol=1e-05`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/struct_transform.py#L54)

<a id="operand-f4792ff440178a5"></a> 比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `result['y'], h_in1['y'] + h_in2['y'], rtol=1e-05`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/struct_transform.py#L55)

<a id="operand-319ef89bed6d014"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `BootstrapNetEnable, "OOB_NET_ENABLE", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L105)

<a id="operand-eda57c88cfb164e"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `StaggerRate, "UID_STAGGER_RATE", 7000`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L669)

<a id="operand-b1c1655e5daf50f"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `StaggerThreshold, "UID_STAGGER_THRESHOLD", 256`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L670)

<a id="operand-d8c95ae4f08cfc8"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `RasEnable, "RAS_ENABLE", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L672)

<a id="operand-d9780ed859a9b64"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `SetThreadName, "SET_THREAD_NAME", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/debug.cc#L454)

<a id="operand-564b10478dd0650"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `GinEnable, "GIN_ENABLE", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L19)

<a id="operand-a41451c3bbea638"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `GinNconnections, "GIN_NCONNECTIONS", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L116)

<a id="operand-f7692b8fe28fb1c"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `MinNrings, "MIN_NRINGS", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L323)

<a id="operand-9133b63f2661ab7"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `MaxNrings, "MAX_NRINGS", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L324)

<a id="operand-67e73c0d154adac"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `MinNchannels, "MIN_NCHANNELS", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L326)

<a id="operand-b0a2fc483309076"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `MaxNchannels, "MAX_NCHANNELS", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L327)

<a id="operand-578bd572470564f"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `UnpackDoubleNChannels, "UNPACK_DOUBLE_NCHANNELS", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L373)

<a id="operand-c2200e087e75c20"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `NvbDisable, "NVB_DISABLE", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L35)

<a id="operand-25ac1f6df46f084"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IgnoreDisabledP2p, "IGNORE_DISABLED_P2P", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L265)

<a id="operand-ce46667d60aa315"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `NetGdrRead, "NET_GDR_READ", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L434)

<a id="operand-32f8e6b068ba7f8"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `NetGdrC2c, "NET_GDR_C2C", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L439)

<a id="operand-74a1b3cbf65693c"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `NetForceFlush, "NET_FORCE_FLUSH", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L539)

<a id="operand-588d108f3d36fc6"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `NetDisableIntra, "NET_DISABLE_INTRA", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L565)

<a id="operand-3abdcb07861e9e5"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `PxnDisable, "PXN_DISABLE", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L632)

<a id="operand-21c0cf8c46f7342"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `PxnC2c, "PXN_C2C", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L683)

<a id="operand-d5874609e98839d"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `P2pPerChannelNetBw, "P2P_PER_CHANNEL_NET_BW", /*GB/s*/14`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L875)

<a id="operand-f604f512bf7e8bf"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `MinP2pNChannels, "MIN_P2P_NCHANNELS", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L911)

<a id="operand-629d15ab42d6aef"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `MaxP2pNChannels, "MAX_P2P_NCHANNELS", MAXCHANNELS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L912)

<a id="operand-16dad9102e85a5d"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `TopoDumpFileRank, "TOPO_DUMP_FILE_RANK", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L815)

<a id="operand-a9f5992596a4418"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IgnoreCpuAffinity, "IGNORE_CPU_AFFINITY", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1862)

<a id="operand-7d3d4c8ddac7e70"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `Nthreads, "NTHREADS", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/tuning.cc#L14)

<a id="operand-65195eb5e3fe88e"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `Ll128Nthreads, "LL128_NTHREADS", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/tuning.cc#L15)

<a id="operand-26b7b7d7a5f5bba"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `PatEnable, "PAT_ENABLE", 2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/tuning.cc#L209)

<a id="operand-76af36e05066324"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `NetOverhead, "NET_OVERHEAD", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/tuning.cc#L220)

<a id="operand-99808e049591ac3"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `Ll128C2c, "LL128_C2C", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/tuning.cc#L229)

<a id="operand-78c973e1efafee8"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `SingleProcMemRegEnable, "SINGLE_PROC_MEM_REG_ENABLE", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L527)

<a id="operand-6bcbfd6637e1029"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/core.h#L242)

<a id="operand-e682b7dcf6076d5"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/gin.h#L264)

<a id="operand-3b595036fd7f61e"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/gin.h#L302)

<a id="operand-d9daddca237deaa"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L17)

<a id="operand-b68f15c09c5c1ca"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L28)

<a id="operand-6e11f6eedfb56a3"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L33)

<a id="operand-5a3a375c7ac041a"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L39)

<a id="operand-66eab0d2f29a2a6"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L44)

<a id="operand-04f4a971e1f2879"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L50)

<a id="operand-2031ced89d6b32b"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L55)

<a id="operand-7c5d4e7f049ab1e"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L61)

<a id="operand-2c12672302c0757"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L66)

<a id="operand-eb048399b619a8f"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L72)

<a id="operand-f4937383261c350"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L77)

<a id="operand-722bc422fb22472"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L83)

<a id="operand-ff9ba9ea0710f55"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L88)

<a id="operand-5c8d27648e105fd"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L48)

<a id="operand-427af7240a17fad"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L51)

<a id="operand-6ddbf545d55d6a2"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L60)

<a id="operand-7764007d555d356"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L85)

<a id="operand-04961839e161f41"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L89)

<a id="operand-bb156afef2c93d5"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L101)

<a id="operand-33483bbe9d7770b"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L123)

<a id="operand-5424102248060e4"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L127)

<a id="operand-cdfa49345f0c1ec"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L139)

<a id="operand-3047645e02c35c8"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L143)

<a id="operand-80ad6437361e2a1"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L155)

<a id="operand-9286135577402aa"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L159)

<a id="operand-c9f4acdb21a9242"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L163)

<a id="operand-dc987060ec061fe"></a> 表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/reduce_copy.h#L167)

<a id="operand-972dc11cdd4d1c1"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `bool`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/param/param.h#L65)

<a id="operand-3137f52e0997d67"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `NvtxDisable, "NVTX_DISABLE", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init_nvtx.cc#L20)

<a id="operand-01df4d9372ff48a"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IpcUseAbstractSocket, "IPC_USE_ABSTRACT_SOCKET", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/linux_ipcsocket.cc#L21)

<a id="operand-33a3f93ee5faabd"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `GinPluginRefCount, "GIN_PLUGIN_REF_COUNT", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/gin.cc#L25)

<a id="operand-64bf2d7da8e60b5"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `nixl_status_t`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gds_mt/gds_mt_backend.cpp#L103)

<a id="operand-aac04c80d2d41eb"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `uint32_t`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.h#L163)

<a id="operand-86ea5790b26dfe6"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `uint32_t`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.h#L164)

<a id="operand-8e0a562fa5c9dc5"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `uint32_t`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.h#L168)

<a id="operand-d96402db59e511c"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `size_t`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/libfabric/libfabric_backend.h#L132)

<a id="operand-e77cfe498a10dd8"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `size_t`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/libfabric/libfabric_backend.h#L133)

<a id="operand-462a3c4207a4415"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `bool`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/libfabric/libfabric_backend.h#L203)

<a id="operand-4cfaf7fbf357b8f"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `ProxyAppendBatchSize, "PROXY_APPEND_BATCH_SIZE", 16`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L788)

<a id="operand-ecf610bb4a9077a"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `CreateThreadContext, "CREATE_THREAD_CONTEXT", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L877)

<a id="operand-38941be0c766b6e"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `ProxyDumpSignal, "PROXY_DUMP_SIGNAL", -1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L914)

<a id="operand-7706038d77acae4"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `ProgressAppendOpFreq, "PROGRESS_APPENDOP_FREQ", 8`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L915)

<a id="operand-ee5b307b4f8fb6a"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `RasTimeoutFactor, "RAS_TIMEOUT_FACTOR", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/ras.cc#L79)

<a id="operand-01e3ca282e7ff8b"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `LocalRegister, "LOCAL_REGISTER", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L16)

<a id="operand-5d6fc43213268ad"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `uint64_t`。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/sampler_rng.cuh#L43)

<a id="operand-38a21d09e24ce71"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `uint64_t`。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/sampler_rng.cuh#L44)

<a id="operand-b03805e596b6f26"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `SymNoWinEnable, "SYM_NOWIN_ENABLE", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/scheduler/symmetric_sched.cc#L21)

<a id="operand-09d6d369ebd4324"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbSplitDataOnQps, "IB_SPLIT_DATA_ON_QPS", 0`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.cc#L22)

<a id="operand-5c38d55f5795e73"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbPrepostReceiveWorkRequests, "IB_PREPOST_RECEIVE_WORK_REQUESTS", -2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.cc#L23)

<a id="operand-8ab411d5a08be60"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbAsyncEvents, "IB_RETURN_ASYNC_EVENTS", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.cc#L24)

<a id="operand-01745710287c36e"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbGidIndex, "IB_GID_INDEX", -1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L12)

<a id="operand-13dd1eaca7e0cc9"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbRoutableFlidIbGidIndex, "IB_ROUTABLE_FLID_GID_INDEX", 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L13)

<a id="operand-ff4073c002905e3"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbRoceVersionNum, "IB_ROCE_VERSION_NUM", 2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L14)

<a id="operand-f2833b5acb9e8c2"></a> 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准。实参 `IbTimeout, "IB_TIMEOUT", 20`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L15)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
