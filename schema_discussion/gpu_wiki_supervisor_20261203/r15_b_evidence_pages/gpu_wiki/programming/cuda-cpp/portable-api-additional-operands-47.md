# PORTABLE · 算法实参和分发对象（47）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-67a89d710060b7d"></a> `ncclTopoMakeVNics`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&props, physicalDevs`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1408)

<a id="operand-d190424ae32d4ad"></a> `ncclTopoMakeVNics`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。实参 `xmlFindTagKv(xml, "net", &physNetNode, "name", props[i].name), res, out`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1412)

<a id="operand-bd0d1831dc54029"></a> `ncclTopoMakeVnic`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlSetAttrInt(netNode, "keep", 0)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1126)

<a id="operand-10ef9f968dea2b2"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlFindTagKv(xml, "net", &net, "name", props.name)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1435)

<a id="operand-9ef958ee256dcd8"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `ncclTopoFillNet(xml, "net", props.pciPath, props.name, &netNode, parent)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1441)

<a id="operand-bc8fdca09ed63dd"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(netNode, "coll", &colAttr)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1444)

<a id="operand-390b406ef7b458e"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlSetAttrInt(netNode, "keep", 1)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1446)

<a id="operand-19ed86631e6e727"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlSetAttrInt(netNode, "dev", n)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1450)

<a id="operand-09bb98f19500bdc"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlInitAttrInt(netNode, "latency", props.latency)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1451)

<a id="operand-2e60ab3e651d431"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlInitAttrInt(netNode, "speed", props.speed)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1452)

<a id="operand-ec6cd22879e9910"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlInitAttrInt(netNode, "port", props.port)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1453)

<a id="operand-ba197385f828de0"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlInitAttrUint64(netNode, "guid", props.guid)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1454)

<a id="operand-41c0283b661093d"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlInitAttrInt(netNode, "maxconn", props.maxComms)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1455)

<a id="operand-dd7f247221be8f7"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlInitAttrInt(netNode, "gdr", gdrSupport)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1458)

<a id="operand-3f9e6d7e91cac0a"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(netNode, "net", &netAttr)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1463)

<a id="operand-5594de17ce692fb"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlSetAttrInt(netNode, "net", netInfo->net &#124;&#124; isNet)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1465)

<a id="operand-070377a4a1805b2"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlInitAttrInt(netNode, "coll", netInfo->coll)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1467)

<a id="operand-9a59d3046e15828"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlInitAttrInt(netNode, "gin", netInfo->gin)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1468)

<a id="operand-6124a8e354e8587"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(netNode, "net", &netAttr)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1471)

<a id="operand-fd4220559a7cb61"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(netNode, "gin", &ginAttr)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1472)

<a id="operand-8edc976d9c814fd"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(netNode, "coll", &colAttr)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1473)

<a id="operand-34fbe9bb87425e1"></a> `ncclTopoPopulateNics`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(netNode, "keep", &keepAttr)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1474)

<a id="operand-938ba8e6bda069e"></a> `ncclTopoPostset`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ringRecv, nNodes*MAXCHANNELS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L384)

<a id="operand-b6014144ecf2424"></a> `ncclTopoPostset`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ringSend, nNodes*MAXCHANNELS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L385)

<a id="operand-3e530fd6a40aa80"></a> `ncclTopoPostset`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ringPrev, nranks*MAXCHANNELS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L386)

<a id="operand-7798c40737c2c96"></a> `ncclTopoPostset`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ringNext, nranks*MAXCHANNELS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L387)

<a id="operand-ed16f1edfae8348"></a> `ncclTopoPostset`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&treeToParent, nNodes*MAXCHANNELS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L388)

<a id="operand-ec771c03eeae348"></a> `ncclTopoPostset`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&treeToChild0, nNodes*MAXCHANNELS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L389)

<a id="operand-703492542890529"></a> `ncclTopoPostset`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&treeToChild1, nNodes*MAXCHANNELS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L390)

<a id="operand-bd3c2d953c86573"></a> `ncclTopoPostset`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&nvlsHeads, nNodes*MAXCHANNELS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L391)

<a id="operand-81d094609a03842"></a> `ncclTopoSetPaths`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `baseNode->paths+baseNode->type, system->nodes[baseNode->type].count`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L39)

<a id="operand-3b0c780b806bf85"></a> `ncclTopoSetPaths`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `remNode->paths+baseNode->type, system->nodes[baseNode->type].count`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L63)

<a id="operand-ac1b47899ea81f7"></a> `ncclTopoSplitNvLink`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&nvlDomain, system->nodes[GPU].count`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L1030)

<a id="operand-6f8f63619b02f41"></a> `ncclTopoSplitNvLink`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&nvlDomainCount, system->nodes[GPU].count`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L1042)

<a id="operand-4f3f0836b917d6c"></a> `ncclTopoTrimSystem`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&domains, system->nodes[GPU].count`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L831)

<a id="operand-8494caeaaeb8d3b"></a> `ncclTopoTrimSystem`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ids, system->nodes[GPU].count`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L832)

<a id="operand-c2988c6367ad226"></a> `ncclTopoWidenLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlSetAttrInt(temp, "link_width", sumLinkWidth)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1347)

<a id="operand-0a0ffd746e12054"></a> `ncclTopoWidenLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlSetAttrInt(parent, "link_width", sumLinkWidth)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1355)

<a id="operand-c241002dd60b68a"></a> `negate_if`。统计满足谓词的输入数。实参 `input.cbegin(), input.cend(), select_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if.cu#L22)

<a id="operand-8936f8bde1ecaf0"></a> `negate_if_stencil`。统计满足谓词的输入数。实参 `input.cbegin(), input.cend(), select_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if_stencil.cu#L23)

<a id="operand-af2a4106522628b"></a> `next_id`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unique_id.cuh#L79)

<a id="operand-915166863c1209e"></a> `next_power_of_two`。在断言启用情况下检查传入布尔条件。实参 `__t >= _Tp{0}, "cuda::is_power_of_two requires non-negative input"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/pow2.h#L52)

<a id="operand-fe8be58d14bba56"></a> `nixlLibfabricEngine::nixlLibfabricEngine`。计算与给定值相等的元素数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/libfabric/libfabric_backend.cpp#L396)

<a id="operand-2435f1fd430ab75"></a> `noexcept`。在断言启用情况下检查传入布尔条件。实参 `_CCCL_TYPEID(_VTable) == *__vptr->__typeid_, "bad vtable cast detected"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__utility/__basic_any/virtual_ptrs.h#L45)

<a id="operand-bd45dcbba4ee217"></a> `non_trivial_cross_system_copy_n`。复制从源起点开始的指定数量元素。实参 `device_s, temp_device.data(), num_items, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L107)

<a id="operand-f5e9219c1659111"></a> `non_trivial_cross_system_copy_n`。复制从源起点开始的指定数量元素。实参 `host_s, temp_host.data(), num_items, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L135)

<a id="operand-4c4e5d8fe8e7176"></a> `none_of`。检查是否至少有一项满足谓词。实参 `exec, first, last, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/logical.h#L41)

<a id="operand-d4b65b18139062a"></a> `normalize_and_store_qk_to_smem`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(q_reg[i], q_reg[i + 1]), src_b=(q_reg[i], q_reg[i + 1]), src_c=(q_sum_sq, q_sum_sq2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L483)

<a id="operand-7d61c06d9eccec5"></a> `normalize_and_store_qk_to_smem`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(k_reg[i], k_reg[i + 1]), src_b=(k_reg[i], k_reg[i + 1]), src_c=(k_sum_sq, k_sum_sq2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L488)

<a id="operand-6f0755ca2417754"></a> `normalize_and_store_qk_to_smem`。计算倒平方根。实参 `q_sum_sq + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L506)

<a id="operand-9f197156bc8b6e0"></a> `normalize_and_store_qk_to_smem`。计算倒平方根。实参 `k_sum_sq + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L507)

<a id="operand-829a59c5349de9a"></a> `operator!=`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L157)

<a id="operand-13ee2b8aa945548"></a> `operator()`。取得所选层级的 mode 数。实参 `cuda::grid, config`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/simple_p2p.cu#L55)

<a id="operand-f46149bf1140454"></a> `operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L822)

<a id="operand-7cd0612f0ede4dc"></a> `operator()`。按所选浮点规则取较大值。实参 `static_cast<_Common>(__lhs), static_cast<_Common>(__rhs)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/maximum.h#L64)

<a id="operand-e6cb2cccee5e0f0"></a> `operator()`。返回最小元素的迭代器。实参 `__temp, __zip_op_minus::__less_abs{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/zip_iterator.h#L378)

<a id="operand-750945870c7de22"></a> `operator()`。返回最小元素的迭代器。实参 `__temp, __zip_op_minus::__less_abs{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/zip_transform_iterator.h#L446)

<a id="operand-d848b4e79585c92"></a> `operator()`。在断言启用情况下检查传入布尔条件。实参 `__n < __num_elements, "random_bijection::operator(): index out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__random/random_bijection.h#L69)

<a id="operand-47089669e77ab2c"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T, ThreadScope`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L32)

<a id="operand-dc31b2000298f1c"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T, ThreadScope`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L42)

<a id="operand-5faa345fbd57470"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T, ThreadScope`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L51)

<a id="operand-d5bd2395136d58c"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T, ThreadScope`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L59)

<a id="operand-8795bc3a7c2ec85"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L68)

<a id="operand-e603d9ffe688b54"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L76)

<a id="operand-c9588aee705b630"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L85)

<a id="operand-4e0f490ff547ee2"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L93)

<a id="operand-0b54ba9ee47f0f8"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L32)

<a id="operand-0b479c9e29c085b"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L40)

<a id="operand-974a53146a34ed3"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L49)

<a id="operand-417ed22689e8d4d"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L57)

<a id="operand-8d39021ff5ec0e8"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L76)

<a id="operand-658250403a1189a"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L84)

<a id="operand-2e0af03adc92dd4"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L93)

<a id="operand-a71c94828b40871"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L101)

<a id="operand-b75b1220667c309"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_min.pass.cpp#L32)

<a id="operand-f257c70cc1a0413"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_min.pass.cpp#L40)

<a id="operand-a222c49463735dc"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_min.pass.cpp#L49)

<a id="operand-4d4792a6567fc87"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_min.pass.cpp#L57)

<a id="operand-827c30427282092"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_min.pass.cpp#L76)

<a id="operand-8f907c188033660"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_min.pass.cpp#L84)

<a id="operand-0764b66dd0f6d99"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_min.pass.cpp#L93)

<a id="operand-a786659a8f00875"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_min.pass.cpp#L101)

<a id="operand-356ba38d647da66"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `key`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/bad_atomic_alignment.pass.cpp#L35)

<a id="operand-21da90c4d750237"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `key`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/bad_atomic_alignment.pass.cpp#L52)

<a id="operand-310d51ad569601d"></a> `operator()`。计算自然指数。实参 `__nv_bfloat16(raw)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/float/bfloat_exp_comparison.pass.cpp#L22)

<a id="operand-ece10cc8fcf4c30"></a> `operator()`。计算自然指数。实参 `__half(raw)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/float/half_exp_comparison.pass.cpp#L22)

<a id="operand-43b96eecea4ebd4"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong.pass.cpp#L37)

<a id="operand-dc9419b385eb7b5"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong.pass.cpp#L50)

<a id="operand-3f39c6382a2d216"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong_explicit.pass.cpp#L40)

<a id="operand-eadbb22805ea326"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong_explicit.pass.cpp#L57)

<a id="operand-6a69aea80cbb16b"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak.pass.cpp#L39)

<a id="operand-c493e3958771bee"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak.pass.cpp#L52)

<a id="operand-d1831a5703aaea6"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak_explicit.pass.cpp#L42)

<a id="operand-be87c197859690e"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak_explicit.pass.cpp#L58)

<a id="operand-86d59dca9893d6c"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_exchange.pass.cpp#L36)

<a id="operand-46f906459e27e4c"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_exchange_explicit.pass.cpp#L36)

<a id="operand-4c11ccffae35385"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add.pass.cpp#L45)

<a id="operand-903e0928c7a62da"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add.pass.cpp#L53)

<a id="operand-cdf4b70ff7e19c0"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add_explicit.pass.cpp#L45)

<a id="operand-288a933c2c7dbe1"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add_explicit.pass.cpp#L53)

<a id="operand-71082a949194947"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and.pass.cpp#L36)

<a id="operand-c8b3470074e6284"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and.pass.cpp#L44)

<a id="operand-0ea5fb52842ecdc"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and_explicit.pass.cpp#L36)

<a id="operand-8b1e68299c37604"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and_explicit.pass.cpp#L44)

<a id="operand-7670ac7807018e4"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or.pass.cpp#L36)

<a id="operand-dd6d24373662629"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or.pass.cpp#L44)

<a id="operand-5c256662714d4df"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or_explicit.pass.cpp#L36)

<a id="operand-6ebb38c262a1dbe"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or_explicit.pass.cpp#L44)

<a id="operand-12480b921345bad"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L45)

<a id="operand-460412797fc1a29"></a> `operator()`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L53)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
