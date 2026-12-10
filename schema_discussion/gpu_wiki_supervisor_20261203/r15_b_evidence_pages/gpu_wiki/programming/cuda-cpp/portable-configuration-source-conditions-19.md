# PORTABLE · 内核配置如何取值（19）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3a5ac8848c51f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L167)

<a id="rule-ba0b47d665750"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L201)

<a id="rule-d84aadd1d5f27"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L235)

<a id="rule-f13f985b3163d"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L280)

<a id="rule-8515cee4ec688"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L303)

<a id="rule-a3c0f60bfea4f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L44)

<a id="rule-8a5a64cdf25b4"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L59)

<a id="rule-f061b1bf9c647"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L74)

<a id="rule-df55e992536d9"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L88)

<a id="rule-ce3bbad36d94f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L102)

<a id="rule-41c02452f6e61"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L143)

<a id="rule-4cd3617594601"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L167)

<a id="rule-e02d71a202ec9"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L201)

<a id="rule-3249cf9f887a7"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L235)

<a id="rule-75de2fe8e152f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L280)

<a id="rule-b5666926513c7"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L303)

<a id="rule-d6caaa6189112"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L265)

<a id="rule-65026ea6d9f16"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L295)

<a id="rule-bf20d93e8e392"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L326)

<a id="rule-4e0a0164864d8"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L265)

<a id="rule-9caebdc02a85b"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L295)

<a id="rule-3e64cfe1fdefa"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L326)

<a id="rule-9c868a5667ee4"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L265)

<a id="rule-0ab7fde7c3670"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L295)

<a id="rule-015606340d318"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L326)

<a id="rule-127547011f93c"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L265)

<a id="rule-765d5898223fd"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L295)

<a id="rule-d78cb2dfa5e23"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L326)

<a id="rule-802077f08b462"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L117)

<a id="rule-ca43798e7497f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L117)

<a id="rule-05f509dd95967"></a> `memcpy_async_block.pass`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/memcpy_async_block.pass.cpp#L25)

<a id="rule-3ce7a1eec0add"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L398)

<a id="rule-99fa2fab271be"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L416)

<a id="rule-2f346cdac5a68"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L438)

<a id="rule-6a487c2a2ad2e"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L398)

<a id="rule-f55aab3b358a3"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L416)

<a id="rule-6d7ecc762917c"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L438)

<a id="rule-bf5b158c9b3cb"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L398)

<a id="rule-00b86b1a4c4fb"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L416)

<a id="rule-437652cc1b3c2"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L438)

<a id="rule-7cefed5dc77b7"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L398)

<a id="rule-0aab0346813c0"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L416)

<a id="rule-c83f26f8d9c36"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L438)

<a id="rule-ae8d21d1967a3"></a> `catch2_test_block_adjacent_difference`。线程布局 `thread_offset` 取 `static_cast<int>(threadIdx.x) * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_adjacent_difference.cu#L19)

<a id="rule-00cf1c9c3bc8c"></a> `block_load`。线程布局 `vectors_per_thread` 取 `total_words / vector_size`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load.cuh#L200)

<a id="rule-8ec1de8e437f0"></a> `global_memory_coalescing`。线程数 `BLOCK_PERM_THREADS` 取 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L323)

<a id="rule-0151e685ad858"></a> `launch_histogram`。线程数 `BLOCK_THREADS` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/launch_histogram.cu#L74)

<a id="rule-07147cfb103b9"></a> `launch_scan`。线程数 `BLOCK_THREADS` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/launch_scan.cu#L69)

<a id="rule-6f0b246a1e709"></a> `example_iket_trace`。线程数 `BLOCK_THREADS` 取 `64`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/examples/example_iket_trace.py#L20)

<a id="rule-504a0d4f6023a"></a> `fp4_kv_quantization`。线程数 `CVT_NUM_THREADS_PER_SF` 取 `SF_VEC_SIZE / CVT_ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_quantization.cu#L92)

<a id="rule-f98f6e0975b87"></a> `gdn_decode_bf16_state`。线程数 `MTP_NUM_THREADS` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L100)

<a id="rule-1d76e086d32d9"></a> `threads_multiple_graphs`。线程数 `NTHREADS` 取 `8`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/threads_multiple_graphs.cu#L47)

<a id="rule-d629cb75bda4f"></a> `la_decode`。线程数 `NUM_THREADS_BIG` 取 `256`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L63)

<a id="rule-4a3fb22f88c91"></a> `gdn_decode_nontranspose`。线程数 `NUM_THREADS_LARGE_NT` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L43)

<a id="rule-379c3679a4684"></a> `kda_decode`。线程数 `NUM_THREADS_LARGE` 取 `256`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L59)

<a id="rule-90d7756e12aa1"></a> `gdn_decode_mtp`。线程数 `NUM_THREADS_MTP` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L61)

<a id="rule-d6d3273645d44"></a> `gdn_decode_nontranspose`。线程数 `NUM_THREADS_NT` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L41)

<a id="rule-d8a62bd685480"></a> `histogram`。线程数 `NUM_THREADS_PER_BLOCK` 取 `256 / (n_elements)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/histogram/histogram.cu#L63)

<a id="rule-2efccb520174d"></a> `la_decode`。线程数 `NUM_THREADS_SMALL` 取 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L64)

<a id="rule-2f65718453a74"></a> `kda_decode`。线程数 `NUM_THREADS` 取 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L52)

<a id="rule-c76bc132cafa3"></a> `gdn_decode_pretranspose`。线程数 `NUM_THREADS` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L39)

<a id="rule-fe73255693cc8"></a> `hgemv`。线程数 `NUM_THREADS` 取 `128`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.cu#L188)

<a id="rule-f56ff7aba0433"></a> `sgemv`。线程数 `NUM_THREADS` 取 `128`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.cu#L186)

<a id="rule-188db9b125360"></a> `gdn_decode_bf16_state`。线程数 `NUM_THREADS` 取 `NUM_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L110)

<a id="rule-80f9cf897325c"></a> `hgemv_cute`。线程数 `NumThreads` 取 `NWarpPerBlock * 32`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L23)

<a id="rule-5c35714b6ca98"></a> `ln_utils`。线程数 `THREADS_PER_WARP` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L12)

<a id="rule-5aea62e21e407"></a> `catch2_test_block_load_to_shared`。线程数 `ThreadsInBlock` 取 `ThreadsInBlockX * ThreadsInBlockY * ThreadsInBlockZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L139)

<a id="rule-1503e2db4cd92"></a> `mxfp4_quantize`。线程数 `_4T_THREADS_PER_SF` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L91)

<a id="rule-d75f8553ec397"></a> `mxfp4_quantize`。线程数 `_MAX_THREADS_PER_BLOCK` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L80)

<a id="rule-2889556efcd44"></a> `mxfp8_quantize`。线程数 `_MAX_THREADS_PER_BLOCK` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L81)

<a id="rule-c5e395f4cfff9"></a> `nvfp4_quantize`。线程数 `_MAX_THREADS_PER_BLOCK` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L89)

<a id="rule-e19cb9b58ca1d"></a> `mxfp4_quantize`。线程数 `_MAX_THREADS` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L84)

<a id="rule-1e0a3317744d6"></a> `nvfp4_quantize`。线程数 `_MAX_THREADS` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L93)

<a id="rule-dbc732aa94c7a"></a> `mxfp4_quantize`。线程数 `_MIN_THREADS` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L83)

<a id="rule-b5c559de32248"></a> `nvfp4_quantize`。线程数 `_MIN_THREADS` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L92)

<a id="rule-34fb8b2a96de7"></a> `merge`。线程数 `_NUM_THREADS` 取 `_M_THR * _N_THR`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L115)

<a id="rule-d62cacdc85dbf"></a> `nvfp4_quantize`。线程数 `_PER_TOKEN_THREADS` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L592)

<a id="rule-6a594179313de"></a> `test_complex`。线程数 `_SMEM_THREADS` 取 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L109)

<a id="rule-7a8f2b915fe2b"></a> `catch2_test_block_scan_api`。线程数 `block_num_threads` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan_api.cu#L15)

<a id="rule-e9315869c5128"></a> `main`。线程数 `globalNthreads` 取 `blockDim.x * gridDim.x * nRanks`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/01_allreduce_lsa/main.cu#L78)

<a id="rule-ed0e4776ecbbf"></a> `ffpa_attn_fwd`。线程数 `kNumActiveThreads` 取 `kHeadDim / 8`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1106)

<a id="rule-972fba1980c1b"></a> `ffpa_attn_fwd`。线程数 `kNumActiveThreads` 取 `kHeadDim / kElemsPerThread`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L809)

<a id="rule-6e818b60a05cb"></a> `ffpa_attn_fwd`。线程数 `kNumThreads` 取 `WARP_SIZE * kMmaTileSeqLenQ * kMmaTileSeqLenK`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L117)

<a id="rule-c2232c7f00ed3"></a> `ffpa_attn_fwd`。线程数 `kNumThreads` 取 `WARP_SIZE * kMmaTileSeqLenQ * kMmaTileSeqLenK`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1327)

<a id="rule-c448502f1d514"></a> `launch_templates`。线程数 `kNumThreads` 取 `WARP_SIZE * kMmaTileSeqLenQ * kMmaTileSeqLenK`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L341)

<a id="rule-83f750abab4ae"></a> `flash_attn_mma_split_kv`。线程数 `kNumThreads` 取 `WARP_SIZE * kMmaTileSeqLenQ * kMmaTileSeqLenK`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L843)

<a id="rule-9ea481a979530"></a> `sym_kernels`。线程数 `ncclSymkMaxThreads` 取 `512`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/sym_kernels.h#L26)

<a id="rule-f6d81a645d403"></a> `pipeline_divergent_threads.pass`。线程数 `nthreads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_divergent_threads.pass.cpp#L30)

<a id="rule-2e6c0ed7f3464"></a> `exec_place_guard`。线程数 `num_threads` 取 `::std::min(ndevs, 4)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/exec_place_guard.cu#L183)

<a id="rule-326d947e06151"></a> `all_gather_gin`。线程数 `ringThreads` 取 `WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/all_gather_gin.cuh#L25)

<a id="rule-c85ed2fe336cd"></a> `nms`。线程数 `threadsPerBlock` 取 `blockDim.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/nms.cu#L17)

<a id="rule-27f77be90991c"></a> `catch2_test_nvrtc`。线程数 `threads_in_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L309)

<a id="rule-50b9a81e8af86"></a> `example_device_decoupled_look_back`。线程数 `threads_in_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_decoupled_look_back.cu#L94)

<a id="rule-b2aaffcf88fee"></a> `catch2_test_device_decoupled_look_back`。线程数 `threads_in_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L134)

<a id="rule-132ada220902b"></a> `example_device_decoupled_look_back`。线程数 `threads_in_init_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_decoupled_look_back.cu#L89)

<a id="rule-9ededc6590085"></a> `catch2_test_device_decoupled_look_back`。线程数 `threads_in_init_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L127)

<a id="rule-7f31b6c7a0fb5"></a> `example_device_decoupled_look_back`。线程数 `threads_in_warp` 取 `32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_decoupled_look_back.cu#L28)

<a id="rule-dd1e58f3cd53c"></a> `catch2_test_device_decoupled_look_back`。线程数 `threads_in_warp` 取 `32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L31)

<a id="rule-7c46e300000ce"></a> `catch2_test_nvrtc`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L107)

<a id="rule-1b7e4b9e6d897"></a> `atomic.uninitialized.pass`。线程数 `threads` 取 `1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.uninitialized.pass.cpp#L35)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
