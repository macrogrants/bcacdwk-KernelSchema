# PORTABLE · 输入与测试条件（27）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-56d90ce3c47f8"></a> 入口要求 `alibi_slopes.dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L338)

<a id="rule-d7e94634f2711"></a> 入口要求 `alibi_slopes.dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L338)

<a id="rule-7d23089263638"></a> 入口要求 `alibi_slopes.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L340)

<a id="rule-10155a9ea37fa"></a> 入口要求 `alibi_slopes.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L340)

<a id="rule-e6501bef27c88"></a> 入口要求 `kv.dtype() == torch::kFloat8_e4m3fn &#124;&#124; kv.dtype() == torch::kInt8 &#124;&#124; kv.dtype() == torch::kUInt8` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L260)

<a id="rule-cbe794d0b4b61"></a> 入口要求 `kv.stride(1) == bytes_per_token` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L301)

<a id="rule-f3ade857b093a"></a> 入口要求 `false` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L380)

<a id="rule-eaf7c9f7aac01"></a> 入口要求 `extra_kv->dtype() == torch::kFloat8_e4m3fn &#124;&#124; extra_kv->dtype() == torch::kInt8 &#124;&#124; extra_kv->dtype() == torch::kUInt8` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L262)

<a id="rule-14d358a5d4747"></a> 入口要求 `extra_kv->stride(1) == bytes_per_token` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L303)

<a id="rule-8e1eb3b16a0c2"></a> 入口要求 `is_sm90a &#124;&#124; is_sm100f` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_fwd.h#L115)

<a id="rule-f4819eaccf4c4"></a> 入口要求 `false` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_fwd.h#L239)

<a id="rule-edb3bcf6fcba3"></a> 入口要求 `kflat.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L161)

<a id="rule-b05d7dd83aafd"></a> 入口要求 `kv_seq_lens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L164)

<a id="rule-2b85373a4d028"></a> 入口要求 `kv_seq_lens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L167)

<a id="rule-d30e83d09b05f"></a> 入口要求 `q_seq_lens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L163)

<a id="rule-196f6783b85d9"></a> 入口要求 `qflat.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L160)

<a id="rule-4d2115f0ab3ed"></a> 入口要求 `stem_block_size == 128 && stem_stride == 16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L165)

<a id="rule-7412644cc7079"></a> 入口要求 `vbias.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L162)

<a id="rule-4578bc46fb447"></a> 入口要求 `(kscale.dtype().itemsize() == 4 &#124;&#124; kscale.dtype().itemsize() == 1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L35)

<a id="rule-aa7fa08b6b724"></a> 入口要求 `(quant_type == 0 &#124;&#124; quant_type == 1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L34)

<a id="rule-0218a0428e211"></a> 入口要求 `block_size == 32 &#124;&#124; block_size == 64` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L43)

<a id="rule-3a865572d765f"></a> 入口要求 `kcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L28)

<a id="rule-ea546a8c5f18d"></a> 入口要求 `kscale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L30)

<a id="rule-d8bce940e8bd8"></a> 入口要求 `kv_indices.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L32)

<a id="rule-c3929a15f4808"></a> 入口要求 `kv_seq_lens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L33)

<a id="rule-fb8e4ac5f8186"></a> 入口要求 `stem_block_size == 128 && stem_stride == 16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L37)

<a id="rule-1e8d0f5e84e4d"></a> 入口要求 `vcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L29)

<a id="rule-c507b0ca438ae"></a> 入口要求 `vscale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L31)

<a id="rule-5314636d09f7a"></a> 入口要求 `cu_seqlens_q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L123)

<a id="rule-94ad43625d330"></a> 入口要求 `q_fp8.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L119)

<a id="rule-1cb3da52e80a5"></a> 入口要求 `q_seq_lens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L122)

<a id="rule-7857812340a7a"></a> 入口要求 `qscale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L121)

<a id="rule-533c88b637270"></a> 入口要求 `qscale.dim() == 3` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L133)

<a id="rule-fa87a89ac4fb2"></a> 入口要求 `stem_block_size == 128 && stem_stride == 16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L124)

<a id="rule-164d9eb22b326"></a> 入口要求 `block_logits.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L229)

<a id="rule-bca19841e9dd4"></a> 入口要求 `block_logits.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L233)

<a id="rule-cc8d9a6727bc2"></a> 入口要求 `block_logits.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L234)

<a id="rule-363cfa5bc9f0e"></a> 入口要求 `kv_seq_lens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L231)

<a id="rule-35e426df07102"></a> 入口要求 `kv_seq_lens.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L237)

<a id="rule-528bcef90c460"></a> 入口要求 `num_prompt_tokens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L232)

<a id="rule-d33fb5e92a2b1"></a> 入口要求 `num_prompt_tokens.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L239)

<a id="rule-69568e9043edb"></a> 入口要求 `q_seq_lens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L230)

<a id="rule-f2a8b5493a483"></a> 入口要求 `q_seq_lens.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L235)

<a id="rule-3363b966ded71"></a> 测试要求 `capacity` 等于 `referece_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L119)

<a id="rule-3f01f38b5c0fd"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L119)

<a id="rule-1b63e49f84260"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L119)

<a id="rule-4cd7d03f12ae9"></a> 测试要求 `packed_stride` 等于 `cutlass::layout::TensorNHWC::Stride({ w_size, w_size * h_size, w_size * h_size * c_size })`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L124)

<a id="rule-7a8ab9c24f663"></a> 测试要求 `packed_stride` 等于 `cutlass::layout::TensorNHWC::Stride({ w_size, w_size * h_size, w_size * h_size * c_size })`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L124)

<a id="rule-049e299d8482f"></a> 测试要求 `packed_stride` 等于 `cutlass::layout::TensorNHWC::Stride({ w_size, w_size * h_size, w_size * h_size * c_size })`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L124)

<a id="rule-be8285764ed43"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L106)

<a id="rule-e670434540230"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L106)

<a id="rule-d297cd7105f86"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L106)

<a id="rule-fba84447a2fb5"></a> 测试要求 `stride` 等于 `tensor_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L114)

<a id="rule-f436f65cd675b"></a> 测试要求 `stride` 等于 `tensor_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L114)

<a id="rule-40e3e1662cbd3"></a> 测试要求 `stride` 等于 `tensor_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L114)

<a id="rule-a23921511ca9f"></a> 测试要求 `capacity` 等于 `referece_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L76)

<a id="rule-1f680240a88df"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L76)

<a id="rule-e2500f94a8d05"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L76)

<a id="rule-298da5cc1f6fe"></a> 测试要求 `packed_stride` 等于 `cutlass::layout::TensorNHWC::Stride({ c_size, w_size * c_size, h_size * w_size * c_size })`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L81)

<a id="rule-ffe0bdfc5e7c7"></a> 测试要求 `packed_stride` 等于 `cutlass::layout::TensorNHWC::Stride({ c_size, w_size * c_size, h_size * w_size * c_size })`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L81)

<a id="rule-4a41ae19ff550"></a> 测试要求 `packed_stride` 等于 `cutlass::layout::TensorNHWC::Stride({ c_size, w_size * c_size, h_size * w_size * c_size })`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L81)

<a id="rule-5179155d8d577"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L63)

<a id="rule-af9d4b4dd256e"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L63)

<a id="rule-bb827430e0164"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L63)

<a id="rule-34c17729cc68e"></a> 测试要求 `stride` 等于 `tensor_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L71)

<a id="rule-172a27d8c561d"></a> 测试要求 `stride` 等于 `tensor_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L71)

<a id="rule-994a409459349"></a> 测试要求 `stride` 等于 `tensor_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L71)

<a id="rule-5aac5dd3f0b35"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L92)

<a id="rule-6caa0c4b7fd6e"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L92)

<a id="rule-22b36e88b0594"></a> 测试要求 `column_major.stride()[0]` 等于 `ldm`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L87)

<a id="rule-2030f2741483c"></a> 测试要求 `column_major.stride()[0]` 等于 `ldm`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L87)

<a id="rule-a1e1fb093b061"></a> 测试要求 `packed.stride()[0]` 等于 `row_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L97)

<a id="rule-d96678e6491c3"></a> 测试要求 `packed.stride()[0]` 等于 `row_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L97)

<a id="rule-f5b43871138b5"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L82)

<a id="rule-7300613b8416c"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L82)

<a id="rule-b5e0bede6d472"></a> 测试要求 `matrix_coord.column()` 等于 `column`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L46)

<a id="rule-81c42cc1b65e7"></a> 测试要求 `matrix_coord.column()` 等于 `column`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L46)

<a id="rule-3cd6f2a822612"></a> 测试要求 `matrix_coord.row()` 等于 `row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L45)

<a id="rule-ddf206f32e0e0"></a> 测试要求 `matrix_coord.row()` 等于 `row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L45)

<a id="rule-984d751e9b364"></a> 测试要求 `matrix_coord_c.column()` 等于 `column_a + column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L61)

<a id="rule-2ce71f7e96077"></a> 测试要求 `matrix_coord_c.column()` 等于 `column_a + column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L61)

<a id="rule-25a92df6e20fc"></a> 测试要求 `matrix_coord_c.row()` 等于 `row_a + row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L60)

<a id="rule-e29f3067a52ca"></a> 测试要求 `matrix_coord_c.row()` 等于 `row_a + row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L60)

<a id="rule-35b0b46abfe07"></a> 测试要求 `matrix_coord_a.column()` 等于 `column_a + column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L121)

<a id="rule-4ff8ab12dbbec"></a> 测试要求 `matrix_coord_a.column()` 等于 `column_a + column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L121)

<a id="rule-c186f3555da1f"></a> 测试要求 `matrix_coord_a.row()` 等于 `row_a + row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L120)

<a id="rule-aa68f68ba1037"></a> 测试要求 `matrix_coord_a.row()` 等于 `row_a + row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L120)

<a id="rule-de2c9f459b940"></a> 测试要求 `matrix_coord_c.column()` 等于 `column_a / column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L106)

<a id="rule-5227ebd3c3254"></a> 测试要求 `matrix_coord_c.column()` 等于 `column_a / column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L106)

<a id="rule-9d6343fd7a1f6"></a> 测试要求 `matrix_coord_c.row()` 等于 `row_a / row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L105)

<a id="rule-702c4bd9e501e"></a> 测试要求 `matrix_coord_c.row()` 等于 `row_a / row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L105)

<a id="rule-9236ed4a6c8e3"></a> 测试要求 `matrix_coord_a.column()` 等于 `column_a / column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L166)

<a id="rule-acc7a24ee5b07"></a> 测试要求 `matrix_coord_a.column()` 等于 `column_a / column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L166)

<a id="rule-934d48c74e33f"></a> 测试要求 `matrix_coord_a.row()` 等于 `row_a / row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L165)

<a id="rule-3efda01526fbe"></a> 测试要求 `matrix_coord_a.row()` 等于 `row_a / row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L165)

<a id="rule-9db265ac4c0f7"></a> 测试要求 `matrix_coord_c.column()` 等于 `column_a * column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L91)

<a id="rule-b9ad29837281a"></a> 测试要求 `matrix_coord_c.column()` 等于 `column_a * column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L91)

<a id="rule-84962d58eb691"></a> 测试要求 `matrix_coord_c.row()` 等于 `row_a * row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L90)

<a id="rule-c2ac41c0363e3"></a> 测试要求 `matrix_coord_c.row()` 等于 `row_a * row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L90)

<a id="rule-4e94116d5e399"></a> 测试要求 `matrix_coord_a.column()` 等于 `column_a * column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L151)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
