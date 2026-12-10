# cp · 精确指令变体（4）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-cp-reduce-async-bulk-tensor-2d-global-shared-cta-and-tile-bulk-group-87645c2"></a> **`cp.reduce.async.bulk.tensor.2d.global.shared::cta.and.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L170)

<a id="form-cp-reduce-async-bulk-tensor-2d-global-shared-cta-dec-tile-bulk-group-6606828"></a> **`cp.reduce.async.bulk.tensor.2d.global.shared::cta.dec.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L163)

<a id="form-cp-reduce-async-bulk-tensor-2d-global-shared-cta-inc-tile-bulk-group-69cbaae"></a> **`cp.reduce.async.bulk.tensor.2d.global.shared::cta.inc.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L156)

<a id="form-cp-reduce-async-bulk-tensor-2d-global-shared-cta-max-tile-bulk-group-fcd3f7d"></a> **`cp.reduce.async.bulk.tensor.2d.global.shared::cta.max.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L149)

<a id="form-cp-reduce-async-bulk-tensor-2d-global-shared-cta-min-tile-bulk-group-775d84d"></a> **`cp.reduce.async.bulk.tensor.2d.global.shared::cta.min.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L142)

<a id="form-cp-reduce-async-bulk-tensor-2d-global-shared-cta-or-tile-bulk-group-83b6530"></a> **`cp.reduce.async.bulk.tensor.2d.global.shared::cta.or.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L177)

<a id="form-cp-reduce-async-bulk-tensor-2d-global-shared-cta-xor-tile-bulk-group-0c4241c"></a> **`cp.reduce.async.bulk.tensor.2d.global.shared::cta.xor.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L184)

<a id="form-cp-reduce-async-bulk-tensor-3d-global-shared-cta-add-bulk-group-5d60991"></a> **`cp.reduce.async.bulk.tensor.3d.global.shared::cta.add.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1339)

<a id="form-cp-reduce-async-bulk-tensor-3d-global-shared-cta-add-tile-bulk-group-005aadc"></a> **`cp.reduce.async.bulk.tensor.3d.global.shared::cta.add.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L230)

<a id="form-cp-reduce-async-bulk-tensor-3d-global-shared-cta-and-tile-bulk-group-3fcaf04"></a> **`cp.reduce.async.bulk.tensor.3d.global.shared::cta.and.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L285)

<a id="form-cp-reduce-async-bulk-tensor-3d-global-shared-cta-dec-tile-bulk-group-015e729"></a> **`cp.reduce.async.bulk.tensor.3d.global.shared::cta.dec.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L274)

<a id="form-cp-reduce-async-bulk-tensor-3d-global-shared-cta-inc-tile-bulk-group-1ce2fa6"></a> **`cp.reduce.async.bulk.tensor.3d.global.shared::cta.inc.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L263)

<a id="form-cp-reduce-async-bulk-tensor-3d-global-shared-cta-max-tile-bulk-group-c4a8c24"></a> **`cp.reduce.async.bulk.tensor.3d.global.shared::cta.max.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L252)

<a id="form-cp-reduce-async-bulk-tensor-3d-global-shared-cta-min-tile-bulk-group-e75db83"></a> **`cp.reduce.async.bulk.tensor.3d.global.shared::cta.min.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L241)

<a id="form-cp-reduce-async-bulk-tensor-3d-global-shared-cta-or-tile-bulk-group-5f9b8f0"></a> **`cp.reduce.async.bulk.tensor.3d.global.shared::cta.or.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L296)

<a id="form-cp-reduce-async-bulk-tensor-3d-global-shared-cta-xor-tile-bulk-group-268a140"></a> **`cp.reduce.async.bulk.tensor.3d.global.shared::cta.xor.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L307)

<a id="form-cp-reduce-async-bulk-tensor-4d-global-shared-cta-add-bulk-group-ca314bc"></a> **`cp.reduce.async.bulk.tensor.4d.global.shared::cta.add.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1362)

<a id="form-cp-reduce-async-bulk-tensor-4d-global-shared-cta-add-tile-bulk-group-f0566cc"></a> **`cp.reduce.async.bulk.tensor.4d.global.shared::cta.add.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L357)

<a id="form-cp-reduce-async-bulk-tensor-4d-global-shared-cta-and-tile-bulk-group-356cfc7"></a> **`cp.reduce.async.bulk.tensor.4d.global.shared::cta.and.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L417)

<a id="form-cp-reduce-async-bulk-tensor-4d-global-shared-cta-dec-tile-bulk-group-047d482"></a> **`cp.reduce.async.bulk.tensor.4d.global.shared::cta.dec.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L405)

<a id="form-cp-reduce-async-bulk-tensor-4d-global-shared-cta-inc-tile-bulk-group-baf7588"></a> **`cp.reduce.async.bulk.tensor.4d.global.shared::cta.inc.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L393)

<a id="form-cp-reduce-async-bulk-tensor-4d-global-shared-cta-max-tile-bulk-group-c674518"></a> **`cp.reduce.async.bulk.tensor.4d.global.shared::cta.max.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L381)

<a id="form-cp-reduce-async-bulk-tensor-4d-global-shared-cta-min-tile-bulk-group-efda763"></a> **`cp.reduce.async.bulk.tensor.4d.global.shared::cta.min.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L369)

<a id="form-cp-reduce-async-bulk-tensor-4d-global-shared-cta-or-tile-bulk-group-5eab49e"></a> **`cp.reduce.async.bulk.tensor.4d.global.shared::cta.or.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L429)

<a id="form-cp-reduce-async-bulk-tensor-4d-global-shared-cta-xor-tile-bulk-group-cf03505"></a> **`cp.reduce.async.bulk.tensor.4d.global.shared::cta.xor.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L441)

<a id="form-cp-reduce-async-bulk-tensor-5d-global-shared-cta-add-bulk-group-14069a4"></a> **`cp.reduce.async.bulk.tensor.5d.global.shared::cta.add.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1385)

<a id="form-cp-reduce-async-bulk-tensor-5d-global-shared-cta-add-tile-bulk-group-aa4ed2f"></a> **`cp.reduce.async.bulk.tensor.5d.global.shared::cta.add.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L492)

<a id="form-cp-reduce-async-bulk-tensor-5d-global-shared-cta-and-tile-bulk-group-83ff0be"></a> **`cp.reduce.async.bulk.tensor.5d.global.shared::cta.and.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L557)

<a id="form-cp-reduce-async-bulk-tensor-5d-global-shared-cta-dec-tile-bulk-group-eef898e"></a> **`cp.reduce.async.bulk.tensor.5d.global.shared::cta.dec.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L544)

<a id="form-cp-reduce-async-bulk-tensor-5d-global-shared-cta-inc-tile-bulk-group-3fee26b"></a> **`cp.reduce.async.bulk.tensor.5d.global.shared::cta.inc.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L531)

<a id="form-cp-reduce-async-bulk-tensor-5d-global-shared-cta-max-tile-bulk-group-a261261"></a> **`cp.reduce.async.bulk.tensor.5d.global.shared::cta.max.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L518)

<a id="form-cp-reduce-async-bulk-tensor-5d-global-shared-cta-min-tile-bulk-group-91a2a7d"></a> **`cp.reduce.async.bulk.tensor.5d.global.shared::cta.min.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L505)

<a id="form-cp-reduce-async-bulk-tensor-5d-global-shared-cta-or-tile-bulk-group-8b76ca5"></a> **`cp.reduce.async.bulk.tensor.5d.global.shared::cta.or.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L570)

<a id="form-cp-reduce-async-bulk-tensor-5d-global-shared-cta-xor-tile-bulk-group-dd6f1f2"></a> **`cp.reduce.async.bulk.tensor.5d.global.shared::cta.xor.tile.bulk_group`**。异步发起复制；按方向及 completion 形式确定何时可读目的区域。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L583)

[返回cp 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
