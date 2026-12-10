# mbarrier · 精确指令变体（2）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-mbarrier-try-wait-parity-relaxed-cta-shared-cta-b64-c359b21"></a> **`mbarrier.try_wait.parity.relaxed.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait_parity.h#L211)

<a id="form-mbarrier-try-wait-parity-shared-b64-e6be095"></a> **`mbarrier.try_wait.parity.shared.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L825)

<a id="form-mbarrier-try-wait-parity-shared-cta-b64-7a151a2"></a> **`mbarrier.try_wait.parity.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L420)

<a id="form-mbarrier-try-wait-relaxed-cluster-shared-cta-b64-a8bc3fe"></a> **`mbarrier.try_wait.relaxed.cluster.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h#L217)

<a id="form-mbarrier-try-wait-relaxed-cta-shared-cta-b64-ef4a03a"></a> **`mbarrier.try_wait.relaxed.cta.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/tma_ptx.cuh#L99)

<a id="form-mbarrier-try-wait-shared-cta-b64-e151f2b"></a> **`mbarrier.try_wait.shared::cta.b64`**。在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h#L21)

[返回mbarrier 专题](operand-and-synchronization-contracts.md#synchronization) · [GPU Wiki 目录](../../README.md)
