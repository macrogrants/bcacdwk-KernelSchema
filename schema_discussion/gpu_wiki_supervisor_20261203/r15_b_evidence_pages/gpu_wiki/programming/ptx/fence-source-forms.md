# fence · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-fence-acq-rel-cluster-12eadaf"></a> **`fence.acq_rel.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L120)

<a id="form-fence-acq-rel-cta-1f6a75f"></a> **`fence.acq_rel.cta`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L162)

<a id="form-fence-acq-rel-gpu-7a6b6a9"></a> **`fence.acq_rel.gpu`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L123)

<a id="form-fence-acq-rel-sys-61f49f9"></a> **`fence.acq_rel.sys`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L358)

<a id="form-fence-acquire-cluster-b1af6fc"></a> **`fence.acquire.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L151)

<a id="form-fence-acquire-cta-dcd11ff"></a> **`fence.acquire.cta`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L147)

<a id="form-fence-acquire-gpu-10f8690"></a> **`fence.acquire.gpu`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L155)

<a id="form-fence-acquire-sync-restrict-shared-cluster-cluster-8356106"></a> **`fence.acquire.sync_restrict::shared::cluster.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_sync_restrict.h#L27)

<a id="form-fence-acquire-sys-6b420e9"></a> **`fence.acquire.sys`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L947)

<a id="form-fence-mbarrier-init-release-cluster-8229ca4"></a> **`fence.mbarrier_init.release.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L717)

<a id="form-fence-proxy-alias-c5dcd06"></a> **`fence.proxy.alias`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/system_barrier.h#L73)

<a id="form-fence-proxy-async-fa8da1d"></a> **`fence.proxy.async`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_async.h#L17)

<a id="form-fence-proxy-async-global-b40da49"></a> **`fence.proxy.async.global`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L615)

<a id="form-fence-proxy-async-shared-cluster-d35de98"></a> **`fence.proxy.async.shared::cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_async.h#L45)

<a id="form-fence-proxy-async-shared-cta-61a18e5"></a> **`fence.proxy.async.shared::cta`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L733)

<a id="form-fence-proxy-async-generic-acquire-sync-restrict-shared-cluster-cluster-88044dc"></a> **`fence.proxy.async::generic.acquire.sync_restrict::shared::cluster.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_async_generic_sync_restrict.h#L27)

<a id="form-fence-proxy-async-generic-release-sync-restrict-shared-cta-cluster-6531fb7"></a> **`fence.proxy.async::generic.release.sync_restrict::shared::cta.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_async_generic_sync_restrict.h#L56)

<a id="form-fence-proxy-tensormap-generic-acquire-cluster-adb0431"></a> **`fence.proxy.tensormap::generic.acquire.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h#L76)

<a id="form-fence-proxy-tensormap-generic-acquire-cta-6b94f17"></a> **`fence.proxy.tensormap::generic.acquire.cta`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h#L69)

<a id="form-fence-proxy-tensormap-generic-acquire-gpu-4482fc3"></a> **`fence.proxy.tensormap::generic.acquire.gpu`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_desc.hpp#L464)

<a id="form-fence-proxy-tensormap-generic-acquire-sys-a45cc2d"></a> **`fence.proxy.tensormap::generic.acquire.sys`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h#L90)

<a id="form-fence-proxy-tensormap-generic-release-cluster-b5fd9e0"></a> **`fence.proxy.tensormap::generic.release.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h#L30)

<a id="form-fence-proxy-tensormap-generic-release-cta-e1afb29"></a> **`fence.proxy.tensormap::generic.release.cta`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h#L26)

<a id="form-fence-proxy-tensormap-generic-release-gpu-d574652"></a> **`fence.proxy.tensormap::generic.release.gpu`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_desc.hpp#L447)

<a id="form-fence-proxy-tensormap-generic-release-sys-a250d35"></a> **`fence.proxy.tensormap::generic.release.sys`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h#L38)

<a id="form-fence-release-cluster-7f23247"></a> **`fence.release.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L892)

<a id="form-fence-release-cta-96f1684"></a> **`fence.release.cta`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L187)

<a id="form-fence-release-gpu-775d0c8"></a> **`fence.release.gpu`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L195)

<a id="form-fence-release-sync-restrict-shared-cta-cluster-bb90c6d"></a> **`fence.release.sync_restrict::shared::cta.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L748)

<a id="form-fence-release-sys-46e41d1"></a> **`fence.release.sys`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L45)

<a id="form-fence-sc-cluster-14e29be"></a> **`fence.sc.cluster`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L59)

<a id="form-fence-sc-cta-0708fff"></a> **`fence.sc.cta`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L25)

<a id="form-fence-sc-gpu-575230c"></a> **`fence.sc.gpu`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L29)

<a id="form-fence-sc-sys-cf6d41e"></a> **`fence.sc.sys`**。在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L33)

[返回fence 专题](operand-and-synchronization-contracts.md#synchronization) · [GPU Wiki 目录](../../README.md)
