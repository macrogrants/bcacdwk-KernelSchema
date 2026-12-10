# PORTABLE · 内核配置如何取值（130）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3f8f1833070c6"></a> `test_zero_state`。缩放项 `decay_scales` 取 `0.3 * torch.ones(H, device='cuda', dtype=torch.float32)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L180)

<a id="rule-5acddf67541cf"></a> `test_zero_state`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L179)

<a id="rule-976c02a1dab5c"></a> `tgv_gemm_sm100`。数据类型 `dtype_str` 取 `'bf16' if a.dtype == torch.bfloat16 else 'fp16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1622)

<a id="rule-dac5d110ec5af"></a> `thread_block_tile`。参与组或分组 `is_warp_group_v` 取 `false`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/group_traits.h#L52)

<a id="rule-3212f86e49b33"></a> `thread_block_tile`。线程布局 `is_thread_block_group_v` 取 `false`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/group_traits.h#L44)

<a id="rule-f1fdb907dbbe4"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L265)

<a id="rule-dba5313adf716"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L311)

<a id="rule-a4d73412c6657"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L396)

<a id="rule-4ed7744b61b5b"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L442)

<a id="rule-cbd2688d63932"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L527)

<a id="rule-e1db3e58b9f1d"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L573)

<a id="rule-f83deddb1fa0d"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L265)

<a id="rule-61cbc2b58146a"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L311)

<a id="rule-97eb54dad9b62"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L396)

<a id="rule-40d6538f9936b"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L442)

<a id="rule-71f908e00effa"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L527)

<a id="rule-7a28fcc7703d5"></a> `threadblock`。线程布局 `THREAD_K` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L573)

<a id="rule-12636233618d5"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L280)

<a id="rule-7628305babf52"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L295)

<a id="rule-685aba40ae71e"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L343)

<a id="rule-da9d0678ad067"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L359)

<a id="rule-13341d67c5db0"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L375)

<a id="rule-5dba3fe6d4e6c"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L411)

<a id="rule-d8c975ff23cd2"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L426)

<a id="rule-ae21feb931c65"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L474)

<a id="rule-76de4133e2389"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L490)

<a id="rule-1443096b7352e"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L506)

<a id="rule-a0673a40d88e9"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L542)

<a id="rule-b528cf6a8b24f"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L557)

<a id="rule-4ecfc0b32a9e0"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L605)

<a id="rule-9fc33a55c8470"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L621)

<a id="rule-6355b2965d656"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L637)

<a id="rule-386eaed68fcbb"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L280)

<a id="rule-f3746574d2a66"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L295)

<a id="rule-224cfc0d55b01"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L343)

<a id="rule-2ba48bd4f5f63"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L359)

<a id="rule-0e9e85a3c876f"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L375)

<a id="rule-8eb3d2aa5cd5d"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L411)

<a id="rule-8ea6691bbe1b3"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L426)

<a id="rule-4abf7bfd4c7ca"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L474)

<a id="rule-4f6e50a8f0058"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L490)

<a id="rule-b257ae4d75a5c"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L506)

<a id="rule-68d5c94774620"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L542)

<a id="rule-7c19abc97ac4d"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L557)

<a id="rule-8a4491423fdd9"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L605)

<a id="rule-356865552e69b"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L621)

<a id="rule-af3623c8c0f97"></a> `threadblock`。线程布局 `THREAD_K` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L637)

<a id="rule-92f49c3ee5e4a"></a> `threadblock`。线程布局 `THREAD_K` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L327)

<a id="rule-e5645b4002034"></a> `threadblock`。线程布局 `THREAD_K` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L458)

<a id="rule-02437ac6994e4"></a> `threadblock`。线程布局 `THREAD_K` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L589)

<a id="rule-2eb26d2b2e59c"></a> `threadblock`。线程布局 `THREAD_K` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L327)

<a id="rule-28cd4e325c2f6"></a> `threadblock`。线程布局 `THREAD_K` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L458)

<a id="rule-0abde19998e97"></a> `threadblock`。线程布局 `THREAD_K` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L589)

<a id="rule-f59f545450806"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L294)

<a id="rule-a55c5ba9c58e9"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L342)

<a id="rule-7570d4c0ef16a"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L374)

<a id="rule-3f25a28668ee5"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L425)

<a id="rule-9cd3c25790bdd"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L473)

<a id="rule-c9c43be73a7bb"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L505)

<a id="rule-524709620b045"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L556)

<a id="rule-b38cae938b189"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L604)

<a id="rule-6e7820f2368fb"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L636)

<a id="rule-0959437887de8"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L294)

<a id="rule-335d79614724f"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L342)

<a id="rule-0e947d5dd865e"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L374)

<a id="rule-a9ff40317e15a"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L425)

<a id="rule-5ef428964d72d"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L473)

<a id="rule-9ff0b357b7c68"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L505)

<a id="rule-3333d2b693837"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L556)

<a id="rule-f6e8fa7534a4e"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L604)

<a id="rule-b203009cff351"></a> `threadblock`。线程布局 `THREAD_N` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L636)

<a id="rule-97ed673c9d6a0"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L264)

<a id="rule-3fc895f0dca59"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L310)

<a id="rule-4d4e70a4669ca"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L326)

<a id="rule-3b0427e039101"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L358)

<a id="rule-56f9dda5c87c0"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L395)

<a id="rule-0845edcf5de1a"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L441)

<a id="rule-50718c67db8c0"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L457)

<a id="rule-6ce92eb0d8f24"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L489)

<a id="rule-39f4877020ed8"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L526)

<a id="rule-ddc839b12cfab"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L572)

<a id="rule-7024c8be767a5"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L588)

<a id="rule-51d8c1e384231"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L620)

<a id="rule-2459bd0f476a4"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L264)

<a id="rule-4c982c8ae62a8"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L310)

<a id="rule-9fb3ba6cd59fd"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L326)

<a id="rule-ee29a2a2655bd"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L358)

<a id="rule-2222c3f943216"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L395)

<a id="rule-d3defc4d97cfb"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L441)

<a id="rule-ad9dc4248cb5a"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L457)

<a id="rule-2a5dccff52984"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L489)

<a id="rule-e2418bd2386e9"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L526)

<a id="rule-45e08b460b701"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L572)

<a id="rule-716b1d65431ed"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L588)

<a id="rule-e83a6d3babec1"></a> `threadblock`。线程布局 `THREAD_N` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L620)

<a id="rule-e8915ef14b70b"></a> `threadblock`。线程布局 `THREAD_N` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L279)

<a id="rule-7169e998cc4d2"></a> `threadblock`。线程布局 `THREAD_N` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L410)

<a id="rule-8fed291cdc63f"></a> `threadblock`。线程布局 `THREAD_N` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L541)

<a id="rule-9a7e9346834ab"></a> `threadblock`。线程布局 `THREAD_N` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L279)

<a id="rule-4ec2fe11ca31c"></a> `threadblock`。线程布局 `THREAD_N` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L410)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
