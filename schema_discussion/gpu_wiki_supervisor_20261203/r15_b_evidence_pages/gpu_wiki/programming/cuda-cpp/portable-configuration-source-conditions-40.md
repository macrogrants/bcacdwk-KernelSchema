# PORTABLE · 内核配置如何取值（40）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f6ae792b886e6"></a> `AttentionKVCachePrefillConfig`。tile 配置 `kTileK` 取 `kTileK_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L106)

<a id="rule-05451e291fb3d"></a> `AttentionKVCachePrefillConfig`。tile 配置 `kTileM` 取 `kTileM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L104)

<a id="rule-7b2f633076fdc"></a> `AttentionKVCachePrefillConfig`。tile 配置 `kTileN` 取 `kTileN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L105)

<a id="rule-c29943887592c"></a> `AttentionKVCachePrefillConfig`。tile 配置 `kTileV` 取 `kTileV_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L107)

<a id="rule-820d3e7a82ae4"></a> `AttentionKVCachePrefillConfig`。参与组或分组 `kWarpgroupM` 取 `kWarpgroupM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L110)

<a id="rule-d42e096f90f2a"></a> `AttentionKVCachePrefillConfig`。块配置 `kBlockSize` 取 `kBlockSize_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L108)

<a id="rule-8283065ee43d9"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`。tile 配置 `kTileK` 取 `kTileK_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L230)

<a id="rule-7059afe827af6"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`。tile 配置 `kTileM` 取 `kTileM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L228)

<a id="rule-b07d2a81d1d75"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`。tile 配置 `kTileN` 取 `kTileN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L229)

<a id="rule-4e553d9970fbe"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`。tile 配置 `kTileS` 取 `kTileS_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L232)

<a id="rule-9b618df9c42b9"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`。tile 配置 `kTileV` 取 `kTileV_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L231)

<a id="rule-c479579794177"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`。参与组或分组 `kWarpgroupM` 取 `kWarpgroupM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L236)

<a id="rule-e0cdff99fad0f"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`。块配置 `kBlockSize` 取 `kBlockSize_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L233)

<a id="rule-bc3998fea37a0"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`。缩放项 `kScaleBlockSize` 取 `kScaleBlockSize_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L234)

<a id="rule-db16296d65888"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`。tile 配置 `kTileK` 取 `kTileK_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L164)

<a id="rule-0440226683cad"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`。tile 配置 `kTileM` 取 `kTileM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L162)

<a id="rule-67031b1056954"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`。tile 配置 `kTileN` 取 `kTileN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L163)

<a id="rule-f7d9191054509"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`。tile 配置 `kTileV` 取 `kTileV_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L165)

<a id="rule-602acad90ab33"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`。参与组或分组 `kWarpgroupM` 取 `kWarpgroupM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L168)

<a id="rule-df4570e54a5b2"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`。块配置 `kBlockSize` 取 `kBlockSize_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L166)

<a id="rule-5639309a7bf3d"></a> `AttentionKernel`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L163)

<a id="rule-06e3edf43f358"></a> `AttentionKernel`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L163)

<a id="rule-eef006708c606"></a> `AttentionKernel`。块配置 `kKeysPerBlock` 取 `kKeysPerBlock_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L146)

<a id="rule-42c46634d944f"></a> `AttentionKernel`。块配置 `kKeysPerBlock` 取 `kKeysPerBlock_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L146)

<a id="rule-3a1a5029c7bf4"></a> `AttentionKernel`。块配置 `kQueriesPerBlock` 取 `kQueriesPerBlock_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L147)

<a id="rule-10bb6a8b93141"></a> `AttentionKernel`。块配置 `kQueriesPerBlock` 取 `kQueriesPerBlock_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L147)

<a id="rule-1508f8cfdadba"></a> `AttentionKernel`。线程数 `kNumThreads` 取 `kWarpSize * kNumWarpsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L166)

<a id="rule-b4122c5d41689"></a> `AttentionKernel`。线程数 `kNumThreads` 取 `kWarpSize * kNumWarpsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L166)

<a id="rule-328937ac5df81"></a> `AttentionPrefillConfig`。tile 配置 `kTileK` 取 `kTileK_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L53)

<a id="rule-658e44824e120"></a> `AttentionPrefillConfig`。tile 配置 `kTileM` 取 `kTileM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L51)

<a id="rule-6a2c0ee07c933"></a> `AttentionPrefillConfig`。tile 配置 `kTileN` 取 `kTileN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L52)

<a id="rule-a61ac5252254c"></a> `AttentionPrefillConfig`。tile 配置 `kTileV` 取 `kTileV_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L54)

<a id="rule-3252356a1caab"></a> `AttentionPrefillConfig`。参与组或分组 `kWarpgroupM` 取 `kWarpgroupM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L56)

<a id="rule-0af2d91e54074"></a> `AutoTuner._create_tensor_like`。几何形状 `shapes` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1669)

<a id="rule-d519838671088"></a> `BF16Moe.prepare_static_weights_for_kernel`。分支 `use_shuffled_weight`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1583)

<a id="rule-877bd40b5c0ec"></a> `BF16Moe.prepare_static_weights_for_kernel`。分支 `use_shuffled_weight；weight_layout == WeightLayout.BlockMajorK`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1614)

<a id="rule-9752b2845af5a"></a> `BatchAttention.run`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim_qk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/_core.py#L287)

<a id="rule-7f0b445bba0ed"></a> `BatchAttention.run`。分支 `v_scale is None`。缩放项 `v_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/_core.py#L291)

<a id="rule-98b1051af9398"></a> `BatchDecodeMlaWithPagedKVCacheWrapper.run`。分支 `rope_scale is None`。缩放项 `rope_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2193)

<a id="rule-10dbe5ae9356c"></a> `BatchDecodeWithPagedKVCacheWrapper.run`。缩放项 `(key_block_scales, value_block_scales)` 取 `_unpack_paged_kv_cache(kv_cache_sf, self._kv_layout) if kv_cache_sf is not None else (None, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1464)

<a id="rule-105991fc0f04e"></a> `BatchDecodeWithPagedKVCacheWrapper.run`。分支 `rope_scale is None`。缩放项 `rope_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1535)

<a id="rule-8e54f96a7c295"></a> `BatchDecodeWithPagedKVCacheWrapper.run`。分支 `self._backend == 'cute-dsl'`。缩放项 `o_scale` 取 `None if v_scale is None else float(v_scale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1582)

<a id="rule-8c739fc811eab"></a> `BatchDecodeWithPagedKVCacheWrapper.run`。分支 `self.use_tensor_cores；非（self._jit_module is not None）`。缩放项 `fp8_scale_k` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1636)

<a id="rule-668834c7e9582"></a> `BatchDecodeWithPagedKVCacheWrapper.run`。分支 `self.use_tensor_cores；非（self._jit_module is not None）`。缩放项 `fp8_scale_q` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1635)

<a id="rule-861a73aecf321"></a> `BatchDecodeWithPagedKVCacheWrapper.run`。分支 `self.use_tensor_cores；非（self._jit_module is not None）`。缩放项 `fp8_scale_v` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1637)

<a id="rule-aea0c23966765"></a> `BatchDecodeWithPagedKVCacheWrapper.run`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1529)

<a id="rule-73d0f0c4ae3f3"></a> `BatchMLAPagedAttentionWrapper.plan`。数据类型 `_SUPPORTED_MLA_KV_DTYPES` 取 `(torch.float16, torch.bfloat16, torch.float8_e4m3fn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1603)

<a id="rule-a63dab4fe0b39"></a> `BatchMLAPagedAttentionWrapper.run`。分支 `self._backend == 'cutlass'`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1804)

<a id="rule-450a2b591421f"></a> `BatchMLAPagedAttentionWrapper.run`。分支 `非（kv_is_fp8）`。缩放项 `ckv_scale_f` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1896)

<a id="rule-75b3119e6e1ef"></a> `BatchMLAPagedAttentionWrapper.run`。分支 `非（kv_is_fp8）`。缩放项 `kpe_scale_f` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1897)

<a id="rule-b355575a14da2"></a> `BatchPODWithPagedKVCacheWrapper.run`。分支 `rope_scale_d is None`。缩放项 `rope_scale_d` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/pod.py#L1270)

<a id="rule-394555ab518aa"></a> `BatchPODWithPagedKVCacheWrapper.run`。分支 `rope_scale_p is None`。缩放项 `rope_scale_p` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/pod.py#L1222)

<a id="rule-3dd4a32466f34"></a> `BatchPODWithPagedKVCacheWrapper.run`。分支 `sm_scale_d is None`。缩放项 `sm_scale_d` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/pod.py#L1264)

<a id="rule-2d461bde9229b"></a> `BatchPODWithPagedKVCacheWrapper.run`。分支 `sm_scale_p is None`。缩放项 `sm_scale_p` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/pod.py#L1220)

<a id="rule-0c437c7f633d0"></a> `BatchPrefillWithPagedKVCacheWrapper.__init__`。块配置 `self._block_tables` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1734)

<a id="rule-205bbb4ac1915"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。缩放项 `(key_block_scales, value_block_scales)` 取 `_unpack_paged_kv_cache(kv_cache_sf, self._kv_layout) if kv_cache_sf is not None else (None, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2367)

<a id="rule-d3aa22cbb18da"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。分支 `rope_scale is None`。缩放项 `rope_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2402)

<a id="rule-43584d0aea7e7"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(q.size(-1))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2395)

<a id="rule-1a21fb007ef33"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。分支 `非（self._backend == 'cudnn'）；非（self._jit_module is not None）`。缩放项 `fp8_scale_k` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2523)

<a id="rule-4e89a00ce057c"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。分支 `非（self._backend == 'cudnn'）；非（self._jit_module is not None）`。缩放项 `fp8_scale_q` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2522)

<a id="rule-925c71a801846"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。分支 `非（self._backend == 'cudnn'）；非（self._jit_module is not None）`。缩放项 `fp8_scale_v` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2524)

<a id="rule-cd2346e90c8d4"></a> `BatchPrefillWithRaggedKVCacheWrapper.run`。分支 `out is None`。数据类型 `out_dtype` 取 `torch.bfloat16 if q.dtype.itemsize == 1 else q.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3440)

<a id="rule-45cee00770d24"></a> `BatchPrefillWithRaggedKVCacheWrapper.run`。分支 `rope_scale is None`。缩放项 `rope_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3416)

<a id="rule-960dfea40821b"></a> `BatchPrefillWithRaggedKVCacheWrapper.run`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(q.size(-1))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3408)

<a id="rule-d43b6219b29a3"></a> `BeamSearchParams`。块配置 `allowMultiBlockMode` 取 `ALLOW_MULTI_BLOCK_MODE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.h#L265)

<a id="rule-991bb27b80582"></a> `BenchConfig.work_per_cta`。warp 数 `warps` 取 `self.threads // WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L225)

<a id="rule-40a08c111d289"></a> `BenchConfig.work_per_cta`。warp 配置 `redux_warp_inst` 取 `self.iterations * warps * self.ops_per_iter * (self.reduxes_per_op if self.redux else 0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L235)

<a id="rule-47d0d967c3660"></a> `BenchConfig.work_per_cta`。warp 配置 `shfl_warp_inst` 取 `self.iterations * warps * self.ops_per_iter * (self.shuffles_per_op if self.shuffle else 0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L229)

<a id="rule-87aab463c1e0b"></a> `BenchInputs.prepare_public`。几何形状 `shapes_path` 取 `private_dir / 'shapes.json'`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/problem/inputs.py#L252)

<a id="rule-d723d92ff0579"></a> `BenchInputs.private_reference_dir`。几何形状 `shapes_path` 取 `op_dir / 'shapes.json'`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/problem/inputs.py#L178)

<a id="rule-ec313e77c82a6"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_D_QK` 取 `KTraits::NUM_MMA_D_QK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L194)

<a id="rule-45f3d2ebdd810"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_D_VO` 取 `KTraits::NUM_MMA_D_VO`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L195)

<a id="rule-2a0e2a23d8682"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L193)

<a id="rule-c2b77c16a838b"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_Q` 取 `KTraits::NUM_MMA_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L192)

<a id="rule-1d70398b49230"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L207)

<a id="rule-d90d4405a5ec6"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。tile 配置 `CTA_TILE_Q` 取 `KTraits::CTA_TILE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L206)

<a id="rule-8e6b0ce6ce857"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `NUM_WARPS_KV` 取 `KTraits::NUM_WARPS_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L203)

<a id="rule-1d75458b4e88d"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `NUM_WARPS_Q` 取 `KTraits::NUM_WARPS_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L202)

<a id="rule-dbb1e823b8a89"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。步幅 `UPCAST_STRIDE_K` 取 `KTraits::UPCAST_STRIDE_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L199)

<a id="rule-e36ecf1cebadc"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。步幅 `UPCAST_STRIDE_O` 取 `KTraits::UPCAST_STRIDE_O`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L201)

<a id="rule-889d932c30725"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。步幅 `UPCAST_STRIDE_Q` 取 `KTraits::UPCAST_STRIDE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L198)

<a id="rule-03bb2e55c7ee6"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。步幅 `UPCAST_STRIDE_V` 取 `KTraits::UPCAST_STRIDE_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L200)

<a id="rule-7340e655ec67f"></a> `BlockBatchPagedAttentionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。流水级数 `NUM_STAGES` 取 `KTraits::NUM_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L209)

<a id="rule-179f250bb19d5"></a> `BlockBatchReductionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `num_warps` 取 `KTraits::NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L543)

<a id="rule-6e783e0a0057c"></a> `BlockBatchReductionPersistent::Run`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。流水级数 `num_smem_stages` 取 `KTraits::NUM_SMEM_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L547)

<a id="rule-df966e698b865"></a> `BlockExchange`。tile 配置 `TILE_ITEMS` 取 `BLOCK_THREADS * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_exchange.cuh#L129)

<a id="rule-2c1bc62ed32d8"></a> `BlockExchange`。warp 数 `WARPS` 取 `(BLOCK_THREADS + WARP_THREADS - 1) / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_exchange.cuh#L125)

<a id="rule-09f900399c22f"></a> `BlockExchange`。warp 配置 `WARP_TIME_SLICED_ITEMS` 取 `WARP_TIME_SLICED_THREADS * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_exchange.cuh#L135)

<a id="rule-3461b9caec6bf"></a> `BlockExchange`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_exchange.cuh#L123)

<a id="rule-c53c1f4acbaed"></a> `BlockExchange`。线程数 `WARP_THREADS` 取 `detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_exchange.cuh#L124)

<a id="rule-916d2d1a836a6"></a> `BlockExchange`。线程数 `WARP_TIME_SLICED_THREADS` 取 `::cuda::std::min(BLOCK_THREADS, WARP_THREADS)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_exchange.cuh#L134)

<a id="rule-6f4e6f080af2f"></a> `BlockHistogram`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_histogram.cuh#L170)

<a id="rule-3ff05eab3c4cb"></a> `BlockHistogramSort::Composite`。尺寸 `TILE_SIZE` 取 `BLOCK_THREADS * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_histogram_sort.cuh#L146)

<a id="rule-091713967f97d"></a> `BlockHistogramSort::namespace`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_histogram_sort.cuh#L56)

<a id="rule-321f59f6f30ae"></a> `BlockLoad`。线程数 `BlockThreads` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load.cuh#L849)

<a id="rule-7276da5c0c855"></a> `BlockLoadToShared::namespace`。线程数 `block_threads` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load_to_shared.cuh#L66)

<a id="rule-5e29c6d3e3c2d"></a> `BlockMergeSort`。tile 配置 `ITEMS_PER_TILE` 取 `ItemsPerThread * BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_merge_sort.cuh#L789)

<a id="rule-6dd93c3d89eb3"></a> `BlockMergeSort`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_merge_sort.cuh#L788)

<a id="rule-8846aea97d47b"></a> `BlockMergeSortStrategy`。tile 配置 `ITEMS_PER_TILE` 取 `ItemsPerThread * NumThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_merge_sort.cuh#L180)

<a id="rule-69daa7303410b"></a> `BlockMergeSortStrategy::Sort`。线程布局 `first_thread_idx_in_thread_group_being_merged` 取 `~mask & linear_tid`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_merge_sort.cuh#L449)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
