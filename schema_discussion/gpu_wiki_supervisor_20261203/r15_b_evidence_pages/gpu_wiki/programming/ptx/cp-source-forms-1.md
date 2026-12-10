# cp · 精确指令变体（1）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-cp-async-d72b8f0"></a> **`cp.async`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L52)

<a id="form-cp-async-65d1c64"></a> **`cp.async.`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L104)

<a id="form-cp-async-bulk-d19057c"></a> **`cp.async.bulk`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/kv_cache_io.cuh#L57)

<a id="form-cp-async-bulk-commit-group-ea6a832"></a> **`cp.async.bulk.commit_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1228)

<a id="form-cp-async-bulk-global-shared-cta-bulk-group-b6279c5"></a> **`cp.async.bulk.global.shared::cta.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1482)

<a id="form-cp-async-bulk-global-shared-cta-bulk-group-l2-128b-83046c1"></a> **`cp.async.bulk.global.shared::cta.bulk_group.L2::128B`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/utils/utils.h#L54)

<a id="form-cp-async-bulk-global-shared-cta-bulk-group-l2-cache-hint-ae2e61e"></a> **`cp.async.bulk.global.shared::cta.bulk_group.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/tma.cuh#L83)

<a id="form-cp-async-bulk-global-shared-cta-bulk-group-cp-mask-1c00800"></a> **`cp.async.bulk.global.shared::cta.bulk_group.cp_mask`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk.h#L234)

<a id="form-cp-async-bulk-prefetch-l2-global-9709ed7"></a> **`cp.async.bulk.prefetch.L2.global`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1463)

<a id="form-cp-async-bulk-prefetch-tensor-1d-l2-global-2a93b2c"></a> **`cp.async.bulk.prefetch.tensor.1d.L2.global`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L90)

<a id="form-cp-async-bulk-prefetch-tensor-2d-l2-global-31cdb0d"></a> **`cp.async.bulk.prefetch.tensor.2d.L2.global`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L146)

<a id="form-cp-async-bulk-prefetch-tensor-2d-l2-global-tile-gather4-325f684"></a> **`cp.async.bulk.prefetch.tensor.2d.L2.global.tile::gather4`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100_tma.hpp#L699)

<a id="form-cp-async-bulk-prefetch-tensor-2d-l2-global-tile-gather4-l2-cache-hint-f6cfef8"></a> **`cp.async.bulk.prefetch.tensor.2d.L2.global.tile::gather4.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L73)

<a id="form-cp-async-bulk-prefetch-tensor-3d-l2-global-0e748bd"></a> **`cp.async.bulk.prefetch.tensor.3d.L2.global`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L202)

<a id="form-cp-async-bulk-prefetch-tensor-3d-l2-global-im2col-d1cb06a"></a> **`cp.async.bulk.prefetch.tensor.3d.L2.global.im2col`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L441)

<a id="form-cp-async-bulk-prefetch-tensor-4d-l2-global-3fe8259"></a> **`cp.async.bulk.prefetch.tensor.4d.L2.global`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L258)

<a id="form-cp-async-bulk-prefetch-tensor-4d-l2-global-im2col-05b6e60"></a> **`cp.async.bulk.prefetch.tensor.4d.L2.global.im2col`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L492)

<a id="form-cp-async-bulk-prefetch-tensor-5d-l2-global-f78ffbb"></a> **`cp.async.bulk.prefetch.tensor.5d.L2.global`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L314)

<a id="form-cp-async-bulk-prefetch-tensor-5d-l2-global-im2col-8fdf7c7"></a> **`cp.async.bulk.prefetch.tensor.5d.L2.global.im2col`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L543)

<a id="form-cp-async-bulk-shared-cluster-global-mbarrier-complete-tx-bytes-0a2e83f"></a> **`cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1448)

<a id="form-cp-async-bulk-shared-cluster-global-mbarrier-complete-tx-bytes-l2-cache-hint-888c1d3"></a> **`cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/tma.cuh#L70)

<a id="form-cp-async-bulk-shared-cluster-global-mbarrier-complete-tx-bytes-multicast-cluster-65fe275"></a> **`cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_multicast.h#L37)

<a id="form-cp-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-2751534"></a> **`cp.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/components/helpers.h#L96)

<a id="form-cp-async-bulk-shared-cta-global-mbarrier-complete-tx-bytes-2b84031"></a> **`cp.async.bulk.shared::cta.global.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/tma.cuh#L64)

<a id="form-cp-async-bulk-shared-cta-global-mbarrier-complete-tx-bytes-l2-cache-hint-6b298dd"></a> **`cp.async.bulk.shared::cta.global.mbarrier::complete_tx::bytes.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/arch/cp_async.cuh#L81)

<a id="form-cp-async-bulk-shared-cta-global-mbarrier-complete-tx-bytes-ignore-oob-4e93b58"></a> **`cp.async.bulk.shared::cta.global.mbarrier::complete_tx::bytes.ignore_oob`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk.h#L114)

<a id="form-cp-async-bulk-tensor-1d-cta-group-2-shared-cluster-global-mbarrier-complete-tx-bytes-l2-cache-hint-fa226f8"></a> **`cp.async.bulk.tensor.1d.cta_group::2.shared::cluster.global.mbarrier::complete_tx::bytes.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。参与组含 2 个 CTA；按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100_tma.hpp#L66)

<a id="form-cp-async-bulk-tensor-1d-cta-group-2-shared-cluster-global-mbarrier-complete-tx-bytes-multicast-cluster-l2-cache-hint-516c51c"></a> **`cp.async.bulk.tensor.1d.cta_group::2.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。参与组含 2 个 CTA；按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100_tma.hpp#L243)

<a id="form-cp-async-bulk-tensor-1d-global-shared-cta-bulk-group-756738f"></a> **`cp.async.bulk.tensor.1d.global.shared::cta.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L969)

<a id="form-cp-async-bulk-tensor-1d-global-shared-cta-bulk-group-tile-4ec94cd"></a> **`cp.async.bulk.tensor.1d.global.shared::cta.bulk_group.tile`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L200)

<a id="form-cp-async-bulk-tensor-1d-global-shared-cta-tile-bulk-group-98813c7"></a> **`cp.async.bulk.tensor.1d.global.shared::cta.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L168)

<a id="form-cp-async-bulk-tensor-1d-shared-cluster-global-mbarrier-complete-tx-bytes-feb4e64"></a> **`cp.async.bulk.tensor.1d.shared::cluster.global.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm90_tma.hpp#L56)

<a id="form-cp-async-bulk-tensor-1d-shared-cluster-global-mbarrier-complete-tx-bytes-l2-cache-hint-f6512b6"></a> **`cp.async.bulk.tensor.1d.shared::cluster.global.mbarrier::complete_tx::bytes.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L69)

<a id="form-cp-async-bulk-tensor-1d-shared-cluster-global-mbarrier-complete-tx-bytes-multicast-cluster-f3ace96"></a> **`cp.async.bulk.tensor.1d.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm90_tma.hpp#L346)

<a id="form-cp-async-bulk-tensor-1d-shared-cluster-global-mbarrier-complete-tx-bytes-multicast-cluster-l2-cache-hint-c610ef8"></a> **`cp.async.bulk.tensor.1d.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L642)

<a id="form-cp-async-bulk-tensor-1d-shared-cluster-global-tile-mbarrier-complete-tx-bytes-2e6bc4e"></a> **`cp.async.bulk.tensor.1d.shared::cluster.global.tile.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L34)

<a id="form-cp-async-bulk-tensor-1d-shared-cluster-global-tile-mbarrier-complete-tx-bytes-multicast-cluster-52f0e9d"></a> **`cp.async.bulk.tensor.1d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h#L40)

<a id="form-cp-async-bulk-tensor-1d-shared-cluster-global-tile-mbarrier-complete-tx-bytes-multicast-cluster-cta-group-edc8355"></a> **`cp.async.bulk.tensor.1d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group:`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h#L95)

<a id="form-cp-async-bulk-tensor-1d-shared-cta-global-mbarrier-complete-tx-bytes-l2-cache-hint-938b19d"></a> **`cp.async.bulk.tensor.1d.shared::cta.global.mbarrier::complete_tx::bytes.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L61)

<a id="form-cp-async-bulk-tensor-1d-shared-cta-global-mbarrier-complete-tx-bytes-tile-c9a9ec3"></a> **`cp.async.bulk.tensor.1d.shared::cta.global.mbarrier::complete_tx::bytes.tile`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L82)

<a id="form-cp-async-bulk-tensor-1d-shared-cta-global-mbarrier-complete-tx-bytes-tile-l2-cache-5330b46"></a> **`cp.async.bulk.tensor.1d.shared::cta.global.mbarrier::complete_tx::bytes.tile.L2::cache_`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L136)

<a id="form-cp-async-bulk-tensor-1d-shared-cta-global-tile-mbarrier-complete-tx-bytes-d8c4aa8"></a> **`cp.async.bulk.tensor.1d.shared::cta.global.tile.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L73)

<a id="form-cp-async-bulk-tensor-1d-shared-cta-global-tile-mbarrier-complete-tx-bytes-cta-group-1-bbc2fc6"></a> **`cp.async.bulk.tensor.1d.shared::cta.global.tile.mbarrier::complete_tx::bytes.cta_group::1`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。参与组含 1 个 CTA；按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L121)

<a id="form-cp-async-bulk-tensor-1d-shared-cta-global-tile-mbarrier-complete-tx-bytes-cta-group-2-49c6c56"></a> **`cp.async.bulk.tensor.1d.shared::cta.global.tile.mbarrier::complete_tx::bytes.cta_group::2`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。参与组含 2 个 CTA；按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L129)

<a id="form-cp-async-bulk-tensor-2d-cta-group-2-shared-cluster-global-mbarrier-complete-tx-bytes-l2-cache-hint-26defa0"></a> **`cp.async.bulk.tensor.2d.cta_group::2.shared::cluster.global.mbarrier::complete_tx::bytes.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。参与组含 2 个 CTA；按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100_tma.hpp#L92)

<a id="form-cp-async-bulk-tensor-2d-cta-group-2-shared-cluster-global-mbarrier-complete-tx-bytes-multicast-cluster-l2-cache-hint-cdaf6b9"></a> **`cp.async.bulk.tensor.2d.cta_group::2.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。参与组含 2 个 CTA；按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100_tma.hpp#L269)

<a id="form-cp-async-bulk-tensor-2d-global-shared-cta-bulk-group-999c870"></a> **`cp.async.bulk.tensor.2d.global.shared::cta.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L992)

<a id="form-cp-async-bulk-tensor-2d-global-shared-cta-bulk-group-tile-b800945"></a> **`cp.async.bulk.tensor.2d.global.shared::cta.bulk_group.tile`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L207)

<a id="form-cp-async-bulk-tensor-2d-global-shared-cta-tile-bulk-group-9aa476c"></a> **`cp.async.bulk.tensor.2d.global.shared::cta.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L357)

<a id="form-cp-async-bulk-tensor-2d-global-shared-cta-tile-scatter4-bulk-group-53f3a1c"></a> **`cp.async.bulk.tensor.2d.global.shared::cta.tile::scatter4.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100_tma.hpp#L752)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-mbarrier-cb62423"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L2379)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-mbarrier-complete-tx-bytes-8a98c3a"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm90_tma.hpp#L80)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-mbarrier-complete-tx-bytes-l2-cache-hint-2635646"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L125)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-mbarrier-complete-tx-bytes-multicast-cluster-f95cf11"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm90_tma.hpp#L371)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-mbarrier-complete-tx-bytes-multicast-cluster-l2-cache-hint-c8cc57c"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L671)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-tile-mbarrier-complete-tx-bytes-3fa86b2"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L207)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-tile-mbarrier-complete-tx-bytes-multicast-cluster-002f035"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h#L159)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-tile-mbarrier-complete-tx-bytes-multicast-cluster-cta-group-a2f97ca"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group:`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h#L215)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-tile-gather4-mbarrier-complete-tx-bytes-l2-cache-hint-37ed8f6"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.tile::gather4.mbarrier::complete_tx::bytes.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100_tma.hpp#L679)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-tile-gather4-mbarrier-complete-tx-bytes-multicast-cluster-96cb9f4"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.tile::gather4.mbarrier::complete_tx::bytes.multicast::cluster`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.h#L159)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-tile-gather4-mbarrier-complete-tx-bytes-multicast-cluster-98ffd3a"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.tile::gather4.mbarrier::complete_tx::bytes.multicast::cluster.`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.h#L218)

<a id="form-cp-async-bulk-tensor-2d-shared-cluster-global-tile-gather4-mbarrier-complete-tx-bytes-multicast-cluster-l2-cache-hint-4ebed02"></a> **`cp.async.bulk.tensor.2d.shared::cluster.global.tile::gather4.mbarrier::complete_tx::bytes.multicast::cluster.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100_tma.hpp#L726)

<a id="form-cp-async-bulk-tensor-2d-shared-cta-global-mbarrier-complete-tx-bytes-c45e09a"></a> **`cp.async.bulk.tensor.2d.shared::cta.global.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L241)

<a id="form-cp-async-bulk-tensor-2d-shared-cta-global-mbarrier-complete-tx-bytes-l2-cache-hint-8e21345"></a> **`cp.async.bulk.tensor.2d.shared::cta.global.mbarrier::complete_tx::bytes.L2::cache_hint`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L117)

<a id="form-cp-async-bulk-tensor-2d-shared-cta-global-mbarrier-complete-tx-bytes-tile-b68f442"></a> **`cp.async.bulk.tensor.2d.shared::cta.global.mbarrier::complete_tx::bytes.tile`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L90)

<a id="form-cp-async-bulk-tensor-2d-shared-cta-global-mbarrier-complete-tx-bytes-tile-l2-cache-ca6b577"></a> **`cp.async.bulk.tensor.2d.shared::cta.global.mbarrier::complete_tx::bytes.tile.L2::cache_`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L145)

<a id="form-cp-async-bulk-tensor-2d-shared-cta-global-tile-mbarrier-complete-tx-bytes-1a808c3"></a> **`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L250)

<a id="form-cp-async-bulk-tensor-2d-shared-cta-global-tile-mbarrier-complete-tx-bytes-cta-group-1-051bedb"></a> **`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes.cta_group::1`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。参与组含 1 个 CTA；按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L302)

<a id="form-cp-async-bulk-tensor-2d-shared-cta-global-tile-mbarrier-complete-tx-bytes-cta-group-2-96d88b0"></a> **`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes.cta_group::2`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。参与组含 2 个 CTA；按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L314)

<a id="form-cp-async-bulk-tensor-2d-shared-cta-global-tile-gather4-mbarrier-complete-tx-bytes-3eabb00"></a> **`cp.async.bulk.tensor.2d.shared::cta.global.tile::gather4.mbarrier::complete_tx::bytes`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.h#L34)

[返回cp 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
