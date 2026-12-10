# mbarrier · 精确指令变体（1）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-mbarrier-arrive-db821c9"></a> **`mbarrier.arrive`**。在指定 barrier 的当前 phase 管理到达、事务或完成。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L112)

<a id="form-mbarrier-arrive-b64-b3e90d5"></a> **`mbarrier.arrive.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L876)

<a id="form-mbarrier-arrive-expect-tx-relaxed-cluster-b64-2199ad7"></a> **`mbarrier.arrive.expect_tx.relaxed.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L160)

<a id="form-mbarrier-arrive-expect-tx-relaxed-cluster-shared-cluster-b64-12e6eb9"></a> **`mbarrier.arrive.expect_tx.relaxed.cluster.shared::cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_expect_tx.h#L173)

<a id="form-mbarrier-arrive-expect-tx-relaxed-cluster-shared-cta-b64-f51aa4a"></a> **`mbarrier.arrive.expect_tx.relaxed.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_expect_tx.h#L132)

<a id="form-mbarrier-arrive-expect-tx-relaxed-cta-b64-cc67ca3"></a> **`mbarrier.arrive.expect_tx.relaxed.cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L154)

<a id="form-mbarrier-arrive-expect-tx-relaxed-cta-shared-cta-b64-6a0c6bd"></a> **`mbarrier.arrive.expect_tx.relaxed.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/tma_ptx.cuh#L87)

<a id="form-mbarrier-arrive-expect-tx-release-cluster-b64-dd93455"></a> **`mbarrier.arrive.expect_tx.release.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L197)

<a id="form-mbarrier-arrive-expect-tx-release-cluster-shared-cluster-b64-a5b9e03"></a> **`mbarrier.arrive.expect_tx.release.cluster.shared::cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_expect_tx.h#L84)

<a id="form-mbarrier-arrive-expect-tx-release-cluster-shared-cta-b64-a4ec0b8"></a> **`mbarrier.arrive.expect_tx.release.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_expect_tx.h#L43)

<a id="form-mbarrier-arrive-expect-tx-release-cta-b64-1fa72fd"></a> **`mbarrier.arrive.expect_tx.release.cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L179)

<a id="form-mbarrier-arrive-expect-tx-release-cta-shared-cta-b64-4a12a6d"></a> **`mbarrier.arrive.expect_tx.release.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L81)

<a id="form-mbarrier-arrive-expect-tx-shared-b64-8cccf93"></a> **`mbarrier.arrive.expect_tx.shared.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L226)

<a id="form-mbarrier-arrive-expect-tx-shared-cluster-b64-887a1ce"></a> **`mbarrier.arrive.expect_tx.shared::cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L616)

<a id="form-mbarrier-arrive-expect-tx-shared-cta-b64-a7460e3"></a> **`mbarrier.arrive.expect_tx.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L593)

<a id="form-mbarrier-arrive-nocomplete-fc1f9c2"></a> **`mbarrier.arrive.noComplete`**。在指定 barrier 的当前 phase 管理到达、事务或完成。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L107)

<a id="form-mbarrier-arrive-nocomplete-shared-b64-d7b24cf"></a> **`mbarrier.arrive.noComplete.shared.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_no_complete.h#L21)

<a id="form-mbarrier-arrive-relaxed-cluster-b64-f948d71"></a> **`mbarrier.arrive.relaxed.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L97)

<a id="form-mbarrier-arrive-relaxed-cluster-shared-cluster-b64-c26c062"></a> **`mbarrier.arrive.relaxed.cluster.shared::cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h#L358)

<a id="form-mbarrier-arrive-relaxed-cluster-shared-cta-b64-4d9dec4"></a> **`mbarrier.arrive.relaxed.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm90/intrinsics.cuh#L73)

<a id="form-mbarrier-arrive-relaxed-cta-b64-5f28db4"></a> **`mbarrier.arrive.relaxed.cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L81)

<a id="form-mbarrier-arrive-relaxed-cta-shared-cta-b64-db855ba"></a> **`mbarrier.arrive.relaxed.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h#L261)

<a id="form-mbarrier-arrive-release-cluster-b64-7b216ba"></a> **`mbarrier.arrive.release.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L92)

<a id="form-mbarrier-arrive-release-cluster-shared-cluster-b64-778af7e"></a> **`mbarrier.arrive.release.cluster.shared::cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L139)

<a id="form-mbarrier-arrive-release-cluster-shared-cta-b64-f8e9ebf"></a> **`mbarrier.arrive.release.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h#L95)

<a id="form-mbarrier-arrive-release-cta-b64-67f7162"></a> **`mbarrier.arrive.release.cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L75)

<a id="form-mbarrier-arrive-release-cta-shared-cta-b64-077a3ee"></a> **`mbarrier.arrive.release.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h#L88)

<a id="form-mbarrier-arrive-shared-b64-5493968"></a> **`mbarrier.arrive.shared.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L70)

<a id="form-mbarrier-arrive-shared-cluster-b64-299e585"></a> **`mbarrier.arrive.shared::cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L494)

<a id="form-mbarrier-arrive-shared-cta-b64-2e833ca"></a> **`mbarrier.arrive.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L514)

<a id="form-mbarrier-complete-tx-relaxed-cta-shared-cta-b64-78ed719"></a> **`mbarrier.complete_tx.relaxed.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/barrier/arrive_tx.h#L32)

<a id="form-mbarrier-complete-tx-shared-cluster-relaxed-cluster-b64-99d7fe2"></a> **`mbarrier.complete_tx.shared::cluster.relaxed.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L655)

<a id="form-mbarrier-expect-tx-relaxed-cluster-b64-d9ea484"></a> **`mbarrier.expect_tx.relaxed.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L215)

<a id="form-mbarrier-expect-tx-relaxed-cluster-shared-cluster-b64-67a1a14"></a> **`mbarrier.expect_tx.relaxed.cluster.shared::cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_expect_tx.h#L90)

<a id="form-mbarrier-expect-tx-relaxed-cluster-shared-cta-b64-fd21249"></a> **`mbarrier.expect_tx.relaxed.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_expect_tx.h#L42)

<a id="form-mbarrier-expect-tx-relaxed-cta-b64-1d14dd0"></a> **`mbarrier.expect_tx.relaxed.cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L212)

<a id="form-mbarrier-expect-tx-relaxed-cta-shared-cluster-b64-ec2362e"></a> **`mbarrier.expect_tx.relaxed.cta.shared::cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_expect_tx.h#L83)

<a id="form-mbarrier-expect-tx-relaxed-cta-shared-cta-b64-20b934e"></a> **`mbarrier.expect_tx.relaxed.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L60)

<a id="form-mbarrier-expect-tx-shared-cta-b64-5a701a9"></a> **`mbarrier.expect_tx.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L633)

<a id="form-mbarrier-init-b64-3e22339"></a> **`mbarrier.init.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L62)

<a id="form-mbarrier-init-shared-b64-5316266"></a> **`mbarrier.init.shared.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L54)

<a id="form-mbarrier-init-shared-cta-b64-c16fee5"></a> **`mbarrier.init.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L397)

<a id="form-mbarrier-inval-b64-2c3a727"></a> **`mbarrier.inval.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L65)

<a id="form-mbarrier-inval-shared-b64-22d99d3"></a> **`mbarrier.inval.shared.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_inval.h#L18)

<a id="form-mbarrier-inval-shared-cta-b64-d341f54"></a> **`mbarrier.inval.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L531)

<a id="form-mbarrier-ival-shared-cta-b64-2f2737a"></a> **`mbarrier.ival.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/barrier.h#L360)

<a id="form-mbarrier-test-wait-ef6babe"></a> **`mbarrier.test_wait`**。在指定 barrier 的当前 phase 管理到达、事务或完成。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L243)

<a id="form-mbarrier-test-wait-acquire-cluster-b64-0f8d528"></a> **`mbarrier.test_wait.acquire.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L233)

<a id="form-mbarrier-test-wait-acquire-cluster-shared-cta-b64-503f97a"></a> **`mbarrier.test_wait.acquire.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait.h#L74)

<a id="form-mbarrier-test-wait-acquire-cta-shared-cta-b64-6c56a92"></a> **`mbarrier.test_wait.acquire.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L405)

<a id="form-mbarrier-test-wait-parity-a3ba281"></a> **`mbarrier.test_wait.parity`**。在指定 barrier 的当前 phase 管理到达、事务或完成。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L271)

<a id="form-mbarrier-test-wait-parity-acquire-cluster-b64-6f47380"></a> **`mbarrier.test_wait.parity.acquire.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L261)

<a id="form-mbarrier-test-wait-parity-acquire-cluster-shared-cta-b64-36dd903"></a> **`mbarrier.test_wait.parity.acquire.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait_parity.h#L75)

<a id="form-mbarrier-test-wait-parity-acquire-cta-shared-cta-b64-2e62703"></a> **`mbarrier.test_wait.parity.acquire.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait_parity.h#L65)

<a id="form-mbarrier-test-wait-parity-relaxed-cluster-shared-cta-b64-a453f33"></a> **`mbarrier.test_wait.parity.relaxed.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait_parity.h#L128)

<a id="form-mbarrier-test-wait-parity-relaxed-cta-shared-cta-b64-8a4b944"></a> **`mbarrier.test_wait.parity.relaxed.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait_parity.h#L118)

<a id="form-mbarrier-test-wait-parity-shared-b64-caa3ffc"></a> **`mbarrier.test_wait.parity.shared.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait_parity.h#L22)

<a id="form-mbarrier-test-wait-parity-shared-cta-b64-866092a"></a> **`mbarrier.test_wait.parity.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L446)

<a id="form-mbarrier-test-wait-relaxed-cluster-shared-cta-b64-0fb14cf"></a> **`mbarrier.test_wait.relaxed.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait.h#L127)

<a id="form-mbarrier-test-wait-relaxed-cta-shared-cta-b64-798e418"></a> **`mbarrier.test_wait.relaxed.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait.h#L117)

<a id="form-mbarrier-test-wait-shared-b64-6a9818e"></a> **`mbarrier.test_wait.shared.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait.h#L21)

<a id="form-mbarrier-try-wait-acquire-cluster-b64-825cf48"></a> **`mbarrier.try_wait.acquire.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L289)

<a id="form-mbarrier-try-wait-acquire-cluster-shared-cta-b64-81c04a8"></a> **`mbarrier.try_wait.acquire.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h#L106)

<a id="form-mbarrier-try-wait-acquire-cta-b64-faf5e6f"></a> **`mbarrier.try_wait.acquire.cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L299)

<a id="form-mbarrier-try-wait-acquire-cta-shared-cta-b64-6bb194a"></a> **`mbarrier.try_wait.acquire.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h#L96)

<a id="form-mbarrier-try-wait-parity-acquire-cluster-b64-182a1f7"></a> **`mbarrier.try_wait.parity.acquire.cluster.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L316)

<a id="form-mbarrier-try-wait-parity-acquire-cluster-shared-cta-b64-23aebf7"></a> **`mbarrier.try_wait.parity.acquire.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait_parity.h#L109)

<a id="form-mbarrier-try-wait-parity-acquire-cta-b64-5887f94"></a> **`mbarrier.try_wait.parity.acquire.cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L326)

<a id="form-mbarrier-try-wait-parity-acquire-cta-shared-cta-b64-3cb7721"></a> **`mbarrier.try_wait.parity.acquire.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L861)

<a id="form-mbarrier-try-wait-parity-relaxed-cluster-shared-cta-b64-08e029b"></a> **`mbarrier.try_wait.parity.relaxed.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait_parity.h#L221)

[返回mbarrier 专题](operand-and-synchronization-contracts.md#synchronization) · [GPU Wiki 目录](../../README.md)
