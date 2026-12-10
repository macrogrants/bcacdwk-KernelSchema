# PORTABLE · 输入与测试条件（20）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cad1259cbc989"></a> `HardwareWarningTest / EfaHardwareMismatchWarning`。测试要求 `lig_efa_warn.getIgnoredCount()` 等于 `1`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/hw_warning_test.cpp#L151)

<a id="rule-193b8611b3b46"></a> `TestTransfer / ListenerCommSize`。测试要求 `wait_until_true([&]() { return checkRemoteMD(0, 1) == NIXL_SUCCESS; })` 为 true。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L619)

<a id="rule-b6f4378f97659"></a> `TestTransferTelemetry / GetXferTelemetryAPICfg`。测试要求 `lig.getIgnoredCount()` 等于 `2`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L644)

<a id="rule-2aa8976e1da12"></a> `SingleWriteTest / MultipleWorkersPut`。测试要求 `received` 等于 `patterns[worker_id]`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L487)

<a id="rule-802afe7e03641"></a> `setupObjTestFixture / queryMemTest`。测试要求 `resp.size()` 等于 `3`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_plugin.cpp#L126)

<a id="rule-ddbfc7203a4af"></a> `setupObjCrtTestFixture / CrtQueryMemTest`。测试要求 `resp.size()` 等于 `3`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_plugin.cpp#L203)

<a id="rule-c9ba3729be56d"></a> `setupObjTestFixture / queryMemTest`。测试要求 `resp[0].has_value()` 等于 `true`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_plugin.cpp#L127)

<a id="rule-deaa7bfbfc2fe"></a> `setupObjCrtTestFixture / CrtQueryMemTest`。测试要求 `resp[0].has_value()` 等于 `true`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_plugin.cpp#L204)

<a id="rule-16fe7eaedefd5"></a> `setupObjTestFixture / queryMemTest`。测试要求 `resp[1].has_value()` 等于 `true`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_plugin.cpp#L128)

<a id="rule-fd207e2ebe4c1"></a> `setupObjCrtTestFixture / CrtQueryMemTest`。测试要求 `resp[1].has_value()` 等于 `true`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_plugin.cpp#L205)

<a id="rule-590cec2fee5d5"></a> `setupObjTestFixture / queryMemTest`。测试要求 `resp[2].has_value()` 等于 `false`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_plugin.cpp#L129)

<a id="rule-a9d1731ca47fb"></a> `setupObjCrtTestFixture / CrtQueryMemTest`。测试要求 `resp[2].has_value()` 等于 `false`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_plugin.cpp#L206)

<a id="rule-d334a19959eef"></a> `setupObjAccelTestFixture / AccelQueryMemTest`。测试要求 `resp.size()` 等于 `3`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_cuobj_plugin.cpp#L109)

<a id="rule-aa6b945c3f05e"></a> `setupObjDellTestFixture / DellQueryMemTest`。测试要求 `resp.size()` 等于 `3`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_cuobj_plugin.cpp#L184)

<a id="rule-744ae7c3b56a7"></a> `setupObjAccelTestFixture / AccelQueryMemTest`。测试要求 `resp[0].has_value()` 等于 `true`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_cuobj_plugin.cpp#L110)

<a id="rule-6ecf831874e6a"></a> `setupObjDellTestFixture / DellQueryMemTest`。测试要求 `resp[0].has_value()` 等于 `true`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_cuobj_plugin.cpp#L185)

<a id="rule-c7dc90402b05c"></a> `setupObjAccelTestFixture / AccelQueryMemTest`。测试要求 `resp[1].has_value()` 等于 `true`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_cuobj_plugin.cpp#L111)

<a id="rule-dbe7153f64ad1"></a> `setupObjDellTestFixture / DellQueryMemTest`。测试要求 `resp[1].has_value()` 等于 `true`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_cuobj_plugin.cpp#L186)

<a id="rule-f06f1edec3d9a"></a> `setupObjAccelTestFixture / AccelQueryMemTest`。测试要求 `resp[2].has_value()` 等于 `false`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_cuobj_plugin.cpp#L112)

<a id="rule-4535d9daf41e1"></a> `setupObjDellTestFixture / DellQueryMemTest`。测试要求 `resp[2].has_value()` 等于 `false`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_cuobj_plugin.cpp#L187)

<a id="rule-136f6156b31f5"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_splitk.h#L207)

<a id="rule-b595471357b59"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_splitk.h#L207)

<a id="rule-0df1f7db65238"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_splitk.h#L207)

<a id="rule-015a663ccd18d"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L586)

<a id="rule-98d3a3307e825"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L586)

<a id="rule-1a3959fbdf68f"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L647)

<a id="rule-386a989d24c6b"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L647)

<a id="rule-ffda83700ce16"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L647)

<a id="rule-eb7e18883d865"></a> 入口要求 `num_seq_kvcache.device().is_cpu()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L688)

<a id="rule-80e33e15c872e"></a> 入口要求 `num_seq_kvcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L732)

<a id="rule-0fb8b933eb7b3"></a> 入口要求 `running` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L762)

<a id="rule-5eec31275593f"></a> 入口要求 `task_map.has_value()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L742)

<a id="rule-c00d6bd47df21"></a> 入口要求 `(block_size == 32 &#124;&#124; block_size == 64)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L441)

<a id="rule-47c0f2aee3ad7"></a> 入口要求 `block_ids.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L422)

<a id="rule-7674085e948d1"></a> 入口要求 `block_ids.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L423)

<a id="rule-25db688ac059f"></a> 入口要求 `block_ids.scalar_type() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L425)

<a id="rule-2ee720fed7199"></a> 入口要求 `kcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L420)

<a id="rule-fffd64678b54d"></a> 入口要求 `num_seq_kvcache.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L424)

<a id="rule-c31e8b0e842b3"></a> 入口要求 `num_seq_kvcache.scalar_type() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L426)

<a id="rule-2705e1398333d"></a> 入口要求 `q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L419)

<a id="rule-e4385d1617386"></a> 入口要求 `running` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L521)

<a id="rule-2a4813b5a8c56"></a> 入口要求 `vcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L421)

<a id="rule-76456c25699ca"></a> 入口要求 `block_ids.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L540)

<a id="rule-bbd56cbd1e33d"></a> 入口要求 `block_ids.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L541)

<a id="rule-bec9d85e750e7"></a> 入口要求 `block_ids.scalar_type() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L546)

<a id="rule-59d49f5f475ac"></a> 入口要求 `block_size == 64` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L562)

<a id="rule-e865dda0dbca8"></a> 入口要求 `kcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L538)

<a id="rule-a4812230f36ed"></a> 入口要求 `kcache.dtype().itemsize() == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L544)

<a id="rule-c4edb0ed851da"></a> 入口要求 `num_seq_kvcache.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L542)

<a id="rule-b631f32016cf2"></a> 入口要求 `num_seq_kvcache.scalar_type() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L547)

<a id="rule-191619ad195b4"></a> 入口要求 `q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L537)

<a id="rule-95aec6503805e"></a> 入口要求 `q.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L543)

<a id="rule-65709f3fb1976"></a> 入口要求 `running` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L679)

<a id="rule-d1beb8e561477"></a> 入口要求 `vcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L539)

<a id="rule-9773c8a199fb0"></a> 入口要求 `vcache.dtype().itemsize() == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L545)

<a id="rule-7658b97acc340"></a> 入口要求 `cu_seqlens_q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L24)

<a id="rule-45836242f2677"></a> 入口要求 `k.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L21)

<a id="rule-69f9de7276500"></a> 入口要求 `q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L20)

<a id="rule-d3569f2d75cf9"></a> 入口要求 `seqlens_q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L23)

<a id="rule-467e2b180449c"></a> 入口要求 `v.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L22)

<a id="rule-6786d7505e068"></a> 入口要求 `y.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L39)

<a id="rule-8878774b28690"></a> 入口要求 `y.get_device() == q.get_device()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L40)

<a id="rule-3359f0de5d490"></a> 入口要求 `y.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L42)

<a id="rule-f86fe4aa2669b"></a> 入口要求 `y.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L41)

<a id="rule-ae071f10b8f93"></a> 入口要求 `(kscale.dtype().itemsize() == 4 &#124;&#124; kscale.dtype().itemsize() == 1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L283)

<a id="rule-cf72d55323eb9"></a> 入口要求 `(quant_type == 0 &#124;&#124; quant_type == 1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L282)

<a id="rule-8c0d3d4d63430"></a> 入口要求 `block_ids.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L280)

<a id="rule-660da87c9904e"></a> 入口要求 `cu_seqlens_q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L279)

<a id="rule-d97e252202da0"></a> 入口要求 `kTileN % block_size == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L314)

<a id="rule-40a08ed8bdbff"></a> 入口要求 `kcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L274)

<a id="rule-b7861f1ab6282"></a> 入口要求 `kcache.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L286)

<a id="rule-90d303d0835b2"></a> 入口要求 `kscale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L277)

<a id="rule-1827117ed5af7"></a> 入口要求 `q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L273)

<a id="rule-0db378a35c64d"></a> 入口要求 `q.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L285)

<a id="rule-081e4e3dd78b6"></a> 入口要求 `qscale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L276)

<a id="rule-f4c66bae8b3d9"></a> 入口要求 `seqlens_kvcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L281)

<a id="rule-f600679d97123"></a> 入口要求 `vcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L275)

<a id="rule-94e9e108be292"></a> 入口要求 `vcache.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L287)

<a id="rule-fc4c4aed3812f"></a> 入口要求 `vscale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L278)

<a id="rule-c33e1748195ef"></a> 入口要求 `block_mask_tensor.device() == q.device()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L320)

<a id="rule-b6fb14e247f87"></a> 入口要求 `block_mask_tensor.dim() == 4 && block_mask_tensor.size(0) == num_batch && block_mask_tensor.size(1) == num_head_q && block_mask_tensor.size(2) == expected_max_num_tile_m` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L324)

<a id="rule-89f8917ab8342"></a> 入口要求 `block_mask_tensor.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L323)

<a id="rule-6013f707dad23"></a> 入口要求 `block_mask_tensor.scalar_type() == torch::kUInt8` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L322)

<a id="rule-f645c056d713b"></a> 入口要求 `num_tile_kv_in_mask > 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L331)

<a id="rule-300e3c995af34"></a> 入口要求 `y.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L338)

<a id="rule-48ef22d5eea12"></a> 入口要求 `y.get_device() == q.get_device()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L339)

<a id="rule-35d8cf8541b26"></a> 入口要求 `y.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L341)

<a id="rule-2a01c097a0058"></a> 入口要求 `y.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L340)

<a id="rule-5d0ef275c8a52"></a> 入口要求 `block_ids.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L85)

<a id="rule-504fea4648ec8"></a> 入口要求 `cu_seqlens_q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L84)

<a id="rule-59e560876d225"></a> 入口要求 `kcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L82)

<a id="rule-5370b9f35f3e9"></a> 入口要求 `q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L81)

<a id="rule-8c43325112e17"></a> 入口要求 `seqlens_kvcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L86)

<a id="rule-f5a8cf5c03a53"></a> 入口要求 `vcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L83)

<a id="rule-4c2dde35681eb"></a> 入口要求 `y.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L109)

<a id="rule-4baca17df713a"></a> 入口要求 `y.get_device() == q.get_device()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L110)

<a id="rule-fea285da9cd68"></a> 入口要求 `y.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L112)

<a id="rule-0d3900127a9ae"></a> 入口要求 `y.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L111)

<a id="rule-c2bbad905be6b"></a> 入口要求 `(kscale.dtype().itemsize() == 4 &#124;&#124; kscale.dtype().itemsize() == 1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L169)

<a id="rule-372e3c1b5bf99"></a> 入口要求 `(quant_type == 0 &#124;&#124; quant_type == 1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L168)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
