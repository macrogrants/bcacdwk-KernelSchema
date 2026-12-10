# PORTABLE · 内核配置如何取值（101）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9496d50972f2e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `13`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L255)

<a id="rule-299f22f072252"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L143)

<a id="rule-74cd9404bf258"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L143)

<a id="rule-d39d2c1b595f1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L150)

<a id="rule-a76393f9e88be"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L143)

<a id="rule-7caccdde3c27f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx` 取 `12`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L250)

<a id="rule-0b9756ccbd31c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L140)

<a id="rule-5ce8eb9928382"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L140)

<a id="rule-f69492fa1c775"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L146)

<a id="rule-d6a084fa6012c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_arrive_and_expect_tx` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L140)

<a id="rule-cbff5a8acbfcf"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_complete_transaction` 取 `15`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L265)

<a id="rule-afcef07b67f48"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_complete_transaction` 取 `15`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L149)

<a id="rule-17ed4e4a33206"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_complete_transaction` 取 `15`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L149)

<a id="rule-a4baaad4c4740"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_complete_transaction` 取 `15`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L158)

<a id="rule-216113c544706"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_complete_transaction` 取 `15`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L149)

<a id="rule-586bcc0a2e842"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_expect_transaction` 取 `14`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L260)

<a id="rule-bc5ee5a4dca50"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_expect_transaction` 取 `14`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L146)

<a id="rule-689153acc7283"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_expect_transaction` 取 `14`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L146)

<a id="rule-8e6f31d992ee8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_expect_transaction` 取 `14`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L154)

<a id="rule-8950ab251019c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_transaction_barrier_expect_transaction` 取 `14`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L146)

<a id="rule-9ef868db2e533"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cpasync_barrier_arrive` 取 `33`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L338)

<a id="rule-9c877a1559437"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cpasync_barrier_arrive` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L220)

<a id="rule-9862edf616571"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cpasync_barrier_arrive` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L220)

<a id="rule-dbce785d5a6d1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cpasync_barrier_arrive` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L230)

<a id="rule-556f43f2f47f6"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cpasync_barrier_arrive` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L224)

<a id="rule-8546bbfb261c3"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_fence_barrier_init` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L270)

<a id="rule-5ab2fa849ca48"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_fence_barrier_init` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L152)

<a id="rule-da5621c651823"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_fence_barrier_init` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L152)

<a id="rule-178a5da02c010"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_fence_barrier_init` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L162)

<a id="rule-9ac6e4b6bb374"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_fence_barrier_init` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L152)

<a id="rule-c82aa2c097081"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive_and_wait` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L214)

<a id="rule-34a6ce540149b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive_and_wait` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L110)

<a id="rule-b1a849ccdfa06"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive_and_wait` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L110)

<a id="rule-d6a8f259d3c42"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive_and_wait` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L110)

<a id="rule-fd6ff817a71f7"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive_and_wait` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L110)

<a id="rule-c3b61165f0003"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L218)

<a id="rule-00ba297f268e1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L114)

<a id="rule-ff54d10f6b6dd"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L114)

<a id="rule-8c3e05895566f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L114)

<a id="rule-20b494388cbfa"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_named_barrier_arrive` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L114)

<a id="rule-f0664f8089320"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive_cluster` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L132)

<a id="rule-a2858038ccb0e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive_cluster` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L132)

<a id="rule-bb9f1e77288b6"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive_cluster` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L132)

<a id="rule-109d79a3922f2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive_cluster` 取 `synclog_length_prefix + 5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L239)

<a id="rule-b9009007c7259"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive_cluster` 取 `synclog_length_prefix + 5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L135)

<a id="rule-1777f3c35cff3"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L135)

<a id="rule-c4adc670aa43d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L135)

<a id="rule-bc603f8482e21"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L135)

<a id="rule-df9553232935a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L243)

<a id="rule-ea698c5b678be"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_arrive` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L139)

<a id="rule-97f353a115ca3"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_init` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L223)

<a id="rule-101bc92155e96"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_init` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L119)

<a id="rule-ee708457fc6d8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_init` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L119)

<a id="rule-9e4e047a4f464"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_init` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L119)

<a id="rule-aaa645e40a3a7"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_init` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L119)

<a id="rule-53f7b05ba1e9a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_invalidate` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L138)

<a id="rule-65c472b244da4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_invalidate` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L138)

<a id="rule-a9a8a77759360"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_invalidate` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L138)

<a id="rule-0b46ce3050070"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_invalidate` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L247)

<a id="rule-249fe2f2e99c4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_invalidate` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L143)

<a id="rule-e6a0c00756f1c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_test_wait` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L126)

<a id="rule-378189d534fa4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_test_wait` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L126)

<a id="rule-c7d475a62f457"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_test_wait` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L126)

<a id="rule-f4a00b20df51e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_test_wait` 取 `synclog_length_prefix + 5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L231)

<a id="rule-64cd21a7771c5"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_test_wait` 取 `synclog_length_prefix + 5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L127)

<a id="rule-d7f2515052f83"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_try_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L129)

<a id="rule-82e295d6e70b1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_try_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L129)

<a id="rule-846f7c4d7c675"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_try_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L129)

<a id="rule-fdb30c22de546"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_try_wait` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L235)

<a id="rule-0c8ca53f6a9cf"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_try_wait` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L131)

<a id="rule-dbbf0260cb235"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L123)

<a id="rule-52cade2fb532f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L123)

<a id="rule-acb58c194d817"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L123)

<a id="rule-6c0fd8953904a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_wait` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L227)

<a id="rule-3fb4f1f62c40f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_barrier_wait` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L123)

<a id="rule-b2f8456947073"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L144)

<a id="rule-f94f88b02558f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L144)

<a id="rule-64e844c761d0a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L144)

<a id="rule-c1c512d9f14c8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `synclog_length_prefix + 6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L151)

<a id="rule-4c4b8a060ea9f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_arrive_and_expect_tx` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L141)

<a id="rule-23410464eecc1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_arrive_and_expect_tx` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L141)

<a id="rule-35d8c7f965b22"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_arrive_and_expect_tx` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L141)

<a id="rule-70b8c7944fc4d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_arrive_and_expect_tx` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L147)

<a id="rule-867cacd8f29f0"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_complete_transaction` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L150)

<a id="rule-e0781e2a5848c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_complete_transaction` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L150)

<a id="rule-e6340b1787e5b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_complete_transaction` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L150)

<a id="rule-49ee9ae62fbea"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_complete_transaction` 取 `synclog_length_prefix + 6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L159)

<a id="rule-80a35ae143007"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_expect_transaction` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L147)

<a id="rule-ff875ed6fc42c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_expect_transaction` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L147)

<a id="rule-8f6d921957ed6"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_expect_transaction` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L147)

<a id="rule-e5f9c817147b1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cluster_transaction_barrier_expect_transaction` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L155)

<a id="rule-12a9aa9da1f38"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cpasync_barrier_arrive` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L221)

<a id="rule-0c386f9314f34"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cpasync_barrier_arrive` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L221)

<a id="rule-820d461920723"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cpasync_barrier_arrive` 取 `synclog_length_prefix + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L225)

<a id="rule-6ab3978b04452"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cpasync_barrier_arrive` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L339)

<a id="rule-f13b115c41c68"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_cpasync_barrier_arrive` 取 `synclog_length_prefix + 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L231)

<a id="rule-c9f03bf8ff560"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_fence_barrier_init` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L271)

<a id="rule-f177a080459a6"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_fence_barrier_init` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L153)

<a id="rule-80f830ef9b1c4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_fence_barrier_init` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L153)

<a id="rule-79e4adbf633ab"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_fence_barrier_init` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L163)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
