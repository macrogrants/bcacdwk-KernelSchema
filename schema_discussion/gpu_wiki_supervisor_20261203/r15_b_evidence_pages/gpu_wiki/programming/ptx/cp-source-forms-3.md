# cp · 精确指令变体（3）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-cp-async-bulk-wait-all-8ce601f"></a> **`cp.async.bulk.wait_all`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/utils/utils.h#L49)

<a id="form-cp-async-bulk-wait-group-20cae81"></a> **`cp.async.bulk.wait_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/utils/utils.h#L51)

<a id="form-cp-async-bulk-wait-group-read-259302f"></a> **`cp.async.bulk.wait_group.read`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1251)

<a id="form-cp-async-ca-shared-global-2e5d005"></a> **`cp.async.ca.shared.global`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory_sm80.h#L132)

<a id="form-cp-async-ca-shared-global-l2-128b-a688375"></a> **`cp.async.ca.shared.global.L2::128B`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L62)

<a id="form-cp-async-cg-shared-global-4f4c0ad"></a> **`cp.async.cg.shared.global`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory_sm80.h#L339)

<a id="form-cp-async-cg-shared-global-l2-128b-968960c"></a> **`cp.async.cg.shared.global.L2::128B`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L89)

<a id="form-cp-async-cg-shared-global-l2-256b-3dcfaea"></a> **`cp.async.cg.shared.global.L2::256B`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/helpers.h#L10)

<a id="form-cp-async-cg-shared-global-l2-64b-50f09f6"></a> **`cp.async.cg.shared.global.L2::64B`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm80/intrinsics.cuh#L13)

<a id="form-cp-async-cg-shared-global-l2-cache-hint-l2-256b-b481a63"></a> **`cp.async.cg.shared.global.L2::cache_hint.L2::256B`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/helpers.h#L18)

<a id="form-cp-async-commit-group-bc1e718"></a> **`cp.async.commit_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L167)

<a id="form-cp-async-mbarrier-arrive-b64-d2c120c"></a> **`cp.async.mbarrier.arrive.b64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_mbarrier_arrive.h#L18)

<a id="form-cp-async-mbarrier-arrive-noinc-b64-0f83d13"></a> **`cp.async.mbarrier.arrive.noinc.b64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_mbarrier_arrive_noinc.h#L18)

<a id="form-cp-async-mbarrier-arrive-noinc-shared-b64-eca24d3"></a> **`cp.async.mbarrier.arrive.noinc.shared.b64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/ldgsts.cuh#L59)

<a id="form-cp-async-mbarrier-arrive-noinc-shared-cta-b64-8a1c8cd"></a> **`cp.async.mbarrier.arrive.noinc.shared::cta.b64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L782)

<a id="form-cp-async-mbarrier-arrive-shared-b64-a0c35ea"></a> **`cp.async.mbarrier.arrive.shared.b64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/ldgsts.cuh#L62)

<a id="form-cp-async-mbarrier-arrive-shared-cta-b64-4fe53da"></a> **`cp.async.mbarrier.arrive.shared::cta.b64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L764)

<a id="form-cp-async-shared-global-1e91e95"></a> **`cp.async.shared.global`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/cp_async_shared_global.h#L48)

<a id="form-cp-async-wait-all-c7d1b7f"></a> **`cp.async.wait_all`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L181)

<a id="form-cp-async-wait-group-3ada7dd"></a> **`cp.async.wait_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L183)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-add-f32-6f9b516"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.add.f32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L36)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-add-f64-192368e"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.add.f64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 f64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L1417)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-add-noftz-bf16-b9a4937"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.add.noftz.bf16`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 bf16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_bf16.h#L121)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-add-noftz-f16-6ae5b08"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.add.noftz.f16`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 f16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_f16.h#L121)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-add-s32-533427b"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.add.s32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L1123)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-add-u32-60b3c1f"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.add.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L913)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-add-u64-86bf6b4"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.add.u64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L1249)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-and-b32-94954a4"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.and.b32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L675)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-and-b64-9def564"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.and.b64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L682)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-dec-u32-ffb1d20"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.dec.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L997)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-inc-u32-e124d10"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.inc.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L955)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-max-bf16-90e1eec"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.max.bf16`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 bf16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_bf16.h#L79)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-max-f16-152230f"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.max.f16`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 f16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_f16.h#L79)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-max-s32-6ea268a"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.max.s32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L1081)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-max-s64-2ddc828"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.max.s64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L1333)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-max-u32-fecab59"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.max.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L871)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-max-u64-c5fd156"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.max.u64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L1207)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-min-bf16-e855f54"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.min.bf16`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 bf16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_bf16.h#L37)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-min-f16-b55440f"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.min.f16`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 f16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_f16.h#L37)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-min-s32-f9dac84"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.min.s32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L1039)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-min-s64-c77ab95"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.min.s64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L1291)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-min-u32-e8e9b78"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.min.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L829)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-min-u64-a1bc9a6"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.min.u64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L1165)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-or-b32-6d54d50"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.or.b32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L727)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-or-b64-65881c4"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.or.b64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L734)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-xor-b32-2e0372f"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.xor.b32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L779)

<a id="form-cp-reduce-async-bulk-global-shared-cta-bulk-group-xor-b64-8a4d7ea"></a> **`cp.reduce.async.bulk.global.shared::cta.bulk_group.xor.b64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L786)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-add-s32-ac26e5a"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.add.s32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L529)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-add-u32-189631e"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.add.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L284)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-add-u64-c62b6e5"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.add.u64`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L578)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-and-b32-d22292d"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.and.b32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L40)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-dec-u32-96e4c43"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.dec.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L382)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-inc-u32-40e519f"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.inc.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L333)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-max-s32-a93c008"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.max.s32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L480)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-max-u32-d436287"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.max.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L235)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-min-s32-f4b47d5"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.min.s32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L431)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-min-u32-594a8fe"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.min.u32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L186)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-or-b32-639b4f7"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.or.b32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L89)

<a id="form-cp-reduce-async-bulk-shared-cluster-shared-cta-mbarrier-complete-tx-bytes-xor-b32-f53717e"></a> **`cp.reduce.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes.xor.b32`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L137)

<a id="form-cp-reduce-async-bulk-tensor-1d-global-shared-cta-add-bulk-group-1cec3fb"></a> **`cp.reduce.async.bulk.tensor.1d.global.shared::cta.add.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1293)

<a id="form-cp-reduce-async-bulk-tensor-1d-global-shared-cta-add-tile-bulk-group-7715358"></a> **`cp.reduce.async.bulk.tensor.1d.global.shared::cta.add.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L40)

<a id="form-cp-reduce-async-bulk-tensor-1d-global-shared-cta-and-tile-bulk-group-cfe0ca3"></a> **`cp.reduce.async.bulk.tensor.1d.global.shared::cta.and.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L75)

<a id="form-cp-reduce-async-bulk-tensor-1d-global-shared-cta-dec-tile-bulk-group-f8f1eb9"></a> **`cp.reduce.async.bulk.tensor.1d.global.shared::cta.dec.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L68)

<a id="form-cp-reduce-async-bulk-tensor-1d-global-shared-cta-inc-tile-bulk-group-57d3e6a"></a> **`cp.reduce.async.bulk.tensor.1d.global.shared::cta.inc.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L61)

<a id="form-cp-reduce-async-bulk-tensor-1d-global-shared-cta-max-tile-bulk-group-bb8c226"></a> **`cp.reduce.async.bulk.tensor.1d.global.shared::cta.max.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L54)

<a id="form-cp-reduce-async-bulk-tensor-1d-global-shared-cta-min-tile-bulk-group-c8aa905"></a> **`cp.reduce.async.bulk.tensor.1d.global.shared::cta.min.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L47)

<a id="form-cp-reduce-async-bulk-tensor-1d-global-shared-cta-or-tile-bulk-group-08f65f5"></a> **`cp.reduce.async.bulk.tensor.1d.global.shared::cta.or.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L82)

<a id="form-cp-reduce-async-bulk-tensor-1d-global-shared-cta-xor-tile-bulk-group-05765c7"></a> **`cp.reduce.async.bulk.tensor.1d.global.shared::cta.xor.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L89)

<a id="form-cp-reduce-async-bulk-tensor-2d-global-shared-cta-add-bulk-group-c107bfe"></a> **`cp.reduce.async.bulk.tensor.2d.global.shared::cta.add.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1316)

<a id="form-cp-reduce-async-bulk-tensor-2d-global-shared-cta-add-tile-bulk-group-a1b5e59"></a> **`cp.reduce.async.bulk.tensor.2d.global.shared::cta.add.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L135)

[返回cp 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
