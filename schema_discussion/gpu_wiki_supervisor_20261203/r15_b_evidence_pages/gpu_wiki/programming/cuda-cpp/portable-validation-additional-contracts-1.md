# PORTABLE · 测试预期与拒绝条件（1）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-8bfaf49686bae53"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L176)

<a id="contract-84382a81bf1e711"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/kernel/filter_format_transformer.cu#L176)

<a id="contract-5638b1a8936295d"></a> 注册测试 `SM75_CUTLASS_TEST, level0, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/cutlass_test_levels.cu#L47)

<a id="contract-057680f414290af"></a> 注册测试 `SM75_CUTLASS_TEST, level0, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/cutlass_test_levels.cu#L47)

<a id="contract-9fad20d4e63c8a3"></a> 注册测试 `SM75_CUTLASS_TEST, level1, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/cutlass_test_levels.cu#L52)

<a id="contract-59ed9b224f972f7"></a> 注册测试 `SM75_CUTLASS_TEST, level1, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/cutlass_test_levels.cu#L52)

<a id="contract-4192871ba1d8398"></a> 注册测试 `SM75_CUTLASS_TEST, level2, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/cutlass_test_levels.cu#L57)

<a id="contract-999eb791925d05b"></a> 注册测试 `SM75_CUTLASS_TEST, level2, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/cutlass_test_levels.cu#L57)

<a id="contract-b0c35a3388228db"></a> 注册测试 `SM80_CUTLASS_TEST, level0, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/cutlass_test_levels.cu#L62)

<a id="contract-2d352b9ff05f7b7"></a> 注册测试 `SM80_CUTLASS_TEST, level0, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/cutlass_test_levels.cu#L62)

<a id="contract-9c3f50c9c9f4c49"></a> 注册测试 `SM80_CUTLASS_TEST, level1, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/cutlass_test_levels.cu#L67)

<a id="contract-792175fd00c2da2"></a> 注册测试 `SM80_CUTLASS_TEST, level1, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/cutlass_test_levels.cu#L67)

<a id="contract-b65808e40d18ba5"></a> 注册测试 `SM80_CUTLASS_TEST, level2, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/cutlass_test_levels.cu#L72)

<a id="contract-d38a49baad70cb5"></a> 注册测试 `SM80_CUTLASS_TEST, level2, {  EXPECT_TRUE(true`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/cutlass_test_levels.cu#L72)

<a id="contract-973c32fe6f16878"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, EtcdSendLocalAndFetchRemote`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L580)

<a id="contract-817987bb23cc9c4"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, EtcdSendLocalPartialAndFetchRemoteWithErrors`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L733)

<a id="contract-ddb5bf40d3a2966"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, EtcdSendLocalPartialAndFetchRemote`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L640)

<a id="contract-f065983461e3610"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, GetLocalAndLoadRemote`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L162)

<a id="contract-93131b4115e2e92"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, GetLocalPartialAndLoadRemote`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L230)

<a id="contract-7ba0ad90cc4e727"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, GetLocalPartialWithErrors`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L297)

<a id="contract-2aacdcc5c4ace43"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, LoadRemoteWithErrors`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L192)

<a id="contract-59545af3901a9fa"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, LocalNonLocalMDExchange`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L549)

<a id="contract-1351e6f77c44c28"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, SocketFetchRemoteAndInvalidateLocal`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L420)

<a id="contract-364708ffcece131"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, SocketSendLocalAndInvalidateLocal`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L372)

<a id="contract-32c567d9746a982"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, SocketSendLocalPartialWithErrors`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L502)

<a id="contract-c6b5ff6df9b5c5a"></a> `AgentContext`。注册测试 `MetadataExchangeTestFixture, SocketSendPartialLocal`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L446)

<a id="contract-e54d767b24b1aa9"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L476)

<a id="contract-87d35ae9192cc89"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L476)

<a id="contract-05d7f61f84b4bfc"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L449)

<a id="contract-107f9ee280b7086"></a> `HardwareWarningTest / EfaHardwareMismatchWarning`。测试要求 `agent.createBackend("UCX", {}, backend)` 等于 `NIXL_SUCCESS`。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/hw_warning_test.cpp#L136)

<a id="contract-7cd80a0dd8ca95f"></a> `HardwareWarningTest`。注册测试 `HardwareWarningTest, EfaHardwareMismatchNoWarning`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/hw_warning_test.cpp#L160)

<a id="contract-557f75fa2b254ba"></a> `HardwareWarningTest`。注册测试 `HardwareWarningTest, EfaHardwareMismatchWarning`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/hw_warning_test.cpp#L126)

<a id="contract-852587513b1ffa1"></a> `HardwareWarningTest`。注册测试 `HardwareWarningTest, NoWarningWhenIbAndCudaSupported`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/hw_warning_test.cpp#L105)

<a id="contract-2cc2696ff438274"></a> `HardwareWarningTest`。注册测试 `HardwareWarningTest, WarnWhenGpuPresentButCudaNotSupported`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/hw_warning_test.cpp#L52)

<a id="contract-822479165d6dd03"></a> `HardwareWarningTest`。注册测试 `HardwareWarningTest, WarnWhenIbPresentButRdmaNotSupported`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/hw_warning_test.cpp#L77)

<a id="contract-aa3e05e70bbfb95"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1458)

<a id="contract-9aa17de8ef9b131"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1458)

<a id="contract-dcb38d6b37475b1"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1458)

<a id="contract-31e51426a9836cc"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L814)

<a id="contract-ceb4f27630b55cd"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L814)

<a id="contract-01441fe8818667d"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L814)

<a id="contract-873d113afeb2dcd"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L820)

<a id="contract-87f4f6023479c73"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_interleaved.h#L106)

<a id="contract-78421a5e3a299a3"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_interleaved.h#L106)

<a id="contract-1645489469ae1f4"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_interleaved.h#L106)

<a id="contract-e15a95e514193b4"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L396)

<a id="contract-79f24842d6999b6"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L396)

<a id="contract-04080d5cbb0ad9e"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L330)

<a id="contract-9fe8f9779e776c1"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L268)

<a id="contract-7fc8010427f2d09"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L274)

<a id="contract-dc14471c8cb5177"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L330)

<a id="contract-c3f72b968b66d71"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L330)

<a id="contract-ea8474da6fc5e24"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L268)

<a id="contract-1afe196ba8b07b0"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L268)

<a id="contract-3413ae796f602fd"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L336)

<a id="contract-bd1822736285e78"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L177)

<a id="contract-a453ebe225940ac"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L177)

<a id="contract-65929fc70aa544c"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed_interleaved.h#L108)

<a id="contract-cd66a94aa966234"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed_interleaved.h#L108)

<a id="contract-6f0880ffbd47c65"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed.h#L103)

<a id="contract-ea8202cf9f4c1f9"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/multistage_testbed.h#L103)

<a id="contract-96461d46b653e5f"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed.h#L103)

<a id="contract-f86b1842cd2e336"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L113)

<a id="contract-00b0430ae42e448"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L113)

<a id="contract-09d67beb2fb58c4"></a> `SingleWriteTest / SingleWorkerPut`。测试要求 `dst_data` 等于 `pattern`。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L416)

<a id="contract-640fa26556c3eba"></a> `SingleWriteTest / SingleWorkerPutGap`。测试要求 `dst_data` 等于 `pattern`。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L547)

<a id="contract-3be326aa0aa915e"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L1480)

<a id="contract-56b12793cd41ba0"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L1480)

<a id="contract-8511790f437f82f"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L158)

<a id="contract-c7e69e806ba63b0"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L158)

<a id="contract-658c63dc4aab6a1"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L158)

<a id="contract-c57a429c37db4f8"></a> `TestTransferTelemetry`。注册测试 `TestTransfer, EmptyNotificationPayload`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L607)

<a id="contract-325d07f07a700b8"></a> `TestTransferTelemetry`。注册测试 `TestTransfer, ListenerCommSize`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L614)

<a id="contract-92439f800cfccf9"></a> `TestTransferTelemetry`。注册测试 `TestTransfer, NotificationOnly`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L593)

<a id="contract-1dfebcc09a92059"></a> `TestTransferTelemetry`。注册测试 `TestTransfer, RandomSizes`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L536)

<a id="contract-eac45b61fffdbe0"></a> `TestTransferTelemetry`。注册测试 `TestTransfer, SelfNotification`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L600)

<a id="contract-e988ede9486739c"></a> `TestTransferTelemetry`。注册测试 `TestTransfer, remoteMDFromSocket`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L572)

<a id="contract-c66e0799ed57ff8"></a> `TestTransferTelemetry`。注册测试 `TestTransferTelemetry, GetXferTelemetryAPICfg`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L636)

<a id="contract-2704fdce04d43f4"></a> `TestTransferTelemetry`。注册测试 `TestTransferTelemetry, GetXferTelemetryAPI`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L630)

<a id="contract-7a96aa92e51d092"></a> `TestTransferTelemetry`。注册测试 `TestTransferTelemetry, GetXferTelemetryDisabled`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L647)

<a id="contract-d69fa635fefb72f"></a> `TestTransferTelemetry`。注册测试 `TestTransferTelemetry, GetXferTelemetryFile`，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L624)

<a id="contract-1c759dacef4d390"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/testbed.h#L184)

<a id="contract-bb76d8812808778"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/testbed.h#L184)

<a id="contract-b2f4bb9f35dec14"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L321)

<a id="contract-d9a9f355d658e1d"></a> 测试要求 `result` 等于 `cudaSuccess`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L321)

<a id="contract-7563b7189e0ddea"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L162)

<a id="contract-2c9e02a06f59fe7"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L390)

<a id="contract-83183e7a79770f5"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L394)

<a id="contract-2bf6d2cb3a8c61d"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L494)

<a id="contract-b22cdec8c1ca5e4"></a> 测试要求 `false` 为 true。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L500)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
