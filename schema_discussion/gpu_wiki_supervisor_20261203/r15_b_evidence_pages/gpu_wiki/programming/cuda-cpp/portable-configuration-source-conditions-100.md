# PORTABLE · 内核配置如何取值（100）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7d7d51f887c8c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_init` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L221)

<a id="rule-6eec037bdf92b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_init` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L117)

<a id="rule-997be07d4ca8b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_init` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L117)

<a id="rule-6bf51cb344724"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_init` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L117)

<a id="rule-685b9100808ff"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_init` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L117)

<a id="rule-0b3de39db8b31"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_invalidate` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L245)

<a id="rule-cd333ac90e479"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_invalidate` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L136)

<a id="rule-ce5c1a665203f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_invalidate` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L136)

<a id="rule-dee2f79e05de4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_invalidate` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L141)

<a id="rule-7faf2b416e692"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_invalidate` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L136)

<a id="rule-2bce0fab57ebd"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_test_wait` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L229)

<a id="rule-ac110452a6795"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_test_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L124)

<a id="rule-814050fdd42d2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_test_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L124)

<a id="rule-d58cdf14fee93"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_test_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L125)

<a id="rule-2a4c574297154"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_test_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L124)

<a id="rule-ee2fcd5579ae8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_try_wait` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L233)

<a id="rule-0bc143827bdb8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_try_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L127)

<a id="rule-a760b4674e78a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_try_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L127)

<a id="rule-5e3d9e2be35c5"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_try_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L129)

<a id="rule-44fe46f724a7d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_try_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L127)

<a id="rule-8b7f091add4a3"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_wait` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L225)

<a id="rule-c39f24c28e0c3"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L121)

<a id="rule-149bd3ae7ae83"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L121)

<a id="rule-2ddefe087de21"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L121)

<a id="rule-97cf916059a7c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_barrier_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L121)

<a id="rule-509453bfc2454"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L254)

<a id="rule-d76fa58babf93"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L142)

<a id="rule-58e09f74d6fd2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L142)

<a id="rule-5f26a7ffa5c4c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L149)

<a id="rule-3c50d3a168783"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx_cluster` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L142)

<a id="rule-997337c37a9a5"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L249)

<a id="rule-38b47daa53ab8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L139)

<a id="rule-a0566238a431a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L139)

<a id="rule-5151b4ef4aa4a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L145)

<a id="rule-fc717960541f6"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_arrive_and_expect_tx` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L139)

<a id="rule-04c4cf2196274"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_complete_transaction` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L264)

<a id="rule-d4b449db44215"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_complete_transaction` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L148)

<a id="rule-c9c3db39dd0c4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_complete_transaction` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L148)

<a id="rule-c636292ee25e4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_complete_transaction` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L157)

<a id="rule-4f78a014b2140"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_complete_transaction` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L148)

<a id="rule-b1af75ac8d102"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_expect_transaction` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L259)

<a id="rule-4e1d5380607b4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_expect_transaction` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L145)

<a id="rule-22c859a04ffb2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_expect_transaction` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L145)

<a id="rule-bd446e2af5d44"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_expect_transaction` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L153)

<a id="rule-14a36cde7cc11"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cluster_transaction_barrier_expect_transaction` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L145)

<a id="rule-5308c93ae4215"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cpasync_barrier_arrive` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L337)

<a id="rule-51c483319f71b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cpasync_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L219)

<a id="rule-925bf7861fd1b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cpasync_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L219)

<a id="rule-ec9ee922a16e5"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cpasync_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L229)

<a id="rule-f954fd2e7e412"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_cpasync_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L223)

<a id="rule-4e6cd8d99d031"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_fence_barrier_init` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L269)

<a id="rule-40c0a6890054e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_fence_barrier_init` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L151)

<a id="rule-cdcd742ca8c20"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_fence_barrier_init` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L151)

<a id="rule-c085d4392d656"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_fence_barrier_init` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L161)

<a id="rule-0282d5ca888cd"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_fence_barrier_init` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L151)

<a id="rule-26aa735cd1c13"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive_and_wait` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L213)

<a id="rule-6ff108023e41d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive_and_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L109)

<a id="rule-83e54d945514f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive_and_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L109)

<a id="rule-d0b03a2fc7caf"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive_and_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L109)

<a id="rule-9d77e9edc455a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive_and_wait` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L109)

<a id="rule-039b8bbebaf3f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L217)

<a id="rule-aaa643c049cec"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L113)

<a id="rule-be126d4c0ee59"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L113)

<a id="rule-0437cea9c1f8b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L113)

<a id="rule-5bece85f0d159"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_enable_named_barrier_arrive` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L113)

<a id="rule-3be1b50c20c58"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive_cluster` 取 `9`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L238)

<a id="rule-62ddc075c6e97"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive_cluster` 取 `9`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L131)

<a id="rule-7014f946708f9"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive_cluster` 取 `9`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L131)

<a id="rule-de7bf23c9cc07"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive_cluster` 取 `9`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L134)

<a id="rule-26d483af08099"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive_cluster` 取 `9`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L131)

<a id="rule-a9a1893d4a81b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive` 取 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L242)

<a id="rule-fca031d669f49"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L134)

<a id="rule-448ad38e9fbb4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L134)

<a id="rule-7787ad7a46b00"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L138)

<a id="rule-8e5c9e35aaa35"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_arrive` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L134)

<a id="rule-8f49b22f5bc02"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_init` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L222)

<a id="rule-e8742e55217b9"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_init` 取 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L118)

<a id="rule-5fcd8c9909b20"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_init` 取 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L118)

<a id="rule-51dfd3bf4523c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_init` 取 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L118)

<a id="rule-a5b6c11d77567"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_init` 取 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L118)

<a id="rule-e6fe55daeeb4c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_invalidate` 取 `11`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L246)

<a id="rule-fc0c8027fe498"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_invalidate` 取 `11`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L137)

<a id="rule-d13c3d870c4c9"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_invalidate` 取 `11`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L137)

<a id="rule-91794eaada17d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_invalidate` 取 `11`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L142)

<a id="rule-fe203b3d8b485"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_invalidate` 取 `11`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L137)

<a id="rule-b9afcfc5846bf"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_test_wait` 取 `7`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L230)

<a id="rule-90871e9503a16"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_test_wait` 取 `7`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L125)

<a id="rule-8e24acf10e64f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_test_wait` 取 `7`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L125)

<a id="rule-899c73cad6f9e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_test_wait` 取 `7`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L126)

<a id="rule-a704ea46646d0"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_test_wait` 取 `7`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L125)

<a id="rule-4677c626c141e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_try_wait` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L234)

<a id="rule-db0dc82c8c7f5"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_try_wait` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L128)

<a id="rule-7bbdf6ca0d8a8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_try_wait` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L128)

<a id="rule-3f0700515aceb"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_try_wait` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L130)

<a id="rule-f7c54ebf19ffb"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_try_wait` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L128)

<a id="rule-50d4861378fd7"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_wait` 取 `6`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L226)

<a id="rule-a0d10a942846f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_wait` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L122)

<a id="rule-9aa134e675b27"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_wait` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L122)

<a id="rule-7bc1e3f0c569b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_wait` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L122)

<a id="rule-856933f8a4bcc"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_header_cluster_barrier_wait` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L122)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
