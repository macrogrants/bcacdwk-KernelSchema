# PORTABLE · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-985e791abfdfa"></a> 入口要求 `!paged_KV &#124;&#124; page_block_size % 128 == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L328)

<a id="rule-6ff1aad0ee123"></a> 入口要求 `alibi_slopes.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L258)

<a id="rule-08c8a2b483b77"></a> 入口要求 `attn_bias.device() == Q.device()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L399)

<a id="rule-eef5a0c6b363d"></a> 入口要求 `attn_bias.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L397)

<a id="rule-6a37f677aa58b"></a> 入口要求 `attn_bias.stride(3) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L412)

<a id="rule-33de8126815d7"></a> 入口要求 `bias.dtype() == input.dtype()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L110)

<a id="rule-25da6d0dbcf9f"></a> 入口要求 `bias.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L111)

<a id="rule-d27a337119ed0"></a> 入口要求 `bias_type == torch::kFloat32 &#124;&#124; bias_type == Q.scalar_type()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L426)

<a id="rule-a1b86da157fdd"></a> 入口要求 `block_table.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L37)

<a id="rule-8bae3bfa8d1c4"></a> 入口要求 `block_table.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L314)

<a id="rule-3fad13ef7d8ce"></a> 入口要求 `block_table.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L51)

<a id="rule-e6492035a6816"></a> 入口要求 `block_table.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L315)

<a id="rule-8237530c45ccc"></a> 入口要求 `cache_batch_idx.scalar_type() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L474)

<a id="rule-e171f6b679dea"></a> 入口要求 `d_output.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L49)

<a id="rule-76dd57737b02d"></a> 入口要求 `d_output.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L166)

<a id="rule-4efe6a298fcde"></a> 入口要求 `false` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L28)

<a id="rule-9029c39ae5d75"></a> 入口要求 `false` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L184)

<a id="rule-13305072b3fa9"></a> 入口要求 `false` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L216)

<a id="rule-799ef327e0787"></a> 入口要求 `input.dtype() == d_output.dtype()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L47)

<a id="rule-36af4d6501add"></a> 入口要求 `input.dtype() == torch::kFloat16 &#124;&#124; input.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L46)

<a id="rule-5cff16c2902e4"></a> 入口要求 `input.dtype() == torch::kFloat16 &#124;&#124; input.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L100)

<a id="rule-10cdd770ec0dd"></a> 入口要求 `input.dtype() == weight.dtype()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L101)

<a id="rule-9acee08478aa0"></a> 入口要求 `input.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L48)

<a id="rule-30bce439106fb"></a> 入口要求 `input.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L102)

<a id="rule-9a66cdccc5de4"></a> 入口要求 `is_gelu ? (pre_act.dtype() == weight.dtype()) : (pre_act.dtype() == torch::kUInt8)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L164)

<a id="rule-1c26310e2786f"></a> 入口要求 `k.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L422)

<a id="rule-e5a206460dcf9"></a> 入口要求 `k.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L425)

<a id="rule-e7dbbc5a1998e"></a> 入口要求 `kcache.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L35)

<a id="rule-1fb00cf4cc1ae"></a> 入口要求 `kcache.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L298)

<a id="rule-59762549182f3"></a> 入口要求 `kcache.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L49)

<a id="rule-c51b50da9d4d7"></a> 入口要求 `kcache.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L305)

<a id="rule-a74bf4a8c8425"></a> 入口要求 `out.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L393)

<a id="rule-e9568a020f811"></a> 入口要求 `out.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L395)

<a id="rule-7b5138254dafa"></a> 入口要求 `page_block_size == 64` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L67)

<a id="rule-b6ec6571c9a4a"></a> 入口要求 `pre_act.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L167)

<a id="rule-6dee0b8d85a98"></a> 入口要求 `q.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L48)

<a id="rule-75442dcd903bf"></a> 入口要求 `q.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L304)

<a id="rule-ba3b3fe5cabe7"></a> 入口要求 `q_dtype == torch::kBFloat16 &#124;&#124; q_dtype == torch::kHalf` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L33)

<a id="rule-dcb97ec3b10ba"></a> 入口要求 `q_dtype == torch::kFloat16 &#124;&#124; q_dtype == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L295)

<a id="rule-3e85d24308e8d"></a> 入口要求 `rotary_cos.scalar_type() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L459)

<a id="rule-b2fd88e61fa66"></a> 入口要求 `rotary_sin.scalar_type() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L466)

<a id="rule-e9acdd8a5ffa8"></a> 入口要求 `seqlens_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L36)

<a id="rule-a9566a734ff3c"></a> 入口要求 `seqlens_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L441)

<a id="rule-7aff45656e84d"></a> 入口要求 `v.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L423)

<a id="rule-5abe8ae7ac715"></a> 入口要求 `v.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L426)

<a id="rule-959f4ce5e1b04"></a> 入口要求 `vcache.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L299)

<a id="rule-c8df4aefd4125"></a> 入口要求 `vcache.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L306)

<a id="rule-10c0e126b6ac7"></a> 入口要求 `weight.dtype() == d_output.dtype()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L163)

<a id="rule-4985db5a0d902"></a> 入口要求 `weight.dtype() == torch::kFloat16 &#124;&#124; weight.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L162)

<a id="rule-d0e57c6aa5b2b"></a> 入口要求 `weight.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L103)

<a id="rule-3ac512a56e205"></a> 入口要求 `weight.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L165)

<a id="rule-2f817ddd38ae3"></a> `gdn_decode_bf16_state`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2705)

<a id="rule-057b35f131b0a"></a> `test_cross_entropy`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L8)

<a id="rule-25a4ae7c84b46"></a> `test_cross_entropy_parallel`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy_parallel.py#L11)

<a id="rule-cc21b9d7e629c"></a> `test_gpt_parallel`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_parallel.py#L17)

<a id="rule-7cbca2d463a17"></a> `test_block_parallel`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_block_parallel.py#L18)

<a id="rule-e3593fc87ac26"></a> `test_embedding_parallel`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_embedding_parallel.py#L12)

<a id="rule-5bebd64d3ca57"></a> `test_mha_parallel`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mha_parallel.py#L13)

<a id="rule-c32703b8d4b69"></a> `test_mlp_parallel`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mlp_parallel.py#L11)

<a id="rule-ea6a51a381ddb"></a> `test_dropout_layer_norm`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L27)

<a id="rule-eb39d471e29a7"></a> `test_fused_dense_parallel`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L12)

<a id="rule-f1fbe921e2055"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L23)

<a id="rule-2aea3a2af1585"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L24)

<a id="rule-ef09db7821377"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L25)

<a id="rule-908d69905740d"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L26)

<a id="rule-3dc980fc9c85a"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L23)

<a id="rule-617338209271b"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L24)

<a id="rule-c1052ffdadda6"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L25)

<a id="rule-122498b6c91df"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L26)

<a id="rule-ba7be442e6752"></a> `test_rotary`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L15)

<a id="rule-a18010621a1b3"></a> `conv3x_emitter`。抛出 `ImportError` 的分支条件为 （`hasattr(builtins, 'CUTLASS_IGNORE_PACKAGE')`） 且 （`CUTLASS_IGNORE_PACKAGE` 等于 `True`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv3x_emitter.py#L46)

<a id="rule-1313489c9907d"></a> `conv3x_emitter`。抛出 `ImportError` 的分支条件为 （`hasattr(builtins, 'CUTLASS_IGNORE_PACKAGE')`） 且 （`CUTLASS_IGNORE_PACKAGE` 等于 `True`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/conv3x_emitter.py#L46)

<a id="rule-45041b89baab4"></a> `conv3x_emitter`。抛出 `ImportError` 的分支条件为 （`hasattr(builtins, 'CUTLASS_IGNORE_PACKAGE')`） 且 （`CUTLASS_IGNORE_PACKAGE` 等于 `True`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv3x_emitter.py#L46)

<a id="rule-690791b29ac0b"></a> `gemm_operation`。抛出 `ImportError` 的分支条件为 （`hasattr(builtins, 'CUTLASS_IGNORE_PACKAGE')`） 且 （`CUTLASS_IGNORE_PACKAGE` 等于 `True`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L48)

<a id="rule-ca8329733e7a9"></a> `gemm_operation`。抛出 `ImportError` 的分支条件为 （`hasattr(builtins, 'CUTLASS_IGNORE_PACKAGE')`） 且 （`CUTLASS_IGNORE_PACKAGE` 等于 `True`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L48)

<a id="rule-e86847e0fc507"></a> `gemm_operation`。抛出 `ImportError` 的分支条件为 （`hasattr(builtins, 'CUTLASS_IGNORE_PACKAGE')`） 且 （`CUTLASS_IGNORE_PACKAGE` 等于 `True`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L48)

<a id="rule-d54626942899d"></a> `gemm_operation`。抛出 `ImportError` 的分支条件为 （`hasattr(builtins, 'CUTLASS_IGNORE_PACKAGE')`） 且 （`CUTLASS_IGNORE_PACKAGE` 等于 `True`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L48)

<a id="rule-4071fcb11ef22"></a> `setup`。抛出 `RuntimeError` 的分支条件为 `(非（not SKIP_CUDA_BUILD and (not IS_ROCM)）) and (not SKIP_CUDA_BUILD and IS_ROCM) and (ROCM_BACKEND == 'ck') and (非（archs != ['native']）) and (not gcn_arch)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L429)

<a id="rule-eb9352716b220"></a> `setup`。抛出 `RuntimeError` 的分支条件为 `(非（not SKIP_CUDA_BUILD and (not IS_ROCM)）) and (not SKIP_CUDA_BUILD and IS_ROCM) and (ROCM_BACKEND == 'ck') and (非（archs != ['native']）) and (not gcn_arch)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L420)

<a id="rule-735d3a8ffdd91"></a> `setup`。抛出 `RuntimeError` 的分支条件为 `(非（not SKIP_CUDA_BUILD and (not IS_ROCM)）) and (not SKIP_CUDA_BUILD and IS_ROCM) and (ROCM_BACKEND == 'ck') and (非（archs != ['native']）) and (not torch.cuda.is_available())`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L422)

<a id="rule-f92cd6b457ec5"></a> `setup`。抛出 `RuntimeError` 的分支条件为 `(非（not SKIP_CUDA_BUILD and (not IS_ROCM)）) and (not SKIP_CUDA_BUILD and IS_ROCM) and (ROCM_BACKEND == 'ck') and (非（archs != ['native']）) and (not torch.cuda.is_available())`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L413)

<a id="rule-d527e1ff32521"></a> `setup`。抛出 `RuntimeError` 的分支条件为 （（以下条件不成立（`SKIP_CUDA_BUILD`）） 且 （以下条件不成立（`IS_ROCM`））） 且 （`CUDA_HOME` 对象不同于 `None`） 且 （`bare_metal_version` 小于 `Version('11.7')`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L261)

<a id="rule-68ad38e5d22bd"></a> `setup`。抛出 `RuntimeError` 的分支条件为 （（以下条件不成立（`SKIP_CUDA_BUILD`）） 且 （以下条件不成立（`IS_ROCM`））） 且 （`CUDA_HOME` 对象不同于 `None`） 且 （`bare_metal_version` 小于 `Version('11.7')`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L260)

<a id="rule-21468e06ca5c0"></a> `gemm_base`。抛出 `既有异常` 的分支条件为 以下条件不成立（`is_lib_missing`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L95)

<a id="rule-7fede362fcad5"></a> `test_norm`。断言要求 `(_OVERFLOW_M - 1) * _OVERFLOW_H` 大于 `2 ** 31`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L488)

<a id="rule-3d7d65e39b7cc"></a> `test_ptx_umma_ws`。断言要求 `IDESC_F16_M64_N128` 等于 `69272720`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L89)

<a id="rule-396eb4afbfde1"></a> `test_ptx_umma_ws`。断言要求 `IDESC_F16_M64_N64` 等于 `68224144`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L83)

<a id="rule-a027a4b4e6709"></a> `test_ptx_umma_masked`。断言要求 `IDESC_M64_N64` 等于 `68225296`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L62)

<a id="rule-48109eb6c816f"></a> `test_ptx_umma_ws`。断言要求 `IDESC_TF32_M64_N64` 等于 `68225296`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L77)

<a id="rule-0d1faf3f6bc77"></a> `test_decode_pretranspose_noncontiguous_pool`。断言要求 `_BF16_OVERFLOW_POOL_IDX` 等于 `4096`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L326)

<a id="rule-935d17ace1bb2"></a> `gemm`。断言要求 `args.k % alignment` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L68)

<a id="rule-7071a97c34421"></a> `gemm`。断言要求 `args.k % alignment` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L68)

<a id="rule-371a524f52698"></a> `gemm`。断言要求 `args.m % alignment` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L66)

<a id="rule-3f5b7c8108c93"></a> `gemm`。断言要求 `args.m % alignment` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L66)

<a id="rule-77ec8cbe2470f"></a> `gemm`。断言要求 `args.n % alignment` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L67)

<a id="rule-7b11357f23073"></a> `gemm`。断言要求 `args.n % alignment` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L67)

<a id="rule-df68437beb8b8"></a> `conv2d`。断言要求 `cc` 至少为 `70`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/conv2d.py#L71)

<a id="rule-2607506635f92"></a> `conv2d`。断言要求 `cc` 至少为 `70`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/conv2d.py#L71)

<a id="rule-1d7994006faa5"></a> `gemm`。断言要求 `cc` 至少为 `70`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L63)

<a id="rule-f28a6384479e7"></a> `gemm`。断言要求 `cc` 至少为 `70`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L63)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
